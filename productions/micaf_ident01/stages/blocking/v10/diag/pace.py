"""Mean |frame - previous frame| (code values, all channels) per frame, for several frame folders.
usage: pace.py F0 F1 LABEL=DIR [LABEL=DIR ...]"""
import sys, numpy as np
from PIL import Image
f0, f1 = int(sys.argv[1]), int(sys.argv[2])
cols = [a.split("=", 1) for a in sys.argv[3:]]
L = lambda d, f: np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
res = {}
for lab, d in cols:
    prev = L(d, f0 - 1)
    r = []
    for f in range(f0, f1 + 1):
        cur = L(d, f)
        r.append(np.abs(cur - prev).mean())
        prev = cur
    res[lab] = r
print("frame " + " ".join(f"{l:>8s}" for l, _ in cols))
for i, f in enumerate(range(f0, f1 + 1)):
    print(f"{f:5d} " + " ".join(f"{res[l][i]:8.2f}" for l, _ in cols))
for l, _ in cols:
    a = np.array(res[l]); d = np.diff(a)
    print(f"{l}: mean {a.mean():.2f}, max {a.max():.2f} at f{f0 + int(a.argmax())}, largest rise between frames {d.max():.2f} at f{f0 + 1 + int(d.argmax())}")
