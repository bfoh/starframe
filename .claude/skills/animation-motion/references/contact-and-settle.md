# Contact and settle: acceleration into contact, settle, no penetration, no hover

An object that lands on something must arrive *accelerating* (it is stopped by the support, not by itself), touch on a planned frame at exactly the support height, and spend its energy in a settle that keeps the contact pinned.
The two failures STARBOY shipped and our QC now catches: overshoot that pushes a solid *through* its support, and objects that *hover* above the surface they should rest on.
The QC proves contact geometry. Whether the landing feels heavy and natural is judged by the Director at normal speed.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `motion_qc.py --objects Block --support-z 1.0 --impact-frames 30`)
> - `demo_accel_settle.py` **good**: PASS. Penetration −6e-8 m.
>   - Gravity-style ease-in (`ease_in_power`, p = 2) to contact at frame 30.
>   - Rocking edge-pivot settle with ω 14, ζ 0.28, 3° amplitude, levelled over the last 5 frames.
> - `demo_accel_settle.py --opt variant=bad`: FAIL, as intended. Penetration −5.5 cm plus hover.
>   - A spring overshoot on translation (`spring_follow`, ω 9, ζ 0.35).
>   - Computed: 3.9 % overshoot of a 1.4 m drop = 5.5 cm. The docstring's "4 cm" is out of date.
> - Derived from the good demo's parameters:
>   - contact speed 2.32 m/s; constant acceleration 1.92 m/s²;
>   - rock period 0.467 s (11.2 frames); envelope e^(−3.92 t).
> - Thresholds (`motion_qc.py`, `motion.object_metrics`):
>   - MOT-PENETRATION: lowest point − support ≥ −1 mm.
>   - MOT-HOVER: no frame with speed < 0.02 m/s *and* lowest point > 1 cm above the support.
>   - MOT-ACCEL-KICK: impact frames exempt ±2.
>   - MOT-FINAL-POS ≤ 1e-5 m and MOT-FINAL-ROT ≤ 0.01°.

## 1. Acceleration into contact

- **Principle:** a released or thrown weight speeds up until something stops it.
  - Use an ease-**in** (z ∝ t²) and no ease-out.
  - Easing out before contact makes the object look lowered by an invisible hand.
  - The velocity drop at the contact frame *is* the impact. It is designed, not a defect.
- **When to use:** drops, landings, pieces seating into a base, a symbol touching water (see `water-contact-choreography.md`).
- **Steps:**
  1. Fix the contact frame and the support height first. Solve the path backwards from contact.
  2. Before contact: `p = E.ease_in_power((f - f_start) / (f_contact - f_start), 2.0)` and `z = support + offset + drop * (1 - p)`.
     - The offset is H/2 for a box whose origin is at its centre.
  3. Choose drop and duration together. Constant acceleration a = 2·drop/T² and contact speed = 2·drop/T.
     - The demo drops 1.4 m in 1.21 s (a ≈ 0.2 g): a heavy, lowered fall.
     - True free fall from 1.4 m takes about 0.53 s, about 13 frames (g = 9.81 m/s², practice note, unsourced). The value is a creative choice to record.
  4. Pass the contact frame to QC as an impact: `--impact-frames 30`.
- **Scripts:** `examples/demo_accel_settle.py`; `easing.ease_in_power(t, p=2.0)`, `ease_in_cubic`; `bl.bake`.
- **References:**
  - SOURCES A2, Penner ch. 7 (Quadratic easeIn `c*(t/=d)*t + b`), http://robertpenner.com/easing/penner_chapter7_tweening.pdf (2002).
  - SOURCES A6 (Timing: "the number of frames sets speed and weight"), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
