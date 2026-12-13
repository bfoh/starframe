# v10 render 5: the two critics' claims, measured

Critic reports, saved verbatim: `critic_1.md` (critic 5) and `critic_2.md` (critic 6). Both were recorded with
`gate.py record-critic`, which is not a gate.

Scripts:
- `../diag/check_c3.py`: the gold line's position and angle in every frame.
- `../diag/check_c5.py`: beat timing against render 4.
- `../diag/check_c6.py`: the gold band's width, the narrowing of each face band, the gather by lit area per side, and
  the hue across the wall.
- `../qc/plan_qc.md`: the plan checks.

Labels: **MEASURED** (read from the pixels), **VERIFIED** (a test reproduced the cause), **INFERRED** (a reading, not
tested).

## In the frames v10 changes (f104–198)
| # | Claim | Who | Verdict | Evidence |
|---|---|---|---|---|
| 1 | The strands' slant changes (the line looks steeper at f164 than at f132 and f197). | both, unsure | **REFUTED (MEASURED)** | The gold line's angle reads 54.96°–54.99° on every frame f116–198. The median strand angle reads 54.956°–54.964° over f142–172 (PLAN-COMB-ANGLE 0.011). |
| 2 | The cut's white clears as a round hole, not along the cut's shape. | both | **CONFIRMED; by design, and it starts in your frames** | See (a) below. |
| 3 | The gold line is drawn on top; no band of face thins into it. | both | **PARTLY CONFIRMED (MEASURED)** | See (b) below. |
| 4 | The faces become strands through a slat mask: the same width from the first frame, ends clipped by the outline. | critic 5 | **PARTLY CONFIRMED (MEASURED)** | See (c) below. |
| 5 | The order reads as right face first, then left (a sideways wipe). | both | **CONFIRMED as OBSERVED; the order is by distance, as designed (MEASURED)** | See (d) below. |
| 6 | The two states to read last only 5–6 frames each: the gold line alone (f115–120) and the striped M (f131–136). | both | **CONFIRMED (MEASURED)** | See (e) below. |
| 7 | The wall forms at the fastest rate in shot A. | critic 5 | **CONFIRMED (MEASURED)** | Whole-frame change peaks at 9.59, at f152. The only larger change in the film is f200 (shot B). |
| 8 | The wall is two tones, with a hard split at the gold line. | both | **PARTLY CONFIRMED (MEASURED)** | See (f) below. |
| 9 | The gather is not both sides alike: the left opens first, and one red strand is left at f191. | both | **Lit area in step; the f191 strand CONFIRMED (MEASURED)** | See (g) below. |
| 10 | No brightening of the lone strand over f192–198. | both | **NOT CONFIRMED (MEASURED); subtle by design** | Within 6 px of the line, f188 → f198: peak luma 230.5 → 252.7, px above 200 338 → 596. The frame's mean stays near 0.01 because the line is thin. |
| 11 | No sideways slide. | both | Consistent with the measurement | There is no sideways camera move. The gold line drifts 13.8 px over f110–198, which is the push's scale about the aim pixel (VERIFIED; D-44). |
| 12 | Frame change stays non-zero on the "still" wall (crawl risk). | both | **INFERRED cause** | The push keeps enlarging the wall, so the outer strands move up to about 1.5 px a frame. Whether it crawls is for normal speed. |

**(a) Claim 2, the round clearing.**
- The iris clears from the cut's centroid outward, so the cleared area is round until it reaches the V's sides
  (f104–106).
- It begins in f102–103, which are v09's frames and the frame you attached: 503 → 440 white px in the cut, and a dark
  spot at f103.
- Making the clearing follow the cut's shape would change f102–103, so this is new decision D-45.

**(b) Claim 3, the gold band.**
- The pale band around the gold line, inside the face, has a median width of 6.0 px at f108, then 4.6, 3.8, 3.2 and
  2.4, reaching 1.8 px at f113.
- So it does narrow over 5 frames, but it starts only one strand-spacing wide (6.5 px). At strip size (half width)
  that is 3 px, which reads as a line.

