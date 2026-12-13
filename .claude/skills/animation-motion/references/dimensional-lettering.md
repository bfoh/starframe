# Dimensional lettering (PRIORITY BENCHMARK)

3D letters read as *dimensional* only when the audience sees their sides. That means arrival paths mostly in the picture plane, a turn that shows the extrusion while the letter travels, and real light on the bevels. Translating toward a front-on camera reads as a fade or zoom, not as depth.
Both client projects failed here. STARBOY's assemblies "read partly as lifts". HOME MADE's bevelled letters arrived front-on and the Director asked "are the letters still 3D?".
The lock-up must still land *exactly*: clearance between neighbours in motion, settle order as planned, final pose error under 1e-5 m and 0.01°. See [../../studio-identity-typography/references/wordmark-assembly.md](../../studio-identity-typography/references/wordmark-assembly.md) and [../../studio-identity-typography/references/final-frame-lockup.md](../../studio-identity-typography/references/final-frame-lockup.md).

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `motion_qc.py`)
> - `demo_lettering.py`, "FRAME": PASS.
>   - Accelerando stagger, starts [6, 18, 28, 35, 41] (computed from `stagger(5, 6, 12, "accelerando", 0.8)`).
>   - Arcs mostly in the picture plane; spacing 1.18; clearance in motion 12.7 mm; settle order L0..L4.
>   - At spacing 1.0 the final R/A bevels touched: 0.05 mm (LAYOUT-CLEARANCE). The demo's code comment says 1.08 also touched.
>   - Arrival spring (ω 13, ζ 0.55, 26-frame guide) overshoots 1.15 % of travel (computed; the docstring says "~3 %").
> - `lettering.split_letters` once merged a kerned pair, so "FRAME" became four letters. It is fixed: islands merge only when overlap ÷ narrower width > 0.6.
> - Wordmark assembly (studio-identity-typography, `demo_wordmark_assembly.py`):
>   - v1 raised the star *through* its enclosing ring in the same plane: clearance 1.18 mm, FAIL.
>   - v2 PASS: clearance 6.73 mm, final position error 0, rotation 1.2e-5°. In v2:
>     - the container arrives along the view axis from behind;
>     - the nested glyph rises first;
>     - the letters rise from fully off-frame;
>     - all arrivals are critically damped.
> - Thresholds:
>   - MOT-FINAL-POS ≤ 1e-5 m; MOT-FINAL-ROT ≤ 0.01°.
>   - MOT-CLEARANCE: min distance in motion ≥ min(min_clear 5 mm, final distance).
>   - LAYOUT-CLEARANCE: WARN if the final distance is under 5 mm.
>   - MOT-ORDER; MOT-DEPTH-SHARE: WARN above 0.5.

## 1. Picture-plane arcs, not depth travel

- **Principle:** movement across the screen shows shape change, and movement along the lens axis shows only size change.
  - Assembly read as assembly keeps most travel in the picture plane.
  - Depth travel reads as a lift, a zoom or an opacity fade.
- **When to use:** every letter or glyph arrival.
  - Exception: a *container* glyph that encloses another arrives along the view axis from behind, so it never sweeps through what it encloses (wordmark v2). Accept the depth-share WARN there and record why.
- **Steps:**
  1. Build the letters:
     - `word = LT.text_mesh(text, size=1.0, extrude=0.06, bevel=0.008, bevel_res=2, font_path=None, spacing=1.0, name="Word")`;
     - stand it up (`rotation_euler = (90°, 0, 0)`, facing −Y);
     - `bpy.context.view_layer.update()`;
     - `letters = LT.split_letters(word)`, which returns `[(obj, final_location)]` left to right with origins at each letter's bottom-centre.
  2. Start each letter below and to the side of its mark, with only a small depth offset. The demo uses `start = final + (side*0.9, -0.35, -1.2)`.
  3. Path: `MP.quad_arc(start, final, lift=(side*0.35, 0.0, 0.1))`. The lift is sideways and up, not toward the lens.
  4. Progress: `prog = MP.arrival(frames, f0, f0 + 26, lambda u: u, overshoot_omega=13.0, zeta=0.55)`. Clamp u to 0–1 for the path, and continue any overshoot along the final tangent (×0.4 in the demo).
