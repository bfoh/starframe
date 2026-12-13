# Horizon-to-cloud ascension (PRIORITY BENCHMARK)

An ascent reads as *rising*, not as a zoom or a fade, when four things hold: a stable horizon anchor that moves one way, depth layers that move at different speeds, a rise and a tilt that overlap but are not simultaneous, and a cloud deck the camera passes *through*.
STARBOY's B12 ascent failed on all four. The Director asked for "A clearly visible ascent from the ocean, through the clouds and beyond the horizon before the ring appears" and got a cream fog with a hidden join.
This recipe covers the camera and staging. For the cloud volume look, see [../../cinematic-lighting-vfx/references/clouds-and-atmosphere.md](../../cinematic-lighting-vfx/references/clouds-and-atmosphere.md).

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `camera_qc.py --ease-ends --horizon up`)
> - `demo_horizon_ascent.py`: 120 frames, 28 mm, crane (0,−20,1.7) → (0,120,240) via (0,10,40), pitch +1° → −9°, rise min_jerk 0.0–1.0, tilt min_jerk 0.30–0.85.
>   - Min crossing time 9.52 s (≥ 7 s); HORIZON-MONO PASS (the horizon only rises on screen); overall PASS.
>   - Prediction from the rig parameters: 10° tilt over 2.73 s × 1.875 (min-jerk peak) = 6.88°/s, so HFOV 65.5° gives 9.53 s (computed).
>   - Horizon height on screen goes from about 0.48 at the start to about 0.69 at the end, just inside the upper third (derived from the same projection as `motion.horizon_screen_y`).
> - Checks: HORIZON-MONO (per-frame reversal tolerance 0.0005 of frame height); HORIZON-VISIBLE (horizon in frame ≥ 60 % of frames, WARN); CAM-EASE-ENDS ≤ 2 % of peak; CAM-ROLL ≤ 0.5°; CAM-CROSSING ≥ 7 s (WARN); CAM-ACCEL-KICK, CAM-JERK-KICK and CAM-ANG-KICK empty.
> - Render stages: blocking 320×180 4 spp (clay is switched off automatically when volumes exist); motion 480×270 12 spp with blur; lookdev 960×540 96 spp; final 1920×1080 256 spp only with recorded Director approval.

## What failed before (STARBOY case b, `audit/STARBOY_AUDIT.md:492-539`)

| Observation | Evidence |
|---|---|
| Five flat gold cut-outs on a pale, featureless sky, parallel to the screen. No cloud form passes the lens or the symbols | `audit/evidence/starboy/b1_B12_ascent_640-682.jpg` |
| B12 mean Y 205.2 and saturation 7.4: the highest luma and lowest saturation in the film | `:191` |
| Cloud built from ten flat 800×800-unit quads. "The cloud is a fade, not a passage" (AI Critic F). Transparent bounces had to be raised to 32 or rays went black, which also costs render time | `:525-527`, `:516`, `:267` |
| The cloud-to-night change is a cut inside a white-out: "the hidden join is not hidden". Night luma "196→145→100→81→65 in four frames" | `:519-520`, `:528` |
| HYPOTHESIS: the follow camera climbs with the symbols, so there is almost no parallax between symbols and cloud | `:531` |
| No DOF and no motion blur, so nothing softens or streaks | `:530` |
| Night symbols underlit: "mean luma of symbol pixels ≈49–60" | `:532` |

The Director's words: "let the ascencion of the symbols into the sky be natural and cinematic. once they enter the clouds, let them emerge into a dark night sky with stars, here make sure the lighting and camera works is perfect" (`:132`). Only the Director's verdict at speed closes this benchmark.

## 1. Anchor: the horizon moves one way and stays in frame

- **Principle:** the horizon is what the audience reads during an ascent.
  - As the camera rises and pitches down, the horizon must climb on screen smoothly and never reverse. A reversal reads as hesitation.
  - It should stay visible for most of the shot.
