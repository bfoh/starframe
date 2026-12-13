# v09 render 4: the critics' claims checked against measurement (2 Dec 2026)

Both critics read only `CRITIC_BRIEF.md` and its strips. Their notes are evidence, not approval, and are recorded with
`gate.py record-critic`. Both critics' sessions could only read files, so the main session saved each report to
`critic_1.md` and `critic_2.md` word for word.

Verdicts:
- **CONFIRMED**: the measurement agrees.
- **PARTLY**: the measurement agrees with part of the claim.
- **REFUTED**: the measurement disagrees.
- **UNCHANGED**: the frames match v08, outside v09's scope.

**What changed since render 3's critics.** Neither critic now reports a dome, a stall in the crossing, or strands over
solid faces. Both still list the gold strand and the gather first.

| # | Claim (critic) | Verdict | Measured (script) |
|---|---|---|---|
| 1 | Nothing marks one strand as "the gold one" after about f112; two or more yellow strands at f161–166; the last strand cannot be linked back to f105 (c2's most important problem; c1 cannot find it f169–192) | **CONFIRMED**, with two causes inside the burst and the gather after it | **VERIFIED by reading the code:** 10 of the 200 burst strands are "gold accents" in the gold strand's own colour, #FFB35C (`micaf_plan.py` STRAND_ACCENT 0.05 × STRAND_N_RING 200; `blocking_a.py` "gold accents"). v09 did not change this. **MEASURED:** gold-hued px (hue 28–46°, saturation > 0.45, value > 0.6) as a share of lit px. Render 4: 1.1 % (f120), 0.4 % (f132), 3.5 % (f138), 17.8 % (f144), 15.3 % (f150). v08: 6.7, 14.8, 12.5, 16.3 and 15.8 %. So v09 keeps the burst almost free of gold until the exposure hands back to v08's level (f138–144). From then the orange side's clipped strands are gold-hued again, as in v08. From f151 this is the turn and the gather, both unchanged (V32). |
| 2 | The meeting point sits at the bottom edge to f147–148, rises to mid-frame f148–152, then falls and leaves right (both) | **REFUTED** for the point; the light does rise | As at render 3. The true vanishing point (camera track) holds at y 71.1 through f143, then only descends: 73.7 (f146), 77.8 (f148), 83.5 (f150). What rises is the light: until f146 only 7–9 % of the top 40 rows are lit, and at f148 the turn fills them (33–40 %). The turn is unchanged from v08. |
| 3 | The lone strand jumps about 1/8 of the frame's width at f196→197; the slant changes at f199 (c2) | **REFUTED** | A line fitted to the lit px: its foot (x at y 170) moves 122.2 → 123.7 → 125.2 → 124.9 over f196–199, the slow outward drift. The slant holds at 54.9–55.0°. The cut is at **f198/199** (`cutlist.json` starts shot B at f199), and the line moves 0.3 px across it. f196 onward match v08 within 1 code value. |
| 4 | The wall thins everywhere at once; f186→187 drops most strands in one frame; survivors at the edges; f192→193 changes position (both) | **UNCHANGED** | The gather, which V32 covers (your answer: "Not now"). f193 is not a cut. |
| 5 | The faces fade in about 9–10 frames, f133–141 (c1) / over about half a second, f129–142 (c2) | **CONFIRMED** (c2); **PARTLY** (c1) | `diag/h2_faces` (the strands dark): the faces' median luma goes from 95 % to 5 % over f131–143, 12 frames (render 3: about 5 frames). With the strands lit behind them, a face's contrast drops sooner than its own luma. |
| 6 | The faces fade as one see-through panel whose edges stay visible, f133–138 (c2) | **CONFIRMED**, by design | One opacity for every face (`FACE_ALPHA_OF_DISPLAY`), and the rims follow the same visible level. This is D-35. |
| 7 | Red on the left, orange/gold on the right, a hard split at the point, no vermilion zone (c2) | **PARTLY** | Hue along rows y 60, 100 and 140 at f140, f146 and f150, in 20-px columns: the left half reads −2° to 0° (red, with R clipped at 255), the right half 23–44°. Vermilion (1–16°) holds only 1–2 columns (20–40 px) around x 140–180. Each strand takes the colour of the face its ray leaves, and the M's faces are red on the left and orange on the right. Red's clipping (D-37) also pulls its hue to about 0°. |
| 8 | The gold strand is alone for about 5 frames, f105–109 (both) | **CONFIRMED** | The sweep to its neighbours starts at f108 (STRAND_BURST_SWEEP), and the left side reaches 10 % of its fill at f112. Whether 5 frames read as "a moment" needs normal speed. |
| 9 | The upper corners fill in a single frame, f120→121 (c1) | **REFUTED** | The top 30 rows × outer 60 px on each side are unlit (0.00) in every frame f116–124. |
| 10 | A dark band runs across the top of the frame, f142–150 (both) | **CONFIRMED** | 7–9 % of the top 40 rows are lit until f146, then 33–40 % from f148 when the turn fills them. Cause not tested. |
| 11 | The sides finish together, about f120–121 (c2); red leads (c1) | **CONFIRMED** | The left reaches 10 % at f112 and the right at f116; 50 % at f117 and f120; both reach 90 % at f125. |
| 12 | The opening (f19 tint, f25–27 snap, the lower cut too soon), the push before f104, the bloom f97–101, the dull faces f73–104, the beams as dashes and ragged pieces, the pull-back, the keystone's colour change, the glint, the hold, the exit (both) | **UNCHANGED** | f1–104 and f196–360 match v08 within 1 code value. |
| 13 | The push seems to centre on the mark's lower middle, so the V rises toward the top, f121–138 (c2, low confidence) | **UNCHANGED** | Camera A is v08's: `track_A.json` is byte-identical to v08's (`cmp`). |

**Left as they are, for the Director:** 1 (the gold strand's identity: D-38, new), 2 and 10 (the turn), 4 (V32), 6 (D-35),
7 (the faces' colours; red's clipping is D-37) and 12–13.
