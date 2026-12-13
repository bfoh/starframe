# MICAF ident 01: Direction A "Light in the cut", blocking v04 (V1–V7 on top of v03)

**Status (1 Dec 2026): nothing is approved.**
- **The Director's words.** To "Build v04 with V1–V7, using V1-a for the push entry?" the answer was **"Yes, build v04"**.
- **Not an approval.** That is a go-ahead to revise, not an approval of any stage. `gates.json` holds QC and critic
  notes only.
- **What this is.** A 320×180 blocking proof with flat brand colours and no bevels.
- **The design.** `V04_DESIGN.md`: every change, the check that proves it, and what stays unchanged because it is
  still your decision (D-17, D-20, D-16, D-22, D-23).
- **The trademark line is unchanged:** no N, no ribbon, no Netflix red, no vertical multicolour bars, no "ta-dum".

**What the evidence says (details in §2–4):**
- **What V1–V7 fixed (MEASURED).** Every proving check ran on v03 first and failed there.
  - The cut's edge stays brightest through the entry: 12 failing frames → 0.
  - Grey in the bars: 0.258 → 0.028.
  - The cut lights after the seal (−8 → +2 frames) with no grey plane (4 → 0).
  - The exit: one lit component (was 34), ending 0.3 px from T1 (was 11.2), then 9 black frames (was 3).
  - Camera B at f193: 0.04 → 0.114.
  - The glint shows in 41 frames (was 0).
- **The two V-check fails are measuring faults, shown by diagnostics (§2).**
  - ONEBYONE: counted after joining the specks, the bars go out one at a time (largest drop 1; v03 6).
  - FACE-SAT: with the white cut taken out, the faces read saturation 0.85–0.88 from their first lit frame (v03
    fails 23 frames).
- **Plan checks: 31 of 34 pass.** Camera B's "start from rest" check fails because V5 starts it moving on purpose.
  That is a QC-exemption question (D-16).
- **The main problem, VERIFIED.** Both critics independently named the same problem: **the cut does not read as a
  window during the push (f121–146).**
  - V1-a did clear the cut onto the bar field. But the faces shred into the same streaks at the same time, a beat
    kept from v03, so inside and outside the V look alike. MEASURED over f128–144: inside the cut, mean luma 118–124;
    on the faces, 100–122; both about 80 % lit.
  - **A diagnostic re-render with the faces held solid** (`diag/window_sheet.png`) shows the V reading clearly as a
    white-rimmed window onto the bars, with the camera passing through it.
  - The shred is the reference's "strokes shred into streaks" beat, so keeping or dropping it is yours to decide
    (D-24).
- **Also VERIFIED:**
  - The exit gives six events 15 frames, and the last spark is 2 px at luma 82 (the first: 6–50 px at 255).
  - The lone gold bar shows for 1 frame before the cut (v03: 3).
  - The glint's start spills above the block onto black for about 10 frames (f290–299).
  - The Bridge touches the top of the frame until f196 (v03: f199).
- **CONTRADICTED or partly so:**
  - "Inside the cut is darker than the faces": it is 2–23 luma brighter on average, but not enough to read.
  - "The opening mark is another colourway": same hue and saturation, 20 % darker (the face level in shot A is
    0.8).

## Watch first
| File | What |
|---|---|
| `review/compare.mp4` | v03 \| v04 side by side at 24 fps |
| `review/review_x3_view.mp4` | v04 alone, scaled ×3 for viewing (still 320×180 pixels) |
| `review/review.mp4`, `blocking_v04.mp4` | v04 at its true size, with and without the caption band |
| `sheets/full_entry.png`, `full_bars_out.png`, `full_build.png`, `full_exit.png`, `full_faces.png` | the five places v04 changes, from the full render |
| `diag/window_sheet.png` | the critics' main problem and its test: f124–144 as delivered (top) and with the faces held solid (bottom) |
| `review/strips/` | every frame |

## 1. What v04 changes
The design is `V04_DESIGN.md`. Each row names the check that proves it; every new check ran on v03 first
(`../v03/qc/plan_qc_v04checks.md`) to confirm it fails where v03 failed.

