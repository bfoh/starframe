# Brushed gold: anisotropy along a defined tangent, grooves and streaks

Brushed metal spreads its reflections ACROSS the grooves. In Cycles the highlight stretches ALONG the
Principled BSDF tangent, so the tangent must be set perpendicular to the grooves, in object space, so
the brushing travels with the object. Bevels and side walls stay polished (machined faces, diamond-cut
edges). Status: **demonstrated at look-dev (480×270, 48 spp), awaiting Director review.** Not production-ready.

> **Measured in this library** (measured, 20 Nov 2026; generic star-in-ring mark, `demo_gold_looks.py`, 480×270, 48 spp, look-dev, vignette 0.18, no bloom; `light_qc --gold --glow --studio`).
>
> | Variant | CLIP ≤0.02 | HIGHLIGHTS 0.03–0.40 | FORM ≥0.35 | SEPARATION ≥0.12 | GOLD-HUE 25–60° | GOLD-SAT ≥0.30 | GLOW-HALO ≤0.25 | EDGE ≥0.10 | CRUSH ≤0.50 | s/frame |
> |---|---|---|---|---|---|---|---|---|---|---|
> | brushed (defaults) | 0.0001 | 0.262 | 0.795 | 0.362 | 47.1 | 0.397 | 0.054 | 0.307 | 0 | 87.4 |
> | polished (roughness 0.12) | 0.0092 | 0.124 | 0.795 | 0.262 | 45.4 | 0.484 | 0.075 | 0.165 | 0 | 68.5 |
>
> - OBSERVED (3× crop): brushed shows horizontal streaks on the ring and faintly on the star face and a left-bright gradient. At 480 px the two variants differ only subtly. The star's outer bevel reads as a thin dark outline rather than a bright line. The lower-right edges stair-step.
> - OBSERVED on the word-mark (title_bloom): the brushed streaks read as dark mottling on "FRAME" at 480 px.
> - s/frame figures were taken at load 128–304 on 8 cores: contaminated, compare only within a run.
> - Output: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_brushed/`, `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_polished/`, side by side in `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/gold_brushed_vs_polished.png`.

Script: `${CLAUDE_SKILL_DIR}/scripts/looks.py` → `brushed_gold()`; demo `examples/demo_gold_looks.py`.

## Principle
- Cycles 3.6 Principled BSDF: *Anisotropic* "higher values give elongated highlights along the tangent
  direction"; *Tangent* sets that direction (Blender 3.6 manual, Principled BSDF, M10 in SOURCES).
  Anisotropy works with GGX and Multiscatter GGX in Cycles; Multiscatter keeps rough metal from darkening.
- Real brushing scatters light across the grooves (the groove cross-section tilts the micro-normals across
  them), so for grooves along local X the tangent is local Y. The tangent is a constant object-space
  vector run through *Vector Transform* (Object → World, Vector): no UVs needed, and it follows the object.
- The tangent gets 0.35 along the face-normal axis: side walls whose normal is the in-face tangent axis
  still receive a non-parallel tangent (a tangent parallel to the normal is degenerate).
- Grooves: Noise stretched along the brush axis (scale 1.5 along, `line_density` across) into *Bump*.
  Streaks: a second Noise (0.4 along, `streak_density` across) varies roughness ± `streak_amount`.
  At 480 px the grooves are sub-pixel and act as roughness; the streaks are what reads as "brushed".
- `edge_polish=True`: faces whose object-space normal is within ~15° of `face_normal_axis` are brushed
  (smoothstep of |N·axis| from 0.93 to 0.985); bevels and walls get `edge_roughness` and no anisotropy.

## When to use
Large flat faces of a title or emblem that should read as machined gold rather than a mirror. For
mirror-like faces use `polished_gold()` and give the faces something to reflect (`face_card`).

## Steps
```python
import looks as LK
gold = LK.brushed_gold("BrushedGold")          # defaults below
bl.assign(obj, gold)                            # obj: mesh or text built in its local XY plane, extruded along Z
LK.title_light_rig(target, camera_loc, subject_size)   # see polished-bevel-reflections.md
```
The subject's FRONT faces must face its local +Z (or set `face_normal_axis`): `emblem_builder` solids and
Blender text objects do.

## Parameters (defaults = the demonstrated values)
| Parameter | Default | Effect |
|---|---|---|
| roughness | 0.25 | 0.30 smeared the face-glint over the whole star (HIGHLIGHTS 0.46 > 0.40, calibration 20 Nov) |
| anisotropy | 0.75 | Cycles aspect = sqrt(1 − 0.9·a): 0.57 at 0.75 |
| brush_axis | "X" | grooves along local X (horizontal on an upright title) |
| line_density | 900 /m | groove frequency (sub-pixel at 480 px) |
| bump_strength | 0.05 | Bump Distance fixed at 0.0005 m |
| streak_density / streak_amount | 40 /m / 0.12 | visible streaks; ±12 % roughness |
| edge_polish / edge_roughness | True / 0.12 | polished bevels |
| distribution | MULTI_GGX | |
| tint | 1.0 | × measured gold base colour (bl.GOLD_LINEAR) |

## Common mistakes
- **A gradient running the same way as the tangent.** Anisotropy smears reflections along the tangent, so
  a top-bright card on horizontally brushed gold gave a flat face (observed 20 Nov). Put the gradient
  across the tangent (`face_card(bright_side="left")`).
- **A small hot source in front of a brushed face.** The streak covers the whole face (60 W glint →
  HIGHLIGHTS 0.64, CLIP 0.06). The demonstrated glint is 10 W·size².
- **Tangent from a radial Tangent node** on a flat title: it gives a circular (spun) look, not linear brushing.
- **Expecting grooves at preview size.** At 480 px only the streaks read. Judge brushing at look-dev or larger.

## How to test
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_looks.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48 --opt variant=brushed
python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --out OUT/qc_light --gold --glow --studio
```
`tests/blender_test_looks.py` checks the node graph (tangent source, bump, anisotropy, distribution).

## Needs the Director
Whether brushed or polished faces suit the brand; groove direction; how strong the streaks are; the gold
tint. GOLD-HUE/GOLD-SAT only rule out beige, white or green drift.
