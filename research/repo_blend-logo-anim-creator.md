# Repository audit: blend-logo-anim-creator (plastdrake/blend-logo-anim-creator)

Research only. No code from this repository was cloned, installed, imported, sourced or run.
I fetched the files as plain text at the pinned commit into a session scratchpad and read them there.
Nothing was copied into STARFRAME.

The question this report answers: can its implementation help a reusable **parametric studio-ident generator**?
Its visual look (glow, primitive icons, ember bursts, overshoot easing) is **not** treated as a house style.

How claims are marked:
- **[V file:line]** = VERIFIED. I read those lines at the commit below.
- **[I]** = INTERPRETATION. This is my inference. Nothing was run to test it.

---

## 1. Sources read

| Item | Value |
|---|---|
| URL | https://github.com/plastdrake/blend-logo-anim-creator |
| Commit SHA | `cc93323fca6ccd3253f6924a5b62e4f645588aaa` |
| Date read | 20 Nov 2026 |
| Method | Each file fetched as raw text at the SHA. No git clone, no release archives, no media |

**Files opened in full (every text file in the tree):**
- **Root docs and config:** README.md, CHANGELOG.md, docs/ARCHITECTURE.md, blender_manifest.toml, .gitattributes, .gitignore, .github/workflows/ci.yml. LICENSE: first 8 lines only.
- **Add-on modules:** __init__.py, config.py, director.py, styles.py, scene_setup.py, text_logo.py, animation.py, curves.py, style_studio.py, style_plug.py, fx.py, materials.py, compositing.py, output.py, icons.py, particles.py, plug.py, plant.py.
- **UI:** operators.py, panels.py, properties.py.
- **Example:** examples/make_logo.py.
- **Tools:** tools/check_manifest.py, tools/deploy.py, tools/publish.py, tools/smoke_test.py, tools/verify_install.py.

**Not downloaded:** docs/preview.png (~1.6 MB) and docs/preview_studio.png (~1.4 MB), which are images. No other files exist in the tree at this SHA.

---

## 2. Licence and usage restrictions

- **SPDX:** `MIT`.
  - Manifest: `license = ["SPDX:MIT"]` [V blender_manifest.toml:14-16].
  - Header: `# SPDX-License-Identifier: MIT` [V __init__.py:1].
- LICENSE, first lines quoted:
  > MIT License
  >
  > Copyright (c) 2026 Sebastian Svensson
  >
  > Permission is hereby granted, free of charge, to any person obtaining a copy
  > of this software and associated documentation files (the "Software"), to deal
  > in the Software without restriction, including without limitation the rights
  > to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
- The relicence to MIT is recent: "Relicensed to **MIT**" appears under [Unreleased] [V CHANGELOG.md:9-11]. The README says "free to use, modify and share, including commercially" [V README.md:165-168].
- **Restriction:** keep the copyright and permission notice in any copied file.
- **No bundled assets.** No fonts, textures or audio are in the repo. Text uses Blender's built-in font or a user font path [V properties.py:52-57; examples/make_logo.py:43].

---

## 3. Actual dependencies

| Dependency | Evidence |
|---|---|
| Blender ≥ 4.2.0 (README claims 4.2 LTS → 5.x) | [V blender_manifest.toml:12; __init__.py bl_info `"blender": (4, 2, 0)`; README.md:6,41] |
| A GPU for EEVEE (the default engine) | [V README.md:46]. The Cycles path forces `cycles.device = "GPU"` [V scene_setup.py:144-150] |
| Python standard library only: bpy, mathutils, dataclasses, os, sys, math | [V all modules read] |
| Tools: Python 3.11 for `tomllib` (falls back to a regex parser) | [V tools/check_manifest.py:13-16, 37-47] |
| Tools: Windows paths (`%APPDATA%`, `C:\Program Files\Blender Foundation`) | [V tools/deploy.py:44, 64-68] |
| Tools: `git` and the GitHub CLI `gh` | [V tools/publish.py:35-41, 106-123] |
| CI: GitHub Actions, ubuntu-latest, Python 3.11, `actions/checkout@v4`, `actions/setup-python@v5`. Byte-compile and manifest check only | [V ci.yml:9-23] |

- No pip/npm packages, no network calls in the add-on runtime, and no paid services [V grep, section 4].

