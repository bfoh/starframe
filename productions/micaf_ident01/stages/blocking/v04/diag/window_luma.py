"""Critic check (v04 critics 1 and 2, issue 1): is the inside of the upper cut brighter than the faces during the push?
Projects the logged lock-up corners through camera A (track_A.json) and measures, per frame f100-146:
  cut interior  = upper-cut polygon eroded 4 px (leaves out the rim band)
  faces         = block polygon minus both cut polygons, eroded 2 px
  outside       = everything outside the block polygon
    python3 diag/window_luma.py VDIR   (run from the production root)
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

vdir = Path(sys.argv[1])
log = json.load(open(vdir / "blocking_log.json")); sc = log["scene"]
cc, Fw = sc["corners_comp_px"], sc["frame_w_at_plane_m"]
w = lambda k: np.array([(cc[k][0] - 960) * Fw / 1920, 0.0, 1.0 - (cc[k][1] - 540) * Fw / 1920])
tA = json.load(open(vdir / "track_A.json"))
W, H = 320, 180


def proj(M, lens, p):
    c = M[:3, 3]; d = p - c; f = lens / 36.0 * W
    return (W / 2 + f * d[0] / d[1], H / 2 - f * d[2] / d[1]), d[1]


def mask(M, lens, keys):
    pp = [proj(M, lens, w(k)) for k in keys]
    if any(d <= 0.02 for _p, d in pp):
        return None
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon([p for p, _d in pp], fill=1)
    return np.asarray(im).astype(bool)


rows = []
for i, f in enumerate(tA["frames"]):
    if not 100 <= f <= 146:
        continue
    M = np.array(tA["objects"]["CamA"]["matrix"][i]).reshape(4, 4); lens = tA["objects"]["CamA"]["lens"][i]
    cu, cl, bl = mask(M, lens, ["VL", "VA", "T1", "VR"]), mask(M, lens, ["B1", "T2", "B2"]), mask(M, lens, ["TL", "TR", "BR", "BL"])
    if cu is None or bl is None:
        continue
    a = np.asarray(Image.open(vdir / "frames" / f"f{f:04d}.png").convert("RGB")).astype(float)
    Y = a @ [0.2126, 0.7152, 0.0722]
    inner = ndimage.binary_erosion(cu, iterations=4)
    faces = ndimage.binary_erosion(bl & ~cu & ~(cl if cl is not None else False), iterations=2)
    out = ~bl
    r = {"f": f, "cut_px": int(inner.sum()), "cut_mean": round(float(Y[inner].mean()), 1) if inner.sum() >= 20 else None,
         "faces_mean": round(float(Y[faces].mean()), 1) if faces.sum() >= 20 else None,
         "outside_mean": round(float(Y[out].mean()), 1) if out.sum() >= 20 else None,
         "cut_lit_share": round(float((Y[inner] > 40).mean()), 2) if inner.sum() >= 20 else None,
         "faces_lit_share": round(float((Y[faces] > 40).mean()), 2) if faces.sum() >= 20 else None}
    rows.append(r)
for r in rows:
    print(r)
json.dump(rows, open(vdir / "diag" / "window_luma.json", "w"), indent=1)
