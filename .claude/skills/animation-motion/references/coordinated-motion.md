# Coordinated motion: several objects, one rhythm, no collisions

Several objects read as *one event* when they share a timing grid (overlapping starts, one shared lock or pulse), turn the same way (they chase rather than cross), and never touch before they are meant to.
STARBOY's Director asked for "five legacies awakening as one, not five unrelated symbol animations". The library's measured lesson is that coordination failures are usually millimetre grazes caused by alternating spins or by overshoot.
Clearance, order and depth share are measured per frame. Whether the group moves as one living gesture is judged by the Director at normal speed.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `motion_qc.py --points … --clearance-until 70 --order Arc0,Arc1,Arc2`)
> - `demo_coordinated.py`: PASS.
>   - Three arcs assemble one ring. All spin the same direction from 110°.
>   - ζ = 1.0 arrivals; a shared C2 lock pulse.
>   - Depth share 0.018–0.028; clearance 13 mm.
> - Earlier versions:
>   - v1 with **alternating** spin directions grazed at 2.2 mm (Arc1/Arc2, frame 40, per the code comment).
>   - v2 grazed at 3.0 mm from **rotational overshoot** (frame 54): about 1 % overshoot ≈ 1.1° against 1.2° joints.
> - Wordmark assembly (studio-identity-typography): v1 raised a nested star through its ring in the same plane, 1.18 mm, FAIL. v2 PASS at 6.73 mm, final position error 0, rotation 1.2e-5°. In v2:
>   - the container arrives along the view axis;
>   - the nested glyph comes first;
>   - the letters come from off-frame;
>   - all arrivals are critically damped.
> - The lock pulse lesson: a pulse whose acceleration stepped on was a genuine kick. It was fixed with the C2 bump −0.015·64·x³(1−x)³.
> - Thresholds:
>   - MOT-CLEARANCE ≥ min(min_clear 5 mm, final distance);
>   - LAYOUT-CLEARANCE: WARN if the final distance is under 5 mm;
>   - MOT-ORDER; MOT-DEPTH-SHARE: WARN above 0.5;
>   - MOT-FINAL-POS ≤ 1e-5 m, MOT-FINAL-ROT ≤ 0.01°;
>   - MOT-ACCEL-KICK (local spikes, gap 2).

## 1. One event: overlapping starts and a shared lock

- **Principle:** the group has one beat structure.
  - Each piece starts while the previous one is still travelling.
  - The *last* arrival triggers a shared event (a lock, pulse or settle) that every piece performs together.
  - Separate, complete animations in sequence read as a list.
- **When to use:** emblem assemblies, symbol processions, any "awakening as one".
- **Steps** (demo values):
  1. Starts `[8, 20, 30]`, each arrival 30 frames, so pieces overlap. For more pieces, use `MP.stagger(n, start, interval, "accelerando", accel)`.
  2. `prog = MP.arrival(frames, f0, f0 + 30, lambda u: u, overshoot_omega=10.0, zeta=1.0)`.
  3. The shared lock at `LOCK = 66`, after the last piece seats at about frame 64:
     - for 14 frames every piece adds `lock = -0.015 * 64 * x**3 * (1 - x)**3`, with x = (f − LOCK)/14;
     - that is a 1.5 cm push toward the camera (−Y) and back;
     - x³(1−x)³ has zero first and second derivatives at both ends, so the pulse adds no acceleration step.
  4. Final poses are targets in `extra.targets`, and the pieces end exactly there.
- **Scripts:** `motion_plan.arrival`, `stagger`; `examples/demo_coordinated.py`; `emblem_builder.solid(name, polys, depth, bevel_width=0.0, segments=3, angle_deg=30.0, profile=0.5, mat=None, z_offset=0.0, weighted_normals=True)` (3d-modeling-materials).
- **References:** SOURCES A6 (Follow through and overlapping action; Timing; Staging), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
- **Common mistakes:**
  - The STARBOY Director: "…five legacies awakening as one, not five unrelated symbol animations" (`audit/STARBOY_AUDIT.md:126`).
  - The causal "pulse" that should link them "cannot be followed in daylight" (O1, `:167-168`).
  - Later: "make them more cordinated and cinematic" (`:132`).
  - Shaping a pulse with an acceleration step: MOT-ACCEL-KICK flags it, correctly.
