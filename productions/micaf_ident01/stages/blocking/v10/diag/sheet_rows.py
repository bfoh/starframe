"""Rows of frames from several folders, one row per (label, folder), the same frames in every row.
usage: sheet_rows.py OUT SCALE FRAMES LABEL=DIR [LABEL=DIR ...]   (FRAMES: comma list)"""
import sys, pathlib
from PIL import Image, ImageDraw
out, sc, frames = sys.argv[1], float(sys.argv[2]), [int(x) for x in sys.argv[3].split(",")]
rows = [a.split("=", 1) for a in sys.argv[4:]]
w = h = None
tiles = []
for lab, d in rows:
    r = []
    for f in frames:
        p = pathlib.Path(d) / f"f{f:04d}.png"
        im = Image.open(p).convert("RGB")
        if w is None:
            w, h = int(im.width * sc), int(im.height * sc)
        r.append((f"{lab} f{f}", im.resize((w, h), Image.LANCZOS)))
    tiles.append(r)
S = Image.new("RGB", (len(frames) * (w + 4), len(rows) * (h + 16)), (40, 40, 40))
dr = ImageDraw.Draw(S)
for j, r in enumerate(tiles):
    for i, (t, im) in enumerate(r):
        x, y = i * (w + 4), j * (h + 16)
        S.paste(im, (x, y + 14))
        dr.text((x + 2, y + 1), t, fill=(255, 255, 0))
S.save(out)
print(out, S.size)
