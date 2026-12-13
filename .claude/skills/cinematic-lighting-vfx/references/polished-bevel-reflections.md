# Polished bevel reflections: a ring of strips, a face card and one glint

A polished bevel shows a highlight line only where it mirrors something bright. A ring of strip lights
around the view axis gives every edge direction something to mirror. A gradient card behind the camera
gives the flat faces something to mirror. One glint placed by mirror geometry gives the faces a single
designed highlight. All are reflection-only, so the backdrop stays under separate control.
Status: **demonstrated at look-dev (480×270, 48 spp), awaiting Director review.** Not production-ready.

> **Measured in this library** (measured, 20 Nov 2026). The same rig (`title_light_rig` defaults) lights all three look-dev stills; full values are in brushed-gold.md and controlled-bloom.md.
> - Polished mark: CLIP 0.0092, HIGHLIGHTS 0.124, FORM 0.795, SEPARATION 0.262, GOLD-SAT 0.484, EDGE-CONTRAST 0.165.
> - Brushed word-mark title (reference, no bloom): CLIP 0.0018, HIGHLIGHTS 0.150, EDGE-CONTRAST 0.428, GOLD-SAT 0.471.
> - Calibration path (20 Nov, 480×270 at 16 spp unless noted):
>   - Ring 40 W, card 1.2 (240 px, first pass): no highlights ≥ 0.75; the backdrop went grey (luma 0.17) because card and strips lit it.
>   - Ring 200 W, glint 60 W: brushed HIGHLIGHTS 0.64, CLIP 0.06.
>   - Ring 120 W, card 0.4, glint 20 W: polished CLIP 0.0214.
>   - Ring 120 W, card 0.4, glint 10 W, brushed roughness 0.25: both PASS (the defaults).
> - OBSERVED: the outer bevels of the star read darker than the tier lines. With the camera front-on, the ring's in-plane strips light the bevels' 45° band, which is under a pixel wide at 480 px. Not yet judged in motion.

Scripts: `${CLAUDE_SKILL_DIR}/scripts/looks.py` → `bevel_ring()`, `face_card()`, `face_glint()`,
`title_light_rig()` (all three plus `dark_studio()`), `polished_gold()`. Demo: `examples/demo_gold_looks.py`.

## Principle
- A rounded bevel sweeps its normal from the face (0°) to the side wall (90°). A light at angle α from
  the view axis, in the direction the bevel faces, is mirrored by the part of the bevel tilted α/2.
  So a strip on a ring in the subject's plane (α = 90°) lights the middle of every bevel facing it.
- A ring of n strips, each tangent to the ring, covers every edge direction of a mark. `key_deg` and
  `key_bias` make one side brighter so the result is lighting, not a neon outline.
- A frontal flat face mirrors what is behind the camera. Without a card it shows the dark world and reads
  black. `face_card` is an emissive gradient plane behind the lens.
- `face_glint` solves the mirror equation: the light sits at `P + r·distance` where `r` reflects the
  camera ray through the chosen point `P` about the face normal. It appears exactly where it was asked for
  (checked in `blender_test_looks.py`).
- Reflection-only (`visible_camera=False`, `visible_diffuse=False`) is the CG equivalent of flagging a
  strip. It draws lines in the metal without lifting the backdrop. Calibration v1 without it measured a
  grey backdrop (mean luma 0.17, frame corners 0.065).

## When to use
Any gold or chrome title, emblem or letter seen roughly front-on. The ring catches every edge direction,
so it suits marks with many edge angles (stars, scripts, rings).

## Steps
```python
import looks as LK
rig = LK.title_light_rig(target, camera_loc, subject_size, floor_z=None)   # demonstrated defaults
# or piece by piece:
LK.bevel_ring(target, camera_loc, min(subject_size, 1.6), n=10, power=120, key_deg=120, key_bias=0.6, radius_k=1.3)
LK.face_card(target, camera_loc, subject_size, strength=0.4, bright_side="left", dark_at=0.25, bright_at=0.9)
LK.face_glint(target, camera_loc, min(subject_size, 1.6), at=(-0.22, 0.18), power=10)
```
`subject_size` is the subject's largest extent in metres. Powers are W × size², so reflected radiance
stays the same when the subject is scaled.

## Parameters (demonstrated)
| Function | Parameter | Value | Note |
|---|---|---|---|
| bevel_ring | n / radius_k / depth_k | 10 / 1.3 (1.6 for a wide word-mark) / 0 | ring in the subject plane |
| | power / key_deg / key_bias | 120 W / 120° (top-left) / 0.6 | 200 W: CLIP 0.06 on brushed |
| | strip_fill / width_k / spread | 0.55 / 0.05 / 120° | |
| face_card | strength / bright_side | 0.4 / left | 0.8–1.2: faces cream, HIGHLIGHTS > 0.40 |
| | dark_at / bright_at / behind_k | 0.25 / 0.9 / 1.5 | size 5 × 4 subject sizes |
| face_glint | at / power / size_k / distance_k | (−0.22, 0.18) / 10 W / 0.3 / 3.0 | 20 W clipped polished (0.0214) |
| polished_gold | roughness | 0.12 | Multiscatter GGX |

## Common mistakes
- **Point or tiny lights on metal.** These give specks (`point_lights()`, HIGHLIGHTS 0.024, see
  metal-and-gold-lighting.md).
- **A card that also lights the backdrop.** Keep `reflection_only=True`.
- **Strips so hot that they clip.** At 480 px a bevel is 2–3 px wide, so a clipped bevel line quickly
  exceeds 2 % of the subject.
- **Judging bevel lines at blocking size.** At 320 px the lines are sub-pixel and LIGHT-HIGHLIGHTS
  measured 0 on the beam shot. Measure metal at look-dev size.

## How to test
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_looks.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48 --opt variant=polished
python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --out OUT/qc_light --gold --glow --studio
```

## Needs the Director
Key side and strength, whether the faces should be graded or nearly black, and how bright the bevel
lines should be. Highlights must also be judged in motion: a turntable shows whether the lines travel
smoothly (not yet demonstrated with this rig).
