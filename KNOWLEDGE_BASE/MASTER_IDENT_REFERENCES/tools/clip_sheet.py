#!/usr/bin/env python3
"""Timecoded contact sheet of a clip (PyAV + PIL), one cell every --every frames, labelled k / seconds.

    <rea-video venv>/bin/python clip_sheet.py CLIP.mp4 OUT.png --every 6 [--start 0] [--end N] [--cols 5]
        [--cellw 400] [--fps 24]
"""
import argparse

import av
from PIL import Image, ImageDraw, ImageFont

F = "/System/Library/Fonts/Supplemental/Arial.ttf"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("out")
    ap.add_argument("--every", type=int, default=6)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=10 ** 9)
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--cellw", type=int, default=400)
    ap.add_argument("--fps", type=float, default=24.0)
    a = ap.parse_args()
    c = av.open(a.clip)
    cells = []
    for k, fr in enumerate(c.decode(c.streams.video[0])):
        if k < a.start or k > a.end or (k - a.start) % a.every:
            continue
        im = fr.to_image()
        im = im.resize((a.cellw, int(im.height * a.cellw / im.width)), Image.LANCZOS)
        cells.append((k, im))
    if not cells:
        raise SystemExit("no frames")
    w, h = cells[0][1].size
    rows = (len(cells) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * (w + 4) + 4, rows * (h + 4) + 4), (12, 12, 12))
    d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(F, 15)
    for n, (k, im) in enumerate(cells):
        x, y = 4 + (n % a.cols) * (w + 4), 4 + (n // a.cols) * (h + 4)
        sheet.paste(im, (x, y))
        lab = f"k {k}  {k / a.fps:5.2f} s"
        d.rectangle([x, y, x + 8 + 8 * len(lab), y + 20], fill=(0, 0, 0))
        d.text((x + 4, y + 2), lab, fill=(255, 255, 255), font=font)
    sheet.save(a.out)
    print(a.out, sheet.size, len(cells), "cells")


if __name__ == "__main__":
    main()
