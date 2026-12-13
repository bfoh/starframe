"""Check reports: one JSON + one Markdown per QC run.

Every check is labelled MEASURED (a script produced the number) and carries the
threshold and its rationale, so a report can never mix a measured value with a
critic's impression. Critic scores are never written through this module.
"""
import datetime
import json
import os

OPS = {
    "<=": lambda v, t: v <= t,
    "<": lambda v, t: v < t,
    ">=": lambda v, t: v >= t,
    ">": lambda v, t: v > t,
    "==": lambda v, t: v == t,
    "in": lambda v, t: t[0] <= v <= t[1],
    "empty": lambda v, t: len(v) == 0,
}


class Report:
    def __init__(self, title, subject=""):
        self.title = title
        self.subject = subject
        self.checks = []
        self.notes = []
        self.created = datetime.datetime.now().isoformat(timespec="seconds")

    def check(self, cid, value, op, threshold, why="", severity="fail"):
        """Add a check. severity 'fail' blocks the gate, 'warn' only reports."""
        ok = bool(OPS[op](value, threshold)) if value is not None else False
        self.checks.append({
            "id": cid, "value": value, "op": op, "threshold": threshold,
            "passed": ok, "severity": severity, "why": why, "kind": "MEASURED",
        })
        return ok

    def note(self, text):
        self.notes.append(text)

    @property
    def passed(self):
        return all(c["passed"] for c in self.checks if c["severity"] == "fail")

    def to_dict(self):
        return {
            "title": self.title, "subject": self.subject, "created": self.created,
            "passed": self.passed, "checks": self.checks, "notes": self.notes,
        }

    def write(self, out_base):
        os.makedirs(os.path.dirname(os.path.abspath(out_base)), exist_ok=True)
        with open(out_base + ".json", "w") as f:
            json.dump(self.to_dict(), f, indent=1, default=_jsonable)
        with open(out_base + ".md", "w") as f:
            f.write(self.markdown())
        return out_base + ".json", out_base + ".md"

    def markdown(self):
        L = [f"# {self.title}", "", f"Subject: `{self.subject}`  ", f"Created: {self.created}  ",
             f"Result: **{'PASS' if self.passed else 'FAIL'}** (measured checks only; this is not artistic approval)", "",
             "| Check | Value | Rule | Result | Why |", "|---|---|---|---|---|"]
        for c in self.checks:
            v = c["value"]
            if isinstance(v, float):
                v = f"{v:.4g}"
            elif isinstance(v, list):
                v = f"{len(v)} item(s)" + (f": {v[:6]}" if v else "")
            res = "PASS" if c["passed"] else ("FAIL" if c["severity"] == "fail" else "WARN")
            L.append(f"| {c['id']} | {v} | {c['op']} {c['threshold']} | {res} | {c['why']} |")
        if self.notes:
            L += ["", "## Notes", ""] + [f"- {n}" for n in self.notes]
        return "\n".join(L) + "\n"


def _jsonable(o):
    try:
        import numpy as np
        if isinstance(o, np.generic):
            return o.item()
        if isinstance(o, np.ndarray):
            return o.tolist()
    except Exception:
        pass
    return str(o)
