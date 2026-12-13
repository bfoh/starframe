# Controlled bloom: glow only what is hotter than white, and prove the title stays legible

Bloom should come from the hottest things in frame: a practical lens, a specular line. It should never
come from the gold faces. In Blender 3.6 bloom is the compositor's Glare node set to FOG_GLOW (there is
no BLOOM type before 4.2). The proof is a measurement against the same frame without bloom:
LEGIBILITY ≥ 0.80 and GLOW-HALO ≤ 0.25. A deliberately over-glowed variant must fail.
Status: **demonstrated on a look-dev title frame with its negative control, awaiting Director review.**

> **Measured in this library** (measured, 20 Nov 2026; generic word-mark lock-up in brushed gold, `demo_title_bloom.py`, 480×270, 48 spp; ONE render with File Output branches; `light_qc --gold --glow --studio --ref reference/f0001.png`).
>
> | Branch | CLIP | HIGHLIGHTS | GOLD-SAT | GLOW-HALO ≤0.25 | EDGE ≥0.10 | LEGIBILITY ≥0.80 | Result |
> |---|---|---|---|---|---|---|---|
> | reference (bloom off) | 0.0018 | 0.150 | 0.471 | 0.050 | 0.428 | n/a | PASS |
> | **controlled** (t 1.0, +20 %, size 7) | 0.0026 | 0.150 | 0.471 | 0.060 | 0.426 | 0.991 | **PASS** |
> | halo (t 0.15, +100 %, size 9) | 0.0047 | 0.232 | 0.513 | 0.221 | 0.356 | 0.846 | PASS |
> | **overglow** negative control (t 0, +100 %, size 9) | 0.0047 | **0.400 FAIL** | 0.393 | **0.265 FAIL** | 0.312 | **0.742 FAIL** | **FAIL** |
>
> Dose sweep (`title_comp.recomposite` from the raw EXR, no Cycles; reproduces the render's branches within 1 code value, 5 for the strongest glow):
> | t 1.0, +50 %, size 8 | t 0.5, +100 %, size 8 | t 0, mix 0.5, size 9 | t 0, mix 0.8, size 9 |
> |---|---|---|---|
> | HALO 0.087 / LEG 0.963 | HALO 0.140 / LEG 0.914 | HALO 0.297 / LEG 0.665 | HALO 0.332 / LEG 0.585 |
> - OBSERVED:
>   - Controlled is nearly indistinguishable from the reference (only tiny highlights glow).
>   - Halo is a warm glow hugging the letters, still legible.
>   - Overglow is a haze lifting the backdrop around the lock-up, with hot, soft letters.
>   - The checks fail from the threshold-0 variants on, which is where the frames look over-glowed.
> - The first "overglow" preset (now `halo`) MEASURED PASS. It is kept as a comparison point (lesson 2026-11-20). The thresholds were not changed after seeing it.
> - Output: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/title_bloom/` (frames, reference, halo, overglow, raw, comp_params.json, compare_reference_controlled_halo_overglow.png); sweep in `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/title_bloom_sweep/`. 53.5 s/frame (s/frame figures were taken at load 128–304 on 8 cores).

Scripts: `${CLAUDE_SKILL_DIR}/scripts/title_comp.py` → `build_comp()`, `resolve()`, `PRESETS`,
`recomposite()`; `${CLAUDE_SKILL_DIR}/scripts/light_qc.py` (`--glow --ref`). Demo: `examples/demo_title_bloom.py`.

## Principle
VERIFIED in Blender 3.6.23 (probes 20 Nov 2026):
- Glare types: GHOSTS, STREAKS, FOG_GLOW, SIMPLE_STAR. `validate()` refuses "BLOOM" in 3.6.
- `threshold` is scene-linear and the bright pass subtracts it. At 1.0 only what exceeds diffuse white
  glows: specular lines and the lens, not the gold faces.
- `mix`: −1 gives the original only. −1 < mix ≤ 0 gives original + (1 + mix) × glare (additive). mix > 0
  gives (1 − mix) × original + glare, which dims the picture, so it is refused unless `allow_dimming`.
  Measured on an 8.0 dot over 0.1: mix 0 → centre 14.2, 8 px away 0.145; mix −0.5 → 11.1 / 0.122.
- `size` 6–9 is relative to the image (9 = whole frame), so the look holds from 480 to 1920 px.

Measurement (light_qc, display-referred luma, radii at 480 px scale with width):
- **GLOW-HALO** = (luma 1.5–5 px outside − luma 10–20 px outside) / (luma inside − luma 10–20 px outside)
  ≤ 0.25. The glow may lift the near surround by at most a quarter of the edge step, so the edge stays
  the dominant step. It catches local halos. A uniform veil scores 0 here.
- **EDGE-CONTRAST** = median over boundary pixels of |local luma 1–3 px inside − local luma 1–3 px
  outside| ≥ 0.10. It is local, so mixed edges don't cancel. 0.10 is about 25 code values, far above
  8-bit H.264 error and light grain.
- **LEGIBILITY** = mean Sobel gradient (σ 0.7 px) in the 1.5 px band either side of the edge, frame /
  reference ≥ 0.80. At most a fifth of the display edge gradient may be spent on glow. The loss is set by
  the veil relative to the DARK side of the edge. Synthetic calibration (gamma-2.2 stand-in, 0.9 vs 0.012
  edge): a veil of 0.8× the background keeps 0.93, 1.7× keeps 0.88, 4.2× keeps 0.77; a threshold-1.0
  +20 % bloom keeps 0.90; a threshold-0.15 full bloom keeps 0.45.
- All three are engineering budgets, not perceptual constants. Calibrate them with the Director on the
  HOME MADE benchmark.

## When to use
Title frames and lock-ups with a motivated hot source or hot specular lines. Use no bloom when nothing in
the frame is hotter than white.

## Steps
```python
import title_comp as TC
# in demo spec["after_stage"] (after bl.set_stage: the vignette/grain images use the render size)
TC.build_comp(preset="controlled", params={"bloom": {"threshold": 1.0}}, out_dir=OUT, reference=True,
              branches={"halo": "halo", "overglow": "overglow"}, raw_exr=True)
```
```
python3 light_qc.py OUT/frames/f0001.png --mask OUT/mask.png --ref OUT/reference/f0001.png --out OUT/qc_light --gold --glow --studio
python3 light_qc.py OUT/overglow/f0001.png --mask OUT/mask.png --ref OUT/reference/f0001.png --out OUT/qc_overglow --gold --glow --studio   # must FAIL
```
Masks must be rendered by `lighting_rigs.render_mask`, which bypasses the compositor (so no File Output
branch is overwritten and no grade touches the mask).

## Parameters
| Preset | type | threshold | mix (added glow) | size | quality |
|---|---|---|---|---|---|
| off | none | | | | |
| controlled (default) | FOG_GLOW | 1.0 | −0.8 (+20 %) | 7 | HIGH |
| halo (visible, measured within budget) | FOG_GLOW | 0.15 | 0.0 (+100 %) | 9 | HIGH |
| overglow (negative control, must FAIL) | FOG_GLOW | 0.0 | 0.0 (+100 %) | 9 | HIGH |
Override any key as data: `params={"bloom": {...}}` or a JSON file path.

## Common mistakes
- **A threshold below the faces' level.** The whole title glows (halo and overglow presets).
- **A negative control nobody looked at.** The first overglow preset measured PASS and was legible by eye.
- **mix > 0.** It dims the original (measured).
- **Judging bloom on a single number.** Look at the frame and its reference side by side.
- **Bloom on a white-out transition.** It is banned by the brief.
- **Rendering twice to compare.** Use the reference branch: one render, identical noise.

## How to test
`tests/test_glow_qc.py` (synthetic known halo / veil / over-glow), `tests/blender_test_looks.py`
(ordering off < controlled < overglow beside a hot dot, recomposite without Cycles).

## Needs the Director
How much glow, its colour and size, and whether the lens glow is wanted at all. The thresholds above are
budgets to be calibrated with them.
