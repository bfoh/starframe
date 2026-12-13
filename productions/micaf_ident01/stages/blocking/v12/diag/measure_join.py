"""Measure the strand -> keystone join per frame (MEASURED from the pixels).
usage: python3 measure_join.py FRAMES_DIR F0 F1 [--axis-frame F] [--thr 100]
Per frame: mean luma (0-255, Rec.709), lit px (luma > thr), peak luma, the lit band's width across the strand axis
(px, at 5 stations along it, 'top'..'bottom'), the widest width, and the tail: the length (px along the axis) of lit
pixels below the wide part where the width is <= line width + 1.5 px."""
import sys, json
import numpy as np
from PIL import Image

args = sys.argv[1:]
d, f0, f1 = args[0], int(args[1]), int(args[2])
axf = int(args[args.index("--axis-frame") + 1]) if "--axis-frame" in args else f0
thr = float(args[args.index("--thr") + 1]) if "--thr" in args else 100.0


def luma(f):
    a = np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


Y = luma(axf)
yy, xx = np.nonzero(Y > thr)
wgt = Y[yy, xx]
mx, my = np.average(xx, weights=wgt), np.average(yy, weights=wgt)
cov = np.cov(np.vstack([xx - mx, yy - my]), aweights=wgt)
ev, evec = np.linalg.eigh(cov)
u = evec[:, 1]                                  # along the strand
if u[1] < 0:
    u = -u                                      # s grows downward on screen
n = np.array([-u[1], u[0]])
ang = np.degrees(np.arctan2(-u[1], u[0])) % 180
out = {"axis_frame": axf, "centre_px": [round(mx, 2), round(my, 2)], "angle_deg_up_from_x": round(float(ang), 2),
       "thr": thr, "frames": {}}
for f in range(f0, f1 + 1):
    L = luma(f)
    yy, xx = np.nonzero(L > thr)
    rec = {"mean": round(float(L.mean()), 2), "lit_px": int(len(xx)), "peak": round(float(L.max()), 1)}
    if len(xx):
        s = (xx - mx) * u[0] + (yy - my) * u[1]
        w = (xx - mx) * n[0] + (yy - my) * n[1]
        bins = np.arange(np.floor(s.min()), np.ceil(s.max()) + 4, 4)
        widths = []
        for b0 in bins[:-1]:
            m = (s >= b0) & (s < b0 + 4)
            widths.append((b0 + 2, float(w[m].max() - w[m].min() + 1) if m.sum() else 0.0))
        ws = np.array([q[1] for q in widths])
        rec["s_range"] = [round(float(s.min()), 1), round(float(s.max()), 1)]
        rec["width_max"] = round(float(ws.max()), 1)
        rec["width_median"] = round(float(np.median(ws)), 1)
        line_w = 3.5
        wide = [q for q in widths if q[1] > line_w + 1.5]
        if wide:
            s_wide_end = max(q[0] for q in wide)
            tail = [q for q in widths if q[0] > s_wide_end and q[1] > 0]
            rec["wide_s_end"] = round(float(s_wide_end), 1)
            rec["tail_px"] = round(float(max((q[0] for q in tail), default=s_wide_end) - s_wide_end), 1)
        stations = np.linspace(s.min() + 6, s.max() - 6, 5)
        rec["width_at_5"] = [round(float(dict(widths).get(min(dict(widths), key=lambda k: abs(k - st)), 0.0)), 1)
                             for st in stations]
        rec["n_offset_mean"] = round(float(np.average(w, weights=L[yy, xx])), 2)
    out["frames"][f] = rec
print(json.dumps(out, indent=1))
