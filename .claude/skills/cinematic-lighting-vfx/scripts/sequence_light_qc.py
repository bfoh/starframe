#!/usr/bin/env python3
"""Light QC over a whole SEQUENCE of rendered frames (pure numpy/PIL).

light_qc.py judges one still, usually the lock-up frame. On the HOME MADE emblem
benchmark (20 Nov 2026) the last frame passed every gold check three times while
the turn before it failed:
  v2/v3  the bevel strip ring mirrored into the flat fronts mid-turn: up to
         2,739 / 2,430 clipped px (2.1 / 1.9 % of a 480x270 frame);
  v4     the ring was ramped in late to stop that: the turn was near-black
         (p99.9 luma 0.067 over f1-100); a critic saw "a dark smudge followed by
         a fade-up on a flat logo".
This check reads every frame of a range.

    python3 sequence_light_qc.py FRAMES_DIR --out OUT_BASE [--range 30-144] [--hold-from 145]
                                 [--mask final_mask_stage.png]

Checks (MEASURED; Rec.709 luma on 0-1 sRGB values):
  SEQ-CLIP        worst frame: share of pixels with any channel >= 250/255
                  <= 0.001 (practice value: v2 0.021, v3 0.019 FAIL; v4 1e-5 PASS)
  SEQ-LEGIBLE     in --range, the dimmest frame's p99.9 luma >= 0.25: the
                  subject is lit while it moves, not only at the end (practice
                  value: v4 0.067 FAIL; the 0.5 turn-environment look test
                  0.42 at f20 and >= 0.6 from f40)
  SEQ-SETTLE      (with --hold-from) mean luma during the hold changes by
                  <= 0.002 between consecutive frames: the light has finished
                  when the hold starts
  SEQ-MASK-AREA   (with --mask) the subject mask covers >= 0.1 % of the frame.
                  render_mask PNGs carry the subject in ALPHA; read as RGB
                  luminance the HOME MADE reel mask was 15 px instead of 1,727,
                  and a day of halo numbers was measured on stray pixels (lesson,
                  20 Nov 2026). The mask is read exactly as light_qc reads it.
With --mask the series also holds, per frame, the subject's mean luma and the
mean luma of a ring 3-40 px around it (halo): a beam or haze that swells while
it should be spent shows there.
Thresholds are practice values calibrated on one benchmark, not sourced norms.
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

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from light_qc import _mask as load_mask  # noqa: E402  (alpha when it carries information)

W709 = np.array([0.2126, 0.7152, 0.0722])


def frame_stats(path):
    a = np.asarray(Image.open(path).convert("RGB")).astype(np.float64) / 255.0
    L = a @ W709
    return {"clip": float((a.max(axis=2) >= 250 / 255).mean()), "p999": float(np.percentile(L, 99.9)),
            "mean": float(L.mean())}


def subject_rings(mask_path, shape):
    """(subject, halo ring) boolean masks at the frame size."""
    from scipy import ndimage
    m = load_mask(mask_path, shape) > 0.5
    ring = ndimage.binary_dilation(m, iterations=40) & ~ndimage.binary_dilation(m, iterations=3)
    return m, ring


def run(frames_dir, out, rng=None, hold_from=None, clip_max=0.001, legible_min=0.25, settle_max=0.002,
        mask=None, mask_min=0.001):
    files = sorted(pathlib.Path(frames_dir).glob("f*.png"))
    rep = Report("Sequence light QC", str(frames_dir))
    if not files:
        rep.check("SEQ-FRAMES", 0, ">", 0, "rendered frames present")
        rep.write(out)
        return rep
    num = [int(p.stem[1:]) for p in files]
    st = [frame_stats(p) for p in files]
    subj = halo = None
    if mask:
        shape = np.asarray(Image.open(files[0])).shape[:2]
        sm, ring = subject_rings(mask, shape)
        rep.check("SEQ-MASK-AREA", round(float(sm.mean()), 5), ">=", mask_min,
                  f"{int(sm.sum())} px of {sm.size} (alpha channel when it carries information)")
        subj, halo = [], []
        for p in files:
            L = (np.asarray(Image.open(p).convert("RGB")).astype(np.float64) / 255.0) @ W709
            subj.append(float(L[sm].mean()) if sm.any() else 0.0)
            halo.append(float(L[ring].mean()) if ring.any() else 0.0)
    clip = [s["clip"] for s in st]
    k = int(np.argmax(clip))
    rep.check("SEQ-CLIP", round(clip[k], 6), "<=", clip_max, f"worst frame f{num[k]} ({clip[k] * 100:.2f} % of pixels)")
    if rng:
        a, b = rng
        sel = [i for i, n in enumerate(num) if a <= n <= b]
        if sel:
            j = min(sel, key=lambda i: st[i]["p999"])
            rep.check("SEQ-LEGIBLE", round(st[j]["p999"], 4), ">=", legible_min,
                      f"dimmest frame in f{a}-f{b}: f{num[j]} (p99.9 luma)")
        else:
            rep.check("SEQ-LEGIBLE", "no frames in range", "==", "ok", f"--range {a}-{b}")
    if hold_from is not None:
        hold = [s["mean"] for n, s in zip(num, st) if n >= hold_from]
        if len(hold) > 1:
            d = float(np.abs(np.diff(hold)).max())
            rep.check("SEQ-SETTLE", round(d, 6), "<=", settle_max, f"largest mean-luma step from f{hold_from}")
    if subj is not None:
        kh = int(np.argmax(halo))
        rep.note(f"subject mean luma {min(subj):.3f}-{max(subj):.3f}; halo peak {halo[kh]:.3f} at f{num[kh]}")
    rep.note(f"{len(files)} frames f{num[0]}-f{num[-1]}; p99.9 luma range "
             f"{min(s['p999'] for s in st):.3f}-{max(s['p999'] for s in st):.3f}")
    rep.write(out)
    with open(out + "_series.json", "w") as f:
        json.dump({"frames": num, "clip": clip, "p999": [s["p999"] for s in st], "mean": [s["mean"] for s in st],
                   **({"subject": subj, "halo": halo} if subj is not None else {})}, f)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("frames")
    ap.add_argument("--out", required=True)
    ap.add_argument("--range", default=None, help="A-B: frames in which the subject must be legible")
    ap.add_argument("--hold-from", type=int, default=None, help="first frame of the hold")
    ap.add_argument("--mask", default=None, help="subject mask (render_mask PNG: alpha) -> subject/halo series")
    a = ap.parse_args()
    rng = tuple(int(v) for v in a.range.split("-")) if a.range else None
    r = run(a.frames, a.out, rng, a.hold_from, mask=a.mask)
    print("PASS" if r.passed else "FAIL", a.out)
    sys.exit(0 if r.passed else 1)
