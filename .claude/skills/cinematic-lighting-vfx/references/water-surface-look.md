# Water surface look for contact shots: material, environment, spray, stage by stage

Open water is mostly a mirror, so its colour and shape come from what it reflects. Design the sky and environment first, then the surface material.
Contact (touch, wake, spray, wetness) must read in motion with blur. Glass droplets that are sub-pixel or unblurred read as marbles. A height field cannot fold or throw sheets of water.
Judge timing at blocking, motion at the motion stage, and the look only in lookdev stills.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - **No water look has been measured in this library yet.** There is no light_qc, saturation or s/frame result for water.
> - `animation-motion/examples/demo_water_contact.py` is the contact benchmark (contact choreography, measured by `contact_qc.py`). It was written in parallel with this note, so its results are not quoted here.
>
> **STARBOY audit numbers** (VERIFIED in the audit):
> - **Sea grid:** 361×435 vertices at about 0.05 units, which is about 0.5 m at 1 unit = 10 m. 157,035 vertices were rebuilt every frame. Scene sync took 21–24 % of frame time (`audit/STARBOY_AUDIT.md:237, 262, 265`).
> - **Sea pictures, B08–B11:** mean Y 180–198 and saturation 10.3–12.3, against the forest's 17–20. It "reads like wet sand" (`:190, :444, :458`).
> - **Droplets:** glass spheres with transmission 1.0, roughness 0.03 and IOR 1.33, at radius 0.0007–0.0024 units on a sculpture about 20 px wide. That made them sub-pixel (`:476-477`).
> - **Render time:** B08, B10 and B11 took 98.7, 84.5 and 76.3 s/frame (r12, 640×360, 16 spp) (`:416`).

Scripts:
- `lib/starframe/bl.py`: `principled`, `world`, `set_stage`, `STAGES`.
- `${CLAUDE_SKILL_DIR}/scripts/light_qc.py`.
- `${CLAUDE_SKILL_DIR}/../animation-motion/examples/demo_water_contact.py`, with `animation-motion/scripts/water.py` (the analytic surface) and `contact_qc.py`.

---

## 1. Reflections need an environment

**Principle.** A low-roughness water surface shows the sky and whatever else its wave faces point at.
- **STARBOY's sea:** its material was "almost a black mirror": base (0.004, 0.012, 0.020), roughness 0.045. It therefore showed the pale, unsaturated sky and read as cream (HYPOTHESIS, `audit/STARBOY_AUDIT.md:481`). The measured saturation of 10–12 fits that.
- **The brown blobs and the "matte, like sand" bulge:** these are probably wave faces tilted toward the camera that reflect the dark lower environment or terrain (HYPOTHESIS, `:482`).
- **The rule:** what the water reflects decides its colour.

**When to use.** Before any water material work, and whenever the sky or set changes.

**Steps.**
1. Build the sky the water should reflect. `bl.world(color=..., strength=1.0, horizon=(r,g,b), zenith=(r,g,b))` makes a horizon-to-zenith gradient from view height. Below the horizon it stays at the horizon colour (derived from `bl.py:290-300`).
   - The target palette for STARBOY's sea was "steel-navy, restrained deep cyan" (Director's visual bible, quoted at `audit/STARBOY_AUDIT.md:486`). A reflective sea can only show such a colour if the reflected sky, or the water's own body colour, contains it.
2. Account for everything else a wave face can see: terrain, a ground plane, the subject itself, the camera-side horizon. Each will appear on the water.
3. Place the sun for glints. `demo_water_contact.py` puts a low warm sun "behind the action: glints on ripples" (its code comment). The sun's direction matters more than its strength (practice note, unsourced).

**Common mistakes.**
- **A pale sky over a mirror sea.** It gives cream water. STARBOY's B12 sky was the film's brightest and least saturated shot (Y 205.2, saturation 7.4; `audit/STARBOY_AUDIT.md:191`).
- **Unplanned dark geometry under the horizon.** It produces brown or black patches on wave faces (`:482`, hypothesis).
- **A World Volume for sea haze.** It disables the world surface and sun lights (L6). Use a volume object, or mist (L7).

**How to test.**
- **Brown-blob source.** The STARBOY proposed test (`audit/STARBOY_AUDIT.md:487`) renders AOVs (normal, reflection-only, environment-only) at 320×180 for the bad frames, identifies the reflected object, and must bring its pixel count to 0. No library script does this yet.
- **Sea colour.** Proposed in `:486`: mask the lower 45 % of the water frames and measure `signalstats` mean saturation. It must be at least 25 (now 10–12), with the hue in the cyan–blue band. On a review MP4:
  `ffmpeg -i REVIEW.mp4 -vf "crop=iw:ih*0.45:0:ih*0.55,signalstats,metadata=mode=print:file=stats.txt" -f null -`
  Then read `lavfi.signalstats.SATAVG` and `HUEMED` (Q1). `crop` is a standard ffmpeg filter but is not covered by SOURCES Q1 (practice note).

