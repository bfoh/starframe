#!/usr/bin/env python3
"""Look-dev measurements of lit frames against the ID pass of the same camera (same resolution).

    python3 lit_measure.py LIT_FRAMES_DIR ID_FRAMES_DIR --frames 262,272,310 [--json OUT.json]

Per frame (MEASURED, sRGB display values -> CIE L*): letter FRONT pixels (ID red codes 40..200,
front cap + front rim bevel) median / p10 / p90 L*, share of front pixels clipped (any channel >= 250),
per-letter median L*; non-letter pixels split into SKY (upper part, above the word box) and FLOOR (below)
mean L*; front-to-surround separation (front median L* - max(sky, floor) mean L*).
Targets set by the brief (practice values): fronts 85-92 L* at the hero, clipped share < 2 %.
"""
import argparse
import json
import pathlib

import numpy as np
from PIL import Image


def lstar(rgb):
    c = rgb / 255.0
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    Y = lin @ np.array([0.2126, 0.7152, 0.0722])
    return np.where(Y > 0.008856, 116 * np.cbrt(Y) - 16, 903.3 * Y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lit")
    ap.add_argument("idd")
    ap.add_argument("--frames", required=True)
    ap.add_argument("--json")
    a = ap.parse_args()
    out = {}
    for f in [int(x) for x in a.frames.split(",")]:
        L = np.asarray(Image.open(pathlib.Path(a.lit) / f"f{f:04d}.png").convert("RGB")).astype(float)
        I = np.asarray(Image.open(pathlib.Path(a.idd) / f"f{f:04d}.png").convert("RGB")).astype(int)
        if L.shape != I.shape:
            L = np.asarray(Image.fromarray(L.astype(np.uint8)).resize((I.shape[1], I.shape[0]), Image.LANCZOS)).astype(float)
        ls = lstar(L)
        r = I[..., 0]
        front = (r >= 30) & (I[..., 1] < 20)
        letter_any = (I.sum(-1) > 0) | front
        rows = np.where(front.any(1))[0]
        top = rows.min() if len(rows) else I.shape[0] // 2
        bot = rows.max() if len(rows) else I.shape[0] // 2
        sky = (~letter_any) & (np.arange(I.shape[0])[:, None] < top)
        floor = (~letter_any) & (np.arange(I.shape[0])[:, None] > bot)
        rec = {"front_px": int(front.sum())}
        if front.any():
            fl = ls[front]
            rec.update({"front_Lstar_median": round(float(np.median(fl)), 1),
                        "front_Lstar_p10": round(float(np.percentile(fl, 10)), 1),
                        "front_Lstar_p90": round(float(np.percentile(fl, 90)), 1),
                        "front_clipped_share": round(float((L[front].max(-1) >= 250).mean()), 4)})
            per = {}
            for i, n in enumerate("TIPSY"):
                code = 40 * (i + 1)
                m = front & (np.abs(r - code) <= 6)
                if m.sum() > 20:
                    per[n] = round(float(np.median(ls[m])), 1)
            rec["front_Lstar_by_letter"] = per
        rec["sky_Lstar_mean"] = round(float(ls[sky].mean()), 1) if sky.any() else None
        rec["floor_Lstar_mean"] = round(float(ls[floor].mean()), 1) if floor.any() else None
        surv = [v for v in (rec["sky_Lstar_mean"], rec["floor_Lstar_mean"]) if v is not None]
        if front.any() and surv:
            rec["front_minus_surround_Lstar"] = round(rec["front_Lstar_median"] - max(surv), 1)
        out[f] = rec
        print(f, json.dumps(rec))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
