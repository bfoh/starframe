#!/usr/bin/env python3
"""Per-frame measurements of a reference clip (PyAV + numpy + PIL). Every output is MEASURED from pixels.

    <rea-video venv>/bin/python measure_clip.py CLIP.mp4 --out DIR [--fps 24]
        [--mark-from K] [--tagline-box x0,y0,x1,y1] [--full-height H]

Per frame k (CSV DIR/measure.csv):
  luma          mean Rec.709 luma (0..255) of the frame
  warm          mean(R) / mean(B): > 1 warm, < 1 cool
  sat           mean HSV saturation (0..1)
  diff          mean abs luma difference to the previous frame (0..255)
  gold_*        (k >= mark-from) bounding box of 'gold' pixels (R > 140, R - B > 55, G > 0.45 R): the mark's gold
                parts. x0,y0,x1,y1 in pixels, width/height as a share of the frame width, centre as a share of the
                frame, touches = which frame edges the box touches (l, r, t, b)
  tag_luma      (with --tagline-box) mean luma inside that box, for when a line of type appears
Plots DIR/curves.png (luma, warm, diff, gold width, tagline luma against time).
"""
import argparse
import csv
import pathlib

import av
import numpy as np
from PIL import Image, ImageDraw, ImageFont

F = "/System/Library/Fonts/Supplemental/Arial.ttf"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clip")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--mark-from", type=int, default=0)
    ap.add_argument("--tagline-box", default=None)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tb = [int(v) for v in a.tagline_box.split(",")] if a.tagline_box else None
    rows = []
    prev = None
    c = av.open(a.clip)
    for k, fr in enumerate(c.decode(c.streams.video[0])):
        im = fr.to_ndarray(format="rgb24").astype(np.float32)
        H, W, _ = im.shape
        R, G, B = im[..., 0], im[..., 1], im[..., 2]
        Y = 0.2126 * R + 0.7152 * G + 0.0722 * B
        mx, mn = im.max(axis=2), im.min(axis=2)
        sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
        r = {"k": k, "t": round(k / a.fps, 4), "luma": round(float(Y.mean()), 3),
             "warm": round(float(R.mean() / max(B.mean(), 1e-6)), 4), "sat": round(float(sat.mean()), 4),
             "diff": round(0.0 if prev is None else float(np.abs(Y[::2, ::2] - prev).mean()), 4)}
        prev = Y[::2, ::2]
        if k >= a.mark_from:
            m = (R > 140) & (R - B > 55) & (G > 0.45 * R)
            ys, xs = np.nonzero(m)
            if len(xs) > 200:
                x0, x1 = np.percentile(xs, [0.2, 99.8]).astype(int)
                y0, y1 = np.percentile(ys, [0.2, 99.8]).astype(int)
                tch = "".join(s for s, cnd in (("l", x0 <= 2), ("r", x1 >= W - 3), ("t", y0 <= 2), ("b", y1 >= H - 3)) if cnd)
                r.update(gold_x0=int(x0), gold_y0=int(y0), gold_x1=int(x1), gold_y1=int(y1),
                         gold_w=round((x1 - x0) / W, 4), gold_h_of_w=round((y1 - y0) / W, 4),
                         gold_cx=round((x0 + x1) / 2 / W, 4), gold_cy=round((y0 + y1) / 2 / H, 4),
                         gold_px=int(m.sum()), touches=tch)
        if tb:
            r["tag_luma"] = round(float(Y[tb[1]:tb[3], tb[0]:tb[2]].mean()), 3)
        rows.append(r)
    keys = []
    for r in rows:
        for kk in r:
            if kk not in keys:
                keys.append(kk)
    with open(out / "measure.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    # plot
    series = [("luma (0-255)", [r["luma"] for r in rows], (230, 230, 230)),
              ("warm R/B", [r["warm"] for r in rows], (240, 150, 60)),
              ("frame diff", [r["diff"] for r in rows], (120, 200, 255)),
              ("gold box width / frame width", [r.get("gold_w", np.nan) for r in rows], (230, 190, 60))]
    if tb:
        series.append(("tagline box luma", [r["tag_luma"] for r in rows], (150, 220, 150)))
    n = len(rows)
    Wp, rh, pad = 1400, 150, 60
    img = Image.new("RGB", (Wp, pad + len(series) * (rh + 30)), (14, 14, 18))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(F, 14)
    for i, (name, ys, col) in enumerate(series):
        y0 = pad + i * (rh + 30)
        ys = np.array(ys, dtype=float)
        ok = np.isfinite(ys)
        lo, hi = (np.nanmin(ys), np.nanmax(ys)) if ok.any() else (0, 1)
        hi = hi if hi > lo else lo + 1
        d.rectangle([60, y0, Wp - 20, y0 + rh], outline=(60, 60, 70))
        d.text((64, y0 - 18), f"{name}   min {lo:.3g}  max {hi:.3g}", fill=col, font=f)
        for s in range(0, int(n / a.fps) + 1):
            x = 60 + (Wp - 80) * s * a.fps / max(n - 1, 1)
            d.line([(x, y0), (x, y0 + rh)], fill=(35, 35, 45))
            if i == len(series) - 1:
                d.text((x - 4, y0 + rh + 4), f"{s}s", fill=(150, 150, 160), font=f)
        pts = [(60 + (Wp - 80) * k / max(n - 1, 1), y0 + rh - (rh - 4) * (v - lo) / (hi - lo) - 2)
               for k, v in enumerate(ys) if np.isfinite(v)]
        if len(pts) > 1:
            d.line(pts, fill=col, width=2)
    d.text((60, 14), f"{pathlib.Path(a.clip).name}: per-frame measurements (MEASURED), {n} frames at {a.fps:g} fps",
           fill=(230, 230, 230), font=ImageFont.truetype(F, 18))
    img.save(out / "curves.png")
    print(out / "measure.csv", out / "curves.png", n, "frames")


if __name__ == "__main__":
    main()
