# Timing and spacing: min-jerk, cruise, springs, stagger, arcs

Timing (how many frames) sets speed and weight. Spacing (where the object is on each frame) sets character: eased ends, constant cruise, lag-and-overshoot.
In STARFRAME every curve is a pure-Python function in `lib/starframe/easing.py`, sampled per frame and baked as LINEAR keys, so QC measures exactly what was designed.
Pick the curve from what stops the object: itself (eased), an operator (cruise), a spring (overshoot and settle) or a support (see `contact-and-settle.md`).

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - `spring_for(overshoot, settle)` returns exactly the requested 2 / 5 / 10 % overshoot with a 0.600 s settle (±1 %). Values computed this session with `easing.spring_for` and `spring_peak`:
>
>   | Overshoot | ω (rad/s) | ζ | Peak at |
>   |---|---|---|---|
>   | 2 % | 10.81 | 0.780 | 0.465 s |
>   | 5 % | 10.89 | 0.690 | 0.399 s |
>   | 10 % | 10.34 | 0.591 | 0.377 s |
>
> - `spring_follow` ends exactly at 1.0: the last `exact_end_frames` (6) blend the residual out with min-jerk.
> - Peak speed ÷ average speed (computed from `easing.py`): smoothstep 1.5, `min_jerk` 1.875, `ease_in_out_sine` 1.571, `ease_in_out_cubic` 3.0, `cruise_profile(.25,.25)` 1.333, `cruise_profile(.3,.3)` 1.429.
> - `demo_lettering.py` arrival (`arrival(…, overshoot_omega=13, zeta=0.55)`, 26-frame guide) overshoots 1.15 % of travel (computed). The demo docstring says "~3 %".
> - The motion_qc kick detector: a global MAD detector flagged normal ease ramps, so `local_spikes` (k 3, gap 2) is used. gap 3 flagged smooth 14-frame oscillations. A lock pulse with an acceleration step was a genuine kick; it was fixed with the C2 bump −0.015·64·x³(1−x)³.

