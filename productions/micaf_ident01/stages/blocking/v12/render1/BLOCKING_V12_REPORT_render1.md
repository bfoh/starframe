# MICAF ident 01: Direction A "Light in the cut", blocking v12 (V38 the tunnel, V39 the join)

**Status (3 Dec 2026): nothing is approved.**
- This is a 320×180 blocking proof built from v11 render 2, after your three messages below.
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

## Where it stands (MEASURED unless marked)
- **Length.** 436 frames, 18.17 s, 28 frames (1.17 s) more than v11. Shot A runs f1–274 and the cut is f274 | f275.
- **Unchanged frames (VERIFIED, every frame).**
  - f1–188 are v11 render 2's within 2 code values: the M, the burst forth and the roll to vertical (f150–188).
  - Shot B f290–436 is v11's f262–408 within 1.
  - f274, the last frame before the cut, is v11's f246 exactly.
- **The tunnel (V38), f190–250.** Upright, every strand tilts toward one point V on the gold strand, low in the frame
  (about y 144 of 180 at its highest, f218).
  - f188–192: upright and parallel (the edge strands lean ≤ 0.6°, computed).
  - f190–218: the tunnel opens, from a parallel wall to a fan of rays 3° apart around a dark point.
  - f218–250: it unfolds back into parallel strands, while the wall rolls back to 54.97° over f216–254. That is the
    same 38-frame leg as v11's return.
  - Each strand keeps the colour it had upright: red on the left through orange on the right, mirrored below V.
- **The join (V39, D-17).** PLAN-JOIN-WIDEN is **0.144**, against 0.29 in v11 and a ≤ 0.15 PROPOSAL limit.
  - The line stays edge to edge at f275, then draws in to the keystone's length by f280 with nothing left below.
  - It widens over f278–286 (4.6 → 44.3 px), at most 14 % of its width in one frame (f283).
  - v11 jumped 29 % in one frame (f247→248) and left a line 32–36 px below the slab for four frames.
  - From f281, the strand adds no pixel outside the keystone (VERIFIED against a render without the strand, §3).
- **Camera A.** v11's path to f194, then a quintic ease over 24 frames into a slower creep: 2.09 → 1.23 mm a frame.
  - It reaches v11's position at the cut exactly (0 mm at f274).
  - Between, it runs ahead of v11 on v11's clock: 17.2 mm at f254, 3.4 mm at f270. That alone explains why f254–270
    differ from v11's f226–242 (INFERRED: the differences shrink with it).
- **Checks.** Plan checks: 45 of 52 pass.
  - Five fails are v11's own, in unchanged frames: SPECTRUM-COVER, FACE-SAT, CUT-GREY-A, GLINT-SPILL and COMB-SEAM.
  - Two fails are new, ROLL-COVER and JOIN-TAIL. Both were tested: a missing strand and a hanging line are ruled out
    (§3).
  - The other QC is v11's, 28 frames later (§2.4).
- **Line motion in the tunnel (D-48).** The tunnel's strands move fast near V while it opens and unfolds. The median
  shift is 1.45 spacings per frame at f203; 18 frames are above v11's 0.4 roll limit (f201–209, f231–239).
  - At blocking there is no motion blur, so this may read as shimmer near V. D-48 asks what you want.
- **Against your image (OBSERVED; `sheets/ref_v09f159_vs_v12.png`).** The same idea, not the same picture.
  - Alike: rays pencil into one dark point low in the frame, red to the left, orange to the right.
  - Different: in v09 f159, V sits right of centre (about 0.70 of the width) and the gold strand lies as a near-horizontal
    ray. In v12, V sits on the upright gold strand (about 0.54 W).
  - v09's rays are denser and bunched, with more of the frame red. v12's are even, 3° apart. D-49 asks which you want.

## Watch first
- `review/review.mp4`: v12 at normal speed, 320×180 with a caption band.
- `review/review_x3_view.mp4`: the same, scaled ×3 to 960×540 for viewing (pixel-doubled, not a higher-resolution
  render).
