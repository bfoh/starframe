# Camera moves: dolly/track, orbit, crane, pan speed, eased ends, roll, lens

Every STARFRAME camera move is a computed plan (`scripts/camera_rigs.py`), baked to LINEAR keys on every frame, exported to `track.json` and measured by `scripts/camera_qc.py` before anything is rendered.
Two numbers decide most moves: the crossing time (RED: at least 7 s per image width at 24 fps / 180°) and the end speeds (at most 2 % of peak).
A camera_qc PASS proves the plan is smooth and slow enough. It does not prove the shot is good. Only the Director, watching at normal speed, decides that.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `camera_qc.py`)
>
> | Demo | Setup | Min crossing | Result |
> |---|---|---|---|
> | `demo_dolly_track.py` good | 120 f, 32 mm, aim path | 7.475 s | PASS |
> | `demo_dolly_track.py --opt variant=fast` | 72 f, 35 mm, fixed aim | 1.064 s | fails the RED 7 s rule (CAM-CROSSING is a WARN) |
> | `demo_orbit.py` good | 120 f, 32 mm, 28° cruise | 7.592 s | PASS |
> | `demo_orbit.py --opt variant=fast` | 100° in 3 s, 50 mm | 0.62 s | fails the 7 s rule |
> | `demo_horizon_ascent.py` | 120 f, crane (0,−20,1.7)→(0,120,240) via (0,10,40), pitch 1°→−9° | 9.52 s | PASS, horizon monotonic upward |
> | suite `orbit_controlled` (neutral set) | 120 f, 28 mm, r 7.0→6.3, −112°→−84°, cruise | 8.49 s | PASS |
> | suite `crane_ascent` (neutral set) | 144 f, 28 mm, (0,−12,0.6)→(0,−9.5,6.5), pitch +4°→−20°, tilt 0.06–0.94 | 7.63 s | PASS, horizon monotonic upward (the same move over 120 f measured 5.41 s: WARN) |
>
> New rigs solved from the picture (`scripts/shot_rigs.py`) have their own recipes: [dolly-in-to-framing.md](dolly-in-to-framing.md), [truck-alongside.md](truck-alongside.md), [closeup-reveal.md](closeup-reveal.md), [handoff-and-connected-cuts.md](handoff-and-connected-cuts.md).
>
> Detector lessons: a global MAD spike detector flagged normal ease ramps, so camera_qc now uses `motion.local_spikes` (k 3, gap 2). gap = 3 flagged smooth 14-frame oscillations. A "lock pulse" with an acceleration step was a genuine kick and was fixed with a C2 bump, −0.015·64·x³(1−x)³.

## Shared workflow (all sections)

```bash
# 1. build + bake + export OUT/track.json and OUT/scene.blend. Takes seconds, with no render (--render 0 is the default)
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_orbit.py -- --out OUT
# 2. measure the plan
python3 ${CLAUDE_SKILL_DIR}/scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends --subject Emblem
# 3. only then a motion preview (480x270, 12 spp, 180° blur)
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_orbit.py -- --out OUT --render 1 --stage motion
```
- Outputs: `qc_camera.md/.json` (the checks), `qc_camera_curves.png` (speed, acceleration, jerk, view deg/s) and `qc_camera_metrics.json`.
- Render stages (`lib/starframe/bl.py` STAGES):

  | Stage | Resolution | Samples | Notes |
  |---|---|---|---|
  | blocking | 320×180 | 4 spp | clay, no blur |
  | motion | 480×270 | 12 spp | blur on, shutter 0.5 |
  | lookdev | 960×540 | 96 spp | stills only |
  | final | 1920×1080 | 256 spp | needs a Director approval recorded in `$SF_GATES` gates.json |

  `set_stage` refuses any render of 1920 px or more without that approval.
- Using the rigs in your own scene: put `lib/` on `sys.path` as the rig docstring shows, then `import camera_rigs as R`. Make the camera with `bl.add_camera(name="Camera", lens=35.0, location=(0,-10,2), target=(0,0,1), sensor=36.0, clip_end=5000)`, call a rig, then call `bl.export_track(path, ["Camera", "Hero"], frames)`.
- Every rig calls `bl.bake`, which writes LINEAR keys. Bézier auto handles (SOURCES A7) never re-interpret the timing curve.