- **When to use:** every ascent or descent that should read as height gained or lost.
- **Steps:**
  1. Pitch is positive upward. A rise that ends looking down at a cloud sea runs from about 0° to a negative pitch (demo +1° → −9°).
  2. End with the horizon in the upper third: about 0.69 in the demo. The settled frame is the composition the shot lands on.
  3. Keep roll at 0. `crane_ascent` builds its orientation from yaw and pitch only.
- **Scripts:** `camera_rigs.crane_ascent`; `motion.horizon_screen_y(track, cam_name=None, ground_z=0.0, distance=1e4)`. This projects a ground point 10 km ahead and returns None when the camera looks straight down or the point is behind it.
- **References:** SOURCES C5, Crane shot (Wikipedia), https://en.wikipedia.org/wiki/Crane_shot (n/a), "raised, lowered or swung"; the rising pull-back reveal.
- **Common mistakes:**
  - Tilting the horizon out of frame early (HORIZON-VISIBLE warns).
  - A late counter-tilt that brings the horizon back down (HORIZON-MONO fails).
- **How to test:** `camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --horizon up`. The horizon height curve is in `qc_camera_curves.png`.
- **Needs Director approval:** whether the end composition (horizon height, sky share) is right for what comes next.

## 2. Overlapping, not simultaneous: rise vs tilt timing

- **Principle:** rise and tilt get separate timing windows. Whichever starts first, the tilt finishes before the rise lands, so the picture settles on a composed horizon instead of stopping mid-gesture.
- **When to use:** always. Rise and tilt on the same curve read as one mechanical gesture.
- **Steps:**
  ```python
  R.crane_ascent(cam, frames, start=(0, -20, 1.7), end=(0, 120, 240), via=[(0, 10, 40)],
                 pitch_deg=(1.0, -9.0), rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.30, 0.85))
  ```
  - Signature: `crane_ascent(cam, frames, start, end, pitch_deg=(0.0, 8.0), yaw_deg=0.0, rise=("min_jerk", 0.10, 1.00), tilt=("min_jerk", 0.0, 0.80), via=None, lens=None)`.
  - The rig's **default** leads with the tilt ("the eye leads, the body follows").
  - The **demo** leads with the rise: it starts rising first, and the tilt down to the cloud sea starts at 30 % and ends at 85 %.
  - Choose one per shot and record why.
  - `via` bends the path into an arc: forward motion early, height late.
- **Speed budget:**
  - The crossing check only counts rotation, which here is only the tilt.
  - Allowed rate is HFOV/7: 9.35°/s at 28 mm (derived from C1).
  - The camera_qc check uses HFOV. For a tilt it is the frame *height* that crosses, and at 28 mm, 16:9, the demo's tilt crosses the height in 5.8 s (computed). Applying 7 s to the height is a practice note (unsourced).
  - If the Director finds the tilt quick, widen the window. Tilt 0.20–0.90 gives 5.40°/s, which crosses the height in 7.4 s (computed).
- **Scripts:** `camera_rigs.crane_ascent`; `easing.remap`, `min_jerk`, `ArcLengthPath`, `catmull_rom`.
- **References:**
  - SOURCES C1, RED "Panning Speed Best Practices", https://www.reddigitalcinema.com/red-101/camera-panning-speed (24 fps / 180°).
  - SOURCES A6 (slow in / slow out, timing), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
- **Common mistakes:**
  - Not checking speed in real units. STARBOY's B04 crane ran at about 41 m/s at plan scale (`audit/STARBOY_AUDIT.md:155`). camera_qc does not limit linear speed, so read `max_speed` in the report notes and convert it to real units.
  - A whip in the aim. B13 "whipped 4–6° a frame" (`:224`). CAM-ANG-KICK catches the kicks; CAM-CROSSING (WARN) catches the rate.
- **How to test:** CAM-EASE-ENDS-START and CAM-EASE-ENDS-END ≤ 0.02; CAM-ANG-KICK empty; CAM-CROSSING ≥ 7 s.
- **Needs Director approval:** whether the rise feels like flight (weight, intent) or like a lift.

## 3. Depth layers that separate as the camera climbs

