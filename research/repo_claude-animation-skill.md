# Repo audit: DisturbedMediaGroup/claude-animation-skill

Audit for STARFRAME's cinematography and animation-motion libraries. Read only: nothing from the repo was cloned, installed, imported or run.

Evidence labels:
- **VERIFIED**: read in the file at the cited `path:line`, or computed by hand from values in that file. Arithmetic I did is marked "(arith.)".
- **INTERPRETATION**: my inference. This includes Blender behaviour I did not test here.

No render or test was run, so no claim below is MEASURED.

---

## 1. Sources read

| Field | Value |
|---|---|
| URL | https://github.com/DisturbedMediaGroup/claude-animation-skill |
| Default branch | `master` |
| Commit read | `f7db48fb1ff26da363f0f3359834bf2d35915e32` (committed 2026-08-31T16:58:32Z; the only commit in the history) |
| Repo metadata | Licence MIT, 2 stars, 0 forks, last push 2026-08-31 |
| Audit date | 20 Nov 2026 |
| Method | `gh api` contents endpoint at the SHA above, base64-decoded into a scratch directory. Each file's byte size matched the git tree. |

Files opened: all 16 files in the tree. None were skipped.

| File | Bytes |
|---|---|
| `.gitignore` | 68 |
| `LICENSE` | 1075 |
| `README.md` | 7745 |
| `SKILL.md` | 12670 |
| `references/blender-fcurves.md` | 14962 |
| `references/bpy-api.md` | 13077 |
| `references/camera-moves.md` | 10942 |
| `references/cinematography.md` | 11201 |
| `references/forced-perspective.md` | 14514 |
| `references/motion-principles.md` | 17930 |
| `scripts/anim_lib.py` | 32659 |
| `scripts/recipes/dolly_zoom.py` | 4189 |
| `scripts/recipes/exploded_view.py` | 6525 |
| `scripts/recipes/hero_reveal.py` | 6850 |
| `scripts/recipes/product_drop.py` | 6869 |
| `scripts/recipes/turntable.py` | 3330 |

The repo has no test files. The README's "Verification" section (`README.md:124-147`) reports results from a test suite that is not in the repository. Those claims cannot be checked from this commit. **VERIFIED**: the tree listing has no test file.

## 2. License and usage restrictions

- **SPDX:** `MIT`. **VERIFIED**: GitHub licence API and `LICENSE`.
- **First lines of LICENSE** (`LICENSE:1-11`):
  > MIT License
  >
  > Copyright (c) 2026 DisturbedMediaGroup
  >
  > Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
- **What this allows:** code may be copied or adapted if the copyright and permission notice travel with any substantial portion.
- **Recommendation:** re-implement the ideas in STARFRAME's own style rather than copy them. STARFRAME bakes plans per frame with LINEAR keys, while this library depends on Bézier handles. If a function is ever copied verbatim (for example `log_lens_ramp`), add the MIT notice and record it in `references/SOURCES.md`. **INTERPRETATION.**

## 3. Actual dependencies

- **Blender version assumed.** **VERIFIED**: the docs target 4.2 LTS and up (`scripts/anim_lib.py:4-6`, `references/bpy-api.md:3-5`) and were "Tested on Blender 4.1.1" (`README.md:146`).
  - It deliberately uses the classic `action.fcurves.new()` path and avoids the slotted-Action API (`anim_lib.py:4-6`).
  - **Blender 3.6: INTERPRETATION, likely compatible, not executed.** Every API it calls exists in 3.6:
    - `action.fcurves.new`
    - `keyframe_points.insert(..., options={"FAST"})`
    - `kp.easing`
    - `fc.auto_smoothing`
    - `DAMPED_TRACK` and `FOLLOW_PATH` constraints
    - `cam.dof.*`
    - `scene.render.motion_blur_shutter`
- **Python imports.** **VERIFIED** (grep of `scripts/`):
  - `math`, `os`, `sys`
  - `bpy`, `mathutils.Vector`
  - the local `anim_lib`, added to `sys.path` by each recipe (`recipes/hero_reveal.py:26` and equivalents)
  - No third-party packages. No `requirements.txt` or `package.json`.
- **External services or APIs:** none. No network, keys or paid services. **VERIFIED**: no `urllib`, `requests`, `socket`, `subprocess`, `eval` or `exec` in `scripts/`.
- **Install instructions** (`README.md:56-73`): `git clone` into `~/.claude/skills/animation-direction`.
  - The skill then "self-triggers" on broad phrases such as "animate this" and "camera move" (`SKILL.md:3`).
  - Installed globally, it would compete with STARFRAME's own skills. We are **not** installing it. **INTERPRETATION.**

## 4. Security assessment

**Rating: LOW.**

**What executes and where.** **VERIFIED:**
- **Blender Python only:**
  - `anim_lib.py`
  - five recipes run as `blender -b scene.blend -P recipe.py` (`README.md:102-107`)
  - At import, `anim_lib.py` only defines constants and functions.
- **Recipes mutate the open scene:**
  - frame range and fps (`setup_scene`, `anim_lib.py:95-109`)
  - new Empties and cameras (`anim_lib.py:530-606`)
  - removal of DAMPED_TRACK and TRACK_TO constraints on the camera (`anim_lib.py:642-644`)
  - keys written onto the named subject (for example `turntable.py:74`)
  - `scene.render.motion_blur_shutter` (`product_drop.py:149`)

