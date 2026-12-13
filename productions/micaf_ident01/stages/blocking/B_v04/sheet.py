"""Contact sheet of rendered frames with frame labels: python3 sheet.py DIR OUT.png [COLS] [WIDTH]"""
import pathlib
import sys

from PIL import Image, ImageDraw

d, out = pathlib.Path(sys.argv[1]), sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 else 3
wid = int(sys.argv[4]) if len(sys.argv) > 4 else 432
fs = sorted(d.glob("f*.png"))
ims = [Image.open(f).convert("RGB") for f in fs]
h = round(ims[0].height * wid / ims[0].width)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * (wid + 4) + 4, rows * (h + 4) + 4), (90, 90, 90))
dr = ImageDraw.Draw(sheet)
for i, (f, im) in enumerate(zip(fs, ims)):
    x, y = 4 + (i % cols) * (wid + 4), 4 + (i // cols) * (h + 4)
    sheet.paste(im.resize((wid, h), Image.LANCZOS), (x, y))
    dr.text((x + 3, y + 2), f.stem, fill=(255, 255, 255))
sheet.save(out)
print(out, sheet.size)
