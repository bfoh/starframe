"""A3 proposal (Director, 22 Nov 2026): a smoothed alternative of the curved glyph outlines (P, S) of the C2 master,
written to a SEPARATE file. The master word_3d.json is read in place and never written.

    python3 smooth_outlines.py OUT_DIR [--tol-h 0.0006] [--step-h 0.005]

Method: periodic smoothing spline (scipy splprep, per=1) through each outline of P and S, with smoothing factor
s = n * tol^2 (tol = target rms deviation, in cap heights), re-sampled at a uniform arc step. T, I, Y (straight
n-gons, 4-9 points) are copied unchanged. Reports per outline: deviation from the master (both directions, in cap
heights and in metres at H = 20 m), high-frequency curvature noise before/after, and filled-area IoU at 4000 px/H.
"""
import argparse
import json
import pathlib

import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import splev, splprep
from scipy.spatial import cKDTree

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "lib" / "starframe").is_dir())
MASTER = ROOT / "productions/tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED/word_3d.json"
NAMES = "TIPSY"
H_M = 20.0


def hf_noise(r, k=9):
    seg = np.roll(r, -1, 0) - r
    a = np.arctan2(seg[:, 1], seg[:, 0])
    t = np.degrees((np.roll(a, -1) - a + np.pi) % (2 * np.pi) - np.pi)
    pad = np.concatenate([t[-k:], t, t[:k]])
    sm = np.convolve(pad, np.ones(k) / k, mode="same")[k:-k]
    return float(np.sqrt(((t - sm) ** 2).mean())), float(np.percentile(abs(t - sm), 95))


def densify(r, step):
    out = []
    for a, b in zip(r, np.roll(r, -1, 0)):
        n = max(1, int(np.ceil(np.linalg.norm(b - a) / step)))
        out += [a + (b - a) * k / n for k in range(n)]
    return np.array(out)


def deviation(a, b, cap):
    """Symmetric point-to-polyline deviation via dense sampling (step cap/20000)."""
    da, db = densify(a, cap / 20000), densify(b, cap / 20000)
    d1 = cKDTree(db).query(da)[0]
    d2 = cKDTree(da).query(db)[0]
    d = np.concatenate([d1, d2]) / cap
    return {"p50_h": float(np.median(d)), "p95_h": float(np.percentile(d, 95)), "max_h": float(d.max())}


def smooth(r, tol, step):
    x, y = r[:, 0], r[:, 1]
    tck, u = splprep([np.append(x, x[0]), np.append(y, y[0])], s=len(r) * tol ** 2, per=1)
    fine = np.array(splev(np.linspace(0, 1, 20000, endpoint=False), tck)).T
    seg = np.linalg.norm(np.roll(fine, -1, 0) - fine, axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])[:-1]
    n = max(8, int(round(seg.sum() / step)))
    idx = np.searchsorted(s, np.linspace(0, seg.sum(), n, endpoint=False))
    return fine[np.clip(idx, 0, len(fine) - 1)]


def inset_crossings(r, bw, hole=False):
    """Self-intersections of the bevel's inner ring (the outline inset by bw with the same mitred offset as
    p02_scene.solid_rim). A crossing makes Blender's cap fill fill the wrong region (C2_smooth_v1: the S's bays were
    filled, VERIFIED 22 Nov 2026), so a proposal is only valid with 0 crossings."""
    ccw = np.sum(r[:, 0] * np.roll(r[:, 1], -1) - np.roll(r[:, 0], -1) * r[:, 1]) > 0
    P = r if ccw != hole else r[::-1]          # as solid_rim: outer CCW, holes CW (left normal into material)
    e = np.roll(P, -1, 0) - P
    e /= np.linalg.norm(e, axis=1)[:, None]
    nl = np.stack([-e[:, 1], e[:, 0]], 1)
    na = np.roll(nl, 1, 0)
    md = na + nl
    md /= np.linalg.norm(md, axis=1)[:, None]
    Q = P + md * (bw / np.clip(np.sum(md * na, 1), 0.25, None))[:, None]
    A, B = Q, np.roll(Q, -1, 0)
    n, hits = len(Q), 0
    for i in range(n):
        p0, rr = A[i], B[i] - A[i]
        s_ = B - A
        den = rr[0] * s_[:, 1] - rr[1] * s_[:, 0]
        with np.errstate(divide="ignore", invalid="ignore"):
            t = ((A[:, 0] - p0[0]) * s_[:, 1] - (A[:, 1] - p0[1]) * s_[:, 0]) / den
            u = ((A[:, 0] - p0[0]) * rr[1] - (A[:, 1] - p0[1]) * rr[0]) / den
        ok = (abs(den) > 1e-15) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9)
        idx = np.nonzero(ok)[0]
        idx = idx[(abs(idx - i) > 1) & (abs(idx - i) < n - 1) & (idx > i)]
        hits += len(idx)
    return hits


def local_radius(P):
    """Circumradius through each vertex and its neighbours (file units)."""
    a, b, c = np.roll(P, 1, 0), P, np.roll(P, -1, 0)
    ab, bc, ca = (np.linalg.norm(b - a, axis=1), np.linalg.norm(c - b, axis=1), np.linalg.norm(a - c, axis=1))
    cross = np.abs((b - a)[:, 0] * (c - a)[:, 1] - (b - a)[:, 1] * (c - a)[:, 0])
    return np.where(cross > 1e-15, ab * bc * ca / (2 * np.maximum(cross, 1e-15)), np.inf)