- **Common mistakes:**
  - HOME MADE v2 drops the roof and chimney from +3.4 units with `expo_out` (`audit/HOMEMADE_AUDIT.md:140`). An ease-out lands the roof softly, like a placed object, not a fall.
  - The AI critic had asked for the roof to land "with a slight overshoot" (`:139`). Overshoot into a support is exactly the penetration case below.
  - Leaving the impact frame out of `--impact-frames`, so MOT-ACCEL-KICK fails on the designed impact.
- **How to test:** MOT-ACCEL-KICK empty outside impact ±2; MOT-PENETRATION; the speed plot rises to the contact frame, then drops.
- **Needs Director approval:** the weight: drop speed, and how hard the hit is.

## 2. Settle: spend the energy without moving the contact

- **Principle:** after impact the energy must go somewhere believable *while the contact stays on the support*.
  - A rigid block rocks about its contact edge.
  - A softer subject squashes.
  - The support itself reacts (soil, water).
  - A generic translation spring is wrong, because its overshoot goes through the floor.
- **When to use:** every landing that should read as weight.
- **Steps (edge-pivot rock, the good demo):**
  1. θ(τ) = 3° · e^(−ζωτ) · sin(ω√(1−ζ²) τ), with ω 14 and ζ 0.28, so about three visible rocks, gone in about 1 s.
  2. Keep the lowest corner on the support: z = support + (H/2)·cos θ + (D/2)·|sin θ|.
  3. Land exactly level: over the last 5 frames, θ ×= 1 − min_jerk((f − (END−5))/5).
  4. Give the final pose as a target in `extra.targets`. MOT-FINAL-POS and MOT-FINAL-ROT then check it.
- **Scripts:** `demo_accel_settle.py` (`st(f)`); `easing.min_jerk`. For a parametric spring choose ω and ζ with `easing.spring_for(overshoot, settle_seconds)`; see `timing-and-spacing.md`.
- **References:**
  - SOURCES A5, Juckett "Damped Springs" (ζ < 1 under-damped, ω = √(k/m)), https://www.ryanjuckett.com/damped-springs/ (2012).
  - SOURCES A4, https://theorangeduck.com/page/spring-roll-call.
  - SOURCES A6 (Follow through).
- **Common mistakes:**
  - The bad variant: `spring_follow` on translation gives 3.9 % overshoot, which is 5.5 cm into the plinth, plus a bob that hovers.
  - Letting the rock run to the last frame, so the final rotation error fails.
  - A settle that is too long or too bouncy reads as rubber. HOME MADE's brief: "Avoid random rotations, rubbery bouncing and collisions" (`audit/HOMEMADE_AUDIT.md:109`).
- **How to test:** MOT-PENETRATION ≥ −1 mm; MOT-HOVER empty; MOT-FINAL-POS and MOT-FINAL-ROT; the settle frame is printed in the report notes ("settle frames (within 1 % of travel)").
- **Needs Director approval:** whether the settle reads as mass (not wobble) and lasts the right time.

## 3. Penetration and hover: what the QC actually measures

- **Principle:** contact is a *tolerance band*.
  - Never more than 1 mm into the support (MOT-PENETRATION).
  - Never resting more than 1 cm above it (MOT-HOVER).
  - Between the two, the object is touching.
