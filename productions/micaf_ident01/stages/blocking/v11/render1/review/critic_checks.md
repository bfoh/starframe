# v11: the two critics' claims, measured

**What the critics read.** Both critics read render 1 (`render1/`).
- Critic 7: `critic_1.md`. Critic 8: `critic_2.md`. Both saved verbatim and recorded with `gate.py record-critic`, which
  is not a gate.
- Render 2 changes only the wall's colour placement and the end of the gather (§ "What this changed").

**Scripts.**
- `../../diag/check_critics.py` → `check_critics.txt`: spacing, the gold strand f228–248, colour in OKLCH.
- `../../diag/check_critics2.py` → `check_critics2.txt`: texture, gold position, strands per side.
- `../../diag/check_ramp.py` → `check_ramp_proof.txt`, `check_ramp_r2.txt`: the colour ramp, render 1 vs 2.
- `../../diag/check_v11.txt`: angle and turn rate.
- The `.txt` outputs were made on render 1's frames, which were then in `frames/` and are now in `render1/frames/`.

**Labels.** MEASURED: read from the pixels or the track. VERIFIED: a test reproduced the cause. INFERRED: a reading,
not tested.

## In the frames v11 changes (f142–246)
| # | Claim | Who | Verdict | Evidence |
|---|---|---|---|---|
| 1 | The wall does not turn rigidly: spacing tightens ≈ 1.6× upright. | critic 8 (ranked 1st) | **REFUTED (MEASURED)** | See (a). |
| 2 | The wall's colour reads as two tones: the left ≈ 40 % one red, orange on the right. | both | **CONFIRMED in a perceptual hue scale (MEASURED); fixed in render 2** | See (b). |
| 3 | The gather ends on one side: red strands linger left of the gold f236–238; no orange strand right from f235. | critic 7 (ranked 2nd) | **PARTLY CONFIRMED (MEASURED); changed in render 2** | See (c). |
| 4 | f228: the top-left corner opens 1–2 frames before the bottom-right. | critic 8 | **INFERRED, by design** | See (d). |
| 5 | The gold line jumps or changes slant at f240→f241. | both, low confidence | **REFUTED (MEASURED)** | See (e). |
| 6 | No brightening of the lone gold strand before the cut. | critic 8 | **REFUTED (MEASURED)** | See (e). |
| 7 | Texture or sharpness changes at f151/152 and f216/217; the gold is hard to pick out f152–156 and f212–216. | critic 7 | **No step (MEASURED)** | See (f). |
| 8 | The turn reaches full speed within ≈ 3 frames and stops within ≈ 3. | critic 7 (from motion.png) | **REFUTED (MEASURED)** | See (g). |
| 9 | Corners may strobe at peak turn speed (≈ half a spacing per frame). | both | **Below the limit by design; needs your eye at speed** | See (h). |
| 10 | The upright moment may read as a freeze. | critic 7 | **Needs your eye at speed** | See (i). |
| 11 | The gold strand drifts sideways during the turn (167 → 183 px). | critic 8, ±5 px | **Small drift, smooth (MEASURED)** | See (j). |
| 12 | The "drawn in stripes" and "gold line alone" moments are short (4–7 frames). | both | **CONFIRMED; unchanged since render 5** | v10 `critic_checks.md` claim 6. |

**(a) Claim 1, the spacing.**
- Spacing at right angles to the strands, sampled along the frame-centre normal with peaks refined to sub-pixel:
  9.19 px (f150), 9.60 (f158), 9.96 (f166), 10.19 (f174), 10.38 (f186, upright), 10.44 (f194), 10.58 (f210), 10.71
  (f226).
- That matches the planned spacing from camera A's track within 0.02 px on every sampled frame. The spread across a
  frame is sd 0.03–0.38 px.
- It grows smoothly by 16.5 % over f150–226 with the push, rising and never falling, so it does not tighten upright.
- Horizontal crossings do increase upright, from 23–24 strands on the middle row at 55° to 28–29 at 90°. That is
  1/sin 55° = 1.22× plus the push: the geometry of a rigid turn, as critic 7 noted.
- Critic 8 counted 14–15 strands crossing the bottom edge at f149/f223. The pixels give 18 and 24.

**(b) Claim 2, the colour.**
- Render 1 placed the brand stops by HSV hue. In HSV the hue was even: rms 0.26–0.35° off a straight line.
- In OKLCH, a perceptual hue scale, it was not:

  | Render 1, OKLCH | rms off a line | Left third | Middle third | Right third |
  |---|---|---|---|---|
  | f188 | 1.43° | 3.4° | 6.7° | 12.3° |
  | f226 | 1.50° | 3.9° | 6.6° | 11.3° |

  So the left third barely changed hue, as both critics saw.
- Render 2 places the same six stops by OKLCH hue: #EE4A2D 0.42 → 0.23, #F25F30 0.62 → 0.42, #F77635 0.82 → 0.69.

  | Render 2, OKLCH | rms off a line | Left third | Middle third | Right third |
  |---|---|---|---|---|
  | f166 | 0.16° | 7.3° | 8.0° | 7.8° |
  | f188 | 0.17° | 7.7° | 7.9° | 7.4° |
  | f226 | 0.15° | 7.3° | 7.3° | 7.3° |
