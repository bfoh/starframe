"""PLAN-JOIN-TAIL's own measure (plan_qc v12_checks) on any frames, with where the thin part sits.

Usage: python3 check_tail.py FRAMES_DIR CUT [LABEL_OFFSET]
Axis from frame CUT-1 (the line before the cut). For CUT .. CUT+16: per 4-px station along the axis the band's width
(luma > 100); wide = > 2 x 4.9 px; the thin run (<= 6.4 px) past the wide part at each end, with its length (px), its
end ('low' = toward the bottom-left, s < 0) and the mean luma of the thin run. LABEL_OFFSET shifts printed frame numbers
(e.g. 28 prints v11 frames on v12's clock).
"""
import sys
import pathlib
import numpy as np
from PIL import Image

fp, cut = pathlib.Path(sys.argv[1]), int(sys.argv[2])
off = int(sys.argv[3]) if len(sys.argv) > 3 else 0


def Yf(f):
    a = np.asarray(Image.open(fp / f"f{f:04d}.png").convert("RGB")).astype(float)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


Y0 = Yf(cut - 1)
yy, xx = np.nonzero(Y0 > 100)
wt = Y0[yy, xx]
mx, my = np.average(xx, weights=wt), np.average(yy, weights=wt)
ev, evc = np.linalg.eigh(np.cov(np.vstack([xx - mx, yy - my]), aweights=wt))
u = evc[:, 1] if evc[1, 1] > 0 else -evc[:, 1]          # u points down the screen (bottom-left of the slant)
n = np.array([-u[1], u[0]])
line_w = 4.9
for f in range(cut, cut + 17):
    if not (fp / f"f{f:04d}.png").exists():
        continue
    Y = Yf(f)
    yy, xx = np.nonzero(Y > 100)
    if len(xx) < 20:
        continue
    s_ = (xx - mx) * u[0] + (yy - my) * u[1]
    w_ = (xx - mx) * n[0] + (yy - my) * n[1]
    prof = []
    for b0 in np.arange(np.floor(s_.min()), np.ceil(s_.max()) + 4, 4):
        m_ = (s_ >= b0) & (s_ < b0 + 4)
        if m_.sum():
            prof.append((b0 + 2, float(w_[m_].max() - w_[m_].min() + 1)))
    wide = [q[0] for q in prof if q[1] > 2 * line_w]
    msg = f"f{f + off}: widest {max(q[1] for q in prof):.1f} px"
    if wide:
        lo = [q for q in prof if q[0] < min(wide) and q[1] <= line_w + 1.5]
        hi = [q for q in prof if q[0] > max(wide) and q[1] <= line_w + 1.5]
        e_lo = (min(wide) - min(q[0] for q in lo)) if lo else 0.0
        e_hi = (max(q[0] for q in hi) - max(wide)) if hi else 0.0
        # u's sign: report which screen end each run is at (y grows downward; the end with larger y is 'low')
        end_lo = "low" if u[1] < 0 else "high"
        end_hi = "high" if end_lo == "low" else "low"
        msg += f"; thin past the wide part: {e_lo:.0f} px at the {end_lo} end, {e_hi:.0f} px at the {end_hi} end"
        flag = max(e_lo, e_hi) >= 8
        msg += "  <- counted" if flag else ""
    print(msg)
