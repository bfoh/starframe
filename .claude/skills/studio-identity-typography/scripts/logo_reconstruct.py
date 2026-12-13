#!/usr/bin/env python3
"""2D logo image -> measured outline polygons (system python, scikit-image).

    python3 logo_reconstruct.py LOGO.png --out OUT_BASE [--height-m 1.0]
        [--fg auto|light|dark|alpha] [--tolerance 0.25] [--min-area 20] [--upscale 1]

Writes OUT.json (glyph groups: outer contour + its holes, metres, y up,
centred on the image centre), OUT_overlay.png (trace over the source),
OUT.svg, and OUT_fidelity.{json,md}: the traced polygons are rasterised back
and compared with the source mask (IoU, boundary distances). A trace that
does not reproduce its own source must not become 3D geometry.

Client logos are read IN PLACE; only derived numbers and polygons are written,
to the production folder you choose (never into the shared skill library).
The JSON records the source path and its sha256 so the authority is traceable.
"""
import argparse
import hashlib
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw
from skimage import filters, measure

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe.report import Report  # noqa: E402


def coverage(path, fg="auto", upscale=1):
    """Foreground COVERAGE in [0, 1] (float HxW), anti-aliasing kept.
    fg: alpha (use transparency), light, dark, or auto (alpha if it has real
    transparency, else luma normalised between the Otsu class means, with
    the class touching the border less treated as foreground).
    Tracing the continuous field at 0.5 puts contours at sub-pixel accuracy;
    tracing a thresholded mask loses up to half a pixel along every edge
    (measured 20 Nov 2026: IoU 0.972 vs 0.99+ on the same logo)."""
    im = Image.open(path)
    if upscale > 1:
        im = im.resize((im.width * upscale, im.height * upscale), Image.BICUBIC)
    rgba = np.asarray(im.convert("RGBA")).astype(np.float32) / 255.0
    alpha = rgba[..., 3]
    if fg == "alpha" or (fg == "auto" and alpha.min() < 0.5 and alpha.max() > 0.5):
        return np.clip(alpha, 0.0, 1.0)
    Y = 0.2126 * rgba[..., 0] + 0.7152 * rgba[..., 1] + 0.0722 * rgba[..., 2]
    t = filters.threshold_otsu(Y)
    lo, hi = float(Y[Y <= t].mean()), float(Y[Y > t].mean())
    light = np.clip((Y - lo) / max(1e-6, hi - lo), 0.0, 1.0)
    if fg == "light":
        return light
    if fg == "dark":
        return 1.0 - light
    border = np.concatenate([light[0], light[-1], light[:, 0], light[:, -1]])
    return 1.0 - light if border.mean() > 0.5 else light


def binarize(path, fg="auto", upscale=1):
    return coverage(path, fg, upscale) > 0.5


def trace(field, tolerance=0.25, min_area=20.0):
    """Coverage field -> simplified polygons with nesting, in EDGE coordinates
    (pixel i spans [i, i+1); x right, y down), so they map 1:1 onto SVG,
    PIL and metres."""
    pad = np.pad(np.asarray(field, dtype=np.float32), 1)
    cs = measure.find_contours(pad, 0.5)
    polys = []
    for c in cs:
        c = measure.approximate_polygon(c, tolerance=tolerance) if tolerance > 0 else c
        pts = np.stack([c[:, 1] - 0.5, c[:, 0] - 0.5], axis=1)  # padded pixel-centre -> edge coords
        if len(pts) > 3 and np.allclose(pts[0], pts[-1]):
            pts = pts[:-1]
        if len(pts) < 3:
            continue
        area = 0.5 * np.sum(pts[:, 0] * np.roll(pts[:, 1], -1) - np.roll(pts[:, 0], -1) * pts[:, 1])
        if abs(area) < min_area:
            continue
        polys.append({"pts": pts, "area": abs(area)})
    # nesting depth: how many larger polygons contain this one's first vertex
    for i, p in enumerate(polys):
        probe = p["pts"][:1]
        p["depth"] = sum(1 for j, q in enumerate(polys) if j != i and q["area"] > p["area"]
                         and measure.points_in_poly(probe, q["pts"])[0])
    # group: each even-depth outer + odd-depth holes whose smallest container is it
    outers = [i for i, p in enumerate(polys) if p["depth"] % 2 == 0]
    groups = {i: [] for i in outers}
    for i, p in enumerate(polys):
        if p["depth"] % 2 == 1:
            cands = [j for j in outers if polys[j]["area"] > p["area"] and polys[j]["depth"] == p["depth"] - 1
                     and measure.points_in_poly(p["pts"][:1], polys[j]["pts"])[0]]
            if cands:
                groups[min(cands, key=lambda j: polys[j]["area"])].append(i)
    out = []
    for o, holes in groups.items():
        out.append({"outer": polys[o]["pts"], "holes": [polys[h]["pts"] for h in holes], "area": polys[o]["area"]})
    out.sort(key=lambda g: g["outer"][:, 0].min())
    return out


def _orient(pts, ccw):
    """Orientation in y-UP metres: outer CCW, holes CW."""
    a = 0.5 * np.sum(pts[:, 0] * np.roll(pts[:, 1], -1) - np.roll(pts[:, 0], -1) * pts[:, 1])
    return pts if (a > 0) == ccw else pts[::-1]


