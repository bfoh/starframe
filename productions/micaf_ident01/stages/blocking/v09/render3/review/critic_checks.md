# v09 render 3: the critics' claims checked against measurement (2 Dec 2026)

Both critics read only `CRITIC_BRIEF.md` and its strips. Their notes are evidence, not approval, and are recorded with
`gate.py record-critic`. Both critics' sessions could only read files, so the main session saved each report to
`critic_1.md` and `critic_2.md` word for word.

Verdicts:
- **CONFIRMED**: the measurement agrees.
- **PARTLY**: the measurement agrees with part of the claim.
- **REFUTED**: the measurement disagrees.
- **UNCHANGED**: the frames match v08, outside v09's scope.

| # | Claim (critic) | Verdict | Measured (script) |
|---|---|---|---|
| 1 | The faces dissolve in about 6 frames (0.25 s), not "about half a second", f133–139 (both) | **CONFIRMED** | `diag/faces_only` (the strands dark): the faces' median luma goes 88 → 83 → 71 → 53 → 33 → 15 → 4 over f135–141, so 95 % → 5 % takes about 5 frames. They clear (f131–143) and dim (f135–144) at once, and the product of two eases falls fast in the middle. V28's fade, built in v08. |
| 2 | The fan grows as a dome or half-disc, not as rays; the sides reach the frame's edges only at f121–124 (both) | **CONFIRMED** in part | `diag/tip_front.py` (per 15° of angle, from the first light to the tip at 0.97 of the way from the outline to the frame's edge): straight down 1–3 frames, at the sides 5–7 frames. The critics' guess, one shared radius, is **REFUTED**: every tip sits at the same multiple of its own outline's distance (reach G 3). The frame's edge is about 2× that distance below the M but about 3× at the sides, so the side tips lag and form a front. |
| 3 | The meeting point sits low (80–85 % of the height) f139–144, rises to the centre at f148–152, then falls (both) | **REFUTED** for the point; the light does rise | The true vanishing point, from the camera track, holds at y 71.1 (0.39 H) through f143, then only descends: 73.7 (f146), 77.8 (f148), 83.5 (f150), 90.0 (f152). The image estimate agrees within 3 px from f139. What rises is the light (`render3` frames): its centroid sits at 0.58–0.61 H while the top 40 rows are only 9 % lit (f136–146). At f148 the turn fills the top (33–40 % lit), and the centroid rises 4 px (105.6 → 101.4) before it falls. The turn is unchanged from v08. |
| 4 | The motion nearly holds f140–146, then kicks (c1); c2 cannot tell | **PARTLY** | Change per frame, f140–146: 11.7, 10.3, 8.4, 7.5, 9.8, 17.6, 24.2. v08 over the same frames: 12.4, 11.5, 10.7, 9.6, 10.7, 16.7, 22.5. The picture never holds; f142–143 sit 2.1–2.3 below v08. The rise from f145 is the turn, as in v08. |
| 5 | No pulses visible along the strands (c1) | Not readable at strip size | The pulses' effect on change per frame, f141–143: 10.3, 8.4, 7.5 in render 3, against render 2's 7.3, 5.3, 4.6 without the boost. |
| 6 | The red side leads by 2–3 frames (c1); the sides finish 1–2 frames apart, "fine" (c2) | **CONFIRMED** | `diag/burst_timing.py`: the left reaches 10 % at f113 and the right at f116; both reach 90 % at f125. By design: the sweep starts at the lower-left gold strand. |
| 7 | The gold strand has no taper toward the camera (c1) | By design | V35 (d): one line weight, 1.2–1.7 px on screen. Whether it reads as running toward the camera needs normal speed. |
| 8 | The wall does not narrow to the gold strand; the cut lands with about 3 strands at f193; the gold strand cannot be followed f166–192 (both: the most important problem) | **UNCHANGED** | f151–195 differ from v08 by a mean of at most 7 code values a frame, and f196 onward match v08 within 1. The cut is at f198/199 (`cutlist.json` starts shot B at f199; corrected at render 4, this note first said f199/200); f193 is not a cut. This is the gather, which V32 covers (your answer: "Not now"). |
| 9 | The opening (f19 tint, f25–27 snap), the hidden push (f73–108), the bloom (f97–102), the beams as dashes and ragged pieces (f210–240), the pull-back, the glint, the outro's overlap, the bookend spark, legibility, the roll | **UNCHANGED** | f1–104 and f196–360 match v08 within 1 code value. |

**Acted on in render 4** (proved in `diag/h1`, `diag/h2` and `diag/h2_faces`, every frame f104–150; the other checks on
the proof spliced into render 3, `diag/h2x`):
- **1, the faces' fade.** The faces' visible level now follows one smoothstep over f129–145. They turn see-through
  only, with the level held at 0.8. The opacity for each display level comes from a table measured on the
  faces-only proof `h1_faces`: a plain ^2.2 gave 9 frames, because the faces' red sits near clipping.
  - **Proof `h2_faces`:** median luma 91 → 85 → 83 → 77 → 69 → 62 → 53 → 45 → 38 → 29 → 21 → 14 → 9 → 4 over f130–143.
    That is 95 % → 5 % over f131–143 (12 frames, 0.5 s), at most 9 levels a frame.
  - The lines inside the outline and the rims follow the same visible level.
  - **PLAN-FACE-OUT:** 0.125 → 0.048 (limit 0.04).
- **2, the dome.** Each ray gets its own reach, so its tip passes the frame's edge 3 frames after its birth whatever its
  angle.
  - **Proof `h2`:** every 15° sector reaches the edge 1–3 frames after its first light, and G runs 2.7–6.8. The gold
    strand is lit 0.37, 0.74, then 1.00 of the way.
  - **All five burst checks still pass:** OVERFACE 0, CONT 1.0, HUE-ORDER 2.4, RISE 0.099, RIM-OUT 3.
  - **Other checks:** FLOW 8.9 and VP-MONO 3.0.

**Left as they are, for the Director:** 3 (the turn), 6 (the sweep's start), 8 (V32) and 9.
