"""Critics' burst claims, measured on a version's frames (MEASURED):
(1) the gold first strand's lit reach per frame f104-110: farthest gold px (hue 30-65, sat > 0.35, luma > 60) from the
    vanishing point, against the distance from the vanishing point to the frame's edge along the strand's angle;
(2) when each side of the frame fills: lit px (luma > 40, sat > 0.3) outside the M's box, left and right of the
    vanishing point, per frame f104-128 as a share of that side's f128 value.
    python3 burst_timing.py VERSION_DIR"""
import json, math, pathlib, sys
import numpy as np
from PIL import Image
vdir = pathlib.Path(sys.argv[1])
L = json.load(open(vdir / "blocking_log.json"))["v05"]["v13"]
th = math.radians(L["v09"]["hair_theta"]) if "v09" in L else math.radians(-118.5)
VX, VY = 158.7, 71.1
def load(f):
    a = np.asarray(Image.open(vdir / "frames" / f"f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    mx, mn = a.max(2), a.min(2); d = np.maximum(mx - mn, 1e-6)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hue = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    return Y, hue, sat
yy, xx = np.mgrid[0:180, 0:320]
dist = np.hypot(xx - VX, yy - VY)
ang = np.degrees(np.arctan2(-(yy - VY), xx - VX))     # up-positive, like the log's theta
# distance to the frame's edge along the gold strand's angle (screen y down)
dx, dy = math.cos(th), -math.sin(th)
edge = min(((320 - VX) / dx if dx > 0 else (0 - VX) / dx) if dx else 1e9, ((180 - VY) / dy if dy > 0 else (0 - VY) / dy) if dy else 1e9)
print(f"(1) gold strand at {math.degrees(th):.1f} deg; frame edge {edge:.0f} px from the vanishing point")
for f in range(104, 111):
    Y, hue, sat = load(f)
    near = np.abs(((ang - math.degrees(th)) + 180) % 360 - 180) < 4
    g = near & (hue > 30) & (hue < 65) & (sat > 0.35) & (Y > 60)
    if g.sum():
        n0, n1 = dist[g].min(), dist[g].max()
        print(f"  f{f}: gold px {int(g.sum()):4d}, root {n0:5.1f} px, tip {n1:5.1f} px from the vanishing point: "
              f"lit {(n1 - n0) / max(edge - n0, 1e-6):.2f} of the way from the outline to the frame's edge")
    else:
        print(f"  f{f}: no gold px")
print("(2) lit px outside the M's box, left / right of the vanishing point, as a share of f128's")
box = (xx >= 80) & (xx <= 240) & (yy >= 45) & (yy <= 165)
rows = {}
for f in range(104, 129):
    Y, hue, sat = load(f)
    lit = (Y > 40) & (sat > 0.3) & ~box
    rows[f] = (int((lit & (xx < VX)).sum()), int((lit & (xx >= VX)).sum()))
l8, r8 = rows[128]
for f in range(106, 129, 2):
    print(f"  f{f}: left {rows[f][0] / l8:.2f}  right {rows[f][1] / r8:.2f}")
for side, i in (("left", 0), ("right", 1)):
    ref = rows[128][i]
    hit = {q: next((f for f in range(104, 129) if rows[f][i] >= q * ref), None) for q in (0.1, 0.5, 0.9)}
    print(f"  {side}: 10 % at f{hit[0.1]}, 50 % at f{hit[0.5]}, 90 % at f{hit[0.9]}")
