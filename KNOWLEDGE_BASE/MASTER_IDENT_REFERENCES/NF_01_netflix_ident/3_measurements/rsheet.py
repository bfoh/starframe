"""python3 rsheet.py OUT t0 t1 step cols cellw : sheet of upright (rotated) frames nearest each time."""
import sys, json, numpy as np
from PIL import Image, ImageDraw, ImageFont
rows = json.load(open("framestats.json"))["rows"]
out, t0, t1, step, cols, cw = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
F = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 13)
cells = []
for t in np.arange(t0, t1 + 1e-6, step):
    n, tt = min(((r[0], r[1]) for r in rows), key=lambda r: abs(r[1] - t))
    im = Image.open(f"rot/r{n:04d}.png").convert("RGB")
    im = im.resize((cw, int(im.height * cw / im.width)))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 52, 15], fill=(0, 0, 0)); d.text((2, 1), f"{tt:.2f}s", font=F, fill=(255, 255, 0))
    cells.append(im)
h = cells[0].height; R = (len(cells) + cols - 1) // cols
sh = Image.new("RGB", (cols * cw + (cols - 1) * 2, R * h + (R - 1) * 2), (90, 90, 90))
for i, c in enumerate(cells): sh.paste(c, ((i % cols) * (cw + 2), (i // cols) * (h + 2)))
sh.save(out); print(out, sh.size, len(cells))
