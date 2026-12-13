#!/usr/bin/env python3
"""Proof 03 projected-silhouette comparison (system Python).

    python3 silhouette_p03.py --out review/silhouette  A=stages/wb/hero_A_wb_id/frames/f0001.png  B=...  C=...

TARGET: the intended upright wordmark (C2 PRESTIGE WIDE REFINED fronts, the Proof 02 reference plane) projected
from the hero camera C and rasterised at pixel centres (even-odd, so the P counter is a hole) at the ID frame's
size. Every candidate's hero frame is a Workbench ID render (flat colours, no anti-aliasing): letter FRONT i has
R = 40(i+1), letter sides/back G, piers B.

Per candidate, MEASURED:
  * the studio check silhouette_compare.py (SIL-IOU, SIL-BOUNDARY-P95, SIL-PRECISION, SIL-RECALL) on the letter
    mask (fronts + any visible side/back pixels, piers excluded) against the target mask;
  * per-letter IoU of the front mask against that letter's target;
  * side/back pixels visible from C (a forced-perspective solid should show none);
  * adjacent-letter gaps in the rendered silhouette (minimum pixel distance between the two letters' masks),
    in px and in cap heights, with the exact vector gap of the 2D outlines alongside;
  * per-letter projected height (px), the cap-height spread of the flat-topped letters T, I, P, Y;
  * word box centre offset from the frame centre and side margins (% of frame width).
"""
import argparse
import json
import pathlib
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from skimage.draw import polygon as skpoly

HERE = pathlib.Path(__file__).resolve()
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
sys.path.insert(0, str(HERE.parent))
import conv_layout as CL  # noqa: E402

NAMES = ["T", "I", "P", "S", "Y"]
SILCMP = ROOT / ".claude/skills/studio-identity-typography/scripts/silhouette_compare.py"


def target_masks(lay, W, Hh):
    ref, polys = CL.load_ref(lay["ref"])
    h = lay["hero"]
    loc = np.array(h["loc"])
    out = {}
    for n in NAMES:
        m = np.zeros((Hh, W), bool)
        for p in polys[n]:
            P3 = np.c_[p[:, 0], np.zeros(len(p)), p[:, 1]]
            u, v, _ = CL.project(P3, loc, np.radians(h["heading_deg"]), np.radians(h["pitch_deg"]))
            xn, yn = CL.to_ndc(u, v, h["lens"], h.get("shift_y", 0.0))
            px, py = (xn + 1) * 0.5 * W - 0.5, (1 - yn) * 0.5 * Hh - 0.5
            rr, cc = skpoly(py, px, shape=(Hh, W))
            t = np.zeros_like(m)
            t[rr, cc] = True
            m ^= t
        out[n] = m
    return out, ref, polys


def vector_gap(pa, pb):
    """Exact minimum distance between two letters' 2D outlines (reference metres)."""
    A = np.vstack(pa)
    B = np.vstack(pb)
    best = np.inf
    for P, Q in ((A, B), (B, A)):
        for q in Q:
            # distance from point q to every segment of P (closed per polygon; approximated with all consecutive pairs)
            a, b = P[:-1], P[1:]
            ab = b - a
            t = np.clip(((q - a) * ab).sum(1) / np.maximum((ab * ab).sum(1), 1e-12), 0, 1)
            d = np.linalg.norm(a + t[:, None] * ab - q, axis=1).min()
            best = min(best, d)
    return best


