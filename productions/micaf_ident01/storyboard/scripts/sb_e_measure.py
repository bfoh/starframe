#!/usr/bin/env python3
"""Direction E measurements (system python + numpy + Pillow), 4 Dec 2026.

    python3 sb_e_measure.py   -> storyboard/panels_e/measure.json (and prints it)

E-ID-1  the lock-up's identity: E11's M mask against D11's (the same lock-up framing at the same size, built from
        the same trace by sb_d_wheel.py), IoU and bounding boxes, plus the type mask.
E-ID-2  the lock-up's colour: mean |RGB| difference inside the shared M mask, E10 and E11 against D11; hue at the
        M's left and right ends against the brand ramp's ends.
E-BLK   the world at the lock-up: mean and 99th percentile of the picture outside the M and type masks (E10, E11).
E-BEAM  beams drawn per panel and the 2D pass's added light (from beams_log.json).
E-COST  render seconds per panel at the board size (panels.json).
"""
import colorsys
import json
import pathlib

import numpy as np
from PIL import Image

SB = pathlib.Path(__file__).resolve().parents[1]
PE, PD = SB / "panels_e", SB / "panels_d"


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), dtype=np.float64)


def lit(a, thr=40.0):
    return a.max(axis=2) > thr


def bbox(m):
    ys, xs = np.nonzero(m)
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None


def hue(rgb):
    h, _, _ = colorsys.rgb_to_hsv(*(np.asarray(rgb) / 255.0))
    return round(h * 360.0, 1)


def split(mask):
    """The M (upper block) and the type (lower block): split at the widest empty row gap."""
    rows = np.nonzero(mask.any(axis=1))[0]
    if len(rows) == 0:
        return mask, np.zeros_like(mask)
    gaps = np.diff(rows)
    k = int(np.argmax(gaps))
    if gaps[k] < 4:
        return mask, np.zeros_like(mask)
    cut = rows[k] + 1
    m, t = mask.copy(), mask.copy()
    m[cut:], t[:cut] = False, False
    return m, t


def main():
    out = {}
    d11, e10, e11 = load(PD / "D11.png"), load(PE / "E10.png"), load(PE / "E11.png")
    md, td = split(lit(d11))
    me, te = split(lit(e11))
    inter, union = (md & me).sum(), (md | me).sum()
    out["E-ID-1"] = dict(m_iou=round(float(inter / union), 4), m_bbox_d11=bbox(md), m_bbox_e11=bbox(me),
                         type_iou=round(float((td & te).sum() / max((td | te).sum(), 1)), 4),
                         type_bbox_d11=bbox(td), type_bbox_e11=bbox(te), threshold="max(RGB) > 40",
                         m_px_d11_only=int((md & ~me).sum()), m_px_e11_only=int((me & ~md).sum()),
                         m_px_both=int((md & me).sum()),
                         note="E11-only pixels are the M's two cuts: white-hot in E (as the artwork's white cuts and "
                              "A9), black in D11. See review_e/id_check_D11_E11.png (red: D11 only, green: E11 only)")
    core = md & me
    rows = np.nonzero(core.any(axis=1))[0]
    yr = rows[len(rows) // 2]
    xs = np.nonzero(core[yr])[0]
    ends = {}
    for nm, a in (("D11", d11), ("E10", e10), ("E11", e11)):
        ends[nm] = dict(left=hue(a[yr, xs[2]]), right=hue(a[yr, xs[-3]]))
    out["E-ID-2"] = dict(mean_abs_rgb_E10_vs_D11=round(float(np.abs(e10 - d11)[core].mean()), 2),
                         mean_abs_rgb_E11_vs_D11=round(float(np.abs(e11 - d11)[core].mean()), 2),
                         p99_abs_rgb_E11_vs_D11=round(float(np.percentile(np.abs(e11 - d11)[core], 99)), 1),
                         row=int(yr), hue_ends=ends, brand_ramp_ends_deg=[358.8, 24.9])
    blk = {}
    for nm, a in (("E10", e10), ("E11", e11)):
        bgm = ~(md | td | me | te)
        v = a.max(axis=2)[bgm]
        blk[nm] = dict(mean=round(float(v.mean()), 2), p99=round(float(np.percentile(v, 99)), 1))
    out["E-BLK"] = blk
    bl = json.load(open(PE / "beams_log.json"))
    out["E-BEAM"] = {k: dict(drawn=v.get("beams_drawn"), mean_add_srgb=v.get("mean_add_srgb")) for k, v in
                     sorted(bl.items())}
    lg = json.load(open(PE / "panels.json"))
    out["E-COST"] = dict(res=lg["res"], samples=lg["samples"],
                         seconds={p["id"]: p["seconds"] for p in lg["panels"]},
                         total=round(sum(p["seconds"] for p in lg["panels"]), 1),
                         aim_worst_miss_mm=round(lg["world"]["aim_worst_miss_m"] * 1000, 3),
                         mirrors=lg["world"]["n_mirrors"])
    json.dump(out, open(PE / "measure.json", "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