## 1. Dolly / tracking move with parallax

- **Principle:** a lateral move reads as 3D only through parallax between layers at different depths (foreground, hero, background).
  - Hold a constant operator speed (a cruise profile) along an arc-length path.
  - Let the hero drift a little across the frame instead of whipping the aim to pin it to the centre.
- **When to use:** revealing a set, passing the hero, or establishing geography before a cut.
  - Vocabulary (C4): tracking follows or moves alongside; trucking moves left or right; a dolly moves toward or away; a pan pivots in place and is not a track.
- **Steps:**
  1. Stage at least three depth layers. The demo uses pillar rows at y = ±3.2, the hero at 0 and a wall at y = 9.
  2. Call `R.dolly_track(cam, path_pts, frames, aim_point=None, aim_path=None, aim_fn=None, timing="cruise", ramp=(0.25, 0.25), aim_lag_s=0.0, lens=None, roll_deg=0.0)`.
     - Path points go through centripetal Catmull-Rom (`easing.catmull_rom`, alpha 0.5) and `ArcLengthPath`. Unevenly spaced points therefore do not make the camera surge.
  3. Aim:
     - Prefer `aim_path`, where the aim slides with the camera (a partial pan), over a fixed `aim_point` (a full pan, which whips).
     - Use `aim_fn(frame)` for a moving subject.
     - `aim_lag_s > 0` adds operator lag (`smooth_follow`: a critically damped follow with ω = 4/lag_s).
  4. Values from the good demo:
     - path (−5.2,−8.4,1.55) → (−1.0,−8.9,1.62) → (4.6,−8.3,1.72);
     - `aim_path=[(-3,0,1.5),(2.8,0,1.55)]`;
     - 32 mm, `ramp=(0.3,0.3)`, 120 frames.
- **Scripts:** `camera_rigs.dolly_track`, `smooth_follow`; `easing.cruise_profile`, `catmull_rom`, `ArcLengthPath`; `examples/demo_dolly_track.py` (`--opt variant=fast` is the failure kept on purpose).
- **References:**
  - SOURCES C4, Tracking shot (Wikipedia), https://en.wikipedia.org/wiki/Tracking_shot (version n/a).
  - SOURCES C8, Follow Path Constraint, https://docs.blender.org/manual/en/3.6/animation/constraints/relationship/follow_path.html (Blender 3.6). This is the constraint alternative: key the curve's Evaluation Time.
  - SOURCES C1, RED panning speed (below).
- **Common mistakes:**
  - A fixed aim on a long truck makes a whip pan past the background. The fast demo trucks 15 m in 3 s: crossing time 1.064 s.
  - A weighted follow of several subjects hunts. STARBOY: "Weighted 'follow what's alive' cameras hunt when events overlap" (`audit/STARBOY_AUDIT.md:223`). Use one aim path, or `smooth_follow` with lag.
  - The path can run through set geometry. In STARBOY, frame 300 went black when the camera passed through a trunk (`audit/STARBOY_AUDIT.md:225`). camera_qc has no collision check, so scrub the blocking render.
  - The camera can leave the subject. In the HOME MADE v1 S04 shot the camera turned to an empty compound for 0.4 s (f284–292), and the story hinge happened off screen (`audit/HOMEMADE_AUDIT.md:215`, `:142`). SUBJ-IN-FRAME catches this when the subject is exported.