def mask_gap(ma, mb):
    if not ma.any() or not mb.any():
        return None
    dt = ndimage.distance_transform_edt(~ma)
    return float(dt[mb].min()) - 1.0       # pixels of background strictly between the two masks (0 = touching)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--layout", default="layouts/W4/layout.json", help="any layout: the hero camera is shared")
    ap.add_argument("cands", nargs="+", help="NAME=ID_FRAME.png")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    lay = json.load(open(a.layout))
    cands = dict(c.split("=", 1) for c in a.cands)
    first = np.asarray(Image.open(next(iter(cands.values()))).convert("RGB"))
    Hh, W = first.shape[:2]
    tm, ref, polys = target_masks(lay, W, Hh)
    tall = np.zeros((Hh, W), bool)
    for n in NAMES:
        tall |= tm[n]
    Image.fromarray((tall * 255).astype(np.uint8)).save(out / "target_mask.png")
    H = ref["cap_height_m"]
    vec_gaps = {f"{a_}{b_}": round(vector_gap(polys[a_], polys[b_]) / H, 4) for a_, b_ in zip(NAMES, NAMES[1:])}
    tys, txs = np.where(tall)
    cap_px_target = float(tm["T"].any(1).sum())
    res = {"frame_px": [W, Hh], "target": "C2_PRESTIGE_WIDE_REFINED fronts projected from the hero camera",
           "target_vector_gaps_H": vec_gaps, "target_cap_px": cap_px_target, "candidates": {}}
    sheet_rows = []
    for name, path in cands.items():
        img = np.asarray(Image.open(path).convert("RGB")).astype(int)
        R, G, B = img[..., 0], img[..., 1], img[..., 2]
        front = {n: (np.abs(R - 40 * (i + 1)) <= 6) & (G <= 6) & (B <= 6) for i, n in enumerate(NAMES)}
        side = (G > 6) & (R <= 6) & (B <= 6)
        letters = side.copy()
        for n in NAMES:
            letters |= front[n]
        # studio check: RGBA render with alpha = letter silhouette; reference = target mask
        rgba = np.zeros((Hh, W, 4), np.uint8)
        rgba[..., :3] = 255
        rgba[..., 3] = letters * 255
        rp = out / f"{name}_letters_rgba.png"
        Image.fromarray(rgba).save(rp)
        sc = subprocess.run([sys.executable, str(SILCMP), str(out / "target_mask.png"), str(rp),
                             "--out", str(out / f"{name}_silcmp"), "--ref-fg", "light"], capture_output=True, text=True)
        studio = None
        sj = out / f"{name}_silcmp.json"
        if sj.exists():
            studio = json.load(open(sj))
        per = {}
        for n in NAMES:
            inter = (front[n] & tm[n]).sum()
            uni = (front[n] | tm[n]).sum()
            rows = np.where(front[n].any(1))[0]
            per[n] = {"iou": round(float(inter / max(uni, 1)), 4), "height_px": int(rows.max() - rows.min() + 1) if len(rows) else 0,
                      "area_px": int(front[n].sum()), "target_area_px": int(tm[n].sum())}
        gaps = {}
        for a_, b_ in zip(NAMES, NAMES[1:]):
            g = mask_gap(front[a_] | (side & ndimage.binary_dilation(front[a_], iterations=3)),
                         front[b_] | (side & ndimage.binary_dilation(front[b_], iterations=3)))
            gaps[f"{a_}{b_}"] = {"px": None if g is None else round(g, 2),
                                 "cap_H": None if g is None else round(g / cap_px_target, 4)}
        flat = [per[n]["height_px"] for n in ("T", "I", "P", "Y")]
        ys, xs = np.where(letters)
        cx = 0.5 * (xs.min() + xs.max() + 1)
        cy = 0.5 * (ys.min() + ys.max() + 1)
        whole_iou = float((letters & tall).sum() / max((letters | tall).sum(), 1))
        res["candidates"][name] = {
            "id_frame": path, "studio_check": studio, "studio_stdout": sc.stdout.strip()[-600:],
            "whole_word_iou": round(whole_iou, 4), "per_letter": per,
            "side_or_back_px_visible": int(side.sum()), "pier_px_visible": int((B > 6).sum()),
            "gaps": gaps, "flat_letter_height_px": flat,
            "flat_letter_height_spread": round(max(flat) / max(min(flat), 1), 4),
            "word_width_frac": round(float((xs.max() - xs.min() + 1) / W), 4),
            "word_centre_offset_frac": [round(float(cx / W - 0.5), 4), round(float(cy / Hh - 0.5), 4)],
            "margins_frac_left_right": [round(float(xs.min() / W), 4), round(float((W - 1 - xs.max()) / W), 4)]}
        # overlay: white = both, red = target only, cyan = render only
        ov = np.zeros((Hh, W, 3), np.uint8)
        ov[letters & tall] = (235, 235, 235)
        ov[tall & ~letters] = (255, 40, 40)
        ov[letters & ~tall] = (0, 220, 255)
        sheet_rows.append((name, Image.fromarray(ov), res["candidates"][name]))
    json.dump(res, open(out / "silhouette_p03.json", "w"), indent=1)

    # sheet: target + one overlay per candidate (crop around the word)
    ys, xs = np.where(tall)
    pad = int(0.06 * W)
    box = (max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, W), min(ys.max() + pad, Hh))
    cw = box[2] - box[0]
    ch = box[3] - box[1]
    sheet = Image.new("RGB", (cw + 560, (ch + 30) * (len(sheet_rows) + 1) + 40), (14, 14, 18))
    dr = ImageDraw.Draw(sheet)
    dr.text((8, 8), "Proof 04: projected silhouette at the hero viewpoint vs the intended upright wordmark (MEASURED, "
                    "Workbench ID, no AA). white = both, red = target only, cyan = render only", fill=(230, 230, 230))
    y = 40
    tgt = Image.fromarray((tall * 235).astype(np.uint8)).convert("RGB").crop(box)
    sheet.paste(tgt, (8, y + 18))
    dr.text((8, y), "TARGET: C2 PRESTIGE WIDE REFINED fronts (proposal) projected from C", fill=(240, 220, 150))
    tx = cw + 20
    dr.text((tx, y + 20), "vector gaps (cap H): " + ", ".join(f"{k} {v:.3f}" for k, v in vec_gaps.items()), fill=(220, 220, 220))
    y += ch + 30
    for name, ov, r in sheet_rows:
        sheet.paste(ov.crop(box), (8, y + 18))
        st = r["studio_check"] or {}
        lines = [f"{name}: whole-word IoU {r['whole_word_iou']:.4f}",
                 "per-letter IoU " + " ".join(f"{n} {r['per_letter'][n]['iou']:.3f}" for n in NAMES),
                 f"side/back px visible {r['side_or_back_px_visible']}",
                 "gaps px " + " ".join(f"{k} {v['px']}" for k, v in r["gaps"].items()),
                 f"flat-letter height spread {r['flat_letter_height_spread']:.3f}",
                 f"word width {100 * r['word_width_frac']:.1f}% W, centre offset x {100 * r['word_centre_offset_frac'][0]:+.2f}% "
                 f"y {100 * r['word_centre_offset_frac'][1]:+.2f}%"]
        if st:
            lines.append("studio: " + ", ".join(f"{c['id']} {c['value']} {'PASS' if c['passed'] else 'FAIL'}" for c in st.get("checks", [])[:4]))
        dr.text((8, y), f"Candidate {name}", fill=(240, 220, 150))
        for i, t in enumerate(lines):
            dr.text((tx, y + 20 + 16 * i), t, fill=(220, 220, 220))
        y += ch + 30
    sheet.save(out / "SILHOUETTE_COMPARISON.png")
    print(json.dumps({k: {kk: v[kk] for kk in ("whole_word_iou", "side_or_back_px_visible", "flat_letter_height_spread",
                                                  "word_width_frac", "word_centre_offset_frac", "margins_frac_left_right")}
                      for k, v in res["candidates"].items()}, indent=1))
    print("vector gaps (H):", vec_gaps)
    for k, v in res["candidates"].items():
        print(k, "gaps", {g: x["cap_H"] for g, x in v["gaps"].items()}, "IoU", {n: v["per_letter"][n]["iou"] for n in NAMES})
        print("  studio:", v["studio_stdout"][-300:])


if __name__ == "__main__":
    main()
