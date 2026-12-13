# Final title compositing: one chain, parameters as data, regrade without re-rendering

The title frame's finishing chain lives in the Blender compositor, so it is part of the render, versioned
with the scene, and tunable as data. Bloom (controlled-bloom.md), an optional 2D overlay, a subtle
vignette and optional film grain. File Output branches write the reference and any variants from the
same render, and a raw linear EXR lets `recomposite()` regrade in under a second without Cycles.
Status: bloom + vignette **demonstrated on the title still and the beam shot**; grain and overlay
**tested on synthetic images only** (`blender_test_looks.py`), not yet demonstrated in a shot.

> **Measured in this library** (measured, 20 Nov 2026).
> - One look-dev render of the title wrote frames/, reference/, halo/, overglow/ and raw/ (53.5 s/frame, load 129–214 on 8 cores).
> - `recomposite()` of the raw EXR reproduced the reference and controlled branches within 1 code value (mean 0.003) without Cycles.
> - Vignette 0.18 on every demo frame; grain off.
> - `blender_test_looks.py`: vignette leaves the centre unchanged and darkens the corners, grain is visible and reproducible, and the overlay lands at the requested (x, y) within 5 %.

Script: `${CLAUDE_SKILL_DIR}/scripts/title_comp.py`. Demo: `examples/demo_title_bloom.py`.

## Principle
- The chain works in scene-linear, before the view transform: Render Layers → [overlay if before_bloom] →
  Glare FOG_GLOW → [overlay] → vignette (multiply) → grain (multiply) → Composite.
- `bl.set_stage` leaves `scene.use_nodes` and `render.use_compositing` alone, and `--factory-startup` has
  use_nodes False. `ensure_compositing()` switches both on (VERIFIED 3.6.23).
- Branches: File Output PNGs carry the same view transform as the Composite (byte-identical in the probe),
  so `reference/` and `overglow/` are comparable pixel for pixel with `frames/`.
- Vignette: a numpy mask at render size, 1 inside `start` × the half-diagonal, smoothstep to 0 at the
  corners. MixRGB multiply with Fac = `amount`, so corners get × (1 − amount).
- Grain: seeded N(0, 1) field (optionally smoothed over `size_px`) stored as 1 + g. MixRGB multiply with
  Fac = `amount` gives img × (1 + amount·g). A Translate node with wrap shifts it by a keyed per-frame offset
  (CONSTANT keys), so it is reproducible. The compositor's own NOISE texture differs on every render.
- Generated float images: write pixels last, never change their colour space afterwards, and pack them
  as OpenEXR. Changing the colour space regenerated the image to zeros and the "vignette" dimmed the
  whole frame (lesson 2026-11-20, VERIFIED).
- `recomposite(raw.exr, out.png, params)`: a temporary scene with an Image node and no Render Layers.
  Blender composites without rendering (0.09 s probe). Colour management is copied from the current scene.

## When to use
Every title and lock-up still or shot that is to be reviewed. Use `raw_exr=True` while the Director is
still choosing the grade.

## Steps
```python
import title_comp as TC
TC.build_comp(params="productions/NAME/comp.json", preset="controlled", out_dir=OUT, reference=True, raw_exr=True)
# regrade later (inside Blender, no render):
TC.recomposite(OUT + "/raw/raw0001.exr", OUT + "/regrade_t15.png", params={"bloom": {"threshold": 1.5}})
```
Overlay (a 2D credit or title card, RGBA PNG):
`params={"overlay": {"path": ".../title.png", "x": 0.5, "y": 0.2, "scale": 0.6, "opacity": 1.0, "gain": 1.0, "before_bloom": False}}`.
The image is fitted to the frame, scaled, and centred at (x, y) measured from the bottom-left.

## Parameters (defaults)
| Section | Keys (default) |
|---|---|
| bloom | type FOG_GLOW, threshold 1.0, mix −0.8, size 7, quality HIGH (+ iterations, fade, streaks, angle_offset, color_modulation) |
| vignette | amount 0.18, start 0.55 |
| grain | amount 0.0 (off), size_px 1.0, seed 7 (amount ≤ 0.2) |
| overlay | None; path, x 0.5, y 0.5, scale 1.0, opacity 1.0, gain 1.0, before_bloom False |
Unknown keys raise `ValueError`. Resolved parameters go to `OUT/comp_params.json` and `scene["sf_comp"]`.

## Common mistakes
- **Building the comp before `set_stage`.** The vignette/grain images are made at the wrong size. Call it in
  `spec["after_stage"]`.
- **QC on a grained frame against a reference without the same grain.** The reference branch shares the
  grain automatically. For QC keep grain off.
- **Masks rendered through the compositor.** `render_mask` now disables compositing while it renders.
- **A white overlay at gain 1.** It is linear 1.0, which displays at about 0.8 through Filmic. Raise
  `gain` rather than painting the PNG brighter.

## How to test
`tests/test_title_comp_params.py` (presets, validation, JSON, vignette/grain fields) and
`tests/blender_test_looks.py` (set_stage keeps the comp, vignette centre unchanged, corners darker,
grain visible and reproducible, overlay placement, render_mask bypass).

## Needs the Director
The grade itself: vignette strength, grain, overlay design and placement. Grain and overlay have not
been shown in a demo yet.
