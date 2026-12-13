"""Critics' 'dome' claim, measured (MEASURED): for each 15-degree angle bin around the vanishing point, the farthest
lit px (luma > 40, sat > 0.3, outside the M's projected silhouette dilated 2 px) per frame, as a share of the way from
the M's outline to the frame's edge along that angle; and the frames each bin takes from its first strand light to
0.97 of the way.
    python3 tip_front.py VERSION_DIR [f0 f1]"""
import json, math, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "productions/micaf_ident01/scripts")); sys.path.insert(0, str(ROOT / "lib"))
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
import plan_qc as Q
vdir = pathlib.Path(sys.argv[1]).resolve()
tA = json.load(open(vdir / "track_A.json")); sc = json.load(open(vdir / "blocking_log.json"))["scene"]
clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
cx, cy = sc["content_centre_m"]
mark3 = [np.array([x - cx, 0.0, y - cy + 1.0]) for x, y in clean["glyphs"][0]["polys"][0]]
W, H = res = tA["resolution"]; idx = {f: i for i, f in enumerate(tA["frames"])}
def proj(f, pts3):
    i = idx[f]; M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4); lens = tA["objects"]["CamA"]["lens"][i]
    pp = [Q.project(M, lens, 36.0, res, p) for p in pts3]
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
    return np.asarray(im).astype(bool)
f0, f1 = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (108, 128); f0, f1 = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (108, 128)
VX, VY = 158.7, 71.1
yy, xx = np.mgrid[0:180, 0:320]
dist = np.hypot(xx - VX, yy - VY); ang = np.degrees(np.arctan2(-(yy - VY), xx - VX))
def edge_d(th):
    dx, dy = math.cos(math.radians(th)), -math.sin(math.radians(th)); c = []
    if dx > 1e-6: c.append((320 - VX) / dx)
    if dx < -1e-6: c.append(-VX / dx)
    if dy > 1e-6: c.append((180 - VY) / dy)
    if dy < -1e-6: c.append(-VY / dy)
    return min(c)
bins = list(range(-180, 30, 15))
first, reach = {}, {}
print("share of the way to the frame's edge reached by the farthest lit px, per angle bin (deg, up-positive)")
print("frame " + " ".join(f"{b:5d}" for b in bins))
for f in range(f0, f1 + 1):
    a = np.asarray(Image.open(vdir / "frames" / f"f{f:04d}.png").convert("RGB")).astype(float)
    Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    mx, mn = a.max(2), a.min(2); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    mk = proj(f, mark3); mkd = ndimage.binary_dilation(mk, iterations=2)
    lit = (Y > 40) & (sat > 0.3) & ~mkd
    row = []
    for b in bins:
        m = lit & (ang >= b) & (ang < b + 15)
        if m.sum() < 3: row.append("    ."); continue
        sel = mk & (ang >= b) & (ang < b + 15)
        o = dist[sel].max() if sel.sum() else 0.0
        r = np.percentile(dist[m], 99); e = edge_d(b + 7.5); s = float(np.clip((r - o) / max(e - o, 1e-6), 0, 1))
        first.setdefault(b, f)
        if s >= 0.97: reach.setdefault(b, f)
        row.append(f"{s:5.2f}")
    print(f"f{f:<4d} " + " ".join(row))
print("bin: first lit frame -> frame the tip reaches 0.97 of the way to the edge (frames taken)")
for b in bins:
    if b in first: print(f"  {b:5d}..{b+15:<4d}: f{first[b]} -> " + (f"f{reach[b]} ({reach[b]-first[b]} f)" if b in reach else "not reached"))
