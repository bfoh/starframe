"""The four v03 aims, measured on the rendered frames (v02 render 2 alongside where it applies).

    python3 qc_v03_aims.py        (run in stages/blocking/B_v03)

1. The window: per frame, the non-black extent (max channel >= 16): whether it touches the frame's border (the outline
   is whole only if not), with the face alpha from the log.
2. The inside: inside the non-black bounding box, the share of near-black pixels and the mean value (max channel) of
   the non-black ones. A face shows ~0 % black; an open, dark inside shows a large share.
3. The target: the far M's width in px. The camera looks along +Y from P's axis until the tunnel's exit, so P (a point
   on the far M's Bridge) is at the frame centre: the far M is the non-black 8-connected component that contains the
   centre pixel; its width is compared with the plan (land_mark_frac_of_width x 432). If panes touched it, the
   component would be wider than planned.
4. The hand-over: panes in frame (log) and frame change, around the exit and the landing.
Writes qc/v03_aims.json.
"""
import json
import pathlib

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parent
V02 = HERE.parent / "B_v02"
TH = 16


def load(d, f):
    return np.asarray(Image.open(d / "frames" / f"f{f:04d}.png").convert("RGB"), dtype=np.int16)


def extent(im):
    nb = im.max(axis=2) >= TH
    if not nb.any():
        return None
    rows, cols = np.where(nb.any(axis=1))[0], np.where(nb.any(axis=0))[0]
    r0, r1, c0, c1 = int(rows[0]), int(rows[-1]), int(cols[0]), int(cols[-1])
    h, w = nb.shape
    box = im[r0:r1 + 1, c0:c1 + 1]
    bm = box.max(axis=2)
    return {"rows": [r0, r1], "cols": [c0, c1], "touches_border": r0 == 0 or c0 == 0 or r1 == h - 1 or c1 == w - 1,
            "box_black_pct": round(float((bm < TH).mean() * 100), 1),
            "box_lit_value_mean": round(float(bm[bm >= TH].mean()), 1)}


def far_m(im):
    h, w, _ = im.shape
    nb = im.max(axis=2) >= TH
    lab, _ = ndimage.label(nb, structure=np.ones((3, 3)))
    cy, cx = h // 2, w // 2
    k = lab[cy, cx]
    if k == 0:   # the centre pixel may sit in one of the M's cuts: take the component nearest the centre
        ys, xs = np.nonzero(lab)
        if not len(ys):
            return None
        i = int(np.argmin((ys - cy) ** 2 + (xs - cx) ** 2))
        k = lab[ys[i], xs[i]]
    ys, xs = np.nonzero(lab == k)
    return {"width_px": int(xs.max() - xs.min() + 1), "height_px": int(ys.max() - ys.min() + 1),
            "touches_border": bool(xs.min() == 0 or ys.min() == 0 or xs.max() == w - 1 or ys.max() == h - 1)}


res = {}
for tag, d in (("v03", HERE), ("v02", V02)):
    log = {r["f"]: r for r in json.loads((d / "blocking_log.json").read_text())["frames_log"]}
    win = {}
    for f in range(50, 116, 2):
        e = extent(load(d, f))
        win[f] = {"face_alpha": log[f]["face_alpha"], **(e or {})}
    tgt = {}
    for f in (60, 72, 80, 90, 100, 110, 120, 130, 140, 150, 160, 168):
        m = far_m(load(d, f))
        tgt[f] = {"planned_px": round(log[f]["land_mark_frac_of_width"] * 432, 1), **(m or {})}
    res[tag] = {"window": win, "far_m": tgt,
                "panes_in_frame": {f: log[f]["panes_in_frame"] for f in range(160, 200, 2)}}
    whole = [f for f, v in win.items() if v.get("rows") and not v["touches_border"] and v["face_alpha"] <= 0.5]
    res[tag]["whole_outline_and_alpha_le_0.5_frames_sampled"] = whole
    print(tag, "whole outline with alpha <= 0.5 (every 2nd frame):", whole[:1], "...", whole[-1:], len(whole), "samples")
    print(tag, "inside, black %:", {f: win[f].get("box_black_pct") for f in (60, 70, 76, 80, 86, 92, 98)})
    print(tag, "far M px (measured / planned):", {f: (v.get("width_px"), v["planned_px"]) for f, v in tgt.items()})

ch = json.loads((HERE / "qc" / "frame_change.json").read_text())
res["frame_change_exit_landing"] = {k: {f: ch[k]["change"][str(f)] for f in range(160, 246, 4)} for k in ("v02", "v03")}
res["near_black_exit"] = {k: {f: ch[k]["near_black_pct"][str(f)] for f in range(140, 200, 4)} for k in ("v02", "v03")}
print("frame change v03:", res["frame_change_exit_landing"]["v03"])
print("frame change v02:", res["frame_change_exit_landing"]["v02"])
print("near-black v03:", res["near_black_exit"]["v03"])
(HERE / "qc" / "v03_aims.json").write_text(json.dumps(res, indent=1))
