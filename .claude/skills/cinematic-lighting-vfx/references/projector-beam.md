# Projector beam: a scattering volume confined to the light's cone

A visible beam needs something for the light to scatter from. Put a Principled Volume, modulated by drifting 4D noise ("dust"), inside a closed cone mesh that contains the spot light's cone.
Avoid world fog: it is slow and washes out the frame. Avoid 2D cards and post effects: they do not light anything. Keep the beam side-on to the camera, against a dark surround.
Measure BEAM-CONTRAST, and have the Director judge the beam at normal speed.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - **v1:** the global clay material override used at the blocking stage turned the volume cone into an opaque grey solid that blocked its own light. `bl.set_stage` now disables the clay override whenever any used material has a Volume output (`bl.py:429-435, 499-504`). The manifest then notes "volumes present: clay override disabled".
> - **v2:**
>   - BEAM-CONTRAST 0.0865 at density 0.09: PASS against the old 0.06 floor, but barely above STARBOY's "not followable" 0.07.
> - **v3 (20 Nov):** floor raised to 0.10; density 0.09 → 0.16 gives BEAM-CONTRAST **0.1092, PASS** (blocking, 3.0 s/frame). Little headroom: re-measure after any change to light, dust or exposure.
>   - LIGHT-SEPARATION 0.44 (`--profile beam`).
>   - 4.4 s/frame at blocking (320×180, 4 spp), under machine load.
> - **HOME MADE audit, cost of re-rendered motion blur:** fast frames were rendered 3–6 times, at 172–213 s per frame per process against 61–116 s without. The v1 EEVEE shaders compiled for 270–577 s at every process start (`audit/HOMEMADE_AUDIT.md:262`, `:268`).
> - **For calibration:** `light_qc.py:18-20` records that STARBOY's pulse measured a beam contrast of 0.07, and critics called it "not followable".

Scripts:
- `${CLAUDE_SKILL_DIR}/scripts/lighting_rigs.py`: `projector_beam`, `volume_material`, `cone_mesh`, `render_mask`.
- `${CLAUDE_SKILL_DIR}/scripts/light_qc.py`.
- Example: `${CLAUDE_SKILL_DIR}/examples/demo_projector_beam.py`.

---

## 1. Volume confined to a cone

**Principle.**
- Light becomes visible only where a medium scatters it.
- Confining the medium to a mesh that wraps the spot cone has three effects. The beam's edge is the light's own cone. The rest of the room stays clear and dark. Only rays that cross the cone pay the cost of volume marching (derived).
- A World Volume is the wrong tool here. With one active, "the world surface shader and sun lights have no effect", and L6 prefers "a volume object around the scene" for fog.

**When to use.** Projector, doorway or window shafts, searchlights, and any light the story must show travelling.

**Steps.**
```python
import lighting_rigs as LR
spot, cone, noise = LR.projector_beam(apex=(-2.45, -2.7, 2.6), target=(0.6, 3.9, 2.0), angle_deg=16,
                                      energy=2600, color=(1.0, 0.86, 0.62), density=0.09, dust=0.7)  # demo values
```
`projector_beam(apex, target, angle_deg=14.0, energy=900.0, color=(1.0, 0.86, 0.62), density=0.08, dust=0.6)` does four things:
1. It creates a spot light with `bl.spot_light(..., spot_deg=angle_deg, blend=0.15, radius=0.01)`.
2. It builds `cone_mesh("BeamVolume", apex, target, angle_deg * 1.15)`. The cone is closed, its tip is at the apex, and it extends 1.1× the apex–target distance. The 15 % margin keeps the light's soft edge, not the mesh, as the beam boundary.
3. It assigns `volume_material("BeamDust", density, anisotropy=0.65, noise_amount=dust)`.
4. It sets `cone.visible_shadow = False` (`lighting_rigs.py:107-117`).

In `volume_material(name, density=0.05, color=(1,1,1), anisotropy=0.6, noise_scale=6.0, noise_amount=0.6, w_seed=0.0)`, the Principled Volume density is driven by 4D Noise. A Map Range takes the noise from 0.35–0.75 to `density·(1−amount)`–`density·(1+amount)`. The function returns `(material, noise_node, map_range)`.

**Common mistakes.**
- **Rendering the volume with the clay override.** This was v1 in this library: the override replaced the volume material with an opaque surface, giving an opaque grey cone. It is fixed in `set_stage`. Anything that sets `view_layer.material_override` by hand must check `bl._scene_has_volumes()` first.
  - `render_mask` uses the override on purpose: the beam mask is a solid cone silhouette.
  - The HOME MADE master prompt's Shot 04 lists "Opaque gold cones" under "Avoid" (`audit/HOMEMADE_AUDIT.md:106`). Directive L13 says "avoid solid neon cone and white-out" (`:547`).
