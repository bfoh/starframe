#!/usr/bin/env python3
"""H04 trajectory + speed comparison of motion proofs on one time axis (MEASURED, from qc/motion_metrics.json and
cam_plan.json). PIL only.

    python3 compare_motion_h04.py OUT.png LABEL=MOTION_DIR [LABEL=MOTION_DIR ...]
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

COL = [(70, 140, 230), (235, 120, 50), (60, 170, 110)]
out = sys.argv[1]
runs = []
for a in sys.argv[2:]:
    lab, d = a.split("=", 1)
    d = pathlib.Path(d)
    m = json.load(open(d / "qc/motion_metrics.json"))
    p = json.load(open(d / "cam_plan.json"))
    runs.append((lab, m, p))

W, PH = 1100, 150
panels = [("camera speed (m/s)", lambda r: r["speed"], None),
          ("view rotation (deg/s); dashed = HFOV/7 = 9.4 deg/s", lambda r: r["turn"], 9.4),
          ("tallest letter, % of frame height (ID pass)", lambda r: 100 * r["tallest_letter"], None),
          ("word legibility proxy (0..1); reading shown at first change", lambda r: r["word_score"], None)]
tmax = max(m["rows"][-1]["t"] for _, m, _ in runs)
H = 40 + len(panels) * PH + 330
im = Image.new("RGB", (W, H), (250, 250, 248))
d = ImageDraw.Draw(im)
d.text((10, 8), "H04 motion proofs, MEASURED: " + "   ".join(f"{lab}" for lab, _, _ in runs) +
       "   (colours: " + ", ".join(f"{lab}={'blue orange green'.split()[k]}" for k, (lab, _, _) in enumerate(runs)) + ")",
       fill=(20, 20, 20))
l, r_ = 70, W - 15
for k, (title, fn, ref) in enumerate(panels):
    top = 30 + k * PH
    t, b = top + 18, top + PH - 18
    d.rectangle([l, t, r_, b], outline=(200, 200, 200))
    d.text((l, top + 3), title, fill=(40, 40, 40))
    vals = [fn(x) for _, m, _ in runs for x in m["rows"]]
    lo, hi = 0.0, max(vals) * 1.05 or 1.0
    X = lambda tt: l + tt / tmax * (r_ - l)
    Y = lambda v: b - (v - lo) / (hi - lo) * (b - t)
    for s in range(0, int(tmax) + 1):
        d.line([X(s), b, X(s), b + 4], fill=(120, 120, 120))
        d.text((X(s) - 4, b + 4), f"{s}s", fill=(110, 110, 110))
    d.text((8, t), f"{hi:.0f}" if hi > 2 else f"{hi:.2f}", fill=(110, 110, 110))
    d.text((8, b - 10), "0", fill=(110, 110, 110))
    if ref:
        for xx in range(l, r_, 8):
            d.line([xx, Y(ref), xx + 4, Y(ref)], fill=(200, 60, 60))
    for c, (lab, m, p) in enumerate(runs):
        pts = [(X(x["t"]), Y(fn(x))) for x in m["rows"]]
        d.line(pts, fill=COL[c], width=2)
        for name, f in p["marks"].items():
            x = X((f - 1) / 24)
            for yy in range(int(t), int(b), 7):
                d.line([x, yy, x, yy + 3], fill=tuple(int(0.6 * v + 100) for v in COL[c]))
            d.text((x + 2, t + 2 + 11 * c), f"{lab}:{name}", fill=COL[c])
        if k == 3:
            prev = None
            for x in m["rows"]:
                if x["reading"] != prev and x["reading"].strip("."):
                    d.text((X(x["t"]) + 2, Y(fn(x)) - 12 - 10 * c), x["reading"], fill=COL[c])
                prev = x["reading"]
# trajectories: plan (x, y) and side (y, z); letters' footprint x -42..42, y 0..10, z 0..20
top = 40 + len(panels) * PH
boxes = [("plan view (x right, y up = into the word)", 0, 1, (-60, 60), (-90, 30)),
         ("side view (y right = into the word, z up)", 1, 2, (-90, 30), (-5, 95))]
bw = (W - 40) // 2
for k, (title, i, j, xr, yr) in enumerate(boxes):
    L0, T0 = 15 + k * (bw + 10), top + 16
    R0, B0 = L0 + bw, top + 310
    d.rectangle([L0, T0, R0, B0], outline=(200, 200, 200))
    d.text((L0 + 4, top), title, fill=(40, 40, 40))
    sx = (R0 - L0) / (xr[1] - xr[0])
    sy = (B0 - T0) / (yr[1] - yr[0])
    s_ = min(sx, sy)
    P = lambda u, v: (L0 + (u - xr[0]) * s_, B0 - (v - yr[0]) * s_)
    if k == 0:
        d.rectangle([*P(-42.4, 10), *P(42.4, 0)], fill=(215, 205, 180))
    else:
        d.rectangle([*P(0, 20), *P(10, 0)], fill=(215, 205, 180))
        d.line([P(yr[0] if False else xr[0], 0), P(xr[1], 0)], fill=(160, 160, 160))
    for c, (lab, m, p) in enumerate(runs):
        locs = np.array([f["loc"] for f in p["frames"]])
        pts = [P(q[i], q[j]) for q in locs]
        d.line(pts, fill=COL[c], width=2)
        for f in range(0, len(locs), 12):
            x, y = pts[f]
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=COL[c])
        for name, f in p["marks"].items():
            x, y = pts[f - 1]
            d.text((x + 4, y - 4), f"{lab}:{name}", fill=COL[c])
d.text((15, H - 14), "dots every 0.5 s; tan = letters (word x -42..42 m, depth 10 m, cap height 20 m)", fill=(90, 90, 90))
im.save(out)
print(out)
