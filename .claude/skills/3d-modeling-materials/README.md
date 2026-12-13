# 3d-modeling-materials

Clean, measurable geometry for idents: metal emblems from outlines, logo-ready solids, procedural woodwork, and a mesh-integrity checker that must pass before look-dev.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/emblem_builder.py` | solid (extrude + mesh bevel + weighted normals), emblem (base + tiers that keep holes, mirrored back tiers), area-centroid scaling |
| `scripts/mesh_integrity.py` | manifold, doubles, loose geometry, degenerate faces, normals/volume sign, self-intersection, hard-edge share (bevel highlight) |
| `scripts/woodwork.py` | wood material with per-board tone, bevelled boards, plank walls, frame-and-panel doors, plumb-cut rafters on a ridge |
| `examples/` | demo_metal_emblem, demo_bevel_topology (positive control: broken meshes must fail), demo_woodwork |
| `references/` | metal-emblem-modeling, mesh-integrity, procedural-woodwork, blender-version-notes (3.6 vs 4.x) |
| `tests/` | blender_test_geometry: injected defects caught, ring tiers keep holes, back tiers exist, rafters flush on the ridge |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/3d-modeling-materials/` and are listed in `docs/DEMO_INDEX.md`.

## Run the tests
```
python3 tools/run_tests.py --skill 3d-modeling-materials        # from the STARFRAME root; writes docs/TEST_RESULTS.md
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

- Tiers scale about the area centroid, which is not an inset: on strongly concave outlines a tier can cross the base edge.
- Wood tone, wear and species are untested against real timber references; the variation amounts are practice values.
- mesh_integrity checks each object alone: joints between objects need their own test (as the rafter test does).

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
