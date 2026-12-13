#!/usr/bin/env python3
"""Proof 01 comparison against the selected OFFICIAL TIPSY TV logo (read in place from the pack).

    python3 logo_comparison_sheet.py --out PNG [--end-clay PNG] [--end-lit PNG]

Rows: (1) the selected concept reference with the traced TIPSY crop box; (2) the crop, the trace overlay
(trace vs source mask) and the cleaned-outline overlay; (3) the 3D letters' front orthographic render
and its silhouette overlay against the crop (white = both, red = logo only, cyan = render only);
(4) the proof's last frame (global 311) in clay and lit, i.e. the perspective hero view, beside the
crop. Measurements are read from the reports next to each image; nothing is recomputed here.
"""
import argparse
import json
import pathlib

from PIL import Image, ImageDraw

PROD = pathlib.Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True)
ap.add_argument("--end-clay")
ap.add_argument("--end-lit")
a = ap.parse_args()
crop = json.load(open(PROD / "brand" / "tipsy_crop.json"))
G = PROD / "stages" / "lookdev" / "geometry_inspection"
W = 1920


def fit(im, w, h):
    im = im.convert("RGB")
    s = min(w / im.width, h / im.height)
    return im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)


def md_checks(p):
    out = []
    if pathlib.Path(p).exists():
        for ln in pathlib.Path(p).read_text().splitlines():
            if ln.startswith("| ") and ln.count("|") >= 5 and not ln.startswith("| Check") and "---" not in ln:
                c = [t.strip() for t in ln.strip("|").split("|")]
                out.append(f"{c[0]} = {c[1]} ({c[2]}) {c[3]}")
    return out


rows = []
ref = Image.open(crop["source"]).convert("RGB")
r1 = fit(ref, W - 40, 520)
d1 = ImageDraw.Draw(r1)
s = r1.width / ref.width
x0, y0, x1, y1 = crop["crop_box_px"]
d1.rectangle([x0 * s, y0 * s, x1 * s, y1 * s], outline=(255, 220, 0), width=3)
rows.append(("1. Selected concept reference (pack 01_APPROVED_BRAND_REFERENCE, sha256 "
             f"{crop['sha256'][:12]}...), yellow box = the TIPSY band traced for 3D", [r1]))
rows.append(("2. Crop | trace overlay (trace rasterised vs source mask) | cleaned outline overlay",
             [fit(Image.open(PROD / "brand" / n), 620, 240) for n in
              ("tipsy_crop.png", "tipsy_overlay.png", "tipsy_clean_overlay.png")]))
rows.append(("3. 3D letters, front orthographic (clay) | silhouette overlay vs the crop: white both, red logo only, "
             "cyan render only", [fit(Image.open(G / "views" / "v1_front" / "f0001.png"), 940, 340),
                                  fit(Image.open(G / "silhouette_vs_reference_overlay.png"), 940, 340)]))
ends = [fit(Image.open(PROD / "brand" / "tipsy_crop.png"), 620, 340)]
for p in (a.end_clay, a.end_lit):
    if p:
        ends.append(fit(Image.open(p), 620, 340))
rows.append(("4. Logo crop | proof last frame, global 311, clay | lit: the perspective hero view (front-left, "
             "~25 deg, low), not a flat lock-up", ends))
text = ["MEASURED", "  trace fidelity (logo_reconstruct): " + "; ".join(md_checks(PROD / "brand" / "tipsy_fidelity.md")),
        "  outline clean (outline_clean): " + "; ".join(md_checks(PROD / "brand" / "tipsy_clean_clean.md")),
        "  3D front silhouette vs crop (silhouette_compare --align bbox): "]
text += ["    " + t for t in md_checks(G / "silhouette_vs_reference.md")]
text += ["", "DOCUMENTED AMBIGUITIES (awaiting Director decision; nothing was redrawn):",
         "  A1 slant: the selected raster's TIPSY leans ~10.4 deg; the brand bible asks for upright typography with "
         "'no aggressive sporting italics'. Built as drawn.",
         "  A2 the reference is a raster concept (thin anti-aliased edges, soft corners); the clean outline straightens "
         "27 runs and sharpens 31 corners (max move 0.44 px at crop scale).",
         "  A3 depth (0.40 cap height) and bevel (0.012 cap height) are proof choices; the reference shows no extrusion.",
         "  A4 the reference's wordmark sits inside a portal frame drawn slightly in perspective; Proof 01 has no "
         "portal, OFFICIAL or TV (not in this proof's scope).",
         "  A5 the hero view (row 4) is a 3D perspective view by design (the brief's alignment point), so it cannot "
         "match the flat logo pixel for pixel; the flat lock-up comparison is row 3."]
rh = sum(max(im.height for im in ims) + 30 for _, ims in rows) + 24 * len(text) + 80
sheet = Image.new("RGB", (W, rh), (255, 255, 255))
d = ImageDraw.Draw(sheet)
d.text((12, 10), "OFFICIAL TIPSY TV - PROOF 01 V2 - comparison with the selected logo", fill=(0, 0, 0))
y = 36
for title, ims in rows:
    d.text((12, y), title, fill=(30, 30, 30))
    y += 20
    x = 20
    for im in ims:
        sheet.paste(im, (x, y))
        x += im.width + 20
    y += max(im.height for im in ims) + 10
for t in text:
    d.text((12, y), t, fill=(20, 20, 20))
    y += 22
sheet.save(a.out)
print(a.out, sheet.size)
