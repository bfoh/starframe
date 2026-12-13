"""v11 measurements beside plan_qc (run from stages/blocking/v11): unchanged frames against v10 render 5, the wall's
hue across the frame (D-41), the roll's measured angle, the gather's last strands, the pace, camera A's speed.
Every number is read from the pixels or from the build's track/log (MEASURED)."""
import colorsys
import json
import math
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, "../../../scripts")
import micaf_plan as P  # noqa: E402

V10 = "../v10/frames"
V11 = "frames"


def L(d, f):
    return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(int)


def lum(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


print("1. unchanged frames against v10 render 5 (max code value, px > 2)")
worst = (0, None, 0)
for f in range(1, 142):
    d = np.abs(L(V11, f) - L(V10, f))
    if d.max() > worst[0]:
        worst = (int(d.max()), f, int((d.max(2) > 2).sum()))
print("   f1-141:", "max", worst[0], "at", worst[1], "px>2 there", worst[2])
for f in (142, 146, 150, 154, 158, 160):
    a, b = L(V11, f), L(V10, f)
    ma, mb = a.max(2) > 40, b.max(2) > 40
    print(f"   f{f}: lit px v11 {int(ma.sum())} r5 {int(mb.sum())} xor {int((ma ^ mb).sum())}; max channel diff {int(np.abs(a - b).max())}")
wb = (0, None)
for g in range(P.CUT, P.F_END + 1):
    d = int(np.abs(L(V11, g) - L(V10, g - P.B_SHIFT)).max())
    if d > wb[0]:
        wb = (d, g)
print(f"   shot B g{P.CUT}-{P.F_END} vs r5 f{P.CUT - P.B_SHIFT}-{P.F_END - P.B_SHIFT}: max {wb[0]} at g{wb[1]}")

print("2. the wall's hue across the frame's middle row (y 90), strand peaks: (x px, hue deg)")
for f in (166, 188, 226):
    a = L(V11, f)
    y = lum(a)
    row = []
    for x in range(1, 319):
        if y[90, x] > 60 and y[90, x] >= y[90, x - 1] and y[90, x] > y[90, x + 1]:
            R, G, Bc = a[90, x]
            h = colorsys.rgb_to_hsv(R / 255, G / 255, Bc / 255)[0] * 360
            h = h - 360 if h > 300 else h
            if h < 33:                                       # leave out the gold strand (36 deg)
                row.append((x, round(h, 1)))
    xs, hs = np.array([r[0] for r in row]), np.array([r[1] for r in row])
    k, c = np.polyfit(xs, hs, 1)
    res = hs - (k * xs + c)
    print(f"   f{f}: {len(row)} strands, hue {hs.min():.1f}..{hs.max():.1f} deg; linear fit {k * 320:.1f} deg per frame "
          f"width, rms residual {res.std():.2f} deg, largest {np.abs(res).max():.2f}; left third {hs[xs < 107].min():.1f}.."
          f"{hs[xs < 107].max():.1f}, middle {hs[(xs >= 107) & (xs < 213)].min():.1f}..{hs[(xs >= 107) & (xs < 213)].max():.1f}, "
          f"right {hs[xs >= 213].min():.1f}..{hs[xs >= 213].max():.1f}")
    if f == 188:
        print("   ", row[::3])
r5 = L(V10, 164)
y5 = lum(r5)
row5 = []
for x in range(1, 319):
    if y5[90, x] > 60 and y5[90, x] >= y5[90, x - 1] and y5[90, x] > y5[90, x + 1]:
        R, G, Bc = r5[90, x]
        h = colorsys.rgb_to_hsv(R / 255, G / 255, Bc / 255)[0] * 360
        h = h - 360 if h > 300 else h
        if h < 33:
            row5.append((x, round(h, 1)))
xs, hs = np.array([r[0] for r in row5]), np.array([r[1] for r in row5])
k, c = np.polyfit(xs, hs, 1)
print(f"   render 5 f164 for comparison: hue {hs.min():.1f}..{hs.max():.1f}; linear fit rms residual {(hs - (k * xs + c)).std():.2f} deg; "
      f"left third {hs[xs < 107].min():.1f}..{hs[xs < 107].max():.1f}")

print("3. the roll: median strand angle (principal axis of each strand, luma > 60, >= 150 px) vs plan")
lg = json.load(open("blocking_log.json"))
v11 = lg["v10"]["v11"]
ang0 = math.degrees(math.atan2(lg["v10"]["gold_line"]["dir"][1], lg["v10"]["gold_line"]["dir"][0]))
out = []
for f in range(146, 232, 2):
    Y = lum(L(V11, f))
    lab, nl = ndimage.label(Y > 60)
    aa = []
    for i in range(1, nl + 1):
        vv, uu = np.nonzero(lab == i)
        if uu.size < 150:
            continue
        Xc = np.stack([uu - uu.mean(), vv - vv.mean()], 1).astype(float)
        _e, ev = np.linalg.eigh(Xc.T @ Xc)
        d = ev[:, 1]
        aa.append(math.degrees(math.atan2(-d[1], d[0])))
    plan = ang0 + v11["roll_deg"] * P.comb_roll_u(f)
    aa = [x + 180.0 * round((plan - x) / 180.0) for x in aa]
    if aa:
        out.append((f, round(float(np.median(aa)), 2), round(plan, 2), len(aa)))
print("   (frame, measured, plan, strands):", out[::2])
print("   largest |measured - plan|:", max(abs(o[1] - o[2]) for o in out))
sp = [(b[0], round((b[1] - a[1]) / (b[0] - a[0]) * 24, 1)) for a, b in zip(out, out[1:])]
print("   measured turn rate (deg/s) by frame pair:", sp[::2])

print("4. the gather's last strands (lit px beside the gold strand, each side), f236-246")
tA = json.load(open("track_A.json"))
idx = {f: i for i, f in enumerate(tA["frames"])}
o = np.array(lg["v10"]["gold_line"]["origin"])
dv = np.array(lg["v10"]["gold_line"]["dir"])
nv = np.array([-dv[1], dv[0]])
for f in range(232, P.CUT):
    M = np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4)
    c = M[:3, 3]
    fpx = tA["objects"]["CamA"]["lens"][idx[f]] / 36 * 320
    t = P.COMB_Y - c[1]
    uu, vv = np.meshgrid(np.arange(320) + 0.5, np.arange(180) + 0.5)
    X = c[0] + t * (uu - 160) / fpx
    Z = c[2] - t * (vv - 90) / fpx
    v = (X - o[0]) * nv[0] + (Z - o[1]) * nv[1]
    k = np.round(v / P.COMB_SPACING)
    Y = lum(L(V11, f))
    lit = Y > 40
    left, right = int((lit & (k > 0)).sum()), int((lit & (k < 0)).sum())
    print(f"   f{f}: left {left} px (k max {int(k[lit].max()) if lit.any() else 0}), right {right} px (k min {int(k[lit].min()) if lit.any() else 0})")

