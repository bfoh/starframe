#!/usr/bin/env python3
"""Neutral video for blind viewers: the picture plus a counter band BELOW it (frame 001-168, seconds).
No title, no word, no production name.

    python3 blind_video.py FRAMES_DIR OUT.mp4 --first 144 --last 311
"""
import argparse
import pathlib
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

FFMPEG = str(pathlib.Path.home() / ".local/bin/ffmpeg")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames")
    ap.add_argument("out")
    ap.add_argument("--first", type=int, default=144)
    ap.add_argument("--last", type=int, default=311)
    ap.add_argument("--lead", type=int, default=24, help="black frames before the shot (counter shows ---)")
    a = ap.parse_args()
    font = ImageFont.load_default()
    with tempfile.TemporaryDirectory() as td:
        n = 0
        size = Image.open(pathlib.Path(a.frames) / f"f{a.first:04d}.png").size
        W, H = size
        for k in range(a.lead):
            can = Image.new("RGB", (W, H + 28), (0, 0, 0))
            ImageDraw.Draw(can).text((10, H + 8), "frame ---", fill=(200, 200, 200), font=font)
            can.save(f"{td}/g{n:05d}.png"); n += 1
        for f in range(a.first, a.last + 1):
            im = Image.open(pathlib.Path(a.frames) / f"f{f:04d}.png").convert("RGB")
            can = Image.new("RGB", (W, H + 28), (0, 0, 0))
            can.paste(im, (0, 0))
            loc = f - a.first + 1
            ImageDraw.Draw(can).text((10, H + 8), f"frame {loc:03d}   {(loc - 1) / 24:4.2f} s", fill=(200, 200, 200), font=font)
            can.save(f"{td}/g{n:05d}.png"); n += 1
        subprocess.run([FFMPEG, "-nostdin", "-y", "-loglevel", "error", "-framerate", "24", "-i", f"{td}/g%05d.png",
                        "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", a.out], check=True)
    print(a.out)


if __name__ == "__main__":
    main()