- **Principle:** height is read from *differential* motion.
  - Near objects drop out of frame fast, far hills barely move, and the cloud deck approaches and then passes.
  - A rise past nothing but sky and one backdrop reads as a scale change.
- **When to use:** every ascent. Plan the layers before the move.
- **Steps (demo values):**
  1. A ground plane 4000 m wide.
  2. A near-to-mid layer: 70 trees, 4–9 m tall, at y 5–160 m.
  3. A far layer: seven hills at about 1800 m.
  4. A cloud deck between the start and end altitudes. The camera rises from 1.7 to 240 m through cards at 110–158 m.
  5. Lens 28 mm, so the layers separate. `clip_end` must cover the far layer: 20000 in the demo.
  6. If subjects ascend too, do **not** lock the camera to their climb. Give the camera a different vertical speed or path, or put the cloud between lens and subject, so layers pass *between* them. This addresses STARBOY hypothesis 6 (practice note).
- **Scripts:** `examples/demo_horizon_ascent.py` (cards: blocking stand-in); `../cinematic-lighting-vfx/examples/demo_cloud_progression.py` (volume deck).
- **References:**
  - SOURCES C3 (ASC: "the camera distance to subject is key to the perspective of the image"), https://theasc.com/blog/the-film-book/practical-optics-testing-different-sensor-sizes.
  - SOURCES L10 (Horizon Zero Dawn cloudscapes, height gradients per cloud type), https://www.guerrilla-games.com/read/the-real-time-volumetric-cloudscapes-of-horizon-zero-dawn.
- **Common mistakes:**
  - STARBOY staged the symbols parallel to the screen against a featureless sky (`audit/evidence/starboy/b1_B12_ascent_640-682.jpg`).
  - There, "nothing passes the lens" (AI Critic F, `audit/STARBOY_AUDIT.md:516`).
- **How to test:**
  - Plan: camera_qc as above.
  - Pixels, proposed by the audit but not scripted here (`audit/STARBOY_AUDIT.md:535`): dense optical flow over the ascent; background flow should differ from subject flow by ≥ 4 px/frame for ≥ 24 frames.
  - `video_motion.py` gives only global motion, so it cannot measure parallax on its own.
- **Needs Director approval:** whether the height gain is legible.

## 4. Passing through the cloud deck progressively

- **Principle:** the passage must be *through* forms.
  - Several thin layers (blocking), or a real volume with readable bases and gaps (lookdev), never one opaque card. A single card pops.
  - Coverage that grows and noise that evolves make clouds that form and drift, not a static texture.
- **When to use:** any sea → sky → night passage. This is the cinematic join that replaces a white-out cut.
- **Steps:**
  1. **Blocking:** the demo's five noise-alpha card layers at z 110/122/134/146/158, density 0.48 + 0.03·k.
     - `after_stage` restores real materials (no clay override) and sets `transparent_max_bounces = 12`.
     - Cards are a timing stand-in only.
  2. **Lookdev:** `LR.cloud_slab(name="CloudDeck", center=(0,0,140), size=(3000,3000,40), density=0.03, coverage=0.5, scale=0.004, color=(1,1,1), edge=0.08, taper=0.25)`.
     - Demo: deck z 95–145, camera 30 → 175 m, coverage 0.42 → 0.58 min-jerk timed, noise W drifting 0.6 per second, sun about 14° up, behind-left and warm.
     - The `cloud_slab` docstring records: edge 0.18 gave "a featureless veil from below", 0.08 "readable bases and gaps".
     - Shape, density and light are in [clouds-and-atmosphere.md](../../cinematic-lighting-vfx/references/clouds-and-atmosphere.md).
  3. Time the deck so the camera spends seconds inside it, not frames: underside, then inside, then broken tops.
  4. Keep the darkest-to-brightest cloud edges inside the frame's range. A flat cream field is the failure.
  5. The night after the cloud: ramp the light over many frames with no hidden cut. See `continuity-and-transitions.md` section 4.
