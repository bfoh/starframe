"""Run only plan_qc.v09_checks on a proof folder (its own frames, log and track; missing frames are skipped), so a
key-frame proof is measured on its own frames and never on a splice with another version's.
    python3 v09only.py PROOF_DIR [PLAN_FILE]"""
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
if len(sys.argv) > 2:
    spec = importlib.util.spec_from_file_location("plan_version", sys.argv[2])
    Q.P = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(Q.P)
tA = json.load(open(vdir / "track_A.json"))
sc = json.load(open(vdir / "blocking_log.json"))["scene"]
clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
mark = clean["glyphs"][0]["polys"][0]
cx, cy = sc["content_centre_m"]
wpts = [np.array([x - cx, 0.0, y - cy + 1.0]) for x, y in mark]
cc, Fw = sc["corners_comp_px"], sc["frame_w_at_plane_m"]


def comp2w(k):
    return (cc[k][0] - 960) * Fw / 1920, 1.0 - (cc[k][1] - 540) * Fw / 1920


rep = Report("v09 checks only", str(vdir))
Q.v09_checks(rep, vdir, tA, wpts, {k: comp2w(k) for k in cc}, tA["resolution"])
for c in rep.checks:
    print(c["id"], c["value"], "PASS" if c["passed"] else "FAIL", c["why"][:700])
