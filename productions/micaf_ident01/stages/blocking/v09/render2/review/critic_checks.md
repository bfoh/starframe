# v09 render 2: the critics' claims checked against measurement (2 Dec 2026)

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
| 1 | The burst stalls f139–144 (c1) / f141–147 (c2), then lurches at f145 / f148 (both: the most important problem) | **PARTLY** | Mean change per frame, f139–144: 10.5, 9.2, 7.8, 5.8, 5.0, 8.3. v08 over the same frames: 13.7, 13.4, 12.6, 11.7, 10.6, 11.8. The dip at f141–143 is new in v09: v08's white rims crossed the frame there, and lines that run along the camera's travel barely change on screen. The rise from f145 (17.5 → 44) is the turn, as in v08 (18.6 → 44.9; camera A is unchanged). The picture never stops (smallest 5.0). |
| 2 | The meeting point sits at the bottom centre (~0.95 H), rises, then falls (both) | **REFUTED** | The true vanishing point, from the camera track (`blocking_log.json` `vp_px`), holds at (158.7, 71.1), which is 0.40 H, through f143. It then only descends: 71.4, 72.3, 73.7, 75.6, 77.8, 80.5 and 83.5 over f144–150. The least-squares estimate stays within 3 px of it (PLAN-VP-MONO; `BLOCKING_V09_REPORT.md` §4). |
| 3 | Every strand appears at full length in one frame (both) | **CONFIRMED** | `diag/burst_timing.py`: the gold strand is lit 0.88 of the way from the outline to the frame's edge on its first frame (f105), and 1.00 on f106. |
| 4 | The left (red) side opens 5–6 frames before the right (orange); the sides do not finish together (both) | **PARTLY** | Lit px outside the M as a share of f128's: the left reaches 10 % at f112 and the right at f115; 50 % at f117 and f120. Both reach 90 % at f124–125, so they finish together. The left leads by 3 frames, because the sweep starts at the gold strand, which sits lower left. |
| 5 | Streaks cross the faces while they are still solid, f129–132 (c1) | **CONFIRMED** | `diag/face_region.py`: lines cover 8 % of the face at f128, then 29 % (f131) and 55 % (f132), while the faces are at 98–100 % of their level. |
| 6 | The faces fade like flat cards with hard edges, f133–138 (c1) | OBSERVED by me too | This is V28's fade, unchanged from v08 (D-35). |
| 7 | A black ragged patch in the V window, f134–136 (c1) | UNCHANGED | It is the same in v08 (`render1/crossing_v08_v09_render1.png`): V28's crossing. |
| 8 | The left side turns coral or pink after f139 (c1) | **CONFIRMED** | Median RGB on the left: (218, 30, 34) at f128, then (255, 53, 58) at f144, with 81 % clipped. The burst's exposure hands back to v08's level, and v08's strands were clipped like this throughout (255, 49–59, 71–83 % clipped at f124–148). |
| 9 | The wall goes out everywhere; the last strand is not gold; the count goes 1 → 3 → 1 "across the cut" at f193 (both) | **UNCHANGED** | f185–195 differ from v08 by a mean of ≤ 1.06 code values; f196 onward are identical. The cut is at f198/199 (corrected at render 4: `cutlist.json` starts shot B at f199; this note first said f199/200); f193 is not a cut. This is the gather, which V32 covers (your answer: "Not now"). |
| 10 | The opening, the push before f104, the beams, the glint, the hold and the exit | **UNCHANGED** | f1–104 and f196–360 match v08 within 1 code value. |

**Acted on in render 3 (proved in `diag/g1` and `diag/g2`, every frame f104–150):**
- **3, the growth.** The burst gets its own growth (16 f) and reach (G 3). The gold strand is now lit 0.32, 0.66, then
  0.99 of the way to the frame's edge over f105–107.
- **5, the streaks.** The part of a ray inside the outline shows only as the faces clear. Lines cover 8–10 % of the
  face through f133.
- **1, the dip.** The pulses rise to 0.6 over f138–150. Change per frame at f141–143 is now 10.8, 9.1 and 8.2. Mean
  luma steps stay ≤ 4.8 and the flash proxy shows at most 1 transition a second.

**Left as they are, for the Director:** 4 (a property of the sweep from the gold strand), 6 and 7 (V28, D-35), 8 (the
exposure hand-back, D-37) and 9 (V32).
