"""Common runner for Blender examples (import inside Blender).

Every example script defines build(args) -> dict(track=[object names],
qc=[...], frames=range) and ends with `demo.main(build)`. Invocation:

    blender36 -b --factory-startup --python-exit-code 1 --python EXAMPLE.py -- \
        --out DIR [--stage blocking|motion|lookdev] [--render 0|1] [--every N]

--render 0 (default) builds the scene, bakes the plan, exports track.json and
saves the .blend in seconds: what the tests run. --render 1 also renders the
frames through bl.render_frames (timed, disk-guarded).
"""
import argparse
import json
import os
import time

import bpy

from . import bl


def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="blocking")
    ap.add_argument("--render", type=int, default=0)
    ap.add_argument("--every", type=int, default=1, help="render every Nth frame (blocking only)")
    ap.add_argument("--res", default=None, help="override WxH")
    ap.add_argument("--samples", type=int, default=None)
    ap.add_argument("--save-blend", type=int, default=1)
    ap.add_argument("--opt", action="append", default=[], help="key=value example options")
    a = ap.parse_args(bl.args_after_dashes())
    a.opts = dict(kv.split("=", 1) for kv in a.opt)
    return a


def main(build):
    a = parse()
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    spec = build(a)
    sc = bpy.context.scene
    frames = list(spec.get("frames", range(sc.frame_start, sc.frame_end + 1)))
    if spec.get("track"):
        bl.export_track(os.path.join(a.out, "track.json"), spec["track"], frames, extra=spec.get("extra"))
    if spec.get("points"):
        bl.export_points(os.path.join(a.out, "points.npz"), spec["points"], frames)
    res = tuple(int(x) for x in a.res.split("x")) if a.res else None
    settings = bl.set_stage(a.stage, res=res, samples=a.samples)
    if spec.get("after_stage"):
        spec["after_stage"](a)
    if a.save_blend:
        bl.save(os.path.join(a.out, "scene.blend"))
    manifest = {"example": spec.get("name"), "stage": a.stage, "settings": settings,
                "frames": [frames[0], frames[-1]], "build_seconds": round(time.time() - t0, 2),
                "blender": bpy.app.version_string, "qc": spec.get("qc", [])}
    if a.render:
        rf = frames[:: a.every] if a.every > 1 else frames
        if spec.get("render_frames"):
            rf = spec["render_frames"]
        log = bl.render_frames(os.path.join(a.out, "frames"), rf, settings=settings)
        manifest["render"] = {k: log.get(k) for k in ("total_seconds", "median_s_per_frame", "first_frame_s",
                                                      "stopped", "load_start", "load_end")}
        manifest["render"]["frames_rendered"] = len(log["frames"])
        if spec.get("post_render"):
            spec["post_render"](a)
    with open(os.path.join(a.out, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1, default=str)
    print("SF_DEMO_OK", spec.get("name"), a.out)
