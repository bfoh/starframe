# Water contact choreography (PRIORITY BENCHMARK)

A water crossing reads as physical when every touch is a planned *event*:
- the object comes in low and accelerating;
- its exact lowest point meets the moving surface on a chosen frame;
- it loses speed to the water there, and rebounds lower than it came in;
- the water answers on that same frame at that same point.

STARBOY's three-symbol crossing (B09 skim, B10 strike, B11 glide) had contacts in the plan but not on screen: symbols seemed to walk on wet sand, droplets read as glass beads, and wakes as flat white strokes.
`contact_qc.py` proves touch, sync and momentum. Whether the three contacts feel natural, distinct and wet is judged only by the Director at normal speed with sound.

> **Measured in this library**
> - Reported by the lead in `animation-motion/SKILL.md`, 20 Nov 2026 (`demo_water_contact.py` + `contact_qc.py`):
>   - **good:** touches measured on frames 44 and 72 exactly as planned; ripple onset on the contact frame at the touch point; 9.2 % horizontal speed loss per touch; rebound 1.38 → 0.96 m/s. PASS.
>   - **`--opt variant=bad`:** hovers 6.5 cm, ripples 4 frames late, no momentum loss. FAIL, as intended.
> - Related (measured, STARFRAME demo, 20 Nov 2026): `demo_accel_settle` contact penetration −6e-8 m, PASS. The bad variant plunges −5.5 cm and hovers, FAIL.
> - Thresholds (`contact_qc.py` defaults):
>   - CONTACT-TOUCH: gap ∈ [−0.08 m, +0.01 m] on each planned frame.
>   - CONTACT-MEASURED: measured touches = planned (±1), no extras.
>   - CONTACT-NO-PENETRATION: gap ≥ −5 mm away from contacts (±2 f).
>   - RIPPLE-SYNC-TIME: onset − contact ∈ [−1, +1] f. RIPPLE-SYNC-PLACE: ≤ 0.15 m.
>   - CONTACT-MOMENTUM: horizontal speed drop 3–30 %.
>   - CONTACT-REBOUND: vertical velocity down before, up after.
>   - MOT-ACCEL-KICK: outside contacts ±2.
> - STARBOY measured (`audit/STARBOY_AUDIT.md:458`): mean Y 197.7 / 195.5 / 179.7 and saturation 10.3–12.3 for B09–B11, against a forest at 17–20.

## 0. The brief: three verbs, not one effect

- **Director, 15 Nov:** "Three separate, physically convincing water-skimming interactions". The verbs: "Sankofa skims (sleek wake), Dwennimmen strikes harder (spray), Akoma glides level (sweeping wake)" (`audit/STARBOY_AUDIT.md:461`).
- **Director's pack:** "a short coherent V-shaped splash, droplets, wake" (`:462`).
- **Director, 19 Nov:** "the friction of the 3 symbols, let it be natural, let the hovering over the water start from a lower level, the symbols touch the surface of the water before to increase their height and ascend into the sky" (`:463`).
- **AI critics** gave skim 6, strike 3, glide 7, then "Three distinct contacts in the right order" (`:465-467`). None of these scores is approval.

| Verb | Approach | Contacts | Momentum | Water answer |
|---|---|---|---|---|
| skim (the demo) | low, accelerating dive | a few short touches, decaying bounces | a drop per touch, rebound slower than arrival | crater plus ring packet per touch; the rings chain into a wake |
| strike | steeper and faster | one hard touch | the largest drop | stronger crater and ring, plus spray or crown (particles or simulation) |
| glide | level at the surface | one long contact | steady drag | continuous wake along the path |

The table is a design pattern from the Director's verbs (practice note). The values per verb are creative choices, recorded per shot. `contact_qc` as written encodes the **skim**: discrete touches with rebound. A glide needs a continuous-contact check, and a strike that plunges needs CONTACT-REBOUND relaxed. Both are derived from the code; extend the checks before using them for those verbs.

## 1. Plan the contacts first, then solve the path around them

- **Principle:** contact frames are the skeleton of the shot.
  - The centre moves smoothly. The object's *exact lowest vertex* reaches the water height at the contact point on the contact frame.
  - Before the touch the object accelerates down. It never eases into the water, because zero speed at the touch reads as floating.
