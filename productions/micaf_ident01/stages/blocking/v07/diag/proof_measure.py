"""Measure a v07 key-frame proof folder (not every frame is rendered, so plan_qc's whole-film checks are skipped):
the v07 checks (plan_qc.v07_checks), plus the largest mean-luma step f136-160 (PLAN-ENTRY-STEP's rule), the near-white
share of lit px (PLAN-STRAND-WHITE's rule) and the mean luma per frame.
    python3 proof_measure.py PROOF_DIR"""
import pathlib
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(ROOT / "productions/micaf_ident01/scripts"))
import plan_qc as Q  # noqa: E402
from starframe.report import Report  # noqa: E402

d = pathlib.Path(sys.argv[1])
fp = d / "frames"
rep = Report("v07 proof", str(d))
Q.v07_checks(rep, d, (320, 180))
for c in rep.checks:
    print(c["id"], c["value"], "PASS" if c["passed"] else "FAIL", "|", c["why"][:700])
for n in getattr(rep, "notes", []):
    print("NOTE", n)
means, white = {}, []
for p in sorted(fp.glob("f*.png")):
    f = int(p.stem[1:])
    Y, a = Q.luma(Image.open(p))
    means[f] = float(Y.mean())
    if 104 <= f < 199:
        mx, mn = a.max(axis=2), a.min(axis=2)
        lit = Y > 40
        nw = float(((mx - mn) / np.maximum(mx, 1) < 0.25)[lit & (mx > 200)].sum() / max(lit.sum(), 1))
        white.append((round(nw, 4), f))
st = [(f, round(means[f] - means[f - 1], 1)) for f in range(136, 161) if f in means and f - 1 in means]
w = max(st, key=lambda t: abs(t[1])) if st else None
print("ENTRY-STEP (f136-160 in this proof):", w, "| steps", st[::2])
print("STRAND-WHITE worst:", max(white) if white else None)
print("mean luma:", {f: round(v, 1) for f, v in means.items() if f <= 200})
