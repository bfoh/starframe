# film-quality-production

Evidence, review and gates: measured QC on any video, normal-speed review packs, render-cost measurement, stage gates that only the Director's own words open, and a lessons library. Extends COOK without modifying it.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/media_inspect.py` | decode, frame count, fps, size, pixel format, black / freeze / silence, EBU R128 loudness and true peak |
| `scripts/video_motion.py` | pixel-based pan speed (RED 7-second rule), kicks, jitter, cut detection (global, local and correlation cues, or `--cuts`), brightness jumps at cuts, pops |
| `scripts/review_pack.py` | review.mp4 with caption band, before/after compare.mp4, every-frame strips, onion skin, motion curves, CRITIC_BRIEF.md, DIRECTOR_REVIEW.md |
| `scripts/gate.py` | per-production gates.json: record QC and critic notes; approve only with the Director's verbatim quote; revoke; can-start |
| `scripts/render_bench.py` | render logs to s/frame, first-frame overhead, projections labelled ESTIMATE, load contamination, machine benchmark |
| `scripts/lessons.py` | add / search / index lessons with verified vs suspected causes |
| `examples/demo_qc_catches_defects.py` | positive control: a clip with injected black frames, freeze, audio dropout and pan kick; every tool must report each at the right time |
| `references/` | qc-methodology, normal-speed-review, media-delivery-checks, render-efficiency, cook-extension |
| `tests/` | test_film_qc (gates, lessons, render bench, cut detection; the ffmpeg self-test with --slow), blender_test_render_gates (full-resolution and final renders refused without approval) |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/film-quality-production/` and are listed in `docs/DEMO_INDEX.md`.

## Run the tests
```
python3 tools/run_tests.py --skill film-quality-production        # from the STARFRAME root; writes docs/TEST_RESULTS.md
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

- video_motion checks are WARN severity: they flag, they never gate. Read the values.
- Cuts whose background continues (a subject swap over the same sky) can still be missed; pass the edit list.
- Loudness rules cover EBU R128 only; other delivery specs must come from the Director in writing.
- No prices are known for render services or paid generation; render_bench projects time, not cost.

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
