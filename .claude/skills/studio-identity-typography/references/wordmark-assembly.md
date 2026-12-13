# Wordmark assembly: arrival designed backwards from the lock-up

**Summary.** Assemble a logo's glyphs so that the animation's last frame *is* the approved lock-up: every path is solved from the final glyph matrices.
Each glyph's arrival comes from its role in the logo's own geometry: **container**, **nested** or **letter**.
Final pose, clearance and the final-frame silhouette are measured. Whether it feels right is the Director's call at normal speed.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - **v1** raised the star through its enclosing ring in the same plane: clearance **1.18 mm, FAIL**.
> - **v2** arrival plan, **PASS**, clearance **6.73 mm**, final position error **0**, final rotation error **1.2e-5°**:
>   - the container arrives along the view axis from behind, moving from frame 1;
>   - the nested glyph rises from below first;
>   - the letters rise from fully off-frame with an accelerando stagger;
>   - zeta = 1.0.
> - **Latest pipeline run** (85 mm, ray-aligned, 120 frames at 24 fps; `PIPELINE_SUMMARY.md` §4 and `assembly/qc_motion.md`):
>   - `MOT-CLEARANCE` 6.8 mm, closest pair G07/G08 at frame 90, final distance 7.07 mm;
>   - every `MOT-FINAL-POS` 0, `MOT-FINAL-ROT` 1.195e-5°;
>   - final-frame `SIL-IOU` 0.9924 PASS;
>   - `MOT-DEPTH-SHARE` WARN = 1.0 on the container, which is by design (see section 3);
>   - settle frames: nested 38, container 48, letters 58 to 95.

---

## 1. Glyph roles from the logo's geometry

**Principle.** Roles come from bounding-box containment in the trace (`examples/demo_wordmark_assembly.py:51-60`):
- **nested**: a glyph whose box lies inside another glyph's box, such as the star inside the ring.
- **container**: a glyph that holds a nested one, such as the ring.
- **letter**: everything else.

Counters (holes) are part of their own glyph and never create a role. The test logo gives 1 container, 1 nested glyph and 9 letters.

**When to use.** For the first plan of any logo assembly, before any creative variation.

**Steps**
1. Trace the master (`logo-reconstruction.md`). Glyph groups come out sorted left to right.
2. Print the roles. In Blender's Python, `roles(data)` from the demo returns one role per group.
3. Check the roles against `logo_overlay.png`. Bounding-box containment can misclassify, for example a letter sitting inside the box of a large swash or underline. Override the roles explicitly when it does (practice note, unsourced).

**Scripts.** `${CLAUDE_SKILL_DIR}/examples/demo_wordmark_assembly.py` (`roles`, `build`).

**References.** No external source. The rule is STARFRAME's own and was measured above.

**Common mistakes**
- A logo clipped by the frame edge loses its enclosure, and the container is never detected (the v1 test-logo ring; see `logo-reconstruction.md` section 2).

**How to test.** The printed roles match a manual reading of the overlay.

**Needs Director approval.** The arrival concept per role, which is a creative choice.

---

## 2. Solving every path backwards from the lock-up

**Principle.** The lock-up is the anchor of the plan, so it must be known before any motion is written.
- Read each glyph's final matrix (`L3.final_matrices`) **before** animating.
- End every path at exactly that location and rotation.
- Bake every frame of the plan with LINEAR keys, so that F-curve auto handles cannot reinterpret a timing curve (`lib/starframe/bl.py:4-6`).
- Keep the camera on the lock-up framing (`frame_final`) and ray-align the glyphs at the same lens. The last frame then reproduces the master's silhouette while the letters keep real depth in motion.

**When to use.** For every assembly that ends on the logo.

**Steps (as in `demo_wordmark_assembly.py:63-122`)**
```python
glyphs = L3.build(data, mat=gold, z_center=1.0)
L3.ray_align(glyphs, data, lens=85.0, z_center=1.0)
L3.frame_final(cam, data, "persp", 85.0, z_center=1.0)
finals = L3.final_matrices(glyphs)                       # the anchor
path = MP.quad_arc(start, loc_f, lift=lift)              # ends at loc_f exactly
prog = MP.arrival(frames, f0, f1, lambda u: u, overshoot_omega=11.0, zeta=1.0)
bl.bake(g, frames, st)                                   # every frame, linear
```
Run it, then measure:
```bash
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 \
  --python ${CLAUDE_SKILL_DIR}/examples/demo_wordmark_assembly.py -- --out OUT \
  --opt logo=productions/NAME/brand/logo.json --opt lens=85 --opt align=rays --render 1 --stage motion --every 1
```
- `demo.main` writes `track.json`, with the targets in `extra`, and `points.npz`. `QC` reads both.

