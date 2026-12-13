#!/usr/bin/env python3
"""Run the camera-rig suite: build (+ render) each rig on the neutral set, then
camera_qc, cut_qc (when the rig writes a cutlist.json), camera_plot and a
review pack. System python; every job runs under `nice -n 19`.

    python3 run_camera_suite.py --out DIR [--rigs dolly_in truck_alongside ...]
        [--render 0|1] [--stage blocking|motion] [--every 1] [--variant RIG=VARIANT ...]

Outputs per rig in DIR/<name>/: frames/, track.json, qc_camera.md/.json
(+ qc_camera_B for two-camera cuts), qc_cuts.md/.json, camera_path.png,
camera_speed.png, review/ (review.mp4, strips/ ...), suite_record.json.
Refuses to start a rig when free disk < 5 GB. Never renders lookdev / final.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve()
SKILL = HERE.parents[1]
ROOT = next(p for p in HERE.parents if (p / "lib" / "starframe").is_dir())
DEMO = SKILL / "examples" / "demo_camera_suite.py"
SCRIPTS = SKILL / "scripts"
REVIEW = ROOT / ".claude" / "skills" / "film-quality-production" / "scripts" / "review_pack.py"
ALL = ["dolly_in", "truck_alongside", "crane_ascent", "orbit_controlled", "closeup_reveal", "handoff", "cut_match"]
BLENDER = shutil.which("blender36") or os.path.expanduser("~/.local/bin/blender36")


def sh(cmd, log=None, timeout=7200):
    t = time.time()
    r = subprocess.run(["nice", "-n", "19", *map(str, cmd)], stdin=subprocess.DEVNULL, capture_output=True,
                       text=True, timeout=timeout, cwd=ROOT)
    if log:
        with open(log, "a") as fh:
            fh.write(f"$ {' '.join(map(str, cmd))}\n{r.stdout}\n{r.stderr}\n")
    return r.returncode, r.stdout + r.stderr, round(time.time() - t, 2)


def free_gb(p):
    return shutil.disk_usage(p).free / 1e9


def run_rig(rig, variant, out_root, render, stage, every):
    if stage not in ("blocking", "motion"):
        raise SystemExit("suite renders blocking or motion only")
    opts = ["--opt", f"rig={rig}"] + (["--opt", f"variant={variant}"] if variant else [])
    name = rig if not variant else f"{rig.split('_')[0]}_{variant}"
    if rig == "cut_match":
        name = f"cut_{variant or 'match'}"
    out = pathlib.Path(out_root) / name
    out.mkdir(parents=True, exist_ok=True)
    log = out / "suite.log"
    rec = {"rig": rig, "variant": variant, "name": name, "stage": stage, "render": render}
    if free_gb(out) < 5.0:
        rec["stopped"] = f"free disk {free_gb(out):.1f} GB < 5 GB"
        print("STOP", rec["stopped"])
        return rec
    code, txt, dt = sh([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", DEMO, "--",
                        "--out", out, "--render", render, "--stage", stage, "--every", every] + opts, log)
    rec["blender_exit"], rec["blender_seconds"] = code, dt
    if code:
        print(name, "BLENDER FAILED", txt[-1500:])
        return rec
    spec = json.loads((out / "suite_spec.json").read_text())
    man = json.loads((out / "manifest.json").read_text())
    rec["render_log"] = man.get("render")
    qc_files = []
    code, txt, _ = sh([sys.executable, SCRIPTS / "camera_qc.py", out / "track.json", "--out", out / "qc_camera"]
                      + spec["qc_args"], log)
    rec["camera_qc"] = txt.strip().splitlines()[-1] if txt.strip() else code
    qc_files.append(out / "qc_camera.json")
    if spec.get("qc_args_b"):
        code, txt, _ = sh([sys.executable, SCRIPTS / "camera_qc.py", out / "track.json", "--out", out / "qc_camera_B"]
                          + spec["qc_args_b"], log)
        rec["camera_qc_B"] = txt.strip().splitlines()[-1]
        qc_files.append(out / "qc_camera_B.json")
    if (out / "cutlist.json").exists():
        code, txt, _ = sh([sys.executable, SCRIPTS / "cut_qc.py", out / "cutlist.json", "--out", out / "qc_cuts"], log)
        rec["cut_qc"] = txt.strip().splitlines()[-1]
        qc_files.append(out / "qc_cuts.json")
    statics = []
    if "--static" in spec["qc_args"]:
        statics = spec["qc_args"][spec["qc_args"].index("--static") + 1:]
    cams = [None] + (["CamB"] if spec.get("qc_args_b") else [])
    for cam in cams:
        cam_args = ["--camera", "CamA"] if spec.get("qc_args_b") and cam is None else (["--camera", cam] if cam else [])
        suffix = "" if cam is None else "_B"
        sh([sys.executable, SCRIPTS / "camera_plot.py", out / "track.json", "--out", out / f"camera{suffix}"]
           + cam_args + (["--static"] + statics if statics else []), log)
    frames_dir = out / "frames"
    if render and frames_dir.is_dir() and any(frames_dir.glob("f*.png")):
        first = min(int(p.stem[1:]) for p in frames_dir.glob("f*.png"))
        src = str(frames_dir / "f%04d.png")
        if first != 1:
            rec["review_note"] = f"frames start at {first}; review pack built from a renumbered copy"
        code, txt, dt = sh([sys.executable, REVIEW, src, "--out", out / "review", "--fps", "24",
                            "--title", f"{name} {stage} 320x180" if stage == "blocking" else f"{name} {stage}",
                            "--intent", spec.get("intent", ""), "--qc"] + qc_files, log)
        rec["review_exit"], rec["review_seconds"] = code, dt
    (out / "suite_record.json").write_text(json.dumps(rec, indent=1, default=str))
    print(name, json.dumps({k: rec.get(k) for k in ("blender_exit", "camera_qc", "camera_qc_B", "cut_qc", "review_exit")}),
          flush=True)
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rigs", nargs="+", default=ALL)
    ap.add_argument("--render", type=int, default=0)
    ap.add_argument("--stage", default="blocking")
    ap.add_argument("--every", type=int, default=1)
    ap.add_argument("--variant", nargs="*", default=[], help="RIG=VARIANT, e.g. handoff=naive cut_match=crossed")
    a = ap.parse_args()
    var = dict(v.split("=", 1) for v in a.variant)
    for rig in a.rigs:
        run_rig(rig, var.get(rig), a.out, a.render, a.stage, a.every)


if __name__ == "__main__":
    main()
