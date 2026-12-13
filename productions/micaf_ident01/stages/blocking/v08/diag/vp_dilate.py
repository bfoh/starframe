import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, "scripts")
import plan_qc as Q

def sat_of(a):
    mx, mn = a.max(-1), a.min(-1)
    return np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)

def vp_y(path, k):
    Y, a = Q.luma(Image.open(path))
    m = (sat_of(a) < 0.3) & (Y > 120)
    if k:
        m = ndimage.binary_dilation(m, iterations=k)
    Y2 = Y.copy(); Y2[m] = 0
    _s, _c, vp, _r = Q._tensor(Y2)
    return None if vp is None else round(float(vp[1]), 1)

for label, d in [("v07", "stages/blocking/v07/frames"), ("xB", "stages/blocking/v08/diag/xB/frames"),
                 ("xBr(rims dark)", "stages/blocking/v08/diag/xBr/frames"), ("v07 rims dark", "stages/blocking/v08/diag/x07r/frames")]:
    for k in (0, 1, 2, 3):
        ys = [vp_y(Path(d) / f"f{f:04d}.png", k) for f in range(136, 147)]
        print(f"{label:16s} k={k}", ys)