**Ruled out.** **VERIFIED** (grep of `scripts/`):
- no `bpy.ops` or `bpy.context` (only mentioned in docstrings)
- no subprocess or shell, no network, no `eval` or `exec`
- no runtime downloads, telemetry or credential handling
- no file writes: no `open()` calls

**Rendering.**
- Rendering happens only if the user adds `-a` (`README.md:106`).
- The docs show `bpy.ops.render.render(animation=True)` as an option (`references/bpy-api.md:405-408`); no script calls it.

**Residual risks.** **INTERPRETATION:**
- `sys.path.append` of the scripts folder lets a stray `anim_lib.py` elsewhere on the path shadow the real one.
- The recipes overwrite existing animation on objects named `Product`, `CAM*` and `Parts`. Run them only in a scratch `.blend`, never on a client file.
- In STARFRAME, rules 1, 3 and 5 still apply: no client paths, `nice -n 19`, blocking stage only.

## 5. Architecture summary

**VERIFIED:**
- `SKILL.md` holds the doctrine:
  - non-negotiables, `SKILL.md:16-26`
  - a 7-step workflow (hero frame first → lens and distance → beats → stepped blocking → spline → offset → prove), `SKILL.md:28-43`
  - quick-lookup tables, `SKILL.md:47-176`
  - a pre-render checklist, `SKILL.md:196-208`
- Six `references/*.md` files load on demand (`SKILL.md:210-219`).
- `scripts/anim_lib.py` is the shared core:
  - constants
  - F-curve plumbing that writes Bézier keys with explicit interpolation and handles
  - easing helpers
  - physics and lens maths
  - a rig builder: dolly → pan → tilt → shake → camera, with separate AIM and FOCUS Empties and Damped Track aim (`anim_lib.py:565-606`)
  - moves
  - verification samplers (`anim_lib.py:833-870`)
- Each of the five recipes has a CONFIG block at the top and a `build()` function.
- **Key design difference from STARFRAME:**
  - This library authors sparse keys and lets Blender's Bézier handles (AUTO_CLAMPED) shape the timing.
  - STARFRAME computes every frame and bakes LINEAR keys (`lib/starframe/bl.py:308-338`), so QC measures exactly what was designed.

---

## 6. Techniques

Format per entry: **id**, then source, purpose, use, camera, geometry, timing and easing, lighting and material, implementation, limitations and bugs.

### A-01 LENS-FRAME-SOLVE: distance or focal length for a target frame fill
- **Source:**
  - `scripts/anim_lib.py:426-467` (effective sensor height, distance and lens solvers)
  - `:725-734` (push-in start and end distances)
  - `:858-870` (check)
  - `README.md:139-144` (the 18 % bug story)
- **Accomplishes:** the camera distance, or the lens, that makes a subject of height H fill a fraction q of frame **height**. **VERIFIED.**
- **Formulas and defaults.** **VERIFIED:**
  - D = f·H / (q·s_v) (`:459`); lens = q·s_v·D / H (`:467`).
  - s_v is the *effective* vertical sensor size: sensor_width·res_y/res_x under HORIZONTAL fit. That is 20.25 mm for a 36 mm sensor at 16:9, not 24 mm (`:426-442`).
  - Defaults: hero fill q = 0.72 (60–80 % band, `:80`); detail 0.90 (`:81`); push-in start 0.55 (`:725`).
- **Worked numbers** (arith.): at 85 mm and 16:9, the hero distance is 5.83 H and the push start (q = 0.55) is 7.63 H.
- **When to use:** before animating. Choose distance for the depth ratios, then the lens for framing (`SKILL.md:31-34`).
- **Camera requirements:** perspective; `sensor_fit = "HORIZONTAL"` set explicitly (`set_camera`, `anim_lib.py:609-632`).
- **Geometry requirements:** subject height = world bounding-box Z extent (`:559-562`), so an upright subject. **VERIFIED.**
- **Limitations and bugs:**
  1. The solver assumes a flat subject facing the camera at distance D. Depth (the near face is closer) and camera tilt are ignored. `check_framing` calls itself "Rough" and measures to the object origin (`:861-866`). **VERIFIED.**
  2. `effective_sensor_height` treats every fit except VERTICAL as HORIZONTAL (`:439-442`). Blender's default AUTO fit uses the larger image dimension, so a portrait (9:16) frame under AUTO comes out wrong. Only cameras built by `set_camera` (which forces HORIZONTAL) are safe. **INTERPRETATION.**

### A-02 LENS-LOG-RAMP: perceptually even focal-length change
- **Source:** `scripts/anim_lib.py:517-523`; `references/forced-perspective.md:316-325`.
- **Accomplishes:** f(t) = f0·(f1/f0)^s(t), where s(t) is an eased 0→1 curve. Image scale is proportional to f, so a linear 24→120 mm ramp "feels fast at the start and crawls at the end"; the exponential ramp gives a constant *proportional* zoom rate. **VERIFIED.**
- **When to use:** any visible zoom, "reveal into wide", or "slow emotional compression" (a dolly back while lengthening the lens). Table at `forced-perspective.md:302-314`.
- **Camera requirements:** lens keyed on camera data. Lock the subject point and focus (`forced-perspective.md:327-337`).
- **Timing and easing:** s(t) is "smoothstep or eased F-curve" (`:322`).
- **Implementation:** a pure function. **No recipe calls it.** **VERIFIED** by grep: no call sites.
- **Limitations:**
  - It holds proportional zoom speed only for the lens. If the camera also moves, the on-screen scale rate is a product of both: (f/D)′ ≠ f′/D. **INTERPRETATION.**

