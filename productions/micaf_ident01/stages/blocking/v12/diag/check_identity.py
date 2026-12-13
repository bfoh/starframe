"""Compare v12 frames with v11 render 2 on the same picture: v12 frame g = v11 frame (g if g <= 188 else g - 28 for
shot A after the tunnel, g - 28 for shot B). Reports per frame: px differing by > 2 code values and the largest difference.
usage: python3 check_identity.py V12_FRAMES_DIR F1,F2,..."""
import sys
import numpy as np
from PIL import Image
d12, fr = sys.argv[1], [int(x) for x in sys.argv[2].split(",")]
V11 = "../../v11/frames"
for g in fr:
    f11 = g if g <= 188 else g - 28
    try:
        a = np.asarray(Image.open(f"{d12}/f{g:04d}.png").convert("RGB")).astype(int)
        b = np.asarray(Image.open(f"{V11}/f{f11:04d}.png").convert("RGB")).astype(int)
    except FileNotFoundError as e:
        print(g, "missing", e.filename)
        continue
    dd = np.abs(a - b).max(-1)
    print(f"v12 f{g} vs v11 f{f11}: px > 2: {int((dd > 2).sum())}, max {int(dd.max())}")
