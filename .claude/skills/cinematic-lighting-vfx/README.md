# cinematic-lighting-vfx

Lighting for metal and atmosphere that a camera can move through, measured on rendered frames.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/lighting_rigs.py` | metal_studio (soft box + strips + top), point_lights (the failure case), projector_beam (spot + confined volume + drifting dust), cloud_slab (volumetric deck with coverage/edge/taper), volume_material, render_mask (now bypasses the compositor) |
| `scripts/looks.py` | brushed_gold (anisotropic, defined tangent, grooves, streaks, polished edges), polished_gold, bevel_ring, face_card, face_glint, dark_studio, title_light_rig (all four lights), keyable_input (key a node input even when it is linked: face_card's Strength is), practical_beam (lamp in frame + spot + volume with density falloff, on a pivot), generic_lockup (generic test subject) |
| `scripts/title_comp.py` | controlled bloom (Glare FOG_GLOW), vignette, seeded grain, 2D overlay; parameters as data (presets off / controlled / overglow, JSON); reference and variant branches from one render; raw EXR + recomposite without re-rendering |
| `scripts/light_qc.py` | clipping, highlight share, form range, separation, gold hue and saturation, beam contrast; opt-in GLOW-HALO, EDGE-CONTRAST, LEGIBILITY (vs a no-bloom reference), SURROUND-CRUSH; profiles metal / beam; masks from alpha or black-and-white images |
| `scripts/sequence_light_qc.py` | every frame of a sequence: worst clipped share (SEQ-CLIP), dimmest p99.9 luma inside a range (SEQ-LEGIBLE: the subject is lit while it moves), light still changing in the hold (SEQ-SETTLE); with `--mask` the subject and halo-ring series and SEQ-MASK-AREA (masks are read from ALPHA, as light_qc does). Practice thresholds calibrated on the HOME MADE emblem v2-v4 |
| `examples/` | demo_gold_lighting (studio / variant=point), demo_projector_beam, demo_cloud_progression, demo_gold_looks (brushed / polished), demo_title_bloom (controlled + reference + overglow negative control), demo_practical_beam (blocking shot; `--opt still=40` look-dev still) |
| `references/` | brushed-gold, polished-bevel-reflections, dark-studio, motivated-volumetric-light, controlled-bloom, title-compositing, metal-and-gold-lighting, projector-beam, clouds-and-atmosphere (priority benchmark), water-surface-look |
| `tests/` | test_sequence_light_qc (lit turn passes; clipped frame, dark turn, moving light in the hold each fail their own check; alpha mask read as alpha; empty mask fails); test_light_qc (synthetic gold, desaturated gold, no highlights, faint vs strong beam); test_glow_qc (known halo, clean edges, uniform veil, controlled vs over-glow, grain, local edge contrast, crushed surround, radius scaling, backward compatibility); test_title_comp_params (presets, validation, JSON, vignette and grain fields); blender_test_looks (node graphs, rig geometry, comp survives set_stage, recomposite ordering, vignette, grain, overlay, render_mask bypass) |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/cinematic-lighting-vfx/` and are listed in `docs/DEMO_INDEX.md`.

## Run the tests
```
python3 tools/run_tests.py --skill cinematic-lighting-vfx        # from the STARFRAME root; writes docs/TEST_RESULTS.md
python3 tools/run_tests.py --skill cinematic-lighting-vfx --out /path/to/results.md   # without touching docs/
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

- Brushed/polished gold, bevel ring, dark studio, controlled bloom and the motivated beam are
  demonstrated on a generic subject only, at 480×270 (stills) and 320×180 (beam shot), and await
  Director review. None is production-ready. Results are in `demos/renders/cinematic-lighting-vfx/`
  (`gold_brushed`, `gold_polished`, `title_bloom`, `practical_beam`, `practical_beam_still`).
- Grain and the 2D overlay are tested on synthetic images only (`blender_test_looks.py`), not demonstrated in a shot.
- GLOW-HALO, EDGE-CONTRAST, LEGIBILITY and SURROUND-CRUSH thresholds are engineering budgets with
  synthetic calibration, not perceptual constants; they need calibrating with the Director.
- Brushing grooves are sub-pixel at 480 px; only the roughness streaks read at preview size.
- The beam shot's haze settings trade beam visibility against veiling the subject (GLOW-HALO has little headroom).
- The bevel ring has not been shown in motion (turntable); highlight travel is unjudged.

- Beam contrast 0.109 passes the 0.10 floor with little headroom.
- The gold studio rig's clipping (0.0219 at 220 W strips) is being re-measured at 180 W in the demo run.
- Clouds are procedural noise volumes, not simulated (no Mantaflow/VDB); their cost and look were measured only at blocking resolution.
- AgX look names for Blender 4.x are unverified; set_stage now warns instead of failing silently.

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
