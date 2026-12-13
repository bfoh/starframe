#!/usr/bin/env python3
"""Traced outline -> clean outline: straight edges made straight, curves smoothed, corners kept.

    python3 outline_clean.py TRACE.json --out OUT_BASE [--straight-px 0.6] [--corner-deg 28]
        [--smooth-iter 40]

Why: logo_reconstruct traces a raster at sub-pixel accuracy, so its outline keeps the
raster's own noise (anti-aliasing, JPEG-like ripples in AI-made artwork): +-0.2-0.3 source px.
On a logo seen whole that is invisible. On monumental letters seen from a few metres
(OFFICIAL TIPSY TV, 21 Nov 2026: cap height 140 source px, so 0.25 px = 0.18 % of H)
the ripple becomes a wavy bevel highlight along every "straight" stem.

Method (per polygon, in source pixels):
  1. resample at 0.5 px; corners = turning angle over +-3 px above --corner-deg (local maxima);
  2. each corner-to-corner run whose points all lie within --straight-px of a total-least-squares
     line becomes that line; a corner between two such lines moves to their intersection;
  3. other runs (curves, and runs mixing curve and straight) get Taubin smoothing
     (lambda/mu, no shrinkage) with their end corners fixed, then a 0.05 px simplification.
Polygons without corners (closed curves) are smoothed as loops.

Fidelity is re-measured against the SAME source mask as the trace (TRACE-IOU >= 0.99,
boundary p95 <= 1 source px) and the largest move from the original trace is reported:
the cleaned outline must stay the logo, it only loses the raster noise. Writes OUT.json
(same schema as the trace, "cleaned" block added), OUT_overlay.png, OUT_clean.{md,json}.
"""
import argparse
import json
import math
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
for _p in HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
import logo_reconstruct as LRC  # noqa: E402
from starframe.report import Report  # noqa: E402


def resample(P, step):
    """Closed polygon -> points every `step` along the outline."""
    Q = np.vstack([P, P[:1]])
    seg = np.linalg.norm(np.diff(Q, axis=0), axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    n = max(8, int(s[-1] / step))
    t = np.linspace(0, s[-1], n, endpoint=False)
    return np.stack([np.interp(t, s, Q[:, 0]), np.interp(t, s, Q[:, 1])], axis=1)


def turning(R, k):
    a = R - np.roll(R, k, axis=0)
    b = np.roll(R, -k, axis=0) - R
    ang = np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1))
    return np.degrees(np.abs(ang))


def corners_of(R, k, deg, straight_px=0.6):
    """Sharp corners (turning over +-k samples > deg), plus ROUNDED raster corners between two
    straight edges: turning over +-2k > 0.75 deg with straight lines (TLS dev <= straight_px)
    on both sides over 2-12 px (the Y's arm-to-stem joins, rounded by anti-aliasing)."""
    t = turning(R, k)
    n = len(R)
    idx = []
    for i in np.where(t > deg)[0]:
        w = [(i + j) % n for j in range(-k, k + 1)]
        if t[i] >= t[w].max():
            idx.append(i)
    t2 = turning(R, 2 * k)
    for i in np.where(t2 > 0.75 * deg)[0]:
        w = [(i + j) % n for j in range(-2 * k, 2 * k + 1)]
        if t2[i] < t2[w].max() or any(abs(i - j) <= 2 * k for j in idx):
            continue
        L = R[[(i - j) % n for j in range(k, 6 * k)]]
        Rr = R[[(i + j) % n for j in range(k, 6 * k)]]
        c1, d1, e1 = tls_line(L)
        c2, d2, e2 = tls_line(Rr)
        if e1 <= straight_px and e2 <= straight_px and math.degrees(math.acos(min(1.0, abs(float(d1 @ d2))))) > 15:
            idx.append(i)
    # keep one per cluster
    out = []
    for i in sorted(idx):
        if not out or i - out[-1] > k:
            out.append(i)
    if len(out) > 1 and (out[0] + n) - out[-1] <= k:
        out.pop()
    return out


def tls_line(pts):
    c = pts.mean(0)
    u, s, vt = np.linalg.svd(pts - c)
    d = vt[0]
    dist = np.abs((pts - c) @ np.array([-d[1], d[0]]))
    return c, d, float(dist.max())


