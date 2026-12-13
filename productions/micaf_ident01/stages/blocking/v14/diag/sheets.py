"""v14 review sheets and the full-size act frames for the critic. Run from stages/blocking/v14: python3 diag/sheets.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

F = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 14)
FT = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 17)
V14, V13 = pathlib.Path("frames"), pathlib.Path("../v13/frames")


def sheet(cells, cols, title, out, s=2, box=None):
    bw, bh = (box[2] - box[0], box[3] - box[1]) if box else (320, 180)
    w, h = bw * s, bh * s
    rows = (len(cells) + cols - 1) // cols
    im = Image.new("RGB", (cols * (w + 6) + 6, 34 + rows * (h + 26) + 4), (24, 24, 24))
    d = ImageDraw.Draw(im)
    d.text((8, 8), title, font=FT, fill=(235, 235, 235))
    for i, (p, lab) in enumerate(cells):
        x, y = 6 + (i % cols) * (w + 6), 34 + (i // cols) * (h + 26)
        a = Image.open(p).convert("RGB")
        if box:
            a = a.crop(box)
        im.paste(a.resize((w, h), Image.NEAREST), (x, y))
        d.text((x + 2, y + h + 4), lab, font=F, fill=(210, 210, 210))
    im.save(out)
    print(out, im.size)


fr = lambda f: V14 / f"f{f:04d}.png"
cells = []
for f in (186, 188, 190, 200, 204, 246, 248, 250):
    cells += [(V13 / f"f{f:04d}.png", f"v13 f{f}"), (fr(f), f"v14 f{f}")]
sheet(cells, 4, "V42 packets at their own speeds: v13 (left of each pair) and v14 at the same frame", "sheets/light_v13_vs_v14.png")
sheet([(fr(f), f"v14 f{f}") for f in range(186, 251, 4)], 4,
      "v14 the fan: upright f186-190, fold f190-218 (burst f209-229), unfold f218-246, upright f246-248",
      "sheets/v14_mirror_f186-250.png")
# for the critic: consecutive frames of the act at full size (x2, nearest), every frame
out = pathlib.Path("review/act_full")
out.mkdir(parents=True, exist_ok=True)
for a, b in ((150, 161), (180, 191), (196, 207), (208, 219), (226, 237), (240, 251), (270, 281)):
    sheet([(fr(f), f"f{f}") for f in range(a, b + 1)], 4, f"v14 every frame f{a}-{b}, full 320x180 shown x2 (nearest)",
          out / f"act_f{a}-{b}.png")
