# Recipe: premium 3D letter arrival (supplement Skill 1)

Status: **proof_rendered** on HOME MADE PRODUCTIONS (c1 v5: approach along the MOVING camera's ray, light-up
from black; v6 with PRODUCTIONS yaw 0 is rendering). v2–v5 each failed something a critic saw. Not approved,
not production-ready.

## Intent
Each letter arrives from darkness in depth, slows down convincingly, sets down onto
its baseline, and the word resolves exactly into the approved lock-up, then holds.
HOME MADE audit question this answers: "are the letters still 3D?". A letter
travelling mostly along the view axis reads as a scale fade, not an arrival.

## Build (Blender 3.6, `scripts/letter_arrival.py`)
1. Trace (TRACE-IOU ≥ 0.99), `logo_to_3d.build` (depth 3.5 % H, rim-only bevel
   min(0.4 % H, 0.25 × stroke)), `brand_frame_data(data, (1920,1080), BOX)`,
   `ray_align`, `frame_brand(cam, bdata, 85)`.
2. `plan_word(objs_in_reading_order, start, interval, travel, depth, lateral, lift,
   yaw_deg, seat, rhythm="accelerando", approach="ray", cam=LOCK_CAM)`, once per word,
   then `bake_plan(plan, frames, cam_locs={f: camera location})` (run `camera_settle` first). With
   `approach="ray"` and `cam_locs` each letter stays, on EVERY frame, on the render camera's ray through its
   own seat. It grows in place, and the seat sets it down along that ray (lead 1, 1, 1). Rays from the
   lock-up camera alone slid 0.045–0.054 W while the camera settled (v4, LA-SLIDE).