**References.**
- L6 World, https://docs.blender.org/manual/en/3.6/render/lights/world.html (3.6).
- L7 Cycles World Settings, https://docs.blender.org/manual/en/3.6/render/cycles/world_settings.html (3.6).
- Q1 FFmpeg 7.1 `signalstats` and `metadata`, https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/filters.texi.

**Needs Director approval.** The sky and sea palette is a grading and look decision. Judge it on a calibrated display.

---

## 2. Surface material (3.6)

**Principle.**
- For a dielectric, the reflection strength at normal incidence comes from the IOR. M10 gives the 3.6 relation Specular = ((ior−1)/(ior+1))²/0.08, so 0.5 ↔ 4 % F0 at IOR 1.5.
- For IOR 1.33, the value STARBOY used for water, F0 ≈ 2 % and Specular ≈ 0.25 (derived from M10). The IOR of water itself is not in SOURCES.md (practice note, unsourced).
- Reflection rises toward grazing angles (Fresnel; practice note, unsourced). The camera's height and angle therefore decide how much of the sea is sky.

**When to use.** Open water seen at a distance, or at contact scale around an object.

**Steps.**
```python
water = bl.principled("Water", base=(0.015, 0.035, 0.045), roughness=0.035)       # demo_water_contact.py at time of writing
# explicit 3.6 reflectance for IOR 1.33 (derived from M10):
water = bl.principled("Water", base=(0.004, 0.012, 0.020), roughness=0.045, Specular=0.25, IOR=1.33)
```
- `principled(**inputs)` maps `Specular` to "Specular IOR Level" on 4.x (`bl.py:221-231`). Whether the *value* means the same in 4.x is not in SOURCES.md, so re-measure before porting.
- Body colour: for deep, opaque-looking water, the dark base colour is the "body" seen at steep angles. Raise it toward the target hue only as far as the saturation test needs (practice note, unsourced).
- For shallow or close water, the alternative is Transmission 1 plus volume absorption. Its cost on this CPU is unmeasured (practice note, unsourced). STAGES gives transmission bounces 0, 2, 4 and 8 from blocking to final.
- Roughness: a mirror-sharp 0.035–0.045 makes crisp glints. A slightly higher value spreads the sky highlight (practice note, unsourced).

**Common mistakes.**
- **Leaving Specular at a value meant for glass.** 0.5 corresponds to IOR 1.5, so it overstates the reflection (derived from M10).
- **Foam as flat diffuse white.** STARBOY mixed diffuse white in by a vertex attribute, and it showed as "flat white strokes" (`audit/STARBOY_AUDIT.md:242, 479`). Foam needs breakup and decay over time (practice note, unsourced).

**How to test.**
- Run the saturation and hue test in §1 on the motion-stage frames.
- Run `light_qc` on the subject over the water, for subject–water separation: `python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py FRAME --mask MASK_subject.png --out OUT/qc_light --gold`. It checks LIGHT-SEPARATION ≥ 0.12, plus the metal and gold checks for a gold subject. Make the mask with `lighting_rigs.render_mask([...])`.

**References.**
- M10 Principled BSDF 3.6, https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/principled.html.
- R1 and R2 (the 4.0 renames and the energy change), https://developer.blender.org/docs/release_notes/4.0/python_api/ and https://developer.blender.org/docs/release_notes/4.0/shading/.

**Needs Director approval.** Whether it reads as water and not as sand, plastic or glass, in motion.

---

## 3. Contact details: touch, wake, spray, wetness

**Principle.** "Physically convincing" contact is judged in motion.
- The object must actually meet the surface, and the water must react on that frame, at that point.
- Spray must streak.
- The object must look wet afterwards.

The Director asked for "Three separate, physically convincing water-skimming interactions" and for "a short coherent V-shaped splash, droplets, wake" (`audit/STARBOY_AUDIT.md:461-462`).

**Steps.**
- **Choreography and timing:**
  - Run `blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/../animation-motion/examples/demo_water_contact.py -- --out OUT [--render 1 --stage blocking] [--opt variant=bad]`.
  - Check it with `python3 ${CLAUDE_SKILL_DIR}/../animation-motion/scripts/contact_qc.py OUT/track.json --object Emblem --out OUT/qc_contact`.
  - `variant=bad` reproduces the STARBOY B09–B11 pattern: hovering 6 cm above the water, and ripples starting 4 frames late.
- **Splash shape:** a height field cannot fold, break or throw sheets, so a crown or a V-splash can exist only as particles or as a liquid simulation (`audit/STARBOY_AUDIT.md:471-473`). Mantaflow Liquid domains (L8) bake to an OpenVDB cache (L9). The audit proposes a low-resolution FLIP reference (about 64) of the strike only (`:489`).
- **Droplets:** droplets must be at least 2 px across, and the fastest must streak at least 3 px with motion blur (proposed, `audit/STARBOY_AUDIT.md:488`). Use native blur (`set_stage` from the motion stage up: shutter 0.5 = 180°, C2/C12).
- **Wetness:** STARBOY's `metal()` had no wetness term, and "wet" existed only on the terrain (`audit/STARBOY_AUDIT.md:243-245`). After contact, briefly lower the subject's roughness and/or add a coat that then decays. Use Clearcoat in 3.6 or Coat Weight in 4.x, both via `bl._bsdf_input` (practice note, unsourced).