- **Scripts:** `demo_horizon_ascent.py` (`cloud_card_material`); `cinematic-lighting-vfx/scripts/lighting_rigs.py` (`cloud_slab`); `bl.set_stage` (volume step rate 4 / 2 / 1 / 1 for blocking / motion / lookdev / final).
- **References:**
  - SOURCES L1, Cycles Volumes, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/volumes.html (3.6).
  - SOURCES L2, Principled Volume, https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/volume_principled.html (3.6).
  - SOURCES L3, Light Paths: transparent and volume bounces, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html (3.6).
  - SOURCES L10 (Beer's law, Henyey-Greenstein, "powder" edges).
- **Common mistakes:**
  - The STARBOY deck was ten 800×800 quads and read as "snow" or "fog".
  - "About six frames inside the cloud … close to flat cream" (`audit/STARBOY_AUDIT.md:522`).
  - Its transparent-bounce limit had to rise to 32 (`:267`).
  - The cloud demo is a 48-frame look test, not a timing reference. Its 14° tilt in 1.27 s gives about 3.2 s crossing (computed), which would warn.
- **How to test:**
  - Plan: camera_qc as above.
  - Pixels: `video_motion.py` on the motion render. VID-POPS must be empty, with no unintended cut inside the passage.
  - Proposed by the audit, not scripted (`audit/STARBOY_AUDIT.md:536-539`):
    - cloud luma spread, 5th–95th percentile, ≥ 80 levels;
    - night arrival with no adjacent-frame change > 15 levels and a ramp ≥ 12 frames;
    - gold symbol luma ≥ 110 and ≥ 4:1 against the sky.
- **Needs Director approval:** the cloud look (forms, density, light), judged at the lookdev stage on stills. Whether the passage reads, judged in motion with blur.

## 5. Budget the volume cost before committing

- **Principle:** volumes are the slowest thing Cycles does on this CPU. Measure seconds per frame before any long run.
- **Steps:**
  1. Run `--render 1 --stage blocking --every 8` (`--every` samples only every Nth frame).
  2. Read `frames/render_log.json`: `median_s_per_frame` and `load_start`. The machine may be shared, so record the load.
  3. Multiply by the frame count and stage.
- **Scripts:** `bl.render_frames` (per-frame timing, free-disk guard); `film-quality-production/scripts/render_bench.py`.
- **References:** SOURCES Q5 (sampling, adaptive threshold), https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/sampling.html. SOURCES Q6 (Persistent Data), https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/performance.html.
- **Common mistakes:** STARBOY B12 per-shot medians were 42.6 s (r11) and 96.4 s (r12) per frame at 640×360 / 16 spp, on proxy cards (`audit/STARBOY_AUDIT.md:390-437`). The audit's proposed volume probe is three frames at 320×180 / 16 spp (`:537`).
- **Needs Director approval:** any final-resolution render. `set_stage("final")` refuses without a recorded approval.

## Run it

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_horizon_ascent.py -- --out OUT          # plan only
python3 $D/scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --horizon up
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_horizon_ascent.py -- --out OUT --render 1 --stage motion
python3 $D/../film-quality-production/scripts/video_motion.py 'OUT/frames/f%04d.png' --out OUT/qc_video --seq-fps 24
```
- Note: `demo_horizon_ascent.py`'s docstring points to `references/recipe-horizon-ascent.md`. This file is that recipe.

## Benchmark checklist (all measured unless marked)

- [ ] HORIZON-MONO PASS (`--horizon up`), and HORIZON-VISIBLE ≥ 0.6.
- [ ] CAM-EASE-ENDS ≤ 2 %; no CAM-ACCEL, CAM-JERK or CAM-ANG kicks; CAM-ROLL ≤ 0.5°.
- [ ] CAM-CROSSING ≥ 7 s. The height-based reading for tilts is a practice note.
- [ ] Linear speed in real units reviewed (no automatic check).
- [ ] At least three depth layers. The camera does not climb in lockstep with ascending subjects.
- [ ] The deck is passed through: blocking cards, then a lookdev volume.
- [ ] No hidden cut or white-out inside the passage (`video_motion` cut list), and the night ramp has time.
- [ ] Director's verdict at normal speed, with blur and sound, recorded verbatim. AI critic scores never count as approval.
