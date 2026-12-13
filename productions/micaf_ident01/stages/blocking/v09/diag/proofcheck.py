"""Run the v06, v13, v07, v08 and v09 plan checks on a proof folder (its own frames, log and track), and print those
whose window the proof's frames cover. Written after render 1 of v09: its key-frame proofs ran only v09_checks on
even frames, which missed PLAN-RIM-OUT at f139, PLAN-EMANATE-ROOT and PLAN-FACE-OUT.
    python3 proofcheck.py PROOF_DIR [ID_SUBSTRING ...]"""
import importlib.util
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "productions/micaf_ident01/scripts"))
sys.path.insert(0, str(ROOT / "lib"))
import numpy as np  # noqa: E402
import plan_qc as Q  # noqa: E402
from starframe.report import Report  # noqa: E402

vdir = pathlib.Path(sys.argv[1]).resolve()
want = sys.argv[2:] or ["EMANATE", "FACE-OUT", "VP-MONO", "BURST", "RIM-OUT", "WINDOW-DARK", "ENTRY-STEP",
                        "WHITE-SHARE", "FLOW", "GOLD-SAT"]
tA = json.load(open(vdir / "track_A.json"))
sc = json.load(open(vdir / "blocking_log.json"))["scene"]
clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
mark = clean["glyphs"][0]["polys"][0]
cx, cy = sc["content_centre_m"]
wpts = [np.array([x - cx, 0.0, y - cy + 1.0]) for x, y in mark]
cc, Fw = sc["corners_comp_px"], sc["frame_w_at_plane_m"]


def comp2w(k):
    return (cc[k][0] - 960) * Fw / 1920, 1.0 - (cc[k][1] - 540) * Fw / 1920


rep = Report("proof checks", str(vdir))
res = tA["resolution"]
cw = {k: comp2w(k) for k in cc}
for name, fn in (("v13", lambda: Q.v13_checks(rep, vdir, res)),
                 ("v06", lambda: Q.v06_checks(rep, vdir, tA, wpts, cw, res)),
                 ("v07", lambda: Q.v07_checks(rep, vdir, res)),
                 ("v08", lambda: Q.v08_checks(rep, vdir, res)),
                 ("v09", lambda: Q.v09_checks(rep, vdir, tA, wpts, cw, res))):
    try:
        fn()
    except Exception as e:  # a check family whose window needs frames the proof does not have
        print(f"[{name}_checks stopped: {type(e).__name__}: {str(e)[-160:]}]")
for c in rep.checks:
    if any(w in c["id"] for w in want):
        print(c["id"], c["value"], "PASS" if c["passed"] else "FAIL", "|", c["why"][:600])