**Compatibility with STARFRAME (Blender 3.6.23, Cycles CPU) [I]:**
- Several paths will not run on 3.6 as written:
  - the `BLENDER_EEVEE_NEXT` attempt (it falls back to `BLENDER_EEVEE`) [V scene_setup.py:151-157];
  - 5.x `compositing_node_group` (the 4.x branch uses `scene.node_tree`, the same as 3.6) [V compositing.py:13-35];
  - the glare type "Bloom";
  - the 5.x `media_type` [V output.py:13-35];
  - the extension manifest (4.2+).
- Materials already fall back from "Emission Color" to "Emission" [V materials.py:50-57].
- STARFRAME already has the same socket mapping in `bl._bsdf_input` [V STARFRAME lib/starframe/bl.py:221-231].
- The Cycles branch sets the device to GPU, which breaks STARFRAME rule 4 [V scene_setup.py:147].

---

## 4. Security assessment: **LOW** (the add-on runtime). The repo tooling would be **MEDIUM if run**, but it was not run.

**Evidence from grep over every .py file:**
- **Runtime modules:** no `subprocess`, `urllib`, `requests`, `socket`, `eval(`, `exec(`, `pickle`, `os.system` or `rmtree`.
  - The "socket" hits are node sockets.
  - `properties.py` walks the system font folders with `os.walk` to build a dropdown. This is read-only [V properties.py:19-47].
- **One SCRIPTED driver:** the expression is `frame*0.08` on the noise W of the smoke cards [V materials.py:139-151].
  - [I] This expression is inside Blender's simple-expression subset, so it should evaluate without Python auto-run. It does not execute arbitrary code.
- **tools/deploy.py** (only if run) [V deploy.py:107-185]:
  - runs `shutil.rmtree` on the add-on's own install folder and on a legacy add-on copy under `%APPDATA%\Blender Foundation\Blender\<ver>\...`;
  - deletes `.pyc` files and `__pycache__` folders in the repo;
  - launches Blender with list arguments [V deploy.py:122-134, 197-200].
- **tools/publish.py** (only if run):
  - `git add` / `git commit` and `gh repo create ... --push`, which means network access and use of the user's gh credentials [V publish.py:106-123];
  - it rewrites README.md and the manifest in place [V publish.py:44-95].
- **Smoke tests and examples** load the repo as a package through `importlib.util.spec_from_file_location` [V smoke_test.py:18-29; examples/make_logo.py:18-28]. That executes the add-on, which is expected for a test and was not done here.

**Overall:** nothing in the runtime reaches out of the machine. The risky operations are confined to the developer's own deploy and publish scripts.

---

## 5. Architecture

### 5.1 Module pipeline (from files read)

```
UI: properties.py (Scene.logoanim PropertyGroup) -> panels.py (layout only) -> operators.py (thin)
                                                                                  |
config.LogoAnimConfig (dataclass: name, style, icon, engine, res, samples, fps,   |
   frame_end, hold_seconds, brightness, glow, fly_dist, font, colours, FX flags) <-+  from_scene(props)
                                                                                  |
director.LogoDirector.build(cfg):  clear collection -> SceneBuilder(cfg).build() (engine, exposure,
   world, camera rig) -> BuildContext(cfg, mats=MaterialFactory, rig) -> styles.get_style(id).apply(ctx)
   -> output config -> BuildResult(style, camera, letters ...)
                                                                                  |
styles registry: {"STUDIO": StudioStyle, "PLUG": PlugStyle}  (get_style raises ValueError otherwise)
   StudioStyle: TextLogoBuilder.build_single + IconFactory + fx (LightRig, VolumeBox, SmokeCards, Dust)
   PlugStyle:   PlugBuilder + PlantBuilder (curves.build_profiled_tube, LeafBuilder) + per-letter text
                + SweepingLight + MetalLightRig + EmberBurst
compositing.setup_glow (two glare passes)    output.configure_video_output / draft_mode / render_animation
```

**Sources:**
- config.py:12-67 [V]
- director.py:15-45 [V]
- styles.py:11-30 [V]
- scene_setup.py:107-267 [V]
- style_studio.py:114-131 [V]
- style_plug.py:184-228 [V]
- operators.py:14-63 [V]

### 5.2 Key facts per stage

