# Direction E "FIRST LIGHT": blocking proof E_v01 (4 Dec 2026)

The first animated proof of E, after the Director's "Yes, develop E". **Nothing here is approved.** It is a blocking
proof: 384×160 (2.4:1), 8 samples + denoiser, Cycles CPU, no look-dev, **silent**.

- **Watch:** `review/review.mp4` (= `blocking_E_v01.mp4`, 18.0 s, 432 frames, 24 fps).
- **Plan:** `../../../PLAN_E.md`. **Scripts:** `scripts/blocking_e.py` (scene, cameras, schedule; imports the
  board's `sb_e_firstlight.py`), `scripts/blocking_e_post.py` (the board's 2D beam pass, flash veil, fade),
  `scripts/blocking_e_measure.py`, `scripts/blocking_e_idmask.py`; `qc_e_v01.sh` re-runs post, encode and QC.
- **Gates:** E has its own record, `direction_e/gates.json` (see §5). QC is recorded there; no approval.

## 1. What it is
| Shot | Frames | Time | On screen |
|---|---|---|---|
| S1a | 1–96 | 0.0–4.0 | fade up; low over four rows of face-down mirrors, a 35 mm push toward the rising sun; the near rows turn over in silhouette; the outermost mirror turns last in frame and its reflection reaches the lens: white |
| S1b | 97–168 | 4.0–7.0 | out of the white, looking the other way along the light: beams from the turning field converge on the stele's crown; the camera rises and swings left |
| S2 | 169–192 | 7.0–8.0 | from the M's own face, looking out: the field blazes with suns (−3 EV), dead still |
| S3 | 193–432 | 8.0–18.0 | close on the M, 85 mm face on; it kindles at the right; the heat spreads as the camera pulls straight back; the cuts strike white (upper 10.6 s, lower 11.0 s); lands on the lock-up at 12.0; stop-down to black; MICAF STUDIOS fades in; holds; leaves; the M cools left to right to black |

