"""Screen-space mirror of comb_material's v12 tunnel lookup (no Blender). Per frame: the strand index field kc on the
320x180 pixel grid; strobe = |kc(f) - kc(f-1)| at a pixel, in spacings per frame (the v11 limit is 0.4, PROPOSAL), over
pixels whose local strand spacing is >= 3 px. Uses micaf_plan's own functions.
usage: python3 sim_tunnel.py [F0 F1] [--set JSON] [--png DIR]"""
import sys, json, math
import numpy as np
sys.path.insert(0, "../../../../scripts")
import micaf_plan as P
args = sys.argv[1:]
if "--set" in args:
    for k_, v_ in json.loads(args[args.index("--set") + 1]).items():
        setattr(P, k_, v_)
f0, f1 = (int(args[0]), int(args[1])) if len(args) >= 2 and args[0].isdigit() else (180, 256)
PIV = (173.69, 180 - 99.60)                    # pivot px (y up), v11 f188
S = 10.40                                       # spacing px at f188
UK = math.radians(90.0 - 35.03476)              # keystone axis angle on screen
ROLL = 35.03476
ys, xs = np.mgrid[0:180, 0:320]
X = xs + 0.5 - PIV[0]
Y = (180 - (ys + 0.5)) - PIV[1]


def field(f):
    al = math.radians(ROLL * P.comb_roll_u(f))
    ca, sa = math.cos(al), math.sin(al)
    xr, yr = X * ca + Y * sa, -X * sa + Y * ca         # lookup turned by -alpha
    u = (math.cos(UK), math.sin(UK)); n = (-u[1], u[0])
    a = xr * u[0] + yr * u[1]
    b = xr * n[0] + yr * n[1]
    qv = P.tunnel_q(f); q = qv / P.TUNNEL_L_PX; w = P.tunnel_w(f); dth = math.radians(P.TUNNEL_DTHETA)
    D = q * a + 1.0
    with np.errstate(divide="ignore", invalid="ignore"):
        th = np.arctan(np.where(np.abs(D) > 1e-9, q * b / D, np.sign(b) * 1e9))
        k1 = np.where(np.abs(D) > 1e-9, b / (S * D), 0.0)
        kc = (1 - w) * k1 + w * th / dth
        G = np.abs((1 - w) / (S * np.cos(th)) + w * q * np.cos(th) / dth) / np.abs(D)
    return kc, 1.0 / G, qv, w


rows = []
prev = None
for f in range(f0, f1 + 1):
    kc, sp, qv, w = field(f)
    if prev is not None:
        dk = np.abs(kc - prev[0])
        per = 180.0 / P.TUNNEL_DTHETA                 # with w = 1 the index wraps at the horizontal through V
        dk = np.minimum(dk, np.abs(per - dk))
        ok = (sp >= 3.0) & (prev[1] >= 3.0) & np.isfinite(dk)
        v = dk[ok]
        rows.append((f, round(qv, 3), round(w, 3), round(float(v.max()), 3) if v.size else None,
                     round(float(np.percentile(v, 99)), 3) if v.size else None, round(float(ok.mean()), 3),
                     round(float(np.median(v)), 3) if v.size else None))
    prev = (kc, sp)
print("f, tunnel_q, w, strobe max, strobe p99, share of px with spacing >= 3, strobe median")
for r in rows:
    print(*r)
mx = max(rows, key=lambda r: r[3] or 0)
print("MAX", mx)
print("SUMMARY max %.2f p99max %.2f" % (mx[3], max(r[4] for r in rows)))
md = [(r[0], r[6]) for r in rows if r[6] is not None]
print("MEDIAN peak %.3f at f%d; frames with median > 0.4: %d" % (max(m for _, m in md), max(md, key=lambda t: t[1])[0],
                                                                sum(1 for _, m in md if m > 0.4)))
