#!/usr/bin/env python3
"""Storyboard sheets from storyboard/panels (system python + Pillow).

    python3 sb_sheets.py            -> storyboard/STORYBOARD_A.png, _B.png, _C.png, OVERVIEW_ABC.png
"""
import json
import pathlib
import textwrap

from PIL import Image, ImageDraw, ImageFont

SB = pathlib.Path(__file__).resolve().parents[1]
PAN = SB / "panels"
LOG = {p["id"]: p for p in json.load(open(PAN / "panels.json"))["panels"]}
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_h1 = ImageFont.truetype(FONT, 30, index=1)
f_h2 = ImageFont.truetype(FONT, 17)
f_id = ImageFont.truetype(FONT, 15, index=1)
f_tx = ImageFont.truetype(FONT, 14)
BG, FG, DIM, ACC = (18, 18, 18), (235, 232, 226), (150, 146, 140), (254, 143, 64)
PW, PH, CAP, GAP, PAD = 480, 200, 62, 18, 36


def cell(draw, sheet, pid, x, y, label=None):
    im = Image.open(PAN / f"{pid}.png").convert("RGB")
    sheet.paste(im, (x, y))
    draw.rectangle([x - 1, y - 1, x + PW, y + PH], outline=(60, 60, 60))
    p = LOG[pid]
    head = f"{label or pid}   {p['t']}   {p['f']}"
    draw.text((x, y + PH + 6), head, font=f_id, fill=ACC)
    for i, line in enumerate(textwrap.wrap(p["beat"], 64)[:2]):
        draw.text((x, y + PH + 25 + i * 17), line, font=f_tx, fill=FG)


def sheet(name, title, sub, rows, cols, foot):
    w = PAD * 2 + cols * PW + (cols - 1) * GAP
    nrows = sum(1 if isinstance(r, list) else 0 for r in rows) + 0
    h = PAD + 92 + sum((PH + CAP + GAP) if isinstance(r, list) else 34 for r in rows) + 60
    s = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(s)
    d.text((PAD, PAD - 6), title, font=f_h1, fill=FG)
    d.text((PAD, PAD + 36), sub, font=f_h2, fill=DIM)
    y = PAD + 92
    for r in rows:
        if isinstance(r, str):
            d.text((PAD, y + 6), r, font=f_id, fill=ACC)
            y += 34
            continue
        for i, item in enumerate(r):
            pid, label = item if isinstance(item, tuple) else (item, None)
            cell(d, s, pid, PAD + i * (PW + GAP), y, label)
        y += PH + CAP + GAP
    d.text((PAD, h - 44), foot, font=f_tx, fill=DIM)
    s.save(SB / name)
    print("wrote", SB / name, s.size)


FOOT = ("Storyboard stills, Blender 3.6 Cycles CPU, 480x200 (2.40:1), built from the traced logo "
        "(TRACE-IOU 0.9988). Not look-dev, not approved. Times are proposals (PLAN.md).")
sheet("STORYBOARD_A.png", "A · LIGHT IN THE CUT (recommended)",
      "Two strikes of light cut the dark into an M; we fly into the cut, find it full of warm light, "
      "and come back out to MICAF STUDIOS.",
      ["THEATRICAL 15.0 s · 360 frames @ 24",
       ["A1", "A2", "A3", "A4"], ["A5", "A6", "A7", ("A7b", "A7b (alt.)")], ["A8", "A9", "A10", "A11"],
       "STING 4.5 s · 108 frames (mark-first; S3 and S4 are the A5 and A6 images at sting timing)",
       ["S1", "S2", ("A5", "S3 ≈ A5"), ("A6", "S4 ≈ A6")], ["S5"]],
      4, FOOT)
sheet("STORYBOARD_B.png", "B · THE GRADIENT OPENS (closest to the Netflix sting)",
      "The flat M arrives; we push into the bridge where red turns orange; the gradient opens into warm sheets.",
      [["B1", "B2", "B3"], ["B4", "B5", "B6"]], 3, FOOT)
sheet("STORYBOARD_C.png", "C · THE BRIDGE SLIDES HOME (object performance)",
      "Three monoliths in the dark; the Bridge rises up its own diagonal between the pillars like a keystone, "
      "and light blazes through the closing gaps.",
      [["C1", "C2", "C3"], ["C4", "C5", "C6"]], 3, FOOT)
sheet("OVERVIEW_ABC.png", "MICAF STUDIOS ident 01: three directions",
      "A recommended · B closest to the reference (highest copy risk) · C least like the reference, most monumental",
      ["A · LIGHT IN THE CUT", ["A3", "A5", "A6", "A10"],
       "B · THE GRADIENT OPENS", ["B2", "B3", "B4", "B6"],
       "C · THE BRIDGE SLIDES HOME", ["C1", "C3", "C4", "C6"]], 4, FOOT)