def keep_corners(r, s, r_keep, margin=2):
    """Use the smoothed points along the traced curves, but the MASTER's own vertices in its engineered rounded
    corners (local radius < r_keep, plus `margin` neighbours): the corners were already designed as clean arcs, and
    re-fitting them tightened two S corners below the bevel inset (C2_smooth_v1, VERIFIED)."""
    n = len(r)
    corner = local_radius(r) < r_keep
    for _ in range(margin):
        corner = corner | np.roll(corner, 1) | np.roll(corner, -1)
    if not corner.any():
        return s
    k = cKDTree(r).query(s)[1]                    # nearest master vertex of each smoothed point
    out, emitted = [], set()
    for p, ki in zip(s, k):
        if not corner[ki]:
            out.append(p)
            continue
        # emit the whole corner run containing ki once, in master order
        j0 = ki
        while corner[(j0 - 1) % n] and (j0 - 1) % n != ki:
            j0 = (j0 - 1) % n
        if j0 in emitted:
            continue
        emitted.add(j0)
        j = j0
        while corner[j % n]:
            out.append(r[j % n])
            j += 1
            if j - j0 >= n:
                break
    return np.array(out)


def raster(polys, bbox, px_per_unit):
    x0, y0, x1, y1 = bbox
    W, H = int((x1 - x0) * px_per_unit) + 4, int((y1 - y0) * px_per_unit) + 4
    im = Image.new("L", (W, H), 0)
    dr = ImageDraw.Draw(im)
    for k, p in enumerate(polys):
        pts = [((x - x0) * px_per_unit + 2, (y1 - y) * px_per_unit + 2) for x, y in p]
        dr.polygon(pts, fill=0 if k > 0 else 255)
    return np.asarray(im) > 127


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--tol-h", type=float, default=0.0006, help="target rms deviation, in cap heights")
    ap.add_argument("--step-h", type=float, default=0.005, help="output vertex spacing, in cap heights")
    ap.add_argument("--keep-corners-h", type=float, default=0.0,
                    help="keep the master's vertices where its local radius < this (cap heights); 0 = off")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    d = json.load(open(MASTER))
    ys = [p[1] for g in d["glyphs"] for poly in g["polys"] for p in poly]
    cap = max(ys) - min(ys)                       # file units per cap height
    rep = {"master": str(MASTER), "master_sha256": d.get("source_sha256"), "tol_h": a.tol_h, "step_h": a.step_h,
           "keep_corners_h": a.keep_corners_h,
           "cap_units": cap, "glyphs": {}}
    new = json.loads(json.dumps(d))
    for gi, name in enumerate(NAMES):
        if name not in "PS":
            continue
        polys_new, gr = [], []
        for j, poly in enumerate(d["glyphs"][gi]["polys"]):
            r = np.asarray(poly, float)
            s = smooth(r, a.tol_h * cap, a.step_h * cap)
            if a.keep_corners_h > 0:
                s = keep_corners(r, s, a.keep_corners_h * cap)
            # keep the master's orientation (outer vs hole winding)
            if True:
                area_r = 0.5 * np.sum(r[:, 0] * np.roll(r[:, 1], -1) - np.roll(r[:, 0], -1) * r[:, 1])
                area_s = 0.5 * np.sum(s[:, 0] * np.roll(s[:, 1], -1) - np.roll(s[:, 0], -1) * s[:, 1])
                if np.sign(area_r) != np.sign(area_s):
                    s = s[::-1]
            polys_new.append(s.tolist())
            dev = deviation(r, s, cap)
            n0, n1 = hf_noise(r), hf_noise(s)
            bw = d.get("engineered", {}).get("bevel_h", 0.03) * cap
            gr.append({"poly": j, "points_master": len(r), "points_smooth": len(s), "deviation": dev,
                       "bevel_inset_crossings": [inset_crossings(r, bw, j > 0), inset_crossings(s, bw, j > 0)],
                       "deviation_m_at_H20": {k.replace("_h", "_m"): v * H_M for k, v in dev.items()},
                       "hf_curvature_noise_deg_rms": [n0[0], n1[0]], "hf_curvature_noise_deg_p95": [n0[1], n1[1]]})
        allp = np.concatenate([np.asarray(p) for p in d["glyphs"][gi]["polys"]])
        bbox = (allp[:, 0].min() - 0.01, allp[:, 1].min() - 0.01, allp[:, 0].max() + 0.01, allp[:, 1].max() + 0.01)
        A = raster(d["glyphs"][gi]["polys"], bbox, 4000 / cap)
        B = raster(polys_new, bbox, 4000 / cap)
        rep["glyphs"][name] = {"outlines": gr, "filled_iou_4000px_per_H": float((A & B).sum() / (A | B).sum()),
                               "area_change_pct": float(100 * (B.sum() - A.sum()) / A.sum())}
        new["glyphs"][gi]["polys"] = polys_new
    new["smoothing_proposal"] = {k: v for k, v in rep.items() if k != "glyphs"}
    new["smoothing_proposal"]["status"] = "PROPOSAL for Director review (A3); not the master"
    json.dump(new, open(out / "word_3d_smooth_proposal.json", "w"))
    json.dump(rep, open(out / "smoothing_report.json", "w"), indent=1)
    for n, g in rep["glyphs"].items():
        print(n, "IoU %.5f area %+.3f %%" % (g["filled_iou_4000px_per_H"], g["area_change_pct"]))
        for o in g["outlines"]:
            dv = o["deviation"]
            print("  poly", o["poly"], o["points_master"], "->", o["points_smooth"], "pts | deviation p50 %.5f p95 %.5f max %.5f H (max %.1f mm)" % (
                dv["p50_h"], dv["p95_h"], dv["max_h"], dv["max_h"] * H_M * 1000),
                "| HF noise rms %.2f -> %.2f deg" % tuple(o["hf_curvature_noise_deg_rms"]),
                "| bevel inset crossings master/smooth %d/%d" % tuple(o["bevel_inset_crossings"]))


if __name__ == "__main__":
    main()
