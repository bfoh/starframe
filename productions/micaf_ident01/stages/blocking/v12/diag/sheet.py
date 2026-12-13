"""Contact sheet: python3 sheet.py OUT.png COLS SCALE LABEL=DIR:F1,F2,... [LABEL=DIR:...]  (frames f%04d.png)"""
import sys
from PIL import Image, ImageDraw
out, cols, sc = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
items = []
for spec in sys.argv[4:]:
    lab, rest = spec.split("=", 1)
    d, fr = rest.split(":")
    for f in fr.split(","):
        items.append((lab, d, int(f)))
W, H = int(320 * sc), int(180 * sc)
rows = (len(items) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 14)), (40, 40, 40))
dr = ImageDraw.Draw(sheet)
for i, (lab, d, f) in enumerate(items):
    x, y = (i % cols) * W, (i // cols) * (H + 14)
    try:
        im = Image.open(f"{d}/f{f:04d}.png").convert("RGB").resize((W, H), Image.NEAREST if sc >= 1 else Image.BILINEAR)
        sheet.paste(im, (x, y + 14))
    except FileNotFoundError:
        dr.text((x + 4, y + 30), "missing", fill=(255, 80, 80))
    dr.text((x + 3, y + 1), f"{lab} f{f}", fill=(255, 255, 0))
sheet.save(out)
print(out, sheet.size)
