"""v13 review sheets (320x180 frames shown at 2x, nearest). Run from stages/blocking/v13: python3 diag/sheets.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

F = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 14)
FT = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 17)
V13, V12 = pathlib.Path("frames"), pathlib.Path("../v12/frames")


def sheet(cells, cols, title, out, s=2):
    w, h = 320 * s, 180 * s
    rows = (len(cells) + cols - 1) // cols
    im = Image.new("RGB", (cols * (w + 6) + 6, 34 + rows * (h + 26) + 4), (24, 24, 24))
    d = ImageDraw.Draw(im)
    d.text((8, 8), title, font=FT, fill=(235, 235, 235))
    for i, (p, lab) in enumerate(cells):
        x, y = 6 + (i % cols) * (w + 6), 34 + (i // cols) * (h + 26)
        im.paste(Image.open(p).convert("RGB").resize((w, h), Image.NEAREST), (x, y))
        d.text((x + 2, y + h + 4), lab, font=F, fill=(210, 210, 210))
    im.save(out)
    print(out, im.size)


fr = lambda f: V13 / f"f{f:04d}.png"
sheet([(fr(f), f"v13 f{f}") for f in range(186, 251, 4)], 4,
      "v13 V40 the mirror: upright f186-190, fold f190-218 (burst f209-229), unfold f218-246, upright f246-248",
      "sheets/v13_mirror_f186-250.png")
sheet([(fr(f), f"v13 f{f}") for f in range(246, 299, 4)], 4,
      "v13 roll back f248-286 (the roll out reversed), packets fade f280-290, gather f282-302",
      "sheets/v13_rollback_f246-298.png")
cells = []
for f in (160, 188, 210, 212, 218, 240):
    cells += [(V12 / f"f{f:04d}.png", f"v12 render 2 f{f}"), (fr(f), f"v13 f{f}")]
sheet(cells, 4, "V41 light in the strands: v12 render 2 (left of each pair) and v13 at the same frame (same clock to f254)",
      "sheets/light_v12_vs_v13.png")
sheet([(fr(f), f"v13 f{f}") for f in (104, 140, 152, 170, 188, 204, 210, 212, 218, 232, 247, 266, 286, 296, 306, 307,
                                     330, 400, 440, 468)], 4,
      "v13 key frames (cut f306 | f307; 468 frames, 19.5 s)", "sheets/v13_key_frames.png")
