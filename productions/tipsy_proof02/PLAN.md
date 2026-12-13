# PLAN — OFFICIAL TIPSY TV Pilot 001 Proof 02: The Impossible Perspective (upright monumental reveal)

## Update 22 Nov 2026 (~02:00): path v6c proposed after the v5 clay review
The 7 s v5 clay (960x540) was reviewed before anything was shown to the Director. Three problems were confirmed with
numbers:
1. **Shot 02 was one slab.** The zero-context critic (OBSERVED: "one light plane fills about 85–90 % of the frame
   (f43–55)", severity "blocks") and the chunked viewer both reported it. MEASURED: the largest featureless region
   is 0.62–0.75 of the frame at global 186–198 (`scripts/flat_region.py`, 960x540 clay). The heading turned onto the
   P stem front.
2. **The pull-back after the crossbar was fast**: distance to the fronts grew at 1.68/s (log-rate, f232). The critic
   saw "the rising turn reads as a snap" at local 89–93.
3. **The size changed after recognition.** Word width fell from 0.949 to 0.784 of the frame after all letters
   entered (17 %, 11 % in the first 8 frames).

**Path v6c** (`camera/path_v6c.json` → `camera/v6c/`) keeps the concept and Shot 01:
- Shot 02 holds ~0.45 H from the fronts with the heading along the row (−51° → −45°).
- The retreat follows a near-constant log-rate and slows before the last letter enters.
- The Y enters through the lateral arc and the last of the turn.
- The heading turn is one smooth ease from f172 to f288; the pitch eases f198 → f290.
- Hero at 4.75 H: word 0.866 of the frame width, pitch 1.2° so the word sits nearer the vertical centre.

| MEASURED from the plan (`scripts/eval_path.py`) | v5 | v6c |
|---|---|---|
| Peak view angular speed | 20.0°/s (f241) | 20.6°/s (f234) |
| Per shot, view ang. speed max (°/s) | 3.2 / 12.0 / 19.8 / 20.0 / 4.6 | 1.6 / 11.0 / 20.6 / 20.3 / 6.0 |
| Recognition window 266–278: ang. speed / ang. acc. | 8.0°/s / 14.2°/s² | 9.5°/s / 14.3°/s² |
| CAM-ANG-KICK (plan_ang_check, camera_qc) | none | none (camera_qc PASS, warn CAM-CROSSING 2.65 s) |
| Distance to the fronts, log-rate peak | 1.68/s (f232) | 1.36/s (f241) |
| Distance to the word centre, log-rate max in Shot 04 | 0.82/s | 1.00/s (faster here, more even overall) |
| First frame with all five letters fully in frame | f272 | f275 |
| Proxy reading order (blocking ID pass) | T 236, TI 238, TIP 246, TIPS 257, TIPSY 267 | T 241, TI 242, TIP 249, TIPS 259, TIPSY 269 |
| LEG-EARLY-PARTIAL (before f240) | 3 (WARN) | 0 (PASS) |
| Word width: at all-in → end | 0.949 → 0.784 (−17.4 %) | 0.932 → 0.866 (−7.1 %) |
| Clearance minimum | 0.352 H | 0.461 H |
| Shot 02 largest featureless region (480x270, 8 spp, same settings, f174–210 every 6th) | 0.34–0.62 (mean 0.44) | 0.32–0.44 (mean 0.36): a modest gain in clay; the clearer difference is in the lit stills |
| Same at the 7 s 960x540 clay (24 spp), every frame 173–203 | mean 0.54, max 0.77, 15 frames > 0.6 | mean 0.48, max 0.62, 6 frames > 0.6 |

The featureless-region proxy merges neighbouring surfaces that have the same clay shade across soft bevel lines
(OBSERVED in the region mask at v6c f174–186, where it spans the I and the P stem). It is a weak proxy, and it
understates the separation the lit look gives.

What v6c does **not** fix:
- The word still builds left to right (T → TI → TIP → TIPS → TIPSY). This is the coplanar limit, and the Director
  decides on it.
- Rotation in Shots 03–04 is still ~20°/s, far above the 7.8°/s pan guide.
- Recognition moves 2 frames later (proxy f269, inside Shot 04; the sound hit moves with it).
- Shot 01 changes slowly (critic: "almost frozen" for the first ~20 frames).

Evidence:
- `stages/path_v6/v5_vs_v6_shot02.png` (clay, same settings);
- `stages/path_v6c/v5_vs_v6c_lit_shot02.png` (lit);
- `camera/v6c/PROOF_02_CAMERA_PATH_v6c.png`;
- `stages/path_v6c/id/legibility.md`, `stages/path_v6c/camera_qc.md`.

The 960x540 clay and lit of v6c were rendered on 22 Nov 2026 (`scripts/render_proof02_v6c.sh`, `stages/v6c/`); results, critics and open problems are in `review/DIRECTOR_REVIEW_PROOF02.md`. v5 stays complete as the
comparison. The sections below describe v5 as it was planned.

---

Proposals only; the Director decides. Camera path **v5**: `camera/path_v5.json` → `camera/v5/camera_plan.json`
(`scripts/p02_camera.py`: cubic Hermite position, Gaussian-smoothed heading/pitch, min-jerk lens and light schedules).
Units: H = cap height = 20 m. Fronts on y = 0 facing −y, depth 0.5 H (10 m), 0.03 H (0.6 m) rounded rim bevel.
Lens: 35 mm fixed for the whole move (lens study: `camera/lens_study/LENS_STUDY.md`).
All numbers are MEASURED from the plan (`camera/v5/camera_stats.json`) unless marked otherwise.

Why v5 replaced v4 (22 Nov 2026, before any 7 s render was shown): the v4 blocking strip failed two of the Director's
own conditions. (1) Shot 02 was the front of the P seen from below for ~1.8 s ("not drifting beside one featureless
slab"). (2) Proxy reading order P → PS → IPS → TIPSY, with the T arriving last ("not as PSY becoming readable long
before the T"). v4 stays in `camera/v4/`, `stages/path_v4/` and 36 partial clay frames in `stages/v4/` as evidence.

| Shot | Frames | Intended movement (Director's words) | Camera (what v5 does) | Motion verb | Governing approach | Proving checks |
|---|---|---|---|---|---|---|
| 01 Forbidden edge | 144–172 | "A slow lateral dolly with restrained forward progression." | Low (1.4–1.5 m) 6.4 m in front of the P, looking 50–52° left along the row and up 17–19°; glide 0.09–0.19 H/s; view turn ≤ 3.1°/s | glide | near-field: P stem, I and T stems as receding forms; gold "opening" at 12–15 % ("almost completely dark"); warm graze lines on the vertical bevels | camera_qc kicks; first frame shows several forms (OBSERVED); clearance ≥ 0.35 H |
| 02 Cathedral of forms | 173–203 | "A controlled forward tracking movement with pronounced but graceful parallax." | Tracks left toward the T–I passage (x −0.08 → −0.58 H, 6.6–7.2 m from the fronts), heading −50° → −41° (≤ 13.1°/s); the gold glow through the passage rises 15 % → 85 % | track | stems at different distances give the parallax; the passage is "the distant opening" | PARALLAX-CROSSING; view turn rate; clay strip |
| 03 Discovery | 204–239 | "Combine a slow crane rise with a modest lateral arc. Begin the turning movement early …" | Reaches the T–I mouth; the T arm (the crossbar) crosses the top of frame (seen f222–234 in the first v5 strip; to re-check on the final clay); rises 2.0 m → 5.1 m, turns −40° → −15°, starts the pull-back at f220 | rise + arc | turning spread from f172; pitch peaks early (f196) so its reversal never meets the fastest heading turn; view ang. vel ≤ 19.9°/s, ang. acc ≤ 16.4°/s² | LEG-EARLY-WORD ≤ 0.2; heading-rate profile |
| 04 Impossible alignment | 240–271 | "A continuous rising arc resolving into a carefully planned hero viewpoint. … minimal angular acceleration at the recognition moment." | Rising arc out from the left: 1.9 H → 4.5 H from the word centre, x −0.95 → 0 H, heading −14° → −1°, pitch 13.5° → 2.5°; the T is in frame first, the Y completes the word at f266–272; gold and graze dim f234–250, fronts lit f256 → f278 | arc out | recognition window 266–278: view ang. vel ≤ 7.8°/s, ang. acc ≤ 14.2°/s², word-distance log-rate ≤ 0.50/s | LEG-FIRST in 256–284 (proxy); blind reviewers (Gate D) |
| 05 Monument | 272–311 | "Gentle retreat and controlled settling. Do not create a dramatic change in letter size immediately after recognition." | Retreat 4.6 H → 5.5 H from the word centre (5.25 H from the fronts), decelerating to a near-frontal hero (heading −0.5°, pitch 0.4°), word 78 % of frame width; gold back to 50 % for warm bevel highlights | settle | min-jerk ease into the hero; end velocity −0.06 H/s (still breathing) | word-distance log-rate ≤ 0.32/s; final framing balance |

An earlier v5 draft failed camera_qc CAM-ANG-KICK at f214 (pitch peak at f216 reversing while the heading turned
at 18°/s); `scripts/plan_ang_check.py` reproduced the spike from the plan alone, and moving the pitch peak to f196
removed it (VERIFIED by the same check). The render uses the corrected plan.

## Known weaknesses of v5, measured before review (to be judged at normal speed)
1. **The word still builds before it is complete.** Proxy (clay): T f236, TI f238, TIP f246, TIPS f256, TIPSY f266.
   In the lit key frames the dark fronts (L* 12–25) are still outlined by gold side walls and bevels, so the same
   left-to-right build is visible (OBSERVED). With coplanar complete letters, any camera that is closer than ~4.3 H
   crops the word; v5 chooses the order (T first and whole, reading order) and shortens the partial phase, but
   cannot remove it. "TIP" and "TIPS" are English words: blind reviewers may report them.
2. **Rotation in Shots 03–04** peaks at 19.9°/s in both (v4: 19.6 / 16.7), well above the RED 7-second
   pan guide (7.8°/s at 35 mm); the background is dark and the camera translates, so it may not judder; to be
   judged at normal speed.
3. **Shots 01–02 change slowly** (frames 144–198 look alike in a strip at every 6th frame); the motion is mostly
   along the view axis.
4. The heading still settles inside the recognition window (heading acc 11.6°/s², v4 2.2°/s²).

## Open questions and the cheapest stage that answers each
| Question | Stage | Output |
|---|---|---|
| Does the move read as one continuous discovery at 24 fps? | 960x540 clay, motion blur | `stages/v5/clay_960` → review.mp4 |
| When do independent viewers first recognise the whole word? | same clay + lit, blind reviewers, no word given | `review/gateD_*` |
| Do fronts, sides and bevels separate under the look? | lit stills + 7 s lit | `stages/path_v5/lit_keys`, `lit_measure.py` |
| Which lens? | projection study + three lit stills | `camera/lens_study/` |

## Decisions that belong to the Director
- Letterforms for the motion proof (C2 is a proposal; the approved logo is unchanged).
- Lens (proposal: 35 mm fixed).
- Reading order before the full word: v5 (T first, reading order) or v4 (middle first, T and Y last together).
- Materials / mood (satin silver-white fronts, gunmetal sides, champagne bevels, navy).
- Whether Proof 02's reveal timing, camera and look justify a look-dev or final stage.
