#!/usr/bin/env python3
"""Measured light checks on a rendered frame (system python, PIL + numpy).

    python3 light_qc.py FRAME.png --mask MASK.png --out OUT_BASE [--gold]
        [--beam-mask BEAM.png] [--min-beam-contrast 0.10]

Subject = pixels where the mask alpha > 0.5. Display-referred (the PNG as
viewed), because the audience sees display values.
  LIGHT-CLIP          share of subject pixels with a channel >= 0.99 (<= 2 %)
  LIGHT-HIGHLIGHTS    share of subject pixels with value >= 0.75 (3 %..40 %):
                      metal with no highlights reads dead; too many reads blown
  LIGHT-FORM-RANGE    subject luma p95 - p5 >= 0.35 (form is modelled, not flat)
  LIGHT-SEPARATION    |mean subject luma - mean surround luma| >= 0.12
  GOLD-HUE / GOLD-SAT (with --gold) mid/high pixels hue 25-60 deg, sat >= 0.30:
                      catches gold drifting to beige, white or green
                      (HOME MADE: a saturation boost in linear light clipped
                      gold's blue channel)
  BEAM-CONTRAST       (with --beam-mask) mean luma inside the beam minus the
                      surround it crosses >= min (STARBOY's pulse measured 0.07
                      and critics called it "not followable"; default floor 0.10)

Glow and legibility (opt-in; the checks above are unchanged without them):
    python3 light_qc.py FRAME.png --mask MASK.png --out OUT --glow [--ref NO_BLOOM.png] [--studio]
Radii are in pixels at 480 px width and scale with the frame width (frames
narrower than 480 px keep the 480 px radii; measure glow at look-dev size).
  GLOW-HALO (--glow)  (mean luma 1.5-5 px outside the mask - mean luma 10-20 px
                      outside) / (mean luma inside - mean luma 10-20 px outside)
                      <= 0.25. The excess light right beside the edge as a share
                      of the subject's own step over its background: glow may
                      lift the near surround by at most a quarter of the edge
                      step, so the edge (not a soft second outline) stays the
                      dominant step. Catches local halos; a UNIFORM veil scores
                      0 here (LEGIBILITY catches that). Synthetic calibration
                      (tests/test_glow_qc.py): threshold-1.0 +20 % bloom 0.07,
                      threshold-0.15 full bloom 0.43. An engineering budget,
                      not a perceptual constant: calibrate with the Director.
  EDGE-CONTRAST (--glow) median over mask-boundary pixels of |local mean luma
                      1-3 px inside - local mean luma 1-3 px outside| >= 0.10.
                      Local, so an edge that is brighter on one side of the
                      mark and darker on the other does not cancel. 0.10
                      (~25 of 255 code values) sits with LIGHT-SEPARATION
                      0.12 / BEAM-CONTRAST 0.10 and stays far above the
                      +-2-3 code-value error of 8-bit H.264 and light grain.
  LEGIBILITY (--ref)  mean gradient magnitude (Sobel on luma, sigma 0.7 px) in
                      the 1.5 px band either side of the mask edge, frame /
                      reference >= 0.80. The reference is the SAME frame with
                      the bloom off (title_comp reference branch). Budget: at
                      most a fifth of the display-space edge gradient may be
                      spent on glow. For a high-contrast edge the loss is set
                      by the veil relative to the DARK side: on a gamma-2.2
                      stand-in display (0.9 vs 0.012 linear) a uniform veil of
                      0.8x the background keeps 0.93, 1.7x keeps 0.88, 4.2x
                      keeps 0.77; threshold-1.0 +20 % bloom keeps 0.90,
                      threshold-0.15 full bloom 0.45 (tests/test_glow_qc.py).
  SURROUND-CRUSH (--studio) share of pixels 1.5-20 px outside the mask with
                      luma < 0.02 (~5/255) <= 0.50. A dark studio keeps its
                      surround dark but not black: where the surround is
                      crushed, the dark parts of the mark's edge merge with it
                      and near-black bands/blocks after 8-bit encoding.
"""
import argparse
import colorsys
import pathlib
import sys