- The end colours are unchanged: OKLCH 26.9–27.9° at the left edge, 51.4–52.5° at the right.
- PLAN-SPECTRUM-COVER (D-16) is a different measure: hue coverage of the whole spectrum by thin strands. It fails in
  render 5 and in both v11 renders.

**(c) Claim 3, the gather's end.** Strands on each side of the gold strand, rows 45 / 90 / 135 (render 1):
- f230 11/9, f231 9/8, f232 8/6, f233 6/5, f234 5/4, f235 4/3, f236 3/2 (row 45) or 2/2, f237 2/1, f238 1/1, f239 0/0.
- So from f230 the left keeps exactly one strand more than the right for 8 frames, and the last strand on each side
  goes out together at f238.
- "No orange strand to the right from f235" is REFUTED: 3, 2 and 1 remain at f235–237.
- Cause (VERIFIED by the plan values): each side empties as a share of its own reach. The frame reaches 18.6 strands
  left of the gold strand and 15.3 right, so the right's threshold is 0.83 of the left's.
- Render 2 blends the right's share to 1 as G falls from 8 to 4. Both sides then match by count from f234 (5/5) to f238
  (1/1), with the right still losing about one strand a frame. Measured on render 2 in the report.

**(d) Claim 4, f228.**
- The top-left corner is the frame's farthest point from the gold strand (18.6 strands, against 15.3 to the
  bottom-right).
- At f228 three strands have gone on the left and two on the right: in step as shares of reach (PLAN-GATHER-ORDER,
  0.65 strand). The corner pieces on the right are shorter, so less black shows there (INFERRED from the geometry).

**(e) Claims 5–6, the lone gold strand f228–246.**
- On every frame it crosses rows 30 / 90 / 150 at x 223 / 181 / 139, at 54.94–54.96°.
- f247 (shot B) reads 224 / 181 / 139 at 54.85° (PLAN-CUT-MATCH 0.03 px).
- Brightening: peak luma 232.0 (f236) → 248.9 (f239) → 252.7 (f246); px above 200: 337 → 427 → 596.
- The frame's mean stays near its minimum because the strand is thin.

**(f) Claim 7, texture.**
- Mean luma: 25.05 (f151), 25.44 (f152), 25.42 (f153), then down 0.12–0.16 a frame. f216–217: 22.38 → 22.40.
- Lit px change by under 1 % a frame through both windows. The gold strand's px change gradually (420 at f150 →
  344 at f174 → 432 at f223), as a slanted thin line covers more pixels than an upright one.
- No step, so the change the critic saw in the strips is consistent with thumbnail moiré (INFERRED).

**(g) Claim 8, the ease.** Measured turn rate (°/s): 0.4 (f152), 12.4 (f156), 29.3 (f160), 31.6 (f164–176), 29.3
(f180), 12.4 (f184), 0 (f188); mirrored on the way back. So it reaches full speed over about 12 frames (f150–162),
not 3. The frame-change measure saturates on fine stripes, as both critics said.

**(h) Claim 9, strobing.**
- PLAN-ROLL-STROBE, computed from the track: at most 0.367 spacing per frame at the frame's corners (f161), under the
  0.4 limit.
- The first design (0.69, proof `diag/q1`) did read as running backwards.
- Below 0.5 the direction is defined. Whether the corners shimmer at 320 px with no blur is for your eye in
  review.mp4 (and for the motion stage).

**(i) Claim 10, the upright moment.**
- Within 2° of vertical for 13 frames (f182–194). Turn rate below 5°/s over f186–190.
- Camera A creeps at 0.050 m/s throughout, and the pulses keep running.
- Frame change there: 1.39 at f188, against 14.7 mean over the turn. Rest or freeze is for normal speed.

**(j) Claim 11, the gold strand's position.**
- x on row 90: 174.5 (f144), 176.5 (f156–161), 175.5 (f164–168), 174.5 (f172–174), 176.5 (f206–209), 180.5 (f223).
- It moves by at most 1 px between frames.
- The row-90 crossing of a turning line about a pivot off row 90 moves with the angle, and the push scales about the
  aim (D-44, kept).

## In frames v11 does not change (f1–141; shot B = render 5's f199–360, 48 frames later)
| Claim | Who | Note |
|---|---|---|
| f247→f248: the strand becomes a third-width keystone in one frame, brighter ×7–10, with a tail of the line below to f253. | both (critic 7 ranked it 1st, critic 8 2nd) | Render 5's f199–205 (open D-17, the join). Both v10 render 5 critics named it too. |
| f259–272: the beams read as debris; ragged red piece f273–284. | critic 7 | Render 5's f211–236. The beam build is an open item. |
| f297: the V is flat grey for one frame. | both | Render 5's f249. |
| f335–341: the glint spills outside the mark. | both | PLAN-GLINT-SPILL, as since v0x. |
| f379–387: the exit is rushed; letters and faces overlap; faces wipe from the diagonal. | both (critic 8 ranked it 3rd) | Render 5's f331–339 (D-25). |
| f19 magenta tint; f25→26 hairline to V in one frame; f108→109 the rim goes in one step. | both | Unchanged (D-20). |
| f301 pan kick. | critic 8 | VID-PAN-KICK lists g251 and g391 (render 5's f203 and f343). |
