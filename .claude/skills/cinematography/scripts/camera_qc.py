#!/usr/bin/env python3
"""Camera path QC from an exported plan (track.json). System python.

    python3 camera_qc.py TRACK.json --out OUT_BASE [--ease-ends] [--subject NAME]
        [--horizon down|up|still] [--max-roll 0.5] [--min-crossing 7.0] [--plot]
        [--static NAME [NAME ...]]

Checks (all MEASURED from the plan; none of them is artistic approval):
  CAM-ACCEL-KICK   no isolated acceleration spikes  (velocity jumps: bad keys)
  CAM-STEP-JUMP    per-frame displacement never changes > 2x frame to frame while moving
                   (>= 25 % of the largest step): frozen / duplicated frames, teleports
  CAM-JERK-KICK    no isolated jerk spikes          (acceleration jumps)
  CAM-ANG-KICK     no isolated angular-acceleration spikes (whip in the aim); not
                   applied when the view never rotates faster than 0.05 deg/s (float noise)
  CAM-ROLL         |roll| <= max-roll deg            (level horizon unless intended)
  CAM-EASE-ENDS    start/end speed <= 2 % of peak    (with --ease-ends)
  CAM-CROSSING     min frame-crossing time >= 7 s (WARN: judder risk, RED rule of thumb)
  SUBJ-IN-SAFE     subject centre inside the 90 % safe box all shot (with --subject)
  HORIZON-MONO     horizon height on screen moves one way only (with --horizon)
  PARALLAX-CROSSING  static objects (--static: background layers) cross the frame no
                   faster than one width per min-crossing s while in frame (WARN). Covers
                   trucks and dollies, where CAM-CROSSING (rotation only) reports nothing.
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

from starframe import motion as M  # noqa: E402
from starframe import plot  # noqa: E402
from starframe.report import Report  # noqa: E402


# Below this peak view rotation a move is treated as fixed-direction for
# CAM-ANG-KICK (derived: 0.05 deg/s at 24 fps is 0.002 deg/frame, about 0.07 px
# per frame at 1920 px across a 54 deg HFOV).
ANG_NOISE_DEG_S = 0.05


def step_jumps(tr, cam_name, ratio=2.0, floor=0.25):
    """Frames where the camera's per-frame displacement changes by more than
    `ratio` x from the previous frame while moving (larger step >= floor x the
    largest step): a frozen / duplicated frame or a teleport. A frozen frame
    at a naive join of two shots spreads its acceleration over 4 frames, which
    the gap-2 kick detector misses (measured 20 Nov 2026, handoff_naive f72-73)."""
    P = np.array(tr["objects"][cam_name]["matrix"], float).reshape(-1, 4, 4)[:, :3, 3]
    st = np.linalg.norm(np.diff(P, axis=0), axis=1)
    if not len(st) or st.max() < 1e-9:
        return []
    fl = floor * st.max()
    out = []
    for i in range(1, len(st)):
        a, b = st[i - 1], st[i]
        if max(a, b) >= fl and max(a, b) > ratio * max(min(a, b), 1e-12):
            out.append(tr["frames"][i])
    return out


def layer_screen_speed(tr, cam_name, name):
    """Screen speed (%W/s) of an object's centre projected through cam_name on
    every frame (pinhole, horizontal sensor fit), None where it is out of frame.
    Uses the named camera, not the export's active-camera 'screen' field."""
    cam = tr["objects"][cam_name]
    ob = tr["objects"][name]
    Ms = np.array(cam["matrix"], float).reshape(-1, 4, 4)
    C = np.array(ob["center"], float) if ob.get("center") else \
        np.array(ob["matrix"], float).reshape(-1, 4, 4)[:, :3, 3]
    w, h = tr["resolution"]
    xy, inside = [], []
    for i, Mc in enumerate(Ms):
        pc = np.linalg.inv(Mc) @ np.append(C[i], 1.0)
        z = -pc[2]
        fx = float(cam.get("lens", [35.0] * len(Ms))[i]) / float(cam.get("sensor_width", [36.0] * len(Ms))[i])
        if z <= 1e-6:
            xy.append((np.nan, np.nan))
            inside.append(False)
            continue
        x, y = 0.5 + fx * pc[0] / z, 0.5 + fx * (w / h) * pc[1] / z
        xy.append((x, (y - 0.5) * h / w))
        inside.append(0 <= x <= 1 and 0 <= y <= 1)
    xy = np.array(xy, float)
    fps = float(tr["fps"])
    V = np.gradient(xy, 1.0 / fps, axis=0) if len(xy) > 1 else np.zeros_like(xy)
    spd = np.linalg.norm(V, axis=1) * 100.0
    ok = [inside[i] and (i == 0 or inside[i - 1]) and (i == len(inside) - 1 or inside[i + 1])
          for i in range(len(inside))]
    return [float(s) if k and np.isfinite(s) else None for s, k in zip(spd, ok)]


