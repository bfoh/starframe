"""Checks of the v08 critics' claims against the frames (MEASURED). python3 v08/diag/critic_checks.py VDIR"""
import sys, colorsys
import numpy as np
from PIL import Image
sys.path.insert(0, "../../scripts")
import plan_qc as Q

V = sys.argv[1]

def load(f):
    a = np.asarray(Image.open(f"{V}/frames/f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    return a, Y, (mx - mn) / np.maximum(mx, 1)

# 1. the gather: where the lit px sit across the strands, relative to the lone strand's line at f196
a, Y, s = load(196)
ys, xs = np.nonzero(Y > 40)
c = np.cov(np.stack([xs, ys]))
w, v = np.linalg.eigh(c); d = v[:, 1]; n = np.array([-d[1], d[0]])
x0 = np.array([xs.mean(), ys.mean()])
print(f"[gather] lone strand at f196: direction {np.degrees(np.arctan2(-d[1], d[0])):.1f} deg, through ({x0[0]:.0f},{x0[1]:.0f})")
for f in range(182, 199):
    a, Y, s = load(f)
    ys, xs = np.nonzero(Y > 40)
    off = (np.stack([xs, ys], 1) - x0) @ n
    if len(off) == 0:
        continue
    q = np.percentile(np.abs(off), [50, 90, 99])
    # gold-ish px: hue 25-45 deg, sat 0.3-0.75, luma > 120
    hsv = np.array([colorsys.rgb_to_hsv(*(p / 255)) for p in a[ys, xs][:: max(1, len(ys) // 4000)]])
    print(f"  f{f}: lit {len(off):5d} px; |offset from the lone line| median {q[0]:5.1f}, p90 {q[1]:5.1f}, p99 {q[2]:5.1f} px;"
          f" offset range {off.min():6.1f}..{off.max():6.1f}")

# 2. the rims' V apex vs the strands' meeting point, f138-150
print("[crossing] near-white px count; their own LS intersection (the rims' V); strands' point (amended)")
for f in range(138, 151):
    a, Y, s = load(f)
    wm = (s < 0.3) & (Y > 120)
    Yw = np.where(wm, Y, 0.0)
    _s, _c, vpw, _r = Q._tensor(Yw) if wm.sum() > 60 else (0, 0, None, 0)
    from scipy import ndimage
    ex = ndimage.binary_dilation(wm, iterations=3) if wm.any() else wm
    _s, _c, vp, _r = Q._tensor(Y, exclude=ex)
    print(f"  f{f}: white px {int(wm.sum()):5d}; rims' V point {None if vpw is None else (round(vpw[0]), round(vpw[1]))};"
          f" strands {None if vp is None else (round(vp[0]), round(vp[1], 1))}; mean luma {Y.mean():.1f};"
          f" mean |dY| {np.abs(Y - load(f - 1)[1]).mean():.1f}")

# 3. luma through the burst
print("[burst] mean luma f143-163:", [round(float(load(f)[1].mean()), 1) for f in range(143, 164, 2)])

# 4. f17-21 hue of the hairline (px with luma > 60)
for f in range(17, 22):
    a, Y, s = load(f)
    m = Y > 60
    if m.sum():
        r, g, b = (a[m].mean(0) / 255)
        h, ss, vv = colorsys.rgb_to_hsv(r, g, b)
        print(f"[hairline] f{f}: {int(m.sum())} px, mean RGB {tuple(int(x) for x in a[m].mean(0))}, hue {h * 360:.0f} deg, sat {ss:.2f}")

# 5. faces: solid share left vs right of the cut's centre (x 160), f126-140
print("[faces] solid share left | right (7x7 var < 30, sat > 0.4, luma > 60)")
from scipy import ndimage
for f in range(126, 141, 2):
    a, Y, s = load(f)
    m1 = ndimage.uniform_filter(Y, 7); m2 = ndimage.uniform_filter(Y * Y, 7)
    solid = ((m2 - m1 * m1) < 30) & (s > 0.4) & (Y > 60)
    print(f"  f{f}: {solid[:, :160].mean():.3f} | {solid[:, 160:].mean():.3f}")
