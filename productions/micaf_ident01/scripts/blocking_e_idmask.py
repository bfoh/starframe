#!/usr/bin/env python3
"""Direction E: the lock-up frame's brand silhouette as an alpha mask, for silhouette_compare.py.

    python3 scripts/blocking_e_idmask.py RENDER.png OUT_RGBA.png [--sat 0.35] [--val 0.20]

The reference (identity/ref/lockup_ref_1600.png) is the M's coloured faces plus the type; its two cuts are NOT part
of the silhouette (paper-white in the artwork). On E's black lock-up the faces and the type are saturated red/orange
and the cuts are near-white, so the mask is: HSV saturation >= --sat and value >= --val. Anti-aliased edges are cut at
the threshold (a coarse mask at blocking size; reported, not hidden).
"""
import sys

import numpy as np
from PIL import Image


def main():
    a = sys.argv[1:]
    src, dst = a[0], a[1]
    sat_t = float(a[a.index("--sat") + 1]) if "--sat" in a else 0.35
    val_t = float(a[a.index("--val") + 1]) if "--val" in a else 0.20
    rgb = np.asarray(Image.open(src).convert("RGB"), dtype=np.float64) / 255.0
    mx, mn = rgb.max(axis=2), rgb.min(axis=2)
    sat = np.where(mx > 1e-6, (mx - mn) / np.maximum(mx, 1e-6), 0.0)
    m = (sat >= sat_t) & (mx >= val_t)
    out = np.zeros(rgb.shape[:2] + (4,), dtype=np.uint8)
    out[..., :3] = 255
    out[..., 3] = (m * 255).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(dst)
    print(f"SF_IDMASK {dst} share {m.mean():.4f} sat>={sat_t} val>={val_t}")


if __name__ == "__main__":
    main()
