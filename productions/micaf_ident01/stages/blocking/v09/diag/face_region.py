"""Inside the M's faces (silhouette eroded 3 px, 5 px clear of the cuts), per frame f128-146: median luma, the
solid-face share as PLAN-FACE-OUT counts it (7x7 luma variance < 30, sat > 0.4, luma > 60) over the face area, and
the share of face px with high local variance (> 30, luma > 40: lines over or through the face).
    python3 face_region.py VERSION_DIR"""
import json, pathlib, sys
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
cc, Fw = sc["corners_comp_px"], sc["frame_w_at_plane_m"]
cutw = {k: ((cc[k][0] - 960) * Fw / 1920, 1.0 - (cc[k][1] - 540) * Fw / 1920) for k in cc}
cut3 = [np.array([cutw[k][0], 0.0, cutw[k][1]]) for k in ("VL", "VA", "T1", "VR")]
W, H = res = tA["resolution"]; idx = {f: i for i, f in enumerate(tA["frames"])}
def proj(f, pts3):
    i = idx[f]; M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4); lens = tA["objects"]["CamA"]["lens"][i]
    pp = [Q.project(M, lens, 36.0, res, p) for p in pts3]
    if any(d <= 0.02 for _u, _v, d in pp): return None
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
    return np.asarray(im).astype(bool)
for f in range(128, 147):
    mk, cu = proj(f, mark3), proj(f, cut3)
    if mk is None: print(f, "behind"); continue
    face = ndimage.binary_erosion(mk & (mk.sum() > 0), iterations=3) & ~ndimage.binary_dilation(cu, iterations=5) if cu is not None else ndimage.binary_erosion(mk, iterations=3)
    Y, a = Q.luma(Image.open(vdir / "frames" / f"f{f:04d}.png")); af = a.astype(float)
    mx, mn = af.max(axis=2), af.min(axis=2); sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    m1 = ndimage.uniform_filter(Y.astype(float), 7); m2 = ndimage.uniform_filter(Y.astype(float) ** 2, 7); var = m2 - m1 ** 2
    solid = (var < 30) & (sat > 0.4) & (Y > 60)
    print(f"f{f}: face px {int(face.sum()):5d} (in frame {face.mean():.3f})  median luma {np.median(Y[face]):5.1f}  "
          f"solid {solid[face].mean():.3f}  lined {((var > 30) & (Y > 40))[face].mean():.3f}  dark(<20) {(Y[face] < 20).mean():.3f}")