### A-03 CAM-DOLLYZOOM: the Vertigo effect, keyed and driver versions
- **Source:**
  - `anim_lib.py:501-503`, `:737-764`
  - `recipes/dolly_zoom.py:34-114`
  - `references/forced-perspective.md:123-186`
- **Accomplishes:** holds the lock plane's screen size while camera distance changes, so the background reshapes. f(t) = f0·D(t)/D0. **VERIFIED** (`:503`).
- **Timing and easing.** **VERIFIED:**
  - Distance follows smoothstep s = 3t² − 2t³ (`:755`), sampled every frame (n = ceil(f_end − f_start), `:748-758`).
  - Both location and lens are keyed every frame, BEZIER with AUTO_CLAMPED handles (`:760-763`).
- **Defaults.** **VERIFIED** (`dolly_zoom.py:36-46`): 3 s; 24 mm at 1.2 m → 3.0 m. So f_end = 24·3/1.2 = 60 mm (arith.); premium-shallow f/3.2.
- **Driver variant** (`dolly_zoom.py:80-103`):
  - a `LOC_DIFF` variable gives the distance between dolly and aim
  - expression `max(14, min(200, 24·(d/1.2)))`, so the lens is clamped to 14–200 mm
- **Background effect** (`dolly_zoom.py:108-112`), R = D/(D+L), arith.:
  - L = 1 m: 0.545 → 0.750 (+38 %)
  - L = 5 m: 0.194 → 0.375 (+94 %)
- **Camera requirements:**
  - The dolly moves along the camera–lock-point line, aiming at the lock point.
  - Focus Empty on or near the lock plane (`forced-perspective.md:177-184`).
  - "Verify in screen space" (`:184`).
- **Geometry requirements:** a background with depth (≥ 2 planes), otherwise nothing changes. **INTERPRETATION.**
- **Limitations and bugs:**
  1. The KEYED path writes the dolly's world Y as −d (`anim_lib.py:757`) and starts the camera at x = 0 (`dolly_zoom.py:60`). This silently assumes the lock plane is at world x = 0, y = 0. A subject centred elsewhere breaks f/D. **VERIFIED** code path.
  2. The docstring says the lock plane is "the hero face, not the object origin" (`dolly_zoom.py:63-64`). The maths uses the dolly's distance from the world origin, and the aim is the bounding-box centre (`:65`). The hero face is not the plane being held. **VERIFIED.**
  3. The driver variant uses DISTANCE_START as D0 even when the real starting dolly-to-aim distance differs (any z or y offset). **VERIFIED** (`:99-101`).

### A-04 CAM-ORBIT: slow orbit and reveal arc on a pivot Empty
- **Source:**
  - `anim_lib.py:680-690` (orbit), `:545-556` (visual centre), `:41-48` (speeds)
  - `references/camera-moves.md:33-71`
  - `recipes/hero_reveal.py:94-104`
- **Accomplishes:** the dolly is parented to a pivot at the subject's *visual centre* (bounding-box centre lifted 10 % of height, `:545-556`; doc range 5–15 %), and the pivot's Euler Z is rotated. **VERIFIED.**
- **Speeds.** **VERIFIED:**
  - luxury 12°/s (36° in 3.0 s); inspection 8°/s; reveal 24°/s (60° in 2.5 s) (`:41-48`)
  - doc ranges: slow orbit 5–15°/s and 15–45° total; reveal arc 15–30°/s and 35–90° total (`camera-moves.md:33-71`)
- **Vertical component:**
  - 5–15° of elevation change so it doesn't read as "a lathe" (`camera-moves.md:49-51`).
  - In `hero_reveal`: pivot X −6° → 0° over the arc (`hero_reveal.py:98-100`). **VERIFIED.**
- **hero_reveal arc:** −45° → 0° from f(1.5) = 37 to f(4.0) − 8 = 89, i.e. 52 frames = 2.17 s ≈ 20.8°/s (arith.).
  - The docstring says 18°/s over 2.5 s (`hero_reveal.py:7`). The "end 6–12 frames before the cut" trim (`:92-94`) shortens the arc and speeds it up.
- **Easing:**
  - `profile="camera"` = BEZIER, `EASE_IN_OUT`, AUTO_CLAMPED, on two keys (`:273`). **VERIFIED.**
  - With only two keys and clamped flat end handles, this is a symmetric S, about smoothstep (peak velocity 1.5 × mean). **INTERPRETATION.**
  - Blender's `easing` field affects only the Sine…Elastic modes, so `EASE_IN_OUT` on a BEZIER key is a no-op. **INTERPRETATION** (Blender manual, F-curve keyframe properties; not tested here).
  - The docstring promises "end ease slightly longer than the start ease" (`anim_lib.py:265-266`). Two symmetric keys cannot produce that. **INTERPRETATION.**
