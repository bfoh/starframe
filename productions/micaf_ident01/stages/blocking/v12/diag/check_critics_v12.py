"""Critics 10 and 11 on v12: their shared claims, measured. Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v12/diag/check_critics_v12.py ../stages/blocking/v12 > ../stages/blocking/v12/diag/check_critics_v12.txt
"""
import sys
import json
import math
import pathlib
import numpy as np
from PIL import Image
import micaf_plan as P

vd = pathlib.Path(sys.argv[1])
v11 = vd.parent / "v11"
W, H = 320, 180
tA = json.load(open(vd / "track_A.json"))
lg = json.load(open(vd / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
nvec = np.array([-dvec[1], dvec[0]])
y_pl = float(P.COMB_Y)
idx = {f: i for i, f in enumerate(tA["frames"])}


def img(d, f):
    return np.asarray(Image.open(d / "frames" / f"f{f:04d}.png").convert("RGB")).astype(float)


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam(f):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    c = M[:3, 3]
    fpx = tA["objects"]["CamA"]["lens"][i] / 36.0 * W
    return c, fpx, y_pl - c[1]


def V_px(f):
    """V on screen (x right, y down) from the plan: on the gold line, 1/q below the pivot along -d, in the rolled lookup
    frame; turned back by +alpha about the pivot, projected through camera A"""
    qv = P.tunnel_q(f)
    if qv <= 0:
        return None
    c, fpx, t = cam(f)
    q = qv / (P.TUNNEL_L_PX * t / fpx)
    Pl = o + ((piv - o).dot(dvec) - 1.0 / q) * dvec
    al = math.radians(roll_deg * P.comb_roll_u(f))
    dl = Pl - piv
    X = piv + np.array([dl[0] * math.cos(al) - dl[1] * math.sin(al), dl[0] * math.sin(al) + dl[1] * math.cos(al)])
    return (W / 2 + (X[0] - c[0]) * fpx / t, H / 2 - (X[1] - c[2]) * fpx / t)


print("== (1) V's path on screen (plan), px; speed px/frame")
prev = None
for f in range(196, 251, 2):
    v = V_px(f)
    if v is None:
        continue
    sp = "" if prev is None else f"  speed {math.hypot(v[0] - prev[0], v[1] - prev[1]) / 2:.1f} px/f"
    inside = 0 <= v[0] <= W and 0 <= v[1] <= H
    print(f"f{f}: V ({v[0]:7.1f}, {v[1]:7.1f}) {'in frame' if inside else 'outside'}{sp}")
    prev = v

print("\n== (2) brightness and coverage: mean luma (0-255), bottom quarter, lit share (luma > 40)")
for f in (185, 190, 196, 200, 204, 208, 212, 217, 222, 226, 230, 234, 238, 242, 246, 250, 254):
    Y = luma(img(vd, f))
    print(f"f{f}: mean {Y.mean():5.1f}  bottom quarter {Y[135:].mean():5.1f}  lit {float((Y > 40).mean()):.3f}")
for f in (217,):
    Y = luma(img(vd, f))
    vx, vy = V_px(f)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot(xx + 0.5 - vx, yy + 0.5 - vy)
    for r0, r1 in ((0, 20), (20, 40), (40, 80), (80, 400)):
        m = (r >= r0) & (r < r1)
        print(f"  f{f} ring {r0}-{r1} px from V: {int(m.sum())} px, mean luma {Y[m].mean():5.1f}, lit {float((Y[m] > 40).mean()):.3f}")
    Yu = luma(img(vd, 185))
    for r0, r1 in ((0, 20), (20, 40), (40, 80), (80, 400)):
        m = (r >= r0) & (r < r1)
        print(f"  f185 same ring: mean luma {Yu[m].mean():5.1f}, lit {float((Yu[m] > 40).mean()):.3f}")

print("\n== (3) colour either side of the horizontal through V (f217): mean RGB of lit px, bands 3-15 px above / below")
a = img(vd, 217)
Y = luma(a)
vx, vy = V_px(217)
yy, xx = np.mgrid[0:H, 0:W]
for side, xm in (("left", (xx + 0.5) < vx - 30), ("right", (xx + 0.5) > vx + 30)):
    for band, ym in (("above", (yy + 0.5 > vy - 15) & (yy + 0.5 < vy - 3)), ("below", (yy + 0.5 > vy + 3) & (yy + 0.5 < vy + 15))):
        m = xm & ym & (Y > 40)
        print(f"  {side:5s} {band}: {int(m.sum())} lit px, mean RGB {np.round(a[m].mean(0)).astype(int).tolist() if m.any() else None}")
for side, xm in (("left", (xx + 0.5) < vx - 30), ("right", (xx + 0.5) > vx + 30)):
    m = xm & (yy + 0.5 < vy - 40) & (Y > 40)
    print(f"  {side:5s} upper frame (40+ px above V): mean RGB {np.round(a[m].mean(0)).astype(int).tolist()}")
au = img(vd, 185)
for nm, xm in (("left third", xx < W / 3), ("right third", xx > 2 * W / 3)):
    m = xm & (luma(au) > 40)
    print(f"  f185 {nm}: mean RGB {np.round(au[m].mean(0)).astype(int).tolist()}")

print("\n== (4) the lower-left corner (x < 80, y > 130), f230-244")
for f in range(230, 245, 2):
    a = img(vd, f)
    Y = luma(a)
    m = np.zeros_like(Y, bool)
    m[130:, :80] = True
    lit = m & (Y > 40)
    print(f"f{f}: lit share {float(lit.sum() / m.sum()):.3f}, mean RGB {np.round(a[m].mean(0)).astype(int).tolist()}")

print("\n== (5) stillness: mean |frame change| (luma)")
def ch(f):
    return float(np.abs(luma(img(vd, f)) - luma(img(vd, f - 1))).mean())
print("  upright f183-195:", [(f, round(ch(f), 1)) for f in range(183, 196)])
print("  hold    f210-224:", [(f, round(ch(f), 1)) for f in range(210, 225)])

print("\n== (6) the join: the lit line's lower end along the f274 axis (px from the f274 centre, + = down-left), width")
Y0 = luma(img(vd, 274))
yy0, xx0 = np.nonzero(Y0 > 100)
wt = Y0[yy0, xx0]
mx, my = np.average(xx0, weights=wt), np.average(yy0, weights=wt)
ev, evc = np.linalg.eigh(np.cov(np.vstack([xx0 - mx, yy0 - my]), aweights=wt))
u = evc[:, 1] if evc[1, 1] > 0 else -evc[:, 1]
for f in range(274, 291):
    Y = luma(img(vd, f))
    yy1, xx1 = np.nonzero(Y > 100)
    s_ = (xx1 - mx) * u[0] + (yy1 - my) * u[1]
    print(f"f{f}: lower end {s_.max():6.1f}, upper end {s_.min():7.1f}, lit px {len(s_)}")

print("\n== (7) the gather: lit px (luma > 40) left / right of the gold strand (signed distance to the f274 line > 3 px)")
nn = np.array([-u[1], u[0]])
for d, f0, f1, lab in ((vd, 258, 268, "v12"), (v11, 230, 240, "v11 render 2")):
    Yr = luma(img(d, f1 + 6))
    out = []
    for f in range(f0, f1 + 1):
        Y = luma(img(d, f))
        yy1, xx1 = np.nonzero(Y > 40)
        w_ = (xx1 - mx) * nn[0] + (yy1 - my) * nn[1]
        l_, r_ = int((w_ > 3).sum()), int((w_ < -3).sum())
        out.append((f, l_, r_))
    print(f"  {lab}:", out)
