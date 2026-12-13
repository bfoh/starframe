"""V42 packets at their own speeds: each strand's packet speed on screen, MEASURED from consecutive frames, v13 against
a v14 render (and the global pan estimate both read). Run from productions/micaf_ident01/scripts:
PYTHONPATH=.:../../../lib python3 ../stages/blocking/v14/diag/check_speeds.py V14_FRAMES_DIR > OUT.txt
Per strand (parallel wall only): the luma along its centre (1-px bins); the shift along the strand that best matches
frame f+1 to frame f (correlation, parabolic sub-px), in px a frame (+ = up the strand)."""
import sys, json, math, pathlib
import numpy as np
from PIL import Image
import micaf_plan as P
from starframe import media

v14f = pathlib.Path(sys.argv[1]).resolve()
blk = pathlib.Path(__file__).resolve().parents[2]
v13 = blk / "v13"
v13f = v13 / "frames"
W, H = 320, 180
tA = json.load(open(v13 / "track_A.json"))           # camera A is the same in v13 and v14
lg = json.load(open(v13 / "blocking_log.json"))
r11 = lg["v10"]["v11"]
piv, roll_deg = np.array(r11["pivot"]), float(r11["roll_deg"])
o = np.array(lg["v10"]["gold_line"]["origin"])
dvec = np.array(lg["v10"]["gold_line"]["dir"])
nvec = np.array([-dvec[1], dvec[0]])
s_m, y_pl = float(P.COMB_SPACING), float(P.COMB_Y)
idx = {f: i for i, f in enumerate(tA["frames"])}


def luma(p):
    a = np.asarray(Image.open(p).convert("RGB")).astype(float)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def cam(f):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    return M[:3, 3], tA["objects"]["CamA"]["lens"][i] / 36.0 * W, y_pl - M[1, 3]


def wall(f):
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


def profiles(Y, f):
    k, dist, a = wall(f)
    out = {}
    for kk in np.unique(k):
        if kk == 0:
            continue
        m = (k == kk) & (dist <= 0.5)
        if m.sum() < 80:
            continue
        b = np.floor(a[m]).astype(int)
        q = np.unique(b)
        out[int(kk)] = (q, np.array([Y[m][b == x].mean() for x in q]))
    return out


def shift(p0, p1, maxlag=30):
    (q0, y0), (q1, y1) = p0, p1
    lo, hi = max(q0[0], q1[0]), min(q0[-1], q1[-1])
    g = np.arange(lo, hi + 1)
    a_ = np.interp(g, q0, y0); b_ = np.interp(g, q1, y1)
    a_, b_ = a_ - a_.mean(), b_ - b_.mean()
    n = len(g)
    cc = np.array([np.dot(a_[max(0, -L):n - max(0, L)], b_[max(0, L):n + min(0, L)]) for L in range(-maxlag, maxlag + 1)])
    i = int(np.argmax(cc))
    d = 0.0
    if 0 < i < len(cc) - 1:
        den = cc[i - 1] - 2 * cc[i] + cc[i + 1]
        d = 0.5 * (cc[i - 1] - cc[i + 1]) / den if den else 0.0
    return i - maxlag + d, cc[i] / (np.linalg.norm(a_) * np.linalg.norm(b_) + 1e-9)


def grey(p):
    im = Image.open(p).convert("L")
    return np.asarray(im.resize((192, 108), Image.BILINEAR)).astype(float) / 255.0


have = sorted(int(p.stem[1:]) for p in v14f.glob("f*.png"))
if len(sys.argv) > 2:                      # optional frame ranges "a-b,c-d" (parallel-wall frames only)
    keep = set()
    for r in sys.argv[2].split(","):
        a_, b_ = (int(x) for x in r.split("-"))
        keep |= set(range(a_, b_ + 1))
    have = [f for f in have if f in keep]
pairs = [f for f in have if f + 1 in have]
print("frame pair | plan speed (px/f) | per-strand packet speed, px a frame: median [10th..90th pct] (spread = 90th/10th)"
      " | global pan estimate (%W/s)")
for f in pairs:
    c, fpx, t = cam(f)
    plan = P.keys(P.COMB_PULSE_SPEED, f + 1) * fpx / t
    row = []
    for lab, d in (("v13", v13f), ("v14", v14f)):
        Pa, Pb = profiles(luma(d / f"f{f:04d}.png"), f), profiles(luma(d / f"f{f + 1:04d}.png"), f + 1)
        sp = [shift(Pa[kk], Pb[kk])[0] for kk in Pa if kk in Pb]
        sp = np.array(sp)
        dx, dy, pk = media.phase_shift(grey(d / f"f{f:04d}.png"), grey(d / f"f{f + 1:04d}.png"))
        pan = math.hypot(dx, dy) / 192 * 100 * 24
        row.append(f"{lab} {np.median(sp):5.1f} [{np.percentile(sp, 10):5.1f}..{np.percentile(sp, 90):5.1f}] "
                   f"x{np.percentile(sp, 90) / max(np.percentile(sp, 10), 0.1):4.2f} pan {pan:5.1f}")
    print(f"f{f}-{f + 1} | {plan:5.1f} | " + " | ".join(row))
