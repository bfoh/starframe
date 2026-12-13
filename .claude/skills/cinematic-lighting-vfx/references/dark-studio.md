# Dark studio: dark, not black, so edges stay separable

A dark studio is a dark gradient world, a backdrop with a soft pool of light behind the subject and
(optionally) a dark glossy floor. The surround stays dark but never crushes to code value 0. The subject's
dark edges therefore still separate from it, and the near-black does not band after 8-bit encoding.
Status: **demonstrated in the look-dev stills and the beam shot, awaiting Director review.**

> **Measured in this library** (measured, 20 Nov 2026; `light_qc --studio --glow`).
> - SURROUND-CRUSH is 0 on both mark stills, 0.086 on the title frame and 0.001 on the beam still (look-dev); 0.156 on the blocking beam frame 40.
> - LIGHT-SEPARATION 0.26–0.37 on the stills, 0.265 on the beam still.
> - Mark stills, non-subject pixels: mean luma 0.067. The frame corners (10×10 px) are at 0.001 and p5 is 0.000: the pool falloff plus the 0.18 vignette crush the far corners. The surround next to the subject is not crushed (SURROUND-CRUSH 0). Whether the corners should keep some level is the Director's call (raise `pool_radius_k` or lower `vignette.amount`).
> - Before reflection-only lights (v1 calibration) the backdrop measured mean luma 0.17 (grey).

Script: `${CLAUDE_SKILL_DIR}/scripts/looks.py` → `dark_studio()` (also inside `title_light_rig()`).

## Principle
- Metal shows what it reflects. A black world gives black faces, while a dim gradient world gives the
  faces something to show.
- Separation comes from a pool of light behind the subject: the silhouette reads against it, and the
  pool falls off toward the frame edges (an in-camera vignette).
- The pool here is an emissive spherical gradient on the backdrop material. It stands in for a background
  light: it is noise-free and cheap on this CPU, and it never changes when the key lights move. The
  backdrop's Principled Specular is 0, so it does not pick up glossy reflections of the strips.
- The measure of "not crushed" is SURROUND-CRUSH: the share of pixels 1.5–20 px outside the subject
  with luma < 0.02 (about 5/255) must be ≤ 0.50.

## When to use
Title frames, emblem lock-ups, product shots of gold. Beam shots use the same studio with a dimmer pool
(0.02) so the beam is the key.

## Steps
```python
import looks as LK
LK.dark_studio(target, camera_loc, subject_size, floor_z=0.0)     # or floor_z=None (no floor)
```
For a wide frame (lens < 40 mm) pass `fov_deg` at least the camera's horizontal FOV. The v1 beam shot at
32 mm (58°) used the default 40° and the backdrop ended inside the frame (OBSERVED: the lighter world
showed at the left).

## Parameters (demonstrated)
| Parameter | Value | Note |
|---|---|---|
| horizon / zenith (world, linear) | (0.012, 0.011, 0.010) / (0.003, 0.003, 0.004) | what the faces reflect |
| backdrop_k | 2.5 | backdrop 2.5 subject sizes behind the target |
| base | 0.03 | diffuse grey of the backdrop |
| pool_strength / pool_radius_k | 0.06 (stills), 0.02 (beam) / 1.4 | 2.2 lit the whole frame grey |
| pool_offset | (0, 0) | pool centre, subject sizes (screen right, up) |
| floor_z / floor_base / floor_roughness | 0.0 for a mark close-up, None for a wide word-mark / 0.02 / 0.3 | |
| fov_deg | 40 (stills), 64 (32 mm beam shot) | sizes the backdrop |

## Common mistakes
- **Lights that also light the backdrop.** Make strips and cards reflection-only, or the backdrop goes grey.
- **A glossy floor in a wide title frame.** It read as a grey band across the bottom third (OBSERVED, smoke
  test 20 Nov). The wide lock-up uses no floor.
- **A pool larger than the frame.** It flattens separation.
- **Pure black (world 0, no pool).** SURROUND-CRUSH fails, and dark parts of the edge disappear.

## How to test
`light_qc.py FRAME --mask MASK --out OUT --studio` (SURROUND-CRUSH), with `--glow` for EDGE-CONTRAST and
LIGHT-SEPARATION.

## Needs the Director
How dark, the pool's colour and position, and whether a floor belongs in the frame.