print("5. pace: mean |dY| (luma, whole frame) per frame")
prev = None
d = {}
for f in range(1, P.F_END + 1):
    Y = lum(L(V11, f))
    if prev is not None:
        d[f] = float(np.abs(Y - prev).mean())
    prev = Y
for a_, b_, nm in ((104, 152, "transformation f104-152"), (153, 226, "the roll f153-226"), (150, 188, "roll out"),
                   (188, 226, "roll back"), (222, 246, "gather f222-246"), (104, 246, "strand act f104-246")):
    vals = [d[f] for f in range(a_, b_ + 1)]
    fm = max(range(a_, b_ + 1), key=lambda f: d[f])
    fn = min(range(a_, b_ + 1), key=lambda f: d[f])
    print(f"   {nm}: mean {np.mean(vals):.2f}, max {d[fm]:.2f} at f{fm}, min {d[fn]:.2f} at f{fn}")
print("   largest frame-to-frame change of |dY| in f104-246:",
      max(((f, round(abs(d[f] - d[f - 1]), 2)) for f in range(105, P.CUT)), key=lambda t: t[1]))

print("6. camera A speed (m/s) from the track")
pos = {f: np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4)[:3, 3] for f in tA["frames"]}
spd = {f: float(np.linalg.norm(pos[f] - pos[f - 1])) * 24 for f in range(2, P.CUT) if f - 1 in pos}
print("  ", [(f, round(spd[f], 3)) for f in (150, 160, 170, 180, 190, 200, 220, 246)])
