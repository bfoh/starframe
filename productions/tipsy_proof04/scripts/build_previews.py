#!/usr/bin/env python3
"""Proof 04 preview videos (system Python + ffmpeg, -nostdin).

    python3 build_previews.py

From stages/wb/{A1,A2,A3}_clay/frames (Workbench clay, 640x360, global frames 144-311, 24 fps) writes
  review/previews/P04_{X}_clay_640x360.mp4      clean picture, normal speed (input to review_pack)
  review/previews/P04_A123_side_by_side.mp4    A1 | A2 | A3 at 600x338 each (1800 px wide: below the 1920 px rule),
                                                labelled, with a shared counter (global frame and time)
  review/blind_kit/P4_sequence_{N,R,W}.mp4      neutral: 1 s black, then the picture with a counter band under it
                                                ("frame NNN  s.ss s", local frame 1-168); no title, word or name
The blind-file -> candidate key goes to review/blind_kit/KEY_DO_NOT_SEND.json only.
"""
import json
import pathlib
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
FF = str(pathlib.Path.home() / ".local/bin/ffmpeg")
F0, F1 = 144, 311
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
VAR = ["A1v2", "A2v2", "A3v2"]
BLIND = {"N": "A3v2", "R": "A1v2", "W": "A2v2"}       # neutral names; order not alphabetical on purpose


def font(sz):
    try:
        return ImageFont.truetype(FONT, sz)
    except OSError:
        return ImageFont.load_default()


def enc(pattern, out, start=1, crf=16):
    subprocess.run([FF, "-nostdin", "-hide_banner", "-v", "error", "-y", "-framerate", "24", "-start_number", str(start),
                    "-i", str(pattern), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-movflags", "+faststart",
                    str(out)], check=True, stdin=subprocess.DEVNULL)


def frame(x, f):
    return ROOT / f"stages/wb/{x}_clay/frames/f{f:04d}.png"


def main():
    pv = ROOT / "review/previews"
    pv.mkdir(parents=True, exist_ok=True)
    bk = ROOT / "review/blind_kit"
    bk.mkdir(parents=True, exist_ok=True)
    for x in VAR:
        enc(ROOT / f"stages/wb/{x}_clay/frames/f%04d.png", pv / f"P04_{x}_clay_640x360.mp4", start=F0)
    f20, f16 = font(20), font(16)
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        w, h = 600, 338
        for i, f in enumerate(range(F0, F1 + 1)):
            im = Image.new("RGB", (3 * w + 16, h + 64), (10, 10, 12))
            dr = ImageDraw.Draw(im)
            for j, x in enumerate(VAR):
                im.paste(Image.open(frame(x, f)).convert("RGB").resize((w, h), Image.LANCZOS), (4 + j * (w + 4), 30))
                dr.text((8 + j * (w + 4), 6), f"Variant {x}", font=f20, fill=(240, 220, 150))
            dr.text((8, h + 38), f"global frame {f}   {f / 24:.2f} s   (Workbench clay blocking, internal review)", font=f16,
                    fill=(200, 200, 200))
            im.save(td / f"s{i + 1:04d}.png")
        enc(td / "s%04d.png", pv / "P04_A123_side_by_side.mp4")
    for name, x in BLIND.items():
        with tempfile.TemporaryDirectory() as td:
            td = pathlib.Path(td)
            n = 0
            for _ in range(24):
                n += 1
                Image.new("RGB", (640, 400), (0, 0, 0)).save(td / f"b{n:04d}.png")
            for i, f in enumerate(range(F0, F1 + 1)):
                n += 1
                im = Image.new("RGB", (640, 400), (0, 0, 0))
                im.paste(Image.open(frame(x, f)).convert("RGB"), (0, 0))
                ImageDraw.Draw(im).text((12, 370), f"frame {i + 1:03d}   {i / 24:.2f} s", font=f16, fill=(190, 190, 190))
                im.save(td / f"b{n:04d}.png")
            enc(td / "b%04d.png", bk / f"P4_sequence_{name}.mp4")
    json.dump({"P4_sequence_" + k: {"variant": v, "path": f"camera/{v}", "local_frame_1_is_global": F0}
               for k, v in BLIND.items()}, open(bk / "KEY_DO_NOT_SEND.json", "w"), indent=1)
    print("ok")


if __name__ == "__main__":
    main()
