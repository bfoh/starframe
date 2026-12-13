"""Perceived colour change across the wall (MEASURED): each strand's peak colour along row 90 (gold strand left out) in
OKLab; the colour difference dE_OK between neighbouring strands, cumulated left to right, shown as the share of the
total change reached at each tenth of the frame's width. An even gradient reaches 10 % per tenth. Also the stops."""
import sys, colorsys, math
import numpy as np
from PIL import Image
def oklab(rgb):
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    l = np.cbrt(0.4122214708 * c[0] + 0.5363325363 * c[1] + 0.0514459929 * c[2])
    m = np.cbrt(0.2119034982 * c[0] + 0.6806995451 * c[1] + 0.1073969566 * c[2])
    s = np.cbrt(0.0883024619 * c[0] + 0.2817188376 * c[1] + 0.6299787005 * c[2])
    return np.array([0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
                     1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
                     0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s])
def strands(d, f, y=90):
    a = np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]; out = []
    for x in range(1, 319):
        if Y[y, x] > 60 and Y[y, x] >= Y[y, x - 1] and Y[y, x] > Y[y, x + 1]:
            rgb = a[y, x] / 255; hh = colorsys.rgb_to_hsv(*rgb)[0] * 360; hh = hh - 360 if hh > 300 else hh
            if hh < 33: out.append((x, a[y, x].astype(int), oklab(rgb)))
    return out
for lab, d in (("render 1", "render1/frames"), ("render 2", "frames")):
    for f in (166, 188, 223):
        st = strands(d, f); xs = np.array([s[0] for s in st]); lab_ = np.array([s[2] for s in st])
        dE = np.linalg.norm(np.diff(lab_, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(dE)]) / dE.sum()
        tenths = [round(float(np.interp(t, xs / 320, cum)), 2) for t in np.arange(0.1, 1.01, 0.1)]
        left = float(np.interp(0.5, xs / 320, cum))
        print(f"{lab} f{f}: {len(st)} strands; share of the total colour change reached by each tenth of the width: {tenths}; "
              f"left half {left:.2f}, right half {1 - left:.2f}")
        if f == 188:
            print("    strand RGB at peaks, every 3rd:", [(s[0], s[1].tolist()) for s in st[::3]])
            print("    OKLab L by strand:", [round(float(v), 3) for v in lab_[:, 0]])
print("the stops (sRGB hex), OKLab dE between neighbours, and dE per unit of width as placed in render 1 and 2")
S = ["#C31A21", "#E62226", "#EE4A2D", "#F25F30", "#F77635", "#FE8F40"]
P1 = [0, 0.046, 0.4192, 0.6205, 0.8234, 1.0]; P2 = [0, 0.026, 0.2295, 0.423, 0.6902, 1.0]
L_ = [oklab(np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)])) for h in S]
for i in range(5):
    dE = float(np.linalg.norm(L_[i + 1] - L_[i]))
    print(f"   {S[i]} -> {S[i + 1]}: dE {dE:.4f} (dL {L_[i + 1][0] - L_[i][0]:+.3f}); per width r1 {dE / (P1[i + 1] - P1[i]):.3f}, r2 {dE / (P2[i + 1] - P2[i]):.3f}")
