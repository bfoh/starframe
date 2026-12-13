# MICAF ident 01: Direction A "Light in the cut", blocking v12 render 2 (V38 the tunnel, V39 the join)

**Status (3 Dec 2026): nothing is approved.**
- Render 2 is the one to watch. It is a 320×180 blocking proof built from v11 render 2, after your three messages below.
- Render 1 is kept whole in `render1/`, with its report (`render1/BLOCKING_V12_REPORT_render1.md`) and its two critics.
- No sound, motion stage or final render was started. Nothing paid was used.

## Your words (verbatim; `notes/DIRECTOR_NOTES.md`)
- "Fix the f248 join"
- With v09's f159 attached:

  > "after the burst forth of the light bars, it turns vertical and goes diagonal again. i would like you to add some
  > more animations to the light bars similar to what we had before , so let me from diagonal to vertical to the
  > attached image back to diagonal then continue"

- "make sure the diagonal to vertical light bars are not abandoned"

**How v12 reads them.**
- The roll from the diagonal to vertical stays exactly as v11 render 2.
- Upright, the wall folds into a tunnel like your image.
- The tunnel unfolds back to the diagonal while the wall rolls back.
- Then everything continues as before: the gather, the gold strand, the cut and shot B.
- The join after the cut is rebuilt (D-17).

The image is v09's own f159 (normalised cross-correlation 0.947). None of this is a stage approval. `gates.json` holds QC
and critic notes only.

## What render 2 changed, and why
Two critics read render 1 with no context (§4). Two of their claims were measured as real and fixable without changing
the timing:

1. **The colour below V.** Below the meeting point the sides swapped: orange at the lower left, red at the lower right,
   with a horizontal seam through V.
   - Cause VERIFIED from the plan: each strand was a whole line through V and kept one colour along its length.
   - Render 2 colours each ray by its own side of V, so every ray keeps its colour on both sides.
   - MEASURED at f217, 3–15 px either side of V's horizontal:

     | | above V | below V |
     |---|---|---|
     | left, render 1 | (156, 18, 24) | (160, 88, 37) |
     | left, render 2 | (156, 18, 24) | **(155, 18, 24)** |
     | right, render 1 | (161, 88, 37) | (155, 18, 24) |
     | right, render 2 | (161, 88, 37) | **(163, 89, 37)** |

   - Your image has the lower left red and the lower right orange, as render 2 now does.
   - See `sheets/colour_r1_vs_r2_f208-228.png`.
2. **The join.** In render 1 the line's lower end snapped up 38 px in two frames (f276–278), and the widening's visible
   bulk took about 6 frames.
   - A first try at render 2 (`diag/r2/`, not used) started widening before the draw-in had ended. It showed two
     prongs at f280–282 (`diag/r2a_join_fork.png`).
   - Render 2 does them in order. The line draws in over f275–283 and the keystone widens over f280–293 (both
     minimum jerk). The rim comes up over f287–293.

Everything else in render 2 is render 1's. VERIFIED, every frame: the two renders differ only in f205–236 (the colour)
and f276–294 (the join).

## Where it stands (MEASURED unless marked)
- **Length.** 436 frames, 18.17 s, 28 frames (1.17 s) more than v11. Shot A runs f1–274 and the cut is f274 | f275.
- **Unchanged frames (VERIFIED, every frame).**
  - f1–188 are v11 render 2's within 2 code values: the M, the burst forth and the roll to vertical (f150–188).
  - Shot B f295–436 is v11's f267–408 within 1.
  - f274, the last frame before the cut, is v11's f246 exactly.
- **The tunnel (V38), f190–250.** Upright, every strand tilts toward one point V on the gold strand, low in the frame
  (about y 144 of 180 at its highest, f218).
  - f188–192: upright and parallel (the edge strands lean ≤ 0.6°, computed).
  - f190–218: the tunnel opens, from a parallel wall to a fan of rays 3° apart around a dark point.
  - f218–250: it unfolds back into parallel strands, while the wall rolls back to 54.97° over f216–254. That is the
    same 38-frame leg as v11's return.
  - Each ray keeps the colour its strand had upright, above and below V: red on the left through orange on the right.
