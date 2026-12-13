# Clouds and atmosphere: a volumetric deck, not stacked cards

A cloud the camera passes through must have volume. Build it as a Principled Volume in a box, with height-shaped density so the bases are soft and the tops are broken, animate its coverage and noise so it forms and drifts, and fly the camera through it.
STARBOY's sky was ten flat planes: it read as fog, a fade and a cream void. HOME MADE v2 had no atmosphere and read as outer space.
Volumes are expensive on this CPU. Measure s/frame at blocking before any longer run.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - **v1:** the deck was far from the camera and read as a painted backdrop.
> - **v2:** a symmetric vertical falloff clipped every cloud at one height, so from above the deck read as a flat fog floor.
> - **v3:** the threshold rises with height (`density = noise − 0.45·h`, with h from Generated Z). This gave broken, billowing tops. From below, however, the deck was a featureless veil at a coverage edge of 0.18.
> - **v4:** edge 0.08 and density 0.14. A re-probe is pending.
> - **Camera path:** the camera ascends **through** the deck, which spans z 95–145 m, rising from 30 m to 175 m.
> - **Cost:** blocking took 2–6 s/frame, under machine load.
> - **STARBOY audit:** the cloud was ten 800×800-unit quads with transparent bounces raised to 32. At 8 bounces, "a ray through all of them returned black". The B12 ascent measured mean Y 205.2 and saturation 7.4, the lowest of the film. Critic G measured p5–p95 luma ≈ 205–244, a spread of about 39 levels (`audit/STARBOY_AUDIT.md:183, 191, 267, 518`).

Scripts:
- `${CLAUDE_SKILL_DIR}/scripts/lighting_rigs.py` (`cloud_slab`).
- `cinematography/scripts/camera_rigs.py` (`crane_ascent`).
- Example: `${CLAUDE_SKILL_DIR}/examples/demo_cloud_progression.py`.

---

## 1. Volumetric deck vs cards

**Principle.**
- A camera moving through stacked transparent planes sees each plane as a full-frame wash, not as forms with depth (`audit/STARBOY_AUDIT.md:526`). Critic G: "The cloud has no volume, so there is nothing to break through" (`:521`).
- A bounded volume gives the camera parallax inside the cloud, along with soft entry and exit, self-shadowing and forward-scattered light (L10).
- Use a volume object rather than a World Volume. With a World Volume active, "the world surface shader and sun lights have no effect" (L6), and the deck needs the sun.

**When to use.** Ascents, descents and passes through weather, and any shot where clouds must have depth.
- Cards are acceptable only for distant, static sky that the camera never approaches (practice note, unsourced). Label them as fakes, as the HOME MADE audit asks of `glow_card` (`audit/HOMEMADE_AUDIT.md:580`).
- For a deep, mid-distance haze without volume cost, the Cycles Mist pass (L7: Start, Depth, Falloff) is a cheaper option for the compositor (practice note).

**Steps.**
```python
import lighting_rigs as LR
deck, noise, cov = LR.cloud_slab(center=(0, 600, 120), size=(4000, 2600, 50), density=0.14,
                                 coverage=0.42, scale=0.0025, edge=0.08)       # demo_cloud_progression.py:46-47
```
`cloud_slab(name="CloudDeck", center=(0, 0, 140), size=(3000, 3000, 40), density=0.03, coverage=0.5, scale=0.004, color=(1, 1, 1), edge=0.08)` returns `(object, noise_node, coverage_map_range)`.
- The box gets a Principled Volume with Anisotropy 0.3.
- The 4D Noise has Scale 1, Detail 5 and Roughness 0.55. It is fed Object coordinates through a Mapping with scale `(scale, scale, 3·scale)`, so features are about three times wider than they are tall (derived).
- The demo also sets up:
  - a world gradient, `bl.world(horizon=(0.52, 0.47, 0.42), zenith=(0.06, 0.15, 0.42))`;
  - a 6 km checker ground;
  - a 4.0 sun about 14° up, warm, with a 1° angle;
  - a camera with `clip_end=30000`.

**Common mistakes.**
- **Stacked cards.**
  - STARBOY: ten quads, with a material mixing emission, diffuse and translucent shading cut by noise (`audit/STARBOY_AUDIT.md:525`).
  - The production report called them "slices of 3D noise, not volumetric cloud" (`:183`).
  - The cards needed 32 transparent bounces (`:267`), which also cost time.
- **No atmosphere at all.** HOME MADE v2 returned black to camera rays, used camera-facing glow cards, and "the black starfield… read as outer space" (`audit/HOMEMADE_AUDIT.md:168-172`).
- **The deck far from the path** (v1 here): it reads as a backdrop. Put the deck across the camera path (§3).
- **Camera clipping.** A 4 km deck needs `clip_end` well beyond it; the demo uses 30,000 m (C7 Clip Start/End).