- **Camera:** 85 mm, f/4.5 in `hero_reveal` (`:38-39`). DOF on (`set_camera`, `:625`).
- **Limitations:**
  - **The speeds are product-on-seamless norms.** Against STARFRAME's RED 7 s crossing rule at 85 mm (HFOV 23.91°, allowed 3.42°/s):
    - luxury 12°/s × 1.5 peak = 18°/s → crossing time 1.33 s
    - reveal 24°/s → 0.66 s
    - (arith.; HFOV = 2·atan(36/2f))
  - With an environment in frame, every preset fails CAM-CROSSING. **INTERPRETATION.**

### A-05 CAM-ARC-PUSH: arc plus push-in where the push has the longer tail
- **Source:**
  - `references/camera-moves.md:134-148`
  - `recipes/hero_reveal.py:123-133`
  - `references/cinematography.md:177-188`
- **Accomplishes:** "the standard hero reveal". Two curves on two parameters, not one blended motion. The push is "still *barely* closing when the rotation has already stopped". **VERIFIED.**
- **Numbers.** **VERIFIED:**
  - Generic: 2.5–4.5 s; 10–25°/s plus a 15–30 % distance reduction; orbit eased 15–20 % at each end (`camera-moves.md:136-148`).
  - `hero_reveal`:
    - orbit 25° from 8.0 s to 11.5 s (7.1°/s)
    - dolly from d_arc = 0.9·d_start (`:64`) to d_hero (fill 0.72) from 8.0 s to 12.0 s
    - so the push outlasts the rotation by 0.5 s = 12 frames (`:126-133`)
- **Implementation:** two separate `ease_move` key pairs (pivot Z rotation; dolly local Y).
- **Limitations:**
  - Both channels use the same symmetric profile and differ only in duration. **VERIFIED.**
  - A longer tail could also come from an asymmetric ease-out on the push. Not available here. **INTERPRETATION.**

### A-06 CAM-CRANE-AIM: crane with aim following 50–80 % of the rise (docs only)
- **Source:** `references/camera-moves.md:152-166`; `references/cinematography.md:125-126`.
- **Numbers.** **VERIFIED:**
  - 2–4 s; 0.15–0.5 product heights per second; 0.5–1.5 heights in total.
  - The aim target moves **50–80 % of the camera's vertical displacement**, with a 5–15° arc component.
  - Failure modes: at 0 % the product slides down the frame; at 100 % it is pinned and "reads as a zoom".
- **Implementation:** none. **VERIFIED**: no crane function in `anim_lib.py`.
- **When to use:** a monumental reveal of a hero object (emblem, sculpture). Not the horizon ascent. **INTERPRETATION.**

### A-07 CAM-PARALLAX-SLIDE
- **Source:**
  - `references/camera-moves.md:170-185`
  - `references/forced-perspective.md:117-119`
  - `recipes/hero_reveal.py:82-89`
- **Numbers.** **VERIFIED:**
  - 2–4 s; 0.1–0.35 frame widths per second; travel 10–50 % of the camera–product distance.
  - At least 3 depth planes.
  - Aim counter-slides 5–20 % of camera travel.
  - Long lenses need more travel; 24–50 mm gives stronger parallax per unit of travel.
  - `hero_reveal` hook: dolly X from −0.9·H to 0 over 0.8 s, Bézier (`:84-89`).
- **Bug: Damped Track rolls the camera.** **INTERPRETATION**, derived, not reproduced:
  - The camera's rest orientation is identity, looking down −Z (`anim_lib.py:584-596`), and it aims with DAMPED_TRACK (`:646-648`).
  - Damped Track applies the shortest swing from that rest pose. For a target at azimuth φ off the parent's +Y axis, the camera rolls by −φ.
  - In beat 1 the target sits atan(0.9 H / 7.63 H) = 6.7° off-axis (arith.), so frame 1 opens with about 6.7° of horizon roll, decaying to 0 by 0.8 s.
  - STARFRAME's own docs warn about this (`.claude/skills/cinematography/references/camera-moves.md`, §6). CAM-ROLL ≤ 0.5° would catch it.
- **Comparison:** STARFRAME's `dolly_track(aim_path=…)` already implements the partial counter-pan, aiming with `to_track_quat("-Z","Y")`, so roll stays 0.

### A-08 CAM-RACK-FOCUS: focus Empty moved between targets
- **Source:**
  - `anim_lib.py:767-796`
  - `references/camera-moves.md:189-206`
  - `recipes/hero_reveal.py:106-121`, `:142-144`
- **Accomplishes:** redirects attention between depth layers without a cut. Animating a focus Empty is preferred over `focus_distance`, because "the endpoints stay attached to geometry". **VERIFIED.**
- **Numbers.** **VERIFIED:**
  - Duration 0.6–1.5 s energetic, 1.5–3 s luxury.
  - Hold each sharp endpoint 8–12 frames (default `hold_frames = 10`).
  - Aperture f/1.8–2.8 (preset f/2.2, `:56`).
  - Curve: smoothstep or an asymmetric S, 20–30 % ease at each end. Focus should "leave the first subject decisively, travel fastest through the unusable middle, and land gently".
- **Implementation:** four keys per axis, `(f0−hold, A) (f0, A) (f1, B) (f1+hold, B)`, BEZIER, `EASE_IN_OUT`, AUTO_CLAMPED (`:784-795`).
- **Bugs:**
  1. **Unintended focus drift in `hero_reveal`.** **VERIFIED.**
     - The beat-4 rack ends on `hero_face` (`hero_reveal.py:120-121`, last key at f(7.2)+10 ≈ frame 184).
     - The final rack begins from `detail` (`:143`, first key at f(11.8)−6 ≈ frame 278).
     - Between them, the Bézier segment drags focus from the hero face to the detail over about 94 frames (3.9 s) during the build-to-hero, then racks back. Focus moves twice where the docstring intends one landing ("Focus lands last of all", `:142`).
  2. The curve is symmetric, which the doc itself calls a waste of screen time on a blurry midpoint (`camera-moves.md:199-201`). **INTERPRETATION.**