**Scripts**
- `${CLAUDE_SKILL_DIR}/scripts/logo_to_3d.py`
- `${CLAUDE_SKILL_DIR}/../animation-motion/scripts/motion_plan.py`: `quad_arc`, `arrival`, `stagger`.
- `lib/starframe/bl.py`: `bake`, `export_track`, `export_points`.

**References.** SOURCES **A6**, Twelve principles: arcs and slow in/slow out. https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Common mistakes**
- Animating forward and "landing roughly". `MOT-FINAL-POS` then fails at a limit of 1e-5.
- Letting Bezier auto handles add a silent overshoot. Use the baked linear keys.

**How to test**
- `MOT-FINAL-POS:<glyph> <= 1e-5` and `MOT-FINAL-ROT:<glyph> <= 0.01°`.
- Final-frame `SIL-IOU >= 0.98` (`final-frame-lockup.md`).

**Needs Director approval.** None for exactness itself. That is a hard requirement.

---

## 3. Arrival design per role

**Principle.** Each arrival follows from what the glyph encloses or is enclosed by (`demo_wordmark_assembly.py:89-103`).
- **Container**
  - Frames 1-46.
  - Starts 2.5 x the logo height **behind** the lock-up on the view axis, turning 30° about the vertical.
  - Moving along the view axis means it can never sweep through what it encloses.
  - It moves from frame 1, with no static pre-roll.
- **Nested**
  - Frames 4-32.
  - Rises from **fully below** the frame edge. The drop is (z_final - frame_bottom) + half its height + 3 % of the logo height.
  - Arcs with a lift of -0.06 x height and turns 60°.
  - It reaches its place **before** the container reaches its depth.
- **Letters**
  - Start frames from `MP.stagger(n, 26, 7, rhythm="accelerando", accel=0.88)`, each lasting 26 frames.
  - Rise from fully off-frame below, turning 60° to face front, with a lift of -0.04 x height.
  - The turn shows their sides catching light, so their depth reads.
- **All roles**
  - Critically damped (zeta = 1.0, `overshoot_omega=11.0`).
  - Neighbours are millimetres apart in the lock-up, and an overshoot would collide.

**When to use.** As the default plan. Creative variants must keep the role logic, or show by measurement that they are still collision-free.

**Steps**
1. Read the settle frames in the `qc_motion.md` notes. They give the real reading order.
2. If the brief fixes an order, encode it and check it with `--order`. HOME MADE's CEO asked "if the name can come right after after the logo reveals" (`audit/HOMEMADE_AUDIT.md:92`), and no critic flagged the wrong order (`:311`). For that order, letters must start after the container settles. In the demo they overlap: letters start at frame 26, the container settles at 48.
3. Reveal by motion, not by opacity.

**Scripts.** `motion_plan.arrival`, `stagger`, `quad_arc`. `motion_qc.py` (`MOT-DEPTH-SHARE`, `MOT-ORDER`).

**References**
- SOURCES **A5**, Damped springs (Juckett 2012): zeta = 1 is critically damped. https://www.ryanjuckett.com/damped-springs/
- SOURCES **A4**, Spring-It-On: critical when damping = 2√stiffness. https://theorangeduck.com/page/spring-roll-call

**Common mistakes**
- **Moving a nested glyph through its container's band in the same plane.** v1 clearance was 1.18 mm (measured, STARFRAME demo, 20 Nov 2026).
- **Overshoot.** ident_v3 used a `back_out(s, 1.1)` overshoot that the later brief bans (`audit/HOMEMADE_AUDIT.md:487`). The HOME MADE brief says: "Avoid random rotations, rubbery bouncing and collisions" (`:109`).
- **Reveals led by opacity or colour read as 2D type-on** (`:486`). Letters translating front-on along the view axis with no rotation read as a fade (`:158-161`, `:479-481`). The Director had to ask "are the letters still 3D?" (`:93`).
- **Travel in depth reads as a lift or a scale change** (`audit/STARBOY_AUDIT.md:146`). The container's `MOT-DEPTH-SHARE` of 1.0 is that trade-off: accepted only if the Director, watching at normal speed, reads it as arrival and not as zoom.

