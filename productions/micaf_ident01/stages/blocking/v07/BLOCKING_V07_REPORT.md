# MICAF ident 01: Direction A "Light in the cut", blocking v07 (the pass-through keeps moving)

**Status (2 Dec 2026): nothing is approved.**
- **The Director's words.** To "Build v07 with V23 (fix the stop at the pass-through) first?" the answer was **"Yes,
  build v07"**.
- **Not an approval.** This is a go-ahead to revise. It approves no stage. `gates.json` holds QC and critic notes only.
- **How I read it (INTERPRETATION; `V07_DESIGN.md`).**
  - V23 comes first, with both of its parts: the turn starts earlier, and travelling pulses run along the strands.
  - Then V24, V25, V26 and V27 from the v06 report.
  - Correct me if you meant less.
- **Unchanged, because they are still your decisions:**
  - D-27: the 15 s runtime;
  - D-16: no check's rule changed;
  - shot A's face level, 0.8;
  - D-28, D-25, D-23, D-17, D-20 and D-22;
  - the beams' look.
- **What this is.** A 320×180 blocking proof, with flat brand colours and no bevels.
- **Where it stands.**
  - All seven v07 proving checks pass. Each of them failed on v06.
  - Plan checks: **54 of 59 pass** (v06: 46 of 52).
  - The five that fail are not new. Three fail by design and wait on D-16. GLINT-SPILL is unchanged from v06. BAR-ONEBYONE
    is the fast gather, by design.
  - **The stop at the pass-through is gone.** At f146 the mean frame difference is 25.2 (v06: 1.4). Its cause is now
    VERIFIED by a test render.
  - **The critics.** Neither critic names a stop; at f145–147 the frame differences are 19, 25 and 33 (v06: 6, 1.4,
    20). Their main problems are now at the crossing:
    - the meeting point rises 9–16 px over f142–145 before it descends (PARTLY CONFIRMED; the critics' "a third of
      the frame" is contradicted). **Corrected 2 Dec 2026 (erratum in §5):** the 9 px was the measurement. With
      the rims dark, the strands' meeting point rises 2.9 px, gradually, over f137–143;
    - the faces go in two frames (CONFIRMED, unchanged since v06).
  - **V28 is proposed for both (§7).** A new side effect of V25 is also measured: the wall loses 38 % of its light
    at f186 (V29).

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v06 | v07 side by side.
- **Sheets, each with v07 above v06 at the same frames:**
  - `sheets/crossing_v06_v07.png`: the pass-through and the turn, f140–170;
  - `sheets/gather_v06_v07.png`: the gather and the lone strand, f184–200;
  - `sheets/seal_exit_v06_v07.png`: the seal, f246–252, and the exit, f338–353.
- `sheets/v07_keys.png`: 40 key frames of the whole film.
- `sheets/crossing_zoom_v07.png`: f140–151 at 2×, where the strands meet through the crossing (§5).

## 2. What v07 changes (`V07_DESIGN.md`)
- **V23 (first), the pass-through keeps moving.**
  - (a) The bundle's turn starts at f143, overlapping the dissolve (v06 held it until f146). It follows one monotone
    path, so it has no overshoot, and it holds exactly before f143 and after f173.
  - (b) A faint brightness pulse runs along every strand, f130–168: amplitude 0.35, wavelength 0.8 m, fixed in the world.
- **V24:** the roll starts at f166 (v06: f171) while the turn eases out.
- **V25:**
  - The wall goes out over f186–192.
  - The 8 strands nearest the gold strand go out one a frame (f189–196).
  - The gold strand slides 6 px outward into its join position, accelerating over f189–198.
- **V26:**
  - The exit hairline appears inside what is left of the closing V and runs down into T1.
  - The dark pieces' specular goes to 0 from f340. That removes the green, whose cause is VERIFIED (§6).
- **V27:** the seal's rim lights at 1.2 and goes out over f248–250, while the cut's interior fills over the same frames.

## 3. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 3.1 The v07 proving checks, v06 → v07 (the same check run on both)
| | Check | v06 | v07 | Rule |
|---|---|---|---|---|
| V23 | PLAN-FLOW: smallest mean \|dY\| on any frame, f138–165 | 1.4 (f146) | **14.3** (f138); f146 **25.2** ✔ | ≥ 5 |
| V24 | PLAN-ROLL-CONT: smallest angular speed between the turn's peak and the roll's, over the smaller peak | 0.15 | **1.0** (7.1, 6.3, 5.3, 5.1, 4.7 … °/f from f166: no dip) ✔ | ≥ 0.5 |
| V25 | PLAN-GATHER-STEP: largest one-frame drop of lit px, f184–198 | 0.80 (f194 → 195) | **0.46** (f194 → 195: 1892 → 1026) ✔ | ≤ 0.5 |
| V25 | PLAN-LONE-MOVE: smallest mean \|dY\|, f195–198 | 0.5 | **2.22**; the line moves 2.7, 1.8, 1.2, 1.3 px/f ✔ | ≥ 1 |
| V26 | PLAN-EXIT-LEN: largest one-frame growth of the longest bright shape, f338–352 | +11 (f346) | **+1** (31, 29, 24, 16, 14, 6 px over f344–349; the +1 is the spark) ✔ | ≤ 2 px |
| V26 | PLAN-EXIT-HUE: median G − R of the glow px | +7 (f346) | **+1**; the glow is warm from f344 (−0.5 to −9) ✔ | ≤ 2 |
| V27 | PLAN-SEAL-HALO: lit px outside the lock-up, f246–254 | 877 (f250) | **2** (f248) ✔ | ≤ 100 |

The checks were written before the render, and each failed on v06 (`v06/qc/plan_qc_v07checks.md`). **Three limits are
PROPOSALS** (FLOW's 5, GATHER-STEP's 0.5 and SEAL-HALO's 100). EXIT-HUE's 2 allows for the ±1 rounding at a neutral
white's edges. **GATHER-STEP passes with 0.04 to spare.**

### 3.2 The vanishing point (the plan's own track, `blocking_log.json` v13; px per frame)
| | f144 | f146 | f148 | f150 | f152 | f154 | f156 | f158 | f160 | f162 | f163 | f164 | f165 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v06 | 0 | 0 | 1.9 | 2.6 | 2.5 | 5.1 | 11.0 | 17.4 | 23.4 | 32.4 | 42.3 | 55.6 | 70.4 |
| v07 | 0.3 | 1.4 | 2.2 | 3.0 | 3.6 | 7.1 | 11.5 | 15.5 | 19.7 | 24.0 | 34.8 | 53.0 | 70.8 |

- **In v07 it moves from f144 and speeds up on every frame.** v06 held it still until f146, then kept it at
  about 2.5 px/f over f149–152.
- **Both still jump over f163–165** (24 → 35 → 53 → 71 px/f), as the point leaves the frame. That is the perspective
  of a turn that reaches 55° at f168. V23 did not change it, and it is how v06's "darts out" happens.
- Measured minus planned VP: median 0.9 px, max 20.7 px (PLAN-STRAND-VP; v06: 0.8 and 19.8).

### 3.3 The other plan checks
**Changed in v07:**
- **EXIT-ONE passes** (1 lit shape on every exit frame; v06: 2).
- **BAR-ONEBYONE 63 → 110.** It counts connected shapes, which are noisy on thin lines (lesson
  2026-12-01-counting-connected-components…). Its largest drop is f190 → 191 (119 → 9 shapes), inside the wall's own
  fade, which is fast by design. GATHER-STEP measures the same gather by lit px and passes.
- **The wall goes out 2–4 frames earlier.** Mean luma at f186 / 188 / 190 is 30.6 / 24.4 / 14.1 (v06: 50.7 / 40.2 /
  29.1). This is the cost of the staggered gather (V25): the wall's t1 is f186–192, against v06's f190–194. Proof 2 had
  found it too.
- **The burst is slightly darker:** f148 is 95.7 (v06: 98.9), and f152 is 77.4 (82.4).

**Still failing, for the same causes as in v06:**
- **CUT-LEAD 2** (f144–145): by V16's design (D-16).
- **WINDOW-TEXTURE 0.64:** by V20's design (D-16).
- **FACE-SAT 3** (f44–46): the white cut is counted (D-16).
- **GLINT-SPILL 195:** unchanged. The cause is the compositor's glare (VERIFIED in v05).

**Passing as in v06:** STRAND-VP 18, STRAND-TURN 0.58°, STRAND-ORDER 0.89, STRAND-CONT 1.0, WINDOW-DARK 0.74, the
EMANATE checks, LAST-THIN 1.0, LAST-EDGE 2, GOLD-SAT 0.678, ENTRY-STEP 7.8 and JOIN-MATCH 0.792.
- **STRAND-WHITE rises from 0.000 to 0.0166** (≤ 0.03). Its worst frame is f195, the gold strand alone.
- **WHITE-SHARE 0.054;** its worst frame is f145.

### 3.4 Other QC
| | v06 | v07 |
|---|---|---|
| Camera A / cut / beams | PASS / PASS / PASS | PASS / PASS / PASS |
| Camera B | ease-start FAIL 0.30 (V5's moving start; D-16) | the same, 0.30 |
| Video motion | PASS. Warns pan speed 483 %W/s and a kick at f168 | PASS. Warns pan speed 525 %W/s and kicks at f158, f162 and f343. **v06's f168 kick is gone.** f158 and f162 fall inside the strand field, where the global-motion estimate has a correlation peak of only 0.05–0.08 (low confidence). f343 is next to the hairline's designed slide into T1 (−3, +5 px/f from f347). INFERRED, not verified |
| Media, beat windows | FAIL: black 8.08–8.25 s (the lone strand) and 14.04–14.96 s (the exit); freeze 11.38–11.88 s | FAIL: black **8.125–8.25 s** (3 frames; v06: 4), 14.04–14.96 s; freeze 11.38–11.92 s. As predicted in `V07_DESIGN.md` (D-16) |
| Flash proxy (not certified) | peak 0.27 at f148; at most 2 transitions in any second | peak 0.257 at f148; at most 2 |
| Render cost (Cycles CPU, 320×180) | strand frames 3.7 s/f (max 8.8); 504 s rendering | f1–103 0.87 s/f; strand frames **2.9 s/f (max 7.6)**; shot B 0.41 s/f; **431 s** of rendering, about 7 min 15 s from first frame to last |

(Both versions' render cost is from the same parse of `render_log_A/B.json`. v06's report quoted 4.4 s/f and 506 s
from a different count.)

## 4. What I saw (OBSERVED on the sheets)
- **The pass-through (f140–152) looks almost the same as v06 in stills.** The difference is where the burst's centre
  goes (planned track, MEASURED in the log):
  - v07's moves straight down from f145, y 72 → 87 px by f151, then down and to the right;
  - v06's was held until f146, drifted 9 px left (f147–151), then turned right.

  The motion itself can be judged only at normal speed.
- **The pulses are faint.** At f147–160 a few strands carry brighter stretches. They are hard to see in stills.
- **The roll (f164–170)** reaches a slant earlier than v06, with no frame where the strands hang at horizontal.
- **The gather (f186–198).**
  - The wall dims from f186 and is down to a handful of strands by f191.
  - Then the last red strands beside the gold one go out: three at f192, two at f193, one at f194.
  - The gold strand is alone from f195, and it drifts outward. At the frame's centre row it moves from x 175.5 at
    f194 to 181.1 at f198, the position where the cut lands (f199: 181.1).
- **The seal (f248–252).** The rim lights white with no glow at f248. The cut's V reads grey for one frame (f249), then
  white. v06 had a glow around the whole mark over f248–251.
- **The exit (f338–353).**
  - The closing V shrinks into a short white line inside its own remnant (f344–345).
  - It runs down and shortens into T1 (f346–349) with no green glow.
  - The spark follows at f350–352.

## 5. Critic notes, checked against measurements
Two zero-context critics read only `review/CRITIC_BRIEF.md` and the strips (`review/critic_1.md`, `critic_2.md`;
recorded with `gate.py record-critic` as notes, not a gate). I then measured each claim on the delivered frames. Their
notes are evidence; they approve nothing.

**v06's main problem is gone, and neither critic names it.** Critic 1's frame-by-frame account has no stop. Critic 2
sees "f145–147 almost identical", but the measured frame differences there are 19, 25 and 33 (v06: 6, 1.4, 20).

**Their main problems now:**
- **Critic 2: the meeting point.** It "sits at the bottom edge f142–147, jumps up a third of the frame, then drifts
  down".
- **Critic 1: the hinge.** The faces "are swapped, not dissolved" (f140–142). Critic 1 also sees the meeting point
  bob (I-2).

**What the measurements say about the meeting point (least-squares intersection of the strands, `plan_qc._tensor`):**

| | f139 | f140 | f141 | f142 | f143 | f144 | f145 | f146 | f148 | f150 | f152 | f155 | f158 | f161 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v07, all edges (y px of 180) | 85 | 87 | 88 | **90** | 86 | 77 | **74** | 74 | 78 | 83 | 89 | 104 | 125 | 145 |
| v07, strands only (white rims removed) | 76 | 76 | 78 | **83** | 81 | 75 | **74** | 75 | 78 | — | — | — | — | — |
| v06, all edges | 85 | 87 | 89 | 89 | 86 | 77 | 73 | 72 | 72 | 74 | 78 | 90 | 117 | 146 |

- **PARTLY CONFIRMED.** The point does rise at the crossing: 9 px (strands only) to 16 px (all edges) over f142–145.
  That is 5–9 % of the frame's height. From f145 it descends on every frame and leaves through the lower right
  (f163–165). v06 has the same rise. The v06 report said "it never climbs"; that was measured only from f144, and is
  corrected in place.
- **Erratum (2 Dec 2026, during the v08 design; VERIFIED by a test render).** The strands-only row above set the
  near-white rim pixels to zero before fitting. That draws two false edges along every rim, and they pulled the fit
  down. v07's own scene was re-rendered over f136–146 with only the rims dark (`../v08/diag/x07r`). There, the
  meeting point is at 72.9, 72.2, 72.3 and 73.3 px over f142–145, so it does not rise there. Its largest rise is
  2.9 px, gradual over f137–143. So the 9 px strands-only rise came from the measurement, not the strands. The
  all-edges row (16 px) includes the rims and the faces' edges, which are really in the picture. What the critics
  saw may be the rims' V and the closing window rather than the strands (INFERRED). Evidence:
  `../v08/diag/vp_mono_amend.md`; the corrected measure is in `../v08/V08_DESIGN.md`.
- **CONTRADICTED: "the bottom edge" and "a third of the frame".** On the 2× sheet (`sheets/crossing_zoom_v07.png`)
  the fans meet 41–43 % down from f144. What sits at the bottom at f142–143 is a dense column of strands below the dark
  window. The window hides the strands near the meeting point until the camera is through, so the lowest visible
  convergence is the column (OBSERVED; INFERRED as the reason the critics read the point as low).

**The hinge (critic 1 I-1), CONFIRMED and unchanged since v06.**
- Share of the frame that is solid face (low local variance, saturation > 0.4, luma > 60): 0.11, 0.13, 0.15, 0.15
  over f137–140, then 0.06, 0.02, 0.00 over f141–143.
- The values are the same in v06, within 0.01. The faces' fade is keyed over f141–146 (V16), but they clear ahead of the fade, so
  most of them go in two frames.
- v06's critic 2 saw the same ("the faces vanish in about one frame"). Critic 2 here says they fade over f136–140,
  which is **CONTRADICTED**: the solid share is still rising then.

**Other claims, checked:**
| Claim | Critic | Verdict | Measurement |
|---|---|---|---|
| A step in density and brightness at f156 → 157 | 1 | **CONTRADICTED** | Mean luma falls 3–7 a frame over f150–160 (f155–159: 59, 54, 49, 45, 42), and the frame difference eases from 53 to 36, with no single-frame step |
| A thick bright strand sweeps across the frame, f161–165; the pulses are not faint | 1 | **CONFIRMED (the strand); CONTRADICTED (as the pulse)** | It is the gold strand passing near the lens as the bundle turns. It is also in v06 (`sheets/crossing_v06_v07.png`, f162–164). The pulse changes each frame by about 4 levels (`diag/pulse_test`). Critic 2 found the pulses not judgeable from strips |
| A one-frame roll jump at f180 → 181 | 1, 2 | **CONTRADICTED** | The dominant angle (structure tensor, coherence 0.98) rises 42.4° → 44.3°: 2.1 then 1.9 °/f. The speed decays on every frame from 7.1 °/f at f166 to 0.1 at f193 |
| Weak colour sorting; no vermilion band | 1 | **CONTRADICTED (the sort)** | STRAND-ORDER 0.89 (hue against the position across the wall, f180–188; NF_01 0.67–0.84). A separate middle band was not measured |
| Most of the wall goes dark at f185 → 186 | 1, 2 | **PARTLY CONFIRMED. NEW in v07** | Lit px fall 38 % at f186 (26437 → 16423; v06: 11 %). Three later frames also lose 42–46 % (f191, f192, f195). GATHER-STEP passes at 0.46 only because its limit is 0.5 |
| The near (wide, bright) strands go out first, not the farthest | 2 (1 similar) | **CONFIRMED, by construction** | The push fades each strand before the camera reaches it. The gather's own order is "farthest **from the gold strand** first", across the frame, not in depth. My intent sentence "farthest first" was ambiguous (D-33) |
| The lone strand's drift is not visible | 1 (2 saw it, 1–2 px/f) | **CONFIRMED as small** | At the centre row it moves 1.5, 1.2, 1.6, 1.8 px/f (x 175.5 → 181.1, f194–198), outward, and the cut lands at that position |
| The pull-back is not visible at the cut (f200–212); pan-speed spikes there | 1, 2 | **Unchanged since v05** | Camera B's moving start (V5; CAMB-START 0.196 at f211). The keystone widening is the larger change on screen. Not measured further this round |
| The beams read as dashes, and the edges are ragged until about f241 | 1, 2 | **Unchanged since v04** (the beams' look); not measured this round |
| The tear opens in 2 frames, and the lower cut follows about 1 frame later | 1, 2 | **Unchanged** (D-20). Pink f19 and the bloom over f97–101 are as in v06 |
| The push holds, then rushes (f73–144) | 1, 2 | **Unchanged** (D-23 and D-27) |
| The window is dark only over f104–120 | 2 | **CONTRADICTED** | The dark share inside the cut rises 0.65 → 0.84 over f108–135 (WINDOW-DARK) |
| The opening mark and the lock-up are coloured differently | 2 | **CONFIRMED, as designed** | Shot A's faces at level 0.8 (V8-a); measured in v06: value 0.73–0.80 against 0.90–0.99. A look decision |
| The glint spills above the mark (f287–288) | 1, 2 | **CONFIRMED** | GLINT-SPILL 195 px at f290 (unchanged; compositor glare, VERIFIED in v05) |
| The type fades as a block, not letter by letter | 1, 2 | **CONFIRMED at word level** | Both lines fade together, f331–338 (mean luma in each word box 54 → 2). The letters touch at 320 px and cannot be measured one by one. This is the second round both critics raised it |
| The exit is fast against the entrance | 1, 2 | **Unchanged since v04** | EXIT-EVENTS: Bridge wipe 5 f, pillar wipe 7 f, type out 10 f |
| The end spark neither flares nor fades | 1, 2 | **CONFIRMED** | 607 px above luma 20 on f350, f351 and f352, then 0 at f353 |
| The end spark is not where the opening spark was | 1, 2 | **CONFIRMED** | Opening spark f13 at (141, 102), 57 % down. End spark at (141, 88), 49 % down: the same x, 14 px higher. Both are at T1, but shot A frames the mark lower (box centre 50 % down at f96) than the lock-up (42 % at f300). Critic 2's inference is confirmed (D-32) |

**What the critics could not judge from stills:** whether the pulses read at speed, strobing in the strand fields (a
motion-stage question, with blur), the 2–3-frame events, and the type's legibility.

## 6. Causes found in this round
- **The stop at the pass-through: VERIFIED** (`diag/pulse_test/RESULT.md`).
  - With only the turn's start moved to f143 and the pulse off, f146 goes from 1.4 to 24.8.
  - The pulse adds about 0.3–0.8.
  - So the stop was the held turn, as v06 measured. The lesson is updated to VERIFIED.
- **The green glow at the exit: VERIFIED** (`diag/tint_test/RESULT.md`).
  - Its source is the denoiser at 4 samples (OIDN, RGB + albedo + normal), next to the dark, glossy pieces.
  - With the denoiser off, the glow is warm and no px is greener than red.
  - With the pieces' specular at 0, 11 px remain, against 921.
  - The glare only spreads the colour.
- **The seal's halo: VERIFIED** (`diag/seal_test/RESULT.md`). Rim and interior add up above the glare threshold
  (1.02): 2.5 + 1.0. A rim of 1.2 alone leaves 2 px.
- **The roll's one-frame dip in proof 1: VERIFIED by proof 2.** A move contributes nothing on its own start frame. The
  roll's start moved from f167 to f166, and ROLL-CONT went from 0.46 to 1.0.
- **Two invalid diagnostics, caught in time.** In tint test part 1, hide_render was keyed, so hiding objects by hand
  was undone at render. Part 2 removed the keys first.

## 7. Proposals for v08 (only if you ask for them)
| | Problem (§5) | Proposal | Proving check |
|---|---|---|---|
| **V28 (first)** | The crossing (both critics' main problems): (a) the faces go in two frames (solid share 0.15 → 0.02, f140–142); (b) the meeting point rises 9–16 px over f142–145 | (a) Let the faces clear from about f134, so their solid share falls steadily before the window. (b) Start the planned vanishing point's descent earlier, so it is already as low as the pre-crossing convergence (y ≈ 83) when the window opens. Then descend without rising. Both are tested in key-frame proofs first, with ENTRY-STEP (7.8; limit 8) as a guard | **PLAN-FACE-OUT**: largest one-frame drop of the solid-face share ≤ 0.04 (v07: 0.09 at f141). **PLAN-VP-MONO**: the strands-only meeting point never rises by more than 2 px, f138–165 (v07: 9 px) |
| V29 | The wall loses 38 % in one frame at f186 (new in v07), and three later frames lose 42–46 % | Spread the wall's fade over f182–192, and ease the push's cut of the near strands, so that no frame loses more than 30 %. The order depends on D-33 | GATHER-STEP at ≤ 0.3 (v07: 0.46), a limit for you to approve (D-16) |
| V30 | The end spark holds, then cuts to black | A flare then a fade: about 2 frames up, 3–4 down, then black | **PLAN-SPARK-FADE**: the spark's lit px peak, then fall over ≥ 3 frames, with no drop from > 50 % of the peak to 0 in one frame |
| V31 | The type fades as a block (both critics, two rounds) | The letters go out in the reverse of their arrival, about 1 frame apart, inside the same 10-frame exit | Each letter's keyed emission (from the scene, since the letters touch at 320 px): its last lit frame is staggered ≥ 1 f, in reverse order |

**Not proposed, because they are still your decisions:**
- the tear and the lower cut's timing (D-20);
- the first act's push (D-23) and the act's length (D-27);
- shot A's face level;
- where the end spark sits (D-32);
- the beams' look. I propose measuring the beams before changing them.

## 8. Decisions for you
- **D-31: revise into v08 with V28–V31, and which of them?** My recommendation is V28 first: both critics' main
  problems are at the crossing, and both are measured.
- **D-32 (new): the bookend.** The end spark lands on T1, as the opening spark did. Shot B frames the mark higher, so
  on screen the spark is 14 px higher. Should it match on screen, or on the mark?
- **D-33 (new): what "farthest first" means for the gather.** As built, it is farthest from the gold strand, across
  the frame. Depth order would need the push not to cut the near strands first. I wrote the intent sentence, and it
  was ambiguous.
- **D-27 still matters.** Critic 1 counts f28–108 (3.4 s) as close to static and f109–199 (3.75 s) as the film's
  whole rush.
- **D-16 is unchanged:** CUT-LEAD (f144–145), WINDOW-TEXTURE, MEDIA-BLACK on the lone strand (now 3 frames), and
  now GATHER-STEP's limit (V29).
- **Shot A's face level.** Critic 2 again reads the mark as two colourings.
- **Still open:** D-28, D-25, D-23, D-20, D-17, D-22, D-1, D-4, D-5, D-6, D-8, D-11.
- **D-12: toggleops.** It is still not connected in this session.
- **Not started:** the motion stage (480×270, blur) and any paid generation. Each needs your words.

## 9. Lessons added or updated (`lessons/entries/`)
- `2026-12-01-travel-along-long-lines-parallel-to-the-camera-s-path-is-inv.md`: **updated to VERIFIED**.
- `2026-12-02-at-4-spp-the-denoiser-tints-a-white-line-s-glow-green-beside.md` (VERIFIED)
- `2026-12-02-a-rim-held-on-while-the-face-fills-sums-with-it-above-the-gl.md` (VERIFIED)
- `2026-12-02-an-eased-move-contributes-nothing-on-its-start-frame-start-i.md` (VERIFIED)
- `2026-12-02-a-keyed-hide-render-cannot-be-overridden-by-setting-it-in-a-.md` (VERIFIED)
- `2026-12-02-check-a-critic-s-claim-over-the-critic-s-whole-frame-range-n.md` (VERIFIED). It also caused an
  erratum in the v06 report: "the meeting point never climbs" was wrong for f142–146.