def intersect(c1, d1, c2, d2):
    A = np.array([d1, -d2]).T
    if abs(np.linalg.det(A)) < 1e-9:
        return None
    t = np.linalg.solve(A, c2 - c1)
    return c1 + t[0] * d1


def taubin(P, fixed_ends, iters, lam=0.5, mu=-0.53, loop=False):
    P = P.copy()
    for _ in range(iters):
        for f in (lam, mu):
            if loop:
                L = 0.5 * (np.roll(P, 1, 0) + np.roll(P, -1, 0)) - P
            else:
                L = np.zeros_like(P)
                L[1:-1] = 0.5 * (P[:-2] + P[2:]) - P[1:-1]
            P = P + f * L
    return P


def dp(P, tol):
    """Douglas-Peucker on an open polyline."""
    if len(P) < 3:
        return P
    a, b = P[0], P[-1]
    d = b - a
    nrm = np.linalg.norm(d)
    if nrm < 1e-12:
        dist = np.linalg.norm(P - a, axis=1)
    else:
        dist = np.abs(d[0] * (P[:, 1] - a[1]) - d[1] * (P[:, 0] - a[0])) / nrm
    i = int(np.argmax(dist))
    if dist[i] > tol:
        return np.vstack([dp(P[: i + 1], tol)[:-1], dp(P[i:], tol)])
    return np.vstack([a, b])


