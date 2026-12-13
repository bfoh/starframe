"""Why PLAN-EMANATE-ROOT falls on v09: for each frame, the share of outside light (luma > 40, sat > 0.3, outside the
M's silhouette dilated 2 px) in 8-connected shapes that touch the silhouette, as plan_qc measures it; for the shapes
that do not touch, how far their nearest px is from the silhouette and what lights them. Writes a 4x map of one frame:
touching shapes green, the others magenta, the silhouette grey.
    python3 root_gap.py VERSION_DIR [MAP_FRAME] [OUT_PNG]"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[6]
sys.path.insert(0, str(ROOT / "productions/micaf_ident01/scripts"))
sys.path.insert(0, str(ROOT / "lib"))
import numpy as np  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from scipy import ndimage  # noqa: E402
import plan_qc as Q  # noqa: E402

vdir = pathlib.Path(sys.argv[1]).resolve()
mapf = int(sys.argv[2]) if len(sys.argv) > 2 else 124
outp = sys.argv[3] if len(sys.argv) > 3 else None
tA = json.load(open(vdir / "track_A.json"))
sc = json.load(open(vdir / "blocking_log.json"))["scene"]
clean = json.load(open(ROOT / "productions/micaf_ident01/brand/clean/micaf_clean.json"))
cx, cy = sc["content_centre_m"]
mark3 = [np.array([x - cx, 0.0, y - cy + 1.0]) for x, y in clean["glyphs"][0]["polys"][0]]
cc, Fw = sc["corners_comp_px"], sc["frame_w_at_plane_m"]
cutw = {k: ((cc[k][0] - 960) * Fw / 1920, 1.0 - (cc[k][1] - 540) * Fw / 1920) for k in cc}
cut3 = [np.array([cutw[k][0], 0.0, cutw[k][1]]) for k in ("VL", "VA", "T1", "VR")]
W, H = res = tA["resolution"]
idx = {f: i for i, f in enumerate(tA["frames"])}


def proj(f, pts3):
    i = idx[f]
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4)
    lens = tA["objects"]["CamA"]["lens"][i]
    pp = [Q.project(M, lens, 36.0, res, p) for p in pts3]
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).polygon([(u, v) for u, v, _d in pp], fill=1)
    return np.asarray(im).astype(bool)


for f in range(110, 128):
    p = vdir / "frames" / f"f{f:04d}.png"
    if f not in idx or not p.exists():
        continue
    im = Image.open(p)
    Y, a = Q.luma(im)
    af = a.astype(float)
    mx, mn = af.max(axis=2), af.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    sil = ndimage.binary_dilation(proj(f, mark3) | proj(f, cut3), iterations=2)
    lit = Y > 40
    out = lit & (sat > 0.3) & ~sil
    if out.sum() < 30:
        continue
    lab, n = ndimage.label(lit, structure=np.ones((3, 3)))
    touch = np.setdiff1d(np.unique(lab[lit & sil]), [0])
    share = float(np.isin(lab[out], touch).mean())
    dist = ndimage.distance_transform_edt(~sil)
    loose = [k for k in np.unique(lab[out]) if k and k not in set(touch.tolist())]
    gaps, sizes = [], []
    for k in loose:
        m = lab == k
        gaps.append(float(dist[m].min()))
        sizes.append(int((m & out).sum()))
    gaps, sizes = np.array(gaps), np.array(sizes)
    w = sizes / max(sizes.sum(), 1)
    # where the loose light is: within 12 px of the silhouette, or further out (a ray's tail cut off by the frame edge
    # or a dim stretch between root and tip)
    near = float(w[gaps <= 12].sum()) if len(gaps) else 0.0
    print(f"f{f}: share touching {share:.3f}; loose shapes {len(loose)} holding {int(sizes.sum())} px "
          f"({1 - share:.3f}); gap to the M px: median {np.median(gaps) if len(gaps) else 0:.1f}, "
          f"weighted by px {float((gaps * w).sum()) if len(gaps) else 0:.1f}; share of loose px whose shape starts "
          f"<= 12 px from the M: {near:.2f}")
    if f == mapf and outp:
        rgb = np.zeros((H, W, 3), np.uint8)
        rgb[sil] = (70, 70, 70)
        rgb[np.isin(lab, touch) & lit & ~sil] = (40, 200, 60)
        rgb[np.isin(lab, loose) & lit] = (230, 40, 230)
        Image.fromarray(np.concatenate([a[..., :3].astype(np.uint8), rgb], axis=1)).resize(
            (W * 2 * 3, H * 3), Image.NEAREST).save(outp)
        print("map", outp)
