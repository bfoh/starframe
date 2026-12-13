import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, "scripts")
import plan_qc as Q

def sat_of(a):
    mx, mn = a.max(-1), a.min(-1)
    return (mx - mn) / np.maximum(mx, 1)

def tensor_excl(Y, excl):
    Ys = ndimage.gaussian_filter(Y, 1.0)
    gx, gy = ndimage.sobel(Ys, 1), ndimage.sobel(Ys, 0)
    m = np.hypot(gx, gy)
    ok = ~excl
    w = (m > max(np.percentile(m[ok], 80), 1e-6)) & ok
    ys, xs = np.nonzero(w)
    n = np.stack([gx[w], gy[w]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    wt = m[w]
    A = (n[:, :, None] * n[:, None, :] * wt[:, None, None]).sum(0)
    b = (n * ((n[:, 0] * xs + n[:, 1] * ys) * wt)[:, None]).sum(0)
    ev = np.linalg.eigvalsh(A)
    return None if ev[0] / ev[1] <= 0.02 else round(float(np.linalg.solve(A, b)[1]), 1)

def vp_y(path, k):
    Y, a = Q.luma(Image.open(path))
    m = (sat_of(a) < 0.3) & (Y > 120)
    ex = ndimage.binary_dilation(m, iterations=k) if (k and m.any()) else m
    return tensor_excl(Y, ex)

for label, d in [("v07", "stages/blocking/v07/frames"), ("xB", "stages/blocking/v08/diag/xB/frames"),
                 ("xBr(rims dark)", "stages/blocking/v08/diag/xBr/frames"), ("v07 rims dark", "stages/blocking/v08/diag/x07r/frames")]:
    for k in (2, 3, 4, 5):
        ys = [vp_y(Path(d) / f"f{f:04d}.png", k) for f in range(136, 147)]
        print(f"{label:16s} k={k}", ys)
