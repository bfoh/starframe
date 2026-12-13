#!/usr/bin/env python3
"""Keyframe contact sheet: the same key frames in neutral material (clay) and under the look (lit), one column per
frame, labelled with global frame, time in the ident and shot. Missing frames are drawn as grey boxes.

    python3 keyframe_sheet.py --clay DIR --lit DIR --out PNG [--frames 144,160,...] [--title TEXT] [--width 360]
"""
import argparse
import os

from PIL import Image, ImageDraw, ImageFont

SHOTS = [(144, 172, "01 forbidden edge"), (173, 203, "02 cathedral of forms"), (204, 239, "03 discovery"),
         (240, 271, "04 impossible alignment"), (272, 311, "05 monument")]


def shot(f):
    return next((s for a, b, s in SHOTS if a <= f <= b), "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clay", required=True)
    ap.add_argument("--lit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--frames", default="144,160,176,190,204,218,230,240,250,258,264,269,276,290,311")
    ap.add_argument("--title", default="")
    ap.add_argument("--width", type=int, default=360)
    ap.add_argument("--cols", type=int, default=5)
    a = ap.parse_args()
    fs = [int(x) for x in a.frames.split(",")]
    W = a.width
    H = round(W * 9 / 16)
    font = ImageFont.load_default()
    head, lab = 28 if a.title else 6, 14
    cell_h = lab + H + 2 + H + 8
    rows = (len(fs) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (W * a.cols + 6 * (a.cols + 1), head + rows * cell_h), (18, 18, 20))
    d = ImageDraw.Draw(sheet)
    if a.title:
        d.text((8, 8), a.title + "   (top: clay / bottom: lit)", fill=(235, 235, 235), font=font)
    for i, f in enumerate(fs):
        x = 6 + (i % a.cols) * (W + 6)
        y = head + (i // a.cols) * cell_h
        d.text((x, y), f"f{f}  {f / 24:05.2f} s  {shot(f)}", fill=(225, 225, 225), font=font)
        for k, src in enumerate((a.clay, a.lit)):
            p = os.path.join(src, f"f{f:04d}.png")
            yy = y + lab + k * (H + 2)
            if os.path.exists(p):
                sheet.paste(Image.open(p).convert("RGB").resize((W, H), Image.LANCZOS), (x, yy))
            else:
                d.rectangle([x, yy, x + W - 1, yy + H - 1], fill=(60, 60, 60))
                d.text((x + 6, yy + 6), "not rendered", fill=(200, 200, 200), font=font)
    sheet.save(a.out)
    print(a.out, sheet.size)


if __name__ == "__main__":
    main()