- **Config is a single parameter object.** The UI properties map 1:1 onto it [V config.py:12-67; properties.py:50-105].
- **Scene setup** [V scene_setup.py:135-267]:
  - exposure = `log2(brightness)` [V :135-141];
  - EEVEE attributes are set tolerantly;
  - **motion blur is forced OFF** ("fast fly-ins streak with motion blur; keep it off") [V :185-188];
  - the PLUG style switches to the Standard view transform because "AgX desaturates bright emission heavily" [V :189-195];
  - perspective camera at (1, −12.5, 2.8), parented to a rig empty [V :234-257];
  - orthographic camera for PLUG [V :259-267].
- **Framing:**
  - `content_bounds` takes the world AABB of the mesh, curve and font children [V :53-81];
  - `frame_perspective` chooses `dist = max(need_w/(2 tan(hfov/2)), need_h/(2 tan(vfov/2)))` with `margin 0.86` and `direction (0.10, −1, 0.12)` [V :84-102];
  - the studio style frames "the RESTING composition, before animation data exists" [V style_studio.py:126-131].
- **Timing:**
  - PLUG beats are fractions of an action window `A = max(30, F − hold)` [V style_plug.py:191-206];
  - STUDIO uses fixed frames `f_hit, f_settle = 32, 55` [V style_studio.py:56].
- **Output** [V output.py:13-74]:
  - MP4 (H.264 through FFMPEG; `media_type` on 5.x);
  - `draft_mode` is a context manager: 50 % resolution, heavy FX hidden, settings restored afterwards [V :46-71].