- **How to test:** `camera_qc.py … --ease-ends --subject NAME`.
  - CAM-ACCEL-KICK, CAM-JERK-KICK and CAM-ANG-KICK must be empty.
  - CAM-ROLL ≤ 0.5°; CAM-EASE-ENDS-START and CAM-EASE-ENDS-END ≤ 0.02 of peak speed; CAM-CROSSING ≥ 7.0 s (WARN).
  - SUBJ-IN-FRAME and SUBJ-IN-SAFE (the 90 % box) must be empty.
  - CAM-CROSSING is rotation-only (HFOV ÷ the view's angular speed). A pure truck with a constant view direction reports no crossing time, however fast the foreground passes. List the depth layers with `--static NAME ...`: PARALLAX-CROSSING (WARN) measures their screen speed on the plan (see `truck-alongside.md`). For the pixels, also run `video_motion.py` on the motion render (see section 4).
- **Needs Director approval:** whether the parallax reads, whether the hero holds attention, and whether the speed feels operated or mechanical. Judge at normal speed, with blur.

## 2. Orbit

- **Principle:** an orbit reveals form.
  - Start and land at rest, rise slightly so the top planes catch light, and close in a little so the move has intent.
  - Keep the horizon level and the hero inside the safe box.
  - Set the speed from the crossing time, not from degrees.
- **When to use:** introducing a hero, or a reveal of a sculpture. Avoid it for the lock-up: "Avoid generic spinning logos" (STARBOY Director, `audit/STARBOY_AUDIT.md:120`).
- **Steps:**
  1. Call `R.orbit(cam, center, radius, start_deg, end_deg, frames, height=(1.5, 1.5), timing="min_jerk", aim_offset=(0,0,0), radius_end=None, lens=None)`.
     - Good demo: centre (0,0,1.55), radius 5.2 → 4.7, −112° → −84° (28°), height 0 → 0.55, `timing="cruise"`, 32 mm, 120 frames.
     - `orbit()` passes no ramp, so "cruise" uses (0.25, 0.25).
  2. Budget before baking. Peak view rate ≈ (total angle ÷ duration) × peak factor, and it must stay at or below HFOV/7.
     - Peak factors (computed from `easing.py`): min_jerk 1.875, cruise(0.25,0.25) 1.333, cruise(0.3,0.3) 1.429, smoothstep 1.5.
     - Good demo: 28°/5 s × 1.333 = 7.5°/s against 8.39°/s allowed at 32 mm. That predicts 7.9 s; 7.592 s was measured, because the radius and height changes add rotation.
     - Fast demo: 100°/3 s × 1.875 = 62.5°/s at 50 mm (HFOV 39.6°). That predicts 0.63 s; 0.62 s was measured.
- **Scripts:** `camera_rigs.orbit`; `examples/demo_orbit.py`. Its header still describes the fast 100°/3 s move; the good variant is in the code.
- **References:**
  - SOURCES C9, Track To Constraint, https://docs.blender.org/manual/en/3.6/animation/constraints/tracking/track_to.html (Blender 3.6). This is the constraint alternative for the aim.
  - SOURCES C1.
- **Common mistakes:**
  - STARBOY's ring orbit turned "about 10° per frame of rotation … with no motion blur". That is 240°/s (`audit/STARBOY_AUDIT.md:157`).
  - "The orbit is a flat carousel in the screen plane" (`audit/STARBOY_AUDIT.md:170`). Subjects circling in the picture plane never pass in front of or behind the hero, so the move adds no depth.
- **How to test:** as in section 1, with `--subject`.
- **Needs Director approval:** whether the turn reveals form or just spins, and whether it strobes. Strobing can only be judged at playback with blur; STARBOY left it open as "needs playback" (`audit/STARBOY_AUDIT.md:700`).

## 3. Crane (rise / lower)

- **Principle:** a vertical move with separately timed rise and tilt. The tilt finishes before the rise lands, so the shot settles on a composed frame. The full recipe is in `horizon-cloud-ascension.md`.
- **When to use:** reveals of scale (C5: "the rising pull-back reveal"), ascents and descents.
- **Steps:** `R.crane_ascent(cam, frames, start, end, pitch_deg=(0.0, 8.0), yaw_deg=0.0, rise=("min_jerk", 0.10, 1.00), tilt=("min_jerk", 0.0, 0.80), via=None, lens=None)`.
  - `rise` and `tilt` are each (curve, start_frac, end_frac).
  - Pitch is positive upward. Roll is always 0.
  - `via` adds intermediate points, so the camera moves on an arc instead of a straight lift.
- **Scripts:** `camera_rigs.crane_ascent`; `examples/demo_horizon_ascent.py`.
- **References:** SOURCES C5, Crane shot (Wikipedia), https://en.wikipedia.org/wiki/Crane_shot (n/a).
- **Common mistakes:** STARBOY's B04 crane moved "about 41 m/s at the plan's scale", and the AI's own camera check did not catch it (`audit/STARBOY_AUDIT.md:155`). camera_qc has no absolute speed limit and only prints max speed in its notes. Convert that number to real m/s using your scene scale and judge it.
- **How to test:** `camera_qc.py … --ease-ends --horizon up|down` (HORIZON-MONO, HORIZON-VISIBLE).
- **Needs Director approval:** whether the rise reads as rising, not as a zoom.

## 4. Pan-speed rule (crossing time)

- **Principle:** "pan no faster than a full image width every seven seconds", assuming 24 fps and a 180° shutter (C1).
  - RED calls it a starting point, not a hard limit.
  - Longer lenses need slower rotation, and high-contrast scenes strobe more.
  - Swish pans are exempt.
- **Allowed rotation** (derived: HFOV/7 for a 36 mm-wide sensor; divide by 24 for degrees per frame):

  | Lens (mm) | 24 | 28 | 32 | 35 | 40 | 50 | 85 | 135 |
  |---|---|---|---|---|---|---|---|---|
  | Max °/s | 10.5 | 9.35 | 8.39 | 7.78 | 6.92 | 5.66 | 3.42 | 2.17 |

  In pixel terms the rule is 14.3 % of frame width per second (`video_motion.py`).
- **Tilts:** camera_qc divides HFOV by the angular speed for any rotation direction. For a tilt it is the frame *height* that crosses, and a 16:9 VFOV is 39.8° at 28 mm. Applying 7 s to the height (5.68°/s at 28 mm) is a stricter reading (practice note, unsourced).
- **Audit cases converted** (derived):
  - STARBOY: B06 hairpin 29.2°/frame ≈ 700°/s (`audit/STARBOY_AUDIT.md:158`); B10 tilt 3.5–4°/frame ≈ 84–96°/s; B13 whip 4–6°/frame (`:224`).
  - HOME MADE v2: the CG camera starts with a 56.1°/s turn, 114 %W/s, eight times the rule. v1's own target, "75-85 %W/s 'floating pan' peak", was already 5–6 times the rule (`audit/HOMEMADE_AUDIT.md:201`).
- **Motion blur:** 180° ≈ 1/48 s at 24 fps (C2). Cycles Shutter is measured in frames, so 180° = 0.5 (C12). The `motion`, `lookdev` and `final` stages set `motion_blur_shutter = 0.5`. STARBOY rendered with no blur at all (`audit/STARBOY_AUDIT.md:159`), so fast moves stepped.
- **References:**
  - SOURCES C1, RED "Panning Speed Best Practices", https://www.reddigitalcinema.com/red-101/camera-panning-speed (camera-agnostic, 24 fps/180°).
  - SOURCES C2, https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial.
  - SOURCES C12, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html (Blender 3.6).
  - The ASC Manual's panning tables are UNVERIFIED (SOURCES §1). Do not quote them.
- **How to test:**
  - On the plan: CAM-CROSSING (WARN, ≥ 7.0 s; `--min-crossing` tightens it).
  - On pixels: `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/video_motion.py 'OUT/frames/f%04d.png' --out OUT/qc_video --seq-fps 24` gives VID-PAN-SPEED ≤ 14.3 %W/s (WARN), VID-PAN-KICK and VID-JITTER ≤ 0.05.
- **Needs Director approval:** judder and strobing, at normal speed with blur, on the delivery display. A swish pan is a deliberate exception that only the Director can approve.

## 5. Eased ends, operator lag, no kicks

- **Principle:** start from rest, land at rest, and never jump velocity or acceleration mid-move.
  - `min_jerk` has zero velocity and zero acceleration at both ends.
  - `cruise_profile` uses min-jerk velocity ramps around a flat cruise, so its acceleration is continuous (C2).
- **When to use:**
  - Every operated move.
  - Exception: a move that must carry through a cut does not ease at the cut. See `continuity-and-transitions.md`.
- **Steps:**
  - Use `timing="min_jerk"` for short moves and `"cruise"` with `ramp` for long tracks.
  - Never use `"linear"` for an operated move: its start and end are infinite accelerations, and CAM-EASE-ENDS fails.
  - Use `easing.cubic_bezier(x1, y1, x2, y2)` to reproduce a Director's After Effects or CSS curve exactly.
  - Use `smooth_follow(points, fps=24.0, lag_s=0.25, substeps=16)` to add a believable operator lag to an aim.
- **Scripts:** `lib/starframe/easing.py`; `camera_rigs.smooth_follow`; `motion.local_spikes(x, k=3.0, gap=2, floor_frac=0.08, skip_ends=2)`.
- **References:**
  - SOURCES A6 (slow in / slow out), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
  - SOURCES A7 (F-curve interpolation and handles), https://docs.blender.org/manual/en/3.6/editors/graph_editor/fcurves/properties.html (Blender 3.6).
  - The min-jerk polynomial's citation (Flash & Hogan 1985) appears only in the `easing.py` docstring. It is **not** in SOURCES.md.
- **Common mistakes:**
  - Adding a "pulse" whose acceleration steps on: camera_qc flags it, correctly. Shape pulses as C2 bumps x³(1−x)³.
  - STARBOY B03's push-in overlaps the neck turn (`audit/STARBOY_AUDIT.md:226`): two attention events at once.
- **How to test:** CAM-EASE-ENDS-START and CAM-EASE-ENDS-END ≤ 0.02 × peak speed; CAM-ACCEL-KICK, CAM-JERK-KICK and CAM-ANG-KICK empty. Kicks are local spikes larger than 3× both neighbours 2 frames away and larger than 8 % of the series maximum.
- **Needs Director approval:** whether the move feels operated (human, weighted) rather than computed.

## 6. Roll

- **Principle:** keep the horizon level unless roll is a deliberate statement.
- **When to use:** a constant Dutch angle only when the scene's meaning calls for it.
- **Steps:**
  - The rigs aim with `to_track_quat("-Z", "Y")`, which keeps world up and so roll 0.
  - Use `dolly_track(…, roll_deg=…)` for a constant, deliberate roll.
  - `crane_ascent` is yaw/pitch only.
  - With Blender constraints: Track To keeps Up toward global Z, and its Track Axis and Up must differ (C9). Damped Track "uses a pure Swing rotation" with no Up option (C10), so roll can creep in if it is used to aim a camera.
- **References:**
  - SOURCES C9.
  - SOURCES C10, https://docs.blender.org/manual/en/3.6/animation/constraints/tracking/damped_track.html (Blender 3.6).
- **Common mistakes:** STARBOY 780→781, "the camera flips from below to above" (`audit/STARBOY_AUDIT.md:217`).
- **How to test:** CAM-ROLL ≤ 0.5° (`--max-roll`). Roll is skipped (NaN) when the camera looks straight up or down.
- **Needs Director approval:** any intended roll.

## 7. Lens choice

- **Principle:** focal length sets the angle of view, and camera distance sets perspective. "magnification and compression are created by camera distance" (C3).
  - A longer lens needs slower rotation (C1).
  - A long lens seen front-on hides extrusion depth.
- **Library choices:**
  - 28 mm for the ascent (wide; the layers separate).
  - 32 mm for the dolly and orbit.
  - 50 mm for lettering and coordinated assembly.
  - Lock-up at 135 mm by default with `logo_to_3d.ray_align`. `demo_logo_final_frame.py` picks the shortest lens that still passes the silhouette check (see `../../studio-identity-typography/references/final-frame-lockup.md`).
  - The STARBOY water shots ran at 40 / 35 / 30 mm (burn-in captions on `audit/evidence/starboy/a1–a3`).
- **Dolly zoom:** distance = width / (2·tan(FOV/2)) (C6). With HFOV = 2·atan(s/2f), this gives lens f = s·distance/width (derived). Bake the lens per frame: `bl.bake` keys a `"lens"` entry, and camera_qc uses the lens on each frame.
- **Depth of field:** STARBOY ran with DOF off for the whole Procession (`audit/STARBOY_AUDIT.md:177`). Settings are in C7.
- **References:**
  - SOURCES C3 (ASC blog, Benjamin B, 8 Apr 2016), https://theasc.com/blog/the-film-book/practical-optics-testing-different-sensor-sizes.
  - SOURCES C6, https://en.wikipedia.org/wiki/Dolly_zoom.
  - SOURCES C7, https://docs.blender.org/manual/en/3.6/render/cameras.html (Blender 3.6; no numeric defaults are stated).
- **Common mistakes:** HOME MADE v2 landed front-on at 85 mm, so its 3D letters read flat ("are the letters still 3D?", `audit/HOMEMADE_AUDIT.md:479`).
- **How to test:** there is no lens check. Compare framings with a blocking render, and run CAM-CROSSING again after any lens change, because the allowed speed changes with the lens.
- **Needs Director approval:** the perspective and compression of every hero framing.