- **The join (V39, D-17).**
  - PLAN-JOIN-WIDEN is **0.139** at f286, against 0.29 in v11 and a ≤ 0.15 PROPOSAL limit.
  - The line's lower end draws in from the frame edge to the keystone over f277–280: 110 → 107 → 95 → 81 → 67 px along
    the axis. That is at most 14.6 px a frame; render 1 moved 22.4.
  - The line stays a line (4.4–5.2 px) until f282, then widens: 7.1, 10.8, 15.4, 20.7, 25.4, 30.1, 33.7, 35.9, 37.6 px
    (f283–291). That is at most 14 % of its widest in one frame.
  - From f284 the strand adds no pixel outside the keystone. At f280–283 it adds 4–124 faint px (luma ≤ 34) as it
    finishes drawing in (VERIFIED against a render without the strand, §3).
  - v11 jumped 29 % in one frame (f247→248) and left a line 32–36 px below the slab for four frames.
- **Camera A.** v11's path to f194, then a quintic ease over 24 frames into a slower creep: 2.09 → 1.23 mm a frame.
  - It reaches v11's position at the cut exactly (0 mm at f274).
  - Between, it runs ahead of v11 on v11's clock: 17.2 mm at f254, 3.4 mm at f270. That alone explains why f254–270
    differ from v11's f226–242 (INFERRED: the differences shrink with it).
- **Checks.** Plan checks: 45 of 52 pass, the same seven fails as render 1.
  - Five fails are v11's own, in unchanged frames: SPECTRUM-COVER, FACE-SAT, CUT-GREY-A, GLINT-SPILL and COMB-SEAM.
  - Two fails are v12's, ROLL-COVER and JOIN-TAIL. Both were tested again on render 2. A missing strand and a hanging
    line are ruled out (§3).
- **Line motion in the tunnel (D-48).** Unchanged from render 1. The tunnel's strands move fast near V while it opens
  and unfolds.
  - The median shift is 1.45 spacings per frame at f203.
  - 18 frames are above v11's 0.4 roll limit (f201–209, f231–239).
  - At blocking there is no motion blur, so this may read as shimmer near V. D-48 asks what you want.
- **Against your image (OBSERVED; `sheets/ref_v09f159_vs_v12.png`).** The same idea, not the same picture.
  - Alike: rays pencil into one dark point low in the frame, red to the left and orange to the right, now on both sides
    of the point.
  - Different: in v09 f159, V sits right of centre (about 0.70 of the width) and the gold strand lies as a near-horizontal
    ray. In v12, V sits on the upright gold strand (about 0.54 W).
  - v09's rays are denser and bunched, with more of the frame red. v12's are even, 3° apart. D-49 asks which you want.

## Watch first
- `review/review.mp4`: render 2 at normal speed, 320×180 with a caption band.
- `review/review_x3_view.mp4`: the same, scaled ×3 to 960×540 for viewing (pixel-doubled, not a higher-resolution
  render).
- `review/compare_aligned.mp4`: v11 render 2 | v12 render 2, on v12's clock.
  - v11 has no frames for f189–216 (the tunnel), so that stretch shows its f188 dimmed.
  - From f217 the two line up again: v11's f189 onward.
- `review/compare.mp4`: the same pairing without labels, from `review_pack`.
- `sheets/`:
  - `v12_tunnel_f186-256.png`: the fold, the hold and the unfold, every second frame;
  - `colour_r1_vs_r2_f208-228.png`: the colour below V, render 1 above render 2;
  - `join_v11_r1_r2_f273-290.png`: the join, v11 | render 1 | render 2, frame for frame;
  - `ref_v09f159_vs_v12.png`: your image beside render 2's f204, f216 and f228;
  - `v12_key_frames.png`: key frames.
- `render1/review/review.mp4`: render 1, if you want to see what changed.