- **Scripts:** `scripts/lettering.py` (`text_mesh`, `split_letters`); `scripts/motion_plan.py` (`quad_arc`, `arrival`, `stagger`); `examples/demo_lettering.py`.
- **References:**
  - SOURCES T1, Text Properties (Blender 3.6), https://docs.blender.org/manual/en/3.6/modeling/texts/properties.html: Character Spacing; Extrude and Bevel shared with curves.
  - SOURCES M3, Curve Extrude and Bevel, https://docs.blender.org/manual/en/3.6/modeling/curves/properties/geometry.html: Extrude runs "along ±local Z", so total depth ≈ 2 × (extrude + bevel). The bevel adding to both faces is a practice note.
  - SOURCES A6 (Arc), https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation.
- **Common mistakes:**
  - STARBOY O5: "Adinkrahene, Gye Nyame and Dwennimmen read partly as lifts: much of their assembly is in depth" (`audit/STARBOY_AUDIT.md:146`). The project rule became "assembly moves should be in the picture plane" (`:172`).
  - HOME MADE v1: "letters travel 2.4 units in depth with opacity reaching 1 at 35 % of the move" (`audit/HOMEMADE_AUDIT.md:159`).
  - HOME MADE v2 "rise": translation (0, 0.8, −0.18) "with **no rotation**" toward a front-on 85 mm camera (`:160`).
- **How to test:**
  - MOT-DEPTH-SHARE per letter: share of travel along the camera axis, WARN > 0.5. The coordinated demo measured 0.018–0.028.
  - `video_motion.py` cannot see depth. Render the motion stage.
- **Needs Director approval:** whether the arrival reads as assembly. This is judged at speed.

## 2. Turn to show depth

- **Principle:** depth is seen on the sides and bevels.
  - A letter that turns as it arrives shows its extrusion, and lit bevels draw its edges.
  - It must finish the turn *before* the hold, so the word is legible and still.
- **When to use:** any 3D type that must "read as 3D" while ending front-on.
- **Steps:**
  1. Turn about the vertical axis, driven by the same progress as translation:
     - `rot = (radians(90), 0, radians(TURN * (1 - p)))`.
     - TURN is 70° in the lettering demo and 60° in the wordmark demo.
     - Progress above 1 makes the turn overshoot with the translation, which reads as weight (`MP.slerp_angles` has the same idea).
  2. Give the letters real thickness.
     - The demo uses `size=0.9, extrude=0.07, bevel=0.012`: total depth 0.164 units on a 0.9 size (derived from M3).
     - HOME MADE ident_v3 used 7.2 px on about 90 px of cap height (about 8 %) and read as flat text. v2 used 26 px on 90 px (29 %) (`audit/HOMEMADE_AUDIT.md:194`, `:458`).
  3. Light the bevels: thin strip area lights at the sides. The demo uses `area_light("StripL", 180, …, size=0.12, size_y=3)` and the same for StripR. Lighting detail is in the lighting skill.
  4. Do not start nearly edge-on unless legibility is planned. HOME MADE's swing variant starts at 88° (`:455`), and the audit flags it as a legibility risk (e-T6, `:500`).
- **Scripts:** `demo_lettering.py` (`st(f)`); `motion_plan.slerp_angles`.
- **References:**
  - SOURCES T1 and M3 (above).
  - SOURCES T8, Imaginary Forces' Thunderbolts* logo: a 3D wordmark the camera moves "in, around, and through the passageways of each letter", https://motionographer.com/quickie/imaginary-forces-thunderbolts-marvel-studios-logo-reveal/. That is depth shown by the camera, not by the letters.
