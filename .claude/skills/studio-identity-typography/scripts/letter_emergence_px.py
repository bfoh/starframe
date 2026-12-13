#!/usr/bin/env python3
"""How fast each letter emerges ON SCREEN, measured in the rendered pixels.

letter_qc's LA-EMERGE reads the keyed visibility (a linear radiance factor). On the
HOME MADE benchmark (c1 v5, 20 Nov 2026) the key took 7 frames from 10 % to 90 %
and passed, yet a critic saw every letter "jump to full size and white in one
frame". MEASURED on the last E: the brightest pixel went 37 -> 140 -> 216 -> 239
over f42-f45 (linear visibility 0.21 -> 0.65). The white letters sit on the Filmic
shoulder, so half the light already looks almost full. This script measures what
the viewer sees instead of what was keyed.

    python3 letter_emergence_px.py FRAMES_DIR TRACK.json POINTS.npz --out OUT_BASE [--min-frames 6]

Per letter: project its points with the render camera of every frame, take the
pixels of its FINAL screen box that no other letter's final box covers, and follow
their mean Rec.709 luma from the frame before the key starts to the end. Display
emergence = frames from 10 % to 90 % of the letter's final mean (frame count, not
interpolated). Letters whose frames are missing (stills runs) are skipped.

Checks (MEASURED, practice values from one benchmark, not sourced norms):
  LA-EMERGE-PX       the fastest letter (box mean) takes >= --min-frames (6) from 10 % to 90 %
  LA-EMERGE-PX-PEAK  (warn) the same on the box's 95th percentile (the bright part) >= --min-frames;
                     HOME MADE at 3-4 frames was seen as a snap by two critics
  LA-VISIBLE-GROWTH-PX  screen-height growth still to come at the frame the letter is first
                     half-seen in the pixels >= 0.15 (letter_qc's version uses the keyed value)
  LA-ARRIVAL-FLASH   no letter is brighter while arriving than when landed by more than 25 % of
                     its rise (c1 v5 PRODUCTIONS: up to 3.2x, the critic's "bright specks")
"""
import argparse
import json
import pathlib
import sys

import numpy as np
from PIL import Image

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
from starframe.report import Report  # noqa: E402
from starframe.testing import project  # noqa: E402

W709 = np.array([0.2126, 0.7152, 0.0722])


def _g(x, i):
    return x[i] if isinstance(x, list) else x


def screen_boxes(track, points, size):
    """{letter: [(x0, y0, x1, y1) in pixels per frame]} from the render camera."""
    ob = track["objects"]
    C = np.array(ob["Camera"]["matrix"], float).reshape(-1, 4, 4)
    lens, sw, res = ob["Camera"]["lens"], ob["Camera"]["sensor_width"], track["resolution"]
    w, h = size
    boxes = {}
    for name in track["extra"]["letters"]:
        P = points[name]
        bx = []
        for i in range(len(track["frames"])):
            q = np.array([project(C[i], p, _g(lens, i), _g(sw, i), res) for p in P[i]])
            xs, ys = q[:, 0] * w, (1.0 - q[:, 1]) * h
            bx.append((xs.min(), ys.min(), xs.max(), ys.max()))
        boxes[name] = bx
    return boxes


