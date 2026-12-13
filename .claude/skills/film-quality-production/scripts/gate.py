#!/usr/bin/env python3
"""Production stage gates: storyboard -> scene -> blocking -> motion -> lookdev -> final.

    gate.py init PROD_DIR [--title T]
    gate.py status PROD_DIR
    gate.py record-qc PROD_DIR STAGE REPORT.json [REPORT.json ...]
    gate.py record-critic PROD_DIR STAGE NOTES.md          (evidence only, never a gate)
    gate.py approve PROD_DIR STAGE --quote "<the Director's exact words>" [--source "chat 20 Nov 14:07"]
    gate.py revoke PROD_DIR STAGE --reason "..."
    gate.py can-start PROD_DIR STAGE     exit 0 if STAGE may start, 1 otherwise

Rules (enforced here and by bl.set_stage / the render-guard hook):
- A stage may start only when the previous stage has the Director's
  approval. The first stage (storyboard) needs nothing.
- A production keeps the stage order stored in its gates.json. Productions
  started before 13 Dec 2026 have no storyboard or scene gate: they start at
  blocking, and their recorded approvals are unchanged.
- Director approval is recorded only with a verbatim quote. Claude records
  it only when the Director's own message says so; QC passes, critic notes
  or a model's opinion can never be entered as approval.
- approve refuses a stage whose recorded QC failed, unless the quote is
  recorded with --despite-qc (the Director may overrule a check knowingly).
- `final` approval is what bl.set_stage('final') and any >=1920 px render
  require (SF_GATES=PROD_DIR/gates.json).
"""
import argparse
import datetime
import json
import pathlib
import sys

STAGES = ["storyboard", "scene", "blocking", "motion", "lookdev", "final"]
LEGACY_ORDER = STAGES[2:]  # gates.json files written before the storyboard and scene stages


def _now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def path_of(prod):
    p = pathlib.Path(prod)
    return p if p.suffix == ".json" else p / "gates.json"


def load(prod):
    with open(path_of(prod)) as f:
        return json.load(f)


def save(prod, g):
    g["updated"] = _now()
    path_of(prod).write_text(json.dumps(g, indent=2) + "\n")


def blank(title=""):
    return {"title": title, "created": _now(), "updated": _now(), "order": STAGES,
            "stages": {s: {"qc": [], "critic": [], "director_approval":
                           {"approved": False, "quote": "", "source": "", "recorded": ""},
                           "history": []} for s in STAGES}}


def order_of(g):
    return g.get("order") or LEGACY_ORDER


def can_start(g, stage):
    order = order_of(g)
    i = order.index(stage)
    if i == 0:
        return True, f"{stage} needs no approval"
    prev = order[i - 1]
    da = g["stages"][prev]["director_approval"]
    if stage == "final":
        fa = g["stages"]["final"]["director_approval"]
        if not (fa["approved"] and fa["quote"]):
            return False, "final render needs the Director's own 'final' approval"
    if da["approved"] and da["quote"]:
        return True, f"{prev} approved: \"{da['quote']}\""
    return False, f"{prev} has no Director approval"


def qc_passed(st):
    return bool(st["qc"]) and all(q["passed"] for q in st["qc"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("init")
    s.add_argument("prod")
    s.add_argument("--title", default="")
    s = sub.add_parser("status")
    s.add_argument("prod")
    s = sub.add_parser("record-qc")
    s.add_argument("prod")
    s.add_argument("stage", choices=STAGES)
    s.add_argument("reports", nargs="+")
    s = sub.add_parser("record-critic")
    s.add_argument("prod")
    s.add_argument("stage", choices=STAGES)
    s.add_argument("notes")
    s = sub.add_parser("approve")
    s.add_argument("prod")
    s.add_argument("stage", choices=STAGES)
    s.add_argument("--quote", required=True)
    s.add_argument("--source", default="")
    s.add_argument("--despite-qc", action="store_true")
    s = sub.add_parser("revoke")
    s.add_argument("prod")
    s.add_argument("stage", choices=STAGES)
    s.add_argument("--reason", required=True)
    s = sub.add_parser("can-start")
    s.add_argument("prod")
    s.add_argument("stage", choices=STAGES)
    a = ap.parse_args()

    if a.cmd == "init":
        p = path_of(a.prod)
        if p.exists():
            sys.exit(f"{p} exists; not overwriting")
        p.parent.mkdir(parents=True, exist_ok=True)
        save(a.prod, blank(a.title))
        print("created", p)
        return
    g = load(a.prod)
    if a.cmd == "status":
        print(f"# {g.get('title', '')}  ({path_of(a.prod)})")
        for st in order_of(g):
            x = g["stages"][st]
            da = x["director_approval"]
            qc = "none" if not x["qc"] else ("PASS" if qc_passed(x) else "FAIL")
            ok, why = can_start(g, st)
            print(f"{st:10s} can-start={'yes' if ok else 'no ':3s} qc={qc:4s} critic_notes={len(x['critic'])} "
                  f"director={'APPROVED: ' + repr(da['quote']) if da['approved'] else '-'}")
        return
    if a.stage not in order_of(g):
        sys.exit(f"refused: this production has no {a.stage} gate (its order: {' -> '.join(order_of(g))})")
    st = g["stages"][a.stage]
    if a.cmd == "record-qc":
        for r in a.reports:
            j = json.load(open(r))
            st["qc"].append({"report": str(pathlib.Path(r).resolve()), "title": j.get("title"),
                             "passed": bool(j.get("passed")), "recorded": _now(),
                             "fails": [c["id"] for c in j.get("checks", []) if not c["passed"]
                                       and c.get("severity", "fail") == "fail"]})
        save(a.prod, g)
        print("qc", "PASS" if qc_passed(st) else "FAIL", [q["title"] for q in st["qc"]])
    elif a.cmd == "record-critic":
        st["critic"].append({"notes": str(pathlib.Path(a.notes).resolve()), "recorded": _now(),
                             "note": "critic evidence only; never approval"})
        save(a.prod, g)
        print("critic notes recorded (not a gate)")
    elif a.cmd == "approve":
        q = a.quote.strip()
        if len(q) < 2:
            sys.exit("refused: approval needs the Director's verbatim words")
        ok, why = can_start(g, a.stage) if a.stage != "final" else (True, "")
        if not ok:
            sys.exit(f"refused: {why}")
        if a.stage == "final":
            prev = g["stages"]["lookdev"]["director_approval"]
            if not prev["approved"]:
                sys.exit("refused: lookdev has no Director approval")
        if st["qc"] and not qc_passed(st) and not a.despite_qc:
            sys.exit("refused: recorded QC failed for this stage; if the Director overrules it knowingly, "
                     "repeat with --despite-qc and their words")
        st["director_approval"] = {"approved": True, "quote": q, "source": a.source, "recorded": _now(),
                                   "despite_qc": bool(a.despite_qc)}
        st["history"].append({"event": "approved", "quote": q, "at": _now()})
        save(a.prod, g)
        print(f"{a.stage} approved by the Director: \"{q}\"")
    elif a.cmd == "revoke":
        st["director_approval"] = {"approved": False, "quote": "", "source": "", "recorded": _now()}
        st["history"].append({"event": "revoked", "reason": a.reason, "at": _now()})
        save(a.prod, g)
        print(f"{a.stage} approval revoked")
    elif a.cmd == "can-start":
        ok, why = can_start(g, a.stage)
        print(("yes: " if ok else "no: ") + why)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
