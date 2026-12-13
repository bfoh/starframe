# cinematography

Camera moves for cinematic idents that read as directed, not as motion graphics: planned, eased and measured before anything renders.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/camera_rigs.py` | dolly_track, orbit, crane_ascent (horizon-to-cloud), smooth_follow (critically damped operator lag with pre-roll); every move is sampled per frame and baked with LINEAR keys |
| `scripts/shot_rigs.py` | rigs solved from the picture: dolly_in (end framing solved from the lens), truck_alongside (constant screen position of a moving subject), closeup_reveal (log-paced pull, focus distance and f-stop keyed per frame), chain / handoff (connected legs with continuous position, direction and speed) |
| `scripts/camera_qc.py` | measured checks on an exported track: acceleration/jerk kicks, frozen frames (CAM-STEP-JUMP), angular kicks, roll, crossing time (RED 7-second rule) for rotation and for parallax layers (`--static`), eased start/end, subject in the safe frame, horizon travel |
| `scripts/cut_qc.py` | connected-cut checks over a cut list: subject screen jump, screen direction, 180-degree side, camera velocity / rotation continuity, subject in frame per shot |
| `scripts/camera_plot.py` | camera-path plots: top and side views with aim lines, speed / rotation / framing / focus / layer-speed curves (Pillow, no matplotlib) |
| `scripts/neutral_set.py` | neutral test set: ground grid, generic monolith with a ring emblem, depth-marker rows, a runner block (no client material) |
| `examples/` | demo_dolly_track (good / variant=fast), demo_orbit (good / variant=fast), demo_horizon_ascent, demo_camera_suite (`--opt rig=...`: dolly_in, truck_alongside, crane_ascent, orbit_controlled, closeup_reveal, handoff [naive], cut_match [crossed]); run_camera_suite.py (build, render, QC, plots, review pack) |
| `references/` | camera-moves, dolly-in-to-framing, truck-alongside, closeup-reveal, handoff-and-connected-cuts, continuity-and-transitions, horizon-cloud-ascension (priority benchmark) |
| `tests/` | test_camera_qc (synthetic tracks with known defects), test_camera_qc_additions (parallax, frozen frame, angular-noise floor, plots), test_cut_qc (crossed line, position jump, speed kick, pan reversal), blender_test_camera_plan (bake/export exactness, follow-camera pre-roll), blender_test_shot_rigs (every rig lands its end framing; handoff join has no kick, the naive join is caught) |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the original demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/cinematography/` and are listed in `docs/DEMO_INDEX.md`.

The rig suite runs on its own: `python3 examples/run_camera_suite.py --out demos/renders/cinematography --render 1` (blocking, every frame, `nice -n 19`). Each rig folder holds frames/, track.json, qc_camera.md/.json, qc_cuts.md/.json (cuts), camera_path.png, camera_speed.png and review/ (review.mp4, strips/). Status of every rig: demonstrated, awaiting Director review.

## Run the tests
```
python3 tools/run_tests.py --skill cinematography [--out FILE.md]   # from the STARFRAME root; default writes docs/TEST_RESULTS.md
```

## Requirements
Blender 3.6.23 LTS headless (`blender36`, Cycles CPU), system Python 3 with numpy, Pillow,
scikit-image and SciPy, and ffmpeg at `~/.local/bin/ffmpeg` (built with drawtext). Shared code lives in
`STARFRAME/lib/starframe/` (bl.py, easing.py, motion.py, media.py, report.py, …); the scripts find it by
walking up from their own location, so the skill works only inside the STARFRAME workspace.

## Provenance and licensing
All scripts, demos and tests were written for STARFRAME in Nov 2026. References cite their sources
(URLs and versions in `STARFRAME/SOURCES.md`); nothing proprietary is copied. Demos use generic shapes and
a generic test logo: no client artwork, footage or project files are stored in this skill.

## Known limitations

- CAM-CROSSING measures rotation only and divides by the horizontal field of view, also for tilts (a tilt crosses frame HEIGHT sooner). PARALLAX-CROSSING covers translation for the layers you list with `--static`: it measures the layer's centre, not its edges.
- No limit on linear camera speed and no collision check against scenery.
- Matching thresholds across a cut (CUT-POS-JUMP 0.10 W, CUT-CAM-VEL 10 %, CUT-CAM-ROT 1 deg/s or 10 %) are practice notes, not sourced numbers. The 180-degree rule is standard film grammar, but its source (*Grammar of the Shot*) is not fetched in SOURCES.md.
- cut_qc has no jump-cut check (a small change of size and angle on the same subject).
- Framing solves use the subject's bounding box, not its silhouette.
- `dof_limits` uses thin-lens formulas with a practice CoC of 0.03 mm.
- `chain` blends legs over a window, so the camera does not pass through the exact join point (it rounds the corner). Legs must be designed to roughly meet.
- Blocking renders show WHERE focus falls, not bokeh quality.
- The neutral set is all grey: subject and background have little tonal separation, so it judges camera motion, not look.

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
