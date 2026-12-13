#!/usr/bin/env python3
"""Neutral contact strips for blind reviewers (Gate D): no word, no title, no production name anywhere.

    python3 blind_chunks.py FRAMES_DIR OUT_DIR --first 144 --range 240 257 --step 1 --name chunk2

Frames are labelled only with a local frame number (1 = first frame of the shot) and the time in seconds
from the start of the shot. 4 frames per row at 480x270 (downscaled from the render), 12 per sheet.
"""
import argparse
import pathlib

from PIL import Image, ImageDraw, ImageFont


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames")
    ap.add_argument("out")
    ap.add_argument("--first", type=int, default=144)
    ap.add_argument("--range", type=int, nargs=2, required=True)
    ap.add_argument("--step", type=int, default=1)
    ap.add_argument("--name", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    fr = list(range(a.range[0], a.range[1] + 1, a.step))
    font = ImageFont.load_default()
    tw, th, cols, per = 480, 270, 4, 12
    for si in range(0, len(fr), per):
        part = fr[si:si + per]
        rows = (len(part) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + 16)), (16, 16, 16))
        d = ImageDraw.Draw(sheet)
        for k, f in enumerate(part):
            im = Image.open(pathlib.Path(a.frames) / f"f{f:04d}.png").convert("RGB").resize((tw, th), Image.LANCZOS)
            x, y = (k % cols) * tw, (k // cols) * (th + 16)
            sheet.paste(im, (x, y))
            loc = f - a.first + 1
            d.text((x + 4, y + th + 2), f"frame {loc:03d}   t = {(loc - 1) / a.fps:4.2f} s", fill=(230, 230, 230), font=font)
        p = out / f"{a.name}_{si // per + 1:02d}.png"
        sheet.save(p)
        print(p)


if __name__ == "__main__":
    main()