| | v03 problem (v03 report §4) | v04 |
|---|---|---|
| **V1-a** | the cut card dimmed and warmed into a flat orange, then brown, triangle as the camera reached it | the cut's light moves to a white rim held at about 3 px on screen (strength 4, f108 to the crossing); its interior stays white to f118 and clears by f126 with no warm colour, so the bar field shows through the notch. The bars come up earlier (gain 0.8 by f122). Same for the lower cut |
| **V2** | grey bars, flat orange boards, bars going out in groups | bar width capped at 0.02 m (was 0.045); the lightest bucket is gold #FFE6A8 (was #FFF0D6); light buckets fade through #FE8F40; the 12 most visible bars go out one a frame, nearest first (f168–179); the next 35 (of 40 allowed) at f160–167; the rest at f156–163; **600 bars** (was 420; see below) |
| **V3** | the cut greyed up from f238, before the keystone | the keystone's sweep (f240–247) and seal (f247) are unchanged; the cut's rim lights at f248 (strength 2.5), its interior fills f248–250 |
| **V4** | two hairlines, two dots, 3 frames of black | exit starts at f337 (hold 2.22 s); faces wipe back; the lower cut goes out f340–345; the upper cut closes into its hairline f344–349; the hairline runs back into T1 f348–351; the spark flares at T1 f349–352 |
| **V5** | camera B barely moved f181–193 (0.04) | quintic with start velocity 0.5 (0.114 at f193; 0.98 at f240; lands f250 at zero speed); a 1 cm gold edge rim on the Bridge at 2.2 from f184 |
| **V6** | faces filled uniformly through muddy brown; the cut's glow veiled them | faces sweep left to right over f44–74 at 0.8 and wipe back at the exit; the cut peaks at 6 at f31 (was 8 at f36) and holds 1.5 from f44 (was 4–5); the spark is gone by f40 (was f60) |
| **V7** | glint ≤ 22 px | a 0.18 × 0.022 m streak (about 16 × 2 px at the lock-up) at strength 10, along the cut's edge over the red face (VL → VA → T1, f290–314), then along the lower cut (T2 → B2, f316–334) |

**Fixes found in the sparse proofs (before the full render):**
- Only 4 bars passed the first "most visible" test (all four corners in frame, ≥ 8 px long). Relaxed to: centre in
  frame, projected width ≥ 0.6 px. 12 bars now make the last tier and 22 the middle tier.
- The rim's open side (the top of the V, on the block's outline) drew a white bar across the frame at f138–142. That
  edge is now left dark.
- The keystone's cut interior showed grey at f249–250. Its fill is now f248 → f250.
- The glint: half the streak sat on the white cut (23–190 px changed). Moved outward onto the face: 42–217 px, but at
  0.12 × 0.008 m it read as a 1 px sliver (f300 53 px, f320 47, f325 42). At 0.18 × 0.022 m: 363–1081 px in the
  frames rendered (f295–330).

**Fix found in the full-render QC (then re-rendered in full):**
- The first full render, with 420 bars, dropped PLAN-SPECTRUM-COVER from 0.554 (v03) to **0.455**. MEASURED: lit share
  was lower by 0.08–0.13 in every frame f146–162.
- The cause is V2's narrower bars. Their log-mean width is 0.009 m, against v03's 0.016.
- The fix is 600 bars of the same width. That restored **0.558**, and the dim-grey share stayed at 0.028.
- The first render's QC and its frames f140–189 are kept in `_first_full/`.

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)
The render ran on Cycles CPU at 320×180, 4 spp, under `nice -n 19`, one job at a time.
- Shot A: median 0.366 s per frame, 73.9 s.
- Shot B: median 0.339 s per frame, 63.5 s.

### The proving checks of V1–V7 (`qc/plan_qc.md`)
Every one of these was run on v03 first (`../v03/qc/plan_qc_v04checks.md`) and failed there.