- `review/compare_aligned.mp4`: v11 render 2 | v12 on v12's clock.
  - v11 has no frames for f189–216 (the tunnel), so that stretch shows its f188 dimmed.
  - From f217 the two line up again: v11's f189 onward.
- `review/compare.mp4`: the same pairing without labels, from `review_pack`.
- `sheets/`:
  - `v12_tunnel_f186-256.png`: the fold, the hold and the unfold, every second frame;
  - `join_v11_v12_f273-290.png`: the join, v11 above v12, frame for frame;
  - `ref_v09f159_vs_v12.png`: your image beside v12 f204, f216, f228;
  - `v12_key_frames.png`: key frames.

## 1. What v12 does (`V12_DESIGN.md`)
| | v11 render 2 | v12 |
|---|---|---|
| Length | 408 f, 17.0 s | 436 f, 18.17 s |
| The roll out | f150–188, to vertical | the same frames |
| At vertical | passes through, no hold | upright f188–192, then the tunnel f190–250 |
| The roll back | f188–226 | the same 38-frame leg, f216–254 |
| Gather | f222–242 | f250–270 |
| Cut | f246 \| f247 | f274 \| f275 |
| The join | a slab in one frame (f248), a line below it to f251 | draws in f275–280, widens f278–286 |
| Shot B after the join | g249–408 | f290–436, the same frames |

- **How the tunnel is made.** The comb's shader maps each pixel to a strand index.
  - In the tunnel, strand k is the straight line through V at angle k·3° (blended in from the parallel spacing while V
    is still far below the frame).
  - With V at infinity the index is exactly v11's, so frames outside the tunnel render as v11.
  - V rises from infinity on a minimum-jerk curve of 1/distance and goes back the same way.
  - A strand is at most 0.45 of its local spacing wide, so the rays do not pile up into white near V. They fade into
    V over 2–10 px, which gives the dark point in your image.
- **How the join is made.**
  - The strand draws in to where its own axis meets the keystone's base and top, on a minimum-jerk curve over
    f275–280. It starts 6 px past the frame's edge, so f275 still shows the edge-to-edge line.
  - The keystone widens out of the line on a minimum-jerk curve of its width over f276–288.
  - Its rim comes up over f282–288. The strand fades as the widening ends (f286–289).

## 2. Measured (recorded in `gates.json` with `gate.py record-qc`)
### 2.1 The new checks and those that moved
| Check | v12 | v11 render 2 | Limit | Note |
|---|---|---|---|---|
| PLAN-JOIN-WIDEN (new) | **0.144** at f283 | 0.29 (f248) | ≤ 0.15 PROPOSAL | largest one-frame growth of the width, share of the widest |
| PLAN-JOIN-TAIL (new) | **9 frames, FAIL** | f248–251 + settled frames | = 0 | the keystone's own corner, not a line (§3) |
| PLAN-ROLL-COVER | **0.941 at f215, FAIL** | 1.0 | ≥ 0.97 | sub-pixel rays near V (§3); 0.9998 where strands are ≥ 3 px apart |
| PLAN-TUNNEL-MOTION (note) | median 1.45 (f203), p99 4.10 | — | v11's 0.4 for reference | D-48 |
| PLAN-ROLL-STROBE | 0.367 at f161 | 0.367 | ≤ 0.4 | the roll out, unchanged |
| PLAN-COMB-ANGLE / -EVEN | 0.029° / 0.047 | 0.029° / 0.047 | ≤ 0.5° / ≤ 0.08 | parallel walls only; the tunnel frames f191–249 are skipped |
| PLAN-COMB-ONLINE | 1.0 | 1.0 | ≥ 0.97 | f142–264, the tunnel's lines modelled |
| PLAN-GOLD-TRACE | 0.984 | 0.984 | ≥ 0.95 | the gold strand traceable to the cut |
| PLAN-GATHER-ORDER | 0 (0.9 strand, f262) | 0 (0.89) | ≤ 1 strand | |
| PLAN-CUT-MATCH | 0.12 | 0.12 | ≤ 0.5 | the line across f274/f275: 0.03 px, 0.12° |
| PLAN-CUT-LOOK | 5 | 7 | ≤ 30 | the line's core colour across the cut |
| PLAN-CAM-FLOW | 0 | 0 | = 0 | camera A never speeds up after f119; 0.029 m/s at f274 |

