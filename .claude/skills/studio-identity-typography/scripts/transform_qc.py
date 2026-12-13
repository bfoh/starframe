#!/usr/bin/env python3
"""Light-to-object transformation QC (pure numpy/PIL): rendered frames +
the per-frame solid fraction exported by the demo (track extra "fx").

    python3 transform_qc.py FRAMES_DIR TRACK.json --out OUT_BASE [--mask FINAL_MASK_AT_STAGE_RES.png]

Checks (MEASURED):
  TX-SOLID-MONOTONIC  the solid (metal) share never decreases
  TX-DURATION         5 % -> 95 % solid takes >= 2.0 s: the change is SEEN,
                      not hidden in a few frames
  TX-WHITEOUT         worst frame: share of pixels with any channel >= 0.98
                      <= 1 % (HOME MADE audit: hinges hidden behind a flash)
  TX-FLASH            worst frame-to-frame change of mean luma <= 0.03
                      (Rec.709 luma on 0-1 sRGB values)
  TX-FLASH-SUBJECT    (with --mask) worst frame-to-frame change of mean luma
                      inside the subject region (final mask dilated by 4 % of
                      frame height) <= 0.08. The frame-wide TX-FLASH missed the
                      HOME MADE flash control (0.026: the reel fills 4.5 % of
                      the frame); in the subject region the control measures
                      0.203 and the good render 0.034 (20 Nov 2026). The 0.08
                      limit is calibrated on that one pair: a practice value.
  TX-HOLD             after the last fx change the picture holds still:
                      mean abs frame difference <= 0.01 for >= 1.5 s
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


def run(frames_dir, track, out, mask=None):
    tr = json.load(open(track))
    fx = tr["extra"]["fx"]
    fps = float(tr["fps"])
    frames = sorted(pathlib.Path(frames_dir).glob("*.png"))
    rep = Report("Light-to-object transformation QC", str(frames_dir))
    sol = np.array([fx["solid_fraction"][str(f)] for f in tr["frames"]], float)
    rep.check("TX-SOLID-MONOTONIC", round(float(np.min(np.diff(sol))), 6), ">=", -1e-9, "metal never turns back into light")
    i5, i95 = int(np.argmax(sol >= 0.05)), int(np.argmax(sol >= 0.95))
    rep.check("TX-DURATION", round((i95 - i5) / fps, 3), ">=", 2.0, "the transformation is seen, not hidden")
    clip, luma, sub = [], [], []
    prev, diffs = None, []
    reg = None
    if mask:
        from scipy import ndimage
        m = np.asarray(Image.open(mask).convert("L")) > 127
        reg = ndimage.binary_dilation(m, iterations=max(1, int(0.04 * m.shape[0])))
    for p in frames:
        a = np.asarray(Image.open(p).convert("RGB"), float) / 255.0
        clip.append(float((a.max(axis=2) >= 0.98).mean()))
        lum = a @ np.array([0.2126, 0.7152, 0.0722])
        luma.append(float(lum.mean()))
        if reg is not None and reg.shape == lum.shape:
            sub.append(float(lum[reg].mean()))
        if prev is not None:
            diffs.append(float(np.abs(a - prev).mean()))
        prev = a
    if not frames:
        rep.check("TX-FRAMES", 0, ">", 0, "rendered frames present")
        rep.write(out)
        return rep
    rep.check("TX-WHITEOUT", round(max(clip), 5), "<=", 0.01, f"worst frame {frames[int(np.argmax(clip))].name}")
    jumps = np.abs(np.diff(luma)) if len(luma) > 1 else np.array([0.0])
    rep.check("TX-FLASH", round(float(jumps.max()), 5), "<=", 0.03, f"worst between {frames[int(np.argmax(jumps))].name} and next")
    if reg is not None:
        if len(sub) == len(frames) and len(sub) > 1:
            sj = np.abs(np.diff(sub))
            rep.check("TX-FLASH-SUBJECT", round(float(sj.max()), 5), "<=", 0.08,
                      f"worst subject-region jump between {frames[int(np.argmax(sj))].name} and next (practice value)")
        else:
            rep.check("TX-FLASH-SUBJECT", "mask size != frame size", "==", "ok", "mask must be at the frames' resolution")
    last_change = max(int(f) for name in fx["tracks"] for f, v in fx["tracks"][name].items()
                      if v != fx["tracks"][name][str(tr["frames"][-1])]) if fx["tracks"] else tr["frames"][0]
    nums = [int(''.join(c for c in p.stem if c.isdigit())) for p in frames]
    hold = [d for d, n in zip(diffs, nums[1:]) if n > last_change + 1]
    hold_s = len(hold) / fps
    rep.check("TX-HOLD", round(hold_s, 3), ">=", 1.5, f"still after the last change (frame {last_change})")
    if hold:
        rep.check("TX-HOLD-STILL", round(max(hold), 5), "<=", 0.01, "mean abs frame difference during the hold")
    rep.note(f"solid share 5 % at frame {tr['frames'][i5]}, 95 % at {tr['frames'][i95]}; "
             f"mean luma range {min(luma):.3f}-{max(luma):.3f}")
    rep.write(out)
    with open(out + "_series.json", "w") as f:
        json.dump({"clip": clip, "luma": luma, "subject_luma": sub, "diff": diffs, "solid": sol.tolist()}, f)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frames")
    ap.add_argument("track")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mask", default=None, help="final mask at the frames' resolution (enables TX-FLASH-SUBJECT)")
    a = ap.parse_args()
    r = run(a.frames, a.track, a.out, a.mask)
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