- **Common mistakes:**
  - "the front-on lock-up hides the extrusion, and the letter motion adds no parallax" (`audit/HOMEMADE_AUDIT.md:479`).
  - The reveal is led by opacity or colour instead of motion (`:486`).
  - The STARBOY Director's ban: "Do not simply reveal completed sculptures through opacity, scale changes or sudden mesh substitutions" (`audit/STARBOY_AUDIT.md:124`).
- **How to test:**
  - Plan: MOT-FINAL-ROT ≤ 0.01° (the turn completes).
  - Pixels, the audit's proposed test e-T1, not scripted (`audit/HOMEMADE_AUDIT.md:495`): side+bevel pixels ÷ letter pixels ≥ 15 % during the first half of each arrival, measured with a material-ID pass.
- **Needs Director approval:** "are the letters 3D?". This is asked of the Director (or a blind panel, e-T2) at normal speed, not answered by a critic.

## 3. Stagger and reading order

- **Principle:** letters arriving in reading order, with shrinking gaps (accelerando), build momentum into the lock-up. Overlapping arrivals read as one gesture.
- **Steps:**
  - Demo: `starts = MP.stagger(len(letters), 6, 12, rhythm="accelerando", accel=0.8)`, each arrival 26 frames.
  - Wordmark: `stagger(n, 26, 7, "accelerando", 0.88)`, after the emblem glyphs.
  - Keep the brand order the client gives. The HOME MADE CEO asked for the name "right after the logo reveals" (`audit/HOMEMADE_AUDIT.md:484`).
- **Scripts:** `motion_plan.stagger`; `motion_qc.py --order L0,L1,L2,L3,L4`.
- **References:** SOURCES A6 (Timing; Follow through and overlapping action).
- **Common mistakes:**
  - The first letter appearing alone: "H appears alone at f556" (`audit/HOMEMADE_AUDIT.md:451`).
  - A 0.11 s left-to-right stagger with a gold-edge flash reads as a type-on (HYPOTHESIS, `:489`).
  - Macro glides over the name before the emblem broke the brand order (`:453`, `:484`).
- **How to test:** MOT-ORDER, where settle frames (within 1 % of travel) must follow the order.
- **Needs Director approval:** the rhythm, and its sync to the sound logo.

## 4. Clearance: neighbours never touch

- **Principle:** letters sit millimetres apart in the lock-up.
  - Overshoot, rotation and crossing arcs can make neighbours graze in motion even when the final layout is clean.
  - Measure every frame on vertex samples.
- **Steps:**
  1. Spacing first:
     - set `spacing=` in `text_mesh` until LAYOUT-CLEARANCE is clean (1.18 for "FRAME" at size 0.9 with bevel 0.012);
     - a bevel that touches in the final layout is a layout issue, not a motion issue.
  2. Split safely. `split_letters` groups islands by x-overlap, so an i's dot stays with its stem, while kerned neighbours (A next to V) stay separate.
  3. Overshoot points along the final tangent. With millimetre gaps use ζ = 1 (`arrival(…, zeta=1.0)`), as the wordmark does.
  4. Export points: the demo's spec `"points": names` → `points.npz` (≤ 300 sampled vertices per object per frame).
