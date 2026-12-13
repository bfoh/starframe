---
name: cinematic-lighting-vfx
description: Light metal and build atmosphere for cinematic idents in Blender 3.6 Cycles CPU (headless) — brushed and polished gold, bevel-reflection strip rings, dark studio environments, gold/metal studio lighting with large soft sources and strip lights, motivated volumetric beams from a lamp in frame, visible projector beams (scattering medium confined to the light cone, drifting dust), volumetric cloud decks, water-surface look, controlled bloom and title compositing (Glare FOG_GLOW, vignette, grain, overlay as data), plus image QC for lighting (clipping, highlights, form range, separation, gold hue/saturation, beam contrast, glow halo, edge contrast, legibility vs no-bloom, surround crush). Use when metal looks flat, beige or plastic, when a light beam or god-rays are needed, when skies/clouds look like cards, when a transition is carried by light, or to measure a lit frame before look-dev renders.
when_to_use: Triggers include "make the gold read as gold", "brushed gold", "bevel highlights", "dark studio", "bloom", "glow", "title comp", "vignette", "film grain", "lighting looks flat", "projector beam", "light rays", "volumetric", "fog", "clouds", "sky", "sunset / golden hour", "water looks fake", "white-out", "light transition", and any STARBOY / HOME MADE / STARFRAME shot being lit.
argument-hint: "[subject or effect to light]"
metadata:
  library: STARFRAME
  blender: "3.6.23 LTS, Cycles CPU"
---

# Cinematic lighting and VFX

Metal shows what it reflects, so it is lit with shapes (soft boxes and
strips), not points. Atmosphere is real volume where the audience must
believe in depth (beams, cloud decks), always confined to where it is needed
because volumes are the slowest thing this CPU renders.

## Workflow
1. Decide what the light must do in story terms (reveal, carry a transition,
   model a form) and which frames it must do it on.
2. Gold titles in a dark studio: `scripts/looks.py` (recipes below)
   - `brushed_gold(name, roughness=0.25, anisotropy=0.75, brush_axis="X", edge_polish=True, ...)`,
     `polished_gold(name, roughness=0.12)`
   - `title_light_rig(target, camera_loc, subject_size, ring_power=120, card_strength=0.4, glint_power=10, floor_z=None)`
     = `dark_studio()` + `bevel_ring()` + `face_card()` + `face_glint()` (all reflection-only)
   - `practical_beam(apex, aim, angle_deg=12, energy=500, density=0.25, falloff_end=0.05, falloff_dist=2.5, length=7)`
     → dict(pivot, spot, cone, noise, lens, housing); move it by keying the pivot
   - finishing: `scripts/title_comp.py` `build_comp(params, preset="controlled", out_dir, reference=True,
     branches={"overglow": "overglow"}, raw_exr=True)` in `spec["after_stage"]`; `recomposite(exr, png, params)`
3. Other rigs: `scripts/lighting_rigs.py`:
   - `metal_studio(target, scale=1.0, warm, cool, power=1.0)` (softbox + two strips + top)
   - `projector_beam(apex, target, angle_deg=14, energy=900, color, density=0.08, dust=0.6)` → (spot, cone, noise)
   - `cloud_slab(name, center, size, density, coverage, scale, color, edge=0.08, taper=0.25)` → (obj, noise, coverage node);
     animate the coverage node's From Min/Max (keep Max = Min + edge) and the noise W
   - `volume_material(...)`, `render_mask(names, path, samples=16)` (alpha mask for QC)
   - World: `bl.world(color | horizon=, zenith=, strength)`
