#!/usr/bin/env python3
"""Engineer the curved glyph outlines (P, S) for a modifier-free rim bevel.

    python3 engineer_outlines.py CAND_DIR [--bevel-h 0.03] [--convex 1.2] [--concave 1.0] [--res 1000]

Why (MEASURED 21 Nov 2026, stages/scout/v1_lit): with Blender's Bevel modifier the overlap clamp
reduced the P's rim bevel to 4 mm and the S's to 0 mm (T, I, Y: 600 mm), while mesh_integrity
still passed. Without the clamp the dense curved outlines self-intersected (123 / 753 pairs).

What it does: rasterises each curved glyph at RES px per cap height, rounds convex corners to
radius CONVEX*bevel (morphological opening) and concave corners to CONCAVE*bevel (closing), so the
outline's minimum radius exceeds the bevel and a per-vertex inset cannot fold. It then re-traces the
outline sub-pixel (zero level of a lightly smoothed signed distance field) and resamples it to a
uniform edge length. This is the same rounding that the T, I and Y get from their vertical-edge
bevel; the letter proportions are unchanged. Fidelity against word_clean.json is MEASURED (IoU,
max deviation away from corners) and written into the output.

Output: CAND_DIR/word_3d.json (word_clean.json with the P and S polygons replaced, plus metadata).
"""
import argparse
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from skimage import measure

CURVED = (2, 3)            # P, S in TIPSY


def cap_frame(d):
    G = [np.array(g["polys"][0], float) for g in d["glyphs"]]
    base = float(np.median([g[:, 1].min() for g in G]))
    top = float(np.median([g[:, 1].max() for g in G]))
    return base, top - base


def raster(polys, x0, y0, s, W, H):
    img = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(img)
    dr.polygon([((x - x0) * s, (y0 - y) * s) for x, y in polys[0]], fill=1)
    for h in polys[1:]:
        dr.polygon([((x - x0) * s, (y0 - y) * s) for x, y in h], fill=0)
    return np.array(img, bool)


def resample(P, step):
    P = np.vstack([P, P[:1]])
    seg = np.linalg.norm(np.diff(P, axis=0), axis=1)
    cum = np.concatenate([[0], np.cumsum(seg)])
    n = max(16, int(round(cum[-1] / step)))
    t = np.linspace(0, cum[-1], n, endpoint=False)
    return np.stack([np.interp(t, cum, P[:, 0]), np.interp(t, cum, P[:, 1])], 1)


def signed_area(P):
    return 0.5 * float(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cand_dir")
    ap.add_argument("--bevel-h", type=float, default=0.03)
    ap.add_argument("--convex", type=float, default=1.2)
    ap.add_argument("--concave", type=float, default=1.0)
    ap.add_argument("--res", type=int, default=1000, help="px per cap height")
    ap.add_argument("--step-h", type=float, default=0.010, help="resampled edge length, in cap heights")
    a = ap.parse_args()
    cd = pathlib.Path(a.cand_dir)
    d = json.load(open(cd / "word_clean.json"))
    base, cap = cap_frame(d)
    s = a.res / cap                          # px per source unit
    Rv, Rc = a.convex * a.bevel_h * a.res, a.concave * a.bevel_h * a.res   # px
    meta = {"bevel_h": a.bevel_h, "convex_radius_h": a.convex * a.bevel_h,
            "concave_radius_h": a.concave * a.bevel_h, "res_px_per_H": a.res, "step_h": a.step_h,
            "glyphs": {}}
    out = dict(d)
    out["glyphs"] = [dict(g) for g in d["glyphs"]]
    for gi in CURVED:
        polys = [np.array(p, float) for p in d["glyphs"][gi]["polys"]]
        xs = np.concatenate([p[:, 0] for p in polys]); ys = np.concatenate([p[:, 1] for p in polys])
        m = 0.1 * cap
        x0, y0 = xs.min() - m, ys.max() + m
        W = int(np.ceil((xs.max() - xs.min() + 2 * m) * s)); Hh = int(np.ceil((ys.max() - ys.min() + 2 * m) * s))
        M0 = raster(polys, x0, y0, s, W, Hh)
        # opening (rounds convex corners to Rv), then closing (rounds concave corners to Rc)
        er = ndimage.distance_transform_edt(M0) > Rv
        op = ndimage.distance_transform_edt(~er) <= Rv
        di = ndimage.distance_transform_edt(~op) <= Rc
        M = ndimage.distance_transform_edt(di) > Rc
        sdf = ndimage.distance_transform_edt(M) - ndimage.distance_transform_edt(~M)
        sdf = ndimage.gaussian_filter(sdf, 1.0)
        cs = measure.find_contours(sdf, 0.0)
        loops = []
        for c in cs:
            P = np.stack([x0 + c[:, 1] / s, y0 - c[:, 0] / s], 1)
            if np.allclose(P[0], P[-1]):
                P = P[:-1]
            if abs(signed_area(P)) < (0.01 * cap) ** 2:
                continue
            loops.append(resample(P, a.step_h * cap))
        loops.sort(key=lambda P: -abs(signed_area(P)))
        outer, holes = loops[0], loops[1:]
        if signed_area(outer) < 0:
            outer = outer[::-1]
        holes = [h if signed_area(h) < 0 else h[::-1] for h in holes]
        new = [outer] + holes
        M1 = raster([p.tolist() for p in new], x0, y0, s, W, Hh)
        iou = float((M0 & M1).sum() / (M0 | M1).sum())
        # deviation away from corners: distance of each new vertex to the old outline
        old_edges = []
        for p in polys:
            q = np.vstack([p, p[:1]])
            old_edges.append(np.stack([q[:-1], q[1:]], 1))
        E = np.concatenate(old_edges)
        def dist(pt):
            a_, b_ = E[:, 0], E[:, 1]
            ab = b_ - a_
            t = np.clip(np.sum((pt - a_) * ab, 1) / np.maximum(np.sum(ab * ab, 1), 1e-12), 0, 1)
            return float(np.min(np.linalg.norm(a_ + ab * t[:, None] - pt, axis=1)))
        dv = np.array([dist(v) for P in new for v in P]) / cap
        meta["glyphs"]["TIPSY"[gi]] = {
            "points_before": [len(p) for p in polys], "points_after": [len(p) for p in new],
            "iou_vs_clean": round(iou, 5), "deviation_h_p50": round(float(np.median(dv)), 5),
            "deviation_h_p95": round(float(np.percentile(dv, 95)), 5),
            "deviation_h_max": round(float(dv.max()), 5),
            "note": "max deviation sits at the rounded corners (expected up to ~0.41 * radius for 90 deg)"}
        out["glyphs"][gi] = dict(d["glyphs"][gi], polys=[p.tolist() for p in new])
    out["engineered"] = meta
    json.dump(out, open(cd / "word_3d.json", "w"))
    print(json.dumps(meta, indent=1))


if __name__ == "__main__":
    main()
