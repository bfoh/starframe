"""Per-frame strand measurements of the NF_01 reference (private screen recording). Every number is MEASURED from pixels.

    python3 nf_strands.py FRAMEDIR FRAMESTATS.json OUT.json

FRAMEDIR holds the upright frames r%04d.png (the recording turned 90 degrees, 832x384); FRAMESTATS.json lists
[n, t, diff, luma] for each frame. Only unique frames (diff > 0.3) are measured. The picture is cropped to
x 78..760 (683x384, 16:9) and the bottom 14 rows (the phone's home indicator) are dropped.

Per frame: luma, lit share (luma > 40), median saturation of lit px, the structure-tensor strand angle and coherence
(degrees from horizontal, 90 = vertical strands), the least-squares vanishing point of the strand lines (in picture
widths, origin top-left; None when the lines are parallel), the column-profile peak count / median width / drift for
near-vertical frames, and the hue of lit px by fifths of the picture width.
"""
import json
import sys

import numpy as np
from PIL import Image
from scipy import ndimage, signal

X0, X1, YCUT = 78, 761, 370


def load(d, n):
    a = np.asarray(Image.open(f"{d}/r{n:04d}.png").convert("RGB")).astype(float)
    return a[:YCUT, X0:X1]


def luma(a):
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


def hsv(a):
    mx, mn = a.max(2), a.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = np.maximum(mx - mn, 1e-6)
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    return h, s, mx


def tensor(Y):
    Ys = ndimage.gaussian_filter(Y, 1.0)
    gx, gy = ndimage.sobel(Ys, 1), ndimage.sobel(Ys, 0)
    m = np.hypot(gx, gy)
    w = m > np.percentile(m, 80)
    jxx, jyy, jxy = (gx * gx)[w].sum(), (gy * gy)[w].sum(), (gx * gy)[w].sum()
    th_g = 0.5 * np.degrees(np.arctan2(2 * jxy, jxx - jyy))       # gradient orientation (image y down)
    ang = (th_g + 90) % 180                                           # strand orientation, 0 = horizontal
    ang = 180 - ang if ang > 90 else ang                              # fold: report 0..90 from horizontal
    coh = float(np.hypot(jxx - jyy, 2 * jxy) / max(jxx + jyy, 1e-6))
    # signed angle for the drift of orientation (+ = strands rising to the right on screen)
    sgn = float(((-(th_g + 90)) % 180))
    # least-squares vanishing point: lines through each strong-gradient pixel, normal = gradient
    ys, xs = np.nonzero(w)
    n = np.stack([gx[w], gy[w]], 1)
    n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    wt = m[w]
    A = (n[:, :, None] * n[:, None, :] * wt[:, None, None]).sum(0)
    b = (n * ((n[:, 0] * xs + n[:, 1] * ys) * wt)[:, None]).sum(0)
    ev = np.linalg.eigvalsh(A)
    vp = None
    if ev[0] / ev[1] > 0.02:
        p = np.linalg.solve(A, b)
        res = np.sqrt((wt * (n[:, 0] * p[0] + n[:, 1] * p[1] - (n[:, 0] * xs + n[:, 1] * ys)) ** 2).sum() / wt.sum())
        vp = [round(p[0] / Y.shape[1], 3), round(p[1] / Y.shape[1], 3), round(float(res), 1)]
    return round(float(ang), 1), round(sgn, 1), round(coh, 3), vp, round(float(ev[0] / ev[1]), 4)


def main():
    d, fs, out = sys.argv[1], sys.argv[2], sys.argv[3]
    rows = [r for r in json.load(open(fs))["rows"] if r[2] is None or r[2] > 0.3]
    res, prev = [], None
    for n, t, _d, _l in rows:
        a = load(d, n)
        Y = luma(a)
        h, s, v = hsv(a)
        lit = Y > 40
        ang, sgn, coh, vp, cond = tensor(Y)
        rec = {"n": n, "t": round(t, 3), "luma": round(float(Y.mean()), 1), "lit": round(float(lit.mean()), 3),
               "sat_lit": round(float(np.median(s[lit])), 3) if lit.sum() > 50 else None,
               "angle": ang, "angle_signed": sgn, "coherence": coh, "vp_w": vp, "vp_cond": cond}
        # hue by fifths of the width (lit, saturated px)
        fifths = []
        for k in range(5):
            sl = slice(k * Y.shape[1] // 5, (k + 1) * Y.shape[1] // 5)
            m = lit[:, sl] & (s[:, sl] > 0.3)
            if m.sum() < 50:
                fifths.append(None)
                continue
            hh = np.radians(h[:, sl][m])
            fifths.append(round(float(np.degrees(np.arctan2(np.sin(hh).mean(), np.cos(hh).mean())) % 360)))
        rec["hue_fifths"] = fifths
        # column profile (middle band) for near-vertical strands
        prof = Y[int(0.25 * Y.shape[0]):int(0.75 * Y.shape[0])].mean(0)
        if ang > 80 and coh > 0.6:
            pk, pr = signal.find_peaks(prof, prominence=10)
            wd = signal.peak_widths(prof, pk, rel_height=0.5)[0] if len(pk) else []
            rec["peaks"] = int(len(pk))
            rec["peak_width_med_pctW"] = round(float(np.median(wd)) / Y.shape[1] * 100, 2) if len(pk) else None
            rec["peak_width_p90_pctW"] = round(float(np.percentile(wd, 90)) / Y.shape[1] * 100, 2) if len(pk) else None
            if prev is not None and prev[0] > 80:
                c = signal.correlate(prof - prof.mean(), prev[1] - prev[1].mean(), mode="full")
                lags = np.arange(-len(prof) + 1, len(prof))
                k = (np.abs(lags) <= 40)
                rec["drift_px"] = int(lags[k][np.argmax(c[k])])
        prev = (ang if coh > 0.6 else 0, prof)
        res.append(rec)
    json.dump(res, open(out, "w"), indent=0)
    print(len(res), "frames ->", out)


if __name__ == "__main__":
    main()