**(c) Claim 4, the slat mask.**
- One band 20–27 px left of the gold line: its lit share goes 0.92 (f120), 0.73 (f122), 0.28 (f124).
- The same distance on the right: 1.00 (f122), 0.68 (f124), 0.45 (f126).
- Each band does narrow over about 4 frames, through intermediate widths that are visible at 320 px. At strip size the
  intermediate frames are lost.
- The ends are cut by the M's outline until the unfold, by design.

**(d) Claim 5, the order.**
- The first frame each part of the face goes dark rises with distance from the gold line on both sides: f120 → f135
  on the left and f122 → f131 on the right.
- The gold line crosses the mark right of centre, and the red face sits beyond the V and slash gap. So the red face is
  farther from the line and goes later.

**(e) Claim 6, the two short states.**
- Lit px outside the outline hold at 1591–1819 over f120–134, while the M stripes (the gold line alone, then the M
  striping).
- The face's dark share reaches 0.60 at f132.
- The strands pass the outline from f135–136.

**(f) Claim 8, the wall's colour.** Hue of each strand along the middle row at f164, by distance from the gold line:
- −138 to −59 px: −1.3° to −1.5° (one crimson, R 190–215, G 26–31);
- −49 to −10 px: 2.4° to 10.6° (vermilion);
- the gold strand: 36°;
- +10 to +108 px: 15.5° to 25.0°.

So the left 60 % of the left side is one hue, with a gradient only within about 50 px of the gold strand (D-41).

**(g) Claim 9, the gather.**
- Lit px as a share of each side's own f180 total, left / right: 0.81 / 0.83 (f183), 0.60 / 0.60 (f185),
  0.37 / 0.36 (f187), 0.17 / 0.16 (f189), 0.08 / 0.08 (f190).
- At f191 the left keeps 137 px (one strand) and the right 0, for one frame.
- The black corners open at different sizes. Each side empties as a share of its own reach: 199 px left, 165 px right.
  The left's black corner is therefore larger for the same share, about (38/28)² ≈ 1.8× the area at f183 (INFERRED from
  the geometry).

## In frames v10 does not change (f1–103 and shot B, f199–360; ≤ 2 code values from v09)
| Claim | Who | Note |
|---|---|---|
| f199→f200: the strand pops into a wide slab with a tail; the largest change and brightest frames in the film. | both (ranked 1st and 2nd) | MEASURED (render 4 checks): the widening runs over f200–204, with 33 % of it in the first frame. Open decision D-17, the join. |
| f211–240: the beams read as dashes or debris, and the pieces have frayed edges that spill past the outline. | both (critic 6 ranks it 1st) | Unchanged since v09. Raised by four of the six v10 critics. |
| f203–232 pan jitter; f247 pan kick; f249 grey V for one frame. | both | Unchanged frames; VID-PAN-KICK at f203 as v09. |
| f19 pink hairline frame; f25→f26/27 the hairline snaps to the V; f46–48 a detached red bar. | both | Unchanged frames (D-20 covers the tear speed). |
| f73–100: the push does not read as accelerating. | both | Unchanged frames (D-23). |
| f285–295: the glint's haze above the mark. | both | PLAN-GLINT-SPILL fails (195 px), as since v0x. |
| f331–352: the exit is fast and does not mirror the entry; fragments at f336–337. | both | Unchanged frames (D-25). |
| The end spark's position against the opening spark. | critic 5 | Unchanged frames (D-22, D-32). |

## What this changes
No further render. None of the claims about f104–198 is a defect I can fix inside v10's scope without your
direction:
- The round clearing starts in your f102–103 (D-45, new).
- The wall's colour is D-41.
- The length of the two short states trades against the wall's hold (the pace decision).
- The f191 strand is one frame; it can be removed with the gather's per-side reach if you want it (a few frames of
  shot A).
- The strongest remaining findings, the f200 widening and the beam build, are in shot B, which v10 keeps as v09 (D-17
  and the unchanged list).
