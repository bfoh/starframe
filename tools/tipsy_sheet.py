#!/usr/bin/env python3
"""Contact sheet of a TIPSY proof pass with global frame / time / local frame labels (outside the picture)."""
import glob, sys
from PIL import Image, ImageDraw
O = sys.argv[1]
cols = int(sys.argv[2]) if len(sys.argv) > 2 else 4
only = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
fs = sorted(glob.glob(O + "/frames/f*.png"))
if only:
    fs = [f for f in fs if int(f[-8:-4]) in only]
im0 = Image.open(fs[0]); W, H = im0.size
rows = (len(fs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 18)), (20, 20, 20)); d = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    g = int(f[-8:-4]); x, y = (i % cols) * W, (i // cols) * (H + 18)
    sheet.paste(Image.open(f).convert("RGB"), (x, y + 18))
    d.text((x + 4, y + 3), f"global {g} = {g/24:.2f} s  (local {g-144})", fill=(255, 255, 0))
out = sys.argv[4] if len(sys.argv) > 4 else O + "/sheet.png"
sheet.save(out); print(out, sheet.size)
