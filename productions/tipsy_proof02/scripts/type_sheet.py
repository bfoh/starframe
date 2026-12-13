#!/usr/bin/env python3
"""Gate A evidence: the three upright candidates at normal viewing size, with measurements.

    python3 type_sheet.py CANDIDATES_DIR --out SHEET.png --json METRICS.json

Each candidate's cleaned trace (word_clean.json) is rasterised in the logo's warm white
(254, 250, 244, measured on the approved logo) on the OTTV navy, at:
  - a 1280x720 title frame, word 62 % of the frame width ("normal viewing size");
  - a 320x180 frame (phone / thumbnail size), shown 2x with nearest-neighbour;
  - the same 320x180 frame blurred (sigma 1.2 px), a robustness check for silhouettes.
The approved italic logo (tipsy_pilot001/brand/tipsy_crop.png, read in place) heads the sheet
for comparison. Metrics per candidate (MEASURED on the traced polygons, H = cap height):
stem verticality, cap/baseline deviation of flat-topped letters, round overshoot, stem and bar
weights and their spread, letter widths, gaps, counter area of the P, word width.
"""
import argparse
import json
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "lib" / "starframe").is_dir())
LOGO_PNG = ROOT / "productions" / "tipsy_pilot001" / "brand" / "tipsy_crop.png"
WHITE = (254, 250, 244)
NAVY = (8, 14, 39)
NAMES = "TIPSY"


def load(path):
    d = json.load(open(path))
    G = [[np.array(p, float) for p in g["polys"]] for g in d["glyphs"]]
    base = float(np.median([g[0][:, 1].min() for g in G]))
    top = float(np.median([g[0][:, 1].max() for g in G]))
    H = top - base
    G = [[(p - [0, base]) / H for p in g] for g in G]
    x0 = min(g[0][:, 0].min() for g in G)
    G = [[p - [x0, 0] for p in g] for g in G]
    return G


def raster(G, W, Hh, word_frac=0.62, ss=4, blur=0.0):
    wordw = max(g[0][:, 0].max() for g in G)
    s = word_frac * W / wordw
    img = Image.new("L", (W * ss, Hh * ss), 0)
    dr = ImageDraw.Draw(img)
    ox = (W - wordw * s) / 2
    oy = Hh / 2 + 0.5 * s
    for g in G:
        dr.polygon([((ox + x * s) * ss, (oy - y * s) * ss) for x, y in g[0]], fill=255)
        for h in g[1:]:
            dr.polygon([((ox + x * s) * ss, (oy - y * s) * ss) for x, y in h], fill=0)
    m = img.resize((W, Hh), Image.LANCZOS)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    a = np.array(m, float)[..., None] / 255
    rgb = np.array(NAVY) * (1 - a) + np.array(WHITE) * a
    return Image.fromarray(rgb.round().astype(np.uint8))


def edges(p):
    return [(p[i], p[(i + 1) % len(p)]) for i in range(len(p))]


