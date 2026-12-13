#!/usr/bin/env python3
"""Exact final-frame silhouette match: rendered logo vs authoritative 2D logo.

    python3 silhouette_compare.py REFERENCE RENDER_RGBA.png --out OUT_BASE
        [--ref-fg auto|light|dark|alpha] [--align none|bbox]
        [--min-iou 0.98] [--max-p95-pct 0.5]

REFERENCE: the approved logo image (binarised like logo_reconstruct) or a
mask. RENDER: the final frame rendered with film transparency (alpha = the
logo's silhouette) at the same aspect ratio.
--align none (default) demands the final frame is framed exactly like the
logo; --align bbox fits the reference's box onto the render's first and
reports the offset/scale it needed (a framing finding in itself).

Checks: SIL-IOU, SIL-BOUNDARY-P95 (as % of logo height), SIL-PRECISION
(extra pixels: sides of extrusions seen in perspective, glow), SIL-RECALL
(missing pixels). Writes OUT_overlay.png: white = both, red = in the logo but
missing from the render, cyan = in the render but not in the logo.
STARBOY reference values: silhouettes IoU 0.993-0.997 (Formation Proof).
"""
import argparse
import pathlib
import sys

import numpy as np
from PIL import Image

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent))

from logo_reconstruct import boundary_stats, coverage, iou  # noqa: E402
from starframe.report import Report  # noqa: E402


def bbox(m):
    ys, xs = np.where(m)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def run(ref, render, out, ref_fg="auto", align="none", min_iou=0.98, max_p95_pct=0.5):
    R = np.asarray(Image.open(render).convert("RGBA"))[..., 3] > 127
    h, w = R.shape
    ref_cov = coverage(ref, ref_fg, 1)
    rh, rw = ref_cov.shape
    rep = Report("Final-frame silhouette vs authoritative logo", f"{render} vs {ref}")
    if abs(rw / rh - w / h) > 0.01:
        rep.note(f"aspect mismatch: reference {rw}x{rh}, render {w}x{h}")
    # resample the COVERAGE (not a thresholded mask) so both sides are cut at 0.5
    Rf = np.asarray(Image.fromarray(ref_cov.astype(np.float32)).resize((w, h), Image.BILINEAR)) > 0.5
    if align == "bbox" and R.any():
        ax0, ay0, ax1, ay1 = bbox(Rf)
        bx0, by0, bx1, by1 = bbox(R)
        sx = (bx1 - bx0) / (ax1 - ax0)
        sy = (by1 - by0) / (ay1 - ay0)
        crop = Image.fromarray(Rf[ay0:ay1, ax0:ax1].astype(np.uint8) * 255).resize((bx1 - bx0, by1 - by0), Image.BILINEAR)
        Rf = np.zeros_like(R)
        Rf[by0:by1, bx0:bx1] = np.asarray(crop) > 127
        rep.note(f"bbox alignment needed: scale x{sx:.4f} / y{sy:.4f}, offset ({bx0 - ax0}, {by0 - ay0}) px")
    inter = (R & Rf).sum()
    v_iou = iou(R, Rf)
    prec = float(inter / R.sum()) if R.sum() else 0.0
    rec = float(inter / Rf.sum()) if Rf.sum() else 0.0
    bs = boundary_stats(R, Rf)
    _, y0, _, y1 = bbox(Rf)
    logo_h = max(1, y1 - y0)
    rep.check("SIL-IOU", round(v_iou, 5), ">=", min_iou, "final frame must reproduce the approved silhouette")
    if bs:
        rep.check("SIL-BOUNDARY-P95", round(100 * bs["p95"] / logo_h, 3), "<=", max_p95_pct,
                  f"95 % of the outline within {max_p95_pct} % of logo height ({bs['p95']:.2f} px)")
        rep.note(f"boundary px: mean {bs['mean']:.2f}, p95 {bs['p95']:.2f}, max (Hausdorff) {bs['max']:.2f}; "
                 f"logo height {logo_h} px")
    rep.check("SIL-PRECISION", round(prec, 5), ">=", 0.98, "extra pixels: visible extrusion sides, glow, bloom")
    rep.check("SIL-RECALL", round(rec, 5), ">=", 0.98, "missing pixels: bevel rounding, occlusion, wrong pose")
    ov = np.zeros((h, w, 3), np.uint8)
    ov[R & Rf] = (235, 235, 235)
    ov[Rf & ~R] = (255, 50, 50)
    ov[R & ~Rf] = (40, 220, 255)
    Image.fromarray(ov).save(out + "_overlay.png")
    rep.write(out)
    return rep, {"iou": v_iou, "precision": prec, "recall": rec, "boundary": bs}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reference")
    ap.add_argument("render")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref-fg", default="auto")
    ap.add_argument("--align", default="none", choices=["none", "bbox"])
    ap.add_argument("--min-iou", type=float, default=0.98)
    ap.add_argument("--max-p95-pct", type=float, default=0.5)
    a = ap.parse_args()
    r, m = run(a.reference, a.render, a.out, a.ref_fg, a.align, a.min_iou, a.max_p95_pct)
    print(("PASS" if r.passed else "FAIL"), f"IoU {m['iou']:.4f}", a.out + ".md")
    sys.exit(0 if r.passed else 1)
