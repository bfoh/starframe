#!/usr/bin/env python3
"""Render cost measurement and projection (system python).

    render_bench.py summarize RENDER_LOG.json [...] [--frames 1008] [--to 1920x1080 --to-samples 256]
    render_bench.py blender-log BLENDER_STDOUT.log [...]     (old project logs: per-frame Time lines)
    render_bench.py machine --out benchmarks/machine         (fixed tiny benchmark, appended to history)

summarize reads bl.render_frames logs: median / p90 s per frame, first-frame
overhead (scene build, shader compile, BVH), machine load during the run,
and projects a full run. Projection to another resolution or sample count
scales by pixels x samples: an ESTIMATE (volumes, BVH and compile time do not
scale that way); measure a few frames at the target settings before trusting it.
A run is flagged CONTAMINATED when the load average exceeded the core count:
another render was competing, so the numbers say little about the scene.
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import statistics
import subprocess
import sys

_HERE = pathlib.Path(__file__).resolve()
for _p in _HERE.parents:
    if (_p / "lib" / "starframe").is_dir():
        sys.path.insert(0, str(_p / "lib"))
        ROOT = _p
        break

from starframe import paths  # noqa: E402

CORES = os.cpu_count() or 1


def _pct(xs, q):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(q * (len(xs) - 1))))]


def summarize(log, frames=None, to=None, to_samples=None):
    secs = [f["seconds"] for f in log["frames"]]
    if not secs:
        return {"error": "no frames"}
    st = log.get("settings") or {}
    res = st.get("res") or [0, 0]
    smp = st.get("samples") or 0
    load = max((log.get("load_start") or [0])[0], (log.get("load_end") or [0])[0])
    out = {"frames_rendered": len(secs), "median_s": round(statistics.median(secs), 2),
           "p90_s": round(_pct(secs, 0.9), 2), "first_frame_s": secs[0],
           "first_frame_overhead_s": round(secs[0] - statistics.median(secs[1:] or secs), 2),
           "total_s": log.get("total_seconds"), "settings": st, "blender": log.get("blender"),
           "load_max": round(load, 1), "cores": CORES, "contaminated": load > CORES,
           "stopped": log.get("stopped")}
    if frames:
        per = statistics.median(secs)
        scale = 1.0
        if to and res[0] and smp:
            w, h = map(int, to.split("x"))
            scale = (w * h) / (res[0] * res[1]) * ((to_samples or smp) / smp)
        out["projection"] = {"frames": frames, "scale": round(scale, 2),
                             "hours": round(frames * per * scale / 3600, 2),
                             "kind": "ESTIMATE (pixels x samples scaling)" if scale != 1 else "measured median x frames"}
    return out


def blender_log(path):
    """Per-frame times from Blender's stdout: ' Time: 01:23.45 (Saving: 00:00.12)'."""
    t = pathlib.Path(path).read_text(errors="replace")
    secs = []
    for m in re.finditer(r"^\s*Time:\s*(?:(\d+):)?(\d+):(\d+(?:\.\d+)?)\s*\(Saving", t, re.M):
        h = int(m.group(1) or 0)
        secs.append(h * 3600 + int(m.group(2)) * 60 + float(m.group(3)))
    if not secs:
        return {"file": str(path), "frames": 0}
    return {"file": str(path), "frames": len(secs), "median_s": round(statistics.median(secs), 2),
            "p90_s": round(_pct(secs, 0.9), 2), "total_h": round(sum(secs) / 3600, 2), "max_s": round(max(secs), 2)}


def machine(out):
    """Fixed benchmark: metal emblem, lookdev 480x270, 32 samples, 2 frames."""
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    run = out / "run"
    demo = ROOT / ".claude/skills/3d-modeling-materials/examples/demo_metal_emblem.py"
    t0 = datetime.datetime.now()
    load0 = os.getloadavg()
    r = subprocess.run(stdin=subprocess.DEVNULL, args=["nice", "-n", "19", paths.blender(), "-b", "--factory-startup", "--python-exit-code", "1",
                        "--python", str(demo), "--", "--out", str(run), "--render", "1", "--stage", "lookdev",
                        "--res", "480x270", "--samples", "32", "--every", "60", "--save-blend", "0"],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit("benchmark failed:\n" + r.stdout[-1500:] + r.stderr[-800:])
    log = json.load(open(run / "frames" / "render_log.json"))
    s = summarize(log)
    rec = {"date": t0.isoformat(timespec="seconds"), "load_before": [round(x, 1) for x in load0],
           "cores": CORES, "blender": log.get("blender"), "machine": log.get("machine"),
           "median_s": s["median_s"], "first_frame_s": s["first_frame_s"], "contaminated": s["contaminated"],
           "scene": "demo_metal_emblem lookdev 480x270 32spp"}
    with open(out / "history.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    for p in (run / "frames").glob("*.png"):
        p.unlink()
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("summarize")
    s.add_argument("logs", nargs="+")
    s.add_argument("--frames", type=int)
    s.add_argument("--to")
    s.add_argument("--to-samples", type=int)
    s = sub.add_parser("blender-log")
    s.add_argument("logs", nargs="+")
    s = sub.add_parser("machine")
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.cmd == "summarize":
        for p in a.logs:
            print(json.dumps({"log": p, **summarize(json.load(open(p)), a.frames, a.to, a.to_samples)}))
    elif a.cmd == "blender-log":
        for p in a.logs:
            print(json.dumps(blender_log(p)))
    else:
        print(json.dumps(machine(a.out)))


if __name__ == "__main__":
    main()