- **Scripts:** `lettering.split_letters`; `bl.export_points(path, names, frames, max_pts=300)`; `motion.clearance` (uses scipy's KD-tree if present, otherwise brute force).
- **References:** SOURCES M9, `mathutils.bvhtree` `overlap()` for exact mesh-overlap proofs, https://docs.blender.org/api/3.6/mathutils.bvhtree.html (3.6 API).
- **Common mistakes:**
  - The wordmark v1 star rose through its ring in the same plane: 1.18 mm, FAIL (measured).
  - The clearance is between *sampled* vertices, so the true surface gap can be smaller. Keep a margin, or check a final candidate with BVH overlap (practice note derived from the code).
- **How to test:** `motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order L0,L1,L2,L3,L4`.
  - MOT-CLEARANCE reports the closest pair, frame and final distance.
  - LAYOUT-CLEARANCE WARN lists pairs under 5 mm in the final layout.
- **Needs Director approval:** none for clearance (it is geometry). The Director judges whether near-misses *look* deliberate.

## 5. Exact lock-up and hold

- **Principle:** the last frame is the brand.
  - Every letter lands exactly on its layout pose, then holds still.
  - For a logo wordmark, the final frame must match the approved 2D silhouette.
- **Steps:**
  1. Record targets: `targets[o.name] = [v for row in (Translation(final) @ Euler((90°,0,0)).to_matrix().to_4x4()) for v in row]`, and return `"extra": {"targets": targets}`.
  2. Springs land exactly: `spring_follow` fades the residual over `exact_end_frames=6`.
  3. Hold. There is no motion after the last settle, and the camera holds too (see `camera-moves.md`).
  4. For a logo, use the studio-identity-typography pipeline:
     - `logo_to_3d.ray_align(objs, data, lens=135.0, …)` and `frame_final(cam, data, mode="persp", lens=…)`;
     - then `silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette`.
     - [final-frame-lockup.md](../../studio-identity-typography/references/final-frame-lockup.md) explains why the shortest passing lens gives the most depth.
- **Scripts:** `motion_qc.py`; `studio-identity-typography/examples/demo_wordmark_assembly.py`, `demo_logo_final_frame.py`.
- **References:**
  - SOURCES T4, Convert to Mesh (text), https://docs.blender.org/manual/en/3.6/scene_layout/object/editing/convert.html.
  - SOURCES T5 and T6 (`find_contours`, `hausdorff_distance`), T7 (IoU), https://scikit-image.org/docs/stable/api/skimage.metrics.html (0.26.0).
- **Common mistakes:**
  - A structural conflict: "resolve into the approved flat logo" plus "name after emblem" plus "true dimensional 3D" (`audit/HOMEMADE_AUDIT.md:484`). Solve it with depth shown *during* arrival (sections 1–2) and an exact front-on landing, or a camera glide across already-arrived letters (e-T3, `:497`).
  - Tone mapping grey-shifted the white faces: 204/198/186 against 252/251/252 (`:461`, `:485`). This is a lighting-skill issue.
- **How to test:** MOT-FINAL-POS ≤ 1e-5 m; MOT-FINAL-ROT ≤ 0.01°; the silhouette checks in the typography skill.
- **Needs Director approval:** the lock-up and its hold length, at normal speed with sound.

## Fonts and licensing

- `text_mesh` uses Blender's built-in font by default. Pass `font_path` only for a licensed font.
- Never copy a client's font into the shared library.
- A logo wordmark is traced outlines (studio-identity-typography), not retyped text.

## Run it

```bash
D=${CLAUDE_SKILL_DIR}
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_lettering.py -- --out OUT
python3 $D/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order L0,L1,L2,L3,L4
blender36 -b --factory-startup --python-exit-code 1 --python $D/examples/demo_lettering.py -- --out OUT --render 1 --stage motion
```

## Benchmark checklist

- [ ] Travel mostly in the picture plane (MOT-DEPTH-SHARE ≤ 0.5), with any exception recorded.
- [ ] Every letter turns during arrival and the turn completes (MOT-FINAL-ROT ≤ 0.01°).
- [ ] Real extrusion (≈ 2 × (extrude + bevel)), with lit bevels.
- [ ] Accelerando stagger in reading or brand order (MOT-ORDER). No lone first letter.
- [ ] MOT-CLEARANCE PASS and LAYOUT-CLEARANCE clean. ζ = 1 where the gaps are millimetres.
- [ ] Exact landing (MOT-FINAL-POS ≤ 1e-5 m) and a still hold. The silhouette matches for logos.
- [ ] The Director answers "are the letters 3D?" at normal speed. AI critic scores never count as approval.
