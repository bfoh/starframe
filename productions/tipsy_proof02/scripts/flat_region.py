#!/usr/bin/env python3
"""Featureless-area proxy (pixel-based): per frame, the share of the frame covered by the LARGEST connected region
with almost no image structure (smoothed gradient below a threshold), and the number of distinct regions >= 3 % of the frame.
A frame dominated by one flat region reads as "one featureless slab".

    python3 flat_region.py 'FRAMES/f%04d.png' --first 144 --last 311 --out OUT.json [--grad 0.012]
"""
import argparse, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pattern"); ap.add_argument("--first", type=int, default=144); ap.add_argument("--last", type=int, default=311)
    ap.add_argument("--out", required=True); ap.add_argument("--grad", type=float, default=0.012); ap.add_argument("--width", type=int, default=480)
    a = ap.parse_args()
    rows = []
    for f in range(a.first, a.last + 1):
        im = Image.open(a.pattern % f).convert("L")
        h = round(im.height * a.width / im.width)
        g = np.asarray(im.resize((a.width, h), Image.BILINEAR), dtype=np.float32) / 255.0
        g = ndi.gaussian_filter(g, 1.2)
        gm = np.hypot(ndi.sobel(g, 0), ndi.sobel(g, 1)) / 8.0
        flat = ndi.binary_opening(gm < a.grad, iterations=2)
        lab, n = ndi.label(flat)
        sizes = np.bincount(lab.ravel())[1:] / lab.size if n else np.array([0.0])
        big = int(np.argmax(sizes)) + 1 if n else 0
        lum = float(g[lab == big].mean()) if n else 0.0
        rows.append({"f": f, "largest_flat": round(float(sizes.max()), 4), "largest_flat_luma": round(lum, 3),
                     "regions_ge3pct": int((sizes >= 0.03).sum()), "edge_share": round(float((gm >= a.grad).mean()), 4)})
    json.dump({"pattern": a.pattern, "grad": a.grad, "frames": rows}, open(a.out, "w"), indent=1)
    for r in rows[::6]:
        print(r["f"], r["f"] - a.first + 1, r["largest_flat"], r["largest_flat_luma"], r["regions_ge3pct"], r["edge_share"])


if __name__ == "__main__":
    main()