def metrics(G):
    out = {}
    wordw = max(g[0][:, 0].max() for g in G)
    out["word_width_H"] = round(float(wordw), 3)
    # verticality: long edges (> 0.3 H) that are near-vertical
    angs = []
    for g in G:
        for p in g:
            for a, b in edges(p):
                v = b - a
                if np.hypot(*v) > 0.25:
                    ang = math.degrees(math.atan2(v[0], v[1])) % 180
                    ang = ang if ang < 90 else ang - 180
                    if abs(ang) < 15:          # stems and stem-like sides (not the Y's arms)
                        angs.append(ang)
    out["stem_angle_deg_max_abs"] = round(float(max(abs(a) for a in angs)), 3) if angs else None
    tops, bots = [], []
    for n, g in zip(NAMES, G):
        if n in "TIPY":
            tops.append(g[0][:, 1].max()); bots.append(g[0][:, 1].min())
    out["flat_top_dev_H"] = round(float(max(abs(t - 1) for t in tops)), 4)
    out["flat_base_dev_H"] = round(float(max(abs(b) for b in bots)), 4)
    S = G[3][0]
    out["S_overshoot_top_bottom_H"] = [round(float(S[:, 1].max() - 1), 4), round(float(-S[:, 1].min()), 4)]
    # weights: I width = stem; T bar thickness at the arm end; P stem via row scan
    I = G[1][0]
    out["stem_I_H"] = round(float(I[:, 0].max() - I[:, 0].min()), 4)
    T = G[0][0]
    xr = T[:, 0].max()
    near = T[np.abs(T[:, 0] - xr) < 0.02]
    out["bar_T_H"] = round(float(near[:, 1].max() - near[:, 1].min()), 4)
    widths = [round(float(g[0][:, 0].max() - g[0][:, 0].min()), 3) for g in G]
    out["widths_H"] = dict(zip(NAMES, widths))
    gaps = []
    for i in range(4):
        gaps.append(round(float(G[i + 1][0][:, 0].min() - G[i][0][:, 0].max()), 3))
    out["bbox_gaps_H"] = dict(zip(["TI", "IP", "PS", "SY"], gaps))

    def area(p):
        return 0.5 * float(np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1]))
    P = G[2]
    out["P_counter_area_H2"] = round(abs(area(P[1])), 4) if len(P) > 1 else 0.0
    out["ink_area_H2"] = round(sum(abs(area(g[0])) - sum(abs(area(h)) for h in g[1:]) for g in G), 3)
    out["ink_density"] = round(out["ink_area_H2"] / wordw, 3)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cand_dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    cd = pathlib.Path(a.cand_dir)
    keys = sorted(p.name for p in cd.iterdir() if (p / "word_clean.json").exists())
    font = ImageFont.load_default()
    rowh = 360 + 28
    W = 640 + 12 + 640 + 12 + 640
    sheet = Image.new("RGB", (W, 60 + 200 + len(keys) * rowh), (24, 24, 28))
    dr = ImageDraw.Draw(sheet)
    dr.text((10, 8), "OFFICIAL TIPSY TV Proof 02, Gate A: upright candidates (PROPOSALS; the approved logo is unchanged)", fill=(235, 235, 235), font=font)
    dr.text((10, 24), "left: 1280x720 title frame shown at 50%   middle: 320x180 frame shown 2x   right: 320x180 blurred 1.2 px, 2x", fill=(200, 200, 200), font=font)
    logo = Image.open(LOGO_PNG).convert("RGB")
    lh = 180
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    sheet.paste(logo, (10, 44))
    dr.text((20 + logo.width, 50), "approved static logo (italic), for comparison", fill=(200, 200, 200), font=font)
    allm = {}
    for r, k in enumerate(keys):
        G = load(cd / k / "word_clean.json")
        m = metrics(G)
        allm[k] = m
        y = 60 + 200 + r * rowh
        big = raster(G, 1280, 720).resize((640, 360), Image.LANCZOS)
        small = raster(G, 320, 180).resize((640, 360), Image.NEAREST)
        blur = raster(G, 320, 180, blur=1.2).resize((640, 360), Image.NEAREST)
        sheet.paste(big, (0, y)); sheet.paste(small, (652, y)); sheet.paste(blur, (1304, y))
        txt = (f"{k}   stems max {m['stem_angle_deg_max_abs']} deg from vertical   flat tops/base dev "
               f"{m['flat_top_dev_H']}/{m['flat_base_dev_H']} H   stem I {m['stem_I_H']} H  bar T {m['bar_T_H']} H   "
               f"word {m['word_width_H']} H   gaps {m['bbox_gaps_H']}   P counter {m['P_counter_area_H2']} H2")
        dr.text((10, y + 362), txt, fill=(235, 235, 235), font=font)
        big_full = raster(G, 1280, 720)
        big_full.save(cd / k / "silhouette_1280x720.png")
        raster(G, 320, 180).save(cd / k / "silhouette_320x180.png")
    sheet.save(a.out)
    json.dump(allm, open(a.json, "w"), indent=1)
    for k, m in allm.items():
        print(k, json.dumps(m))


if __name__ == "__main__":
    main()
