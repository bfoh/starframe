#!/usr/bin/env python3
"""Photosensitivity PROXY (not a certified PSE test): frame-mean relative luminance (linear sRGB), whole frame and
each quarter. A transition is a swing of >= 0.1 relative luminance with the darker state < 0.8; a flash is a pair of
opposing transitions. Reports the most transitions inside any 1 s window and the peak luminance.

    python3 pse_proxy.py FRAMEDIR [FPS]
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image


def lin(c):
    c = c / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def transitions(s, thr=0.1):
    out, ref, i_ref, dirn = [], s[0], 0, 0
    for i, v in enumerate(s):
        if dirn >= 0 and v < ref - thr and min(v, ref) < 0.8 and dirn != -1:
            out.append(i); dirn = -1; ref = v
        elif dirn <= 0 and v > ref + thr and min(v, ref) < 0.8 and dirn != 1:
            out.append(i); dirn = 1; ref = v
        elif (dirn == 1 and v > ref) or (dirn == -1 and v < ref) or dirn == 0 and abs(v - ref) < thr:
            ref = v if dirn != 0 else ref
    return out


def main(d, fps=24):
    fr = sorted(pathlib.Path(d).glob("f*.png"))
    rows = []
    for p in fr:
        Y = lin(np.asarray(Image.open(p).convert("RGB")).astype(float)) @ [0.2126, 0.7152, 0.0722]
        h, w = Y.shape
        rows.append([Y.mean(), Y[:h // 2, :w // 2].mean(), Y[:h // 2, w // 2:].mean(), Y[h // 2:, :w // 2].mean(),
                     Y[h // 2:, w // 2:].mean()])
    R = np.array(rows)
    worst = 0
    for k in range(R.shape[1]):
        tr = transitions(list(R[:, k]))
        for a in range(len(R)):
            worst = max(worst, sum(1 for t in tr if a <= t < a + fps))
    pk = int(np.argmax(R[:, 0]))
    res = {"max_transitions_in_any_1s": worst, "peak_mean_rel_lum": round(float(R[pk, 0]), 3),
           "peak_frame": int(fr[pk].stem[1:]), "note": "proxy only, not a certified PSE analysis"}
    print(json.dumps(res))
    return res


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 24)
