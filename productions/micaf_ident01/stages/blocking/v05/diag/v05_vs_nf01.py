#!/usr/bin/env python3
"""v05's strand act against NF_01's, measured the same way (MEASURED; no reference pixels leave the knowledge base:
this reads NF_01's numbers from strands.json, not its frames).

    python3 stages/blocking/v05/diag/v05_vs_nf01.py      (from the production root)

Time is tau, seconds since the hairline appears (NF_01 3.07 s; v05 f104). Writes diag/v05_vs_nf01.json and .png.
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(ROOT / "productions/micaf_ident01/scripts"))
import plan_qc as Q                     # noqa: E402  (_tensor: the same structure tensor as nf_strands.py)
import micaf_plan as P                  # noqa: E402
from starframe.plot import chart        # noqa: E402

V = ROOT / "productions/micaf_ident01/stages/blocking/v05"
NF = json.load(open(ROOT / "KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/NF_01_netflix_ident/3_measurements/strands.json"))
T0_NF, F0 = 3.07, P.STRAND_HAIR_T0
nf = [(r["t"] - T0_NF, r) for r in NF if 0 <= r["t"] - T0_NF <= 10]
v5 = []
for f in range(F0, P.CUT):
    Y, a = Q.luma(Image.open(V / "frames" / f"f{f:04d}.png"))
    sgn, coh, vp, cond = Q._tensor(Y)
    ang = None if sgn is None else (sgn if sgn <= 90 else 180 - sgn)
    v5.append(((f - F0) / P.FPS, {"f": f, "luma": float(Y.mean()), "lit": float((Y > 40).mean()), "angle": ang,
                                  "coherence": coh}))


def ser(rows, key, coh=None):
    xs = [0.0, 10.0] + [t for t, _r in rows]
    ys = [None, None] + [(r[key] if coh is None or r["coherence"] > coh else None) for _t, r in rows]
    return xs, ys


series = []
for lab, rows in (("NF_01", nf), ("v05", v5)):
    xs, ys = ser(rows, "angle", 0.6)
    series.append((f"{lab}: strand angle from horizontal (deg), parallel frames only (coherence > 0.6)", xs, ys))
for lab, rows in (("NF_01", nf), ("v05", v5)):
    xs, ys = ser(rows, "lit")
    series.append((f"{lab}: lit share (luma > 40)" + (" - before f146 the mark's faces fill the frame" if lab == "v05"
                                                        else ""), xs, ys))
for lab, rows in (("NF_01", nf), ("v05", v5)):
    xs, ys = ser(rows, "luma")
    series.append((f"{lab}: mean luma", xs, ys))
chart(str(V / "diag/v05_vs_nf01.png"), series, title="Strand act, NF_01 vs MICAF v05, against seconds since the "
      "hairline (both MEASURED with the same structure tensor)", row_h=120, xlabel="s since hairline")
after = [r for t, r in v5 if r["f"] >= 146]
out = {"tau_hairline": {"NF_01": T0_NF, "v05_frame": F0},
       "act_s": {"NF_01_beats_1_6": round(12.5 - T0_NF, 2), "v05": round((P.CUT - F0) / P.FPS, 2)},
       "v05_after_crossing": {"luma_max": round(max(r["luma"] for r in after), 1),
                              "luma_range": [round(min(r["luma"] for r in after), 1), round(max(r["luma"] for r in after), 1)],
                              "lit_range": [round(min(r["lit"] for r in after), 3), round(max(r["lit"] for r in after), 3)]},
       "NF_01_wall_9.7_11.4": {"luma_range": [round(min(r["luma"] for t, r in nf if 6.63 <= t <= 8.33), 1),
                                              round(max(r["luma"] for t, r in nf if 6.63 <= t <= 8.33), 1)],
                               "lit_range": [round(min(r["lit"] for t, r in nf if 6.63 <= t <= 8.33), 3),
                                             round(max(r["lit"] for t, r in nf if 6.63 <= t <= 8.33), 3)]},
       "v05_turn_rate_deg_s": None}
par = [(t, r["angle"]) for t, r in v5 if r["coherence"] > 0.6 and r["angle"] is not None and r["f"] >= 173]
if len(par) > 4:
    rates = [abs(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(par, par[1:])]
    out["v05_turn_rate_deg_s"] = {"peak": round(max(rates), 1), "last_0.25_s": round(float(np.mean(rates[-6:])), 1)}
json.dump(out, open(V / "diag/v05_vs_nf01.json", "w"), indent=1)
print(json.dumps(out, indent=1))
