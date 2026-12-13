"""v11 render 1, more critic claims (MEASURED): per frame mean luma, lit px, gold px, gold x on row 90, f144-222;
strands per side of the gold strand f226-239."""
import numpy as np
from PIL import Image
def A(f): return np.asarray(Image.open(f"frames/f{f:04d}.png").convert("RGB")).astype(float)
rows = []
for f in list(range(144, 162)) + list(range(164, 176, 2)) + list(range(206, 224)):
    a = A(f); R, G, B = a[..., 0], a[..., 1], a[..., 2]; Y = 0.2126 * R + 0.7152 * G + 0.0722 * B
    gold = (R >= 200) & (G >= 150) & (Y > 120) & ((G - B) > 40)
    gx = np.nonzero(gold[90])[0]
    rows.append((f, round(float(Y.mean()), 2), int((Y > 40).sum()), int(gold.sum()), round(float(gx.mean()), 1) if gx.size else None))
print("(frame, mean luma, lit px, gold px, gold x on row 90)")
for r in rows: print("  ", r)
print("strands each side of the gold strand on rows 45 / 90 / 135 (luma peaks > 60, gold left out), f226-239")
for f in range(226, 240):
    a = A(f); R, G, B = a[..., 0], a[..., 1], a[..., 2]; Y = 0.2126 * R + 0.7152 * G + 0.0722 * B
    gold = (R >= 200) & (G >= 150) & (Y > 120) & ((G - B) > 40)
    out = []
    for y in (45, 90, 135):
        gx = np.nonzero(gold[y])[0]; g0 = gx.mean() if gx.size else 160
        pk = [x for x in range(1, 319) if Y[y, x] > 60 and Y[y, x] >= Y[y, x - 1] and Y[y, x] > Y[y, x + 1] and abs(x - g0) > 3]
        out.append((sum(1 for x in pk if x < g0), sum(1 for x in pk if x > g0)))
    print(f"   f{f}: (left, right) on rows 45/90/135 {out}")
