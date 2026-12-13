---
name: animation-motion
description: Choreograph and measure object motion for cinematic idents in Blender (3.6 LTS, headless) — acceleration into contact and settling, springs with exact overshoot/settle, water-contact choreography (touch, ripple sync, momentum transfer), dimensional lettering assembly, and several objects moving in one rhythm without collisions. Motion is computed (min-jerk, cruise, damped springs, arcs, staggers), baked per frame, exported to track.json and checked by deterministic QC (final pose to 1e-5 m, kicks, penetration, hover, clearance between parts, arrival order, depth share, contact timing). Use when objects must move, land, assemble, collide, skim water, or when motion looks floaty, mechanical, weightless or "like flat motion graphics".
when_to_use: Triggers include "animate", "letters fly in / assemble", "make it land / settle / bounce", "skim / touch / cross the water", "it feels floaty / weightless / robotic", "objects collide / clip", "stagger", "overshoot", "the symbols move together", and any STARBOY / HOME MADE / STARFRAME shot whose object motion is being designed or reviewed.
argument-hint: "[motion to design, e.g. 'star skims water twice then rises']"
metadata:
  library: STARFRAME
  blender: "3.6.23 LTS"
---

# Animation and motion

Motion is designed backwards from where things must end and what they must
touch. Every path is computed in Python, sampled per frame and baked with
LINEAR keys; the plan (targets, contacts, order) travels inside `track.json`
so QC can hold the animation to it.

## Workflow
1. Write the beat: what moves, where it must end (exact pose), what it
   touches and when (frames at 24 fps), and what the audience must feel.
2. Read the recipe for the motion type. For anything touching water or
   ground, plan the contact frames first and solve the paths around them.
3. Build with the libraries:
   - `lib/starframe/easing.py`: `min_jerk`, `cruise_profile(ramp_in, ramp_out)`,
     `spring_for(overshoot, settle_seconds)`, `spring_follow(guide, n, fps, omega, zeta, exact_end_frames)`,
     `ArcLengthPath`, `catmull_rom`
   - `scripts/motion_plan.py`: `quad_arc(p0, p1, lift)`, `stagger(n, start, interval, rhythm="even"|"accelerando", accel)`,
     `arrival(frames, f_start, f_end, path_fn, overshoot_omega, zeta, fps, exact_end_frames, guide)`
   - `scripts/lettering.py`: `text_mesh(...)`, `split_letters(word_obj)` (one object per glyph, final locations)
   - `scripts/water.py`: analytic water surface (crater + travelling ring packet + swell); the SAME
     function drives the mesh and the QC
4. Measure:
   - general: `python3 ${CLAUDE_SKILL_DIR}/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion [--points OUT/points.npz] [--objects A,B] [--support-z Z] [--impact-frames 30] [--order A,B,C] [--clearance-until F] [--min-clearance 0.002]`
   - water contact: `python3 ${CLAUDE_SKILL_DIR}/scripts/contact_qc.py OUT/track.json --object NAME --out OUT/qc_contact`
5. Render `--stage blocking`, review at normal speed (film-quality-production
   `review_pack.py`), then `motion` stage for blur and spacing.

## Demos
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_accel_settle.py -- --out OUT [--opt variant=bad]
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_lettering.py -- --out OUT
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_coordinated.py -- --out OUT
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/demo_water_contact.py -- --out OUT [--opt variant=bad] [--render 1 --stage blocking]
```
Add `--render 1 --stage blocking` to see them. Measured: settle PASS with
penetration −6e−8 m (bad variant: −5.5 cm plunge + hover, FAIL as intended);
lettering clearance 12.7 mm, order L0..L4; coordinated arcs clearance 13 mm,
depth share ≤ 0.03; water contact: touches measured on frames 44 and 72
exactly as planned, ripple onset on the contact frame at the touch point,
9.2 % speed loss per touch, rebound 1.38 → 0.96 m/s (bad variant hovers
6.5 cm, ripples 4 frames late, no momentum loss: FAIL as intended).

## Checks
| ID | Rule | Why |
|---|---|---|
| MOT-FINAL-POS / MOT-FINAL-ROT | ≤ 1e−5 m / ≤ 0.01° from target | the lock-up must land exactly |
| MOT-ACCEL-KICK | no isolated velocity jumps (designed impacts ±2 exempt) | bumps read as mistakes |
| MOT-PENETRATION / MOT-HOVER | nothing below the support; no floating above it when "resting" | weight and contact |
| MOT-CLEARANCE / LAYOUT-CLEARANCE | parts never closer than min(min_clear, final distance) in motion | no grazing or clipping |
| MOT-ORDER | arrival order as planned | reading order |
| MOT-DEPTH-SHARE (warn) | ≤ 0.5 of travel along the lens axis | depth travel reads as scale change, not motion |
| CONTACT-TOUCH / CONTACT-MEASURED | lowest point meets the water on the planned frames, no others | touch, not hover or plunge |
| RIPPLE-SYNC-TIME / -PLACE | water reacts on the contact frame (±1) at the touch point (≤ 0.15 m) | cause and effect |
| CONTACT-MOMENTUM / CONTACT-REBOUND | speed drops 3–30 %; vertical velocity reverses | the water must act on the object |

## Recipes
- [references/timing-and-spacing.md](references/timing-and-spacing.md): curves, springs, staggers, arcs
- [references/contact-and-settle.md](references/contact-and-settle.md): acceleration into contact, settling, weight
- [references/water-contact-choreography.md](references/water-contact-choreography.md): **priority benchmark**
- [references/dimensional-lettering.md](references/dimensional-lettering.md): **priority benchmark**
- [references/coordinated-motion.md](references/coordinated-motion.md): several objects, one rhythm, no collisions

## Rules and lessons
- Never ease *into* a contact (zero speed at touch = floating); accelerate in, react after.
- Neighbours millimetres apart in the lock-up must arrive critically damped (zeta 1.0).
- A glyph enclosed by another cannot travel through it in the same plane;
  route it along the view axis or sequence it (measured 1.18 mm graze).
- Spinning bodies: move the centre smoothly and phase the spin so the
  intended tip/edge is lowest at contact; pinning the lowest vertex to a curve kinks the path.
- Contact must cost something (speed, spin, attitude) or the water looks painted on.

## Needs the Director
Weight and character of the motion, rhythm against music, whether contact
reads at normal speed. AI critic notes are evidence, never approval.
