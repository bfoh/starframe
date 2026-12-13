# animation-motion

Motion with weight and intent: timing curves, critically damped arrivals, coordinated groups, dimensional lettering that assembles into an exact lock-up, and water-contact choreography with measured contacts.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/motion_plan.py` | arrival, stagger (even / accelerando), coordinated group timing |
| `scripts/lettering.py` | text meshes with real depth and bevels, kerning checks |
| `scripts/water.py` | analytic water surface: swell, crater, travelling ring packet; onset half a frame before contact |
| `scripts/motion_qc.py` | final pose, clearance between parts, order, kicks, hover / sink |
| `scripts/contact_qc.py` | touch at planned frames (measured from the evaluated mesh), no penetration, ripple sync in time and place, momentum loss, rebound |
| `examples/` | demo_accel_settle (good/bad), demo_coordinated, demo_lettering, demo_water_contact (good / variant=bad) |
| `references/` | timing-and-spacing, contact-and-settle, water-contact-choreography (priority benchmark), dimensional-lettering (priority benchmark), coordinated-motion |
| `tests/` | test_motion: easing exactness, water onset timing, contact_qc verdicts on synthetic contacts (good, hover, late ripple, no momentum loss) |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/animation-motion/` and are listed in `docs/DEMO_INDEX.md`.

## Run the tests
```
python3 tools/run_tests.py --skill animation-motion        # from the STARFRAME root; writes docs/TEST_RESULTS.md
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

- motion_qc judges hover/penetration from bounding-box corners: tilted non-box shapes can show false penetration (contact_qc uses the exact lowest vertex).
- contact_qc is written for skims; strikes and glides need their own momentum/rebound rules.
- Clearance is measured on sampled vertices: the true gap can be slightly smaller.
- The water is an analytic height field: no breaking, sheets, spray or foam simulation. It is deformed per frame in a Python handler, which costs scene-sync time (STARBOY measured 21-24 % of frame time for the same approach).

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
