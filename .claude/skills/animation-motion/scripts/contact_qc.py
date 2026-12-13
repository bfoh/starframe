#!/usr/bin/env python3
"""Water-contact choreography QC (system python).

    python3 contact_qc.py TRACK.json --object Emblem --out OUT_BASE
        [--touch-tol 0.01] [--max-dip 0.08] [--min-drop 0.03] [--max-drop 0.30]

Reads track.json written by demo_water_contact.py (or any shot that stores
extra.water = water plan and extra.lowest = per-frame exact lowest vertex of
the object [x, y, z], measured from the evaluated mesh). Uses water.height,
the same function that drives the water mesh.

  CONTACT-TOUCH:n       at each planned contact the lowest point meets the
                        surface: gap in [-max_dip, +touch_tol] (no hover, no plunge)
  CONTACT-MEASURED      measured contacts (local minima of the gap within
                        touch_tol) == planned contacts (+-1 frame), none extra
  CONTACT-NO-PENETRATION outside +-2 frames of a contact, gap >= -5 mm
  RIPPLE-SYNC:n         the water's contact source starts on the measured
                        contact frame (+-1) and within 0.15 m of the touch point
  CONTACT-MOMENTUM:n    horizontal speed drops 3-30 % across the contact
                        (0 % = the water has no effect: the STARBOY skim failure)
  CONTACT-REBOUND:n     vertical velocity reverses (down before, up after)
  MOT-ACCEL-KICK        no velocity jumps of the centre outside contacts
Plot: OUT_curves.png (gap to water, horizontal speed, height).
"""
import argparse
import json
import pathlib
import sys

import numpy as np

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        break
sys.path.insert(0, str(_HERE.parent))

import water as W  # noqa: E402
from starframe import motion as M  # noqa: E402
from starframe import plot  # noqa: E402
from starframe.report import Report  # noqa: E402


def analyse(track, obj):
    ex = track["extra"]
    plan = ex["water"]
    frames = np.array(track["frames"])
    low = np.array(ex["lowest"][obj])                       # (n, 3)
    gap = np.array([low[i, 2] - W.height(low[i, 0], low[i, 1], int(f), plan) for i, f in enumerate(frames)])
    mats = np.array(track["objects"][obj]["matrix"]).reshape(-1, 4, 4)
    pos = mats[:, :3, 3]
    fps = track["fps"]
    vel = np.gradient(pos, axis=0) * fps
    hspeed = np.hypot(vel[:, 0], vel[:, 1])
    return frames, gap, pos, vel, hspeed, plan, low


def run(track_path, obj, out, touch_tol=0.01, max_dip=0.08, min_drop=0.03, max_drop=0.30):
    tr = M.load_track(track_path)
    frames, gap, pos, vel, hs, plan, low = analyse(tr, obj)
    planned = [int(c) for c in tr["extra"].get("planned_contacts", [s["frame"] for s in plan["contacts"]])]
    idx = {int(f): i for i, f in enumerate(frames)}
    rep = Report("Water-contact choreography", f"{track_path} :: {obj}")
    for n, c in enumerate(planned):
        g = float(gap[idx[c]])
        rep.check(f"CONTACT-TOUCH:{n}@f{c}", round(g, 4), "in", [-max_dip, touch_tol],
                  "the lowest point must meet the water on the contact frame (hover = no contact, deep = plunge)")
    mins = [int(frames[i]) for i in range(1, len(gap) - 1)
            if gap[i] <= touch_tol and gap[i] <= gap[i - 1] and gap[i] <= gap[i + 1]]
    merged = []
    for f in mins:
        if not merged or f - merged[-1] > 3:
            merged.append(f)
    unmatched = [c for c in planned if not any(abs(c - m) <= 1 for m in merged)]
    extra = [m for m in merged if not any(abs(c - m) <= 1 for c in planned)]
    rep.check("CONTACT-MEASURED", {"missing": unmatched, "unplanned": extra}, "==", {"missing": [], "unplanned": []},
              "measured touches must be exactly the planned ones")
    near = np.zeros(len(frames), bool)
    for c in planned:
        near |= np.abs(frames - c) <= 2
    pen = [int(frames[i]) for i in np.where((~near) & (gap < -0.005))[0]]
    rep.check("CONTACT-NO-PENETRATION", pen, "empty", None, "the object passes through the surface away from a contact")
    srcs = plan["contacts"]
    for n, c in enumerate(planned):
        m = min(merged, key=lambda x: abs(x - c)) if merged else c
        s = min(srcs, key=lambda s: abs(s["frame"] - m)) if srcs else None
        if s is None:
            rep.check(f"RIPPLE-SYNC:{n}", "no water source", "==", "source", "every contact must disturb the water")
            continue
        i = idx[m]
        dist = float(np.hypot(s["x"] - low[i, 0], s["y"] - low[i, 1]))
        rep.check(f"RIPPLE-SYNC-TIME:{n}@f{c}", int(s["frame"] - m), "in", [-1, 1],
                  "ripple onset frame minus measured contact frame")
        rep.check(f"RIPPLE-SYNC-PLACE:{n}@f{c}", round(dist, 3), "<=", 0.15,
                  "ripple source distance from the measured touch point (m)")
        b = slice(max(0, idx[c] - 5), max(1, idx[c] - 2))
        a = slice(idx[c] + 2, min(len(hs), idx[c] + 5))
        before, after = float(np.mean(hs[b])), float(np.mean(hs[a]))
        drop = (before - after) / before if before > 1e-6 else 0.0
        rep.check(f"CONTACT-MOMENTUM:{n}@f{c}", round(drop, 3), "in", [min_drop, max_drop],
                  "horizontal speed must drop at the contact: the water takes momentum")
        vz_b, vz_a = float(np.mean(vel[b, 2])), float(np.mean(vel[a, 2]))
        rep.check(f"CONTACT-REBOUND:{n}@f{c}", bool(vz_b < 0 < vz_a), "==", True,
                  f"vertical velocity reverses at the contact (before {vz_b:+.2f}, after {vz_a:+.2f} m/s)")
    sp, _ = M.local_spikes(np.linalg.norm(np.gradient(vel, axis=0), axis=1))
    sp = [int(frames[i]) for i in sp if not any(abs(frames[i] - c) <= 2 for c in planned)]
    rep.check("MOT-ACCEL-KICK", sp, "empty", None, "velocity jumps outside the designed contacts")
    rep.note(f"measured contact frames {merged}; planned {planned}; min gap {gap.min():.4f} m at frame "
             f"{int(frames[int(np.argmin(gap))])}")
    rep.write(out)
    xs = [int(f) for f in frames]
    plot.chart(out + "_curves.png", [("gap lowest point - water (m)", xs, gap.tolist()),
                                     ("horizontal speed (m/s)", xs, hs.tolist()),
                                     ("centre height (m)", xs, pos[:, 2].tolist())],
               title=f"Water contact  {obj}", marks=planned)
    return rep


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("track")
    ap.add_argument("--object", default="Emblem")
    ap.add_argument("--out", required=True)
    ap.add_argument("--touch-tol", type=float, default=0.01)
    ap.add_argument("--max-dip", type=float, default=0.08)
    ap.add_argument("--min-drop", type=float, default=0.03)
    ap.add_argument("--max-drop", type=float, default=0.30)
    a = ap.parse_args()
    r = run(a.track, a.object, a.out, a.touch_tol, a.max_dip, a.min_drop, a.max_drop)
    print(("PASS" if r.passed else "FAIL"), a.out + ".md")
    sys.exit(0 if r.passed else 1)
