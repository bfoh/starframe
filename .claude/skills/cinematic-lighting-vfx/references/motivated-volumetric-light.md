# Motivated volumetric light: the source is in frame, the haze thins at the subject

A beam is believed when the audience can see what makes it: a lamp in frame with a glowing lens drives
a spot light and a scattering volume confined to its cone. A beam that lands on a title veils the
title's edges unless the haze is thinner at the subject than at the source. That is the measured
trade-off this recipe documents. Status: **demonstrated at blocking (320×180, 48 frames) with a look-dev
still of frame 40, awaiting Director review.** Not production-ready.

> **Measured in this library** (measured, 20 Nov 2026; generic mark, `demo_practical_beam.py` defaults; QC frame 40 with masks rendered at frame 40).
>
> | Render | CLIP | HIGHLIGHTS | SEPARATION | GOLD-SAT | BEAM-CONTRAST ≥0.10 | GLOW-HALO ≤0.25 | EDGE ≥0.10 | LEGIBILITY ≥0.80 | s/frame |
> |---|---|---|---|---|---|---|---|---|---|
> | blocking 320×180, 4 spp (48 frames) | 0 | **0.0007 FAIL** | 0.186 | 0.459 | 0.158 | **0.264 FAIL** | 0.208 | 1.000 | 5.1 median (13.4 first) |
> | look-dev still 480×270, 48 spp | 0.0039 | 0.132 | 0.265 | 0.503 | 0.192 | 0.190 | 0.249 | 0.991 | 69.3 |
>
> - The look-dev still PASSES every check. At blocking, GLOW-HALO fails just over the limit and HIGHLIGHTS fails because bevel lines are sub-pixel at 320 px. Judge metal and halo at look-dev size.
> - Review pack (normal speed, every frame): `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/practical_beam/review/` (review.mp4, strips, motion.png, onion.png).
> - OBSERVED:
>   - The shaft runs above the mark into the backdrop (frames 1–12), tilts down and reaches the mark around frames 22–25, then holds from frame 30.
>   - The shaft's brightest part is a hot "slug" just upper-left of the ring, not an even shaft, and faint haze continues past the mark.
>   - The lamp reads as a bright dot; its dark housing is nearly invisible.
>   - No flash or white-out: mean luma 0.027 → 0.045 (motion.png).
>   - MEASURED: pan-speed jitter peaks at 1.49 % W/s in frames 18–28. Likely volume-noise flicker at 4 spp (INFERRED, not tested).
> - s/frame figures were taken at load 128–304 on 8 cores: contaminated, compare only within a run.

Scripts: `${CLAUDE_SKILL_DIR}/scripts/looks.py` → `practical_beam()`, `aim_pivot()`; uses
`lighting_rigs.cone_mesh` / `volume_material` (see projector-beam.md). Demo: `examples/demo_practical_beam.py`.

## Principle
- The visible source motivates the beam and the glow. The lens is the hottest pixel, and controlled bloom
  (threshold 1.0) glows the lens, not the title. That is how glow is motivated without a white-out.
- The volume is confined to a cone (projector-beam.md). It must reach the surface the beam lands on
  (`length`). A cone shorter than that showed a blunt end in mid-air (OBSERVED, smoke test v1).
- `falloff_end` / `falloff_dist` multiply the density by a smoothstep from 1 at the lens to
  `falloff_end` at `falloff_dist`: haze is thick at the source and thin at the subject.
- All parts hang off one pivot empty. Aim it (`aim_pivot`) or key its rotation to move the beam; the cone,
  spot, lens and housing follow.

## Measured trade-off (blocking 320×180, frame 37, light_qc on the mark; scratch probes 20 Nov 2026)
Measured BEFORE the vignette fix (see lessons), so all frames were dimmed ×0.82. Relative order only.
| Haze | BEAM-CONTRAST (≥ 0.10) | GLOW-HALO (≤ 0.25) | EDGE-CONTRAST (≥ 0.10) | OBSERVED |
|---|---|---|---|---|
| uniform 0.10 | 0.194 | **0.62 FAIL** | **0.056 FAIL** | mark veiled by milky haze |
| 0.12 → ×0.2 by 2.6 m | 0.121 | **0.33 FAIL** | 0.137 | |
| 0.20 → ×0.1 by 2.2 m | 0.169 | **0.29 FAIL** | 0.195 | |
| 0.20 → ×0 by 2.0 m | **0.029 FAIL** | 0.16 | 0.231 | shaft stops short of the mark (blob) |
| 0.25 → ×0.05 by 2.5 m (default) | 0.139 | 0.24 | 0.202 | shaft reaches the mark |

## Steps
```python
import looks as LK
beam = LK.practical_beam(apex, aim_point, angle_deg=12, energy=500, density=0.25, dust=0.6, lens_strength=25,
                         length=7.0, falloff_end=0.05, falloff_dist=2.5)
bl.bake(beam["pivot"], frames, lambda f: {"rot": (aim(f) - apex).to_track_quat("-Z", "Y")})   # move the beam
# drift: key beam["noise"].inputs["W"] (0.25 / s)
```
Camera side-on to the beam (a beam seen end-on has no length). Measure on a look-dev still of the frame
the story depends on (`--opt still=N`); metal checks need bevel lines wider than a pixel.

## Parameters (demonstrated)
| Parameter | Value | Note |
|---|---|---|
| angle_deg | 12 | 16° put the whole 1 m mark inside the haze |
| energy (spot) | 500 W | lamp-to-mark 2.84 m |
| density / dust | 0.25 / 0.6 | at the lens |
| falloff_end / falloff_dist | 0.05 / 2.5 m | subject at 2.84 m |
| length | 7.0 m | reaches the backdrop 2.6 m behind the mark |
| lens_strength | 25 (scene-linear) | the bloom source |
| housing_radius / housing_len | 0.11 / 0.32 m | |

## Common mistakes
- **Uniform haze around the subject.** It veils the edges (the table above).
- **A cone that ends in mid-air.** Set `length` to reach the surface.
- **A spot as the only light on metal.** It gives specks and glints, not form. Keep a bevel ring for the
  edges (here 120 W).
- **Using the beam as a white-out to hide a cut.** It is banned by the brief ("Avoid white-out, excessive
  bloom or overexposure", HOME MADE audit §6).
- **Clay override with volumes.** `set_stage` already disables it.

## How to test
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_practical_beam.py -- --out OUT --render 1 --stage blocking
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_practical_beam.py -- --out OUT_STILL --render 1 --stage lookdev --res 480x270 --samples 48 --opt still=40
python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py OUT_STILL/frames/f0040.png --mask OUT_STILL/mask_mark.png --beam-mask OUT_STILL/mask_beam.png --ref OUT_STILL/reference/f0040.png --out OUT_STILL/qc_light --gold --glow --studio
python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/review_pack.py 'OUT/frames/f%04d.png' --out OUT/review --fps 24
```

## Needs the Director
How much haze, beam colour, whether the lamp belongs in the frame, and the timing of the tilt. Judge the
shot at normal speed (review.mp4), not from stills.