### 2.2 The tunnel
- **Line motion, computed per frame** (PLAN-TUNNEL-MOTION). Median shift of the strands across themselves, in
  spacings per frame, over pixels where strands are ≥ 3 px apart:
  - 0.04 (f193), 0.27 (f199), **1.45 (f203)**, 0.59 (f207), 0.26 (f211), 0.07 (f215);
  - 0.01–0.10 over the hold f217–221;
  - 0.26 (f229), 0.60 (f233), **1.26 (f237)**, 0.20 (f241), 0.05 (f249).
- **Pace, mean frame-to-frame change** (luma, 0–255):
  - the roll out: 17.2 (peak 24.2, f161), the same as v11;
  - the tunnel opening f189–218: 26.3 (peak 44.0, f209);
  - the unfold and roll back f219–254: 27.9 (peak 43.3, f225);
  - v11's roll back: 16.6;
  - the gather: 1.7.
  The tunnel is now the busiest stretch of shot A.
- **video_motion** reads the tunnel's fastest frames as a pan, a WARN. VID-PAN-SPEED reaches 188 %W/s (frames f201–203
  and f237–238), and VID-PAN-KICK fires at f199.
  - Camera A moves only 1.2–2.1 mm a frame there.
  - Phase correlation is known to misread line motion as a pan (v11 lesson), so this is the estimator (INFERRED).
  - The join's reading drops from v11's 267 %W/s (g248) to 144 (f276).

### 2.3 The join, width per frame (`plan_qc`, 90th percentile of 4-px stations, px)
| f274 | 275 | 276 | 277 | 278 | 279 | 280 | 281 | 282 | 283 | 284 | 285 | 286 | 287 | 288 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4.6 | 4.8 | 4.6 | 4.8 | 5.7 | 8.8 | 13.6 | 19.6 | 25.9 | 32.3 | 37.6 | 40.9 | 44.3 | 43.0 | 41.7 |

v11 on the same clock: 5.4, 19.9, 32.3, 41.5, 47.9, 51.7 (f275–280).

- PLAN-JOIN-MATCH 0.876 (lit masks f274/f275), and the mean luma across the cut goes 5.3 → 5.0.
- PSE proxy: at most 2 transitions in any second. The peak mean relative luma is 0.094 at f286; v11's was 0.123 at the
  g252 pop. A proxy, not a certified analysis.

### 2.4 The other QC (v11's, 28 frames later)
- **camera_A** PASS. **camera_B** fails CAM-EASE-ENDS-START (0.30): shot B's move starts already moving, by design since
  v04. **cut** PASS. **motion_beams** PASS.
- **media** fails MEDIA-BLACK and MEDIA-FREEZE at v11's places, each 1.17 s later:
  - black 11.08–11.29 s, the gold strand alone after the gather (v11: 9.92–10.13 s);
  - black 17.21–18.13 s, the exit;
  - frozen 14.54–15.08 s and 16.38–16.96 s, the lock-up's holds.
- **Render cost.** Shot A 690 s (median 2.54 s a frame), shot B 105 s (0.68 s a frame); 13 min 35 s in all, Cycles CPU
  under `nice -n 19`, one job.

## 3. Found in the proofs, and the two new fails, tested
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

