"""v13 (V40 the mirror, V41 light): measured. Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v13/diag/check_v13.py ../stages/blocking/v13 > ../stages/blocking/v13/diag/check_v13.txt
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



v12d = vd.parent / "v12" / "frames"
rows = {}
for f in range(186, 252):
    Y = luma(img(f))
    aL, aR = orient(Y, 0, 90, 0, 70), orient(Y, 230, 320, 0, 70)
    rows[f] = (V_px(f), ((aL - aR + 90) % 180) - 90, aL, aR)
print("== (1) V40 the mirror: the fold f190-218 against the unfold f218-246, frame for frame about f218")
print("   t | fold: f, V (px), corner lines' difference (deg, pixels) | unfold: f, V, difference | V x drift")
for t in range(0, 29, 2):
    a, b = 218 - t, 218 + t
    va, vb = rows[a][0], rows[b][0]
    fa = "infinity" if va is None else f"({va[0]:6.1f},{va[1]:7.1f})"
    fb = "infinity" if vb is None else f"({vb[0]:6.1f},{vb[1]:7.1f})"
    dx = "" if va is None or vb is None else f"{vb[0] - va[0]:+.2f}"
    print(f"  {t:2d} | f{a}: {fa:>18s} {rows[a][1]:6.1f} | f{b}: {fb:>18s} {rows[b][1]:6.1f} | {dx}")
mx = max(abs(rows[218 - t][1] - rows[218 + t][1]) for t in range(0, 29))
print(f"   largest |fold - unfold| difference of the corner lines' difference: {mx:.2f} deg")
par_in = [f for f in range(186, 219) if abs(rows[f][1]) < 2.0]
par_out = [f for f in range(218, 252) if abs(rows[f][1]) < 2.0]
print(f"   parallel within 2 deg: way in {par_in}, way back {par_out}")

print("\n== (2) V41 light: along each upright strand, luma min / median / max (median over strands) and max/min")
def along(Y):
    col = Y.mean(0)
    pk = [x for x in range(1, 319) if col[x] > col[x - 1] and col[x] >= col[x + 1] and col[x] > 8]
    prof = np.array([Y[:, x] for x in pk])
    return len(pk), np.median(prof.min(1)), np.median(np.median(prof, 1)), np.median(prof.max(1)), np.median(prof.max(1) / np.maximum(prof.min(1), 1))
for lab, d, f in (("v12 r2 f188", v12d, 188), ("v13 f188", None, 188), ("v12 r2 f254 (rolled back)", v12d, 254),
                  ("v13 f247 (upright again)", None, 247)):
    n_, a_, b_, c_, r_ = along(luma(img(f, d)))
    print(f"  {lab:28s}: {n_} strands; min {a_:.0f}, median {b_:.0f}, max {c_:.0f}; max/min {r_:.2f}")

print("\n== (3) brightness through the act: mean luma, lit share (> 40), share of lit px at R 255; v12 r2 on v13's clock")
def v12f(g):
    return g if g <= 254 else (None if g <= 286 else g - 32)
for g in (140, 150, 160, 170, 188, 196, 204, 208, 210, 212, 214, 216, 218, 222, 230, 238, 246, 252, 262, 276, 286, 296, 306):
    Y, a = None, img(g)
    Y = luma(a)
    s13 = f"mean {Y.mean():5.1f} lit {float((Y > 40).mean()):.3f} R255 {float(((a[..., 0] >= 254) & (Y > 40)).sum() / max(1, (Y > 40).sum())):.4f}"
    h = v12f(g)
    if h is None:
        s12 = "(v12: no such frame)"
    else:
        a2 = img(h, v12d); Y2 = luma(a2)
        s12 = f"v12 f{h}: mean {Y2.mean():5.1f} lit {float((Y2 > 40).mean()):.3f}"
    print(f"  f{g}: {s13}   | {s12}")

print("\n== (4) the burst: mean luma by 20-px band of distance from V, above V (10..190 px), f206-230; plan front radius")
for f in range(206, 231, 2):
    v = V_px(f)
    Y = luma(img(f))
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot(xx + 0.5 - v[0], yy + 0.5 - v[1])
    prof = " ".join(f"{Y[(r >= r0) & (r < r0 + 20) & (yy < v[1])].mean():5.1f}" for r0 in range(10, 200, 20))
    print(f"  f{f}: front {P.tunnel_ring_r_px(f):5.1f} px, strength {P.tunnel_ring_a(f):.2f} | {prof}")

print("\n== (5) the gold strand against the wall: luma on the gold strand's centre column vs the median strand column (upright)")
for lab, d, f in (("v12 r2 f188", v12d, 188), ("v13 f188", None, 188), ("v13 f247", None, 247)):
    Y = luma(img(f, d))
    col = Y.mean(0)
    pk = [x for x in range(1, 319) if col[x] > col[x - 1] and col[x] >= col[x + 1] and col[x] > 8]
    g = max(pk, key=lambda x: col[x])
    print(f"  {lab}: gold column x {g} mean luma {col[g]:.0f}; median strand column {np.median([col[x] for x in pk]):.0f}; ratio {col[g] / np.median([col[x] for x in pk]):.2f}")

print("\n== (6) packet speed on screen (plan): m a frame x px a metre at the comb's plane (camera A)")
for f in (150, 170, 188, 200, 210, 218, 232, 246, 266, 286):
    c, fpx, t = cam(f)
    v_m = P.keys(P.COMB_PULSE_SPEED, f)
    print(f"  f{f}: {v_m:.3f} m/f = {v_m * fpx / t:5.1f} px/f; wavelength {P.COMB_PULSE[0] * fpx / t:5.1f} px; dim depth pa {P.keys(P.COMB_PULSE_A, f):.2f}")