- **When to use:** any object with a support height: `--support-z` for a flat support. For water or terrain, compare against the surface height at the object's xy (see `water-contact-choreography.md`).
- **Steps:**
  1. Export with the object in `track`. `bl.export_track` stores, per frame, the world matrix, the screen position and `min_z`.
  2. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --objects Block --support-z 1.0 --impact-frames 30`.
  3. Read `qc_motion.md`: PASS/FAIL per check, with values; `qc_motion_speed.png` shows the speeds.
- **What the numbers mean** (from the code):
  - `min_z` is the lowest of the object's **8 bounding-box corners** in world space (`bl.bbox_world`), not the lowest vertex.
    - For a box mesh this is exact.
    - For a rotated letter, emblem or curved shape, the box corner can sit below the real surface. MOT-PENETRATION can then report a penetration that does not exist.
    - For such shapes, compute the true lowest point from `export_points` vertex samples, or test the specific contact vertex (practice note derived from the code).
  - MOT-HOVER counts only frames where the object is **still** (speed < 0.02 m/s). A slow glide 5 cm above water is *not* flagged, so moving near-contacts need their own per-frame check.
  - MOT-PENETRATION uses the minimum over **all** frames, so a single deep frame fails the shot.
- **Scripts:** `motion_qc.py`; `motion.object_metrics(track, name, target_matrix=None, support_z=None, still_speed=0.02, hover_tol=0.01)`; `bl.export_track`, `bl.export_points(path, names, frames, max_pts=300)`.
- **References:** SOURCES M9, `mathutils.bvhtree` (`ray_cast`, `find_nearest`, `overlap`; Blender 3.6 API), https://docs.blender.org/api/3.6/mathutils.bvhtree.html. Use it for exact surface contact tests inside Blender.
- **Common mistakes:**
  - STARBOY O3: "The formed symbols hover just above the soil, with no contact, crater or settle" (`audit/STARBOY_AUDIT.md:151`).
  - STARBOY O7: "The soil barely reacts at the breach" (`:151`).
  - The Director then had to ask for the symbols to "touch the surface of the water" (`:152`).
  - HOME MADE v1 children passed "foot slide 0.00 mm" and "overlap 0" and were still called cartoonish (`audit/HOMEMADE_AUDIT.md:243`, `:287`). Contact QC is necessary, not sufficient.
- **How to test:** MOT-PENETRATION and MOT-HOVER, plus the per-frame check you add for moving contacts.
- **Needs Director approval:** whether the contact *reads*: shadow contact, support reaction, the sound sync.

## 4. The support reacts

- **Principle:** contact is two-sided.
  - Soil heaves, water rings, dust lifts, a plinth catches a reflection change.
  - A metal object coming out of soil or water "clean" breaks the contact illusion.
- **When to use:** emergence from soil, water contacts, heavy landings on loose ground.
- **Steps:**
  1. Start the support reaction on the contact frame (±1). Water ripple onset uses exactly this rule in `water-contact-choreography.md`.
  2. Scale its amplitude with contact speed.
  3. Decay it with a damped envelope.
  4. Leave a trace that persists after the settle: wet surface, displaced soil (practice note, unsourced).
- **Scripts:** the analytic ripples in `examples/demo_water_contact.py` (being written by the lead; see the water recipe). STARBOY's soil system (heave, trench, lips, ballistic clods on a 1 cm lattice) is client code and is not reusable as-is (`audit/STARBOY_AUDIT.md:654`).
- **References:** SOURCES L8 and L9 (Mantaflow domain and cache) when a simulated reaction is justified, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/settings.html (Blender 3.6).
- **Common mistakes:**
  - STARBOY "Nothing gets wet": `metal()` has no wetness term (`audit/STARBOY_AUDIT.md:480`).
  - "the metal comes up clean" (O7, `:151`).
- **How to test:** reaction onset frame = contact frame (±1), measured in the plan.
- **Needs Director approval:** the reaction's scale and look; any simulation spend.

## Run it

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_accel_settle.py -- --out OUT_good
python3 $D/scripts/motion_qc.py OUT_good/track.json --out OUT_good/qc_motion --objects Block --support-z 1.0 --impact-frames 30
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_accel_settle.py -- --out OUT_bad --opt variant=bad
python3 $D/scripts/motion_qc.py OUT_bad/track.json --out OUT_bad/qc_motion --objects Block --support-z 1.0 --impact-frames 30   # expect FAIL
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_accel_settle.py -- --out OUT_good --render 1 --stage motion
```
- Keep the bad variant runnable. A QC that never fails on a known-bad input proves nothing.
- AI critic scores never count as approval. The HOME MADE brief says: "Do not mark the work approved simply because technical checks pass" (`audit/HOMEMADE_AUDIT.md:111`).