**How to test**
- `MOT-ORDER` when an order is specified.
- `MOT-DEPTH-SHARE <= 0.5` (WARN) on letters.
- `MOT-ACCEL-KICK` empty.

**Needs Director approval.** The arrival concept, the order of name versus emblem, and every WARN that is accepted (each at normal speed, `normal-speed-review.md`).

---

## 4. Clearance

**Principle.**
- `bl.export_points` samples up to 300 world-space vertices per glyph per frame.
- `motion_qc` finds the closest pair over the frames up to `--clearance-until` and compares it with `min(--min-clearance, that pair's final distance)`. Pairs designed to sit close in the lock-up are therefore not false alarms.
- `LAYOUT-CLEARANCE` warns when a pair is already closer than the limit in the final layout, meaning touching bevels or kerning (`motion_qc.py:88-112`).
- Units are scene metres. With `--height-m 1.0`, 2 mm is 0.2 % of the frame height.

**When to use.** Every assembly proof, and after any change to timing, path or bevel.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/../animation-motion/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion \
    --points OUT/points.npz --min-clearance 0.002 [--order G01,G00,G02] [--max-final-error 1e-5]
python3 ${CLAUDE_SKILL_DIR}/scripts/silhouette_compare.py /path/to/APPROVED_MASTER.png OUT/final_mask.png --out OUT/qc_silhouette
```
- Sampling is sparse (300 points), so a thin feature can slip between samples. For pairs under about 5 mm, also check mesh overlap with a BVH (SOURCES M9 `mathutils.bvhtree` `overlap`; practice note, unsourced).

**Scripts.** `motion_qc.py` (`MOT-CLEARANCE`, `LAYOUT-CLEARANCE`), `bl.export_points`.

**References.** SOURCES **M9** `mathutils.bvhtree`, API 3.6: https://docs.blender.org/api/3.6/mathutils.bvhtree.html

**Common mistakes**
- Judging collisions from proof stills every 24 frames. A pass-through lasts a few frames.
- STARBOY's ribbon kept **33 self-overlaps** (`audit/STARBOY_AUDIT.md:614`).

**How to test**
- `MOT-CLEARANCE >= 0.002 m` (or the final distance, if smaller): PASS.
- `LAYOUT-CLEARANCE` empty.
- Then a full-frame motion proof (`--every 1`) through `review_pack.py`.

**Needs Director approval.** A clearance limit below 2 mm, and any accepted near-miss.

---

## 5. Proof and review of the assembly

**Principle.** The QC above proves that the plan was carried out. It cannot say whether the arrival is elegant. Motion is judged on every frame at the true frame rate.
- `run_logo_pipeline.py --every 24` makes proof stills only. `--every 1` is "the full motion proof" (`examples/run_logo_pipeline.py:12-13`).

**When to use.** Before asking for motion approval.

**Steps**
1. Render at the motion stage (480x270, 12 spp, blur on) with `--every 1`.
2. Build the review pack:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/review_pack.py 'OUT/frames/f%04d.png' --out OUT/review --fps 24 \
       --title "wordmark assembly v2" --intent "<Director's words>" --qc OUT/qc_motion.json OUT/qc_silhouette.json
   ```
3. A zero-context critic reads the strips. The Director watches `review.mp4`.

**Scripts.** `review_pack.py`, `gate.py`.

**References.** See `../film-quality-production/references/normal-speed-review.md`.

**Common mistakes.** The HOME MADE post-critic letter change was checked only on "every 4th frame" and two stills (`audit/HOMEMADE_AUDIT.md:314`). Within minutes the Director asked whether the letters were still 3D (`:315`).

**How to test.** `MOT-*` and `SIL-*` reports attached to the pack with `--qc`.

**Needs Director approval.** The motion stage: `gate.py approve PROD motion --quote "<their words>"`.