| | Check | v03 | v04 | Rule | v04 |
|---|---|---|---|---|---|
| V1-a | PLAN-CUT-LEAD (frames f100–146 where the cut's edge band is darker than the brightest 5 % outside it) | 12 (f134–145) | **0** | == 0 | PASS |
| V2 | PLAN-BAR-GREY (largest dim-grey share of lit pixels, f156–178) | 0.258 | **0.028** | ≤ 0.05 | PASS |
| V2 | PLAN-BAR-ONEBYONE (largest one-frame drop in lit components, f167–179) | 15 | **18** | ≤ 1 | **FAIL**: the count is broken by specks; see below |
| V3 | PLAN-CUT-ORDER (cut first lit − keystone seated) | −8 | **+2** (seat f247, cut f249) | ≥ 0 | PASS |
| V3 | PLAN-CUT-GREY-B (frames where the cut reads as a grey plane, f236–256) | 4 | **0** | ≤ 2 | PASS |
| V4 | PLAN-EXIT-ONE (most lit components, f347–360) | 34 | **1** | ≤ 1 | PASS |
| V4 | PLAN-EXIT-T1 (last lit frame's centroid to T1) | 11.2 px | **0.3 px** (f351) | ≤ 3 | PASS |
| V4 | PLAN-EXIT-BLACK (black frames at the end) | 3 | **9** (f352–360) | ≥ 8 | PASS |
| V5 | PLAN-CAMB-START (camera B progress at f193) | 0.04 | **0.114** | ≥ 0.10 | PASS |
| V6 | PLAN-FACE-SAT (frames whose block pixels have median saturation < 0.6) | 19 | **6** | == 0 | **FAIL**: the check counts the white cut; see below |
| V7 | PLAN-GLINT-SEEN (frames f283–342 with ≥ 60 px changed) | 0 | **46** (41 of them glint frames f290–334, 113–1123 px, median 570; 5 are the exit's start) | ≥ 12 | PASS |

### The rest of the plan checks: 31 of 34 pass
| Check | v03 | v04 | Rule | v04 |
|---|---|---|---|---|
| PLAN-ENTRY-STEP (largest mean-luma step, f110–160) | 9.63 (a rise) | **8.56** (a rise, f138→139: 81.0 → 89.6) | ≤ 8 (P) | **FAIL** |
| PLAN-SPECTRUM-COVER (mean lit share, f148–158) | 0.554 | 0.558 (min 0.35, max 0.76) | ≥ 0.5 (P) | PASS, after the 600-bar fix (§1) |
| PLAN-KEY-CAM (camera B progress as the keystone starts) | 0.976 | 0.98 at f240 | ≥ 0.97 | PASS |
| PLAN-HOLD | 2.43 s | **2.22 s** (lock-up f283.6 → exit f337) | ≥ 2.2 | PASS (the exit starts 5 f earlier, as V4 planned) |
| PLAN-READABLE | 60 f | 56 f (2.33 s, f73–128) | ≥ 31 | PASS |
| PLAN-WHITE-SHARE (worst frame) | 0.063 | 0.073 (f140) | ≤ 0.6 | PASS |
| PLAN-TEAR-MAXSTEP | 0.418 | 0.426 | ≤ 0.6 | PASS (D-20 unchanged) |
| PLAN-JOIN-MATCH, JOIN-LUMA, JOIN-BAR, JOIN-FLAT | 0.971, 0.14, 0.023, 0 | 0.971, 0.13, 0.023, 0 | | PASS (D-17 unchanged) |
| PLAN-FILL-GAP, SEAL, SAFE-B, STRIKE-GAP, SHRED-INSIDE, BARS-BEHIND, NOTCH-CENTROID, NEARCLIP, PIVOT-DRIFT-A/B, BLACK-FIRST/LAST | pass | 14 f, 0.0, 0, 7 f, 1.0, 0.0146 m (600 bars), 0.00018 W, 0.0977 m, 0/0, 0/0 | | PASS |

**The three fails, looked at frame by frame:**
- **PLAN-ENTRY-STEP 8.56 (v03 9.63).** It is still a **rise**, inside the same accelerating ramp. Steps from f133:
  +4.6, +4.5, +4.9, +6.2, +7.6, **+8.6**, +5.0, +2.9, +4.6, +6.2, +7.8, −2.8, +0.5, −1.7, −5.7, −3.7, −6.6, −4.4. The
  largest drop is −7.0 (f157), where the bars start going out. The limit is a proposal that does not tell rises from
  drops (D-16).
- **PLAN-BAR-ONEBYONE 18 is a measuring fault, not the frames.** OBSERVED on `sheets/full_bars_out.png`: from f170
  the streaks go out about one a frame until one bar is left at f180. The check counts connected components at
  luma > 40. A fading bar breaks into 1 px specks at that threshold: f172 has 25 components, of which 17 are 1–3 px.
  **Diagnostic** (`diag/v04_diag.py`, `diag/v04_diag.json`; the recorded check is unchanged). Same count after a
  1 px dilation, f166–180: 8, 8, 8, 8, 9, 8, 7, 7, 7, 6, 5, 4, 3, 2, 1, so the largest drop is **1**. v03 by the
  same diagnostic: 19, 21, 18, 12, 13, 14, 14, 9, 8, 7, 5, 5, 1, 1, 1, so the largest drop is **6**.
- **PLAN-FACE-SAT 6 measures the cut, not the faces.** The failing frames are f44–46, f344 and f348–349.
  - At f44–45 nothing is lit yet but the cut. The sweep's first red shows at f46 (`sheets/full_faces.png`). At
    f348–349 only the hairline is left. My check's block mask includes the cut, which is white by design.
  - **Diagnostic** (same file): the same rule on the block **minus** the cut (near-white pixels, dilated 2 px).
    - v04 fails at **3 frames**. Two are f44 (229 px, saturation 0.42) and f45 (201 px, 0.52): the cut's glow,
      with no face lit yet. The third is f349 (212 px, 0.20): the hairline's glow.
    - From f46 the faces read 0.85–0.88. Through the exit wipe (f337–344) they read 0.76–0.80.
    - **v03 by the same diagnostic fails at 23 frames** (f44–66, 0.21 → 0.60): its muddy fill.

### Other QC
| Report | v03 | v04 |
|---|---|---|
| `camera_A` | PASS | PASS |
| `camera_B` | PASS (ease start 0.0011) | **FAIL: CAM-EASE-ENDS-START 0.3006** (≤ 0.02, "move should start from rest"). This is V5 itself: camera B now leaves the cut with half its mean speed. Its end still lands at rest (0.0), and there is no kick, jerk or step. Whether a move that starts on a cut may start moving is a QC-exemption question (D-16) |
| `cut` | PASS | PASS |
| `motion_beams` | PASS | PASS |
| `video_motion` | PASS. VID-PAN-SPEED warn 76.69 %W/s; no pops; jitter 0.0306 | PASS. VID-PAN-SPEED warn **48.85** %W/s; **VID-PAN-KICK warn at f186**; no pops; jitter 0.0278. The estimator reads the Bridge widening as a pan: 61 %W/s at f182 in both v04 encodes. The f183–190 readings moved between two encodes of the same shot-B scene (11.8 → 36.5 at f183; the kick appeared only in the second). INFERRED: the estimator is unstable on the widening, which is not camera motion |
| `media_beatwindows` | PASS | **FAIL: MEDIA-BLACK 14.33–14.96 s.** The detector reads f345–360 as black. f345–351 are the designed hairline phase: one white cut, then a hairline, then a dot, on black (`sheets/full_exit.png`). The truly black frames are f352–360 (max code ≤ 2). I set this report's black window from 14.6 s before measuring, and it was too late. v03 failed the same way at f349–351 |
| `media_planwindows` | FAIL | FAIL: the same exit window, plus the designed opening black and freeze (0–0.67 s), as in v03. 360 frames, 24 fps, 320×180, yuv420p |
| PSE proxy (frame-mean relative luminance; not certified) | 0 transitions in any 1 s; peak 0.327 | 0 transitions in any 1 s; peak **0.30** at f144 |

The blocking stage stays FAIL in `gates.json` because of the identity bevel (D-8) and type reports, as in v01–v03.

## 3. What I saw (OBSERVED on the sheets, with measurements where I made them)
- **Fill f44–74.** The cut glows alone until f45. Red enters at the left edge at f46, and the sweep crosses the
  block to f74. The colour is saturated red, then orange, with no brown stage. The spark is gone by f40.
- **Entry f100–146.**
  - The cut's interior is white to f118, turns pale and translucent at f122, and opens onto the bar field by f126.
  - From f126 the cut reads as a white outline (two lines of the V, then the lower cut) over streaks. That outline
    stays the brightest thing in frame until the camera crosses at f146. The top of the V is no longer drawn.
  - Inside and outside the V the streaks look alike (red left, orange and gold right). So the "window" reads as an
    outline crossing a field more than as an opening into a different place. INFERRED; it needs normal-speed
    viewing.
- **Bars f146–180.**
  - The field is wall to wall at f146–154. The bars are thinner than v03's and read as streaks, not boards.
  - From f170 they go out about one a frame until the single gold bar is left (f180).
  - Some fading bars still pass through a dull **brown-orange** (f168, f175–177). That is #FE8F40 at low strength,
    not grey: the dim-grey share is 0.028.
- **Bridge f181–200.**
  - The bar widens into the cream Bridge with a soft glowing edge.
  - **It is still cut by the top of the frame until f196.** MEASURED, lit pixels on the top row: 24–42 over
    f184–196, and 0 from f199 (v03: from f202). V5 gained about 3 frames there, not the full window. INFERRED: the
    Bridge's widening, not the camera, sets how long it touches the top.
- **Seal f247–250.** The M is complete with a dark notch at f247. The cut's rim lights white with glare at f248.
  - MEASURED in the upper V, median luma: 48 (f248), **193 (f249)**, 255 (f250).
  - So one frame reads light grey. That is inside the check's limit (the grey band is luma 40–170) but visible on
    the sheet.
- **Glint f290–334.** A short white run along the V's edge over the red face, then along the lower cut's edge. It
  ends at B2 with a small glare at the bottom of the block (f330).
- **Exit f337–360.**
  - The Bridge wipes out first as a black diagonal (f339–341), then the pillars wipe back.
  - The type fades through dull red-brown (f342–345). The type exit is unchanged from v03 and was not part of V6.
  - The lower cut is gone by f345. The upper cut closes into one hairline (f346–349), which shortens toward T1 (f350).
    One dot shows at f351, then black from f352.
  - The hairline's glow is very slightly green at f349. MEASURED: mean RGB of glow pixels (17.8, 21.8, 15.8). v03
    showed the same at f351. Cause not tested.

## 4. Critic notes, checked against measurements
Two zero-context critics read only `review/`: `review/critic_1.md` and `review/critic_2.md`. Both are recorded in
`gates.json` as evidence, never as a gate. Below is each claim as they made it (OBSERVED or INFERRED) and what my own
check found.
- **VERIFIED:** a test reproduced the claim or its cause.
- **CONTRADICTED:** the measurement says otherwise.
- **Real time:** the claim needs viewing at normal speed.

**Both critics independently named the same most important problem: the cut never reads as a lit window onto a
deeper field; the camera seems to push into a striped surface, not through the light in the cut (f121–146).**

| # | Claim (critic) | Check | Verdict |
|---|---|---|---|
| 1 | The inside of the V is dark or no brighter than the faces while the faces shred into the same streaks as the bar field, so there is no window and no "through the cut" (both; their most important problem) | **Measured** (`diag/window_luma.py`, `.json`). The cut interior (polygon through camera A, eroded 4 px) reads mean luma 255 to f120, then 237 (f122), 178 (f124), 121 (f126), and 118–124 to f146. The faces read 100–122 over f128–144. Lit share is 0.79–0.86 inside and 0.71–0.93 on the faces. Luma spread inside ÷ on the faces: **0.82–1.29**.<br>**Diagnostic re-render** (`diag/window_diag_render.py`, `diag/window_sheet.png`, f124–144). The delivered variant matches the frames exactly (difference 0.0). With the shred strands removed and the faces held at 0.8, the V is a white-rimmed opening in a flat red-to-orange block with the bars behind it, and the camera crosses it at f140–144. Spread ratio: **2.15–2.41**.<br>**Cause:** my v04 kept v03's shred (the faces dissolve into strands over f106–140) and lit the bars behind it (V1-a). The two look alike, so the window is lost in the shred | **VERIFIED**, symptom and cause. "Darker than the faces" is **CONTRADICTED** (2–23 luma brighter on average) |
| 2 | The V's fill turns into a pale grey, see-through wash at f121–124 before only the rim is left (both) | Interior mean luma 255 → 237 → 178 → 121 over f120–126. This is the near-white-at-a-fraction lesson again, about 3 frames long | **VERIFIED** |
| 3 | The exit squeezes six events into about 14 frames; the last spark is one faint frame (both) | V4 as designed: exit f337–352, 15 frames, against 60 for the opening (f13–72). Pixels with luma > 60: f13 6 px at 255, f14 18, f15 50; f349 259, f350 63, **f351 2 px at 82**, f352 0 | **VERIFIED**. Whether the events register needs real time |
| 4 | The bars clear in groups before f169, and the single gold bar is alone for one frame (both) | By design, the bulk goes out at f156–163 and the next 35 at f160–167. Only the last 12 go one a frame (V2). Dilated counts: f179 2, **f180 1**, then the cut at f181. In v03 one bar was alone from f178 | **VERIFIED**: the lone bar is shorter than in v03 |
| 5 | The hairline snaps into the V in about 2 frames, and the lower cut starts 1 frame later (both) | Unchanged from v03 by your decision pending (D-20): TEAR-MAXSTEP 0.426 (bright px 182 → 493 → 712 over f25–27). The lower hairline starts at f26, HIT 2 at f32 | **VERIFIED** (by design; D-20) |
| 6 | Pink halo on the hairline at f19 (both) | v03 measured hue 4° at f19 against 51–57° at f23–25, saturation 0.05–0.17. Unchanged | VERIFIED as small; cause unknown |
| 7 | The near "red" bars read salmon/pink in the brightest frames (both) | Red-hued lit pixels f146–150: median saturation 0.73–0.77 at value 255 (clipped). The faces: 0.83 (f80), 0.80 (f300). INFERRED cause, not tested: overlapping additive bars sum to full value | **Partly VERIFIED** (less saturated, clipped) |
| 8 | The opening mark is darker and duller than the lock-up mark, another colourway (critic 1) | Fixed points at f90 and f300: red H359 S0.85 V185 against H359 S0.82 V231; orange H25 S0.76 V205 against H25 S0.75 V254. Same hue and saturation, about 20 % darker: shot A's face level is 0.8 | **Partly VERIFIED**: darker, not a different colour |
| 9 | The pull-back is not visible: the Bridge grows until about f192–194 (critic 2), touching the top edge to about f200 (both) | Lit pixels: 4466 (f184), 7491 (f190), then falling. Top-row lit pixels 24–42 to f196, 0 from f199 (v03: 0 from f202). Camera B is at 0.114 by f193 | **VERIFIED**: V5 helps by about 3 frames, but the widening still hides the pull-back |
| 10 | The cut's edge phase lasts 1 frame, then a large bloom (critic 2) | Upper V median luma 48 (f248), 193 (f249), 255 (f250) | **VERIFIED** (by design: V3 put rim and fill 1–2 frames apart) |
| 11 | The glint starts as a soft white blob above the mark, on black (both) | Pixels changed by > 20 above the block's top edge: 146–757 per frame over f290–299, most of the glint's change. VL, its start, is on the block's top edge | **VERIFIED** |
| 12 | The lower-cut glint is dim or slow (both) | Not measured separately. The lower path is shorter but runs 18 f against 24 | Not tested; real time |
| 13 | The pan-speed spikes are shape change, not camera (both); CAM-EASE-ENDS-START may conflict with the intent (critic 1) | Same reading as §2 (INFERRED). Camera B leaves the cut moving by V5's design | Agrees with §2 |
| 14 | The first act holds near-static f73–108 (both) | Unchanged (D-23) | VERIFIED; your decision |
| 15 | MICAF smaller than STUDIOS (both) | The type is traced from the received logo | Not a v04 issue |
| 16 | The onion plate shows a black rectangle over the mark (both) | Both critics already treat it as an artefact of the onion tool | Not a film issue |

## 5. Proposals for v05 (only if you ask for them)
All are blocking changes at 320×180. Each comes with the check that would prove it.
- **V8. A window, not a shredding surface (both critics' main problem; VERIFIED by the diagnostic).** The options, my
  recommendation first:
  - **V8-a (recommended): the faces stay whole and lit until the camera is through the cut.** The window is then the
    only striped area, which is what the diagnostic shows. The surface does not shred before the crossing. If the
    shred is wanted at all, it could stay only on the block's outer edges as they leave the frame (f142–146).
  - **V8-b: keep the shred but make it read differently from the window.** The strands would darken and drift outward,
    while the window looks onto the brightest gold layer. Riskier: both are still streaks.
  - **New check PLAN-WINDOW-TEXTURE:** f128–144, the luma spread inside the cut ≥ 2 × that on the faces. v04
    measures 0.82–1.29; the solid-faces diagnostic 2.15–2.41.
  - Also: clear the cut's interior in 2 frames, or from the rim inward, so it does not pass through the pale grey
    wash (f122–124).
- **V9. An exit that can be read.** Both critics: six events in 15 frames. The hold (2.22 s) is at its minimum, so
  the time has to come from elsewhere:
  - type built about 8 frames faster, so the lock-up completes about f276 and the exit can start about f329; or
  - a longer runtime (decision D-25).
  - The last spark should get 3 frames at full strength after the hairline is gone, mirroring f13–15.
  - Check: last spark ≥ 6 px at luma ≥ 200 for ≥ 2 frames; each exit event ≥ 4 frames.
- **V10. Hold the single gold bar.** Start the last 12 bars 3 frames earlier, so the last one goes out by about
  f176.5 and the gold bar is alone for f177–180, as in v03 plus a frame.
  - Check: ≥ 4 frames with exactly one bar (dilated count) before the cut.
- **V11. The glint starts on the face.** Begin it about 15 % of the way along VL → VA, or fade it in over 6 frames,
  so its glare does not sit on black above the block.
  - Check: changed pixels above the block's top edge ≤ 30 in every glint frame.
- **V12. A red near layer that stays red.** Lower the near bucket's strength or deepen its red.
  - Check: median saturation of the red bars f146–150 ≥ 0.8.
- **The QC changes I would make (D-16):**
  - PLAN-BAR-ONEBYONE: count after a 1 px dilation.
  - PLAN-FACE-SAT: leave the white cut out of the mask.
  - media_beatwindows: allow the hairline phase (f345–351).
  - camera_qc: no ease-start check for a move that starts on a cut.

**Not proposed: strobing in the bar field and whether the push feels right.** They need normal-speed viewing and
motion blur, which is the motion stage's job.

## 6. Decisions for you
- **D-24 (new, the window).** V8-a (no shred before the crossing), V8-b (keep the shred, separate it from the
  window), or keep v04? The shred is the reference's "strokes shred into streaks". The window is what "Light in the
  cut" is named after; both critics say the window is lost, and the diagnostic shows it reads with the faces whole.
- **D-25 (new, the exit).** The exit has 15 frames. Take the time from a faster type build, or allow a longer
  runtime, or keep it?
- **D-26 (v04).** Revise with which of V8–V12, or stop at v04? Nothing is approved; a "go" here is a go-ahead to
  revise, not an approval.
- **D-16 (QC exemptions), now five items:**
  - VID-PAN-SPEED warns at 48.85 %W/s and VID-PAN-KICK at f186 (shape change, INFERRED);
  - the media windows read the hairline phase as black;
  - PLAN-ENTRY-STEP fails at +8.56, a rise;
  - camera B's ease-start check on a move that starts on a cut;
  - the two check corrections in §5.
- **Unchanged in v04, still yours:**
  - D-17: the cut on the last bar.
  - D-20: the tear over f25–28. Both critics flag it again.
  - D-22: the end spark lands 0.3 px from T1 in the lock-up framing. MEASURED centroids: f13 (141.4, 101.8), f351
    (141.5, 87.9), so the same x and 13.9 px higher. v03's 17 px was measured on its f357 dot.
  - D-23: the first act's near-still hold.
- **Still open:** D-1 (vector logo and fonts), D-4, D-5, D-6, D-8 (bevels), D-11.
- **No paid generation is authorised;** nothing used any.

## 7. Lessons added (`lessons/entries/`)
All four are verified by a test in this round:
- "A cut reads as a window only if what shows through it differs from the surface around it" (both critics' main
  problem, and the solid-faces diagnostic).
- "Counting connected components at a luma threshold miscounts fading streaks: they break into 1 px specks" (the
  ONEBYONE fail).
- "A colour check over a mark's whole mask must leave out the parts that are white by design" (the FACE-SAT fail).
- "Narrowing the streaks of a light field without adding more of them empties the field" (the 600-bar fix).
