"""v11 render 2 on v12's clock. Run from stages/blocking/v12.

v12 frame g shows v11 frame g (g <= 188), v11's f188 held and dimmed (189-216: v12's tunnel; v11 has no frames there),
then v11 frame g - 28 (g >= 217: the roll back, gather, cut and shot B, 28 frames later).
Writes OUT/plain/f%04d.png (320x180, for review_pack --compare) and OUT/labelled/f%04d.png (side by side, labelled).
"""
import sys
import pathlib
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

out = pathlib.Path(sys.argv[1])
V11, V12, N = pathlib.Path("../v11/frames"), pathlib.Path("frames"), 436
(out / "plain").mkdir(parents=True, exist_ok=True)
(out / "labelled").mkdir(parents=True, exist_ok=True)
F = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15)
held = ImageEnhance.Brightness(Image.open(V11 / "f0188.png").convert("RGB")).enhance(0.35)
for g in range(1, N + 1):
    if g <= 188:
        L, lt = Image.open(V11 / f"f{g:04d}.png").convert("RGB"), f"v11 render 2  f{g}"
    elif g <= 216:
        L, lt = held, "v11: no frames (v12's tunnel, f189-216)"
    else:
        L, lt = Image.open(V11 / f"f{g - 28:04d}.png").convert("RGB"), f"v11 render 2  f{g - 28}"
    L.save(out / "plain" / f"f{g:04d}.png")
    R = Image.open(V12 / f"f{g:04d}.png").convert("RGB")
    S = Image.new("RGB", (2 * 640 + 8, 360 + 26), (28, 28, 28))
    d = ImageDraw.Draw(S)
    S.paste(L.resize((640, 360), Image.LANCZOS), (0, 26))
    S.paste(R.resize((640, 360), Image.LANCZOS), (648, 26))
    d.text((6, 4), lt, font=F, fill=(230, 230, 230))
    d.text((654, 4), f"v12  f{g}   {g / 24:5.2f} s", font=F, fill=(255, 220, 120))
    S.save(out / "labelled" / f"f{g:04d}.png")
print("ok", N)
