"""Wall colour per strand along row 90 (gold strand left out), HSV and OKLCH hue against x: render 1 vs a folder."""
import sys, colorsys, math
import numpy as np
from PIL import Image
def oklch(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    l = np.cbrt(0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2])
    m = np.cbrt(0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2])
    s = np.cbrt(0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2])
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    b = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return math.degrees(math.atan2(b, a))
def row(d, f):
    a = np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]; out = []
    for x in range(1, 319):
        if Y[90, x] > 60 and Y[90, x] >= Y[90, x - 1] and Y[90, x] > Y[90, x + 1]:
            r, g, b = a[90, x] / 255
            hh = colorsys.rgb_to_hsv(r, g, b)[0] * 360; hh = hh - 360 if hh > 300 else hh
            if hh < 33: out.append((x, hh, oklch(np.array([r, g, b]))))
    return out
for lab, d in (("render 1", sys.argv[1]), ("render 2", sys.argv[2])):
    for f in [int(x) for x in sys.argv[3].split(",")]:
        r = row(d, f); xs = np.array([q[0] for q in r]); H = np.array([q[2] for q in r]); hs = np.array([q[1] for q in r])
        k, c0 = np.polyfit(xs, H, 1); res = H - (k * xs + c0)
        th = [H[xs < 107], H[(xs >= 107) & (xs < 213)], H[xs >= 213]]
        print(f"{lab} f{f}: {len(r)} strands  OKLCH hue {H.min():.1f}..{H.max():.1f}, rms off a line {res.std():.2f}, "
              f"largest {np.abs(res).max():.2f}; span by thirds {np.ptp(th[0]):.1f} | {np.ptp(th[1]):.1f} | {np.ptp(th[2]):.1f} deg; "
              f"HSV {hs.min():.1f}..{hs.max():.1f}")
