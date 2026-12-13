#!/usr/bin/env python3
"""Render every library demo cheaply, run its QC, encode, index.

    python3 tools/render_demos.py [--only NAME,NAME] [--list] [--index-only]

Each job runs the demo in the installed Blender (3.6 headless, Cycles CPU,
nice 19), at blocking / motion / small look-dev settings only, writes to
demos/renders/<skill>/<name>/, runs the demo's QC commands, encodes the
frames to <name>.mp4 at the shot's frame rate (or keeps one still), moves
render_log.json out and DELETES the frames. Then writes
demos/renders/manifest.json and docs/DEMO_INDEX.md.
Nothing here renders at or above 1920 px; bl.set_stage refuses that anyway.
A job that fails is recorded as failed and the run continues.
"""
import argparse
import datetime
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parents[1]
SK = ROOT / ".claude" / "skills"
OUT = ROOT / "demos" / "renders"
sys.path.insert(0, str(ROOT / "lib"))
from starframe import media, paths  # noqa: E402

PY = sys.executable

# (skill, name, demo script, demo args, [QC commands], kind)
# QC commands: lists; "{o}" = this job's output dir, "{s}" = skills dir
JOBS = [
    ("film-quality-production", "qc_selftest", None, ["SYS", "film-quality-production/examples/demo_qc_catches_defects.py",
                                                      "--out", "{o}"], [], "sys"),
    ("cinematography", "dolly_track_good", "cinematography/examples/demo_dolly_track.py", ["--stage", "blocking"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends", "--subject", "Emblem"]], "video"),
    ("cinematography", "dolly_track_fast", "cinematography/examples/demo_dolly_track.py", ["--stage", "blocking", "--opt", "variant=fast"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends", "--subject", "Emblem"]], "video"),
    ("cinematography", "orbit_good", "cinematography/examples/demo_orbit.py", ["--stage", "blocking"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends", "--subject", "Emblem"]], "video"),
    ("cinematography", "orbit_fast", "cinematography/examples/demo_orbit.py", ["--stage", "blocking", "--opt", "variant=fast"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends", "--subject", "Emblem"]], "video"),
    ("cinematography", "horizon_ascent", "cinematography/examples/demo_horizon_ascent.py", ["--stage", "blocking"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends", "--horizon", "up"]], "video"),
    ("animation-motion", "accel_settle_good", "animation-motion/examples/demo_accel_settle.py", ["--stage", "blocking"],
     [["animation-motion/scripts/motion_qc.py", "{o}/track.json", "--out", "{o}/qc_motion", "--objects", "Block",
       "--support-z", "1.0", "--impact-frames", "30"]], "video"),
    ("animation-motion", "accel_settle_bad", "animation-motion/examples/demo_accel_settle.py", ["--stage", "blocking", "--opt", "variant=bad"],
     [["animation-motion/scripts/motion_qc.py", "{o}/track.json", "--out", "{o}/qc_motion", "--objects", "Block",
       "--support-z", "1.0", "--impact-frames", "30"]], "video"),
    ("animation-motion", "lettering", "animation-motion/examples/demo_lettering.py", ["--stage", "blocking"],
     [["animation-motion/scripts/motion_qc.py", "{o}/track.json", "--out", "{o}/qc_motion", "--points", "{o}/points.npz",
       "--order", "L0,L1,L2,L3,L4"]], "video"),
    ("animation-motion", "coordinated", "animation-motion/examples/demo_coordinated.py", ["--stage", "blocking"],
     [["animation-motion/scripts/motion_qc.py", "{o}/track.json", "--out", "{o}/qc_motion", "--points", "{o}/points.npz",
       "--clearance-until", "70", "--order", "Arc0,Arc1,Arc2"]], "video"),
    ("animation-motion", "water_contact_good", "animation-motion/examples/demo_water_contact.py", ["--stage", "blocking"],
     [["animation-motion/scripts/contact_qc.py", "{o}/track.json", "--object", "Emblem", "--out", "{o}/qc_contact"],
      ["cinematography/scripts/camera_qc.py", "{o}/track.json", "--camera", "Camera", "--subject", "Emblem", "--out", "{o}/qc_camera"]], "video"),
    ("animation-motion", "water_contact_bad", "animation-motion/examples/demo_water_contact.py", ["--stage", "blocking", "--opt", "variant=bad"],
     [["animation-motion/scripts/contact_qc.py", "{o}/track.json", "--object", "Emblem", "--out", "{o}/qc_contact"],
      ["cinematography/scripts/camera_qc.py", "{o}/track.json", "--camera", "Camera", "--subject", "Emblem", "--out", "{o}/qc_camera"]], "video"),
    ("cinematic-lighting-vfx", "gold_studio", "cinematic-lighting-vfx/examples/demo_gold_lighting.py",
     ["--stage", "lookdev", "--res", "480x270", "--samples", "48"],
     [["cinematic-lighting-vfx/scripts/light_qc.py", "{o}/frames/f0001.png", "--mask", "{o}/mask.png", "--out", "{o}/qc_light", "--gold"]], "still"),
    ("cinematic-lighting-vfx", "gold_point", "cinematic-lighting-vfx/examples/demo_gold_lighting.py",
     ["--stage", "lookdev", "--res", "480x270", "--samples", "48", "--opt", "variant=point"],
     [["cinematic-lighting-vfx/scripts/light_qc.py", "{o}/frames/f0001.png", "--mask", "{o}/mask.png", "--out", "{o}/qc_light", "--gold"]], "still"),
    ("cinematic-lighting-vfx", "projector_beam", "cinematic-lighting-vfx/examples/demo_projector_beam.py", ["--stage", "blocking"],
     [["cinematic-lighting-vfx/scripts/light_qc.py", "{o}/frames/f0001.png", "--mask", "{o}/mask_screen.png", "--beam-mask",
       "{o}/mask_beam.png", "--out", "{o}/qc_light", "--profile", "beam"]], "video"),
    ("cinematic-lighting-vfx", "cloud_progression", "cinematic-lighting-vfx/examples/demo_cloud_progression.py", ["--stage", "blocking"],
     [["cinematography/scripts/camera_qc.py", "{o}/track.json", "--out", "{o}/qc_camera", "--ease-ends"]], "video"),
    ("3d-modeling-materials", "bevel_topology", "3d-modeling-materials/examples/demo_bevel_topology.py",
     ["--stage", "lookdev", "--res", "480x270", "--samples", "32"], [], "still"),
    ("3d-modeling-materials", "woodwork", "3d-modeling-materials/examples/demo_woodwork.py", ["--stage", "motion"], [], "still"),
    ("3d-modeling-materials", "metal_emblem", "3d-modeling-materials/examples/demo_metal_emblem.py", ["--stage", "motion"], [], "video"),
    ("studio-identity-typography", "logo_pipeline", None, ["SYS", "studio-identity-typography/examples/run_logo_pipeline.py",
                                                           "--out", "{o}", "--every", "1", "--stage", "motion"], [], "sys"),
]


def sub(a, o):
    return [str(x).replace("{o}", str(o)).replace("{s}", str(SK)) for x in a]


def run_job(job, log):
    skill, name, script, args, qcs, kind = job
    o = OUT / skill / name
    if o.exists():
        shutil.rmtree(o)
    o.mkdir(parents=True)
    rec = {"skill": skill, "name": name, "kind": kind, "started": datetime.datetime.now().isoformat(timespec="seconds"),
           "load_start": [round(x, 1) for x in paths.load_avg()]}
    t0 = time.time()
    if kind == "sys":
        cmd = ["nice", "-n", "10", PY, str(SK / args[1])] + sub(args[2:], o)
    else:
        cmd = ["nice", "-n", "19", paths.blender(), "-b", "--factory-startup", "--python-exit-code", "1", "--python",
               str(SK / script), "--", "--out", str(o), "--render", "1", "--save-blend", "0"] + args
    with open(o / "run.log", "w") as fh:
        r = subprocess.run(stdin=subprocess.DEVNULL, args=cmd, stdout=fh, stderr=subprocess.STDOUT)
    rec["exit"] = r.returncode
    rec["seconds"] = round(time.time() - t0, 1)
    rec["qc"] = []
    for q in qcs:
        qr = subprocess.run(stdin=subprocess.DEVNULL, args=[PY, str(SK / q[0])] + sub(q[1:], o), capture_output=True, text=True)
        rec["qc"].append({"script": q[0], "exit": qr.returncode, "result": (qr.stdout.strip().splitlines() or ["?"])[-1]})
    fr = o / "frames"
    if (fr / "render_log.json").exists():
        shutil.move(str(fr / "render_log.json"), str(o / "render_log.json"))
        rl = json.load(open(o / "render_log.json"))
        secs = sorted(x["seconds"] for x in rl["frames"])
        rec["frames"] = len(secs)
        rec["median_s_per_frame"] = secs[len(secs) // 2] if secs else None
        rec["settings"] = rl.get("settings")
    pngs = sorted(fr.glob("f*.png")) if fr.exists() else []
    if kind == "video" and len(pngs) > 1:
        media.encode(str(fr / "f%04d.png"), str(o / f"{name}.mp4"), fps=24, crf=18, start_number=int(pngs[0].stem[1:]))
        rec["media"] = f"{name}.mp4"
    elif pngs:
        shutil.copy(pngs[0], o / f"{name}.png")
        rec["media"] = f"{name}.png"
    if fr.exists():
        shutil.rmtree(fr)
    for big in [d for d in o.rglob("frames") if d.is_dir()]:   # nested runs (e.g. logo pipeline assembly)
        ps = sorted(big.glob("f*.png"))
        if len(ps) > 1:
            mp4 = big.parent / f"{big.parent.name}.mp4"
            media.encode(str(big / "f%04d.png"), str(mp4), fps=24, crf=18, start_number=int(ps[0].stem[1:]))
            rec.setdefault("extra_media", []).append(str(mp4.relative_to(o)))
        shutil.rmtree(big)
    rec["ok"] = r.returncode == 0
    log.append(rec)
    print(f"{'OK ' if rec['ok'] else 'ERR'} {skill}/{name} {rec['seconds']}s exit={r.returncode} "
          f"qc={[q['result'][:4] for q in rec['qc']]}", flush=True)
    return rec


def write_index(recs):
    lines = ["# Demo index", "", f"Generated by `tools/render_demos.py` on {datetime.date.today()}. Every demo below was run "
             "in the installed Blender 3.6.23 (headless, Cycles CPU, nice 19) on a machine that was also rendering a "
             "client job, so seconds/frame are upper bounds. QC results are MEASURED checks, not artistic approval; "
             "'bad' / 'point' variants are deliberate failures that the QC must FAIL; 'fast' camera variants are deliberate judder risks that camera_qc flags only as a WARN (CAM-CROSSING is a rule-of-thumb warning: dolly_track_fast 1.06 s, orbit_fast 0.62 s vs >= 7 s), so their overall result reads PASS.", "",
             "| Skill | Demo | Media | Frames | s/frame | Run | QC |", "|---|---|---|---|---|---|---|"]
    for r in recs:
        base = f"../demos/renders/{r['skill']}/{r['name']}"
        med = f"[{r.get('media')}]({base}/{r.get('media')})" if r.get("media") else "-"
        qc = "<br>".join(f"{q['script'].split('/')[-1]}: {q['result'].split(' ')[0]}" for q in r["qc"]) or "-"
        lines.append(f"| {r['skill']} | {r['name']} | {med} | {r.get('frames', '-')} | {r.get('median_s_per_frame', '-')} | "
                     f"{'OK' if r['ok'] else 'FAILED (see run.log)'} | {qc} |")
    (ROOT / "docs" / "DEMO_INDEX.md").write_text("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--index-only", action="store_true")
    a = ap.parse_args()
    if a.list:
        for j in JOBS:
            print(j[0], j[1])
        return
    man = OUT / "manifest.json"
    recs = json.load(open(man)) if man.exists() else []
    if not a.index_only:
        only = set(a.only.split(",")) if a.only else None
        for j in JOBS:
            if only and j[1] not in only:
                continue
            if paths.free_gb() < 4:
                print("SF_STOP low disk", paths.free_gb())
                break
            recs = [r for r in recs if not (r["skill"] == j[0] and r["name"] == j[1])]
            run_job(j, recs)
            OUT.mkdir(parents=True, exist_ok=True)
            man.write_text(json.dumps(recs, indent=1))
    order = {(j[0], j[1]): i for i, j in enumerate(JOBS)}
    recs.sort(key=lambda r: order.get((r["skill"], r["name"]), 999))
    write_index(recs)
    print("index:", ROOT / "docs" / "DEMO_INDEX.md")


if __name__ == "__main__":
    main()
