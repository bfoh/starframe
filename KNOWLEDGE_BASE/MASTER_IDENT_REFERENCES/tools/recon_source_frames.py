#!/usr/bin/env python3
"""Rebuild the source film's own frame sequence from a real-time screen recording of a player.

    <rea-video venv>/bin/python recon_source_frames.py REC.mov --crop W:H:X:Y --fps 24 --out DIR
        [--start-search 3.5 4.2] [--fit-range 4.0 13.0] [--width 1600]

Why: a screen recording runs at the display rate (here ~58-60 Hz, variable). Each source frame appears 2-3 times;
measuring on the raw recording mixes real motion with repeats. This keeps the recording's own timestamps (PyAV),
finds where the picture changes, fits a fixed source-frame grid t0 + k/fps to those change times, and takes for each
source frame k the first recorded frame inside its interval.

Writes:
  DIR/recon.mp4        the rebuilt sequence at the source rate (x264 crf 10), cropped, --width wide
  DIR/recon.json       t0, fps, fit residuals, per-frame mapping (source k -> recording frame index/time), gaps
  DIR/changes.csv      recording frame index, time, mean abs difference to the previous frame (crop, 0..255)
Every number here is MEASURED from the recording; the source frame rate is an input that the change times must
support (the fit residuals say whether they do).
"""
import argparse
import csv
import json
import pathlib
import subprocess

import av
import numpy as np


def frames(path, crop, small_w):
    W, H, X, Y = crop
    c = av.open(str(path))
    vs = c.streams.video[0]
    for fr in c.decode(vs):
        a = fr.to_ndarray(format="rgb24")[Y:Y + H, X:X + W]
        yield float(fr.time), a, small_w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rec")
    ap.add_argument("--crop", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--out", required=True)
    ap.add_argument("--start-search", type=float, nargs=2, default=(0.0, 1e9))
    ap.add_argument("--fit-range", type=float, nargs=2, default=None)
    ap.add_argument("--end", type=float, default=None, help="recording time of the last source frame's end (s)")
    ap.add_argument("--width", type=int, default=1600)
    a = ap.parse_args()
    crop = tuple(int(v) for v in a.crop.split(":"))
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    # pass 1: timestamps + change signal on a small grey copy
    T, D = [], []
    prev = None
    step = max(1, crop[0] // 480)
    for t, arr, _ in frames(a.rec, crop, 480):
        g = arr[::step, ::step].astype(np.float32).mean(axis=2)
        T.append(t)
        D.append(0.0 if prev is None else float(np.abs(g - prev).mean()))
        prev = g
    T, D = np.array(T), np.array(D)
    with open(out / "changes.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["i", "t", "diff"])
        for i, (t, d) in enumerate(zip(T, D)):
            w.writerow([i, f"{t:.6f}", f"{d:.4f}"])

    # play start: the largest change inside the start search window
    m = (T >= a.start_search[0]) & (T <= a.start_search[1])
    i0 = int(np.argmax(np.where(m, D, -1)))
    t_first = T[i0]
    # change frames: above a local adaptive threshold (4 x rolling median, floor 0.6)
    med = np.array([np.median(D[max(0, i - 15):i + 16]) for i in range(len(D))])
    chg = np.where(D > np.maximum(0.6, 4 * med))[0]
    lo, hi = a.fit_range if a.fit_range else (t_first, T[-1])
    sel = [i for i in chg if lo <= T[i] <= hi]
    k = np.round((T[sel] - t_first) * a.fps)
    t0 = float(np.median(T[sel] - k / a.fps)) if sel else t_first
    resid = (T[sel] - (t0 + k / a.fps)) if sel else np.array([0.0])
    # does the grid explain the changes? fraction of change times within 1 recording frame (~17 ms) of a grid line
    frac_on_grid = float(np.mean(np.abs(resid) < 0.0175)) if sel else 0.0

    t_end = a.end if a.end else T[-1]
    n = int(np.floor((t_end - t0) * a.fps + 1e-6))
    mapping, gaps = [], []
    for kk in range(n):
        lo_t = t0 + kk / a.fps
        hi_t = t0 + (kk + 1) / a.fps
        idx = np.where((T >= lo_t + 0.004) & (T < hi_t - 0.004))[0]
        if len(idx):
            mapping.append((kk, int(idx[0]), float(T[idx[0]])))
        else:
            gaps.append(kk)
            j = int(np.searchsorted(T, lo_t)) - 1
            mapping.append((kk, max(0, j), float(T[max(0, j)])))

    # pass 2: write the chosen frames as a source-rate clip
    want = {}
    for kk, i, _ in mapping:
        want.setdefault(i, []).append(kk)
    H = int(round(crop[1] * a.width / crop[0] / 2) * 2)
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", f"{crop[0]}x{crop[1]}", "-r", str(a.fps), "-i", "-",
                            "-vf", f"scale={a.width}:{H}:flags=lanczos", "-c:v", "libx264", "-preset", "slow",
                            "-crf", "10", "-pix_fmt", "yuv420p", str(out / "recon.mp4")], stdin=subprocess.PIPE)
    i = -1
    for t, arr, _ in frames(a.rec, crop, 480):
        i += 1
        for _ in want.get(i, []):
            enc.stdin.write(np.ascontiguousarray(arr).tobytes())
    enc.stdin.close()
    enc.wait()

    rep = {"recording": str(a.rec), "crop": crop, "fps": a.fps, "recording_frames": len(T),
           "play_start_change_time": t_first, "t0_fit": t0, "fit_changes": len(sel),
           "fit_resid_ms_median_abs": float(np.median(np.abs(resid)) * 1000),
           "fit_resid_ms_p95_abs": float(np.percentile(np.abs(resid), 95) * 1000),
           "share_changes_on_grid_17ms": frac_on_grid, "t_end": t_end, "source_frames": n,
           "duration_s": n / a.fps, "gaps_no_recorded_frame": gaps,
           "mapping": [{"k": kk, "rec_index": i, "rec_t": round(tt, 4)} for kk, i, tt in mapping],
           "output": str(out / "recon.mp4"), "size": [a.width, H]}
    json.dump(rep, open(out / "recon.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in rep.items() if k != "mapping"}, indent=1))


if __name__ == "__main__":
    main()
