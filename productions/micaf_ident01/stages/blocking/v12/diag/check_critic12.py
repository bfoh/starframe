"""Critic 12 (v12 render 2): its claims measured. Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v12/diag/check_critic12.py ../stages/blocking/v12 > ../stages/blocking/v12/diag/check_critic12.txt
"""
import sys, json, math, pathlib
import numpy as np
from PIL import Image
from scipy import ndimage
import micaf_plan as P

vd = pathlib.Path(sys.argv[1])
W, H = 320, 180
tA = json.load(open(vd / "track_A.json"))
lg = json.load(open(vd / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
y_pl = float(P.COMB_Y)
idx = {f: i for i, f in enumerate(tA["frames"])}


def img(f, d=None):
    return np.asarray(Image.open((d or vd / "frames") / f"f{f:04d}.png").convert("RGB")).astype(float)


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam(f):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    c = M[:3, 3]
    fpx = tA["objects"]["CamA"]["lens"][i] / 36.0 * W
    return c, fpx, y_pl - c[1]


def roll(f):
    return roll_deg * P.comb_roll_u(f)


def V_px(f):
    qv = P.tunnel_q(f)
    if qv <= 0:
        return None
    c, fpx, t = cam(f)
    q = qv / (P.TUNNEL_L_PX * t / fpx)
    Pl = o + ((piv - o).dot(dvec) - 1.0 / q) * dvec
    al = math.radians(roll(f))
    dl = Pl - piv
    X = piv + np.array([dl[0] * math.cos(al) - dl[1] * math.sin(al), dl[0] * math.sin(al) + dl[1] * math.cos(al)])
    return (W / 2 + (X[0] - c[0]) * fpx / t, H / 2 - (X[1] - c[2]) * fpx / t)


def spread(v):
    """angle (deg) the frame subtends from V: how far the visible rays are from parallel (0 = parallel)"""
    if v is None:
        return 0.0
    if 0 <= v[0] <= W and 0 <= v[1] <= H:
        return 360.0
    ang = [math.degrees(math.atan2(y - v[1], x - v[0])) for x, y in ((0, 0), (W, 0), (0, H), (W, H))]
    ref = ang[0]
    rel = [((a - ref + 180) % 360) - 180 for a in ang]
    return max(rel) - min(rel)


def orient(Y, x0, x1, y0, y1):
    """dominant line direction (deg from horizontal, screen y up) in a window, structure tensor"""
    gy, gx = np.gradient(ndimage.gaussian_filter(Y, 0.7))
    s = (slice(y0, y1), slice(x0, x1))
    jxx, jyy, jxy = (gx[s] ** 2).sum(), (gy[s] ** 2).sum(), (gx[s] * gy[s]).sum()
    th = 0.5 * math.degrees(math.atan2(2 * jxy, jxx - jyy))  # gradient direction
    line = th + 90.0
    return ((-line + 90) % 180) - 90  # flip y to screen-up, wrap to (-90, 90]


print("== (1) fold and unfold, f186-254: plan V (px), the frame's spread seen from V (deg; 0 = parallel), roll (deg),")
print("   and MEASURED from pixels: line direction in the upper-left and upper-right windows (deg), their difference")
rows = []
for f in range(186, 255):
    v = V_px(f)
    Y = luma(img(f))
    aL, aR = orient(Y, 0, 90, 0, 70), orient(Y, 230, 320, 0, 70)
    d = ((aL - aR + 90) % 180) - 90
    rows.append((f, v, spread(v), roll(f), aL, aR, d))
    vs = "      at infinity" if v is None else f"({v[0]:7.1f}, {v[1]:8.1f})"
    print(f"f{f}: V {vs}  spread {spread(v):6.1f}  roll {roll(f):6.2f}  q {P.tunnel_q(f):.4f}   UL {aL:6.1f}  UR {aR:6.1f}  diff {d:6.1f}")

print("\n   frames from parallel (pixel diff < 2 deg) to V at the bottom edge (y <= 180), and back:")
par = [r[0] for r in rows if abs(r[6]) < 2.0]
inb = [r[0] for r in rows if r[1] is not None and r[1][1] <= H]
print(f"   pixel-parallel frames: {par}")
print(f"   V on or above the bottom edge: f{inb[0]}-f{inb[-1]}" if inb else "   V never in frame")

print("\n== (2) stillness and the turn back, f208-228: mean |frame change| (luma), whole frame and upper half; roll step (deg/f)")
for f in range(208, 229):
    a, b = luma(img(f)), luma(img(f - 1))
    print(f"f{f}: whole {np.abs(a - b).mean():5.1f}  upper half {np.abs(a[:90] - b[:90]).mean():5.1f}  roll step {roll(f) - roll(f - 1):+.3f}  q step {P.tunnel_q(f) - P.tunnel_q(f - 1):+.5f}")

print("\n== (3) brightness: mean luma (0-255) and lit share (luma > 40)")
for f in (186, 196, 204, 210, 216, 222, 228, 234, 240, 246, 254):
    Y = luma(img(f))
    print(f"f{f}: mean {Y.mean():5.1f}  lit {float((Y > 40).mean()):.3f}")

print("\n== (4) at V, f216: mean luma by distance from V (the dark core), and colour of the lit px on each side")
v = V_px(216)
a = img(216)
Y = luma(a)
yy, xx = np.mgrid[0:H, 0:W]
r = np.hypot(xx + 0.5 - v[0], yy + 0.5 - v[1])
for r0, r1 in ((0, 2), (2, 4), (4, 6), (6, 10), (10, 16)):
    m = (r >= r0) & (r < r1)
    print(f"  r {r0:2d}-{r1:2d} px: {int(m.sum()):4d} px, mean luma {Y[m].mean():6.1f}, lit {float((Y[m] > 40).mean()):.2f}")
print(f"  V at ({v[0]:.1f}, {v[1]:.1f})")
crop = Image.fromarray(a[int(v[1]) - 15:int(v[1]) + 16, int(v[0]) - 30:int(v[0]) + 31].astype(np.uint8)).resize((61 * 8, 31 * 8), Image.NEAREST)
crop.save(vd / "diag" / "crop_V_f216_x8.png")
print("  crop: diag/crop_V_f216_x8.png (61 x 31 px around V, x8)")

print("\n== (5) the gold strand's screen slant from the plan (deg; 54.97 before the roll), and MEASURED where it is alone")
for f in (115, 135, 150, 157, 170, 188, 216, 245, 254, 274):
    print(f"f{f}: plan {54.97 + roll(f):6.2f}")
print("  MEASURED (plan_qc PLAN-CUT-MATCH): f274 54.95, f275 54.83 (shot B's first frame)")

print("\n== (6) the join: band width across the f274 axis (luma > 100) at stations along it (px from the f274 centre, + = down-left)")
Y0 = luma(img(274))
yy0, xx0 = np.nonzero(Y0 > 100)
wt = Y0[yy0, xx0]
mx, my = np.average(xx0, weights=wt), np.average(yy0, weights=wt)
ev, evc = np.linalg.eigh(np.cov(np.vstack([xx0 - mx, yy0 - my]), aweights=wt))
u = evc[:, 1] if evc[1, 1] > 0 else -evc[:, 1]
n = np.array([-u[1], u[0]])
st = list(range(-100, 61, 20))
print("        " + "".join(f"{s:>7d}" for s in st))
for f in range(281, 293):
    Yf = luma(img(f))
    y1, x1 = np.nonzero(Yf > 100)
    s_ = (x1 - mx) * u[0] + (y1 - my) * u[1]
    w_ = (x1 - mx) * n[0] + (y1 - my) * n[1]
    out = []
    for s in st:
        m = np.abs(s_ - s) < 2
        out.append(f"{(w_[m].max() - w_[m].min() + 1) if m.any() else 0:7.1f}")
    print(f"f{f}: " + "".join(out))
