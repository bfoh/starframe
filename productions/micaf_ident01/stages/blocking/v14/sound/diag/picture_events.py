"""Per-frame picture statistics of blocking v14, to place sound cues on measured events.
python3 sound/diag/picture_events.py frames > sound/diag/picture_events.txt"""
import sys, pathlib
import numpy as np
from PIL import Image
d = pathlib.Path(sys.argv[1])
fs = sorted(d.glob("f*.png"))
prev = None
print("frame  t(s)   mean   p99   lit>40  diff  sat")
for p in fs:
    f = int(p.stem[1:])
    a = np.asarray(Image.open(p).convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    mx, mn = a.max(2), a.min(2)
    sat = float(((mx - mn) / np.maximum(mx, 1))[Y > 40].mean()) if (Y > 40).any() else 0.0
    dif = 0.0 if prev is None else float(np.abs(Y - prev).mean())
    print(f"{f:4d} {(f - 1) / 24:6.3f} {Y.mean():6.2f} {np.percentile(Y, 99):6.1f} {float((Y > 40).mean()):7.4f} {dif:6.2f} {sat:5.2f}")
    prev = Y
