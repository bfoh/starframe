"""v11: (1) PLAN-ROLL-COVER's f150 shortfall, the same measure on render 5's f150-156 (same camera to f160, no roll);
(2) the frame's reach on each side of the gold strand, in strands, over the gather (continuous, from camera A's track)."""
import json, math, sys
import numpy as np
from PIL import Image
sys.path.insert(0, "../../../scripts")
import micaf_plan as P
lg = json.load(open("blocking_log.json")); g = lg["v10"]; r11 = g["v11"]
tA = json.load(open("track_A.json")); idx = {f: i for i, f in enumerate(tA["frames"])}
o = np.array(g["gold_line"]["origin"]); dv = np.array(g["gold_line"]["dir"]); nv = np.array([-dv[1], dv[0]])
piv = np.array(r11["pivot"]); rd = r11["roll_deg"]
def lum(d, f):
    a = np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
def plane(f, roll=True):
    M = np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4); c = M[:3, 3]
    fpx = tA["objects"]["CamA"]["lens"][idx[f]] / 36 * 320; t = P.COMB_Y - c[1]
    uu, vv = np.meshgrid(np.arange(320) + 0.5, np.arange(180) + 0.5)
    X = c[0] + t * (uu - 160) / fpx; Z = c[2] - t * (vv - 90) / fpx
    a = math.radians(rd * P.comb_roll_u(f)) if roll else 0.0
    Xr = piv[0] + (X - piv[0]) * math.cos(a) + (Z - piv[1]) * math.sin(a)
    Zr = piv[1] - (X - piv[0]) * math.sin(a) + (Z - piv[1]) * math.cos(a)
    v = (Xr - o[0]) * nv[0] + (Zr - o[1]) * nv[1]
    k = np.round(v / P.COMB_SPACING)
    return k, np.abs(v - k * P.COMB_SPACING) * fpx / t, v / P.COMB_SPACING
print("1. lit share of px within 0.4 px of a planned strand's centre (the PLAN-ROLL-COVER measure)")
for f in range(148, 161):
    k, d, _ = plane(f); cen = d <= 0.4
    s11 = (cen & (lum("frames", f) > 40)).sum() / cen.sum()
    k0, d0, _ = plane(f, roll=False); c0 = d0 <= 0.4
    s5 = (c0 & (lum("../v10/frames", f) > 40)).sum() / c0.sum()
    print(f"   f{f}: v11 {s11:.4f}   render 5 (no roll) {s5:.4f}   roll {rd * P.comb_roll_u(f):.3f} deg")
print("2. the frame's reach either side of the gold strand, in strands (continuous; screen left = v > 0)")
rows = []
for f in range(218, P.CUT):
    _k, _d, vs = plane(f)
    rows.append((f, vs.max(), -vs.min()))
for f, l, r in rows[::2]:
    print(f"   f{f}: left {l:.2f}  right {r:.2f}  right/left {r / l:.3f}  G {P.comb_gather(f):.2f}")
print("   render 5's reach at its gather (f176-194), for comparison, from v10's own track:")