- **Tests** [V ci.yml; tools/*]:
  - CI runs byte-compile and the manifest check only;
  - local smoke tests assert structural invariants and render stills at key beats;
  - `verify_install.py` enables the *installed* extension and renders one still.
- **There is no image-based QC.** Nothing measures brightness, clipping, framing, motion or silhouette. The smoke test only checks that each still file exists and has a size above 0 [V smoke_test.py:164-171].

---

## 6. Techniques

### BLA-01 Parameter object → director facade → style registry
- **Source:** config.py:12-67; director.py:25-42; styles.py:11-30; docs/ARCHITECTURE.md [V].
- **Accomplishes:** one call builds a complete, reproducible scene from a typed config. New looks are added as registry entries without touching the builder.
- **When:** a parametric ident generator with several "recipes" (beam reveal, cloud rise, letter assembly) sharing one scene setup and one output path.
- **Implementation:**
  - `LogoDirector().build(LogoAnimConfig(...))` [V examples/make_logo.py:36-61];
  - the UI is a thin layer over the same call [V operators.py:20-25].
- **Limits:**
  - stale docs: `__init__.py` lists `style_comet.py` / `CometStyle`, which do not exist [V __init__.py:15-16];
  - the smoke test checks `style in ("STUDIO", "COMET")` [V smoke_test.py:72] and its docstring uses `--style COMET` [V smoke_test.py:5].

### BLA-02 Beats as fractions of an action window, with a guaranteed still hold
- **Source:** style_plug.py:191-206 [V].
- **Accomplishes:** pacing scales with duration, and the last `hold_seconds` are motionless ("the last `hold_seconds` are left completely still so the finished logo can settle on screen") [V :191-192].
- **Numbers:**
  - `A = max(30, F − round(hold_s·fps))`;
  - fly 0.02·A, land 0.20·A;
  - grow 0.24-0.50·A, burst 0.51·A;
  - letters 0.52-0.74·A;
  - sweep 0.74-0.94·A, fade 0.90-0.97·A [V :193-206].
- **Limits:**
  - [I] When `F − hold < 30`, `A` is clamped to 30 and the hold shrinks silently. Example: `verify_install` builds with 40 frames, which leaves a 10-frame hold instead of 60 at 30 fps [V verify_install.py:24, 51].
  - Integer truncation (`int(.20*A)`) can make adjacent beats collide on short durations [I].
  - The STUDIO style does not use this method (BLA-12).

### BLA-03 Auto-framing from content bounds
- **Source:** scene_setup.py:53-102; style_studio.py:126-131 [V].
- **Accomplishes:**
  - any company-name length fits the frame with a 0.86 margin;
  - framing happens on the rest pose before keys exist, so the computed bounds are not polluted by off-screen start poses.
- **Geometry:** uses only world X and Z extents and a fixed oblique direction (0.10, −1, 0.12) [V :96-100].
- **Limits [I]:**
  - The AABB of transformed `bound_box` corners over-estimates rotated objects.
  - The depth of the object is ignored, so with a short lens a deep, close object can exceed the margin.
  - It is a fit, not a lock-up. It does not make a 3D logo coincide with the approved 2D logo, which STARFRAME's `logo_to_3d.ray_align` does.

### BLA-04 Per-letter text row (measured) and fit loop
- **Source:** text_logo.py:71-131; style_plug.py:123-180 [V].
- **Accomplishes:** one object per character so each letter can be animated, with the row centred on x = 0.
- **Numbers:**
  - letter extrude 0.14, bevel 0.014 × 4;
  - size 0.95, tracking 0.10;
  - word gap 0.38·size [V text_logo.py:88, 106-108, 72].
  - The fit loop shrinks the text ×0.9 up to 3 times [V style_plug.py:131-138].
- **Limits (brand integrity):**
  - Letters are placed by ink width (`o.dimensions.x`) plus a constant gap [V text_logo.py:119-130].
  - [I] The font's advance widths and kerning pairs are therefore discarded, which changes the wordmark's spacing. Under STARFRAME rule 6 that is a proportion change.
  - Built with `bpy.ops.object.text_add`, which depends on context [V :98].
  - STARFRAME's `lettering.split_letters` splits one laid-out text mesh into islands. That keeps the font's own spacing and is the better method [V STARFRAME animation-motion/scripts/lettering.py:59].

### BLA-05 Deterministic per-element variation
- **Source:** style_plug.py:73-76, 148-180 [V].
- **Accomplishes:** organic stagger without randomness. `_var(index, salt, lo, hi)` is a hash, so re-renders are identical. Per-letter grow duration is multiplied by 1.15-1.85, and each letter gets a glow flash peaking at 2.1× [V :148-180].
- **When:** any staggered group in a production that must re-render identically across stages.
- **Limits:** none found. STARFRAME's `motion_plan.stagger(rhythm=...)` covers the timing part [V STARFRAME motion_plan.py:37].

### BLA-06 Grow-from: hidden, then sprout, arc and settle
- **Source:** animation.py:85-136 [V].
- **Accomplishes:** the object is invisible until its beat (a CONSTANT key at scale 0.001 on frame 1). It sprouts at `start_scale` 0.06, can lift through a SINE arc midpoint, and settles with SINE OUT on location/rotation and BACK OUT on scale [V :95-125].
- **`pop`:** scale overshoot ×1.12, then ELASTIC settle [V :129-136].
- **Limits:**
  - BACK and ELASTIC are Blender's fixed overshoot curves. Their shape does not depend on mass, and they contradict STARFRAME's min-jerk and critically-damped arrivals [I].
  - A scale of 0.001 instead of hide-render keeps the object in the BVH. This is cheap but not zero [I].

### BLA-07 Profiled tube with taper, drawn on with `bevel_factor_end`
- **Source:** curves.py:11-109 [V].
- **Accomplishes:** a stroke grows along its path:
  - a sampled Bézier → poly curve;
  - a profile through a taper object;
  - `bevel_factor_end` keyed from 0 to 1, LINEAR [V :94-109].
- **When:** draw-on rules, underlines and a stroke that traces a logo outline.
- **Limits:**
  - LINEAR timing; an ease must be added;
  - a curve bevel at acute corners can spike [I, see ESCAPEMENT notes/act1.md:91-92];
  - STARFRAME already has `letter_arrival.rule_draw` for a rule [V STARFRAME letter_arrival.py:201].

### BLA-08 Shape-key unfurl
- **Source:** plant.py:61-198 [V].
- **Accomplishes:** a leaf mesh is built with a "Furled" shape key computed by `furl()`. The key is animated from 1 to 0 with SINE OUT, while scale rises with BACK OUT [V :84-152, 155-198].
- **When:** any element that must open, unroll or unfold (a ribbon, a banner, a film strip) rather than scale up.
- **Limits:** shape keys interpolate vertex positions linearly, so large curls shorten mid-way [I].

### BLA-09 Invisible sweeping light
- **Source:** fx.py:123-161; tested at smoke_test.py:116-121 [V].
- **Accomplishes:** "nothing renders, but the metallic surfaces catch a moving highlight" [V fx.py:124-127].
- **Numbers:**
  - AREA square 2.0 m at y = −4, z = 1.4;
  - x travels from −6.0 to 6.5 between `f_start` and `f_end` (SINE IN);
  - energy keys: 0 at `f_start`, E at `f_start+4`, E at `f_end`, 0 at `f_end+10` [V :131-160].
- **Limits:**
  - the travel is not scaled to the mirror geometry, unlike ESCAPEMENT's `(2d+offset)/d` [I];
  - no check that the glint actually crosses the letters.

### BLA-10 Draft mode as a context manager
- **Source:** output.py:46-71; operators.py:41-52 [V].
- **Accomplishes:** a cheap preview without permanently changing the scene. It renders at 50 % with heavy FX hidden, and settings are restored even on error.
- **STARFRAME:** `bl.set_stage` presets already do this more strictly, with logged settings and resolution guards [I, see section 8].

### BLA-11 Version shims and tolerant setters
- **Source:**
  - fx.apply_settings [V fx.py:26-38];
  - `_set_socket` / `_set_prop` for glare (5.x sockets vs 4.x properties) [V compositing.py:36-71];
  - the F-curve shim for 5.x layered actions [V animation.py:11-32];
  - `media_type` [V output.py:13-35].
- **Accomplishes:** one codebase runs across 4.2-5.x.
- **Limits (documented by the author):** silent tolerance hid failures.
  - "previously the settings silently failed and no glow was rendered at all" [V CHANGELOG.md:38-40].
  - "one unsupported property aborted the rest of the particle setup" [V CHANGELOG.md:47-48].
  - [I] Any adaptation must log every skipped setting, the way STARFRAME's `set_stage` returns its applied settings.

### BLA-12 STUDIO fly-in (as a negative example for idents)
- **Source:** style_studio.py:55-111 [V].
- **Numbers:**
  - the text flies in from −fly_dist (12) with −18° yaw;
  - lands at `f_hit` 32, pops at 38 and settles at 55;
  - the icon spins 720° LINEAR until `frame_end`;
  - the rig pushes from y −2.5 to 0 until `frame_end` (SINE) [V :56-110].
- **Limits:**
  - **There is no still hold.** The text drifts to `TEXT_Z + 0.12` at `frame_end` [V :69-70], the icon keeps spinning [V :85-86] and the camera keeps pushing [V :106-110].
  - [I] So the end frame never equals the framed rest composition. That fails STARFRAME's identity-first rule, where the end frame must match the logo.
  - `f_hit` and `f_settle` do not scale with `frame_end` [V :56].
  - `operators._impact_frame` returns 32 for STUDIO regardless of length [V operators.py:8-11].

### BLA-13 Plug landing beat
- **Source:** style_plug.py:211-226 [V].
- **Numbers:**
  - flies from x −7.5, z +0.9, yaw −28° at `f_fly` to home at `f_land` (QUAD OUT);
  - a +0.05 jolt at `f_land+2`;
  - home at `f_land+8` [V].
- **Use:** an example of a small post-contact recoil expressed in frames. STARFRAME's `motion_plan.arrival` produces this physically [I].

### BLA-14 Object-instanced particles
- **Source:** fx.py:199-314 [V]. The smoke test requires "ember emitters object-instanced" [V smoke_test.py:153-160]. The changelog says "Particles never rendered in Eevee" with the halo type [V CHANGELOG.md:47-48].
- **Use:** dust and motes as instanced meshes. STARFRAME has no current need [I].

### BLA-15 Structural smoke tests and installed-package verification
- **Source:** tools/smoke_test.py:83-171; tools/verify_install.py:34-67; tools/check_manifest.py; ci.yml [V].
- **Accomplishes:** asserts invariants that had broken before:
  - the cord root sits within 0.02 of the cable end;
  - the cord leaves along the plug axis (`dz < 0.35·dx`);
  - the cord radius matches the boot tip within 0.02;
  - each leaf covers its branch tip (gap < 0.16);
  - leaves sit in front of the vines;
  - the sweep is a LIGHT;
  - ≥ 2 glare nodes;
  - ≥ 3 instanced emitters [V smoke_test.py:99-160].
- `verify_install` enables the *installed* copy, catching the case where "Installed extension was missing every module except `__init__.py`" [V CHANGELOG.md:45-46].
- **When:** STARFRAME tests could add the same kind of "previous bug can't come back" assertions.
- **Limits:**
  - the PLUG branch reads `scene.compositing_node_group`, which exists only on 5.x [V smoke_test.py:123; compositing.py:13-35]. [I] So the smoke test would fail on 4.2-4.5 even though the manifest claims 4.2.
  - Only the existence of stills is checked, not their content [V :170].

### BLA-16 Exposure and glow as user multipliers
- **Source:** scene_setup.py:135-141; compositing.py:75-113 [V].
- **Numbers:**
  - exposure is `log2(brightness)`;
  - glow is Fog Glow (threshold 0.92, strength 0.42 × glow), then Bloom (threshold 1.0, strength 0.28 × glow) [V compositing.py:75-113].
- **STARFRAME:** the look is not adopted. The log2 mapping for a user-facing brightness control is sensible [I].

---

## 7. Performance and quality trade-offs

**Stated by the author (quoted):**
- "Eevee, all FX on (measured on a mid-range desktop GPU): 1280×720 ~2.5 s per frame ... 1920×1080 ~4–7 s" per frame, and a "10 s render (300 frames)" takes "~12 min" and "~20–35 min" [V README.md:136-141; table rows at :139-141].
- "The MP4 only appears once the final frame is written. Use **Draft Render** for quick iteration and **Render Still** to check a single frame." [V README.md:143-144]
- "fast fly-ins streak with motion blur; keep it off" [V scene_setup.py:185].
- "flat logo look: AgX desaturates bright emission heavily" [V scene_setup.py:190].
- "the full suite needs Blender and a GPU, so it runs locally" [V README.md:161-163].

**My inferences [I]:**
- **Speed comes from EEVEE, not from the architecture.** On Cycles CPU the same scene, with volume box, smoke cards, particles and emission, would cost one to two orders of magnitude more per frame. No Cycles timing is given.
- **Turning motion blur off to avoid streaks trades realism for legibility.** STARFRAME's motion stage keeps a 180° shutter and measures motion instead. The streak problem is better solved with min-jerk speed limits than by removing blur.
- **Rendering straight to MP4** (`render_animation` into FFMPEG) means a crash loses everything and nothing can be resumed. STARFRAME renders PNG frames per frame (`bl.render_frames`).
- **Image quality is never measured.** The quality evidence is structural (smoke tests), so regressions in look (clipping, framing) would not be caught.

---

## 8. Comparison with STARFRAME

| Idea | STARFRAME status | Reason |
|---|---|---|
| Typed config → director facade → recipe registry (BLA-01) | **gap: worth adapting** | STARFRAME has the building blocks (logo_to_3d, letter_arrival, camera_rigs, lighting_rigs, set_stage) but no single `build(IdentConfig)` entry point for a parametric ident |
| Fractional beats with a guaranteed still hold (BLA-02) | **gap: worth adapting** | PLAN.md lists beats by frame. Expressing them as fractions of an action window, with `hold ≥ N frames` enforced and checked by motion_qc (zero motion during the hold), would let one recipe serve 4 s / 6 s / 10 s cuts |
| Content-bounds auto-framing (BLA-03) | **already have (lock-up); partial gap for variable text** | logo_to_3d.lockup_distance / ray_align / frame_brand give the exact lock-up. A bounds-fit is useful only as a pre-check for variable-length secondary text (e.g. a production title under the logo) |
| Per-letter row by ink width (BLA-04) | **not useful** | Discards advance and kerning (rule 6). lettering.split_letters keeps the font layout; brand glyphs come from the traced logo, not a font |
| Deterministic hash variation (BLA-05) | **already have (mostly)** | motion_plan.stagger rhythm. Add a seeded per-element jitter only if a plan asks for it |
| Grow-from / pop with BACK/ELASTIC (BLA-06) | **not useful** | Fixed overshoot curves contradict min-jerk and critically-damped arrival (motion_plan.arrival with ζ) |
| Draw-on via `bevel_factor_end` (BLA-07) | **already have (rule_draw); small gap for outline trace** | Worth adding as an eased "trace the emblem outline" primitive if a Director brief asks for a line-draw reveal |
| Shape-key unfurl (BLA-08) | **gap: optional** | Only for ribbon/banner reveals; not a current need |
| Invisible sweeping light (BLA-09) | **gap: worth adapting** | No light-sweep primitive in lighting_rigs (grep: none). Combine with ESCAPEMENT's mirror-scaled strip (repo_escapement.md ESC-08) |
| Draft mode context manager (BLA-10) | **already have** | bl.set_stage presets with guard_resolution are stricter and logged |
| Version shims, tolerant setters (BLA-11) | **already have (bl._bsdf_input)**; lesson worth keeping | STARFRAME is pinned to 3.6.23. Keep the author's lesson: never swallow a failed setting silently |
| STUDIO fly-in without a hold (BLA-12) | **not useful** | The end frame keeps moving; it fails identity-first |
| Object-instanced particles (BLA-14) | **not useful now** | No current brief needs embers or dust |
| Structural smoke tests + installed-copy verify (BLA-15) | **partly have; worth adapting the habit** | run_tests.py exists. Add "bug-that-happened" invariants per recipe (e.g. hold frames static, end-frame silhouette ≥ threshold, sweep object is a LIGHT and not visible) |
| Glow, emission, primitive icons, MP4-direct output | **not useful** | Look is not a house style; MP4-direct is not resumable |

---

## 9. Verdict

**Can it help a reusable parametric studio-ident generator?** Yes, as an **architecture pattern and a few timing and lighting ideas**. It does not help as code or as a look.
- **Adopt (ideas):**
  - the config → director → recipe-registry structure (BLA-01);
  - beats as fractions of an action window, with an enforced still hold (BLA-02);
  - an invisible light sweep (BLA-09), merged with ESCAPEMENT's mirror-scaled version;
  - structural regression tests per recipe (BLA-15);
  - "log every setting you could not apply" (BLA-11 lesson).
- **Reject:**
  - font-built per-letter text and ink-width spacing (rule 6);
  - BACK/ELASTIC overshoots;
  - the STUDIO fly-in with no hold;
  - motion blur off;
  - MP4-direct output;
  - the Cycles GPU device;
  - the glow/ember look.
- **Code reuse:** MIT permits it with the notice kept, but almost nothing is worth copying verbatim. STARFRAME already has better equivalents for framing, lettering, staging and socket mapping, and the rest targets 4.2-5.x.

### Proposed design for STARFRAME (for the Director to accept or reject; nothing was built)

**`lib/starframe/ident.py` (proposed):**

```python
@dataclass
class IdentConfig:
    production: str                  # productions/NAME (BRIEF, gates.json)
    logo_trace: str                  # logo_reconstruct output (fidelity >= 0.99), sha256 checked vs BRIEF.md
    recipe: str                      # registry key: "beam_reveal" | "cloud_rise" | "letter_assembly" | ...
    fps: int = 24
    duration_s: float = 6.0
    hold_s: float = 1.5              # still lock-up; motion_qc must measure ~0 motion over it
    beats: dict = None               # fractions of the action window A = frames - hold, e.g.
                                     # {"reveal": (0.00, 0.35), "assemble": (0.20, 0.75), "sweep": (0.70, 0.95)}
    lens_mm: float = 85.0            # lock-up lens (Director's decision; ray_align is exact for one lens)
    light: dict = None               # {"rig": "metal_studio", "sweep": {"start": 0.70, "end": 0.95, "peak_w": ...}}
    stage: str = "blocking"          # bl.set_stage; final only after gate.py can-start
    seed: int = 0
```

`IdentDirector.build(cfg)` would:
1. call `bl.reset`;
2. call `logo_to_3d.build` + `ray_align(lens)`, which makes the lock-up first;
3. call `RECIPES[cfg.recipe].apply(ctx)`, which uses only existing rigs (camera_rigs, motion_plan, letter_arrival, lighting_rigs);
4. call `bl.set_stage(cfg.stage)`.

It returns the beat table in frames, so PLAN.md and the QC thresholds use the same numbers. Recipes are plain classes registered by name. New ones are added without touching the director.

**Tests (proposed)** in each recipe's `tests/`. Each test is an invariant that has failed before or is required by the rules:
- the hold frames are static (motion_qc);
- the end frame matches the logo (`silhouette_compare` ≥ threshold);
- the beat fractions are monotonic and the action window is ≥ 1 s;
- the sweep light is a LIGHT and is not visible to the camera;
- every setting the stage could not apply is reported.

The light sweep would be added to `lighting_rigs` as `metal_sweep(...)`. Its reflection travel is scaled to the camera-to-subject geometry (see repo_escapement.md ESC-08), and the "glint travel" measurement checks it.