**Common mistakes.**
- **Glass spheres that are sub-pixel and unblurred.** They read as "glass marbles", and "the wake bulge looks matte, like sand" (critic C3, `audit/STARBOY_AUDIT.md:464`). Droplets also clung to the symbol "like beads" (`:449`). The proposed check is no droplet pixels within 2 px of the gold mask after 2 frames (`:488`).
- **Hovering instead of touching.** "The formed symbols hover just above the soil, with no contact" (`audit/STARBOY_AUDIT.md:151`). The Director asked for the symbols to "touch the surface of the water" (`:463`).
- **A closed-form wake presented as a simulation.** The production report said: "The strike's crown is a proxy, not a simulated splash" (`audit/STARBOY_AUDIT.md:468`).

**How to test.**
- `contact_qc.py` IDs (per its docstring):
  - CONTACT-TOUCH: the gap must be within [−max_dip, +touch_tol].
  - CONTACT-MEASURED and CONTACT-NO-PENETRATION.
  - RIPPLE-SYNC: within ±1 frame and 0.15 m of the touch.
  - CONTACT-MOMENTUM: a speed drop of 3–30 %.
  - CONTACT-REBOUND and MOT-ACCEL-KICK.
- The droplet-size and streak criteria above. No library script measures these yet.

**References.**
- L8 Fluid Domain, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/settings.html (3.6).
- L9 Fluid Cache, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/cache.html (3.6).
- C12 Motion Blur, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html (3.6).

**Needs Director approval.** Whether each contact feels natural and has weight, at normal speed with sound. STARBOY's proposed method is to show three 2-second variants and record the verbatim verdict (`audit/STARBOY_AUDIT.md:490`).

---

## 4. What reads as water at each stage

**Principle.** Each stage preset removes something water needs: reflection depth, transmission, blur or resolution. Judge only what that stage can show (`bl.STAGES`, `bl.py:408-426`).

| Stage | What it renders | Judge here | Do not judge here |
|---|---|---|---|
| blocking (320×180, 4 spp, glossy 1, transmission 0, no blur) | Clay override, unless the scene has volumes or the shot clears it. `demo_water_contact.py` clears it in `after_stage` (code comment: "water must look like water even at blocking") | Contact timing, touch versus hover, wake spread and speed, splash timing and direction. A dark mirror with one glossy bounce still shows the sky gradient | Colour, droplets (sub-pixel; transmission 0 renders glass dark), foam |
| motion (480×270, 12 spp, glossy 2, transmission 2, blur 180°) | Real materials | Whether wake and spray read as moving water. Droplet streaks (≥ 3 px). Broad reflections | Final colour, fine foam |
| lookdev (960×540, 96 spp, glossy 4, transmission 4, volume 1; stills only) | "stills for materials / light; never a whole sequence" (`bl.py:415`) | Colour and saturation, Fresnel across the frame, foam texture, wetness, droplet material, brown-blob check | Motion |

**Common mistakes.**
- **Judging the look from blocking frames.** Judge it from lookdev stills.
- **Judging spray from stills.** Without blur it reads as beads (`audit/STARBOY_AUDIT.md:478`).

**Needs Director approval.** Each gate in turn: blocking for timing, motion for physicality, lookdev for look. Record each with `film-quality-production/scripts/gate.py approve PROD_DIR STAGE --quote "..."`. Critic scores are evidence only.

---

## 5. Cost

**Principle.** Water cost comes from three places: geometry rebuilt every frame, extra light-path depth (glossy and transmission) and particle counts.

**Steps.**
- `demo_water_contact.py` deforms a grid in a `frame_change_post` handler using `foreach_set`. That is the same per-frame Python approach that cost STARBOY 21–24 % of frame time in scene sync on a 157,035-vertex sea (`audit/STARBOY_AUDIT.md:262-265`).
- Keep the detailed grid only where contact happens. The demo surrounds its detailed grid with flat far planes.
- Measure with `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/render_bench.py summarize OUT/frames/render_log.json`.

**Common mistakes.**
- **Raising bounces for the whole film to fix one shot.** STARBOY's B10 spray frames used 12 transmission and 14 total bounces (`audit/STARBOY_AUDIT.md:268`).
- **Projecting cost from blocking timings.** Projection by pixels × samples is an estimate (`render_bench.py`). Measure a few frames at the target settings.

**References.**
- L3 Light Paths, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html (3.6).
- Q6 Performance (Persistent Data), https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/performance.html (3.6).

**Needs Director approval.** The render budget, and whether a simulated splash is worth its cost against the analytic surface. Both are production decisions.
