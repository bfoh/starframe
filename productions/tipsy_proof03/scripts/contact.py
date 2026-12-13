#!/usr/bin/env python3
"""contact.py FRAMES_DIR OUT.png --frames a,b,c|every6 --first 144 --last 311 [--cols 6] [--width 320] [--title T]"""
import argparse, pathlib
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser()
ap.add_argument("dir"); ap.add_argument("out"); ap.add_argument("--frames", default="every6")
ap.add_argument("--first", type=int, default=144); ap.add_argument("--last", type=int, default=311)
ap.add_argument("--cols", type=int, default=6); ap.add_argument("--width", type=int, default=320); ap.add_argument("--title", default="")
a = ap.parse_args()
d = pathlib.Path(a.dir)
if a.frames.startswith("every"):
    k = int(a.frames[5:]); fr = list(range(a.first, a.last + 1, k)) + ([a.last] if (a.last - a.first) % k else [])
else:
    fr = [int(x) for x in a.frames.split(",")]
fr = [f for f in fr if (d / f"f{f:04d}.png").exists()]
w = a.width; h = w * 9 // 16
rows = (len(fr) + a.cols - 1) // a.cols
im = Image.new("RGB", (a.cols * (w + 4) + 4, rows * (h + 18) + 26), (12, 12, 14)); dr = ImageDraw.Draw(im)
dr.text((6, 6), a.title, fill=(230, 230, 230))
for i, f in enumerate(fr):
    x, y = 4 + (i % a.cols) * (w + 4), 26 + (i // a.cols) * (h + 18)
    im.paste(Image.open(d / f"f{f:04d}.png").convert("RGB").resize((w, h), Image.LANCZOS), (x, y + 14))
    dr.text((x + 2, y), f"f{f}  {f/24:.2f} s", fill=(220, 220, 220))
im.save(a.out); print(a.out, len(fr))
