#!/usr/bin/env python3
"""Measure the Direction D strobe-lock motion sketch (system python + numpy + Pillow), 4 Dec 2026.

    python3 sb_d_sketch_qc.py storyboard/sketch_d

Reads sketch_d/sketch/f0001.png... and sketch_d/panels.json (the sketch rows: which frames are strobe-lit).
Writes sketch_d/sketch_qc.json, SKETCH_FRAMES.png (4 consecutive steady frames, 8 consecutive strobe frames:
evidence a reader can check without playing the video) and prints a summary. Measures, on display-referred 8-bit luma:
- STEADY-MAD: mean |frame(f+1) - frame(f)| between consecutive frames in steady light (the wheel smears past);
- STROBE-MAD: the same under the strobe (only the poses change; the wheel should look still);
- LOOP-MAD: mean |frame(f+24) - frame(f)| under the strobe (the wheel has turned exactly 360 deg: should be ~noise);
- CHANGE-MASK: the share of pixels that change by more than 8/255 between consecutive strobe frames (where the
  motion is), against the same share in steady light.
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image

D = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sketch_d").resolve()
rows = json.load(open(D / "panels.json"))["sketch"]


def luma(fr):
    a = np.asarray(Image.open(D / "sketch" / f"f{fr:04d}.png").convert("RGB"), dtype=np.float32)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


L = {r["frame"]: luma(r["frame"]) for r in rows}
steady = [r["frame"] for r in rows if not r["strobe"]]
strobe = [r["frame"] for r in rows if r["strobe"]]


def pairs(frames, step):
    s = set(frames)
    return [(f, f + step) for f in frames if f + step in s]


def mad(ps):
    return [float(np.mean(np.abs(L[b] - L[a]))) for a, b in ps]


def share(ps, thr=8.0):
    return [float(np.mean(np.abs(L[b] - L[a]) > thr)) for a, b in ps]


out = {
    "frames": len(rows), "steady_frames": [steady[0], steady[-1]], "strobe_frames": [strobe[0], strobe[-1]],
    "STEADY_MAD": round(float(np.mean(mad(pairs(steady, 1)))), 3),
    "STROBE_MAD": round(float(np.mean(mad(pairs(strobe, 1)))), 3),
    "LOOP_MAD_24": round(float(np.mean(mad(pairs(strobe, 24)))), 3),
    "LOOP_MAD_24_max": round(float(np.max(mad(pairs(strobe, 24)))), 3),
    "STEADY_CHANGED_SHARE": round(float(np.mean(share(pairs(steady, 1)))), 4),
    "STROBE_CHANGED_SHARE": round(float(np.mean(share(pairs(strobe, 1)))), 4),
    "thr_8bit": 8,
    "note": "luma on 8-bit PNGs; 16 samples, denoised, so LOOP_MAD is render noise, not motion",
}
out["STROBE_over_STEADY_MAD"] = round(out["STROBE_MAD"] / max(out["STEADY_MAD"], 1e-6), 3)
json.dump(out, open(D / "sketch_qc.json", "w"), indent=1)
for k, v in out.items():
    print(f"{k}: {v}")


# ---- contact sheet: consecutive frames, so a still reader can see what the strobe does ----
from PIL import ImageDraw, ImageFont

FONT = "/System/Library/Fonts/Helvetica.ttc"
f_lb = ImageFont.truetype(FONT, 18)
f_sm = ImageFont.truetype(FONT, 13)
im0 = Image.open(D / "sketch" / f"f{steady[0]:04d}.png")
cw, ch = im0.size
cols, pad, lab = 4, 10, 30
rows_spec = [("STEADY LIGHT, 180-degree shutter: frames %d-%d (the wheel turns 15 degrees per frame)" % (steady[0], steady[0] + 3),
              steady[:4]),
             ("STROBE, one short flash per frame, same speed: frames %d-%d" % (strobe[0], strobe[0] + 3), strobe[:4]),
             ("STROBE, continued: frames %d-%d" % (strobe[4], strobe[4] + 3), strobe[4:8])]
W = pad + cols * (cw + pad)
H = pad + len(rows_spec) * (lab + ch + pad) + 26
sheet = Image.new("RGB", (W, H), (14, 13, 12))
dr = ImageDraw.Draw(sheet)
y = pad
for title, frs in rows_spec:
    dr.text((pad, y + 5), title, font=f_lb, fill=(235, 228, 218))
    y += lab
    for k, fr in enumerate(frs):
        x = pad + k * (cw + pad)
        sheet.paste(Image.open(D / "sketch" / f"f{fr:04d}.png").convert("RGB"), (x, y))
        dr.text((x + 6, y + 4), f"f{fr}", font=f_sm, fill=(255, 255, 255))
    y += ch + pad
dr.text((pad, y + 2), "Same camera in every cell. MEASURED values in sketch_qc.json. Play sketch_d/strobe_lock_sketch.mp4 "
        "for normal speed.", font=f_sm, fill=(160, 152, 142))
sheet.save(D / "SKETCH_FRAMES.png")
print("wrote", D / "SKETCH_FRAMES.png", sheet.size)