**References.**
- L6 World, https://docs.blender.org/manual/en/3.6/render/lights/world.html (3.6).
- L7 Cycles World Settings, https://docs.blender.org/manual/en/3.6/render/cycles/world_settings.html (3.6).
- L2 Principled Volume, https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/volume_principled.html (3.6).
- L10 Horizon Zero Dawn cloudscapes, https://www.guerrilla-games.com/read/the-real-time-volumetric-cloudscapes-of-horizon-zero-dawn (SIGGRAPH 2015, a real-time art reference).

**Needs Director approval.** Whether the deck reads as cloud and not as fog, snow, a backdrop or a featureless veil.

---

## 2. Height-shaped density

**Principle.** Real decks have soft bases and broken, rising tops. L10 shapes density with a height gradient per cloud type: stratus, stratocumulus and cumulus.
- Here the threshold rises with height inside the slab, so only the strongest noise survives near the top.
- The lowest 15 % of the slab fades in, which softens the bases.

**Steps.** The node chain in `cloud_slab` (`lighting_rigs.py:144-175`):
```
h       = Generated Z of the box (0 at the bottom, 1 at the top)
v       = noise + h·(−0.45)                     # Math MULTIPLY_ADD
cloud   = MapRange(v, From 1−coverage … 1−coverage+edge → 0 … density)   # node "Coverage"
base    = MapRange(h, From 0 … 0.15 → 0 … 1)
Density = cloud × base
```
- Generated Z follows the box, so changing the slab height rescales the profile automatically. The noise uses Object coordinates, so feature size is fixed in metres (derived).
- `edge` sets the softness of the cloud boundaries. At 0.18 the deck read from below as "a featureless veil"; at 0.08 it gives readable bases and gaps (`lighting_rigs.py:122-126`).

**Common mistakes.**
- **Multiplying by a symmetric falloff (v2).** Every cloud is clipped at the same height, which gives a flat fog floor from above.
- **A soft edge seen from below (v3).** It dissolves the bases into a veil. Critic G described STARBOY's cloud as "a featureless cream fog (5th–95th percentile luma ≈205–244). There is nothing to say 'cloud'" (`audit/STARBOY_AUDIT.md:518`).
- **Tuning density only on a downsampled frame.** Thin wisps vanish at 320×180, so confirm on a lookdev still (practice note, unsourced).

**How to test.**
- There is no light_qc check for clouds.
- Use the STARBOY proposed metric: a p5–p95 luma spread of at least 80 levels (8-bit) over the cloud passage, against about 39 now (`audit/STARBOY_AUDIT.md:536`). The audit also requires a dark-to-light cloud edge to cross the frame at least twice.
- No library script computes the spread, so do it per frame:
```
python3 -c "import sys,glob,numpy as np;from PIL import Image
for p in sorted(glob.glob(sys.argv[1])):
  a=np.asarray(Image.open(p).convert('RGB'),float);y=a@[0.2126,0.7152,0.0722]
  print(p, round(np.percentile(y,95)-np.percentile(y,5),1))" 'OUT/frames/f*.png'
```