- **A cone narrower than the spot.** The mesh edge then cuts the beam as a hard line (derived from the 1.15 margin's purpose).
- **Filling the whole set with fog** instead of the cone (L6).

**How to test.**
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_projector_beam.py -- --out OUT --render 1 --stage blocking
python3 ${CLAUDE_SKILL_DIR}/scripts/light_qc.py OUT/frames/f0001.png --mask OUT/mask_screen.png --beam-mask OUT/mask_beam.png --profile beam --out OUT/qc_light
```
- **What runs under `--profile beam`.** The checks are LIGHT-CLIP (≤ 0.02), LIGHT-SEPARATION (≥ 0.12; the subject is what the beam lights, here the screen) and BEAM-CONTRAST (≥ `--min-beam-contrast`, default 0.06). HIGHLIGHTS and FORM-RANGE are skipped.
- **How BEAM-CONTRAST is computed.** It is the mean luma of the beam-mask pixels (alpha > 0.05, minus the subject) minus the mean luma of a band around them. The band is the beam's bounding box plus 10 px, minus the beam and the subject (`light_qc.py:81-91`).

**References.**
- L2 Principled Volume, https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/volume_principled.html (3.6).
- L6 World, https://docs.blender.org/manual/en/3.6/render/lights/world.html (3.6).
- L4 Light Objects (Spot Size 1–180°, Blend 0–1, "0.0 results in very sharp spotlight edges"), https://docs.blender.org/manual/en/3.6/render/lights/light_object.html (3.6).

**Needs Director approval.** Whether the beam reads as light rather than a solid, smoke or a light leak. Whether its hardness matches the board ("hard, frame-filling cone", `audit/HOMEMADE_AUDIT.md:234`).

---

## 2. Dust: noise and drift

**Principle.**
- Real projector beams show moving texture from dust. Modulating the density with noise breaks up the uniform glow, and animating the noise's 4th dimension (W) makes the dust drift without the texture sliding.
- Anisotropy above 0 scatters light forward (the Henyey-Greenstein phase, L10). The beam therefore brightens when the camera looks back toward the lamp (derived).

**Steps.** Key W linearly. The demo moves it 0.25 units per second (`demo_projector_beam.py:44-50`):
```python
for f, w in ((1, 0.0), (END, 0.25 * END / 24)):
    noise.inputs["W"].default_value = w
    noise.inputs["W"].keyframe_insert("default_value", frame=f)
for fc in bpy.data.materials["BeamDust"].node_tree.animation_data.action.fcurves:
    for k in fc.keyframe_points:
        k.interpolation = "LINEAR"     # no ease-in/out on a continuous drift
```

**Common mistakes.**
- **Dust that reads as stars.** HOME MADE v2 removed its dust motes because they "read as stars (space)" (`audit/HOMEMADE_AUDIT.md:229`). Volumetric density noise avoids discrete specks.
- **Leaving Bézier interpolation on the drift keys.** The dust then accelerates and stops at the ends of the range.
- **Porting the F-curve code to 5.0.** `action.fcurves` is legacy from 4.4 and is removed in 5.0 (R10). See `3d-modeling-materials/references/blender-version-notes.md`.

**How to test.** No measured check exists for drift. Watch it at normal speed. The motion stage renders with blur (`--stage motion`).

**References.**
- L10 Horizon Zero Dawn cloudscapes (Henyey-Greenstein, Beer's law), https://www.guerrilla-games.com/read/the-real-time-volumetric-cloudscapes-of-horizon-zero-dawn (SIGGRAPH 2015).
- R10 4.4 Python API, https://developer.blender.org/docs/release_notes/4.4/python_api/.

**Needs Director approval.** The drift speed and density at normal speed: too fast reads as smoke, too dense reads as fog.

---

## 3. Making the beam readable on screen

**Principle.** A beam seen end-on has no length and reads as a glow. Seen side-on against a dark surround, it reads as a shaft (`demo_projector_beam.py:6-7`).

**Steps.**
- Put the camera off the beam axis. The demo uses a 24 mm lens at (3.3, −3.6, 1.55), aimed at (−0.6, 0.6, 2.1).
- Keep the walls dark. The demo's walls are base 0.05 at roughness 0.9, and its world is 0.002.
- Give the beam a lit target: a screen of base 0.85.
- Add at most a faint practical light. The demo's is 8 W.

**Common mistakes.** Letting the camera leave the beam at the story hinge. In HOME MADE v1 the camera turned to an empty compound for f278–292 (`audit/HOMEMADE_AUDIT.md:143`). The master prompt asks: "The camera moves alongside the beam." (`:106`).

**How to test.**
- BEAM-CONTRAST ≥ 0.10 (default since 20 Nov; it was 0.06).
- Why 0.10: STARBOY's pulse measured 0.07 and critics called it "not followable" (`light_qc.py:18-20`; "The pulse cannot be followed in daylight", `audit/STARBOY_AUDIT.md:167`), so the old 0.06 floor passed a known failure. 0.10 is a margin above that failure, not a sourced standard: whether the beam can be followed is the Director's call at normal speed.

**Needs Director approval.** Whether the audience can follow the beam to what it lights, at normal speed.

---

## 4. Cost and stage settings

**Principle.** Volumes are the slowest thing Cycles does on this CPU. Limit them in space (the cone) and in step count (the stage presets), and measure s/frame before any long run.

**Steps.** The `bl.STAGES` presets (`bl.py:408-420`):

| Stage | Resolution, spp | `volume_step_rate` | Bounces (max, diffuse, glossy, transmission, volume) |
|---|---|---|---|
| blocking | 320×180, 4 | 4.0 | (2, 1, 1, 0, 0) |
| motion | 480×270, 12 | 2.0 | (4, 2, 2, 2, 0) |
| lookdev | 960×540, 96 | 1.0 | (8, 3, 4, 4, 1) |
| final (with recorded approval only) | 1920×1080, 256 | 1.0 | (12, 4, 6, 8, 2) |

- **Step rate.** A higher step rate is faster but loses detail (L1).
- **Volume bounces.** There are none at blocking or motion: the beam is single-scattered, which a thin beam mostly is (practice note, unsourced). L3 lists Volume as its own bounce limit.
- **Persistent data.** `set_stage` enables `use_persistent_data`, which is faster for animations at a memory cost (Q6).
- **Measuring cost.** Use `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/render_bench.py summarize OUT/frames/render_log.json --frames 24`.

**Common mistakes.**
- **Faking motion blur by re-rendering and averaging.** HOME MADE v2 rendered fast frames 3–6 times and averaged 8-bit display-referred PNGs. It cost 172–213 s against 61–116 s per frame per process (`audit/HOMEMADE_AUDIT.md:262`) and produced ghost copies (`:524`, `:554`). Use native blur (`set_stage` from the motion stage up: shutter 0.5 = 180°).
- **Paying fixed costs in many short processes.** HOME MADE v1 EEVEE paid 270–577 s of shader compile at the start of every process (`audit/HOMEMADE_AUDIT.md:268`). Render a range in one process (`bl.render_frames`), not one process per frame.
- **Comparing contaminated timings.** The 4.4 s/frame figure was measured under load, and `render_bench` flags CONTAMINATED runs.

**References.**
- L1 Cycles Volumes, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/volumes.html (3.6).
- L3 Light Paths, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html (3.6).
- Q6 Performance, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/performance.html (3.6).

---

## 5. HOME MADE projector transition: what failed, and the rule each failure gives

The evidence is in `audit/HOMEMADE_AUDIT.md` §7, lines 504–569. Each row gives the observed failure, the rule that follows from it, and the check to apply.

| What happened (evidence) | Rule | Check |
|---|---|---|
| v1 EEVEE beam: a 13 kW, 14° spot in a fog box with a density ramp (×4) "to offset the 1/d² fall-off". It read as "still a soft volume, not the board's hard, frame-filling cone". QC: "build one light system, not tune energies" (`:233-234`, `:519`) | One physical light system: the spot, a confined volume, and surfaces the beam lights | BEAM-CONTRAST; the Director's judgement on hardness |
| v2 had no volume at all: glow cards with `visible_diffuse = False` "illuminate nothing", plus a compositor SunBeams pass (`:227-228`). The void "read as outer space" (`:172`) | The beam must light the haze and the objects it hits. 2D post is a cheat to label as such | the screen (subject) lit by the beam: LIGHT-SEPARATION |
| The hinge happened off screen (v1, f278–292) or behind a white-out with peak mean luma 224/255 at f261 (v2) (`:521`, `:546`). The brief says "Avoid white-out, excessive bloom or overexposure" (`:110`) | Keep the light → film hinge on screen in one camera move. No flash joins | f-T1: no frame with > 60 % of pixels above 240 (`:562`); `video_motion.py` VID-CUT-LUMA and VID-POPS |
| The generated beam was "a faint haze cone that rises vertically… a light leak" from a locked-off prompt (`:153-154`, `:548`) | A beam needs direction and travel relative to the camera | the Director at speed |
| The strip peaked at 5.1 picture cells per frame, with 97.3 % of it fed in 4.2 s (`:146-150`) | Keep readable content under about 0.5 cells per frame for long enough (proposed f-T2: ≥ 3 s, `:563`) | motion plan QC (animation-motion) |
| Pack → reel was a mesh swap hidden by gold at 19.6 s (`:551`). The brief says "Do not simply replace the filmstrip with a completed reel using a sudden mesh swap" (`:108`) | Transform one object continuously | f-T4: PSNR across the swap frame within ±1 dB of its neighbours (`:565`) |

The f-T1 measure has no library script yet. Compute it per frame with numpy: `(np.asarray(Image.open(p).convert("L")) > 240).mean()` must be ≤ 0.60.

**Needs Director approval.** The whole transition at normal speed, with sound: whether "light becoming a cinematic medium" is understood and whether "The viewer must understand how the movement of the light becomes the reel" (`audit/HOMEMADE_AUDIT.md:107-108`). Measured passes and AI critic scores are evidence, never approval.
