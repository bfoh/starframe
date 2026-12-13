"""Critic 13's claims on v13, measured. Run from productions/micaf_ident01/scripts:
PYTHONPATH=. python3 ../stages/blocking/v13/diag/check_critic13.py ../stages/blocking/v13 > ../stages/blocking/v13/diag/check_critic13.txt
"""
import sys, json, math, pathlib
import numpy as np
from PIL import Image
import micaf_plan as P

vd = pathlib.Path(sys.argv[1]).resolve()
v12 = vd.parent / "v12" / "frames"
nopk = vd / "diag" / "nopk" / "frames"
W, H = 320, 180
tA = json.load(open(vd / "track_A.json"))
lg = json.load(open(vd / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
nvec = np.array([-dvec[1], dvec[0]])
s_m, y_pl = float(P.COMB_SPACING), float(P.COMB_Y)
idx = {f: i for i, f in enumerate(tA["frames"])}


def img(f, d=None):
    return np.asarray(Image.open((d or vd / "frames") / f"f{f:04d}.png").convert("RGB")).astype(float)


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam(f):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    return M[:3, 3], tA["objects"]["CamA"]["lens"][i] / 36.0 * W, y_pl - M[1, 3]


def V_px(f):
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


def wall(f):
    """parallel wall (no tunnel): per px the strand index k, distance to its centre (px), position along it (px)"""
    c, fpx, t = cam(f)
    uu, vv = np.meshgrid(np.arange(W) + 0.5, np.arange(H) + 0.5)
    X = c[0] + t * (uu - W / 2) / fpx
    Z = c[2] - t * (vv - H / 2) / fpx
    al = math.radians(roll_deg * P.comb_roll_u(f))
    dx, dz = X - piv[0], Z - piv[1]
    X, Z = piv[0] + dx * math.cos(al) + dz * math.sin(al), piv[1] - dx * math.sin(al) + dz * math.cos(al)
    v = (X - o[0]) * nvec[0] + (Z - o[1]) * nvec[1]
    a = ((X - o[0]) * dvec[0] + (Z - o[1]) * dvec[1]) * fpx / t
    k = np.round(v / s_m)
    return k, np.abs(v - k * s_m) * fpx / t, a


def strands(f, d=None):
    """per strand k != 0 crossing the frame: luma along its centre (2-px bins)"""
    Y = luma(img(f, d))
    k, dist, a = wall(f)
    out = {}
    for kk in np.unique(k):
        if kk == 0:
            continue
        m = (k == kk) & (dist <= 0.5)
        if m.sum() < 60:
            continue
        b = np.floor(a[m] / 2).astype(int)
        prof = np.array([Y[m][b == q].mean() for q in np.unique(b)])
        out[int(kk)] = prof
    return out


print("== (1) packets: are neighbouring strands out of step? (upright wall, each strand's luma along its centre)")
for lab, f in (("v13 f188", 188), ("v13 f247", 247)):
    S = strands(f)
    ks = sorted(S)
    best, z0 = [], []
    for k1, k2 in zip(ks[:-1], ks[1:]):
        if k2 != k1 + 1:
            continue
        a_, b_ = S[k1], S[k2]
        n = min(len(a_), len(b_))
        a_, b_ = a_[:n] - a_[:n].mean(), b_[:n] - b_[:n].mean()
        cc = {L: float(np.dot(a_[max(0, L):n + min(0, L)], b_[max(0, -L):n - max(0, L)]) /
                       (np.linalg.norm(a_) * np.linalg.norm(b_) + 1e-9)) for L in range(-21, 22)}
        Lb = max(cc, key=cc.get)
        best.append(Lb * 2)
        z0.append(cc[0])
    print(f"  {lab}: {len(best)} neighbour pairs; correlation at zero offset median {np.median(z0):+.2f} "
          f"(range {min(z0):+.2f}..{max(z0):+.2f}); best-matching offset along the strand (px): {best}")
    # the head of each strand: position (px along) of its brightest bin, mod the packet wavelength
    c, fpx, t = cam(f)
    lam = P.COMB_PULSE[0] * fpx / t
    heads = [round(float((np.argmax(S[k]) * 2) % lam), 0) for k in ks]
    print(f"    brightest point along each strand, mod the packet spacing ({lam:.0f} px), strands left to right: {heads}")

print("\n== (2) 'strands broken into dashes': share of each strand's length below luma 40 / 25 (median over strands)")
for lab, f, d in (("v12 r2 f188 (no packets)", 188, v12), ("v13 f188", 188, None), ("v13 f247", 247, None),
                  ("v13 f256", 256, None), ("v13 f262", 262, None), ("same script, packets off, f262", 262, nopk)):
    S = strands(f, d)
    lo40 = [float((p < 40).mean()) for p in S.values()]
    lo25 = [float((p < 25).mean()) for p in S.values()]
    mn = [float(p.min()) for p in S.values()]
    mx = [float(p.max()) for p in S.values()]
    print(f"  {lab:32s}: {len(S)} strands; below 40: {np.median(lo40):.2f}, below 25: {np.median(lo25):.2f}; "
          f"min {np.median(mn):.0f}, max {np.median(mx):.0f} (medians)")

print("\n== (3) the point V, every frame (plan; y down, 180 = bottom edge); dy = its move from the frame before")
prev = None
for f in list(range(198, 216)) + list(range(220, 241)):
    v = V_px(f)
    if v is None:
        print(f"  f{f}: at infinity"); prev = None; continue
    dy = "" if prev is None else f"dy {v[1] - prev[1]:+7.1f}"
    vis = "in frame" if v[1] <= H else "below the frame"
    print(f"  f{f}: V ({v[0]:6.1f}, {v[1]:8.1f}) {dy} {vis}")
    prev = v

print("\n== (4) the burst, every frame: mean luma, mean |change| from the frame before, and mean luma by distance from V")
print("   (above V, 15-px bands from 0 to 180 px)")
pY = None
for f in range(204, 220):
    Y = luma(img(f))
    v = V_px(f)
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.hypot(xx + 0.5 - v[0], yy + 0.5 - v[1])
    prof = " ".join(f"{Y[(r >= r0) & (r < r0 + 15) & (yy < v[1])].mean():4.0f}" if ((r >= r0) & (r < r0 + 15) & (yy < v[1])).any() else "   -"
                    for r0 in range(0, 180, 15))
    ch = "" if pY is None else f"{np.abs(Y - pY).mean():5.1f}"
    print(f"  f{f}: mean {Y.mean():5.1f} change {ch:>5s} | V y {v[1]:6.1f} | {prof}")
    pY = Y

print("\n== (5) the gather: v13 against v12 render 2 32 frames earlier (same plan, camera A slightly different)")
for g in range(280, 307, 2):
    a, b = luma(img(g)), luma(img(g - 32, v12))
    print(f"  v13 f{g} vs v12 f{g - 32}: mean luma {a.mean():5.1f} / {b.mean():5.1f}; lit (> 40) {float((a > 40).mean()):.3f} / "
          f"{float((b > 40).mean()):.3f}; mean |diff| {np.abs(a - b).mean():5.2f}")

print("\n== (6) the line after the cut: its two ends along its own axis (lit px luma > 60), v13 f305-322 and v12 f273-290")
for lab, d, f0 in (("v13", vd / "frames", 305), ("v12 r2", v12, 273)):
    Y0 = luma(img(f0 + 1, d))
    yy, xx = np.nonzero(Y0 > 60)
    mx_, my_ = xx.mean(), yy.mean()
    cv = np.cov(np.vstack([xx - mx_, yy - my_]))
    u = np.linalg.eigh(cv)[1][:, 1]
    if u[1] < 0:
        u = -u
    print(f"  {lab}: axis from f{f0 + 1}; s = px along the axis, + = down the screen; 'edge' = the end px touches the frame's edge")
    for f in range(f0, f0 + 18):
        Y = luma(img(f, d))
        yy, xx = np.nonzero(Y > 60)
        s = (xx - mx_) * u[0] + (yy - my_) * u[1]
        i0, i1 = np.argmin(s), np.argmax(s)
        e0 = "edge" if yy[i0] in (0, H - 1) or xx[i0] in (0, W - 1) else ""
        e1 = "edge" if yy[i1] in (0, H - 1) or xx[i1] in (0, W - 1) else ""
        print(f"    f{f}: upper end {s.min():7.1f} {e0:4s} lower end {s.max():7.1f} {e1:4s} lit px {len(s)}")

print("\n== (7) the roll: the gold strand's angle (deg from horizontal, gold px R >= 230, G >= 175, luma > 120, principal")
print("   axis), the roll out f150+t against the roll back f286-t (the same curve reversed in the plan)")
def gold_ang(f):
    a = img(f)
    m = (a[..., 0] >= 230) & (a[..., 1] >= 175) & (luma(a) > 120)
    yy, xx = np.nonzero(m)
    e = np.linalg.eigh(np.cov(np.vstack([xx - xx.mean(), yy - yy.mean()])))[1][:, 1]
    return (math.degrees(math.atan2(-e[1], e[0])) + 180) % 180
mx = 0.0
for t in range(0, 39, 3):
    a_, b_ = gold_ang(150 + t), gold_ang(286 - t)
    mx = max(mx, abs(a_ - b_))
    print(f"  t {t:2d}: f{150 + t} {a_:6.2f} | f{286 - t} {b_:6.2f} | plan {54.97 + roll_deg * P.comb_roll_u(150 + t):6.2f}")
print(f"  largest difference out / back (every 3rd frame): {mx:.2f} deg; the gather starts f{P.COMB_GATHER[0]}, the roll ends f{P.COMB_ROLL[3]}")
