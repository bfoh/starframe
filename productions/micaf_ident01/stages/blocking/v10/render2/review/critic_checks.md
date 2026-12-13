# v10: the two critics' claims, checked against measurement

Both critics read only `CRITIC_BRIEF.md` and its strips, at about 160×90 per frame, of **render 2** (now in
`render2/`). Their reports are saved verbatim in `critic_1.md` and `critic_2.md` and recorded with
`gate.py record-critic`. They are evidence, not approval.

Verdicts:
- **CONFIRMED**: a measurement shows it.
- **PARTLY**: part of it is measured, part is not.
- **REFUTED**: a measurement contradicts it.
- **NOT MEASURED**: it needs viewing at normal speed.

All measurements were taken on render 2's 320×180 frames, with the scripts in the scratchpad copied to `diag/`
(`check_c1.py`, `check_c2.py`, `pace.py`).

## The transformation f100–135 (both critics' first problem)
| Claim | Verdict | Measurement |
|---|---|---|
| The cut's white and its glow go in about 2 frames at f102–104, a blink or switch-off | **CONFIRMED** (unchanged from v09) | Mean luma of the halo above the mark: 85.1 (f102), 86.6 (f103), 62.3 (f104), 39.0 (f105), 36.3 (f106). v09 has the same values within 1 (61.4 at f104). The cut's interior clears as an iris over f101–107 (`IRIS_A`), and its glow leaves as the iris reaches the top edge. |
| The edges sharpen at f103→f104 | **PARTLY** | Most of the change is the glow leaving (above). The render-setting switch at f104 (64 samples, no denoiser) adds 802 px changed by more than 10 code values (`diag/p6` vs `diag/p4`). |
| The rims vanish in about one frame (f108→f109) | **PARTLY** | Near-white px in the mark: 438 (f107), 32 (f108), 0 (f109). The rims' tinted light, 215–237 px at f107–109, drops to 77 at f110. So the white goes in 1 frame and the colour in about 2: a quick fade, not a cut. |
| The line's angle changes at f110–111 | **REFUTED** | The gold px's principal axis reads 54.96–54.97° on every frame f109–116, and the line meets the top row at x 229–231.5. |
| No separate gold line before f107; edge to edge by f110 | **CONFIRMED** | Gold px (R ≥ 230, G ≥ 175, saturation ≥ 0.3) number 24 at f107, then 514, 271 and 373 at f108–110. The line meets the bottom and top rows from f110. |
| Stop–start rhythm: change, hold, change, hold, surge | **CONFIRMED** | Mean change a frame inside the mark's box: 8.7 (f104), 5.2, 2.0, 2.6 (f105–107), 4.7–5.6 (f108–109), 3.4 (f110), 5.6–8.7 (f111–116), 5.0, 4.5 (f117–118), then 7.7–10.2 (f119–125). Over the whole frame it rises from 1.2 (f118) to 14.2 (f133). |
| The striped M is much darker than the solid M | **CONFIRMED** | Mean luma in the mark's box: 55.3 (f103) → 20.4 (f117). Strands 1.5 px wide at a 6.5 px spacing cover about a quarter of the face. |
| The slashes do not read as gaps | NOT MEASURED | At 320×180 the slashes are 2–4 px wide. |
| A stub of the M's outline at f121 | **CONFIRMED**, by design | The outermost corner band is the last to narrow (it is farthest from the gold strand). Render 3 starts the unfold earlier. |
| The wall changes the most of any part of the film (peak about f135) | **CONFIRMED** | 14.2 at f133 (v09's turn reached 58.2). The wall expands from the push's focus at 0.77 % a frame at f130, falling to 0.30 % at f172 (the strand spacing, from PLAN-COMB-EVEN). The outermost strands move up to about 1.5 px a frame across their length. Whether that reads as crawl or shimmer needs normal speed. |

## The wall, the gather and the line (f130–199)
| Claim | Verdict | Measurement |
|---|---|---|
| Even, parallel, one slant | **CONFIRMED** | PLAN-COMB-ANGLE 0.007° from 54.97°; PLAN-COMB-EVEN coefficient of variation 0.034; PLAN-COMB-ONLINE 1.0. |
| Two tones, no vermilion middle | **PARTLY** | The hue along a line across the wall at f150 rises without a step: 358.7° (far left), 2.0° (−64 px), 9.8° (−9 px), gold 39.5° at 0, 13.6° (+9 px), 20.3° (+55 px), 25.0° (+138 px). But the left half sits at 359–2° (the crimson deepening) and vermilion (5–15°) lies only within about 45 px of the gold strand. The left strands are also darker (R about 200, G 30–60) than the right (R about 220, G 100–120). |
| The pulses are not visible | NOT MEASURED in the strips | They only dim a strand, from 1 to 0.65 (`COMB_PULSE_A`). This needs normal speed. |
| The gold line drifts right about 10 px | **CONFIRMED** (13.8 px, smooth) | Where it meets the bottom row: 105.1 (f110), 109.4 (f132), 113.1 (f150), 116.8 (f176), 118.9 (f198); at most 0.25 px a frame and slowing. It is the push's perspective: the camera moves toward the notch's centroid, not toward the gold strand. |
| The surviving line may be a different strand | **REFUTED** | PLAN-GOLD-TRACE: 100 % of gold px lie on the planned gold strand on every frame checked f110–198. The line's position changes by at most 0.3 px a frame f184–199. |
| The gather empties the upper left first and is lopsided | **CONFIRMED** on screen; symmetric by distance | The farthest lit px from the gold strand: left 147.1 / right 148.0 px (f182), 105.7 / 106.6 (f184), 64.7 / 65.0 (f186). But the frame reaches 199 px on the left and 165 px on the right, so the left side's emptied band is wider: at f182, 52 px against 17. Render 3 scales each side to its own reach. |
| PLAN-GATHER-ORDER's detail labelled the sides | **my error** | Its "left" was the screen's right. It is corrected in `plan_qc.py`. |
| The line does not brighten into the cut | **REFUTED** (subtle at strip scale) | Within 6 px of the line, f188 → f198: peak luma 230.5 → 252.7, px above 200 338 → 596, mean luma 54.5 → 86.2. |
| f198 → f199 invisible | **CONFIRMED** | PLAN-CUT-MATCH 0.12 (offset 17.36 → 17.33 px, angle 54.95° → 54.83°); PLAN-CUT-LOOK 7. |

## Outside v10's change (f1–103 and shot B, unchanged)
These frames match v09 within 2 code values (f103: 4, on 3 px). The critics' points about them were raised on earlier
versions too:
- the push before f103 reading as a hold;
- the hairline's pink frame at f19 and its snap to the V at f25–27;
- the jump from the hairline to the band at f199→f200;
- the pull-back's start (camera B's CAM-EASE-ENDS-START);
- the beams' dashes and ragged edges;
- the grey V at f249;
- the glint's spill (PLAN-GLINT-SPILL);
- the 9-frame exit;
- the spark's position.

The open decisions D-17, D-20, D-22, D-23, D-25, D-27, D-28, D-32 and D-33 hold them. None was changed without your
words.