## 2. MEASURED (check IDs and values)
| ID | Result | Value |
|---|---|---|
| CAM-* S1a / S1b / S2 / S3 (`qc/camera_*.md`) | PASS ×4 | no accel/jerk/angular kicks, roll ≤ 1e-5°; max view rotation 2.6 / 14.0 / 0 / 0 °/s (lesson limit 30); max speed 13.7 / 41.2 / 0 / 46.3 m/s |
| CAM-CROSSING S1b | WARN | 5.26 s per frame width (rule of thumb ≥ 7 s) |
| E-FLASH (`plan.json`, `qc/measure.json`) | the lens is ON the first mirror's ray at 4.0 s | ψ = 0.010° at 4.0 s; 1.09° on f96, 2.64° f95, 4.74° f94; lens 19.6 m from the mirror, 13.29° up; the mirror's first beam visible from 3.143 s |
| E-FLASH veil | designed look, measured timing | 0.07 (f95) → 0.63 (f96) → 1.0 (f97–98) → 0.35 (f103) → 0.07 (f111) → 0 by 4.9 s |
| E-JOIN f96 → f97 | inside the flash | mean level 165.2 → 242.4 (f97 is uniform warm white: no frame shows S1a's picture next to S1b's) |
| E-PSE (approximate) | PASS | 3 general flashes in the film, max 2 in any 1 s (limit 3). Frame-average only: **not** a certified Harding/PSE test |
| E-BLACK | first / last frame | mean 0.0 / 0.44, max 0 / 1 (of 255) |
| SIL (alpha render of the lock-up at 1600×667, `id/sil_alpha_f385.md`, bbox-aligned to `identity/ref/lockup_ref_1600.png`) | **FAIL (marginal)** | SIL-IOU **0.9798** (≥ 0.98); BOUNDARY-P95 1.0 px PASS; PRECISION 0.988 PASS; RECALL 0.992 PASS. Split: **M 0.9885**, type 0.931. The overlay shows 1-px directional fringes (INFERRED: sub-pixel registration from the bbox fit, plus thin type strokes at this size) |
| E-LOCK at 16.0 s (f385) | brand colours | world outside the M and type: mean 0.96, p99 11.0; the M against the board's E11: mean \|ΔRGB\| 3.18, lit-mask IoU 0.978; hue at the left / right ends 358.9° / 24.6° (brand 358.8° / 24.9°) |
| E-TYPE | name fully readable | f340 = 14.13 s = 78.5 % of 18.0 s (the study's long-ident band 74–80 %); type hold to 16.7 s (2.6 s) |
| E-WAVE (render log) | beams drawn | first at f77 (3.17 s); 27 at the cut f97; 495 at f169; 1,247 (all) from f257 (10.67 s) |
| MEDIA (`qc/media.md`) | PASS | 432 frames, 24 fps, 384×160, yuv420p; black only in the planned fades; the only frozen picture is the planned dead-still type hold (window 12.9–16.9 s; first run FAILed at 16.75 because the min-jerk exit starts imperceptibly, window widened by 0.15 s) |
| VID (`qc/video_motion.md`) | PASS, 3 WARN | PAN-SPEED 75.9 %W/s: the peak is f99 with correlation 0.09 (the white veil: INFERRED misfire; S1b median 2.4 %W/s), S3 peak 15.4 at f219 (rule 14.3); CUT-LUMA at f97/f169/f193 (designed); POPS f96 (the flash rising, designed) |
| CUT (`qc/cut.md`) | FAIL by design | SHOT-SUBJ-IN-FRAME (subject MarkM) fails in S1a and S2: the M is not the subject of those shots (S1a looks away from it at the first mirror; S2 is its own point of view) |
| E-COST | render | 1.91 s a frame mean, 5.13 max, 825.7 s for 432 frames (+ the beam pass); the 1600×667 identity still 50.6 s |

## 3. OBSERVED (my own look at the strips; not a critic)
- S1a reads as a quiet, dark opening; the near rows rising in silhouette (f61–f84) are the strongest motion. The rows
  at rest still read as **tables/benches** (flat slabs on single posts): critic 2's E01 risk, not solved at blocking.
- The flash is abrupt: one visible frame of rise (f95→f96), then white. Whether that reads as "the mirror throws the
  sun at us" or as a cut to white needs real-time viewing.
- S1b reads as a radial burst of beams converging on a small dark crown; the field under the beams barely reads, and the
  M is a few pixels. The swing left changes the angle little on screen (the convergence point stays top centre).
- S2's suns twinkle as mirrors lock; the pale-green blob (board E05 issue) is visible in places (f174–f186).
- S3: the kindling and the pull-back read clearly; the landing is soft; the shot-3 beams (11–12.4 s) read as a scribble
  of straw around the M (critic 2's open problem, unchanged); the stop-down and type follow in order (camera lands →
  world goes → type).

## 4. Critic (zero-context, `review/critic_1.md`; evidence, not approval)
Its single most important problem, in its words: "The cause and effect the film is about never plays on screen".

| Critic finding | Severity (critic) | Checked |
|---|---|---|
| A. S1a: the rows read as café tables; no single outer mirror is seen turning first; the white is a whole-frame wash with no mirror seen meeting the lens; the camera's tilt pushes the sun to the top edge | blocks | agrees with my own look (§3). The geometry is exact (ψ = 0.010°), but at 35 mm and 19.6 m the first mirror is a small flat shape among near rows that dominate the motion |
| C. S1b shows the result, not the action: the beams are already converged when the white clears (f99–108); no wave running away; overshooting beams read as lines vanishing; the stele is 2–3 % of the width, the M unreadable; f135–168 a held tableau | blocks | consistent with the schedule: the outer rings turned during 2.1–4.1 s, inside S1a and the white (27 beams at f97); from behind, every beam lies on a line to one point, so the wave shows only as more lines |
| D. S2 reads as out-of-focus headlights: no ground, horizon or edge to orient; green tints f174–177, f186–188 | blocks (legibility) | the green blob is the board's known E05 issue |
| E. S3 opens on a flat bronze plate; the M reads at about f217 (9.0 s); VID spikes f216–224 | weakens | the camera plan is a pure dolly (camera_qc S3: no kicks, rotation 0); the spikes are INFERRED to be the pixel tracker on flat red |
| F. The strike reads as a switch: no beam seen arriving at the cuts | weakens | agrees; shot 3's beams are scribble at that size |
| G. "STUDIOS readable at about f325 and MICAF only at about f331" | polish | **not supported by measurement**: each word's level relative to its hold is equal on every frame (f331 0.460 / 0.458; both reach 90 % on f341). Red reads darker than orange at the same level (INFERRED) |
| G. The black tail is 5 frames; the cool may feel rushed | polish | MEASURED: frame mean < 1/255 from f427; max ≤ 8 only on f430–432 (3 frames) |

What the critic says works: the low push toward the sunrise, the reversed look along the light, the kindle at the right
edge, the gradient, the straight pull-back, the stop-down, the text in/hold/out, the left-to-right cool: "The last 8 s
or so follow the intent closely."

## 4b. Reading (INFERRED from the critic and the measurements together)
- **Shot 3 (8–18 s) works as staged.** The heat, the pull-back, the landing, the stop-down and the type play in order;
  the lock-up matches the brand (M silhouette 0.9885, hues 358.9° / 24.6°).
- **The first 8 s do not yet show the cause.** The physics is right, but the events (one mirror turns, its light hits
  us, the wave turns away, the beams swing onto the M) happen too small, too early, or inside the white.
- **Proposals for E_v02 (not built; the Director decides):**
  1. S1a: make the first mirror the subject: a longer lens (≈ 85 mm) on it alone, larger in frame, the sun kept in
     frame; let it turn alone first (the rest of the field waits ≈ 1 s); show the sun's image sliding across its glass
     for 6–8 frames before the white.
  2. S1b: hold the wave until after the cut so it plays on screen: the rows ahead of us turn over and their beams swing
     up and over, away from us, onto a stele and M large enough to read (a longer lens, lower and closer).
  3. S2: give the point of view an anchor: the M's own lit edge or the stele's shoulder in the foreground, the horizon
     in frame; fix the green blob.
  4. S3: open with the M readable (a wider first frame); make the strike arrive as light (the cut mirrors' beams seen
     landing); end the cool by 17.6 s for a 0.4 s black tail.

## 5. Gates
- The production `gates.json` still carries "Yes, skip to final" on blocking, motion, look-dev and final (3 Dec 2026,
  given for a 1080p render of v14). Those approvals are v14's; they are **not** E's. E's jobs run with
  `SF_GATES=productions/micaf_ident01/direction_e/gates.json`, where nothing is approved and `can-start motion` exits 1.
  Lesson recorded (2026-12-04, process).
- Not done: motion stage, look-dev, final, sound. No paid generation. Nothing committed.