**PLAN-JOIN-TAIL, 9 frames** (`diag/check_tail.py`, `diag/no_strand`, `diag/check_strand_outside.txt`).
- f287–291 count exactly as v11's own settled keystone does at the same frames (16, 8, 12, 12, 32 px). The check counts
  the keystone's pointed lower corner and shot B's beams there.
- f280–283 count 24, 12, 12 and 8 px at the lower end. Rendered again without the strand (`SF_PLAN_SET` LAST_STRAND
  false), they count the same 24, 12, 12, 8. **VERIFIED: this is the keystone's corner S1**, about 25 px past its base
  along the axis, not the strand.
- Full render minus no-strand render: the strand adds 0 px outside the keystone (grown by 2 px) from f281. At f279–280
  it adds 33 and 3 faint px (luma ≤ 25) as it finishes drawing in.
- The check, as written, cannot tell a hanging line from a pointed corner. Proposed amendment (D-16), **not applied**:
  count only the pixels the strand adds past the keystone.

**PLAN-ROLL-COVER 0.941 at f215** (`diag/check_cover_tunnel.py` → `check_cover_tunnel.txt`).
- The check asks that ≥ 97 % of the pixels on the planned strands' centres be lit.
- A first guess, the dark point at V, is REFUTED: the unlit pixels sit 15–47 px from V (median 21 px). Excluding 14 px
  around V raises it only to 0.955.
- Measured, they sit where the rays are about 1.1 px apart (99 % under 2.5 px). There the 0.45 cap makes a ray about
  0.5 px wide, too thin to light a pixel above luma 40.
- Where the strands are ≥ 3 px apart the share is **0.9998** at worst (≥ 2 px: 0.989). So no strand is missing where
  strands can be told apart (INFERRED from the split; the cap is by design).
- Proposed amendment (D-16), **not applied**: in the tunnel, count only pixels where strands are ≥ 3 px apart, as
  PLAN-TUNNEL-MOTION already does.

## 4. What the critics saw (OBSERVED by them; their notes are evidence, not approval)
_Pending: two zero-context critics are reading `review/CRITIC_BRIEF.md`._

## 5. Their claims, measured
_Pending._

## 6. Lessons added this round (`lessons/entries/2026-12-03-*`)
- A move that must start from a readable still pose needs a minimum-jerk start, not interpolated keys (VERIFIED, p1).
- A new beat inside an existing effect inherits its thresholds: check every gate that reads the strand index against the
  new beat's range. This happened twice here, first the gather (p1) and then the growth clock (p3, VERIFIED by p4).

## 7. Open decisions (yours)
- **D-48 (new), the tunnel's line motion.** As built, the strands near V move up to 1.45 spacings a frame while the
  tunnel opens (f201–209) and unfolds (f231–239). The roll's limit was 0.4.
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
- **D-49 (new), how close to your image.** Options:
  - **A, as built:** V on the upright gold strand, even 3° rays, the colours of the upright wall.
  - **B, closer to v09 f159:**
    - V right of centre, with the gold strand lying as one of the rays;
    - denser, bunched rays, with more of the frame red.
    - This means redesigning the fold: the tunnel turns as well as folds. It also changes how it unfolds back to the
      diagonal.
  - Stills first if you choose B.
- **D-17 (built, for your eye), the join.** As above. Whether the corner of the keystone leading the widening reads
  well at speed is for your eye.
- **D-4, the length.** 18.17 s, 1.17 s more than the 17.0 s your "Add about 2 s" set.
- **D-16 (extended):** the two proposed amendments above (JOIN-TAIL by the strand's own pixels; ROLL-COVER over
  resolvable strands), with the PROPOSAL limit of PLAN-JOIN-WIDEN (0.15) and the earlier items.
- **Unchanged and still open:**
  - the beam build (shot B, now f286–311);
  - D-25, the exit;
  - the two short states (the gold line alone, the striped M);
  - D-32, D-33, D-27, D-28, D-23, D-20 and D-22.
- **Next stage.** Sound, the motion stage (480×270, with blur) and a final render all wait for your own words.