def run(track_path, out, ease_ends=False, subject=None, horizon=None, max_roll=0.5,
        min_crossing=7.0, safe=0.9, do_plot=True, camera=None, static=None):
    tr = M.load_track(track_path)
    cm = M.camera_metrics(tr, camera)
    s = cm["summary"]
    rep = Report("Camera path QC", str(track_path))
    rep.check("CAM-ACCEL-KICK", s["accel_spike_frames"], "empty", None,
              "isolated acceleration spike = velocity jump (mismatched keys, uneven path points)")
    rep.check("CAM-STEP-JUMP", step_jumps(tr, cm["camera"]), "empty", None,
              "per-frame move changes > 2x between frames while moving: frozen/duplicated frame or teleport")
    rep.check("CAM-JERK-KICK", s["jerk_spike_frames"], "empty", None,
              "isolated jerk spike = acceleration jump (linear key meets eased key)")
    ang_spikes = s["ang_acc_spike_frames"]
    if ang_spikes and s["max_ang_speed_deg_s"] < ANG_NOISE_DEG_S:
        # local_spikes uses a floor RELATIVE to the series max: with a fixed view
        # direction the series is arccos float noise (~1e-5 deg/s) and "spikes"
        # appear (measured 20 Nov 2026 on closeup_reveal / cut_match CamB).
        rep.note(f"CAM-ANG-KICK: view rotation never exceeds {s['max_ang_speed_deg_s']:.2g} deg/s "
                 f"(< {ANG_NOISE_DEG_S} deg/s, sub-pixel): spike frames {ang_spikes[:6]} are float noise, ignored")
        ang_spikes = []
    rep.check("CAM-ANG-KICK", ang_spikes, "empty", None,
              "aim whips: the view direction changes speed abruptly")
    if s["max_abs_roll_deg"] is not None:
        rep.check("CAM-ROLL", s["max_abs_roll_deg"], "<=", max_roll, "unintended roll tilts the horizon")
    if ease_ends:
        peak = max(s["max_speed"], 1e-9)
        rep.check("CAM-EASE-ENDS-START", s["start_speed"] / peak, "<=", 0.02, "move should start from rest")
        rep.check("CAM-EASE-ENDS-END", s["end_speed"] / peak, "<=", 0.02, "move should land at rest")
    if s["min_crossing_time_s"] is not None:
        rep.check("CAM-CROSSING", s["min_crossing_time_s"], ">=", min_crossing,
                  "RED rule of thumb: <= 1 frame width per 7 s at 24 fps/180 deg; rotation-only estimate",
                  severity="warn")
    series = [("speed (units/s)", cm["frames"], cm["speed"]),
              ("acceleration", cm["frames"], cm["accel"]),
              ("jerk", cm["frames"], cm["jerk"]),
              ("view angular speed (deg/s)", cm["frames"], cm["ang_speed_deg_s"])]
    result = {"camera": s}
    if subject:
        sm = M.screen_metrics(tr, subject, safe=safe)
        rep.check("SUBJ-IN-FRAME", sm["summary"]["frames_outside_frame"], "empty", None, "subject leaves the frame")
        rep.check("SUBJ-IN-SAFE", sm["summary"]["frames_outside_safe"], "empty", None,
                  f"subject centre outside the {int(safe * 100)} % safe box")
        series.append((f"{subject} screen speed (%W/s)", cm["frames"], sm["screen_speed_pctW_s"]))
        result["subject"] = sm["summary"]
    if horizon:
        hy = M.horizon_screen_y(tr, camera)
        vals = [y for y in hy if y is not None]
        d = [b - a for a, b in zip(vals, vals[1:])]
        tol = 0.0005
        if horizon == "down":
            bad = [i for i, x in enumerate(d) if x > tol]
        elif horizon == "up":
            bad = [i for i, x in enumerate(d) if x < -tol]
        else:
            bad = [i for i, x in enumerate(d) if abs(x) > tol]
        rep.check("HORIZON-MONO", bad, "empty", None,
                  f"horizon should move {horizon} on screen without reversing (reads as hesitation)")
        rep.check("HORIZON-VISIBLE", sum(1 for y in vals if 0.0 <= y <= 1.0) / max(len(hy), 1), ">=", 0.6,
                  "the horizon is the anchor of an ascent: keep it in frame most of the shot", severity="warn")
        series.append(("horizon height on screen (0 bottom, 1 top)", cm["frames"], hy))
        result["horizon_y"] = hy
    if static:
        per = {}
        for name in static:
            if name not in tr["objects"]:
                rep.note(f"static object {name} not in the track: skipped")
                continue
            sp = [v for v in layer_screen_speed(tr, cm["camera"], name) if v is not None]
            per[name] = {"max_screen_speed_pctW_s": max(sp) if sp else None,
                         "min_crossing_s": (100.0 / max(sp)) if sp and max(sp) > 1e-9 else None,
                         "frames_in_frame": len(sp)}
        cross = [v["min_crossing_s"] for v in per.values() if v["min_crossing_s"] is not None]
        if cross:
            rep.check("PARALLAX-CROSSING", min(cross), ">=", min_crossing,
                      "static layers crossing the frame faster than 1 width per 7 s judder like a fast pan "
                      "(RED rule applied to screen motion; foreground layers are expected to be faster)",
                      severity="warn")
        for name, v in per.items():
            rep.note(f"layer {name}: max {v['max_screen_speed_pctW_s'] or 0:.2f} %W/s, crossing "
                      f"{v['min_crossing_s'] if v['min_crossing_s'] is not None else float('inf'):.2f} s "
                      f"({v['frames_in_frame']} frames in frame)")
        result["static"] = per
    rep.note(f"path length {s['path_length']:.3f}, max speed {s['max_speed']:.3f}/s, "
             f"max view rotation {s['max_ang_speed_deg_s']:.2f} deg/s")
    js, md = rep.write(out)
    if do_plot:
        plot.chart(out + "_curves.png", series, title=f"Camera QC  {pathlib.Path(track_path).name}")
    with open(out + "_metrics.json", "w") as f:
        json.dump(result, f, indent=1)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("track")
    ap.add_argument("--out", required=True)
    ap.add_argument("--camera")
    ap.add_argument("--ease-ends", action="store_true")
    ap.add_argument("--subject")
    ap.add_argument("--safe", type=float, default=0.9)
    ap.add_argument("--horizon", choices=["down", "up", "still"])
    ap.add_argument("--max-roll", type=float, default=0.5)
    ap.add_argument("--min-crossing", type=float, default=7.0,
                    help="RED: pan no faster than one frame width per ~7 s at 24 fps / 180 deg")
    ap.add_argument("--no-plot", action="store_true")
    ap.add_argument("--static", nargs="+", help="static objects (background layers) for PARALLAX-CROSSING")
    a = ap.parse_args()
    r = run(a.track, a.out, a.ease_ends, a.subject, a.horizon, a.max_roll, a.min_crossing, a.safe,
            not a.no_plot, a.camera, a.static)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
