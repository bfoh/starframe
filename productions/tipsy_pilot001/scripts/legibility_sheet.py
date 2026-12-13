#!/usr/bin/env python3
"""PROOF_01_V2_LEGIBILITY_CONTACT_SHEET.png and the frame-by-frame legibility table near the reveal.

    python3 legibility_sheet.py --clay DIR --lit DIR --legibility QC_frames.json --first F --out PNG
        [--table OUT.md] [--from 228] [--to 296] [--step 2]

Part 1 (the spec's contact sheet): local frames 0, 36, 72, 95, 108, 120, 132, 144, 167 (global +144), clay
row and lit row, each labelled OUTSIDE the picture with global frame, global time and local frame, plus the
legibility proxy (word score, readable letters) for that frame.
Part 2 (frame-by-frame near the reveal): clay frames from --from to --to every --step, small, with the
proxy under each; a green bar under the run that LEG-FIRST reports (first sustained legibility), drawn
outside the footage. The proxy is a geometric estimate (word_legibility.py), INFERRED, not a viewer test.
"""
import argparse
import json
import pathlib

from PIL import Image, ImageDraw

SPEC_LOCAL = [0, 36, 72, 95, 108, 120, 132, 144, 167]
G0 = 144

ap = argparse.ArgumentParser()
ap.add_argument("--clay", required=True)
ap.add_argument("--lit")
ap.add_argument("--legibility", required=True)
ap.add_argument("--first", type=int, required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--table")
ap.add_argument("--from", dest="f_from", type=int, default=228)
ap.add_argument("--to", type=int, default=296)
ap.add_argument("--step", type=int, default=2)
a = ap.parse_args()
LEG = {r["frame"]: r for r in json.load(open(a.legibility))}


def frame(d, g):
    p = pathlib.Path(d) / "frames" / f"f{g:04d}.png"
    return Image.open(p).convert("RGB") if p.exists() else None


def leg_txt(g):
    r = LEG.get(g)
    return f"proxy word {r['word']:.2f}, letters {r['readable_letters']}/5" if r else "proxy n/a"


tw, th = 384, 216
lab = 34
rows = [("CLAY", a.clay)] + ([("LIT", a.lit)] if a.lit else [])
part1_h = 40 + len(rows) * (th + lab) + 10
sm_w, sm_h = 192, 108
n2 = len(range(a.f_from, a.to + 1, a.step))
cols2 = 10
rows2 = (n2 + cols2 - 1) // cols2
part2_h = 50 + rows2 * (sm_h + 44)
W = max(len(SPEC_LOCAL) * tw, cols2 * sm_w)
sheet = Image.new("RGB", (W, part1_h + part2_h + 40), (255, 255, 255))
d = ImageDraw.Draw(sheet)
d.text((8, 8), "OFFICIAL TIPSY TV - PROOF 01 V2 - legibility contact sheet (spec frames; labels are outside the "
               "picture; the review video itself carries no captions)", fill=(0, 0, 0))
y = 40
for name, src in rows:
    for k, lf in enumerate(SPEC_LOCAL):
        g = G0 + lf
        x = k * tw
        im = frame(src, g)
        d.text((x + 4, y + 2), f"{name}  global {g} = {g / 24:.2f} s  (local {lf})", fill=(20, 20, 20))
        d.text((x + 4, y + 17), leg_txt(g), fill=(0, 110, 0) if LEG.get(g, {}).get("word", 0) >= 0.5 else (120, 120, 120))
        if im:
            sheet.paste(im.resize((tw - 4, th)), (x, y + lab))
        else:
            d.rectangle([x, y + lab, x + tw - 4, y + lab + th], outline=(200, 0, 0))
            d.text((x + 10, y + lab + 10), "frame not rendered", fill=(200, 0, 0))
    y += th + lab
y = part1_h
d.text((8, y + 6), f"Frame by frame near the reveal (clay, global {a.f_from}-{a.to} every {a.step}): legibility proxy "
                   f"under each frame; green bar = the first sustained run (LEG-FIRST = global {a.first} = "
                   f"{a.first / 24:.2f} s). INFERRED estimate; the viewer test is the critics' and the Director's.",
       fill=(0, 0, 0))
y += 30
for k, g in enumerate(range(a.f_from, a.to + 1, a.step)):
    x = (k % cols2) * sm_w
    yy = y + (k // cols2) * (sm_h + 44)
    im = frame(a.clay, g)
    if im:
        sheet.paste(im.resize((sm_w - 4, sm_h)), (x, yy))
    r = LEG.get(g)
    d.text((x + 2, yy + sm_h + 2), f"g{g} {g / 24:.2f}s", fill=(20, 20, 20))
    if r:
        d.text((x + 2, yy + sm_h + 15), f"w {r['word']:.2f} L{r['readable_letters']}", fill=(20, 20, 20))
    if g >= a.first:
        d.rectangle([x, yy + sm_h + 30, x + sm_w - 4, yy + sm_h + 36], fill=(0, 160, 0))
sheet = sheet.crop((0, 0, W, y + rows2 * (sm_h + 44) + 10))
sheet.save(a.out)
print(a.out, sheet.size)
if a.table:
    lines = ["| global | time s | local | word score | readable letters | longest run | T I P S Y scores |",
             "|---|---|---|---|---|---|---|"]
    for g in range(a.f_from, a.to + 1):
        r = LEG.get(g)
        if not r:
            continue
        sc = " ".join(f"{r['letters'][n]['score']:.2f}" for n in "TIPSY")
        lines.append(f"| {g} | {g / 24:.3f} | {g - G0} | {r['word']:.2f} | {r['readable_letters']} | {r['longest_run']} | {sc} |")
    pathlib.Path(a.table).write_text(
        "# Frame-by-frame legibility proxy near the reveal (MEASURED geometry, INFERRED readability)\n\n"
        "From word_legibility.py on the ID pass rendered for every frame (stages/blocking/v8_id_all). "
        "Score per letter = in-frame share x unoccluded front-face share x foreshortening x size ramps; word = "
        "minimum over letters. Practice thresholds, to be calibrated against what people actually read.\n\n"
        + "\n".join(lines) + "\n")
    print(a.table)
