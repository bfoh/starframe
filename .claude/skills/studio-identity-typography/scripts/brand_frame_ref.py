#!/usr/bin/env python3
"""Reference frame for the silhouette check: the approved logo placed in its
delivery frame by the brand rule, at the render's resolution.

    python3 brand_frame_ref.py LOGO.png --out REF.png [--frame 1920x1080]
        [--box X,Y,W,H] [--res 960x540]

--box is the logo image's box in frame pixels (default: centred, 5/6 of the
frame width — the same default as logo_to_3d.brand_frame_data). The client
logo is only read; the output belongs in the production folder, never in a
skill.
"""
import argparse
import pathlib

from PIL import Image


def make(logo, out, frame=(1920, 1080), box=None, res=(960, 540)):
    im = Image.open(logo).convert("RGB")
    fw, fh = frame
    if box is None:
        w = fw * 5 / 6
        h = w * im.height / im.width
        box = ((fw - w) / 2, (fh - h) / 2, w, h)
    x, y, w, h = box
    canvas = Image.new("RGB", frame, (0, 0, 0))
    canvas.paste(im.resize((int(round(w)), int(round(h))), Image.LANCZOS), (int(round(x)), int(round(y))))
    canvas = canvas.resize(res, Image.LANCZOS)
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("logo")
    ap.add_argument("--out", required=True)
    ap.add_argument("--frame", default="1920x1080")
    ap.add_argument("--box", default=None)
    ap.add_argument("--res", default="960x540")
    a = ap.parse_args()
    fr = tuple(int(v) for v in a.frame.split("x"))
    bx = tuple(float(v) for v in a.box.split(",")) if a.box else None
    print(make(a.logo, a.out, fr, bx, tuple(int(v) for v in a.res.split("x"))))