def run(frames_dir, track_path, points_path, out, min_frames=6):
    with open(track_path) as fh:
        track = json.load(fh)
    pts = np.load(points_path, allow_pickle=True)
    frames = track["frames"]
    files = {int(p.stem[1:]): p for p in pathlib.Path(frames_dir).glob("f*.png")}
    rep = Report("Letter emergence on screen (pixels)", str(frames_dir))
    if not files:
        rep.check("LA-EMERGE-PX", "no frames", "==", "frames", "")
        rep.write(out)
        return rep, {}
    with Image.open(next(iter(files.values()))) as im0:
        w, h = im0.size
    boxes = screen_boxes(track, {n: pts[n] for n in track["extra"]["letters"]}, (w, h))
    vis = track["extra"].get("visibility", {})
    masks = {}
    for n, bx in boxes.items():
        x0, y0, x1, y1 = bx[-1]
        m = np.zeros((h, w), bool)
        m[max(0, int(np.floor(y0))):int(np.ceil(y1)) + 1, max(0, int(np.floor(x0))):int(np.ceil(x1)) + 1] = True
        masks[n] = m
    own = {n: m & ~np.logical_or.reduce([masks[k] for k in masks if k != n]) for n, m in masks.items()}
    cache = {}

    def luma(f):
        if f not in cache:
            with Image.open(files[f]) as im:
                cache[f] = (np.asarray(im.convert("RGB")).astype(np.float64) / 255.0) @ W709
        return cache[f]

    per = {}
    for n in track["extra"]["letters"]:
        v = vis.get(n)
        if v is None or own[n].sum() < 4:
            continue
        k0 = next((k for k, x in enumerate(v) if x > 0), None)
        k1 = next((k for k, x in enumerate(v) if x >= 0.999), None)
        if k0 is None or k1 is None:
            continue
        span = [frames[k] for k in range(max(0, k0 - 1), min(len(frames), k1 + 6))]
        if not all(f in files for f in span):
            continue
        s = np.array([luma(f)[own[n]].mean() for f in span])
        pk = np.array([np.percentile(luma(f)[own[n]], 95) for f in span])
        lo, hi = s[0], s[-1]
        if hi - lo < 0.02:
            continue

        def ten_ninety(d):
            a = next(i for i, x in enumerate(d) if x >= 0.1)
            b = next(i for i, x in enumerate(d) if x >= 0.9)
            return int(b - a)
        d = (s - lo) / (hi - lo)
        dp = (pk - pk[0]) / max(1e-6, pk[-1] - pk[0])
        steps = np.diff(d)
        k50 = next(i for i, x in enumerate(d) if x >= 0.5)
        kk = frames.index(span[k50])
        h50 = boxes[n][kk][3] - boxes[n][kk][1]
        hl = boxes[n][-1][3] - boxes[n][-1][1]
        per[n] = {"frames": span, "display": [round(float(x), 3) for x in d], "emerge_px": ten_ninety(d),
                  "half_seen_frame": int(span[k50]), "growth_after_half_seen": round(float(hl / max(1e-6, h50) - 1.0), 3),
                  "emerge_px_peak": ten_ninety(dp), "overshoot": round(float(d.max() - 1.0), 3),
                  "largest_step": round(float(steps.max()), 3), "largest_step_frame": int(span[int(np.argmax(steps)) + 1]),
                  "own_px": int(own[n].sum())}
    if per:
        worst = min(per, key=lambda k: per[k]["emerge_px"])
        rep.check("LA-EMERGE-PX", per[worst]["emerge_px"], ">=", min_frames,
                  f"fastest on screen (box mean): {worst} (largest one-frame step {per[worst]['largest_step']:.2f} of its "
                  f"range at f{per[worst]['largest_step_frame']}); {len(per)} letters measured")
        wp = min(per, key=lambda k: per[k]["emerge_px_peak"])
        rep.check("LA-EMERGE-PX-PEAK", per[wp]["emerge_px_peak"], ">=", min_frames,
                  f"fastest bright part (box p95): {wp}. Two critics saw HOME MADE letters at 3-4 frames here as "
                  f"'snapping to full size and white' (c1 v5, v6); practice value", severity="warn")
        wg = min(per, key=lambda k: per[k]["growth_after_half_seen"])
        rep.check("LA-VISIBLE-GROWTH-PX", per[wg]["growth_after_half_seen"], ">=", 0.15,
                  f"{wg}: screen-height growth still to come when the letter is first half-seen ON SCREEN "
                  f"(f{per[wg]['half_seen_frame']}); same threshold as letter_qc LA-VISIBLE-GROWTH")
        wo = max(per, key=lambda k: per[k]["overshoot"])
        rep.check("LA-ARRIVAL-FLASH", per[wo]["overshoot"], "<=", 0.25,
                  f"{wo}: brightest arrival frame above its landed level, share of its rise (glints while turning)")
    else:
        rep.check("LA-EMERGE-PX", "no letter measurable", "==", "measured", "frames missing or no visibility key")
    rep.note("Small letters (a few px at 480x270) are measured on a sliver once neighbours' boxes are removed; "
             "motion blur and the rules can leak in (c1 look tests: the thin I read 0.02 growth in both variants). "
             "Read single small-letter values with care; trust the pattern across letters.")
    rep.note("display = mean luma of the letter's own final screen box, 0 at the frame before its key, 1 five frames "
             "after full key. A neighbour or the emblem inside the box biases it; the box excludes other letters' boxes.")
    rep.write(out)
    with open(out + "_letters.json", "w") as f:
        json.dump(per, f, indent=1)
    return rep, per


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frames")
    ap.add_argument("track")
    ap.add_argument("points")
    ap.add_argument("--out", required=True)
    ap.add_argument("--min-frames", type=int, default=6)
    a = ap.parse_args()
    r, per = run(a.frames, a.track, a.points, a.out, a.min_frames)
    for n, p in per.items():
        print(f"{n}: emerge {p['emerge_px']} (peak {p['emerge_px_peak']}) frames, growth after half-seen "
              f"{p['growth_after_half_seen']:.2f}, overshoot {p['overshoot']:.2f}, "
              f"largest step {p['largest_step']:.2f} at f{p['largest_step_frame']}")
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