3. **Out of darkness:** `light_up([white, gold], {letter: (f0, f0 + 12)}, frames)` gives a per-letter mix
   with black (Attribute OBJECT `sf_vis`, min_jerk). A dense `depth_gate` "curtain" sits BEHIND every start
   for a black ground (without it the ground was (9, 9, 13) and the unlit letters showed as a black word).
   The old gate in front of the letters coupled visibility to speed and popped (0–1 frames, v3/v4).
   `stops=S` keys in exposure stops (it spreads the pixels' rise but costs visible growth; see Failures).
4. `rule_draw(rule, inner_x, f0, f1, frames)` draws rules outward from the centre.
5. `camera_settle(cam, frames, f_end, yaw_deg=7, pitch_deg=3, dist_scale=1.15)`:
   min_jerk, lands exactly on the lock-up camera.

## Numbers that passed (HOME MADE, 24 fps, H = logo height)
| | HOME MADE | PRODUCTIONS |
|---|---|---|
| start / interval | 10 / 5 frames (accelerando ×0.92) | 58 / 2.2 frames (even) |
| travel | 34 frames | 28 frames (v4: 24) |
| approach | ray (v3: offset) | ray (v3: offset) |
| depth / lateral / lift | 3.0 H / 0 / 0.02 H (v3: 3.0 / 0.5 / 0.12; v2 depth 0.6 H) | 2.4 H / 0 / 0 (v3: 2.4 / 0.3 / 0) |
| yaw / seat | 40° / 0.04 H | 0° (v5: 30°) / 0.02 H |
Timing curve "premium" cubic-bezier (0.33, 0, 0.12, 1). Seat path: cubic Bezier
P0 start, P1 = start + lead × (final − start), P2 = final + seat, P3 = final. The last tangent
points straight down. Lead is (1, 1, 1) for the ray approach and (0.5, 1, 0) for offset. Rules 88–112 ("gentle" 0.42, 0, 0.20, 1). Camera 1–112. Hold 112–150.

## Prove it
```
python3 scripts/letter_qc.py OUT/track.json --out OUT/qc_letters        # 15 checks (keyed values)
python3 scripts/letter_emergence_px.py OUT/frames OUT/track.json OUT/points.npz --out OUT/qc_emergence_px  # pixels
python3 ../cinematography/scripts/camera_qc.py OUT/track.json --out OUT/qc_camera --ease-ends
python3 ../animation-motion/scripts/motion_qc.py OUT/track.json --out OUT/qc_motion --points OUT/points.npz --order G..
python3 scripts/trace_ref.py LOGO.json --glyphs 0,..,N --box BOX --res 1600x900 --out REF.png
python3 scripts/silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette
```
MEASURED on c1 v2: letter_qc 12/12 PASS (seat 14.6°, landing depth 1.6e-5 m, decel
share 0.79, screen travel 0.111 W, peak 0.026 W/frame, pre-roll 0.02, hold 1.58 s);
camera and motion PASS (clearance 0.0068); silhouette IoU 0.984. Negative control
(`--opt variant=bad`: short linear axis-only travel with a spring) FAILS letter_qc on
8 checks while motion_qc and camera_qc PASS: the new checks see what the old ones
could not.

## Failures met and fixed (lessons library)
- **v5: PRODUCTIONS arrived "as bright specks"; HOME MADE letters seemed to "jump to full size and white in
  one frame"** (critic). LA-EMERGE (keyed) passed at 7 frames. The new pixel check measured the PRODUCTIONS
  letters emerging in 1–2 frames and flashing up to 4.6× their landed rise. A/B with yaw 30° → 0°: the flash
  fell to 0.64 and emergence rose to 4–14 frames. Fix v6: yaw 0 for PRODUCTIONS. HOME MADE in pixels: the box
  mean takes 7–12 frames (largest step 9–15 %), and the track grows continuously (largest step 3.6–6.4 % of
  landed size), but the bright part (box p95) rises in 3–4 frames, and the v6 critic saw the snap again at the same
  frames: it is confirmed on the bright part (still open in v6). The cause: the white
  letters sit on the Filmic shoulder (linear 0.5 ≈ 88 % of full display). Exposure-stop keying
  (`emerge_stops=3.5`) spread PRODUCTIONS to 9–14 frames but cut on-screen visible growth to 0.02–0.36,
  so it is an option, not the default.
- **v4: every letter slid 15–30 px down-left in parallel** (critic). The rays came from the lock-up camera
  while the render camera was still settling. Fix v5: rays from the camera at each frame (LA-SLIDE 0.054 → 0.007).
- **v3/v4 letters popped on**: the gate went 10 → 90 % in 0–1 frames at peak speed. No gate setting gave
  emergence ≥ 6, growth ≥ 0.15 and a finished depth together, so v5 replaced it with light_up.
- **v3 read as "a sideways slide-in"** (critic). It passed letter_qc. MEASURED from the track: offset
  starts (final + lateral, depth, lift) all project near ONE screen point behind the emblem. Letters
  far from it slid 0.15–0.24 frame widths while visible (the H about 95 px at 480, against the reading
  direction), H/O/M/E were seen through the reel's openings, and PRODUCTIONS letters crossed the
  word gap. Fix: `approach="ray"`, visible path 0.06–0.07 W. On the way, two QC definitions were
  corrected: LA-OVERSHOOT counts the final approach only (as documented), and LA-BASELINE-DIP is
  measured as seen from the lock-up camera. A letter far back on a ray is lower in world z but
  above its baseline on screen. The first ray build kept lead (0.5, 1, 0), so the letter rose into
  place from below (screen dip 0.048 m). Fixed with lead (1, 1, 1).
- Rule specks from frame 1 (luma 29–30 on black; a bevelled rule at x-scale 0.001). Fix: rule_draw
  keys `hide_render` until the draw starts (v4: luma 1).
- **v2 read as "a sideways type-on"** (zero-context critic). It passed all 12 checks. MEASURED: the
  depth move happened behind the gate (visible growth 0.02–0.06), and at 85 mm / ~5.7 m even 0.6 H
  of depth is only ~10 % growth. Fix: 5× deeper start, gate near face at 1.5 H, a new
  LA-VISIBLE-GROWTH check, and screen travel counted only while visible. The lesson: QC that measures
  motion the viewer cannot see will pass a shot that fails its intent.
- Seat angle 64–73°: depth was still closing while the letter landed. Fix: lead_y 1.0, plus LA-LANDING-DEPTH.
- Grey "ghost" letters before arrival: the gate was too thin (16–39 % transmittance). Fix: solve its density, plus LA-PREROLL.
- Camera jerk kick at the end of a bezier settle. Fix: min_jerk.
- motion_qc counted the camera's dolly as letter depth motion. Fix: `camera_frame="last"`.

## Open
- mesh_integrity: 7 of 26 HOME MADE glyphs still fail (see SF-RIM-ONLY-BEVEL).
- v5 critic, not yet addressed: half-arrived letters read as lowercase ("HOMe"); there are lulls at f1–10 and
  f47–59; the still hold is about 0.95 s (f127–150).
- The rhythm, the white satin and the hold length are the Director's call at normal speed.
- INTERPRETATION: the accelerando reads as confidence; not yet watched at normal speed.
- With the ray approach LA-SCREEN-TRAVEL warns (0.009 W in v5). The 3D read rests on the growth
  (LA-VISIBLE-GROWTH 0.19 keyed; 0.24–0.56 on screen) and the HOME MADE yaw turn. Whether it reads as a
  flat 2D scale-up is for the Director at normal speed. The v5 critic called it "fading in and growing on the spot".
