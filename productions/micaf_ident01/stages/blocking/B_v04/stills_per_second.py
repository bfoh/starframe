"""'Before you finish' (motion-prompt-writer): one still per second, at full size (432 px) and at phone size (200 px).

    python3 stills_per_second.py     (run in stages/blocking/B_v04) -> qc/stills_432.png, qc/stills_200.png
"""
import pathlib

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
frames = [f for f in range(24, 361, 24)]          # 1 s ... 15 s
for wid, cols in ((432, 3), (200, 5)):
    ims = [Image.open(HERE / "frames" / f"f{f:04d}.png").convert("RGB") for f in frames]
    h = round(ims[0].height * wid / ims[0].width)
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (wid + 4) + 4, rows * (h + 4) + 4), (90, 90, 90))
    dr = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(zip(frames, ims)):
        x, y = 4 + (i % cols) * (wid + 4), 4 + (i // cols) * (h + 4)
        sheet.paste(im.resize((wid, h), Image.LANCZOS), (x, y))
        dr.text((x + 3, y + 2), f"{f // 24}s", fill=(255, 255, 255))
    (HERE / "qc").mkdir(exist_ok=True)
    sheet.save(HERE / "qc" / f"stills_{wid}.png")
    print(f"qc/stills_{wid}.png", sheet.size)
