#!/usr/bin/env python3
"""Camera-motion and continuity analysis from PIXELS (no scene data needed).

    python3 video_motion.py FILE.mp4|'frames/f%04d.png' --out OUT_BASE [--fps 24]
        [--width 192] [--max-pan-pctw 14.3] [--max-cut-luma-jump 0.15] [--cuts 529,565,601]

--cuts: first frames (1-based) of each new shot from the edit list. Without it,
cuts are detected (global jump, local jump, or phase-correlation collapse); a
cut whose background continues can still be missed, so pass the list when known.

Use it on any film, including finished renders whose scene data is lost.
Per frame it estimates the global image translation (phase correlation on a
downscaled luma copy), mean luma and frame-to-frame change, then reports:
  VID-PAN-SPEED     peak global pan in % of frame width per second; RED's rule
                    of thumb (one frame width per 7 s at 24 fps / 180 deg) is
                    14.3 %W/s (WARN: estimate, rotation + translation mixed)
  VID-PAN-KICK      isolated acceleration spikes of the global motion (bumps)
  VID-JITTER        sign flips of small frame-to-frame motion (shake/hunting)
  VID-CUT-LUMA      brightness jump across detected cuts (STARBOY: "the
                    brightness jumps at the B02->B03 cut")
  VID-POPS          single-frame change spikes that are not cuts (pops, flicker)
Plot: OUT_curves.png (pan speed, luma, change, cut marks).
Phase correlation is reliable for pans / tilts / trucks with texture; on
zooms, dissolves and mostly-local motion its confidence (peak) drops and the
frame is excluded from pan statistics.
"""
import argparse
import json
import pathlib
import sys

import numpy as np

for _p in pathlib.Path(__file__).resolve().parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break

from starframe import media, plot  # noqa: E402
from starframe import motion as M  # noqa: E402
from starframe.report import Report  # noqa: E402


def analyse(src, fps=24.0, width=192, image_seq_fps=None, cuts=None):
    """cuts: 1-based first frames of new shots from the edit list (overrides detection)."""
    fr = media.read_gray(src, width=width, fps=image_seq_fps)
    gm = media.global_motion(fr)
    mean, diff = media.luma_stats(fr)
    dx, dy, peak = gm[:, 0], gm[:, 1], gm[:, 2]
    if cuts:
        cuts, cut_thr = sorted(int(c) - 1 for c in cuts if 1 < int(c) <= len(diff)), None
    else:
        cuts, cut_thr = media.cut_candidates(diff, peak)
    ok = peak >= 0.05
    for c in cuts:  # a cut is not a pan
        ok[c] = False
    spd = np.hypot(dx, dy) / width * 100.0 * fps  # % frame width per second
    spd_ok = np.where(ok, spd, np.nan)
    return {"n": len(fr), "width": width, "dx": dx.tolist(), "dy": dy.tolist(), "peak": peak.tolist(),
            "pan_pctw_s": spd_ok.tolist(), "luma": mean.tolist(), "diff": diff.tolist(), "cuts": cuts,
            "cut_threshold": cut_thr}


def run(src, out, fps=24.0, width=192, max_pan=14.3, max_cut_jump=0.15, image_seq_fps=None, cuts=None):
    A = analyse(src, fps, width, image_seq_fps, cuts)
    n = A["n"]
    rep = Report("Video motion & continuity (pixel-based)", str(src))
    pan = np.array(A["pan_pctw_s"], dtype=float)
    valid = ~np.isnan(pan)
    if valid.any():
        # 3-frame median: one bad correlation frame must not set the peak
        med = np.array([np.nanmedian(pan[max(0, i - 1):i + 2]) if valid[i] else np.nan for i in range(n)])
        rep.check("VID-PAN-SPEED", round(float(np.nanmax(med)), 2), "<=", max_pan,
                  "RED rule of thumb: <= 1 frame width per 7 s (14.3 %W/s) at 24 fps", severity="warn")
        v = np.where(valid, pan, 0.0)
        acc = np.abs(np.gradient(v))
        kicks, _ = M.local_spikes(acc, k=4.0, floor_frac=0.15)
        kicks = [k for k in kicks if all(abs(k - c) > 2 for c in A["cuts"])]
        rep.check("VID-PAN-KICK", kicks, "empty", None, "global motion changes speed abruptly (bump / hitch)",
                  severity="warn")
        dx = np.array(A["dx"])
        small = np.abs(dx) < 1.5
        flips = int(np.sum((np.sign(dx[1:]) != np.sign(dx[:-1])) & small[1:] & small[:-1] & (np.abs(dx[1:]) > 0.15)))
        rep.check("VID-JITTER", round(flips / max(1, n), 4), "<=", 0.05,
                  "share of frames where small motion reverses direction (hunting / shake)", severity="warn")
    jumps = []
    L = A["luma"]
    for c in A["cuts"]:
        if 2 <= c < n - 2:
            before = float(np.mean(L[max(0, c - 3):c]))
            after = float(np.mean(L[c:c + 3]))
            jumps.append({"frame": c + 1, "before": round(before, 3), "after": round(after, 3),
                          "jump": round(after - before, 3)})
    big = [j for j in jumps if abs(j["jump"]) > max_cut_jump]
    rep.check("VID-CUT-LUMA", big, "empty", None,
              f"brightness jump > {max_cut_jump} across a cut reads as a continuity break (unless intended)",
              severity="warn")
    diff = np.array(A["diff"])
    pops, _ = M.local_spikes(diff, k=5.0, floor_frac=0.25)
    pops = [p + 1 for p in pops if p not in A["cuts"]]
    rep.check("VID-POPS", pops, "empty", None, "one-frame change spikes that are not cuts: pops, flicker, missing frames",
              severity="warn")
    rep.note(f"{n} frames analysed at {width}px; cuts at frames {[c + 1 for c in A['cuts']]}; "
             f"cut luma: {json.dumps(jumps)}")
    rep.write(out)
    xs = list(range(1, n + 1))
    plot.chart(out + "_curves.png", [("global pan speed (%W/s)", xs, [None if np.isnan(x) else x for x in pan]),
                                     ("mean luma", xs, L), ("frame-to-frame change", xs, A["diff"])],
               title=f"Video motion  {pathlib.Path(str(src)).name}", marks=[c + 1 for c in A["cuts"]])
    with open(out + "_raw.json", "w") as f:
        json.dump(A, f)
    return rep, A


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--out", required=True)
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--width", type=int, default=192)
    ap.add_argument("--max-pan-pctw", type=float, default=14.3)
    ap.add_argument("--max-cut-luma-jump", type=float, default=0.15)
    ap.add_argument("--seq-fps", type=float, help="frame rate when src is an image sequence pattern")
    ap.add_argument("--cuts", help="comma-separated 1-based first frames of new shots (edit list)")
    a = ap.parse_args()
    cuts = [int(x) for x in a.cuts.split(",") if x.strip()] if a.cuts else None
    r, _ = run(a.src, a.out, a.fps, a.width, a.max_pan_pctw, a.max_cut_luma_jump, a.seq_fps, cuts)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
