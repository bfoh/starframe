#!/usr/bin/env python3
"""Exposure / contrast measurements for the H04 lighting studies (B and C cameras, unchanged since H03 v3). System python.

    python3 lightstudy_h04.py OUT.json LABEL=DIR [LABEL=DIR ...]      (DIR holds B_0001.png and C_0001.png)

The masks come from the H03 v3 ID passes (renders/H03_{B,C}_v3_id): same camera and the same C2 master letters, so they
apply to any lighting. Every frame is compared at the size of the first DIR's frames (H03 v3 is downscaled with LANCZOS).
All values are display-referred (the PNG after Filmic + exposure), luma Rec.709, MEASURED.
"""
import colorsys
import json
import pathlib
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import qc_h03 as Q  # noqa: E402


def mask_at(comp, size):
    m, glyph = Q.masks(f"renders/H03_{comp}_v3_id/{comp}_0001.png")
    out = {}
    for k, v in m.items():
        out[k] = np.asarray(Image.fromarray(v.astype(np.uint8) * 255).resize(size, Image.NEAREST)) > 127
    g = np.asarray(Image.fromarray(glyph.view(np.uint32).astype(np.uint32)).resize(size, Image.NEAREST)).view("U1")
    # shrink class masks by one px so resampled edges do not mix classes
    for k in ("front", "bevel", "side"):
        out[k] = ndimage.binary_erosion(out[k], iterations=1)
    return out, g


def measure(path, comp, size):
    im = np.asarray(Image.open(path).convert("RGB").resize(size, Image.LANCZOS)).astype(float) / 255
    L = Q.luma(im)
    m, glyph = mask_at(comp, size)
    r = {}
    for k in ("front", "side", "bevel"):
        v = L[m[k]]
        r[k] = {"median": round(float(np.median(v)), 4), "p5": round(float(np.percentile(v, 5)), 4),
                "p10": round(float(np.percentile(v, 10)), 4), "p90": round(float(np.percentile(v, 90)), 4),
                "p95": round(float(np.percentile(v, 95)), 4), "px": int(v.size)}
    b = im[m["bevel"]]
    r["bevel"]["clip_frac"] = round(float((b >= 0.98).any(-1).mean()), 5)
    hsv = np.array([colorsys.rgb_to_hsv(*c) for c in b[::max(1, len(b) // 4000)]])
    bright = hsv[:, 2] > 0.35
    r["bevel"]["gold_sat_median"] = round(float(np.median(hsv[bright, 1])), 3) if bright.any() else None
    r["bevel"]["gold_hue_deg"] = round(float(np.median(hsv[bright, 0]) * 360), 1) if bright.any() else None
    env = L[m["env"]]
    letters_rows = np.nonzero(m["letters"].any(1))[0]
    base = int(letters_rows.max())
    sky = m["env"].copy()
    sky[base - 2:, :] = False if comp == "C" else sky[base - 2:, :]
    r["env_median"] = round(float(np.median(env)), 4)
    r["backdrop_median_above_base"] = round(float(np.median(L[sky])), 4) if comp == "C" else None
    r["frame_p1"] = round(float(np.percentile(L, 1)), 4)
    r["frame_p99"] = round(float(np.percentile(L, 99)), 4)
    r["front_over_env"] = round(r["front"]["median"] / max(r["env_median"], 1e-4), 2)
    r["side_over_env"] = round(r["side"]["median"] / max(r["env_median"], 1e-4), 2)
    r["side_detail_p90_p10"] = round(r["side"]["p90"] - r["side"]["p10"], 4)
    g = Q.gradient_per_glyph(L, glyph)
    if g:
        tops = [v["top"] for v in g.values()]
        r["front_top_bottom"] = {k: [round(v["top"], 3), round(v["bottom"], 3)] for k, v in g.items()}
        r["front_falloff_mean"] = round(float(np.mean([(v["top"] - v["bottom"]) / max(v["top"], 1e-3)
                                                       for v in g.values()])), 3)
        r["across_word_top_spread"] = round(float(max(tops) - min(tops)), 3)
    if comp == "B":
        envcols = np.nonzero(~m["letters"].any(0))[0]
        prof = np.median(L[:, envcols], 1)
        d = np.abs(np.diff(ndimage.uniform_filter1d(prof, 3)))
        r["horizon"] = {"row_frac": round(int(d.argmax()) / size[1], 3), "max_step": round(float(d.max()), 4),
                        "contrast_6rows": round(float(prof[max(0, d.argmax() - 6)] - prof[min(len(prof) - 1, d.argmax() + 6)]), 4)}
    else:
        cf = Q.c_floor(im, L, m, glyph, r["front"]["median"])
        r["floor_reflection_over_front"] = round(cf["reflection_over_front"], 3)
        r["floor_reflection_p99"] = round(cf["reflection_p99_luma"], 3)
        r["seam_step"] = cf["seam"] and round(cf["seam"]["max_row_step"], 4)
        r["red_under_T_p99.9"] = round(cf["red_excess_under_T_p99.9"], 3)
    return r


if __name__ == "__main__":
    out = sys.argv[1]
    pairs = [a.split("=", 1) for a in sys.argv[2:]]
    size = Image.open(pathlib.Path(pairs[0][1]) / "B_0001.png").size
    res = {"size": size, "studies": {}}
    for lab, d in pairs:
        res["studies"][lab] = {c: measure(pathlib.Path(d) / f"{c}_0001.png", c, size) for c in "BC"}
    json.dump(res, open(out, "w"), indent=1)
    keys = [("B", lambda r: r["front"]["median"], "B front med"), ("B", lambda r: r["side"]["median"], "B side med"),
            ("B", lambda r: r["side_detail_p90_p10"], "B side p90-p10"), ("B", lambda r: r["side_over_env"], "B side/env"),
            ("B", lambda r: r["horizon"]["max_step"], "B horizon step"), ("B", lambda r: r["frame_p1"], "B black p1"),
            ("B", lambda r: r["bevel"]["clip_frac"], "B bevel clip"),
            ("C", lambda r: r["front"]["median"], "C front med"), ("C", lambda r: r.get("front_falloff_mean"), "C front falloff"),
            ("C", lambda r: r.get("across_word_top_spread"), "C across-word"), ("C", lambda r: r["side"]["median"], "C side med"),
            ("C", lambda r: r["side_over_env"], "C side/env"), ("C", lambda r: r["backdrop_median_above_base"], "C backdrop"),
            ("C", lambda r: r["front_over_env"], "C front/env"), ("C", lambda r: r["floor_reflection_over_front"], "C floor refl/front"),
            ("C", lambda r: r["bevel"]["clip_frac"], "C bevel clip"), ("C", lambda r: r["bevel"]["gold_sat_median"], "C gold sat"),
            ("C", lambda r: r["frame_p1"], "C black p1")]
    labs = [p[0] for p in pairs]
    print(f"{'':22s}" + "".join(f"{l:>12s}" for l in labs))
    for comp, fn, name in keys:
        print(f"{name:22s}" + "".join(f"{(fn(res['studies'][l][comp]) if fn(res['studies'][l][comp]) is not None else float('nan')):12.4f}" for l in labs))
