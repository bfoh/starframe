# MICAF ident 01, Direction B "The gradient opens": blocking motion test v01

4 Dec 2026. The Director, quoting B ("the flat M, then a push into the band where red turns orange. It is the closest
to the Netflix sting, so it is the most likely to read as a copy"): **"do same for the B concept"**. That means the same
as for C: a fuller board and a blocking motion test.

This is a blocking proof, not look-dev. Nothing here is approved. Critic notes are evidence, not approval.

## What was delivered
- **Video:** `blocking_B_v01.mp4`.
  - 15.0 s, 360 frames at 24 fps, 432×180 (2.40:1), H.264 yuv420p, silent, 496 KB.
  - sha256 `088c01b8…87686`.
  - Rendered with Cycles CPU (blocking stage: 4 samples + OIDN), Standard view, under `nice -n 19`.
- **Board:** `../../../storyboard/STORYBOARD_B_FULL_1.png`, `_2.png` and `_OVERVIEW.png`.
  - The 12 panels are stills of this same timeline (960×400, 64 samples), so the board and the test cannot disagree.
- **Script:** `../../../scripts/blocking_b.py`.
  - One timeline drives the frames, the panels (`--panels`, `--only`), the tracks and `blocking_log.json`.
- **Scene:** `blocking_b.blend`.
- **Measurements:** `qc/`, re-run by `qc_b_v01.sh`.
- **Review pack:** `review/` (review.mp4, every-frame strips, CRITIC_BRIEF.md, DIRECTOR_REVIEW.md) and the critic's
  notes in `review/critic_1.md`.

## The timeline (all PROPOSALS)
| Time | Frames | Beat |
|---|---|---|
| 0.08–0.88 s | f2–21 | The flat M arrives piece by piece: red pillar from the left, the Bridge up its seams' bisector, orange pillar from the right (8 cm slides, ease-out cubic; each fades up over 60 % of its slide). |
| 0.88–1.2 s | f21–29 | Readable flat M on black, 38 % of the picture height. The cuts are dark. |
| 1.2–4.17 s | f29–100 | One frontal push on P, the point where red turns orange (ramp 0.58, on the Bridge). Exponential: scale = exp(0.231·(t−1.2)³). The band fills the frame from about f85. |
| 3.82–4.17 s | f92–100 | The face dissolves (alpha 1→0) into the sheets behind it; the camera passes the face plane at f100→f101. |
| 4.17–6.6 s | f101–158 | Through 176 translucent sheets at 45° in the gradient's hues, towards a 0.8 m window of the band (the brand gradient by world x) at 6 m. The camera's distance to the window eases in log space, slow then rushing. |
| 6.6 s | f158→f159 | **Hidden join.** The window fills the frame at 10 cm; the next frame is the face itself at 10 cm. |
| 6.6–10.4 s | f159–249 | Pull-back from 10 cm to the lock-up: log distance and log lens 30→135 mm, ease-out cubic. Visibly still from about 10.0 s. |
| 10.0–11.5 s | f240–276 | MICAF STUDIOS fades in (1.5 s), starting as the camera visibly lands. |
| 11.5–14.2 s | f276–341 | Hold, 2.7 s. |
| 14.2–14.75 s | f341–354 | Exit: faces to black by 14.75 s, type by 14.6 s. Black to 15.0 s. |

## Fixed during the run (each VERIFIED by a re-render and a re-measure)
1. **About 2 s of flat orange around the join** (proof, every 12th frame).
   - Cause: the join was a plain plate of P's colour at 1.2 cm, and the pull-back started on a sine ease.
   - Fix: the join is now a window carrying the band's own gradient, at 10 cm, and the pull-back eases out.
   - MEASURED: mean |difference| between f158 and f159 is 2.6/255. The gradient alone fills the frame from about f151
     to f165 (OBSERVED, about 0.6 s).
2. **The pull-back did not land softly.**
   - MEASURED in render 1: camera_qc CAM-STEP-JUMP at f249. The camera still moved 0.077 m per frame one frame before
     it stopped dead (an ease-out with exponent 1.6, on log distance, at 13 m).
   - Fix: an ease-out cubic.
   - MEASURED: CAM-STEP-JUMP is clear; the per-frame step falls 0.0254 → 0.0065 → 0.0011 → 0.0003 m (f240, f245, f248,
     f249).
3. **Black slivers between the last sheets, f151–154**, as the camera rushed a 0.3 m window. This was the
   VID-PAN-KICK at f153.
   - Fix: a 0.8 m window, which covers the frame by f151 while 0.6 m of sheets are still in front.
   - MEASURED: 0.0 % near-black pixels from f149 to f158; VID-PAN-KICK has 0 items.
4. **The lock-up stood still for about 0.9 s before the name appeared.**
   - MEASURED: media_inspect froze from 10.04 to 10.92 s, because the type started at 10.6 s on a slow curve.
   - Fix: the type starts at 10.0 s and takes 1.5 s (Summit's measured order in the ident study, T-EDIT-01).
   - MEASURED: the only remaining freeze is the hold.
5. A motion arrow was drawn for an unlit piece (B01), and B07's caption claimed a window that the render did not show.
   Both were corrected from the renders.

The superseded frames are kept in `render1_f159-250/`, `render1_f092-158/` and `render2_f240-290/`, with the old panels.
The final frames come from:
- f1–91 and f291–360: render 1;
- f92–158: pass 3;
- f159–239: pass 2;
- f240–290: pass 4.

Total frame render time: 669.5 s.

## Measured (scripts, not opinions)
| Check | Result | Note |
|---|---|---|
| camera_qc, push (f1–100) | FAIL: SUBJ-IN-FRAME f96–100, SUBJ-IN-SAFE f95–100 | **By design:** the push aims at P, not at the Bridge's centre, so that centre leaves the frame in the last 5 frames before the crossing. No kicks, roll 0, view rotation 0. |
| camera_qc, sheets (f101–158) | PASS | No subject (the camera is beyond the mark). |
| camera_qc, pull-back + lock-up (f159–360) | PASS | After fix 2. Max speed 6.8 m/s at 13 m. |
| video_motion | PASS; WARN VID-PAN-SPEED 143.4 %W/s | The warning is the push and pull-back's image expansion, which this archetype is made of (the 14.3 %W/s rule of thumb is for pans). VID-PAN-KICK 0 items, VID-POPS 0, jitter 0.011. |
| Cut luma at the join (f159) | 0.543 → 0.531 (−0.012) | VID-CUT-LUMA PASS (limit 0.15). |
| media_inspect, declared windows | FAIL: black from 14.58 s (declared 14.70 s); freeze from 11.25 s (declared 11.50 s) | The faces' and the type's curves are slow at their ends, so the picture stops changing about 0.1–0.25 s before the keyed times. |
| media_inspect, beat windows (black 14.55–15.0 s, freeze 11.20–14.25 s) | PASS | Nothing else is black or frozen; 360 frames, 24 fps, 432×180, yuv420p. |
| Piece gaps while arriving (f1–24) | No overlap on any frame | Both gaps close to 0.0 mm only once each piece is home (f17, f21). `qc/piece_gaps.json`. |
| Lock-up identity, mark only (f300, 1600×667, `--align bbox`) | IoU 0.9925; **BOUNDARY-P95 0.511 %, FAIL** (limit 0.5) | The same value as C (0.511): the pieces are the storyboard's traced pieces in both. |
| Lock-up identity, mark + type | IoU 0.9803, PASS (limit 0.98); P95 0.243 % | C measured 0.9798 here. INFERRED: B's flat pieces (0.06 m) show less wall than C's 0.24 m extrusions. |

Not measured:
- sound (the test is silent);
- the brand colour at the lock-up against the master: the blocking stage uses Standard view and 4 samples.

## Copy risk against the Netflix sting
The ident study measured Netflix only from a 4 s tile (`cinematic-ident`, breakdown 09 B). Its numbers are coarse.

**Shared with Netflix (MEASURED there; DESIGNED here):**
| | Netflix (study, tile) | B v01 |
|---|---|---|
| Mark at rest | ≈ 38 % of picture height, centred, on black | 38 % of picture height, on black (the storyboard's LKM framing) |
| Arrival | strokes arrive left to right in ≈ 0.3 s | pieces arrive left to right over 0.8 s |
| Readable hold, then push | slow push, then roughly exponential | still until 1.2 s, then exponential |
| Through the mark | one stroke fills the frame, then a field of colour | the band fills the frame, then a field of colour |

**Different (DESIGNED; how it reads is INFERRED until someone sees it):**
- Netflix's field is thin **vertical** bars in many hues, blues included. B's are broad translucent sheets at **45°**
  (the M's own diagonal), only in the mark's red-to-orange ramp.
- Netflix ends in black after the bars go out, at about 4 s, and the mark does not come back in the tile. B comes back
  out of the same colour through a hidden join to the lock-up and the name, and runs 15 s.

**INFERRED:** The first 4 seconds of B follow the sting beat for beat: the mark on black at the same size, assembled
left to right, a readable hold, then an exponential push through it into colour. B's differences only arrive after
those 4 seconds. A cut-down of 4–6 s would be the part most likely to read as a copy.

## Open questions for the Director
- **D-B1 (copy risk).** Keep B's opening as it is, or change it? The opening means the first 4 s: the same size,
  left-to-right assembly and exponential push as the sting. Possible changes, as proposals:
  - assemble along the M's diagonal instead of left to right;
  - change the mark's size;
  - push down the Bridge's diagonal instead of straight in.
- **D-B2.** The sheets: keep them broad at 45° in the ramp's hues, or change their width or angle?
- **D-B3.** The window of the band reads as a flat square in the sheets (B07–B08, OBSERVED). Keep it as a graphic
  device, or hide the join another way, for example sheets dense to the end?
- **D-B4.** The cuts stay dark, as the 30 Nov board designed B. The 30 Nov notes say this wastes the logo's best
  feature. Light them at the lock-up, as A does?
- **D-B5 (timing).** The dive runs 1.2–6.6 s, the pull-back 6.6–10.4 s and the hold 2.7 s. Is that the right shape for
  the theatrical version, and does B need a sting cut-down at all?

## Critic (zero-context, notes in `review/critic_1.md`) and the main session's checks
The critic's main finding: **the dive is not continuous.** The push dies into a still field, the sheets show no
readable travel or target, and a one-frame jump leads into a second still field. Checked claim by claim against the
frames and the scene:

| # | Critic's claim | Check | Verdict |
|---|---|---|---|
| 1 | Two dead flat fields, f85–95 and f152–164 | MEASURED: across f86–93 the mean frame change is under 1.1/255 while the camera closes 15–19 % per frame (the push's fastest ratio). Across f152–158 it is 1.5–3.9, and across f160–164 about 0.6, while the camera pulls back about 11 % per frame. | **Confirmed.** The camera never stops, but a smooth gradient carries no visible motion, so on screen the dive stalls twice (about 0.35 s and 0.55 s). My "about 0.6 s of gradient only" was the same stretch; I had judged it acceptable, and the critic reads it as a stop. |
| 2 | One-frame jumps at f137→138 and f150→151 | MEASURED: frame change 17.3 at f138 (8.1 before it) and 19.8 at f151 (8.7 before, 3.9 after). OBSERVED: at f150 a pale sheet at the lens fills the frame, and at f151 it is gone. | **Confirmed.** Cause INFERRED, not tested: sheets on the travel axis pass the lens within one frame, at 0.12–0.14 m per frame. The field's clear core is 6 cm. |
| 3 | The tunnel does not read as forward travel; the camera may move sideways, or the sheets may be edge-on | Code: the camera's x and z are fixed at P, so it travels straight along +Y (VERIFIED in `camera()`; view rotation 0). The sheets face the camera (`blade_field`: quads in the x–z plane), 0.06–0.32 m wide and 1.0–3.2 m long. | **The reading is confirmed; the inferred causes are not supported.** There is no sideways move and the sheets are not edge-on. They are 3–50 times longer than wide, so they read as streaks. The sheet distance eases slowly at first (`0.15u + 0.85u⁵`), so little approaches the lens before about f140. |
| 4 | The colours drift outside the gradient | MEASURED: f105 mean RGB (198, 51, 37), 5th percentile (96, 7, 15); f142 mean (253, 138, 69), 95th percentile (255, 178, 89). Code: the sheets use `WARM[:6]` from the 30 Nov board, #8E0F1A to #FFB35C ("deep crimson near the camera, white-gold far"). | **Confirmed.** The cause is the palette, read in the code: it is deliberately wider than the mark's ramp. Stacking is not the main cause. |
| 5 | Black slivers, f103–141 | MEASURED: near-black share is 1.4–2.0 % at f100–104, 1.0–1.3 % at f109–110, 2.7–6.8 % at f126–128 and 3.2 % at f139. | **Confirmed.** Fix 3 above removed the slivers only at f149–158. |
| 6 | The assembly is a fade, not a build | MEASURED from the script: the slides are 8 cm, about 2 % of the frame width (about 9 px at 432). Each piece is fully lit only after 94 % of its slide has happened (ease-out cubic; full brightness at 60 % of its time). | **Confirmed.** |
| 7 | The landing creeps for about 1 s | It matches the ease-out cubic chosen in fix 2. | Confirmed. It is a design choice to judge at normal speed. |
| 8 | MEDIA-BLACK and MEDIA-FREEZE come from the head, the tail and the holds | MEASURED: the failures are black from 14.58 s and freeze from 11.25 s (see the table above). The head (f1–2) is inside its declared window. | **Not supported.** |

**Verdict on v01 (evidence, not approval):**
- The board's beats, the identity at the lock-up, the hidden join's match (2.6/255) and the camera paths hold up.
- The core promise of B, "one unbroken dive", is **not** shown yet. It stalls in two flat fields, has two one-frame
  sheet pops and black slivers in the tunnel, and the colours leave the mark's ramp.

**What a v02 would test (proposals, not done):**
- keep a visible scale cue in both fields: start the dissolve while the M's edges are still in frame, and bring the
  pull-back's edges back sooner;
- a wider clear core, or sheets that fade out by their distance to the lens, so none passes the lens in one frame;
- a warm backing, or denser sheets, behind the tunnel;
- the sheets' palette limited to the mark's ramp;
- wider sheets, so they read as sheets, not streaks;
- the window made a clearer target, or dropped (D-B3).

D-B1 (the copy risk in the first 4 s) should be answered first, because it changes the opening that v02 would build on.
