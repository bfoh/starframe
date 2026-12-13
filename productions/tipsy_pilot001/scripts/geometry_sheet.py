#!/usr/bin/env python3
"""Compose PROOF_01_V2_LETTER_GEOMETRY_INSPECTION.png from geometry_inspection.py output.

    python3 geometry_sheet.py GEOM_DIR --out PNG
"""
import argparse
import json
import pathlib

from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("geom")
ap.add_argument("--out", required=True)
a = ap.parse_args()
G = pathlib.Path(a.geom)
V = json.load(open(G / "views.json"))
MI = json.load(open(G / "mesh_integrity.json"))
TILES = [("v1_front", "FRONT, orthographic (looking +y at the front faces)"),
         ("v2_high_oblique", "HIGH OBLIQUE, 35 mm, front-left, ~35 deg above"),
         ("v3_side", "SIDE, orthographic from the left (-x): one 8 m x 20 m block = common depth and height"),
         ("v4_top", "TOP, orthographic: light strips = letter tops (depth 8 m, kerning); black = their cast shadows on the floor"),
         ("v5_back", "BACK, orthographic (+y): the designed back face, mirrored by construction"),
         ("v6_wire", "WIREFRAME over clay, 35 mm front-left (faces are fan-triangulated n-gons; curved walls dense)"),
         ("sil_front", "SILHOUETTE (alpha of the front orthographic view): compared with the logo below")]
tw, th = 960, 540
cols = 2
rows = (len(TILES) + 1 + cols - 1) // cols
lab = 22
sheet = Image.new("RGB", (cols * tw, 60 + rows * (th + lab)), (255, 255, 255))
d = ImageDraw.Draw(sheet)
d.text((10, 8), "OFFICIAL TIPSY TV - PROOF 01 V2 - letter geometry inspection (the same T I P S Y meshes the "
                "proof camera flies through; resting positions, nothing animated)", fill=(0, 0, 0))
d.text((10, 28), f"cap height {V['cap_height_m']:.0f} m, extrusion depth {V['depth_m']:.0f} m (0.40 H), bevel "
                 f"{V['bevel_m']:.2f} m (0.012 H); source trace {pathlib.Path(V['logo']).name}; Cycles CPU",
       fill=(60, 60, 60))
for k, (name, title) in enumerate(TILES):
    x, y = (k % cols) * tw, 60 + (k // cols) * (th + lab)
    p = G / "views" / name / "f0001.png"
    im = Image.open(p)
    if im.mode == "RGBA":
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        sil = Image.new("RGB", im.size, (255, 255, 255))
        alpha = im.split()[3]
        sil.paste((10, 10, 10), mask=alpha)
        im = sil
    sheet.paste(im.convert("RGB").resize((tw, th)), (x, y + lab))
    d.text((x + 6, y + 4), title, fill=(20, 20, 20))
# text panel: mesh integrity + silhouette result
k = len(TILES)
x, y = (k % cols) * tw, 60 + (k // cols) * (th + lab)
d.rectangle([x, y, x + tw - 1, y + th + lab - 1], fill=(246, 246, 244))
lines = ["MEASURED (mesh_integrity.py, evaluated meshes, world scale):",
         "letter  verts  faces  non-manifold  boundary  loose  degenerate  dupes  winding  self-int  volume m3  hard-edge"]
for n, r in MI.items():
    if "error" in r:
        lines.append(f"{n}: ERROR {r['error']}")
        continue
    lines.append(f"{n:6s} {r['verts']:6d} {r['faces']:6d} {r['non_manifold_edges']:9d} {r['boundary_edges']:9d} "
                 f"{r['loose_verts']:6d} {r['degenerate_faces']:9d} {r['duplicate_verts']:6d} {r['winding_conflicts']:7d} "
                 f"{r['self_intersections']:8d} {r['signed_volume']:9.0f} {r['hard_edge_length_frac']:9.3f}")
sil = (G / "silhouette_vs_reference.md")
if sil.exists():
    lines += ["", "Silhouette vs the selected logo (silhouette_compare.py, --align bbox):"]
    for ln in sil.read_text().splitlines():
        if ln.startswith("| SIL"):
            c = [t.strip() for t in ln.strip("|").split("|")]
            lines.append(f"  {c[0]} = {c[1]}  ({c[2]})  {c[3]}")
        if "bbox alignment" in ln:
            lines.append("  " + ln.strip("- ") + " (render 960x540 vs crop 612x170: aspect, not shape)")
lines += ["", "Documented ambiguities (Director decision, not changed here):",
          " - the selected raster's TIPSY is slanted ~10.4 deg; the brand bible asks for 'upright'",
          "   typography with 'no aggressive sporting italics'. Traced as drawn.",
          " - depth 0.40 H and bevel 0.012 H are proof choices, not from the reference.",
          " - OFFICIAL, TV and the portal frame are not built for Proof 01."]
for i, ln in enumerate(lines):
    d.text((x + 10, y + 10 + i * 16), ln, fill=(20, 20, 20))
sheet.save(a.out)
print(a.out, sheet.size)