## 1. What v12 does (`V12_DESIGN.md`)
| | v11 render 2 | v12 render 2 |
|---|---|---|
| Length | 408 f, 17.0 s | 436 f, 18.17 s |
| The roll out | f150–188, to vertical | the same frames |
| At vertical | passes through, no hold | upright f188–192, then the tunnel f190–250 |
| The roll back | f188–226 | the same 38-frame leg, f216–254 |
| Gather | f222–242 | f250–270 |
| Cut | f246 \| f247 | f274 \| f275 |
| The join | a slab in one frame (f248), a line below it to f251 | draws in f275–283, widens f280–293 |
| Shot B after the join | g249–408 | the same frames, 28 later |

- **How the tunnel is made.** The comb's shader maps each pixel to a strand index.
  - In the tunnel, strand k is the straight line through V at angle k·3°. It is blended in from the parallel spacing
    while V is still far below the frame.
  - With V at infinity the index is exactly v11's, so frames outside the tunnel render as v11.
  - V rises from infinity on a minimum-jerk curve of 1/distance and goes back the same way.
  - A strand is at most 0.45 of its local spacing wide, so the rays do not pile up into white near V. They fade into
    V over 2–10 px, which gives the dark point in your image.
  - Render 2: a ray's colour is looked up from where its strand stood upright on the ray's own side of V.
- **How the join is made (render 2).**
  - The strand draws in to where its own axis meets the keystone's base and top, on a minimum-jerk curve over
    f275–283. It starts 6 px past the frame's edge, so f275 still shows the edge-to-edge line.
  - The keystone widens out of the line on a minimum-jerk curve of its width over f280–293. Most of the widening comes
    after the draw-in has ended.
  - Its rim comes up over f287–293. The strand fades as the widening ends.

## 2. Measured (render 2, recorded in `gates.json` with `gate.py record-qc`)
### 2.1 The new checks and those that moved
| Check | render 2 | render 1 | v11 render 2 | Limit | Note |
|---|---|---|---|---|---|
| PLAN-JOIN-WIDEN (new) | **0.139** at f286 | 0.144 at f283 | 0.29 (f248) | ≤ 0.15 PROPOSAL | largest one-frame growth of the width, share of the widest |
| PLAN-JOIN-TAIL (new) | **8 frames, FAIL** (f284–291) | 9 frames | f248–251 + settled frames | = 0 | the keystone's own corner, not a line (§3) |
| PLAN-ROLL-COVER | **0.9412 at f230, FAIL** | 0.941 at f215 | 1.0 | ≥ 0.97 | sub-pixel rays near V (§3); 0.9997 where strands are ≥ 3 px apart |
| PLAN-TUNNEL-MOTION (note) | median 1.45 (f203), p99 4.10 | the same | — | v11's 0.4 for reference | D-48 |
| PLAN-ROLL-STROBE | 0.367 at f161 | 0.367 | 0.367 | ≤ 0.4 | the roll out, unchanged |
| PLAN-COMB-ANGLE / -EVEN | 0.029° / 0.047 | the same | the same | ≤ 0.5° / ≤ 0.08 | parallel walls only; the tunnel frames f191–249 are skipped |
| PLAN-COMB-ONLINE | 1.0 | 1.0 | 1.0 | ≥ 0.97 | f142–264, the tunnel's lines modelled |
| PLAN-GOLD-TRACE | 0.984 | 0.984 | 0.984 | ≥ 0.95 | the gold strand traceable to the cut |
| PLAN-GATHER-ORDER | 0 | 0 | 0 | ≤ 1 strand | |
| PLAN-CUT-MATCH | 0.12 | 0.12 | 0.12 | ≤ 0.5 | the line across f274/f275: 0.03 px, 0.12° |
| PLAN-CUT-LOOK | 5 | 5 | 7 | ≤ 30 | the line's core colour across the cut |
| PLAN-JOIN-MATCH | 0.876 | 0.876 | | | lit masks f274/f275 |
| PLAN-CAM-FLOW | 0 | 0 | 0 | = 0 | camera A never speeds up after f119; 0.029 m/s at f274 |