4. Measure one representative frame (with a mask of the subject):
   `python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py FRAME.png --mask MASK.png --out OUT/qc_light [--gold] [--beam-mask BEAM.png --profile beam] [--glow] [--ref NO_BLOOM.png] [--studio]`
   For anything that MOVES under the light (a turn, a sweep, a reveal), also check every frame:
   `python3 ${CLAUDE_SKILL_DIR}/scripts/sequence_light_qc.py OUT/frames --out OUT/qc_sequence_light --range A-B --hold-from H --mask OUT/final_mask_stage.png`
   (render masks carry the subject in ALPHA; never threshold them as RGB luminance — that gave a 15-px "reel").
   To animate a light or emitter, key through `looks.keyable_input(node)`: keyframes on a LINKED input are ignored.
   (SEQ-CLIP, SEQ-LEGIBLE, SEQ-SETTLE). A lock-up still that passes says nothing about the move:
   the HOME MADE emblem passed light_qc on its last frame while its turn clipped (v2, v3) or sat
   in near-black (v4).
   (`--ref` = the `reference/` branch of the same render: LEGIBILITY)
5. Measure cost (s/frame from `render_log.json`) at blocking before any longer
   run; volumes and multi-sample motion blur dominate cost on this machine.
6. Look-dev stills at `--stage lookdev --res 480x270 --samples 48`, then a
   short motion proof; review at normal speed (`review_pack.py`).