- **Render cost:** shallow DOF raises noise per sample on Cycles CPU. **INTERPRETATION**; measure with `render_bench.py` before adopting.

### A-09 CAM-TURNTABLE-SEAM: loop with no duplicate frame
- **Source:**
  - `anim_lib.py:693-710`
  - `recipes/turntable.py:1-94`
  - `references/camera-moves.md:75-94`
  - `references/blender-fcurves.md:335-336`
- **Accomplishes:** a seamless 360° loop. **VERIFIED:**
  - Key 0° at f_start and 360°·revolutions at f_start + duration·fps.
  - LINEAR interpolation, VECTOR handles, LINEAR extrapolation.
  - Render f_start … f_start + N − 1. Keying 360° at frame N would duplicate frame 1 and hitch on every repeat.
- **Numbers.** **VERIFIED:**
  - 12 s = 288 frames (30°/s, "catalog"); 8 s = 45°/s (`turntable.py:11-13`).
  - The product spins by default; the camera holds (`:39`). Packshot f/9; fill 0.68 (`:42-44`).
  - For beauty work, "do NOT use a full revolution — show 30–120°", eased (`turntable.py:15-16`, `:79-85`).
- **Bug: the subject's own angle is discarded.** **VERIFIED.**
  - Keys are absolute: `(f_start, 0.0)` (`anim_lib.py:705`).
  - Spinning the product overwrites its existing Z rotation (its hero angle); the partial variant does the same (`start_deg = 0`).
- **Fractional seam frame.** If duration·fps is not an integer, the seam key lands between frames. **INTERPRETATION.**
- **STARFRAME relevance:** the Director has said "Avoid generic spinning logos" (STARBOY audit, cited in `.claude/skills/cinematography/references/camera-moves.md` §2). Useful only as an internal inspection turntable (designed back, bevel highlights), never in an ident. **INTERPRETATION.**

### A-10 MOT-OVERSHOOT-TEMPLATE: keyed overshoot and settle
- **Source:**
  - `anim_lib.py:62-67`, `:286-311`
  - `SKILL.md:161-168`
  - `references/motion-principles.md:238-261`
- **Numbers.** **VERIFIED.** Values are multiples of the travel; frames are offsets at 24 fps, rescaled by fps/24.

  | Feel | Overshoot | Undershoot | Key frames (start, over, under, settle) |
  |---|---|---|---|
  | snappy | 1.08 | 0.98 | 0, 6, 9, 13 |
  | prop | 1.05 | 0.985 | 0, 12, 16, 22 |
  | heavy | 1.025 | 0.995 | 0, 16, 22, 32 |
  | camera | 1.01 | 0.998 | 0, 18, 23, 30 |

  The docs also list "light springy" (110–120 % → 92–97 % → 102–105 %, keys 0, 8, 12, 16, 22) without code.
- **Implementation:** four Bézier keys, AUTO_CLAMPED (clamped extrema give a flat tangent at the peak).
- **Inconsistency.** **VERIFIED:** the `camera` preset overshoots 1 %, but `SKILL.md:22` and `camera-moves.md:240-241` cap camera settle at 0.5 % of travel.
- **Limitation:** overshoot in a key-shaped settle has no physical parameters (ω, ζ), so it cannot be measured against a target the way a spring can. **INTERPRETATION.**

### A-11 MOT-BALLISTIC-DROP: sampled free fall, impact, rigid settle
- **Source:**
  - `anim_lib.py:340-385`
  - `recipes/product_drop.py:61-170`
  - `references/motion-principles.md:178-208`, `:263-273`
- **Numbers.** **VERIFIED:**
  - t = √(2h/g), g = 9.81.
  - Free-fall frames at 24 fps: 0.25 m = 5.42; 0.5 m = 7.66; 1 m = 10.84; 2 m = 15.33.
  - Per-frame gaps 1 : 3 : 5 : 7 : 9.
  - The fall is sampled per frame with BEZIER, AUTO_CLAMPED (`:377-385`).
- **Rigid settle** (no scaling of rigid shells) (`product_drop.py:105-119`):
  - bounce = 1.5 % of height (×2 for "snappy")
  - for "prop": keys at C, C+4.8 (bounce), C+9.6 (0.15·bounce), C+22 (rest)
- **Compliant part** (`:87-104`): Z −12 % and XY +6 % at C+2; Z 1.02 at C+6; rest at C+12.
- **Bug: "break the handle at contact" does not break it.** **INTERPRETATION.**
  - The code sets the contact key's handle types to FREE (`:121-128`) but leaves the handle positions where AUTO_CLAMPED put them. The contact is a local minimum, so those handles are flat.
  - The fall therefore eases to zero velocity in its last sub-frame segment instead of hitting at speed. Changing the type does not move the handles.