import numpy as np
from PIL import Image

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe.report import Report  # noqa: E402


def _load(path):
    im = Image.open(path).convert("RGBA")
    a = np.asarray(im).astype(np.float32) / 255.0
    return a[..., :3], a[..., 3]


def _mask(path, shape=None):
    """Mask in 0..1: the alpha channel when it carries information (render_mask
    output), otherwise the luminance of a black/white mask image."""
    im = Image.open(path).convert("RGBA")
    if shape is not None and im.size != (shape[1], shape[0]):
        im = im.resize((shape[1], shape[0]))
    a = np.asarray(im).astype(np.float32) / 255.0
    alpha = a[..., 3]
    if alpha.min() < 0.999:
        return alpha
    return luma(a[..., :3])


def luma(rgb):
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def measure(frame, mask, beam_mask=None):
    rgb, _ = _load(frame)
    ma = _mask(mask, rgb.shape[:2])
    sub = ma > 0.5
    Y = luma(rgb)
    out = {"subject_px": int(sub.sum())}
    if sub.sum() == 0:
        return out
    s_rgb = rgb[sub]
    v = s_rgb.max(axis=1)
    out["clip_frac"] = float((s_rgb >= 0.99).any(axis=1).mean())
    out["highlight_frac"] = float((v >= 0.75).mean())
    ys = Y[sub]
    out["form_range"] = float(np.percentile(ys, 95) - np.percentile(ys, 5))
    # surround: a ring around the subject (dilated bbox minus subject)
    yy, xx = np.where(sub)
    pad = max(4, int(0.08 * max(np.ptp(yy) + 1, np.ptp(xx) + 1)))
    y0, y1 = max(0, yy.min() - pad), min(Y.shape[0], yy.max() + pad + 1)
    x0, x1 = max(0, xx.min() - pad), min(Y.shape[1], xx.max() + pad + 1)
    box = np.zeros_like(sub)
    box[y0:y1, x0:x1] = True
    sur = box & ~sub
    out["subject_luma"] = float(ys.mean())
    out["surround_luma"] = float(Y[sur].mean()) if sur.any() else None
    out["separation"] = abs(out["subject_luma"] - out["surround_luma"]) if sur.any() else None
    bright = s_rgb[v >= 0.35]
    if len(bright):
        hsv = np.array([colorsys.rgb_to_hsv(*p) for p in bright[:: max(1, len(bright) // 4000)]])
        h = hsv[:, 0] * 360
        out["gold_hue_median"] = float(np.median(h))
        out["gold_sat_median"] = float(np.median(hsv[:, 1]))
    if beam_mask:
        bm = _mask(beam_mask, rgb.shape[:2])
        beam = (bm > 0.05) & ~sub
        if beam.any():
            near = np.zeros_like(beam)
            byy, bxx = np.where(beam)
            near[max(0, byy.min() - 10):byy.max() + 10, max(0, bxx.min() - 10):bxx.max() + 10] = True
            around = near & ~beam & ~sub
            out["beam_luma"] = float(Y[beam].mean())
            out["beam_surround_luma"] = float(Y[around].mean()) if around.any() else None
            out["beam_contrast"] = (out["beam_luma"] - out["beam_surround_luma"]) if around.any() else None
    return out


GLOW_LIMITS = {"max_halo": 0.25, "min_edge_contrast": 0.10, "min_legibility": 0.80, "max_crush": 0.50}
NEAR_PX, FAR_PX, BAND_PX = (1.5, 5.0), (10.0, 20.0), 3.0


def _px_scale(shape):
    """Radii are defined at 480 px width (the look-dev still size)."""
    return max(1.0, shape[1] / 480.0)


def _edge_grad(Y, s):
    from scipy import ndimage as ndi
    Ys = ndi.gaussian_filter(Y, 0.7 * s)
    return np.hypot(ndi.sobel(Ys, 1), ndi.sobel(Ys, 0)) / 8.0   # luma per pixel


def _halo(Y, M, d_out, s):
    near = ~M & (d_out > NEAR_PX[0] * s) & (d_out <= NEAR_PX[1] * s)
    far = ~M & (d_out > FAR_PX[0] * s) & (d_out <= FAR_PX[1] * s)
    if not near.any() or not far.any():
        return None, None, None, None
    y_in, y_near, y_far = float(Y[M].mean()), float(Y[near].mean()), float(Y[far].mean())
    return (y_near - y_far) / max(y_in - y_far, 0.05), y_in, y_near, y_far


def _edge_contrast(Y, M, d_in, d_out, s):
    from scipy import ndimage as ndi
    inb = (M & (d_in > 1.0) & (d_in <= 1.0 + BAND_PX * s)).astype(np.float64)
    outb = (~M & (d_out > 1.0) & (d_out <= 1.0 + BAND_PX * s)).astype(np.float64)
    sig = 2.0 * s
    di, do = ndi.gaussian_filter(inb, sig), ndi.gaussian_filter(outb, sig)
    li = ndi.gaussian_filter(Y * inb, sig) / np.maximum(di, 1e-9)
    lo = ndi.gaussian_filter(Y * outb, sig) / np.maximum(do, 1e-9)
    B = M & (d_in <= 1.0) & (di > 0.02) & (do > 0.02)
    if not B.any():
        return None, None
    c = np.abs(li[B] - lo[B])
    return float(np.median(c)), float(np.percentile(c, 25))


def measure_glow(frame, mask, ref=None):
    """Halo, edge contrast, edge gradient (and LEGIBILITY vs a no-bloom
    reference of the same frame), surround crush. Display-referred luma."""
    from scipy import ndimage as ndi
    rgb, _ = _load(frame)
    Y = luma(rgb).astype(np.float64)
    M = _mask(mask, Y.shape) > 0.5
    out = {}
    if not M.any() or M.all():
        return out
    s = _px_scale(Y.shape)
    d_out = ndi.distance_transform_edt(~M)
    d_in = ndi.distance_transform_edt(M)
    h, y_in, y_near, y_far = _halo(Y, M, d_out, s)
    out.update(glow_halo=h, halo_inside_luma=y_in, halo_near_luma=y_near, halo_far_luma=y_far)
    out["edge_contrast"], out["edge_contrast_p25"] = _edge_contrast(Y, M, d_in, d_out, s)
    E = (M & (d_in <= 1.5 * s)) | (~M & (d_out <= 1.5 * s))
    out["edge_grad"] = float(_edge_grad(Y, s)[E].mean())
    ring = ~M & (d_out > NEAR_PX[0] * s) & (d_out <= FAR_PX[1] * s)
    out["surround_crush"] = float((Y[ring] < 0.02).mean()) if ring.any() else None
    if ref:
        Yr = luma(_load(ref)[0]).astype(np.float64)
        if Yr.shape != Y.shape:
            raise ValueError(f"reference {Yr.shape} and frame {Y.shape} differ in size")
        out["ref_edge_grad"] = float(_edge_grad(Yr, s)[E].mean())
        out["legibility"] = out["edge_grad"] / max(out["ref_edge_grad"], 1e-9)
        out["ref_glow_halo"] = _halo(Yr, M, d_out, s)[0]
        out["ref_edge_contrast"] = _edge_contrast(Yr, M, d_in, d_out, s)[0]
    return out


def run(frame, mask, out, gold=False, beam_mask=None, min_beam=0.10, profile="metal", glow=False, ref=None,
        studio=False, limits=None):
    lim = dict(GLOW_LIMITS, **(limits or {}))
    m = measure(frame, mask, beam_mask)
    if (glow or ref or studio) and m.get("subject_px", 0):
        m.update(measure_glow(frame, mask, ref))
    rep = Report("Lighting QC (measured)", str(frame))
    if m.get("subject_px", 0) == 0:
        rep.check("LIGHT-SUBJECT", 0, ">", 0, "mask is empty: nothing to measure")
        rep.write(out)
        return rep, m
    rep.check("LIGHT-CLIP", round(m["clip_frac"], 4), "<=", 0.02, "clipped highlights lose the subject's colour")
    if profile == "metal":
        rep.check("LIGHT-HIGHLIGHTS", round(m["highlight_frac"], 4), "in", [0.03, 0.40],
                  "metal needs some highlights to read as metal, not so many it reads blown")
        rep.check("LIGHT-FORM-RANGE", round(m["form_range"], 4), ">=", 0.35,
                  "tonal range across the subject models its form")
    if m.get("separation") is not None:
        rep.check("LIGHT-SEPARATION", round(m["separation"], 4), ">=", 0.12, "subject separates from its surround")
    if gold and "gold_hue_median" in m:
        rep.check("GOLD-HUE", round(m["gold_hue_median"], 1), "in", [25, 60], "gold hue window (deg)")
        rep.check("GOLD-SAT", round(m["gold_sat_median"], 3), ">=", 0.30, "gold must stay saturated, not beige/white")
    if beam_mask and m.get("beam_contrast") is not None:
        rep.check("BEAM-CONTRAST", round(m["beam_contrast"], 4), ">=", min_beam,
                  "a beam the audience must follow needs luminance contrast with what it crosses")
    if glow or ref:
        if m.get("glow_halo") is not None:
            rep.check("GLOW-HALO", round(m["glow_halo"], 4), "<=", lim["max_halo"],
                      "glow beside the edge lifts the surround by < 1/4 of the edge step (no second outline)")
        if m.get("edge_contrast") is not None:
            rep.check("EDGE-CONTRAST", round(m["edge_contrast"], 4), ">=", lim["min_edge_contrast"],
                      "median local luma step across the subject's edge (survives 8-bit encoding)")
    if ref and m.get("legibility") is not None:
        rep.check("LEGIBILITY", round(m["legibility"], 4), ">=", lim["min_legibility"],
                  "display edge gradient kept vs the same frame without bloom (<= 1/5 spent on glow)")
    if studio and m.get("surround_crush") is not None:
        rep.check("SURROUND-CRUSH", round(m["surround_crush"], 4), "<=", lim["max_crush"],
                  "dark studio, not black: the surround next to the edge keeps some level")
    rep.note("raw: " + ", ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in m.items()))
    rep.write(out)
    return rep, m


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frame")
    ap.add_argument("--mask", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gold", action="store_true")
    ap.add_argument("--beam-mask")
    ap.add_argument("--min-beam-contrast", type=float, default=0.10)
    ap.add_argument("--profile", default="metal", choices=["metal", "beam"],
                    help="metal: highlight/form checks on the subject; beam: subject = what the beam lights")
    ap.add_argument("--glow", action="store_true", help="GLOW-HALO and EDGE-CONTRAST")
    ap.add_argument("--ref", help="same frame without bloom (title_comp reference branch): LEGIBILITY")
    ap.add_argument("--studio", action="store_true", help="SURROUND-CRUSH (dark studio, not black)")
    ap.add_argument("--max-halo", type=float, default=GLOW_LIMITS["max_halo"])
    ap.add_argument("--min-edge-contrast", type=float, default=GLOW_LIMITS["min_edge_contrast"])
    ap.add_argument("--min-legibility", type=float, default=GLOW_LIMITS["min_legibility"])
    ap.add_argument("--max-crush", type=float, default=GLOW_LIMITS["max_crush"])
    a = ap.parse_args()
    r, _ = run(a.frame, a.mask, a.out, a.gold, a.beam_mask, a.min_beam_contrast, a.profile, glow=a.glow, ref=a.ref,
               studio=a.studio, limits={"max_halo": a.max_halo, "min_edge_contrast": a.min_edge_contrast,
                                        "min_legibility": a.min_legibility, "max_crush": a.max_crush})
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
