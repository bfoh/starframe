"""v12 render 2 on v13's clock. Run from stages/blocking/v13.

v13 frame g shows v12 frame g (g <= 254: the same tunnel, then v12's unfold during the roll back in its own time),
v12's f254 held and dimmed (255-286: v12 had already rolled back; v13 is still unfolding upright and rolling back), then
v12 frame g - 32 (g >= 287: the gather, the cut and shot B, 32 frames later).
Writes OUT/plain/f%04d.png (320x180, for review_pack --compare) and OUT/labelled/f%04d.png (side by side, labelled).
"""
import sys
import pathlib
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

out = pathlib.Path(sys.argv[1])
V12, V13, N = pathlib.Path("../v12/frames"), pathlib.Path("frames"), 468
(out / "plain").mkdir(parents=True, exist_ok=True)
(out / "labelled").mkdir(parents=True, exist_ok=True)
F = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15)
held = ImageEnhance.Brightness(Image.open(V12 / "f0254.png").convert("RGB")).enhance(0.35)
for g in range(1, N + 1):
    if g <= 254:
        L, lt = Image.open(V12 / f"f{g:04d}.png").convert("RGB"), f"v12 render 2  f{g}"
    elif g <= 286:
        L, lt = held, "v12: rolled back already (f254 held)"
    else:
        L, lt = Image.open(V12 / f"f{g - 32:04d}.png").convert("RGB"), f"v12 render 2  f{g - 32}"
    L.save(out / "plain" / f"f{g:04d}.png")
    R = Image.open(V13 / f"f{g:04d}.png").convert("RGB")
    S = Image.new("RGB", (2 * 640 + 8, 360 + 26), (28, 28, 28))
    d = ImageDraw.Draw(S)
    S.paste(L.resize((640, 360), Image.LANCZOS), (0, 26))
    S.paste(R.resize((640, 360), Image.LANCZOS), (648, 26))
    d.text((6, 4), lt, font=F, fill=(230, 230, 230))
    d.text((654, 4), f"v13  f{g}   {g / 24:5.2f} s", font=F, fill=(255, 220, 120))
    S.save(out / "labelled" / f"f{g:04d}.png")
print("ok", N)