- **Bug in follow-through.** **VERIFIED.**
  - `follow_through` (`anim_lib.py:799-826`) copies the *driver's* absolute values, scaled toward the driver's first key, onto the follower's `location`.
  - The follower is placed at the driver's coordinates, not offset from its own rest. With `amplitude = 0.55` (`product_drop.py:138-139`) it travels only 55 % of the drop and never lands.

### A-12 MOT-EXPLODED-ASSEMBLY: staggered radial explode or assemble
- **Source:** `recipes/exploded_view.py:1-171`.
- **Numbers.** **VERIFIED:**
  - Each part's direction = its origin minus the mean of all part origins. Out position = home + offset × 1.8 (`:72-90`).
  - Order by offset length: OUTWARD = largest first (`:92`).
  - Starts: frame_start + 4 + i·5 frames (stagger 5; "3–8 readable", `:42`, `:99`).
  - Explode: 1.2 s, `camera` profile (`:111-115`).
  - Assemble (`REVERSE`): `overshoot` template, "heavy" if the offset > 0.5 scene units, else "prop" (`:104-110`).
  - Secondary tumble: ±8° alternating sign per part, starting 2 frames after translation (`:119-127`).
  - Final hold: 2 s after the last arrival (`:133-138`).
  - Camera: 35 mm, f/5.6, framed on spread = max offset × 1.8 × 2.2 at fill 0.75, raised 0.25·spread, with a 20° counter-orbit (−10° → +10°) over the whole shot (`:141-156`).
- **Bugs and limitations:**
  1. **Parented parts land in the wrong place.** Home is read from `matrix_world.translation` (`:79`) but keyed into local `location` (`:109`, `:114`). **VERIFIED.**
  2. **Assembly overshoot passes the seat.** The prop template travels 105 % of the distance, so a part passes its seat by 5 % of travel = 9 % of its centre offset (heavy: 4.5 %) toward the assembly centre (arith., `EXPLODE_DISTANCE` 1.8). That is interpenetration unless there is clearance. **INTERPRETATION.**
  3. `MOVE_DURATION_S` is ignored when `REVERSE = True`. Arrival time comes from the template (22 or 32 frames). **VERIFIED.**
  4. `REVERSE` keeps OUTWARD order, so outer shells seat before inner parts. **INTERPRETATION**: physically backwards.
  5. The weight threshold is 0.5 absolute scene units, which is scale-dependent. **VERIFIED.**

### A-13 MOT-ARRIVAL-STAGGER: the hero moment as a sequence of arrivals
- **Source:**
  - `SKILL.md:24`, `:203-204`, `:208`
  - `references/cinematography.md:187-199`
  - `references/camera-moves.md:237-260`
  - `recipes/hero_reveal.py:123-152`
- **Rule.** **VERIFIED:**
  - Order: camera begins → product follows → highlight travels → focus lands → hold.
  - Offsets 3–8 frames; "nothing starts or stops on exactly the same frame".
  - Moves end 6–12 frames before the cut.
  - Hero hold at least 1 s; final lock-up 1.5–3 s.
- **In `hero_reveal`** (arith.):

  | Event | Time | Frame | Gap to next |
  |---|---|---|---|
  | orbit stops | 11.5 s | 277 | 12 f |
  | push stops | 12.0 s | 289 | 4.8 f |
  | product 10° turn stops | 12.2 s | 293.8 | 7.2 f |
  | focus lands | 12.5 s | 301 | — |

  The hold then runs 2.5 s, to 15.0 s.

### A-14 FRAME-COMPOSITION: numeric framing targets
- **Source:** `SKILL.md:102-121`; `references/cinematography.md:90-133`.
- **Numbers.** **VERIFIED:**

  | Target | Value |
  |---|---|
  | Hero size | 60–80 % of frame height |
  | Detail insert | 70–110 % of frame height |
  | Headroom | 5–10 % above; 4–8 % below |
  | Copy space | 30–45 % of frame width, decided before animating |
  | Symmetric centre | within 1–2 %; verticals level within 0.2–0.5° |
  | Dynamic asymmetry | centre at 35–42 % or 58–65 % of width |
  | Lead room | 10–25 % |
  | Safe margins | logo ≥ 5 % from edges, copy about 10 % |
  | Overscan | 10–15 % |

  Typical progression: asymmetric during the reveal, symmetric at the hero frame.

### A-15 SUBJ-SCALE-RATE: push-in speed as frame-height growth
- **Source:** `references/camera-moves.md:98-130`.
- **Numbers.** **VERIFIED:**
  - Slow push-in: 3–6 s; +3–8 % of frame height per second; arrive at 65–80 %; hold 0.5–1.5 s.
  - Dolly-in: 2–4 s; 5–20 % of the start distance per second; final image-size increase 15–40 %.
  - Monotonic cubic S: 15–25 % accelerating, 50–70 % near-constant, 15–30 % decelerating. The end ease is longer than the start ease.
  - "If you animate `lens` instead, you get a crop, not a move" (`:106-107`).

### A-16 NET-APPARENT-ROTATION: camera orbit and product turn compose
- **Source:** `references/camera-moves.md:264-276`; `references/cinematography.md:154-156`.
- **Rule.** **VERIFIED:**
  - Product rotation: 2–4 s; 10–30°/s; 20–60° in total; eased more decisively than the camera.
  - Never rotate product and camera equally in opposite directions: reflections and background parallax then "describe contradictory motions".
  - Compute the net apparent motion, which can cancel to a dead frame or double.