**References.** L10 (height gradients, Beer's law, Henyey-Greenstein, "powder" effect), https://advances.realtimerendering.com/s2015/index.html.

**Needs Director approval.** Cloud type and character (cumulus versus stratus mood) and the light on the tops. These are look decisions.

---

## 3. Coverage and evolution, and the camera through the deck

**Principle.**
- Clouds that form and drift read as weather; a static texture reads as a backdrop.
- Animate two things: coverage (how much sky is cloud) and the noise W (how the shapes evolve).
- Height reads only when the camera passes the deck: underside, then inside, then the tops (`demo_cloud_progression.py:4-6`).

**Steps.** The demo's coverage, noise and camera keys (`demo_cloud_progression.py:55-65`):
```python
for f in frames:
    u = E.min_jerk((f - 1) / (END - 1))                       # coverage 0.42 -> 0.58
    cov.inputs["From Min"].default_value = 1.0 - (0.42 + 0.16 * u)
    cov.inputs["From Max"].default_value = 1.0 - (0.42 + 0.16 * u) + EDGE   # keep Max = Min + edge
    noise.inputs["W"].default_value = 0.6 * (f - 1) / 24       # 0.6 W units per second
    for s in (cov.inputs["From Min"], cov.inputs["From Max"], noise.inputs["W"]):
        s.keyframe_insert("default_value", frame=f)
R.crane_ascent(cam, frames, start=(0, -60, 30), end=(0, 160, 175), pitch_deg=(7.0, -7.0),
               rise=("min_jerk", 0.0, 1.0), tilt=("min_jerk", 0.25, 0.9))
```
`crane_ascent(cam, frames, start, end, pitch_deg=(0.0, 8.0), yaw_deg=0.0, rise=("min_jerk", 0.10, 1.00), tilt=("min_jerk", 0.0, 0.80), via=None, lens=None)` keeps the roll at 0 and starts the tilt before the rise.

**Common mistakes.**
- **Keying From Min alone.** The edge width then changes as coverage animates. Keep From Max = From Min + edge.
- **The camera climbing with the subject.** It gets no parallax against the cloud. STARBOY's follow camera had this problem (a hypothesis, `audit/STARBOY_AUDIT.md:531`). Critic F: "The cloud is a fade, not a passage. Nothing passes the lens or wraps the symbols." (`:516`).
- **A hidden join inside a white-out.** STARBOY's cloud-to-night cut sat inside a white-out, and the night arrived in four frames (luma 196 → 145 → 100 → 81 → 65) (`audit/STARBOY_AUDIT.md:520, 528`). Keep one continuous camera and light move.
- **Noise W moving too fast.** The cloud boils (practice note, unsourced). Judge the speed at normal speed.

**How to test.**
- **Parallax.** The STARBOY proposed test is a median background flow differing from the subject's flow by at least 4 px/frame for at least 24 frames (`audit/STARBOY_AUDIT.md:535`). No library script measures this differential flow yet. `video_motion.py` measures only the global pan.
- **Night arrival.** No adjacent-frame change in mean luma over 15 levels, and a ramp of at least 12 frames (`:538`). Catch jumps with `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/video_motion.py 'OUT/frames/f%04d.png' --seq-fps 24 --out OUT/qc_video`, which runs VID-CUT-LUMA (`--max-cut-luma-jump 0.15`) and VID-POPS.

**References.**
- C5 Crane shot, https://en.wikipedia.org/wiki/Crane_shot.
- C7 Cameras 3.6, https://docs.blender.org/manual/en/3.6/render/cameras.html.

**Needs Director approval.** The ascent at normal speed: whether it reads as "A clearly visible ascent from the ocean, through the clouds and beyond the horizon" (the Director's words, `audit/STARBOY_AUDIT.md:123`). Judge also the cloud motion speed and the passage itself.

---

## 4. Cost

**Principle.** Volume marching dominates render time. Control it with the stage presets and the slab size, and measure before you commit to a run.

**Steps.**
- **Run:** `blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_cloud_progression.py -- --out OUT --render 1 --stage blocking` (320×180, 4 spp, `volume_step_rate` 4.0).
  - `set_stage` keeps the real materials because the scene has volumes (`bl.py:499-504`).
  - The demo's `after_stage` raises `volume_bounces` to at least 1.
- **Step rate and Max Steps.** These are the global speed and detail controls (L1). Bounce limits are per type, including Volume (L3).
- **Measure:** `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/render_bench.py summarize OUT/frames/render_log.json --frames 48`. Projections to other resolutions are estimates: "volumes, BVH and compile time do not scale that way" (`render_bench.py` docstring).
- **Hero clouds.** A baked Mantaflow gas sim cached as OpenVDB (L8, L9) is the sculpted alternative. Its cost on this CPU is unmeasured.

**Common mistakes.**
- **Comparing timings across scenes and settings.** STARBOY's sliced-cloud shot B12 took 42.6 s/frame (r11) and 96.4 s/frame (r12) at 640×360 and 16 spp (`audit/STARBOY_AUDIT.md:415`). That is a different scene, resolution and sample count from the 2–6 s blocking figure here.
- **Trusting loaded timings.** All the timings here were taken under machine load, and `render_bench` flags them CONTAMINATED.
- **Rendering a long volumetric sequence at lookdev.** `STAGES` says "stills for materials / light; never a whole sequence" (`bl.py:415`).

**How to test.**
- Follow STARBOY's proposed volume-cost probe (`audit/STARBOY_AUDIT.md:537`): render three frames at 320×180 and 16 spp, and report s/frame against the alternative.
- Record the machine load (`render_log.json` → `load_start` and `load_end`).

**References.**
- L1 Volumes, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/volumes.html.
- L3 Light Paths, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html.
- L8 Fluid Domain, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/settings.html.
- L9 Fluid Cache, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/cache.html.
- All are Blender 3.6.

**Needs Director approval.** The render budget. The Director's own pack says this Mac "can previsualize, not economically final-render" (`audit/STARBOY_AUDIT.md:122`). Whether to final-render volumes here or elsewhere is the Director's decision.