### 2.2 The tunnel (render 2's timing is render 1's)
- **Line motion, computed per frame** (PLAN-TUNNEL-MOTION). Median shift of the strands across themselves, in
  spacings per frame, over pixels where strands are ≥ 3 px apart:
  - 0.04 (f193), 0.27 (f199), **1.45 (f203)**, 0.59 (f207), 0.26 (f211), 0.07 (f215);
  - 0.01–0.10 over the hold f217–221;
  - 0.26 (f229), 0.60 (f233), **1.26 (f237)**, 0.20 (f241), 0.05 (f249).
- **Pace, mean frame-to-frame change** (luma, 0–255, render 1; the colour change does not move anything):
  - the roll out: 17.2 (peak 24.2, f161), the same as v11;
  - the tunnel opening f189–218: 26.3 (peak 44.0, f209);
  - the unfold and roll back f219–254: 27.9 (peak 43.3, f225);
  - v11's roll back: 16.6;
  - the gather: 1.7.
  The tunnel is the busiest stretch of shot A.
- **Stillness.** The frame changes by ≤ 2.2 over f186–191 (the upright beat, 6 frames) and by ≤ 6.8 over f216–219 (the
  fan's hold). D-50.
- **video_motion** reads the tunnel's fastest frames as a pan, a WARN. VID-PAN-SPEED reaches 188 %W/s, and VID-PAN-KICK
  fires at f199.
  - Camera A moves only 1.2–2.1 mm a frame there.
  - Phase correlation is known to misread line motion as a pan (v11 lesson), so this is the estimator (INFERRED).
  - VID-PAN-KICK also lists f419 in render 2. That frame is render 1's exactly (VERIFIED, f417–421 identical), in the
    exit's near-black frames, where the correlation peak is 0.23–0.27. The reading at f420 moved from 3.1 to 53.9 %W/s
    between the two encodes of the same frames. So this is the estimator on a re-encoded file (MEASURED), not motion.

### 2.3 The join, width per frame (`plan_qc`, 90th percentile of 4-px stations, px)
| f274 | 276 | 278 | 280 | 281 | 282 | 283 | 284 | 285 | 286 | 287 | 288 | 289 | 290 | 291 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.6 | 4.8 | 4.5 | 4.4 | 4.5 | 5.2 | 7.1 | 10.8 | 15.4 | 20.7 | 25.4 | 30.1 | 33.7 | 35.9 | 37.6 |

Render 1: 5.7, 8.8, 13.6, 19.6, 25.9, 32.3, 37.6, 40.9, 44.3 (f278–286). v11 on the same clock: 5.4, 19.9, 32.3, 41.5,
47.9, 51.7 (f275–280).

- The mean luma across the cut goes 5.3 → 5.0.
- PSE proxy: at most 2 transitions in any second. The peak mean relative luma is 0.080 at f291 (render 1: 0.094 at
  f286; v11: 0.123 at the g252 pop). A proxy, not a certified analysis.

### 2.4 The other QC (v11's, 28 frames later)
- **camera_A** PASS. **camera_B** fails CAM-EASE-ENDS-START (0.30): shot B's move starts already moving, by design since
  v04. **cut** PASS. **motion_beams** PASS.
- **media** fails MEDIA-BLACK and MEDIA-FREEZE.
  - Black 11.08–11.29 s: the gold strand alone after the gather (v11: 9.92–10.13 s).
  - **New in render 2,** black 11.54–11.75 s (f277–282): the line drawing in, still a line, before it widens. MEASURED,
    lit share 1.6–2.0 % (f267, the strand alone, is 1.7 %). In render 1 the keystone was already widening there (lit
    share 2.0–7.0 %). The frames hold the line, so no frame is missing.
  - Black 17.21–18.13 s: the exit.
  - Frozen 14.54–15.08 s and 16.38–16.96 s: the lock-up's holds.
- **Render cost.** Render 1: shot A 690 s (median 2.54 s a frame), shot B 105 s (0.68 s a frame). Render 2 re-rendered
  f189–254 and f274–299 only. All Cycles CPU under `nice -n 19`, one job at a time.

## 3. Found in the proofs, and the two fails, tested
**Proof p1** (`diag/p1_pchip_stopped`).
- *The upright moment was lost.* Interpolated keys lifted V out of infinity within two frames: f188 differed from v11's
  in 27,491 px. Its edge strands already leaned about 3°.
  - The tunnel now opens on a minimum-jerk curve from f190, so f188 is v11's within 2 code values.
- *Black wedges beside V.* The gather's threshold hid the near-horizontal rays, which carry strand indices up to 30. The
  gather is held off while the tunnel is open.

**Proof p3** (`diag/p3`).
- *Black bands with a vertical edge beside V* (f206–236). The strand growth mask lights strand k once its clock (held
  at 2.35 m) passes |k|·0.062 + 0.46 m + 0.35·(distance beyond the M's box). That is enough for the upright wall but
  not for the tunnel's |k| = 29–30 rays. The mask is held at 1 while the tunnel is open.
  - Proof p4 VERIFIED the fix: the bands are gone at f206, f216, f232 and f236, and f188, f192 and f250 are identical
    to p3's (`diag/sheet_p4_vs_p3.png`).

**Render 2's first join try** (`diag/r2/`, frames f274–298 not used).
- The widening began while the line was still drawing in, so the keystone grew a second prong beside the line at
  f280–282 (`diag/r2a_join_fork.png`). VERIFIED by putting them in order (`diag/r2b_join/`): no fork.

**PLAN-JOIN-TAIL, 8 frames** (`diag/check_tail_r2.txt`, `diag/no_strand_r2`, `diag/check_strand_outside_r2.txt`).
- f284–291 count 28, 16, 12, 16, 8, 12, 12 and 32 px at the ends.
- Rendered again without the strand (`SF_PLAN_SET` LAST_STRAND false), f284–288 and f290 count exactly the same.
  **VERIFIED: this is the keystone's pointed corner**, not the strand. (f289 was not rendered without the strand; f291
  is the first beam's frame, as in v11.)
- Full render minus no-strand render: the strand adds 0 px outside the keystone (grown by 2 px) from f284. At f280–283
  it adds 87, 60, 124 and 4 faint px (luma ≤ 34) as it finishes drawing in.
- The check, as written, cannot tell a hanging line from a pointed corner. Proposed amendment (D-16), **not applied**:
  count only the pixels the strand adds past the keystone.

**PLAN-ROLL-COVER 0.9412 at f230** (`diag/check_cover_tunnel.py` → `check_cover_tunnel.txt`).
- The check asks that ≥ 97 % of the pixels on the planned strands' centres be lit.
- A first guess, the dark point at V, is REFUTED (render 1): the unlit pixels sit 15–47 px from V (median 21 px).
- Measured, they sit where the rays are about 1.1 px apart. There the 0.45 cap makes a ray about 0.5 px wide, too thin
  to light a pixel above luma 40.
- Render 2, worst frame: all pixels 0.9412; where strands are ≥ 2 px apart 0.9904; where they are ≥ 3 px apart
  **0.9997**. So no strand is missing where strands can be told apart (INFERRED from the split; the cap is by design).
- Proposed amendment (D-16), **not applied**: in the tunnel, count only pixels where strands are ≥ 3 px apart, as
  PLAN-TUNNEL-MOTION already does.

## 4. What the critics saw (OBSERVED by them; their notes are evidence, not approval)
### Render 1: critics 10 and 11 (`render1/review/critic_1.md`, `critic_2.md`)
Both ranked the fan first.
- Critic 10: "a bright sunburst over a ground rather than the same wall folding into a tunnel".
- Critic 11: "a different picture, not the same wall bent".

Their other shared points:
- V slides in from below and leaves through the lower left in about 3 frames.
- The fan's still hold is short.
- The join snaps and is rushed.

Their claims are measured one by one in `render1/review/critic_checks.md` (14 claims). In short:
- **Confirmed and changed in render 2:** the colour seam below V; the join's snap and short widening.
- **Confirmed, left to you:**
  - the brightness doubling (25.0 → 44.5 mean luma; your image is 38.1);
  - V's entry and exit speed;
  - the short holds (D-50).
- **Refuted:** "the last gather survivors sit on the left" (537 / 555 px at f266, equal to v11).

### Render 2: critic 12 (`review/critic_3.md`, verbatim, recorded with `record-critic`)
It read only `review/CRITIC_BRIEF.md` and its strips, onion, motion and contact images.

Its ranked problems:
1. **The unfold, f220–241.** The fan is still for only about 6 frames, starts turning abruptly at about f220, rotates
   while closed, then "snaps from a point at the bottom edge to parallel strands in about four frames (f236-240)",
   against about twelve for the same stretch of the fold.
2. **The fan's density and colour, f198–232.** Near the point the rays fuse into solid deep-red and orange wedges, the
   frame brightens about 70 %, and there is moiré. The colour below the point follows the screen side, so it flips
   along each ray at the point.
3. **The join, f274–288.** A pan-speed spike at the cut (possibly a sideways jump). The line widens "bottom-up as a
   tapered wedge" during a fast pull-back with splinter-like beams.

Close fourth: f25→26, the hairline becomes the V in one frame.

What it found right (OBSERVED by it):
- the turn is one rigid wall with a stable pivot;
- no dark wedges or corners anywhere in f188–254;
- the gold strand can be followed in every frame from f107 to f274;
- nothing hangs below the keystone, and there is no fork;
- no sideways slide f150–274.

## 5. Critic 12's claims, measured
**Scripts.**
- `diag/check_critic12.py` → `diag/check_critic12.txt`
- `diag/check_critic12_sweep.txt` (the fan's colour by ray angle)
- `diag/check_critics_v12_r2.txt` (render 1's checks, run again on render 2)
- crop `diag/crop_V_f216_x8.png`

How fast the fan's lines move from one frame to the next is MEASURED from the pixels: the direction of the lines in the
upper-left and upper-right corners of the frame (structure tensor). Their difference is 0 when the strands are parallel.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | The unfold is not the fold reversed. | **CONFIRMED (MEASURED)** | The fold is symmetric: V rises straight up (x 173.7–174.0) and both corners' lines turn about the same amount, upper left 40°, upper right 37° (f192–205). The unfold runs while the wall rolls back, so V leaves down and to the left: x 174 → 150 by f234 and → 37 by f241. The upper-left lines swing about 70° (f234–250) while the upper-right ones turn about 6°. |
| 2 | It snaps from a point at the bottom edge to parallel in about 4 frames (f236–240), against 12 for the fold. | **REFUTED as to time (MEASURED)** | Fold: the corners' lines go from parallel (1.1° apart at f192) to 76.6° apart at f205, when V reaches the bottom edge: 13 frames. Unfold: V leaves the bottom edge after f233 (74.5° apart at f234) and the lines are within 2° of parallel at f247: 13 frames. At f240 they are still 41.9° apart. INFERRED: the right side is already at its final slant by f240 (53.3° against 53.4° at f254), which reads as "parallel" in a thumbnail. |
| 3 | The fan is still for only about 6 frames (f213–219); the turn back starts abruptly at about f220. | **CONFIRMED: short. Start: a fast ease, not a step (MEASURED)** | Mean frame change ≤ 6.8 only over f216–219 (6.6, 2.7, 1.7, 5.0). Then 11.1, 19.3, 27.8, 34.5, 38.3 (f220–224). The roll back starts at f216 on a minimum-jerk ramp: 0.002, 0.03, 0.10, 0.23, 0.41, 0.62° a frame (f217–222). D-50. |
| 4 | The frame brightens about 70 % in the fan. | **CONFIRMED (MEASURED), as render 1** | Mean luma 25.0 (f186) → 44.0 (f216, +76 %), back to 24.4 by f240. Lit share 0.254 → 0.457. Your v09 f159 reads 38.1 and 0.433. |
| 5 | The colour below the point keeps the screen side, so it flips along each ray at the point. | **CONFIRMED; by design in render 2, inside the dark point (MEASURED)** | Each ray takes its colour from its own side of V, as in your image. The change happens within the dark point: mean luma 0.1 within 2 px of V, 18 within 2–4 px, 47 within 4–6 px (f216). No seam shows outside it (`crop_V_f216_x8.png`). |
| 6 | Near the point the fan reads as two colour halves rather than an even sweep around its angle. | **CONFIRMED (MEASURED); cause from the plan (INFERRED, not rendered)** | Hue of lit px by ray angle at f216, 60–140 px from V: 25.0° flat over the 45° nearest the right horizontal, 357.5–358.4° over the 45° nearest the left. The whole red-to-orange sweep (5.4° → 21.8°) sits in the middle 75°. The rays near horizontal carry strand numbers \|k\| up to 30. Upright, only about −17 to +14 fit in the frame, so the outer rays take the frame-edge colours. |
| 7 | Moiré near the point; shimmer in the turn. | **Plausible; not measured** | Rays closer than about 2 px apart near V (`check_cover_tunnel.txt`: unlit centre px at a median spacing of 1.1 px). For your eye and the motion stage (D-48). The turn is v11's (ROLL-STROBE 0.367), D-47 "Keep as built". |
| 8 | A pan-speed spike at the cut, possibly a sideways jump of the line. | **No jump (MEASURED)** | The line across f274/f275: 0.03 px offset, 0.12° (PLAN-CUT-MATCH). video_motion reads 29.5 %W/s at f276 and 98.7 at f277 in render 2 (render 1: 144.4 at f276). That is phase correlation reading a line that shortens and widens as a pan (INFERRED, v11 lesson). |
| 9 | The line widens bottom-up as a tapered wedge (f283–286), with a thin line above the wide part. | **REFUTED (MEASURED and by the code)** | Band width across the axis at f284, from the upper end down: 7.6, 8.8, 9.6, 10.4, 10.8, 10.5, 10.7, 9.3, 4.0 px. f286: 13.5 … 20.9 … 5.7. The middle widens together. The keystone narrows toward both of its ends: its pointed lower corner stays 4–6 px, and its upper end, at the frame edge, is 70 % of the middle. The code scales every point's distance from the axis by the same factor (`blocking_a.py` "thin" shape key). |
| 10 | The widening takes about 6–7 frames. | **CONFIRMED (MEASURED); by the curve** | Middle width 7.1 (f283) → 34.3 px (f289). That is the bulk of a 13-frame minimum-jerk curve (f280–293). |
| 11 | The last gather strands may sit on the left (f265–266). | **REFUTED (MEASURED), as render 1** | Lit px left / right of the gold strand: f265 1099 / 1147, f266 537 / 555. v11 render 2: 1100 / 1145, 544 / 553. |
| 12 | The gold strand's slant at f120 looks shallower than at f159 and f278. | **By design (plan)** | 54.97° before the roll. f159 is part-way through the roll (57.2° at f157, 73.8° at f170). f278 is shot B's camera. Back at 54.97° by f254, and MEASURED 54.95° at f274. |
| 13 | The turn starts with a step at about f157–158. | **v11's roll, unchanged** | f1–188 are v11 render 2's within 2 code values; D-47 "Keep as built". |
| 14 | f25→26 hairline to V in one frame; f19 pink glow; f46–48 lone red bar; f73–102 near-static mark; beams as debris; the grey V at f325; glint bloom f362–367; the exit f407–414 busy. | **Frames v12 does not change** | All seen by earlier critics. Open: the beam build, D-25 the exit, GLINT-SPILL, and the earlier items. |

## 6. Lessons added this round (`lessons/entries/2026-12-03-*`)
- A move that must start from a readable still pose needs a minimum-jerk start, not interpolated keys (VERIFIED, p1).
- A new beat inside an existing effect inherits its thresholds. Check every gate that reads the strand index against the
  new beat's range. This happened twice here: first the gather (p1), then the growth clock (p3, VERIFIED by p4).

## 7. Open decisions (yours)
- **D-48, the tunnel's line motion.** As built, the strands near V move up to 1.45 spacings a frame while the tunnel
  opens (f201–209) and unfolds (f231–239). The roll's limit was 0.4.
  - Stretching all of the tunnel lowers the peak but does not bring it under 0.4. Computed
    (`diag/sim_tunnel_timings.txt`):

    | Timing | Peak median shift | Frames above 0.4 | Film length |
    |---|---|---|---|
    | As built | 1.44 | 18 | 18.17 s |
    | ×1.5 | 1.01 | 18 | 19.5 s |
    | ×2 | 0.77 | 17 | 20.9 s |

    A pencil of lines forming from a parallel wall is fast near its vanishing point at any pace.
  - Options:
    - keep as built;
    - slow it (×1.5 or ×2);
    - judge it at the motion stage, where motion blur turns that motion into streaks.
- **D-49, how close to your image.** Options:
  - **A, as built:** V on the upright gold strand, even 3° rays, the colours of the upright wall.
  - **B, closer to v09 f159:**
    - V right of centre, with the gold strand lying as one of the rays;
    - denser, bunched rays, with more of the frame red.
    - This means redesigning the fold: the tunnel turns as well as folds. It also changes how it unfolds back to the
      diagonal.
  - Stills first if you choose B.
  - **Either way, the fan's colour (critic 12; §5, claim 6).** As built, the outer 45° on each side are one flat colour
    (the frame-edge red or orange), and the whole red-to-orange sweep sits in the middle 75°. It could instead spread
    evenly over the fan's angle, which is closer to "red to the left through orange to the right". This would be a
    small change to the shader, and it would be proved on stills first.
- **D-50 (new), the fold's timing.** Critics 10 and 11 found the fold hard to read as the same wall; critic 12
  ranked the unfold first. MEASURED:
  - the fold is symmetric: V rises straight up and both sides' lines turn about 40°;
  - the unfold is not the fold reversed: it runs during the roll back, so V leaves down and to the left. The left
    side's lines swing about 70° while the right side's turn about 6° (critic 12's first problem; §5);
  - the fan holds still for 4 frames (f216–219);
  - the upright beat before the fold is 6 frames (f186–191).
  - Options (none built):
    - **keep as built;**
    - **the mirror:** unfold while still upright, then roll back. The way back then repeats the way in (roll, fold,
      hold, unfold, roll). The roll back would start when the unfold ends instead of overlapping it. With the unfold
      as long as the fold (28 frames), that adds about 30 frames (+1.25 s, about 19.4 s in all; computed, not
      rendered);
    - **a longer hold at the fan** (for example 12 frames, +0.33 s);
    - **a longer upright beat** (for example 12 frames, +0.25 s);
    - any of these together.
  - V's speed as it comes in and goes out comes from rising out of infinity. A longer hold does not change it; only
    D-48's stretch slows it (INFERRED from the plan's curve, not rendered).
- **D-17 (built, for your eye), the join.** Render 2 as above. Whether the keystone's corner leading the widening reads
  well at speed is for your eye.
- **D-4, the length.** 18.17 s, 1.17 s more than the 17.0 s your "Add about 2 s" set. D-48 and D-50 would add more.
- **D-16 (extended):** the two proposed amendments above (JOIN-TAIL by the strand's own pixels; ROLL-COVER over
  resolvable strands), with the PROPOSAL limit of PLAN-JOIN-WIDEN (0.15) and the earlier items.
- **Unchanged and still open:**
  - the beam build (shot B, now f286–311);
  - D-25, the exit;
  - the two short states (the gold line alone, the striped M);
  - D-32, D-33, D-27, D-28, D-23, D-20 and D-22.
- **Next stage.** Sound, the motion stage (480×270, with blur) and a final render all wait for your own words.
