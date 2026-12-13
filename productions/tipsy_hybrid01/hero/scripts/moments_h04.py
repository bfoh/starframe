#!/usr/bin/env python3
"""Contact sheet of a motion proof's important moments, each labelled with MEASURED values from qc/motion_metrics.json.

    python3 moments_h04.py MOTION_DIR OUT.png f:label [f:label ...]
"""
import json
import pathlib
import sys

from PIL import Image, ImageDraw

d = pathlib.Path(sys.argv[1])
m = json.load(open(d / "qc/motion_metrics.json"))
rows = {r["frame"]: r for r in m["rows"]}
items = [a.split(":", 1) for a in sys.argv[3:]]
W, H, C = 400, 225, 4
nr = (len(items) + C - 1) // C
sheet = Image.new("RGB", (C * (W + 6), nr * (H + 44) + 22), (18, 18, 20))
dr = ImageDraw.Draw(sheet)
dr.text((6, 4), f"{m['route']}: important moments (Workbench blocking). Labels: MEASURED speed, view rotation, proxy reading",
        fill=(235, 235, 235))
for k, (f, lab) in enumerate(items):
    f = int(f)
    r = rows[f]
    x, y = (k % C) * (W + 6), 22 + (k // C) * (H + 44)
    im = Image.open(d / f"wb/f{f:04d}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    sheet.paste(im, (x, y + 30))
    dr.text((x + 3, y + 2), f"f{f:03d}  {r['t']:.2f} s  {lab}", fill=(255, 220, 140))
    dr.text((x + 3, y + 16), f"{r['speed']:.0f} m/s  {r['turn']:.0f} deg/s  read '{r['reading']}'", fill=(200, 200, 200))
sheet.save(sys.argv[2])
print(sys.argv[2])