## Shared workflow

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_lettering.py -- --out OUT       # plan + track.json, no render
python3 $D/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order L0,L1,L2,L3,L4
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_lettering.py -- --out OUT --render 1 --stage motion
```
- Render stages (`bl.STAGES`):

  | Stage | Resolution | Samples | Notes |
  |---|---|---|---|
  | blocking | 320×180 | 4 spp | clay, no blur |
  | motion | 480×270 | 12 spp | blur on (timing and weight read differently with blur) |
  | lookdev | 960×540 | 96 spp | |
  | final | 1920×1080 | 256 spp | needs recorded Director approval |

- Plans: `bl.bake(obj, frames, fn)`, where `fn(frame)` returns `{"loc", "rot" (quat or euler), "scale"}`. Keys are LINEAR, so F-curve auto handles (SOURCES A7) cannot add overshoot or drift between keys.

## 1. Min-jerk (smootherstep): the default ease

- **Principle:** x(t) = 10t³ − 15t⁴ + 6t⁵.
  - Velocity and acceleration are zero at both ends, so the move starts and stops without a visible kick.
  - Peak speed is 1.875 × average, at the midpoint.
  - This is "slow in and slow out" (A6): spacing tight at the ends, wide in the middle.
- **When to use:** self-propelled moves of a known duration: a piece travelling to a mark, a camera move under 3 s, guides for springs.
- **Steps:**
  1. Duration from the speed budget: duration ≥ 1.875 × distance ÷ v_max, where v_max comes from legibility (section 6).
  2. Compute `p = E.min_jerk((f - f0) / (f1 - f0))`, then `loc = lerp(a, b, p)`, or a path point.
  3. To match a Director's After Effects or CSS curve exactly: `E.cubic_bezier(x1, y1, x2, y2)`.
- **Scripts:** `easing.min_jerk`, `smoothstep`, `ease_in_out_sine`, `ease_in_out_cubic`, `ease_in_power(t, p=2.0)`, `ease_out_power(t, p=2.0)`, `ease_out_expo`, `cubic_bezier`, `remap(x, a, b)`, `lerp`, `CURVES`.
- **References:**
  - SOURCES A2, Penner ch. 7 "Motion, Tweening, and Easing" (2002), http://robertpenner.com/easing/penner_chapter7_tweening.pdf. It covers Quintic (t⁵) and Sinusoidal.
  - SOURCES A6, https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
  - The minimum-jerk derivation (Flash & Hogan 1985) is cited only in the `easing.py` docstring. It is **not** in SOURCES.md.
- **Common mistakes:**
  - `ease_in_out_cubic` peaks at 3 × average speed, which is fast mid-move for the same duration.
  - `linear` has infinite acceleration at its ends (fails CAM-EASE-ENDS and MOT-ACCEL-KICK).
  - STARBOY's easing was "generic smoothstep and quintic curves" written as functions of frame number and never posed or scrubbed (`audit/STARBOY_AUDIT.md:161-165`). The curve is a tool, not the performance.
- **How to test:** MOT-ACCEL-KICK empty; the speed curves in `qc_motion_speed.png`.
- **Needs Director approval:** whether the move feels performed rather than computed.

## 2. Cruise profiles: ease in, constant speed, ease out

- **Principle:** long moves read best at a constant operator speed.
  - The velocity profile is a min-jerk ramp up, a flat cruise and a min-jerk ramp down. Position is its integral, so acceleration is continuous.
  - Peak speed is 1 ÷ (1 − (r_in + r_out)/2) × average, which is 1.333 for (0.25, 0.25) (derived).
- **When to use:** dolly or track moves, conveyor-like travel (filmstrip runs), any move longer than about 3 s.
- **Steps:**
  - `f = E.cruise_profile(ramp_in=0.25, ramp_out=0.25, samples=4096)`, then `p = f(t)`.
  - Combine it with `E.ArcLengthPath(E.catmull_rom(points))`, so speed on screen follows the curve and not the spacing of control points.
- **Scripts:** `easing.cruise_profile`, `ArcLengthPath(polyline).at(s)`, `catmull_rom(points, samples_per_segment=64, alpha=0.5)`.
- **References:** SOURCES A2 and A6 as above. SOURCES C1 (RED pan speed) for camera cruises, https://www.reddigitalcinema.com/red-101/camera-panning-speed.
- **Common mistakes:**
  - Feeding unevenly spaced control points straight to keys makes the move surge. The `easing.py` docstring calls uneven points "a classic cause of camera 'surging'".
  - Cruising faster than legibility allows. HOME MADE's strip accelerated ×97, to "5.1 picture cells per 24 fps frame" at its peak (`audit/HOMEMADE_AUDIT.md:146-148`).
- **How to test:** MOT-ACCEL-KICK (objects), or CAM-ACCEL-KICK and CAM-JERK-KICK (cameras); a flat plateau on the speed plot.
- **Needs Director approval:** cruise speed, at normal playback with blur.

## 3. Springs: overshoot and settle as parameters

- **Principle:** weight and follow-through come from a damped spring, not from hand-placed bounces.
  - ζ < 1 overshoots, ζ = 1 is critical, ζ > 1 is over-damped (A5).
  - Specify the *look*, overshoot and settle time, and solve for ω and ζ.
  - `spring_follow` lets a mass lag a guide, overshoot when the guide stops, and land exactly.
- **When to use:**
  - arrivals that should feel heavy;
  - secondary motion;
  - **not** lock-ups with millimetre gaps (use ζ = 1, see `coordinated-motion.md`);
  - **not** anything that rests on a support (see `contact-and-settle.md`).
- **Steps:**
  1. Solve the spring: `omega, zeta = E.spring_for(overshoot=0.05, settle_seconds=0.6, tol=0.01)`.
     - `zeta_for_overshoot(os)` = −ln(os) / √(π² + ln² os).
     - Verify with `E.spring_peak(omega, zeta)` and `E.settle_time(omega, zeta)`.
  2. Open loop: `E.spring_step(t_sec, omega, zeta)` (unit step response from rest).
  3. Follow a guide: `E.spring_follow(guide, n_frames, fps=24.0, omega=12.0, zeta=0.55, substeps=32, exact_end_frames=6)`.
     - `guide(t_sec)` gives target progress.
     - The integrator is semi-implicit Euler with 32 substeps per frame.
  4. Per element on a timeline: `MP.arrival(frames, f_start, f_end, path_fn, overshoot_omega=14.0, zeta=0.5, fps=24.0, exact_end_frames=6, guide="min_jerk")`. It returns `{frame: progress}`, 0 before `f_start`.
  5. Rotation that follows translation: `MP.slerp_angles(a0, a1, p)`. Progress above 1 overshoots the rotation too.
  6. Measure: `E.overshoot_of(series)` and `E.settle_frame(series, tol=0.01)`.
- **Scripts:** `easing.spring_*`, `zeta_for_overshoot`, `settle_time`, `spring_peak`, `overshoot_of`, `settle_frame`; `motion_plan.arrival`, `slerp_angles`.
- **References:**
  - SOURCES A4, "Spring-It-On" (theorangeduck.com, 2021), https://theorangeduck.com/page/spring-roll-call: critical damping at `damping = 2*sqrt(stiffness)`; the author is not named on the page.
  - SOURCES A5, Ryan Juckett "Damped Springs" (2012), https://www.ryanjuckett.com/damped-springs/: ζ regimes and ω = √(k/m).
- **Common mistakes:**
  - Spring overshoot on a translation into a support pushes the solid *through* it. The `demo_accel_settle.py --opt variant=bad` variant: penetration −5.5 cm plus hover, FAIL (measured).
  - Rotational overshoot between close neighbours. `demo_coordinated` v2 grazed at 3.0 mm with ~1 % rotational overshoot (measured).
  - Rubbery bounce on a lock-up: ident_v3's `back_out(s, 1.1)`, which the later brief bans ("Avoid random rotations, rubbery bouncing and collisions"; `audit/HOMEMADE_AUDIT.md:487`, `:109`).
  - Ending a spring by clamping, which jumps the final frame. `spring_follow` fades the residual instead.
- **How to test:** MOT-FINAL-POS ≤ 1e-5 m; MOT-FINAL-ROT ≤ 0.01°; MOT-ACCEL-KICK empty; MOT-CLEARANCE when there are neighbours.
- **Needs Director approval:** the amount of overshoot (weight versus wobble), at speed.

## 4. Stagger: rhythm across elements

- **Principle:** elements that start one after another read as one gesture when the gaps have a rhythm.
  - Accelerando (shrinking gaps) builds momentum toward a lock-up.
  - Overlap, where the next starts before the previous lands, reads as one event; serial starts read as a list.
- **When to use:** letters, symbol processions, pieces of an emblem.
- **Steps:**
  1. `MP.stagger(n, start, interval, rhythm="even"|"accelerando", accel=0.7)` returns start frames.
     - `stagger(5, 6, 12, "accelerando", 0.8)` gives [6, 18, 28, 35, 41] (lettering demo).
     - `stagger(5, 6, 12)` gives [6, 18, 30, 42, 54].
  2. Make each arrival longer than the gap: lettering uses 26 frames against gaps of 12 → 6, so 2–4 elements are always moving.
  3. Order by reading order, or by a story order the Director gives you, and verify it with MOT-ORDER.
- **Scripts:** `motion_plan.stagger`; `motion_qc.py --order A,B,C`.
- **References:** SOURCES A6 (Timing; Follow through and overlapping action), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
- **Common mistakes:**
  - HOME MADE's 0.11 s left-to-right stagger with a gold-edge flash reads as a motion-graphics type-on (HYPOTHESIS, `audit/HOMEMADE_AUDIT.md:489`).
  - In v1 a lone "H" appeared first (`:451`).
- **How to test:** MOT-ORDER compares settle frames (within 1 % of travel), which must be non-decreasing in the given order.
- **Needs Director approval:** the rhythm (musical feel); sync to sound.

## 5. Arcs: curved paths, not straight lines

- **Principle:** natural motion follows arcs (A6).
  - A quadratic Bézier, whose control point is the midpoint plus a lift, gives a single clean arc.
  - Centripetal Catmull-Rom gives multi-point paths with no cusps or self-loops.
- **When to use:** every travelling element. Straight lines are reserved for mechanical subjects.
- **Steps:**
  - `path = MP.quad_arc(p0, p1, lift=(dx, dy, dz))`, then `path(u)` for u in 0–1. Drive u with the clamped progress.
  - For overshoot past u = 1, continue along the final tangent: `demo_lettering.py` uses `tan = path(1) - path(0.98)`, scaled 0.4.
  - Put the lift in the **picture plane** (x/z for a camera on −y) for assembly. Lift along the lens axis reads as a scale change (see `dimensional-lettering.md`).
- **Scripts:** `motion_plan.quad_arc`; `easing.catmull_rom`, `ArcLengthPath`.
- **References:** SOURCES A6; *The Animator's Survival Kit* (Williams, 2001), listed in SOURCES §3 as not fetched. Do not quote it.
- **Common mistakes:** arcs that swing through a neighbour's final position. MOT-CLEARANCE catches these only if `--points` is exported.
- **How to test:** MOT-DEPTH-SHARE (WARN > 0.5) for picture-plane intent; MOT-CLEARANCE.
- **Needs Director approval:** path shape at speed.

## 6. Legibility: speed per frame at 24 fps

- **Principle:** at 24 fps, motion that jumps too far per frame strobes, and without motion blur it steps.
  - For cameras, RED's rule is one image width per 7 s (C1).
  - For objects, no sourced limit exists in this library (practice note, unsourced): judge at the motion stage with blur.
- **Steps:**
  1. Read peak screen speed from `motion.screen_metrics` (`max_screen_speed_pctW_s`), and peak angular speed from your plan.
  2. Render the fastest seconds at `--stage motion` (shutter 0.5 = 180°, SOURCES C2 and C12).
- **Common mistakes:**
  - Sankofa's head turned "at most 10.0° a frame" with no blur (`audit/STARBOY_AUDIT.md:156`).
  - The ring orbit ran about 10° a frame (`:157`).
  - The HOME MADE strip peaked at 5.1 picture cells a frame (`audit/HOMEMADE_AUDIT.md:148`).
- **Needs Director approval:** strobing and readability, judged only at normal speed with blur. AI critics scoring stills cannot see it: in HOME MADE, "motion inferred from stills" (`audit/HOMEMADE_AUDIT.md:127`).