- **How to test:**
  - MOT-ORDER compares settle frames, which must follow the planned order.
  - MOT-ACCEL-KICK: pass `--impact-frames` only for real impacts. The lock pulse is C2 and needs no exemption.
- **Needs Director approval:** whether the group reads as one gesture, and the pulse's strength and timing against the sound.

## 2. Same direction: chase, don't cross

- **Principle:** pieces rotating in opposite directions sweep toward each other at their joints. Pieces turning the same way (a closing iris) chase each other and keep their gaps.
- **When to use:** any rotational assembly of neighbouring parts.
- **Steps:**
  1. In the demo every piece turns `spin0 = 110°` about the ring axis that faces the camera: `rot = up @ Matrix.Rotation(radians(spin0 * (1 - p)), 4, "Z")`.
  2. Each piece starts displaced 1.5 m outward along its own bisector: `shift0 = 1.5 * (cos a, 0, sin a)`, with a = 90 + 120k + 60°.
- **Scripts:** `demo_coordinated.py` (`st(f)`).
- **References:** SOURCES A6 (Arc).
- **Common mistakes:** v1 alternating spin directions grazed at 2.2 mm (measured; recorded in the demo's comment).
- **How to test:** MOT-CLEARANCE with `--points OUT/points.npz --clearance-until 70`. The cut-off excludes the designed lock contact.
- **Needs Director approval:** whether the direction of the turn suits the meaning (closing, opening, crowning).

## 3. Weight without overshoot when gaps are millimetres

- **Principle:** overshoot gives weight, but with millimetre joints even a 1 % rotational overshoot collides.
  - Arrive critically damped (ζ = 1).
  - Put the weight into the *shared* lock pulse instead, where every piece moves together and gaps do not change.
- **When to use:** lock-ups with joints or kerning under about a centimetre (practice note on the limit; the measured cases are 1.2° joints and millimetre letter gaps).
- **Steps:**
  1. `arrival(…, zeta=1.0)` for every piece that ends next to a neighbour.
  2. If a single piece must overshoot, point the overshoot away from its neighbours (along the final tangent of an arc that comes from open space; see `dimensional-lettering.md`), and re-measure.
- **Scripts:** `motion_plan.arrival`; `easing.spring_for(overshoot, settle_seconds)` if an overshoot is allowed.
- **References:**
  - SOURCES A4 (critical damping `damping = 2*sqrt(stiffness)`), https://theorangeduck.com/page/spring-roll-call.
  - SOURCES A5 (ζ regimes), https://www.ryanjuckett.com/damped-springs/.
- **Common mistakes:**
  - v2 rotational overshoot gave 3.0 mm, about 1.1° against 1.2° joints (measured).
  - In the wordmark, overshoot is ruled out because "neighbours are millimetres apart in the lock-up" (`demo_wordmark_assembly.py` docstring).
- **How to test:** MOT-CLEARANCE and MOT-FINAL-POS/ROT.
- **Needs Director approval:** whether the critically damped arrivals plus pulse feel heavy enough.

## 4. Clearance measured every frame

- **Principle:** a graze is a pair of pieces getting closer *in motion* than both the threshold and their designed final distance.
  - Pairs already closer than the threshold in the final layout are a layout issue, reported separately.
- **When to use:** every multi-object shot.
- **Steps:**
  1. Return `"points": names` from the demo's `build()`. `demo.main` then calls `bl.export_points(OUT/points.npz, names, frames, max_pts=300)`.
  2. `python3 ${CLAUDE_SKILL_DIR}/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --clearance-until 70 --order Arc0,Arc1,Arc2`.
     - `--min-clearance` sets the threshold (default 0.005 m).
     - `--clearance-until F` ignores frames from F on, for designed contact at lock.
  3. Read the report: the closest pair, the frame, and the final distance.
- **Scripts:** `motion_qc.py`; `motion.clearance(points_a, points_b)` (scipy KD-tree if available); `bl.export_points`.
- **References:** SOURCES M9 (`BVHTree.overlap`, Blender 3.6 API), https://docs.blender.org/api/3.6/mathutils.bvhtree.html. Use it for an exact overlap proof of a final candidate.
- **Common mistakes:**
  - Trusting sampled clearance as exact. `export_points` keeps every Nth vertex (up to about 300 per object), so the true surface gap can be smaller than reported. Keep margin, or check with BVH overlap (derived from the code).
  - Nested pieces moving through their container in the same plane: wordmark v1, 1.18 mm.
- **How to test:** MOT-CLEARANCE (FAIL) and LAYOUT-CLEARANCE (WARN).
- **Needs Director approval:** none for clearance itself. Near-misses that are meant to read as deliberate are the Director's call.

## 5. Depth: picture plane for closure, depth for processions

- **Principle:** two different jobs.
  - **Assembly** (a shape closing) reads best in the picture plane, where the audience sees the shape form. The demo's depth share is 0.018–0.028.
  - **Processions and orbits** (a group moving through space) need depth: passing in front of or behind each other and the hero, and changing size. Otherwise they read as a flat carousel or a row.
- **When to use:** decide per shot which job the motion does, and write it in the plan.
- **Steps:**
  - Assembly: start pieces displaced in x/z (camera on −y). MOT-DEPTH-SHARE should stay well under 0.5.
  - Procession: stage the group at staggered depths, and give the camera a path that changes their overlap (`../../cinematography/references/camera-moves.md`). Expect the depth-share WARN, and record why.
- **References:** SOURCES C3 (perspective comes from camera distance), https://theasc.com/blog/the-film-book/practical-optics-testing-different-sensor-sizes.
- **Common mistakes:**
  - STARBOY ring orbit: "a flat carousel in the screen plane" (`audit/STARBOY_AUDIT.md:170`).
  - The forest procession had the five "in a single straight row, parallel to the image plane and at near-equal size" (`:201`).
  - Its assembly in depth read "partly as lifts" (`:146`).
- **How to test:** MOT-DEPTH-SHARE per object (WARN > 0.5); look at the motion render, because depth cannot be judged from the plan alone.
- **Needs Director approval:** the staging of the group in depth.

## 6. A camera for several subjects

- **Principle:** a camera that weights several moving subjects hunts when their events overlap. Frame the *group*:
  - a fixed composition during assembly; or
  - one smoothed aim path with operator lag.
- **Steps:**
  - `R.dolly_track(cam, pts, frames, aim_fn=lambda f: centroid(f), aim_lag_s=0.3)`, where `centroid` is your own function over the planned positions. Or hold the camera still for the lock, as the demo does (50 mm, fixed).
- **Scripts:** `camera_rigs.dolly_track`, `smooth_follow`; `camera_qc.py --subject` for each key subject.
- **Common mistakes:** "Weighted 'follow what's alive' cameras hunt when events overlap" (`audit/STARBOY_AUDIT.md:223`).
- **How to test:** CAM-ANG-KICK empty; SUBJ-IN-SAFE for each subject that matters.
- **Needs Director approval:** what the audience should watch at each moment.

## Run it

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_coordinated.py -- --out OUT
python3 $D/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --clearance-until 70 --order Arc0,Arc1,Arc2
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_coordinated.py -- --out OUT --render 1 --stage motion
```
- Render stages:

  | Stage | Resolution | Samples | Notes |
  |---|---|---|---|
  | blocking | 320×180 | 4 spp | clay |
  | motion | 480×270 | 12 spp | blur |
  | lookdev | 960×540 | 96 spp | |
  | final | 1920×1080 | 256 spp | needs recorded Director approval |

- AI critic scores never count as approval. The HOME MADE brief: "Do not mark the work approved simply because technical checks pass" (`audit/HOMEMADE_AUDIT.md:111`).