- **Implementation:** guidance only; no code. **VERIFIED.**

### A-17 SHUTTER-PER-BEAT
- **Source:** `SKILL.md:174-176`; `references/motion-principles.md:344-371`.
- **Numbers.** **VERIFIED:**
  - 180° is the baseline (1/48 s at 24 fps; blur = 50 % of per-frame travel).
  - 90–144° when engraved detail must stay legible.
  - 216–270° for speed.
  - "Blur never fixes a wrong motion path."

### A-18 FORCED-PERSPECTIVE and near-feature exaggeration
- **Source:**
  - `anim_lib.py:480-514`
  - `references/forced-perspective.md:40-81`, `:222-272`, `:279-298`
- **Numbers.** **VERIFIED:**
  - E = D/(D−δ). Examples: 2000/100 mm → 1.053; 600/100 → 1.20; 250/100 → 1.667.
  - Background ratio R = D/(D+L).
  - Size matching: Z2 = Z1·H2/H1. A 0.25 m stand-in for a 2 m object must be 8× closer.
  - Heroic lens bands: 14–24 mm extreme; 24–35 mm conventional; 50–100 mm natural; 85–135 mm compressed portrait.
  - No-parallax point: rotate the Blender camera about its own origin for a pure pan.

### A-19 RIG-HYGIENE
- **Source:**
  - `anim_lib.py:141-171` (shared-action split)
  - `references/bpy-api.md:412-422` (headless traps)
  - `references/blender-fcurves.md:91-104` (`auto_smoothing`)
- **Notes.** **VERIFIED:**
  - If an action's `users > 1`, the library copies it before writing. Otherwise keys for one object "land on the other's curves, and nothing raises".
  - Use `scene.frame_set` rather than `frame_current`.
  - Call `fc.update()` after `{"FAST"}` inserts.
  - Pass driver inputs as variables, not data lookups inside the expression.

---

## 7. Comparison with what STARFRAME already has

STARFRAME files checked:
- `.claude/skills/cinematography/scripts/camera_rigs.py`
- `.claude/skills/cinematography/scripts/camera_qc.py`
- `.claude/skills/cinematography/references/camera-moves.md`
- `.claude/skills/animation-motion/scripts/motion_plan.py`
- `.claude/skills/animation-motion/scripts/motion_qc.py` (lines 60-110)
- `lib/starframe/bl.py` (bake, lines 308-338)
- `lib/starframe/motion.py` (lines 112-126 and 215-245)
- `lib/starframe/easing.py` (lines 194-212 and 341-350)
- headers of `lettering.py`, `logo_to_3d.py` and `emblem_builder.py`

| Technique | Verdict | Reason |
|---|---|---|
| A-01 framing solver | **Gap, worth adapting (small)** | `logo_to_3d.lockup_distance` solves width for the lock-up only (d = W·lens/sensor, `logo_to_3d.py:66-67`). No fill-fraction helper for hero objects at other beats. `motion.py:275-276` already handles the vertical sensor correctly for measurement. |
| A-02 log lens ramp | **Gap, worth adapting** | `bl.bake` can key a per-frame `lens` (`bl.py:331-333`), but every rig takes one constant `lens` (`camera_rigs.py:105-106`, `:126-127`, `:157-158`). `camera_qc` already uses the per-frame lens for crossing time (`motion.py:119-123`), so a lens ramp would be measured correctly. |
| A-03 dolly zoom | **Gap, worth adapting** | STARFRAME documents the formula (`camera-moves.md` §7) but has no rig. Re-implement as a baked plan, not a driver. Fix the repo's lock-plane and offset bugs. |
| A-04 orbit | **Already have** | `camera_rigs.orbit`: min-jerk or cruise, height ramp, `radius_end`, `aim_offset`. The speed budget comes from crossing time. Adopt only the planning defaults: pivot 5–15 % above the bounding-box centre, 5–15° elevation change. Do not adopt the deg/s presets (A-04 limitations). |
| A-05 arc + push with longer push tail | **Gap, worth adapting** | `orbit()` drives angle, radius and height from one timing value t (`camera_rigs.py:119-122`). The push cannot outlast the rotation. `crane_ascent` already has per-channel (curve, start_frac, end_frac) windows (`:134`, `:147-154`); apply the same pattern to `orbit`. |
| A-06 crane with aim follow | **Gap (small)** | `crane_ascent` drives pitch directly (built for horizon ascents). It has no "aim follows 50–80 % of rise" option for hero-object cranes. |
| A-07 parallax slide, counter-pan | **Already have** | `dolly_track(aim_path=…)`, roll-free aiming. CAM-ROLL would catch the repo's Damped Track roll. |
| A-08 rack focus | **Gap, worth adapting** | No DOF or focus channel in `bl.bake` or the rigs. Must be costed on Cycles CPU first. |
| A-09 turntable seam | **Gap (minor, internal only)** | No turntable function. `demo_metal_emblem.py:53` does a ±10° eased turn. Use a seamless 360° only as an inspection tool, never in an ident. |
| A-10 overshoot templates | **Already have (better)** | `motion_plan.arrival` (spring, ω 14, ζ 0.5) and `easing.spring_for(overshoot, settle_seconds)` are parametric and measurable. Use the repo's table only as calibration targets. |
| A-11 ballistic drop | **Already have** | Contact-and-settle uses `ease_in_power` p = 2 (constant acceleration), with penetration and hover checks. Small gap: scale-aware duration t = √(2h/g). |
| A-12 exploded / assembly | **Partly have** | `lettering.py` solves letters backward from the lock-up; `motion_plan.stagger` supports accelerando; MOT-CLEARANCE would catch the seat overshoot. Gap: automatic radial directions and radius ordering for multi-part emblems (tiers, rings). |
| A-13 arrival stagger | **Partly have** | MOT-ORDER checks the *order* of object settle frames (`motion_qc.py:81-84`). It checks no minimum gap, and camera and focus are not included. |
| A-14 composition numbers | **Gap (QC)** | SUBJ-IN-SAFE tests only the projected *centre* in a 90 % box (`motion.py:215-245`). No bounding-box fill or headroom test. |
| A-15 scale rate | **Gap (QC)** | CAM-CROSSING is rotation-only; a push or zoom reports nothing. |
| A-16 net apparent rotation | **Gap (QC)** | No metric for the subject's rotation relative to the camera. |
| A-17 shutter per beat | **Minor gap** | Stages fix the shutter at 0.5 (180°, `bl.py:492`). A per-shot override for engraved or lettering beats would need a measured comparison first. |
| A-18 near-feature E | **Already have (lock-up)** | `logo_to_3d.ray_align` makes the lock-up silhouette exact at any lens. E = D/(D−δ) is a planning number for approach beats only. |
| A-19 rig hygiene | **Already have** | Per-frame LINEAR bake avoids handle overshoot. Worth a one-line lesson: duplicated objects can share an action. |
| Repo's whole "Bézier handles shape timing" approach | **Not useful** | STARFRAME's per-frame plan is measurable and deterministic. Several of the repo's bugs (A-04, A-08, A-11) come from relying on handle and `easing` semantics. |

