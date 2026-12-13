"""v11 critics' claims, measured (run from stages/blocking/v11). MEASURED from the pixels."""
import json, math, sys, colorsys
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, "../../../scripts")
import micaf_plan as P
def A(d, f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
def strands(Y, thr=60, mn=150):
    lab, n = ndimage.label(Y > thr); out = []
    for i in range(1, n + 1):
        vv, uu = np.nonzero(lab == i)
        if uu.size < mn: continue
        Xc = np.stack([uu - uu.mean(), vv - vv.mean()], 1).astype(float)
        _e, ev = np.linalg.eigh(Xc.T @ Xc); d = ev[:, 1]
        ang = math.degrees(math.atan2(-d[1], d[0])) % 180
        out.append((ang, uu.mean(), vv.mean(), d))
    return out
print("1. strand spacing at right angles to the strands (px), per frame: peaks along the middle row x sin(angle)")
print("   and the count of strands crossing each frame edge")
for f in (149, 150, 158, 166, 170, 174, 180, 186, 188, 194, 205, 214, 223, 226):
    a = A("frames", f); Y = lum(a)
    st = strands(Y); ang = float(np.median([s[0] for s in st]))
    row = Y[90]; pk = [x for x in range(1, 319) if row[x] > 60 and row[x] >= row[x - 1] and row[x] > row[x + 1]]
    dx = np.diff(pk); perp = dx * math.sin(math.radians(ang))
    edges = {}
    for nm, line in (("top", Y[1]), ("bottom", Y[178]), ("left", Y[:, 1]), ("right", Y[:, 318])):
        edges[nm] = sum(1 for i in range(1, len(line) - 1) if line[i] > 60 and line[i] >= line[i - 1] and line[i] > line[i + 1])
    print(f"   f{f}: angle {ang:6.2f}  strands on row 90 {len(pk):2d}  horizontal step median {np.median(dx):5.2f}  "
          f"at right angles median {np.median(perp):5.2f} (min {perp.min():5.2f} max {perp.max():5.2f})  edge crossings {edges}")
print("2. the gold strand f228-248: angle (PCA of gold px) and x where it crosses rows 30 / 90 / 150; peak luma within it")
for f in range(228, 249):
    a = A("frames", f); Y = lum(a)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    sat = (mx - mn) / np.maximum(mx, 1)
    gold = (R >= 200) & (G >= 150) & (Y > 120) & ((G - B) > 40)
    vv, uu = np.nonzero(gold)
    if uu.size < 20:
        print(f"   f{f}: gold px {uu.size}"); continue
    Xc = np.stack([uu - uu.mean(), vv - vv.mean()], 1).astype(float)
    _e, ev = np.linalg.eigh(Xc.T @ Xc); d = ev[:, 1]
    ang = math.degrees(math.atan2(-d[1], d[0])) % 180
    xs = []
    for yy in (30, 90, 150):
        r = Y[yy]; xs.append(int(np.argmax(r)) if r.max() > 100 else None)
    lit = Y > 40
    print(f"   f{f}: gold px {uu.size:4d}  angle {ang:6.2f}  x at rows 30/90/150 {xs}  lit px {int(lit.sum()):5d}  "
          f"peak luma {Y.max():5.1f}  px > 200 {int((Y > 200).sum())}")

print("3. sub-pixel spacing at right angles to the strands: luma sampled along the frame-centre normal to the strands,")
print("   peaks refined by a parabola, mean step over all strands; and the planned spacing from camera A's track")
from scipy.ndimage import map_coordinates
tA = json.load(open("track_A.json")); idx = {f: i for i, f in enumerate(tA["frames"])}
for f in (150, 158, 166, 174, 182, 186, 188, 194, 202, 210, 218, 226):
    Y = lum(A("frames", f)); ang = float(np.median([s[0] for s in strands(Y)]))
    th = math.radians(ang); nx, ny = math.sin(th), math.cos(th)        # normal to a strand at angle th (y down)
    t = np.arange(-140, 140, 0.25)
    xs, ys = 160 + t * nx, 90 + t * ny
    ok = (xs >= 0) & (xs <= 319) & (ys >= 0) & (ys <= 179)
    prof = map_coordinates(Y, [ys[ok], xs[ok]], order=1); tt = t[ok]
    pk = []
    for i in range(1, len(prof) - 1):
        if prof[i] > 60 and prof[i] >= prof[i - 1] and prof[i] > prof[i + 1]:
            a_, b_, c_ = prof[i - 1], prof[i], prof[i + 1]; den = a_ - 2 * b_ + c_
            pk.append(tt[i] + (0.25 * 0.5 * (a_ - c_) / den if den != 0 else 0))
    pk = np.array(pk); st = np.diff(pk); st = st[st < 1.6 * np.median(st)]
    M = np.array(tA["objects"]["CamA"]["matrix"][idx[f]]).reshape(4, 4); c = M[:3, 3]
    fpx = tA["objects"]["CamA"]["lens"][idx[f]] / 36 * 320; plan = P.COMB_SPACING * fpx / (P.COMB_Y - c[1])
    print(f"   f{f}: angle {ang:6.2f}  strands {len(pk):2d}  spacing mean {st.mean():5.2f} px (sd {st.std():4.2f})  planned {plan:5.2f} px")
print("4. the wall's colour at f188 (upright) in OKLCH, strand by strand along row 90 (gold strand left out)")
def oklab(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    l = 0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2]
    m = 0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2]
    s = 0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2]
    l, m, s = np.cbrt(l), np.cbrt(m), np.cbrt(s)
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a))
for f in (188, 166):
    a = A("frames", f); Y = lum(a); rows = []
    for x in range(1, 319):
        if Y[90, x] > 60 and Y[90, x] >= Y[90, x - 1] and Y[90, x] > Y[90, x + 1]:
            r, g, b = a[90, x] / 255
            hh = colorsys.rgb_to_hsv(r, g, b)[0] * 360; hh = hh - 360 if hh > 300 else hh
            if hh < 33:
                L_, C_, H_ = oklab(np.array([r, g, b])); rows.append((x, hh, L_, C_, H_))
    xs = np.array([q[0] for q in rows]); H = np.array([q[4] for q in rows]); Lk = np.array([q[2] for q in rows])
    k, c0 = np.polyfit(xs, H, 1); res = H - (k * xs + c0)
    print(f"   f{f}: {len(rows)} strands; OKLCH hue {H.min():.1f}..{H.max():.1f} deg, rms off a straight line {res.std():.2f} deg; "
          f"OKLab L {Lk.min():.3f}..{Lk.max():.3f}; by thirds hue {H[xs<107].min():.1f}-{H[xs<107].max():.1f} | "
          f"{H[(xs>=107)&(xs<213)].min():.1f}-{H[(xs>=107)&(xs<213)].max():.1f} | {H[xs>=213].min():.1f}-{H[xs>=213].max():.1f}")
    if f == 188:
        print("    (x, HSV hue, OKLab L, C, OKLCH hue) every 3rd:", [(q[0], round(q[1], 1), round(q[2], 3), round(q[3], 3), round(q[4], 1)) for q in rows[::3]])
