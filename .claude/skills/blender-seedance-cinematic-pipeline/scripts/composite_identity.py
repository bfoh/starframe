#!/usr/bin/env python3
"""Precision composite: put the EXACT Blender identity pixels back over a plate (generated or any footage).

    python3 composite_identity.py --plate SRC --blender DIR --identity-masks DIR --out DIR \
        [--letters-masks DIR --layer letters] [--alpha DIR] [--feather 0.8] [--match-creative] [--clean-ring 0] [--mp4]

--layer identity  (default) only identity-critical pixels (letter/emblem fronts) come from Blender
--layer letters   the whole letter objects (fronts + sides + bevels) come from Blender; sides are 'creative'
--match-creative  scale the luminance of the creative (non-identity) Blender pixels toward the plate's local level
                  (ring around the letters, gain clamped 0.85-1.15). Identity pixels are NEVER altered.
--alpha DIR       soft coverage PNGs rendered WITH the beauty's motion blur and pixel filter (h01_scene.py --look
                  alpha: R = identity, G = other letter faces). Used instead of the thresholded kit masks for the
                  alpha, so blurred and anti-aliased letter edges come from Blender too. Recommended whenever the
                  beauty has motion blur: sharp masks drop the beauty's blur trails and let the plate show through
                  (MEASURED 22 Nov 2026, TIPSY pilot: drift concentrated in the fast move f25-84).
--clean-ring PX   (default 0 = off; EXPERIMENTAL, NOT VALIDATED) refill the plate in a PX-wide ring outside the letters
                  from its surroundings. On the TIPSY pilot a 6 px ring made the composite WORSE (outline drift 3.54 px
                  vs 1.86 px without): with sharp masks it also wiped Blender's own edge highlights and blur trails.
The alpha is 1 on the eroded mask core and a Gaussian feather (sigma px) only across the 1-2 px edge, so the
geometry is the Blender mask's. Report OUT/composite_report.json: COMP-IDENTITY-EXACT checks that every core
identity pixel equals the Blender beauty exactly (8-bit).
This is a numpy stand-in for the EffectCraft comp (skill effectcraft-motion-compositor, which keeps the
editable .ecproj); both use the same kit masks.
"""
import argparse
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import hybrid_io as io  # noqa: E402


def clean_ring(plate, lay, px):
    """Refill the plate in a px-wide ring outside lay from the plate's environment beyond the ring."""
    if px <= 0:
        return plate
    grown = ndimage.binary_dilation(lay, iterations=px)
    ring = grown & ~lay
    known = (~grown).astype(np.float32)
    out = plate.copy()
    todo = ring.copy()
    for sigma in (1.5, 3.0, 6.0, 12.0, 24.0):
        den = ndimage.gaussian_filter(known, sigma)
        ok = todo & (den > 0.05)
        if ok.any():
            for c in range(plate.shape[2]):
                num = ndimage.gaussian_filter(plate[..., c] * known, sigma)
                out[..., c][ok] = num[ok] / den[ok]
            todo &= ~ok
        if not todo.any():
            break
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plate", required=True)
    ap.add_argument("--blender", required=True)
    ap.add_argument("--identity-masks", required=True)
    ap.add_argument("--letters-masks")
    ap.add_argument("--layer", choices=["identity", "letters"], default="identity")
    ap.add_argument("--feather", type=float, default=0.8)
    ap.add_argument("--match-creative", action="store_true")
    ap.add_argument("--clean-ring", type=int, default=0, help="EXPERIMENTAL: px of plate refilled around the letters (0 = off)")
    ap.add_argument("--alpha", help="soft coverage PNG dir (R identity, G other letter faces) rendered with motion blur")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mp4", action="store_true")
    ap.add_argument("--fps", type=float, default=24.0)
    a = ap.parse_args(argv)
    if a.layer == "letters" and not a.letters_masks:
        sys.exit("--layer letters needs --letters-masks")
    B = io.read_seq(a.blender)
    H, W = B[0].shape[:2]
    P = io.read_seq(a.plate, size=(W, H))
    MI = [io.load_png(p, "L") > 0.5 for p in io.png_list(a.identity_masks)]
    ML = [io.load_png(p, "L") > 0.5 for p in io.png_list(a.letters_masks)] if a.letters_masks else MI
    AL = io.png_list(a.alpha) if a.alpha else None
    n = min(len(B), len(P), len(MI), len(ML), len(AL) if AL else 10 ** 9)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    worst, gains = 0, []
    for i in range(n):
        ident, lay = MI[i], (ML[i] if a.layer == "letters" else MI[i])
        core = ndimage.binary_erosion(lay, iterations=1)
        if AL:
            av = io.load_png(AL[i])
            av = np.where(av <= 0.04045, av / 12.92, ((av + 0.055) / 1.055) ** 2.4)   # Blender 'Standard' PNG is sRGB-encoded; coverage is linear
            alpha = np.clip(av[..., 0] + (av[..., 1] if a.layer == "letters" else 0.0), 0, 1).astype(np.float32)
            alpha[ndimage.binary_erosion(ident, iterations=1)] = 1.0     # identity core always exact
        else:
            soft = np.asarray(Image.fromarray((lay * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(a.feather))).astype(np.float32) / 255.0
            alpha = np.maximum(soft, core.astype(np.float32))
        src = B[i].copy()
        if a.match_creative and a.layer == "letters":
            creative = lay & ~ident
            ring = ndimage.binary_dilation(lay, iterations=6) & ~lay
            if creative.any() and ring.any():
                g = float(np.clip(io.luma(P[i])[ring].mean() / max(io.luma(B[i])[ring].mean(), 1e-4), 0.85, 1.15))
                src[creative] = np.clip(src[creative] * g, 0, 1)
                gains.append(g)
        plate = clean_ring(P[i], lay, a.clean_ring)
        comp = src * alpha[..., None] + plate * (1 - alpha[..., None])
        io.save_png(out / f"f{i + 1:04d}.png", comp)
        icore = ndimage.binary_erosion(ident, iterations=1)
        if icore.any():
            c8 = (np.clip(comp, 0, 1) * 255 + 0.5).astype(np.int16)
            b8 = (np.clip(B[i], 0, 1) * 255 + 0.5).astype(np.int16)
            worst = max(worst, int(np.abs(c8[icore] - b8[icore]).max()))
    rep = {"frames": n, "layer": a.layer, "alpha": "soft render (" + str(a.alpha) + ")" if AL else "thresholded masks + feather",
           "feather_sigma_px": None if AL else a.feather, "clean_ring_px": a.clean_ring,
           "COMP-IDENTITY-EXACT": {"result": "PASS" if worst == 0 else "FAIL", "max_abs_8bit_diff_in_identity_core": worst},
           "creative_gain": {"min": min(gains), "max": max(gains)} if gains else None}
    io.write_json(out / "composite_report.json", rep)
    if a.mp4:
        io.encode_mp4(out, out / "composite.mp4", fps=a.fps, crf=16)
    print("COMPOSITE", rep["COMP-IDENTITY-EXACT"])
    return 0 if worst == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
