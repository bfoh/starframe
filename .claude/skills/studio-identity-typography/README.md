# studio-identity-typography

The approved 2D logo as the single authority: trace it exactly, build it in 3D, and prove the ident's last frame reproduces it.

Claude Code loads this skill from `SKILL.md` (project skill of the STARFRAME workspace). This README is for people.

## Contents

| Path | What it does |
|---|---|
| `scripts/logo_reconstruct.py` | sub-pixel coverage-field tracing with holes, sha256 provenance, metres, SVG/overlay, round-trip fidelity report |
| `scripts/logo_to_3d.py` | build (one solid per glyph), frame_final (ortho / perspective lock-up camera), ray_align (back faces on the lock-up camera's view rays) |
| `scripts/silhouette_compare.py` | IoU, boundary distance, precision/recall and an overlay (red = missing, cyan = extra) against the logo |
| `scripts/letter_arrival.py`, `letter_qc.py` | premium 3D letter arrival (ray approach from the camera at each frame, seat path, light_up from black, curtain gate, accelerando, rule draw, camera settle) and its 15-check QC on the keyed values (supplement Skill 1) |
| `scripts/letter_emergence_px.py` | the same arrival measured in the PIXELS: per-letter emergence (box mean and bright part), visible growth when first half-seen, arrival flash. The keyed LA-EMERGE passed c1 v5 while the pixels popped |
| `scripts/emblem_reveal.py`, `view_qc.py` | per-part emblem solids, turntable to the exact lock-up, loop seam, orthographic face-class inspection and its QC (Skill 2) |
| `scripts/light_to_object.py`, `transform_qc.py` | projector beam → light form → area-uniform forming edge → gold, and its transformation QC incl. a subject-region flash check (Skill 4) |
| `scripts/brand_frame_ref.py`, `trace_ref.py` | brand-framed reference images from the approved raster or from the trace (any glyph subset, any size) |
| `examples/` | make_test_logo (generic STARFRAME test logo), demo_logo_final_frame (lens sweep), demo_wordmark_assembly, run_logo_pipeline (end to end); demo_letter_arrival, demo_emblem_reveal, demo_light_to_object (each with a negative-control variant; run on a production's trace, never stored here) |
| `references/` | logo-reconstruction, final-frame-lockup, wordmark-assembly (priority benchmark), brand-integrity, premium-letter-arrival, emblem-reveal, light-to-object |
| `tests/` | test_identity (round trip, holes, provenance, determinism, silhouette), test_benchmark_qc (letter/view/transform QC: good passes, each defect fails), blender_test_lockup_geometry (front faces exact, framing exact, ray alignment exact), blender_test_benchmark_rigs (rim-only bevel, exact letter lock, turntable end, inspection coverage and restored settings) |

## Run the demos

See `SKILL.md` for the commands. `python3 tools/render_demos.py --only <job>` renders the demos at blocking/motion stages with QC; results and MP4s land in `demos/renders/studio-identity-typography/` and are listed in `docs/DEMO_INDEX.md`.

## Run the tests
```
python3 tools/run_tests.py --skill studio-identity-typography        # from the STARFRAME root; writes docs/TEST_RESULTS.md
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

- The supplement techniques were benchmarked on HOME MADE only (`productions/bench_homemade`, 480x270 proofs). Not on STARBOY or KENYA ONE. Client logos are traced in their production folder and never copied here.
- mesh_integrity still fails on 7 of 26 HOME MADE glyphs (self-intersecting cap/bevel pairs at concave corners; hard vertical corners after the rim-only bevel). Cause of the remaining pairs not verified.
- Final masks must be compared at 1600x900: thin strokes fail at 960x540 with no geometry change.
- Ray alignment is exact for one camera and lens only; any lens change needs a re-run and a new silhouette check.
- Role detection (container / nested / letter) uses bounding boxes: swashes or underlines can be misread.
- JPEG logos can bias the trace through ringing; use the PNG/vector master.

## What still needs the Director

Every judgement of taste, feel and approval. Scripts measure; they never approve, and AI critic notes are evidence, not approval.
