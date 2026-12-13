#!/usr/bin/env python3
"""Measure proof P1b, the held-frame motion sketch (system python + numpy + Pillow), 4 Dec 2026.

    python3 sb_d_held_qc.py panels_d sketch_d

Reads <src>/held/f0001.png... and <src>/panels.json["held"] (kind per frame: still / spinup / strobe).
Writes <dst>/held_qc.json and <dst>/HELD_FRAMES.png (a still reader's evidence) and prints a summary.
Measures, on display-referred 8-bit luma:
- MAD per segment: mean |frame(f+1) - frame(f)| between consecutive frames (still = render-noise floor);
- LOOP_MAD_24 under the strobe: mean |frame(f+24) - frame(f)| (the wheel turned exactly 360 deg);
- STRUCTURE_MAD: consecutive strobe frames, only on pixels that are NOT the Ms (rows below the Ms: posts, floor,
  rim), where a turning wheel would show and a locked one should be at the noise floor;
- per-frame mean luma range and the largest frame-to-frame step (a first flicker look; not the P6 flash test);
- LOCK_VS_STILL: mean |first strobe frame - last still frame| in the Ms' band (the same places, other instants).
"""
import json
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "panels_d").resolve()
DST = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "sketch_d").resolve()
DST.mkdir(parents=True, exist_ok=True)
rows = json.load(open(SRC / "panels.json"))["held"]


def img(fr):
    return Image.open(SRC / "held" / f"f{fr:04d}.png").convert("RGB")


def luma(fr):
    a = np.asarray(img(fr), dtype=np.float32)
    return 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]


L = {r["frame"]: luma(r["frame"]) for r in rows}
kinds = {k: [r["frame"] for r in rows if r["kind"] == k] for k in ("still", "spinup", "strobe")}
H = next(iter(L.values())).shape[0]
# the Ms' band in the held frame (85 mm, FAR): rows ~ 0.30..0.68 of the height (MEASURED on D03 at 960x400:
# the Ms span y 135..265 of 400); the structure band is below it (posts, floor, far rim)
band = slice(int(0.30 * H), int(0.68 * H))
below = slice(int(0.70 * H), H)


def mad(frs, step=1, rs=slice(None)):
    s = set(frs)
    v = [float(np.mean(np.abs(L[f + step][rs] - L[f][rs]))) for f in frs if f + step in s]
    return round(float(np.mean(v)), 3) if v else None


means = {f: float(L[f].mean()) for f in L}
sb = kinds["strobe"]
out = {
    "frames": len(rows), "segments": {k: [v[0], v[-1]] for k, v in kinds.items() if v},
    "MAD_still": mad(kinds["still"]), "MAD_spinup": mad(kinds["spinup"]), "MAD_strobe": mad(sb),
    "STRUCTURE_MAD_still": mad(kinds["still"], rs=below), "STRUCTURE_MAD_spinup": mad(kinds["spinup"], rs=below),
    "STRUCTURE_MAD_strobe": mad(sb, rs=below),
    "BAND_MAD_strobe": mad(sb, rs=band), "BAND_MAD_still": mad(kinds["still"], rs=band),
    "LOOP_MAD_24": mad(sb, 24),
    "LOCK_VS_STILL_band": round(float(np.mean(np.abs(L[sb[0]][band] - L[kinds["still"][-1]][band]))), 3),
    "mean_luma": {k: [round(min(means[f] for f in v), 2), round(max(means[f] for f in v), 2)] for k, v in kinds.items() if v},
    "max_step_strobe": round(max(abs(means[f + 1] - means[f]) for f in sb if f + 1 in means and f + 1 in sb), 3),
    "step_spinup_to_strobe": round(means[sb[0]] - means[sb[0] - 1], 3),
    "note": "8-bit luma; 32 samples, denoised; the still segment's MAD is the render-noise floor",
}
json.dump(out, open(DST / "held_qc.json", "w"), indent=1)
for k, v in out.items():
    print(f"{k}: {v}")

# ---- frames sheet: the spin-up sampled, then 8 consecutive strobe frames ----
FONT = "/System/Library/Fonts/Helvetica.ttc"
f_lb, f_sm = ImageFont.truetype(FONT, 18), ImageFont.truetype(FONT, 13)
cw, ch = img(rows[0]["frame"]).size
sp = kinds["spinup"]
pick_sp = [kinds["still"][-1]] + [sp[int(round(x))] for x in np.linspace(len(sp) * 0.3, len(sp) - 1, 3)]
spd = {r["frame"]: r["speed_deg_per_frame"] for r in rows}
spec = [("REST, then SPIN-UP in steady light (180-degree shutter): the speed eases in and out to 15 deg/frame",
         pick_sp, lambda f: f"f{f} · {spd[f]:.1f}°/frame"),
        ("STROBE LOCK, same frame: frames %d-%d (each place now holds the next instant)" % (sb[0], sb[3]), sb[:4],
         lambda f: f"f{f}"),
        ("STROBE, continued: frames %d-%d" % (sb[4], sb[7]), sb[4:8], lambda f: f"f{f}")]
pad, lab, cols = 10, 30, 4
W = pad + cols * (cw + pad)
Hs = pad + len(spec) * (lab + ch + pad) + 26
sheet = Image.new("RGB", (W, Hs), (14, 13, 12))
dr = ImageDraw.Draw(sheet)
y = pad
for title, frs, cap in spec:
    dr.text((pad, y + 5), title, font=f_lb, fill=(235, 228, 218))
    y += lab
    for k, fr in enumerate(frs):
        x = pad + k * (cw + pad)
        sheet.paste(img(fr), (x, y))
        dr.text((x + 6, y + 4), cap(fr), font=f_sm, fill=(255, 255, 255))
    y += ch + pad
dr.text((pad, y + 2), "The board's own held frame (D03-D05: 85 mm f/2). MEASURED values in held_qc.json. Play "
        "sketch_d/held_frame_sketch.mp4 for normal speed.", font=f_sm, fill=(160, 152, 142))
sheet.save(DST / "HELD_FRAMES.png")
print("wrote", DST / "HELD_FRAMES.png", sheet.size)