## Demos
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_lighting.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48 [--opt variant=point]
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_projector_beam.py -- --out OUT --render 1 --stage blocking
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_cloud_progression.py -- --out OUT --render 1 --stage blocking
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_gold_looks.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48 [--opt variant=polished]
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_title_bloom.py -- --out OUT --render 1 --stage lookdev --res 480x270 --samples 48
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_practical_beam.py -- --out OUT --render 1 --stage blocking [--opt still=40 with --stage lookdev]
```
Measured (480x270, 48 spp, loaded machine): studio rig highlights 0.356,
form range 0.62, separation 0.59, gold hue 46.7°, saturation 0.41 (~14 s/frame);
point rig highlights 0.024 = specks, FAIL as intended. Beam contrast 0.087
(PASS) at ~4 s/frame blocking. Cloud ascent through a 50 m deck: 2–5 s/frame
at blocking; underside → inside → broken tops reads as a continuous rise.

New setups (20 Nov 2026, generic mark/word-mark; demonstrated, awaiting
Director review, NOT production-ready; s/frame at load 128–304 on 8 cores):
| Demo (480×270, 48 spp unless noted) | Key values | Result |
|---|---|---|
| gold_brushed | HIGHLIGHTS 0.262, CLIP 0.0001, SAT 0.397, HALO 0.054, EDGE 0.307 | all PASS, 87 s |
| gold_polished | HIGHLIGHTS 0.124, CLIP 0.0092, SAT 0.484, HALO 0.075, EDGE 0.165 | all PASS, 68 s |
| title_bloom controlled | HALO 0.060, EDGE 0.426, LEGIBILITY 0.991, CLIP 0.0026 | all PASS, 54 s |
| title_bloom overglow (negative control) | HALO 0.265, LEGIBILITY 0.742, HIGHLIGHTS 0.400 | FAIL as intended |
| practical_beam still (frame 40) | BEAM 0.192, HALO 0.190, EDGE 0.249, HIGHLIGHTS 0.132 | all PASS, 69 s |
| practical_beam blocking 320×180 ×48 | BEAM 0.158; HALO 0.264, HIGHLIGHTS 0.0007 | 2 FAIL, 5.1 s |
Outputs and review pack: `demos/renders/cinematic-lighting-vfx/{gold_brushed,gold_polished,title_bloom,title_bloom_sweep,practical_beam,practical_beam_still}`.
Grain and the 2D overlay are tested on synthetic images only, not demonstrated.

## Checks (light_qc.py)
| ID | Rule | Why |
|---|---|---|
| LIGHT-CLIP | ≤ 2 % of subject pixels clipped | clipped metal loses its colour |
| LIGHT-HIGHLIGHTS (metal) | 3–40 % of subject in highlight | metal needs highlights, not blow-out |
| LIGHT-FORM-RANGE (metal) | p95−p5 luma ≥ 0.35 | tonal range models the form |
| LIGHT-SEPARATION | ≥ 0.12 subject vs surround | the subject must separate |
| GOLD-HUE / GOLD-SAT (`--gold`) | hue 25–60°, saturation ≥ 0.30 | gold, not beige or white |
| BEAM-CONTRAST (`--beam-mask`) | ≥ 0.10 beam vs neighbourhood (`--min-beam-contrast`) | a beam the audience must follow has to read (STARBOY's 0.07 was "not followable") |
| GLOW-HALO (`--glow`) | (luma 1.5–5 px out − luma 10–20 px out) / (inside − 10–20 px out) ≤ 0.25 | glow beside the edge lifts it by < ¼ of the edge step: no second outline |
| EDGE-CONTRAST (`--glow`) | median local luma step across the mask edge ≥ 0.10 | edges survive 8-bit encoding; local, so mixed edges don't cancel |
| LEGIBILITY (`--ref`) | edge gradient vs the same frame without bloom ≥ 0.80 | at most ⅕ of the edge spent on glow (veil vs the dark side) |
| SURROUND-CRUSH (`--studio`) | ≤ 50 % of pixels 1.5–20 px outside the mask below luma 0.02 | dark studio, not black |
Radii are px at 480 wide and scale with width. Threshold reasons and synthetic calibration: `light_qc.py` docstring, [controlled-bloom.md](references/controlled-bloom.md).

## Recipes
- [references/brushed-gold.md](references/brushed-gold.md): anisotropic gold with a defined tangent
- [references/polished-bevel-reflections.md](references/polished-bevel-reflections.md): strip ring, face card, glint
- [references/dark-studio.md](references/dark-studio.md): dark, not black
- [references/motivated-volumetric-light.md](references/motivated-volumetric-light.md): lamp in frame, haze thin at the subject
- [references/controlled-bloom.md](references/controlled-bloom.md): FOG_GLOW, LEGIBILITY vs no-bloom, negative control
- [references/title-compositing.md](references/title-compositing.md): chain as data, branches, recomposite
- [references/metal-and-gold-lighting.md](references/metal-and-gold-lighting.md)
- [references/projector-beam.md](references/projector-beam.md)
- [references/clouds-and-atmosphere.md](references/clouds-and-atmosphere.md): look for the **cloud ascension** benchmark
- [references/water-surface-look.md](references/water-surface-look.md): look for the **water contact** benchmark

## Rules and lessons
- Never use a global material override with volumes in the scene: it turns
  the beam into an opaque solid (`bl.set_stage` now disables clay override
  when any material has a Volume output).
- Clouds are volumes the camera can enter, not stacked cards; check the deck
  from below, inside and above (thin sparse density is invisible from below).
- A white-out is not a transition; carry transitions with motivated light
  and matching motion (HOME MADE audit).
- Cycles CPU only (Director, 13 Nov 2026). No EEVEE/Workbench unless the
  Director agrees (`SF_ALLOW_GPU_PREVIEW=1`).
- Blender 3.6 has no BLOOM glare type (4.2+): bloom = Glare FOG_GLOW. Glare
  `mix` > 0 dims the picture (measured); `title_comp` refuses it.
- `bl.set_stage` leaves the compositor alone and factory startup has
  `use_nodes` off: build the comp with `title_comp.build_comp` in
  `spec["after_stage"]`. `render_mask` bypasses the compositor.
- Generated float images (vignette, grain): pixels last, never change the
  colour space afterwards, pack as OpenEXR (lesson 2026-11-20: the vignette
  dimmed the whole frame).
- A beam that lands on a title veils it unless the haze thins at the
  subject (`falloff_end`); measure GLOW-HALO and EDGE-CONTRAST on the mark.
- Measure metal (highlights, bevel lines) at look-dev size: at 320 px the
  bevel lines are sub-pixel (LIGHT-HIGHLIGHTS 0 on the blocking beam frames).

## Needs the Director
Colour and mood, light motivation, how much atmosphere, the exact look of
gold. Scripts measure readability, never taste.