def clean_poly(P, straight_px=0.6, corner_deg=28.0, iters=40, step=0.5):
    """P: (N,2) closed polygon in source px. Returns (cleaned polygon, info)."""
    R = resample(P, step)
    k = max(2, int(round(3.0 / step)))
    C = corners_of(R, k, corner_deg, straight_px)
    n = len(R)
    if len(C) < 2:
        S = taubin(R, None, iters, loop=True)
        out = dp(np.vstack([S, S[:1]]), 0.05)[:-1]
        return out, {"corners": len(C), "straight": 0, "curved": 1}
    runs = []
    for a, b in zip(C, C[1:] + [C[0] + n]):
        idx = [i % n for i in range(a, b + 1)]
        pts = R[idx]
        inner = pts[k // 2: len(pts) - k // 2] if len(pts) > k + 2 else pts
        c, d, dev = tls_line(inner)
        runs.append({"pts": pts, "straight": dev <= straight_px and len(pts) >= 4, "line": (c, d)})
    # corner positions: intersection of two adjacent straight lines when they meet at an angle
    m = len(runs)
    corner_pt = []
    for j in range(m):
        prev, nxt = runs[j - 1], runs[j]
        p = nxt["pts"][0]
        if prev["straight"] and nxt["straight"]:
            c1, d1 = prev["line"]
            c2, d2 = nxt["line"]
            ang = math.degrees(math.acos(min(1.0, abs(float(d1 @ d2)))))
            q = intersect(c1, d1, c2, d2) if ang > 8 else None
            if q is not None and np.linalg.norm(q - p) < 4.0:
                p = q
        corner_pt.append(p)
    out = []
    for j, r in enumerate(runs):
        a, b = corner_pt[j], corner_pt[(j + 1) % m]
        if r["straight"]:
            out.append(a[None])
        else:
            pts = r["pts"].copy()
            pts[0], pts[-1] = a, b
            S = taubin(pts, True, iters)
            S[0], S[-1] = a, b
            out.append(dp(S, 0.05)[:-1])
    out = np.vstack(out)
    return out, {"corners": len(C), "straight": sum(r["straight"] for r in runs),
                 "curved": sum(not r["straight"] for r in runs)}


def max_move(A, B):
    """Largest distance from points of resampled A to polyline B (source px), both closed."""
    RA = resample(A, 0.5)
    RB = resample(B, 0.25)
    from scipy.spatial import cKDTree
    return float(cKDTree(RB).query(RA)[0].max())


def run(trace_json, out, straight_px=0.6, corner_deg=28.0, iters=40):
    data = json.load(open(trace_json))
    W, H = data["image_size"]
    up = data.get("upscale", 1)
    mpp = data["metres_per_px"]           # metres per (upscaled) px
    src_px = mpp * up                      # metres per SOURCE px

    def to_px(poly):                       # metres -> upscaled image px (edge coords)
        p = np.asarray(poly, float)
        return np.stack([p[:, 0] / mpp + W / 2, H / 2 - p[:, 1] / mpp], axis=1)

    def to_m(P):
        return np.stack([(P[:, 0] - W / 2) * mpp, (H / 2 - P[:, 1]) * mpp], axis=1)

    cleaned, groups, moves, infos = [], [], [], []
    for g in data["glyphs"]:
        polys_out = []
        grp = {"outer": None, "holes": []}
        for pi, poly in enumerate(g["polys"]):
            P = to_px(poly) / up            # source px
            Q, info = clean_poly(P, straight_px, corner_deg, iters)
            moves.append(max_move(P, Q))
            infos.append(info)
            Qm = LRC._orient(to_m(Q * up), ccw=(pi == 0))
            polys_out.append(Qm.round(6).tolist())
            if pi == 0:
                grp["outer"] = Q * up
            else:
                grp["holes"].append(Q * up)
        groups.append(grp)
        cleaned.append(dict(g, polys=polys_out))
    # Same foreground rule the trace used. Traces made before 30 Nov 2026 do not record it, and
    # logo_reconstruct's default is "auto"; assuming "light" measured IoU 0.0009 on a dark-on-white
    # logo (MICAF, 30 Nov 2026).
    field = LRC.coverage(data["source"], data.get("fg") or "auto", up)
    mask = field > 0.5
    back = LRC.rasterize(groups, (W, H)) > 0.5
    fid = LRC.iou(mask, back)
    bst = LRC.boundary_stats(mask, back)
    res = dict(data, glyphs=cleaned)
    res["cleaned"] = {"from": str(pathlib.Path(trace_json).resolve()), "straight_px": straight_px,
                      "corner_deg": corner_deg, "taubin_iter": iters, "max_move_source_px": round(max(moves), 3),
                      "iou": round(fid, 5)}
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    json.dump(res, open(out + ".json", "w"))
    src = Image.open(data["source"]).convert("RGB").resize((W, H))
    ov = Image.blend(src, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    d = ImageDraw.Draw(ov)
    for g in groups:
        for P in [g["outer"]] + g["holes"]:
            q = [(x - 0.5, y - 0.5) for x, y in P]
            d.line(q + [q[0]], fill=(40, 255, 120), width=max(1, up))
            for x, y in P:
                d.ellipse([x - up, y - up, x + up, y + up], outline=(255, 220, 0))
    ov.save(out + "_overlay.png")
    rep = Report("Outline clean-up (straight edges straightened, curves smoothed)", trace_json)
    rep.check("TRACE-IOU", round(fid, 5), ">=", 0.99, "the cleaned outline must still reproduce the source mask")
    if bst:
        rep.check("TRACE-BOUNDARY-P95-PX", round(bst["p95"] / up, 3), "<=", 1.0, "95 % within 1 source pixel")
    rep.check("CLEAN-MAX-MOVE-PX", round(max(moves), 3), "<=", 1.5,
              "largest move from the original trace, source px (noise removal, not redesign)")
    rep.note(f"{sum(i['straight'] for i in infos)} straight runs, {sum(i['curved'] for i in infos)} curved runs, "
             f"{sum(i['corners'] for i in infos)} corners; vertices {sum(len(p) for g in data['glyphs'] for p in g['polys'])}"
             f" -> {sum(len(p) for g in cleaned for p in g['polys'])}")
    rep.write(out + "_clean")
    return rep, res


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("trace")
    ap.add_argument("--out", required=True)
    ap.add_argument("--straight-px", type=float, default=0.6)
    ap.add_argument("--corner-deg", type=float, default=28.0)
    ap.add_argument("--smooth-iter", type=int, default=40)
    a = ap.parse_args()
    r, d = run(a.trace, a.out, a.straight_px, a.corner_deg, a.smooth_iter)
    print("PASS" if r.passed else "FAIL", d["cleaned"])
    sys.exit(0 if r.passed else 1)