- **When to use:** any object touching water, or any surface that must answer.
- **Steps** (the demo's construction, `examples/demo_water_contact.py`):
  1. Contacts at frames 44 and 72, 120 frames at 24 fps.
     - The lowest-point height over the undisturbed surface `L_of(f)`:
       - an accelerating dive from 1.3 m to a 0.035 m dip, `-dip + (L0 + dip) * (1 - u*u)`;
       - a ballistic rebound arc `4*h_arc*v*(1-v)`, with h_arc 0.30 m;
       - an `ease_out_cubic` exit to 0.45 m.
  2. Put the swell under the object. The centre height is `zc = L_of(f) + W.swell(x, 0, t) − env_at(pitch)`, so the dip is measured against the *moving* surface.
  3. A spinning or tilted body uses a lowest-point **envelope** over spin phase.
     - The centre follows the envelope, and the spin is phased (smoothly, from the previous contact) so a tip is lowest exactly on each contact frame.
     - The code records that pinning the actual lowest vertex instead "made the centre kink every time another tip became lowest (kicks every 11-12 frames …, measured)".
  4. Bake with `bl.bake(em, frames, lambda f: plan[f])` (LINEAR keys).
  5. Record the truth for QC:
     - `extra.lowest[name]` = the exact lowest vertex per frame from the evaluated mesh (`em.evaluated_get(dg).to_mesh()`, every frame);
     - `extra.planned_contacts`;
     - `extra.water` (the water plan).
- **Scripts:** `scripts/water.py`; `scripts/contact_qc.py`; `examples/demo_water_contact.py`; `easing.smoothstep`, `ease_out_cubic`, `clamp01`; `emblem_builder.solid` (3d-modeling-materials).
- **References:**
  - SOURCES A6 (Timing, Arc, Slow in and slow out), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
  - SOURCES A2 (Quadratic ease-in), http://robertpenner.com/easing/penner_chapter7_tweening.pdf (2002).
- **Common mistakes:**
  - Checking against the rest plane (z = 0) instead of `W.height` at the touch point and frame.
  - Using `track.json` `min_z`, which comes from 8 **bounding-box corners**. For a tilted emblem the box corner sits below the real surface. `contact_qc` uses `extra.lowest` for this reason.
  - Contacts that exist only at sub-frames. STARBOY's "every droplet (2,192) is born at a contact sub-frame" proved the plan ran, not that the contact read (`audit/STARBOY_AUDIT.md:324`).
- **How to test:** CONTACT-TOUCH:n, CONTACT-MEASURED and CONTACT-NO-PENETRATION. The gap curve is in `qc_contact_curves.png`.
- **Needs Director approval:** the contact plan (how many touches, where, which symbol does which verb) before any render.

## 2. Momentum transfer: contact must cost something

- **Principle:** the water takes energy.
  - Horizontal speed drops at each touch, and the rebound is slower than the arrival.
  - Spin and attitude react too: the trailing edge kicks the nose up.
  - Unchanged speed through a "contact" reads as the object passing *over* painted-on water.
- **When to use:** every contact.
- **Steps** (demo values):
  1. Horizontal speed starts at 4.2 m/s and drops 10 % over 2 frames at each touch: `v *= 1 - 0.10*smoothstep(clamp01((f - c)/2))`. Integrate it for x.
  2. Spin starts at 150°/s and drops 15 % per touch, the same way.
  3. Nose-up reaction: +7°, then +5°, shaped `t*exp(1-t)` with t = (f − c)/3 (peak 3 frames after the touch), on a 9° base pitch.
  4. Bounces decay (the docstring gives vertical restitution of about 0.7, then about 0.75).
  5. Every change is spread over at least 2 frames with a smoothstep, so the centre has no velocity jump outside contact ±2 (MOT-ACCEL-KICK).
- **Scripts:** `demo_water_contact.py` (`sp`, `rate_sp`, `react`); `contact_qc.py`.
- **References:** SOURCES A5 (damped motion, ζ regimes), https://www.ryanjuckett.com/damped-springs/ (2012). SOURCES A6 (Follow through).
- **Common mistakes:**
  - The bad variant keeps constant speed and spin, and eases *into* each "contact" while floating 6 cm above.
  - The lead's QC run reports no momentum loss and a 6.5 cm hover, FAIL (SKILL.md). This is the STARBOY skim failure pattern named in the `contact_qc.py` docstring.
- **How to test:**
  - CONTACT-MOMENTUM:n compares mean horizontal speed at frames c−5…c−3 against c+2…c+4; the drop must be 3–30 %.
  - CONTACT-REBOUND:n: mean vz < 0 before, > 0 after.
  - MOT-ACCEL-KICK.
- **Needs Director approval:** "the friction … let it be natural". Whether the loss feels like water is the Director's call.

## 3. The water answers on the same frame, at the same point

- **Principle:** one analytic function drives the mesh and the QC.
  - Each contact adds a crater (the dent) and a ring packet travelling outward. Both decay.
  - Onset starts half a frame *before* the contact frame, so the water is already moving on the frame of contact. A ripple that starts after the contact reads as a separate event.
- **When to use:** every touch. Chained touches give a wake.
- **Steps:**
  1. Water plan: `plan = {"fps": 24, "params": {}, "contacts": [{"frame": f, "x": lx, "y": ly, "strength": s}]}`.
     - The sources go at the **measured** lowest-vertex xy on the contact frame.
     - The demo's strengths are 1.0, then 0.75.
  2. `W.height(x, y, frame, plan, window=None)` = swell × window + Σ `contact_field`.
     - `onset_time(frame, fps) = (frame − 1.5)/fps`; time convention t = (frame − 1)/fps.
  3. `W.DEFAULT` holds "practice values for a ~1 m emblem":
     - ring packet: c 1.1 m/s, wavelength 0.45, sigma 0.45, tau 1.1 s, amp 0.045, spread_r0 0.6;
     - crater: 0.06 deep, radius 0.35, recovery 0.25 s;
     - onset rise 0.05 s;
     - swell: amp 0.02, length 7.0 m, direction 0.5 rad.

     These are practice values, unsourced. The swell's ω = √(g·k) deep-water dispersion is in `water.py` but not in SOURCES.md.
  4. Mesh:
     - The demo uses a detailed grid of x −18…18 and y −6…12 at 0.09 m (about 80,600 vertices, derived), plus flat far planes around it.
     - `W.edge_window(x, y, xr, yr, margin=3.0)` blends the grid's edge flat.
     - A `frame_change_post` handler writes `W.height(...)` into the vertices with `foreach_set`.
  5. Resolution: keep several grid cells per wavelength. 0.45 m over 0.09 m gives 5 cells.
     - STARBOY's sea was about 0.05 units per cell, about 0.5 m at plan scale (`audit/STARBOY_AUDIT.md:472`).
     - Aliasing limits are a practice note (unsourced).
  6. Splash, crown and V-sheet cannot come from a height field. Add particles, or validate against a reference simulation (audit test 4: one FLIP run at resolution about 64 of the strike only, compared on crown height and timing, `:489`).
  7. Hand the contact table to the lighting and materials skills for spray, foam, wetness and sea colour.
     - Droplets must streak at the motion stage (shutter 0.5).
     - The demo's water is a dark Principled (0.015, 0.035, 0.045), roughness 0.035, under a low sun behind the action for glints.
- **Scripts:** `water.height`, `contact_field`, `swell`, `onset_time`, `t_of`, `edge_window`, `DEFAULT`; `demo_water_contact.py` (`water_meshes`, `deform`).
- **References:**
  - SOURCES L8, Fluid Domain Settings (Mantaflow), https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/settings.html (Blender 3.6).
  - SOURCES L9, Fluid Domain Cache, https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/cache.html (3.6).
  - SOURCES C12, motion blur limitations ("bake physics first"; Auto Smooth disables deformation blur), https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html (3.6).
- **Common mistakes** (STARBOY case a, `audit/STARBOY_AUDIT.md:440-490`; frames `audit/evidence/starboy/a1–a3`):
  - The height field "cannot fold, break or throw sheets", and the reaction was "a closed-form ring-wave formula, not a simulation" (`:471-475`).
  - Glass-sphere droplets read as "glass marbles", and were below a pixel in r1 (`:476-477`).
  - Foam was "a flat white stroke" (`:242`, `:452`).
  - "Nothing gets wet" (`:480`).
  - The sea reads as cream or wet sand, with brown blobs (HYPOTHESIS: a near-black mirror reflecting a pale sky, `:481-482`).
  - The bad variant starts ripples 4 frames late.
  - Cost: STARBOY rewrote a 157,035-vertex sea every frame, and scene sync took 21–24 % of frame time (`:262-265`). Time your grid at the blocking stage.
- **How to test:**
  - RIPPLE-SYNC-TIME:n (onset − measured contact ∈ [−1, +1]) and RIPPLE-SYNC-PLACE:n (≤ 0.15 m).
  - Render-side tests the audit proposed, not scripted (`:486-490`):
    - sea saturation ≥ 25 in the lower 45 % of the frame;
    - fastest droplets streak ≥ 3 px with blur;
    - no droplet pixels within 2 px of the gold 2 frames after contact.
  - Check deformation blur on the water at the motion stage.
- **Needs Director approval:** the look and scale of the water's answer, at speed, with sound. Any simulation or paid generation spend.

## 4. Camera and staging for contact

- **Principle:** contact is read where object, surface and reflection meet.
  - A camera low near the waterline shows the gap between object and reflection close at the touch (practice note, unsourced).
  - Keep the touching object in the safe area, and keep geography across the three verbs.
- **Steps:**
  - Demo camera: 32 mm, eye-level, tracking. The aim follows the emblem with `R.smooth_follow(…, 24, 0.18)`, and the position with lag 0.35 s.
  - STARBOY's captions on `a1–a3` read: B09 "40 mm at the waterline, tracking"; B10 "35 mm at the waterline, three-quarter front"; B11 "30 mm a little above the water, tracking the curve".
- **Common mistakes:**
  - At 564→565 Dwennimmen is cut by the top edge. At 600→601 the scale and height jump (`audit/STARBOY_AUDIT.md:456-457`).
  - In B11 the other four symbols are small (`:454`).
- **How to test:** `python3 ${CLAUDE_SKILL_DIR}/../cinematography/scripts/camera_qc.py OUT/track.json --camera Camera --subject Emblem --out OUT/qc_camera` (SUBJ-IN-FRAME, SUBJ-IN-SAFE, CAM-CROSSING); `../../cinematography/references/continuity-and-transitions.md` for the cuts.
- **Needs Director approval:** framing and cut order.

## 5. Hand-off: touch, then rise

- After the last touch the object climbs (the demo exits on `ease_out_cubic`).
- The Director's order is: lower hover, touch, then gain height and ascend.
- Continue in [../../cinematography/references/horizon-cloud-ascension.md](../../cinematography/references/horizon-cloud-ascension.md). Do not let the camera climb in lockstep with the symbols.

## Run it

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_water_contact.py -- --out OUT
python3 $D/scripts/contact_qc.py OUT/track.json --object Emblem --out OUT/qc_contact   # [--touch-tol 0.01 --max-dip 0.08 --min-drop 0.03 --max-drop 0.30]
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_water_contact.py -- --out OUT_bad --opt variant=bad
python3 $D/scripts/contact_qc.py OUT_bad/track.json --object Emblem --out OUT_bad/qc_contact             # expect FAIL
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_water_contact.py -- --out OUT --render 1 --stage blocking
```

## Benchmark checklist

- [ ] A contact table per symbol (verb, frames, points, losses), approved before rendering.
- [ ] CONTACT-TOUCH on every planned frame, measured from the exact lowest vertex against `W.height`.
- [ ] CONTACT-MEASURED (no missing or unplanned touches) and CONTACT-NO-PENETRATION.
- [ ] RIPPLE-SYNC-TIME ±1 f and RIPPLE-SYNC-PLACE ≤ 0.15 m. Strike spray or crown designed separately.
- [ ] CONTACT-MOMENTUM 3–30 % and CONTACT-REBOUND on each touch (skim). MOT-ACCEL-KICK clean.
- [ ] Rendered at the motion stage with blur: droplets streak and do not bead.
- [ ] Rise only after the last touch, then the ascent hand-off.
- [ ] The Director's verdict at normal speed with sound, recorded verbatim. AI critic scores never count as approval.
