"""The v04 aims, measured on the rendered frames, with v03 and v04 render 1 alongside (run after qc_frame_change.py).

Every window is placed from each version's own first frame inside the window, c (d_open_face <= 0 in its log):
v03 and render 1 c = 113, so their windows are the ones v03's report used (wash f140-148, drop f104-120, ...).

    python3 qc_v04_aims.py        (run in stages/blocking/B_v04)

1. The window (as v03's aim 1-2), f56 to c-1: per frame, the non-black extent (max channel >= 16), whether it touches the border,
   with the face alpha from the log; the near-black share inside its bounding box.
2. The ignition: the lit share inside the window's box f70-98 (dark doorway, then the corridor lighting).
3. The far M: the mean value (max channel) of a 9x5 px box at the frame centre (the far M's Bridge sits on the P axis,
   the frame centre, until the tunnel's end), and its width (the 8-connected non-black component at the centre).
4. The wash (v03 critic's most important problem): c+27 to c+35 (v03 f140-148), the lit share and the spread (std) of the lit pixels'
   value; v03: 88-92 % lit, std 16-17.
5. The drop after the window: the frame change c-9 to c+7 and min(c-2..c+3) / max(c-8..c-4)\n   (v03: f104-120, min(f111-116) / max(f105-109)).
6. Colour: the mean hue of the non-black pixels from c until the panes hide, and the share of the rise reached by\n   c+17 (v03: f113-190, by f130; front-loading).
Writes qc/v04_aims.json.
"""
import json
import pathlib

import numpy as np
from PIL import Image
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parent
SRC = {"v03": HERE.parent / "B_v03", "v04r1": HERE / "render1", "v04": HERE}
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
    bm = im[r0:r1 + 1, c0:c1 + 1].max(axis=2)
    return {"touches_border": r0 == 0 or c0 == 0 or r1 == h - 1 or c1 == w - 1,
            "box_black_pct": round(float((bm < TH).mean() * 100), 1),
            "box_lit_pct": round(float((bm >= TH).mean() * 100), 1)}


def centre(im):
    h, w, _ = im.shape
    v = im.max(axis=2)
    box = v[h // 2 - 2:h // 2 + 3, w // 2 - 4:w // 2 + 5]
    lab, _ = ndimage.label(v >= TH, structure=np.ones((3, 3)))
    k = lab[h // 2, w // 2]
    width = None
    if k:
        xs = np.nonzero(lab == k)[1]
        width = int(xs.max() - xs.min() + 1)
    return round(float(box.mean()), 1), width


ch = json.loads((HERE / "qc" / "frame_change.json").read_text())
res = {}
for tag, d in SRC.items():
    L = json.loads((d / "blocking_log.json").read_text())
    log = {r["f"]: r for r in L["frames_log"]}
    c = next(r["f"] for r in L["frames_log"] if r["d_open_face"] <= 0)   # first frame inside the window
    hide = L["hide_at_frame"]["panes"]
    win = {f: {"face_alpha": log[f]["face_alpha"], **(extent(load(d, f)) or {})} for f in range(56, c, 2)}
    whole = [f for f, v in win.items() if "touches_border" in v and not v["touches_border"] and v["face_alpha"] <= 0.5]
    far = {f: centre(load(d, f)) for f in range(80, c + 56, 4)}
    wash = {}
    for f in range(c + 27, c + 36, 2):
        v = load(d, f).max(axis=2)
        lit = v >= TH
        wash[f] = {"lit_pct": round(float(lit.mean() * 100), 1), "lit_value_std": round(float(v[lit].std()), 1)}
    ch_ = ch[tag]["change"]
    drop = {f: ch_[str(f)] for f in range(c - 9, c + 8)}
    ratio = min(ch_[str(f)] for f in range(c - 2, c + 4)) / max(ch_[str(f)] for f in range(c - 8, c - 3))
    hue = {f: ch[tag]["hue_mean_deg"][str(f)] for f in range(c, hide - 1)}
    hv = [h for h in hue.values() if h is not None]
    h0, h1, hq = hue[c], max(hv), hue[c + 17]
    res[tag] = {"first_frame_inside": c, "panes_hidden_from": hide, "window": win,
                "whole_outline_alpha_le_0.5_every_2nd_frame": whole, "far_m_centre_value_width": far,
                "wash_c+27_c+35": wash, "change_c-9_c+7": drop,
                "drop_ratio_min(c-2..c+3)_over_max(c-8..c-4)": round(ratio, 3),
                "hue_c_to_hide": hue, "hue_rise_share_by_c+17": round((hq - h0) / (h1 - h0), 3) if h1 > h0 else None}
    print(tag, "first frame inside", c, "| panes hidden from", hide)
    print(tag, "whole outline with alpha <= 0.5 (every 2nd frame):", whole[:1], whole[-1:], len(whole), "samples")
    print(tag, "window box lit %:", {f: win[f].get("box_lit_pct") for f in range(70, c, 4)})
    print(tag, "far M centre (value, width px):", far)
    print(tag, "wash c+27..c+35:", wash)
    print(tag, "change c-9..c+7:", {f: round(v, 1) for f, v in drop.items()}, "ratio", round(ratio, 3))
    print(tag, "hue at c, c+17, c+37, c+55, c+71:", [hue.get(f) for f in (c, c + 17, c + 37, c + 55, c + 71)],
          "rise share by c+17", res[tag]["hue_rise_share_by_c+17"])
(HERE / "qc").mkdir(exist_ok=True)
(HERE / "qc" / "v04_aims.json").write_text(json.dumps(res, indent=1))
