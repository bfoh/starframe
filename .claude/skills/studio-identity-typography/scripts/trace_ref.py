#!/usr/bin/env python3
"""Silhouette reference for a SUBSET of a traced logo (e.g. only the reel),
rasterised from the trace polygons into the brand frame.

    python3 trace_ref.py LOGO.json --glyphs 9,8,14 --out REF.png [--frame 1920x1080]
        [--box X,Y,W,H] [--res 960x540]

Use it when the subset overlaps other marks in pixel space (the HOME MADE reel
sits under the roof), so the approved image cannot simply be cropped. The
trace itself matches the logo at TRACE-IOU >= 0.99 (logo_reconstruct.py), so
this reference inherits that fidelity. White = logo, black = background.
"""
import argparse
import json
import pathlib

from PIL import Image, ImageDraw


def make(logo_json, glyphs, out, frame=(1920, 1080), box=None, res=(960, 540), ss=4):
    d = json.load(open(logo_json))
    iw, ih = d["image_size"]
    s = d["metres_per_px"]
    fw, fh = frame
    if box is None:
        w = fw * 5 / 6
        box = ((fw - w) / 2, (fh - w * ih / iw) / 2, w, w * ih / iw)
    x0, y0, bw, bh = box
    k = bw / iw                                  # image px -> frame px
    sx, sy = res[0] / fw * ss, res[1] / fh * ss
    im = Image.new("L", (res[0] * ss, res[1] * ss), 0)
    dr = ImageDraw.Draw(im)
    for gi in glyphs:
        for j, poly in enumerate(d["glyphs"][gi]["polys"]):
            pts = [((x / s + iw / 2) * k + x0, (ih / 2 - y / s) * k + y0) for x, y in poly]
            dr.polygon([(px * sx, py * sy) for px, py in pts], fill=255 if j == 0 else 0)
    im = im.resize(res, Image.LANCZOS)
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    im.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("logo_json")
    ap.add_argument("--glyphs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--frame", default="1920x1080")
    ap.add_argument("--box", default=None)
    ap.add_argument("--res", default="960x540")
    a = ap.parse_args()
    print(make(a.logo_json, [int(v) for v in a.glyphs.split(",")], a.out,
               tuple(int(v) for v in a.frame.split("x")),
               tuple(float(v) for v in a.box.split(",")) if a.box else None,
               tuple(int(v) for v in a.res.split("x"))))