## 8. Verdict

**Adopt the ideas; re-implement in STARFRAME style; do not import or install the skill.** It is MIT-licensed, so small pure functions could be copied with the notice. Re-implementing as baked plans is better and avoids the repo's handle-semantics bugs.

Re-implement, in priority order:

1. **Lens ramp in every rig.**
   - Change `lens=` to accept `(f0, f1)` plus a timing curve.
   - Interpolate logarithmically: f = f0·(f1/f0)^curve(t).
   - Bake per frame through the existing `"lens"` key.
   - Re-run CAM-CROSSING afterwards; it already uses the per-frame lens.
2. **`dolly_zoom(cam, lock_point, d0, d1, f0, frames, timing="min_jerk")`.**
   - Measure D as the real camera-to-lock-point distance along the aim line, not world Y.
   - lens = f0·D/d0.
   - Lock point = the hero face, not the object origin.
   - Proving check: the lock plane's projected height stays constant within 0.5 % across the move.
3. **Per-channel timing windows in `orbit()`**, `angle=(curve, s, e)`, `radius=…`, `height=…`, as `crane_ascent` already does.
   - Arc + push default from A-05: angle window [0, 0.875], radius window [0, 1.0] (3.5 s vs 4.0 s).
   - Angle 10–25°/s only if CAM-CROSSING still passes; otherwise slower.
4. **Crane aim-follow option:** aim_z(t) = aim0_z + k·(cam_z(t) − cam0_z), with k = 0.5–0.8 (default 0.65), plus a 5–15° arc via `via`.
5. **Focus channel.**
   - `bl.bake` gets a `"focus"` entry: `focus_distance` keyed per frame, measured along the view axis to a focus point.
   - New `rack_focus` plan:
     - hold endpoints 8–12 frames
     - 0.6–1.5 s (energetic) or 1.5–3 s (luxury)
     - asymmetric curve: fast departure, gentle landing, e.g. `easing.cubic_bezier`
   - Run `render_bench.py` at the motion stage before any use (Cycles CPU noise with DOF).
6. **New QC checks** in `camera_qc` / `motion_qc`:
   - **SUBJ-FILL:** projected bounding-box height at the hero frame 0.60–0.80; headroom 0.05–0.10.
   - **SUBJ-SCALE-RATE:** push-in growth +3–8 % of frame height per second.
   - **ARRIVAL-STAGGER:** extend MOT-ORDER with a minimum gap of 3 frames, and include camera stop and focus land.
   - **NET-APPARENT-ROT:** the subject's yaw rate in camera space has no sign reversal and no dead frame unless intended.
7. **`distance_for_fill(size, lens, fill, res, axis)`** helper using the effective sensor dimension. Handle AUTO fit for portrait frames correctly.
8. **Radial assembly helper** for multi-part emblems.
   - Direction = part bounding-box centre − assembly centre, converted into parent space.
   - Inward-first order when assembling.
   - Arrivals through `motion_plan.arrival` with no overshoot along the insertion axis.
   - ±8° alternating tumble lagging translation by 2 frames.
   - Prove with MOT-CLEARANCE and MOT-FINAL-POS.
9. **`turntable_inspect`** (internal look-dev only): exact per-frame angle 360·(f−1)/N, LINEAR bake. Test that frame N+1 ≡ frame 1 and that no frame is duplicated.

Ignore:
- the deg/s orbit presets (they fail the RED rule wherever there is an environment)
- the keyed overshoot templates (already superseded)
- `follow_through` (buggy)
- the 10/15/20 s product-film beat tables (product films, not idents; STARFRAME's `cinematic-ident` archetypes apply)
