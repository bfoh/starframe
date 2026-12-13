# v11 render 2: critic 9's claims, measured

**Source.** Critic 9: `critic_3.md`, saved verbatim and recorded with `gate.py record-critic` (not a gate). Render 1's
critics and their checks are in `../render1/review/`.

**Scripts.**
- `../diag/check_ramp.py` → `check_ramp_r2.txt`
- `../diag/check_deltaE.py` → `check_deltaE.txt`
- `../diag/check_strand_level.py`
- `../diag/check_v11_r2.txt`
- `../diag/check_critics.txt` and `check_critics2.txt`, made on render 1. Its geometry and shot B are identical to
  render 2's.

**Labels.** MEASURED: read from the pixels or the track. INFERRED: a reading, not tested.

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | The wall's right half, from the gold strand to the edge, is one flat orange; all the gradient sits in the left half. (ranked 1st) | **Not in the hue (MEASURED); a smaller per-strand step on the right, masked by level jitter, is a plausible reason it reads flat (INFERRED)** | See (a). |
| 2 | f237–238: one extra strand on the right of the gold strand; the sides finish a frame apart. | **REFUTED (MEASURED)** | f234 5/5, f235 4/4, f236 3/3, f237 2/2, f238 1/1 (lit px 544 / 553), f239 0/0. |
| 3 | The turn's speed varies; the return is front-loaded and still 6–9° short at f223. | **REFUTED (MEASURED)** | See (b). |
| 4 | The gold strand slides about 20 px (6 % of the width) during the turn back. | **Smaller: 6 px, smooth (MEASURED)** | x on row 90: 174.5 (f144) → 176.5 (f161) → 174.5 (f174) → 176.5 (f206) → 180.5 (f223); at most 1 px a frame. The roll's pivot is on the gold strand but not on row 90, and the push scales about the aim (D-44). |
| 5 | No rest on the slant before the gather. | **CONFIRMED, by design** | The roll lands at f226; the gather starts at f222. Lesson: a delay between beats reads as a stall. |
| 6 | The clear-out takes about 11 frames (f228–239). | **CONFIRMED (MEASURED)** | The gather runs f222–242, front-loaded. The corners show black from f228. The last strands go at f238. |
| 7 | No brightening of the lone gold strand. | **REFUTED (MEASURED)** | Peak luma 232 (f236) → 253 (f246); px above 200 337 → 596. Render 2 matches render 1 there to the code value. |
| 8 | The f248 keystone pops from one end, with a tail; the beams read as confetti; the left piece lands ragged; grey V at f297; glint spill; letters and faces overlap at the exit. | **Unchanged frames (render 5's shot B)** | D-17, the beam build, PLAN-GLINT-SPILL, D-25. Every v11 critic names the f248 widening. |
| 9 | f103–106 round clearing; f109–112 red sticks; f121–132 the right face stripes first. | **Unchanged frames (f1–141 identical to render 5's), by design** | D-45 (answered "Keep the round iris"); the rims tint f107–110; the order is by distance from the gold strand (v10 `critic_checks.md`, claim 5). |

**(a) Claim 1, the colour.**
- Mean OKLCH hue of the strands in each tenth of the frame's width:
  - f188: 27.8, 30.3, 32.9, 35.5, 38.1, 40.7, 43.3, 46.0, 48.3, 50.8°;
  - f223: 28.1, 30.7, 33.5, 35.3, 37.9, 40.4, 43.1, 46.0, 48.5, 51.3°.
- So hue rises 2.5–2.7° in every tenth, right half included (40.7 → 50.8° at f188).
- The full perceived difference (OKLab ΔE, lightness and chroma included), cumulated strand to strand, reaches 52 % of
  the total by mid-frame and 48 % in the right half (f188, f223).
- **Why it can still read flat (INFERRED).**
  - The rendered strands sit at 0.86–0.93 of their ramp colour, evenly across the frame (left half 0.90, right half
    0.90).
  - That ±4 % strand-to-strand variation comes from each upright strand's sub-pixel phase at 320 px.
  - In the right quarter neighbouring strands differ by only about 3 % in green, so the variation can mask the step:
    x 246–308 render as [232,116,52], [229,119,53], [217,116,51], [224,124,55].
  - At strip size (half width) this is harder still. Whether it reads flat at normal size is for your eye.
- **Options** (sheet `../sheets/wall_colour_options_A_B_C.png`; decision D-46 in the report):
  - A, render 1: stops by HSV hue.
  - B, render 2: stops by OKLCH hue.
  - C, three stills only: stops by equal OKLab ΔE. C puts the lightness rise from #C31A21 to #E62226 over the left
    28 % and gives the oranges more width.

**(b) Claim 3, the turn's pace.**
- Measured turn rate (°/s): 12.2 (f156), 29.3 (f160), 31.6–31.7 (f164–176), 12.6 (f184), 0 (f188). Back:
  −22.2 (f196), −31.6 to −31.7 (f200–212), −22.3 (f220), −4.0 (f224).
- Angle: 79.07° at f202, 58.20° at f218, 55.32° at f222, 54.96° at f226. In `check_critics.txt` f223 reads 55.09°, not
  60–63°.
- Both legs are the same shape, mirrored.