def rasterize(groups, size, ss=4):
    """Polygons (edge coords, px) -> coverage in [0, 1], holes cut out.
    Supersampled ss x ss; PIL's polygon fill is unbiased in edge coordinates
    (centroid exact, outward bias ~0.05 px at ss=4, measured)."""
    W, H = size
    im = Image.new("L", (W * ss, H * ss), 0)
    d = ImageDraw.Draw(im)
    for g in groups:
        d.polygon([(x * ss, y * ss) for x, y in g["outer"]], fill=255)
        for h in g["holes"]:
            d.polygon([(x * ss, y * ss) for x, y in h], fill=0)
    return np.asarray(im, dtype=np.float32).reshape(H, ss, W, ss).mean(axis=(1, 3)) / 255.0


def boundary_stats(a, b):
    """Symmetric boundary distance (px) between two masks: mean, p95, max."""
    from scipy import ndimage
    ea = a & ~ndimage.binary_erosion(a)
    eb = b & ~ndimage.binary_erosion(b)
    if not ea.any() or not eb.any():
        return None
    da = ndimage.distance_transform_edt(~eb)[ea]
    db = ndimage.distance_transform_edt(~ea)[eb]
    d = np.concatenate([da, db])
    return {"mean": float(d.mean()), "p95": float(np.percentile(d, 95)), "max": float(d.max())}


def iou(a, b):
    u = (a | b).sum()
    return float((a & b).sum() / u) if u else 1.0


def run(path, out, height_m=1.0, fg="auto", tolerance=0.25, min_area=20.0, upscale=1):
    field = coverage(path, fg, upscale)
    mask = field > 0.5
    H, W = mask.shape
    groups = trace(field, tolerance, min_area)
    back = rasterize(groups, (W, H)) > 0.5
    fid_iou = iou(mask, back)
    bstats = boundary_stats(mask, back)
    s = height_m / H
    glyphs = []
    for g in groups:
        def to_m(pts):
            return np.stack([(pts[:, 0] - W / 2) * s, (H / 2 - pts[:, 1]) * s], axis=1)  # edge coords
        outer = _orient(to_m(g["outer"]), ccw=True)
        holes = [_orient(to_m(h), ccw=False) for h in g["holes"]]
        x0, y0 = g["outer"].min(axis=0)
        x1, y1 = g["outer"].max(axis=0)
        glyphs.append({"polys": [outer.round(6).tolist()] + [h.round(6).tolist() for h in holes],
                       "bbox_px": [float(x0), float(y0), float(x1), float(y1)], "area_px": g["area"]})
    sha = hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
    data = {"source": str(pathlib.Path(path).resolve()), "source_sha256": sha, "image_size": [W, H],
            "upscale": upscale, "metres_per_px": s, "height_m": height_m, "frame_width_m": W * s,
            "fg": fg, "glyphs": glyphs}
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out + ".json", "w") as f:
        json.dump(data, f)
    # overlay + svg
    src = Image.open(path).convert("RGB").resize((W, H))
    ov = Image.blend(src, Image.new("RGB", (W, H), (0, 0, 0)), 0.55)
    d = ImageDraw.Draw(ov)
    for g in groups:
        for poly in [g["outer"]] + g["holes"]:
            q = [(x - 0.5, y - 0.5) for x, y in poly]  # edge -> PIL line coords
            d.line(q + [q[0]], fill=(255, 40, 40), width=max(1, upscale))
    ov.save(out + "_overlay.png")
    with open(out + ".svg", "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path fill-rule="evenodd" d="')
        for g in groups:
            for poly in [g["outer"]] + g["holes"]:
                f.write("M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in poly) + " Z ")
        f.write('"/></svg>\n')
    rep = Report("Logo trace fidelity (trace rasterised back vs source mask)", str(path))
    rep.check("TRACE-IOU", round(fid_iou, 5), ">=", 0.99, "the trace must reproduce its own source")
    if bstats:
        rep.check("TRACE-BOUNDARY-P95-PX", round(bstats["p95"] / upscale, 3), "<=", 1.0,
                  "95 % of the outline within 1 source pixel")
    rep.note(f"{len(glyphs)} glyph groups, {sum(len(g['polys']) - 1 for g in glyphs)} holes, "
             f"{sum(len(p) for g in glyphs for p in g['polys'])} vertices; image {W}x{H} (upscale {upscale})")
    rep.write(out + "_fidelity")
    return rep, data


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("image")
    ap.add_argument("--out", required=True)
    ap.add_argument("--height-m", type=float, default=1.0)
    ap.add_argument("--fg", default="auto", choices=["auto", "light", "dark", "alpha"])
    ap.add_argument("--tolerance", type=float, default=0.25)
    ap.add_argument("--min-area", type=float, default=20.0)
    ap.add_argument("--upscale", type=int, default=1)
    a = ap.parse_args()
    r, d = run(a.image, a.out, a.height_m, a.fg, a.tolerance, a.min_area, a.upscale)
    print(("PASS" if r.passed else "FAIL"), f"{len(d['glyphs'])} glyphs", a.out + ".json")
    sys.exit(0 if r.passed else 1)
