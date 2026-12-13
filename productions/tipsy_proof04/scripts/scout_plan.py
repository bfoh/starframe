#!/usr/bin/env python3
"""scout_plan.py LAYOUT.json OUT_PLAN.json --views 'x,y,z,heading,pitch;...' (H units, degrees): static scout frames 1..N"""
import argparse, json, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tipsy_proof02" / "scripts"))
import p02_camera as P2C
ap = argparse.ArgumentParser(); ap.add_argument("layout"); ap.add_argument("out"); ap.add_argument("--views", required=True)
ap.add_argument("--lens", type=float, default=40.0)
a = ap.parse_args()
lay = json.load(open(a.layout)); H = lay["H"]
fr = []
for i, v in enumerate(a.views.split(";")):
    x, y, z, h, p = (float(t) for t in v.split(","))
    fr.append({"f": i + 1, "loc": [x * H, y * H, z * H], "quat": P2C.quat_from(math.radians(h), math.radians(p)),
               "lens": a.lens, "shift_y": 0.0, "heading_deg": h, "pitch_deg": p, "label": v})
json.dump({"name": "scout", "frames": fr}, open(a.out, "w"), indent=0)
print(len(fr))
