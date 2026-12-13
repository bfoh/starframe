# MICAF ident 01: Direction A "Light in the cut", blocking v09 (the burst)

**Status (2 Dec 2026): nothing is approved.** This is v09's fourth render. Renders 1–3 are kept in `render1/`,
`render2/` and `render3/`; each was measured, and renders 2 and 3 were read by two zero-context critics.
- **The Director's words.** With a frame of v08 at 0:05: **"i need you to work on the busting forth of the color
  bars. streamline it, let it look clean and more professional. this will be the last round of iteration before we
  add sound to it. take your time and do a good job"**.
- **Not an approval.** This is a go-ahead to revise. It approves no stage, and it does not start sound, the motion
  stage (480×270, blur) or a final render. `gates.json` holds QC and critic notes only.
- **How I read it (INTERPRETATION; `V09_DESIGN.md`).**
  - The burst is the strands leaving the M, f104–146, through to where the camera passes into them. The rims (V33)
    are included because they cross the burst's fan.
  - **"Clean and professional"** I took to mean:
    - no strand over a solid face;
    - each strand one long, even line that runs out from the M over a few frames;
    - colours sorted by direction, one line weight, brand colours not clipped;
    - nothing else crossing the fan;
    - no stall, and the faces dissolving over the half second the intent describes.
  - **Unchanged:** the strands' lines, the camera, the turn, the wall, the gather and shot B.
  - Correct me if you meant more or less.
- **Unchanged, because they are still your decisions:**
  - V32 (the gold strand to the cut): you answered "Not now";
  - D-32, D-33, D-16, D-25, D-27, D-28, D-23, D-20, D-17 and D-22;
  - shot A's face level (0.8), the beams' look and the rims' width.
- **What this is.** A 320×180 blocking proof, with flat brand colours and no bevels.

## Where it stands (MEASURED unless marked)
- **All five v09 proving checks pass; on v08 four of them fail.** The checks were written before the first render
  and run on v08 first (§2.1).
  - **Strands over the face:** 49 % of the face → 0 %.
  - **Each ray lit from the outline to the frame's edge:** 36 % of its way → 100 %.
  - **Colour order across the fan:** the hue's largest step back, 15.3° → 2.4°.
  - **White crossing the fan, f139–146:** 1,310 near-white px → 3.
  - **Clipping on the red side at f124:** 71 % of px → 31 % (orange side 55 % → 12 %).
- **Each ray runs out from the M over a few frames, whatever its direction.**
  - Every 15° of the fan crosses the frame's edge 1–3 frames after it first lights (render 3: 1–7 frames, so the
    side rays formed a dome).
  - The gold strand is lit 0.37, 0.74, then 1.00 of the way from the outline to the frame's edge over f105–107.
- **The faces dissolve over half a second.** With the strands dark, their luma falls from 95 % to 5 % over f131–143,
  12 frames, at most 9 levels a frame (render 3: about 5 frames).
- **The burst opens at an even pace and the crossing has no dip.**
  - The picture changes 3.7–4.7 code values a frame through f114–126.
  - Through the crossing it rises once and falls once: 5.7 (f131) → 12.0 (f138) → 8.2 (f143), then the turn.
  - PLAN-FLOW 8.9 (limit 5; render 2 sat at 5.0, where both critics saw a stall).
- **Plan checks: 61 of 69 pass.** v08 passes 59 of the same 69.
  - **Six fails are as in v08:** CUT-LEAD, WINDOW-TEXTURE and FACE-SAT wait on D-16; BAR-ONEBYONE is the fast gather
    by design; GLINT-SPILL and GATHER-SPREAD are unchanged.
  - **FACE-OUT 0.048 and VP-MONO 3.0 fail.** Tests VERIFIED that both come from how the checks measure, not from a pop
    or a jump on screen (§4). Render 3 read 0.125 and 4.3.
- **Only the burst changed.** f1–104 and f196–360 match v08 within 1 code value. Compared with render 3, only
  f105–150 differ.
- **For you to judge at normal speed (OBSERVED; §6):**
  - the faces' hard edges and the dark patch in the V window, f134–136 (D-35);
  - the red side turning brighter and pinker once the faces have gone, f139–145 (D-37);
  - the light rising at f148, when the turn fills the dark band at the top of the frame.
- **Two zero-context critics read render 4 (§5; their notes are evidence, not approval).**
  - Neither now reports a dome, a stall in the crossing, or strands over solid faces.
  - **Both put the gold strand first:** after about f112, nothing marks it out, and the last strand cannot be linked
    back to f105.
    - Measured, render 4 keeps gold-coloured lines to 0.4–1.1 % of the lit px through f132 (v08: 6.7–14.8 %).
    - But 10 of the 200 burst strands are accents in its exact colour (VERIFIED in the code, unchanged since before
      v09).
    - From f144, once the exposure hands back, the clipped orange side turns gold-hued again (15–18 %, as in v08).
    - After f150 this is the gather (V32). This is a new decision, D-38 (§8).
  - Both again read the meeting point as rising at f148. That is REFUTED again: the turn fills the top of the frame
    with light, and the point only descends.

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v08 | v09 side by side.
- **Sheets (`sheets/`):**
  - `burst_v08_v09.png`: the burst, f108–124, every 2nd frame; rows v08, render 3, v09;
  - `growth_v08_v09.png`: the first strand, f104–111, every frame; v08 above v09;
  - `crossing_v08_v09.png`: the crossing, f128–145, every frame; rows v08, render 3, v09;
  - `v09_keys.png`: 16 key frames of the burst, f100–144.
- `V09_DESIGN.md` covers the design, the proving checks, the proofs and each render's changes.
- `diag/` holds every proof and test named here.

## 1. What v09 changes (`V09_DESIGN.md`)
- **V35 (a), from the outline.** Each strand starts where its ray leaves the M's outline, so no strand crosses a solid
  face. It runs out past the frame's edge (v08: from a random point on the face, out to 2.2× its root's distance).
- **V35 (b), colour by direction.** Red is to the left, through vermilion straight down, to orange on the right
  (v08: the face's colour at a random root, so neighbouring rays mixed red and orange).
- **V35 (c), born by angle.** The gold first strand is alone over f104–108; it is now a ray from the outline too.
  Then a front sweeps both ways from it, easing out, over f108–126 (v08: 8 groups plus a random 0–4 frames).
- **V35 (d), one weight.** 1.2–1.7 px (v08: 1.0–2.2).
- **V35 (e), light.**
  - Of 253 strands, the 100 that sit closer than 0.5° to a kept neighbour leave the burst. They arrive during the
    crossing, interleaved over f132–146.
  - Where neighbours crowd, each strand is dimmed (1.5° kernel).
  - The burst's exposure is 0.5 (red) to 0.7 (orange) of v08's. It hands back to v08's level as the faces clear.
  - A soft root covers the first 6 % beyond the outline.
- **V35 (f), growth.** Each ray grows out over a 16-frame ease. Its reach is its own, so that it crosses the frame's
  edge 3 frames after its birth (render 3: one reach for all; v08: 10 frames).
- **V35 (g), the inside part.** The part of a ray that lies behind a face shows only as that face clears.
- **V35 (h), pulses.** The pulses that already ran along the strands rise from 0.35 to 0.6 over f138–150.
- **V28 revised, the faces' fade.** One visible level over f129–145, see-through only, so the faces go from 95 % to
  5 % over f131–143 (v08 and render 3: they cleared and dimmed at once, about 5 frames).
- **V33, the rims.** The white edges of the cut go out with the faces' visible fade, one frame behind (v08: full until
  f141, out by f146).

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 2.1 The v09 proving checks
| Check | v08 | Render 1 | Render 2 | Render 3 | **Render 4** | Rule |
|---|---|---|---|---|---|---|
| PLAN-BURST-OVERFACE: largest share of the face with strand light over it, f110–127 | 0.49 | 0.0 | 0.0 | 0.0 | **0.0** ✔ | ≤ 0.02 |
| PLAN-BURST-CONT: median share of a ray lit from the outline to the frame's edge, f116–127 | 0.36 | 1.0 | 1.0 | 1.0 | **1.0** ✔ | ≥ 0.85 |
| PLAN-BURST-HUE-ORDER: largest step back of the hue across the fan (amended before render 1) | 15.3° | 2.3° | 2.5° | 2.4° | **2.4°** ✔ | ≤ 3° |
| PLAN-BURST-RISE: largest one-frame rise of the light outside the M, f104–131 | 0.15 | 0.098 | 0.096 | 0.087 | **0.099** ✔ | ≤ 0.15 |
| PLAN-RIM-OUT: most near-white px within 4 px of the cuts' edges, f139–146 | 1,310 | 470 ✘ | 1 | 4 | **3** ✔ | ≤ 100 |

All five limits are PROPOSALS.

### 2.2 The burst's timing, colour and pace
**How long each direction takes to reach the frame's edge** (`diag/tip_front.py`: frames from a 15° sector's first
light to its farthest light at 0.97 of the way from the outline to the frame's edge).
| Sector (deg, 0 = right, −90 = down) | −180 | −165 | −150 | −120 | −105 | −90 | −75 | −60 | −45 | −30 | −15 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Render 3 | 5 | 5 | 6 | 1 | 2 | 2 | 3 | 3 | 5 | 5 | 5 | 5 |
| **Render 4** | **2** | **2** | **2** | **1** | **2** | **3** | **3** | **3** | **3** | **3** | **3** | **3** |

The −135° sector holds the gold strand, which lights at f106; the rays born beside it later in the sweep take it to
f112 in both renders.

**Growth of the gold strand** (`diag/burst_timing.py`: how far it is lit, from the outline to the frame's edge).
| | f105 | f106 | f107 |
|---|---|---|---|
| Render 2 | 0.88 | 1.00 | 1.00 |
| Render 3 | 0.32 | 0.66 | 0.99 |
| **Render 4** | **0.37** | **0.74** | **1.00** |

**When each side fills** (lit px outside the M as a share of f128's): left 10 % at f112, 50 % at f117, 90 % at f125;
right 10 % at f116, 50 % at f120, 90 % at f125. The sides finish together. The left starts 3–4 frames early because
the sweep starts at the gold strand, which sits lower left.

**The faces' fade** (`diag/face_region.py`, median luma inside the face with every strand dark: `diag/faces_only`
for render 3's settings, `diag/h2_faces` for render 4's).
| | 95 % | 5 % | Frames | Largest step a frame |
|---|---|---|---|---|
| Render 3 (and v08) | f135.5 | f141 | about 5 | 20 levels |
| **Render 4** | **f131** | **f143** | **12** | **9 levels** |

Lines show through the faces as they fade: they cover 10–11 % of the face at f131–132, then 35 % (f133), 70 % (f134)
and 87 % (f135).

**Side colours** (`diag/side_rgb.py`; median R / G of the lit px on each single-colour side, and the share of px
clipped at R 255). The brand red is 230 / 34 and the brand orange 254 / 143.
| | f124 left | f124 right | f132 left | f132 right | f140 left | f144 left | f144 right |
|---|---|---|---|---|---|---|---|
| v08 | 255 / 50, 71 % | 255 / 139, 55 % | 255 / 55, 82 % | 255 / 159, 70 % | — | 255 / 58, 84 % | 255 / 173, 76 % |
| **Render 4** | **224 / 31, 31 %** | **173 / 95, 12 %** | **228 / 32, 33 %** | **197 / 109, 11 %** | **255 / 42, 58 %** | **255 / 54, 78 %** | **255 / 153, 61 %** |

- The right side's medians include the anti-aliased edges of thin lines, so they sit below the brand orange. OBSERVED:
  the rays read orange, not yellow.
- **As the faces clear (f130–145) the burst hands back to v08's exposure** (V35 (e)), so by f144 it clips as v08
  did. That is D-37 (§8).

**Pace** (mean change of a frame's pixels from the frame before, code values).
| Frames | 110 | 114 | 118 | 122 | 126 | 130 | 131 | 132 | 133 | 134 | 136 | 138 | 140 | 141 | 142 | 143 | 144 | 145 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v08 | 0.6 | 1.1 | 2.2 | 3.4 | 6.9 | 9.8 | 9.6 | 8.6 | 8.9 | 8.7 | 11.8 | 12.7 | 12.4 | 11.5 | 10.7 | 9.6 | 10.7 | 16.7 |
| Render 3 | 1.1 | 3.3 | 4.3 | 4.4 | 4.1 | 4.1 | 4.8 | 6.0 | 7.5 | 8.2 | 11.8 | 13.6 | 11.7 | 10.3 | 8.4 | 7.5 | 9.8 | 17.6 |
| **Render 4** | 1.2 | 3.7 | 4.7 | 4.1 | 3.9 | 3.9 | 5.7 | 6.9 | 8.5 | 8.7 | 11.9 | 12.0 | 10.1 | 9.5 | 9.0 | 8.2 | 10.3 | 17.7 |

- v08 crept, then rushed: 0.5–2.0 a frame until f117, then 10.7 by f129. v09 opens at an even 3.7–4.7.
- f126–130 is the calmest stretch (3.9): the fan is complete and the camera pushes in before the faces start to go.
- From f145 the turn begins (17.7 → 50.7 by f150), as in v08; camera A is unchanged.

### 2.3 Every plan check that changed
| Check | v08 | Render 3 | **Render 4** | Rule | Note |
|---|---|---|---|---|---|
| PLAN-FLOW | 10.6 | 8.2 | **8.9** | ≥ 5.0 ✔ | smallest change, every 3rd frame f138–165 (render 2: 5.0) |
| PLAN-EMANATE-OUT | 0.060 | 0.298 | **0.318** | ≥ 0.005 ✔ | five times more light outside the M during f118–127 |
| PLAN-EMANATE-ROOT | 1.0 | 0.986 | **0.976** | ≥ 0.9 ✔ | render 1: 0.70 ✘ (§3) |
| PLAN-EMANATE-HUE | −27.6 | −25.6 | **−25.6** | ≤ −5 ✔ | red left, orange right |
| PLAN-ENTRY-STEP | 7.86 | 6.3 | **6.3** | ≤ 8 ✔ | |
| PLAN-WHITE-SHARE | 0.062 | 0.040 | **0.040** | ≤ 0.6 ✔ | |
| PLAN-STRAND-ORDER | 0.908 | 0.875 | **0.875** | ≥ 0.6 ✔ | the wall's colours now follow the angle |
| PLAN-STRAND-WHITE | 0.017 | 0.021 | **0.021** | ≤ 0.03 ✔ | |
| PLAN-SPECTRUM-COVER | 0.603 | 0.590 | **0.590** | ≥ 0.5 ✔ | |
| PLAN-GOLD-SAT | 0.678 | 0.694 | **0.694** | ≥ 0.6 ✔ | |
| PLAN-GATHER-STEP | 0.46 | 0.47 | **0.47** | ≤ 0.5 ✔ | |
| PLAN-BAR-RED-SAT | 0.806 | 0.808 | **0.808** | ≥ 0.8 ✔ | |
| PLAN-FACE-OUT | 0.026 | 0.125 | **0.048** | ≤ 0.04 ✘ | §4 |
| PLAN-VP-MONO | 0.5 | 4.3 | **3.0** | ≤ 2 px ✘ | §4 |
| PLAN-CUT-LEAD | 3 | 8 | **8** | == 0 ✘ (D-16) | counts f138–145, where V33 puts the rims out on purpose |
| PLAN-WINDOW-TEXTURE | 0.82 | 1.14 | **1.15** | ≥ 2 ✘ (as v08; D-16) | |
| PLAN-BAR-ONEBYONE | 139 | 146 | **146** | ≤ 1 ✘ (as v08) | |

FACE-SAT, GLINT-SPILL and GATHER-SPREAD fail with the same values as v08.

**The other QC is unchanged from v08:**
- camera A: PASS;
- camera B: CAM-EASE-ENDS-START fails, as in v08;
- cut and beams' motion: PASS; video motion: PASS, with the same two warnings (VID-PAN-SPEED, VID-PAN-KICK);
- media: the same black and freeze windows as v08, all planned.
- **Flash proxy (not certified):** peak 0.228 at f148, at most 2 transitions in any second (v08: 0.267 at f142).
- **Render cost:** shot A 297 s for 198 frames.

## 3. Render 1 → 2 → 3 → 4 (MEASURED)
**Render 1 → render 2.** Render 1 failed two checks that the key-frame proofs had missed: they rendered every second
frame and ran only the v09 checks.
- **PLAN-RIM-OUT 470 at f139.** The faces read gone by f138 while the rims were still at half. Fix: the rims follow
  the faces' visible fade, one frame behind.
- **PLAN-EMANATE-ROOT 0.70 at f124.** A 15 % soft root kept the red rays' roots dark for 1–2 px beyond the outline.
  Fix: a 6 % soft root.
- Both fixes were proved on every frame f116–146. `diag/proofcheck.py` now runs every check family on a proof.

**Render 2 → render 3.** Two critics read render 2 (`render2/review/critic_checks.md`). Three burst problems were
CONFIRMED and fixed:
- **Rays appeared at full length** (0.88 of the way on their first frame). Fix: V35 (f), the burst's own growth.
- **Lines crossed the solid faces at f129–132** (29–55 % of the face). Fix: V35 (g).
- **The picture changed little at f141–143** (7.8, 5.8, 5.0 a frame). Removing v08's white rims, which crossed the
  frame there, exposed the stall. Fix: V35 (h).

**Render 3 → render 4.** Two new critics read render 3 (`render3/review/critic_checks.md`). Two problems inside v09's
scope were CONFIRMED and fixed:
- **The fan grew as a dome.** The side rays crossed the frame's edge 5–7 frames after their first light, the rays
  below 1–3. One reach put every tip at the same multiple of its outline's distance, but the frame's edge is about
  2× that distance below the M and about 3× at the sides. Fix: each ray's own reach (V35 (f)).
- **The faces dissolved in about 5 frames**, not the intent's half a second. They cleared and dimmed at once, and the
  product of two eases falls fast in the middle. Fix: one visible level (V28 revised).
  - The opacity for each display level comes from a table measured on a faces-only proof. A plain ^2.2 gave 9 frames,
    because the faces' red sits near clipping.
- Both fixes were proved on every frame f104–150 (`diag/h1`, `diag/h2`, `diag/h2_faces`). Every check family was run
  on the proof spliced into render 3 (`diag/h2x`). Render 4 reproduced the proof's values exactly.

## 4. The two measurement fails, tested
**PLAN-FACE-OUT 0.048 at f132 → 133 (v08: 0.026; render 3: 0.125).**
- **What it measures.** The largest one-frame drop of the solid-face share (7×7 luma variance < 30, saturation >
  0.4, luma > 60).
- **Why v09 reads higher than v08.** v09 leaves the faces clean until they fade (7–11 % of the face crossed by lines
  through f132); v08's strands covered 86–91 % of it, so its faces' fade was hidden. As the faces turn see-through,
  lines show through them and the "solid" share drops faster than the faces' own level.
- **Test (VERIFIED).** On the faces alone (every strand dark) the same check read 0.241 for render 3's fade, while the
  luma fell gradually (`diag/faces_only`). For render 4's fade the faces' luma falls at most 9 levels a frame
  (`diag/h2_faces`).
- **Conclusion.** The step comes from the check's thresholds, not from a pop in the faces.

**PLAN-VP-MONO 3.0 px (v08: 0.5; render 3: 4.3).**
- **What it measures.** The largest rise on screen of the strands' meeting point, estimated by least squares from
  the image, f136–162.
- **The true meeting point does not rise (MEASURED).** The strands run along camera A's travel, so they meet at its
  vanishing point. From the camera track, that point holds at y 71.1 on every frame through f143, then only
  descends (`blocking_log.json` `vp_px`, the same in v08).
- **The estimate converges on it.** It reads 75.1 at f137 and 72.1 at f141–142, so the "rise" is its error
  shrinking.
- **The cause of the error (VERIFIED on render 2, `diag/norim`).** The dim edges of the fading rims and faces enter
  the fit. With the rims dark, render 2's reading fell from 3.8 to 2.2 px.
- **Conclusion.** The meeting point does not move up on screen. The measure would need to leave out the cuts' and
  faces' edges (a proposal for D-16). No rule was changed after a render.

## 5. What the two critics saw in render 4 (`review/critic_1.md`, `critic_2.md`; checked in `review/critic_checks.md`)
Both critics read only `CRITIC_BRIEF.md` and its strips at 160×90 per frame. Their notes are recorded with
`gate.py record-critic` and are not approval. Renders 2 and 3 had their own critics (`render2/review/`, `render3/review/`).

**What render 4 settled** (claims made of render 3 that neither critic makes now):
- the dome, at the sides of the fan;
- the faces dissolving in about 5 frames;
- strands lying over solid faces;
- a stall in the crossing.

Critic 2 sees the faces go "over about half a second". Measured on the faces alone, they go from 95 % to 5 % over
f131–143, 12 frames.

**What they still see, checked:**
- **The gold strand cannot be followed (CONFIRMED).** It is both critics' main concern; critic 2 ranks it first.
  - **Inside the burst there are two causes.**
    - VERIFIED in the code: 10 of the 200 burst strands are accents in the gold strand's own colour, #FFB35C.
    - MEASURED: once the exposure hands back (f138–144), the clipped orange side turns gold-hued.
  - **Gold-hued px as a share of lit px:**

    | | f120 | f132 | f138 | f144 | f150 |
    |---|---|---|---|---|---|
    | render 4 | 1.1 % | 0.4 % | 3.5 % | 17.8 % | 15.3 % |
    | v08 | 6.7 % | 14.8 % | 12.5 % | 16.3 % | 15.8 % |

  - From f151 it is the turn and the gather (V32, "Not now").
- **The meeting point rising at f148 (REFUTED for the point).** The camera's vanishing point only descends from f143.
  What rises is the light, as the turn fills the top of the frame.
- **A jump of the lone strand at f196→197 (REFUTED).**
  - Its foot moves 1.5 px a frame, the designed drift.
  - It moves 0.3 px across the cut. The cut is at f198/199: `cutlist.json` starts shot B at f199. My render 2 and 3
    notes said f199/200; they are corrected in place.
- **The upper corners filling at f120→121 (REFUTED).** The corners are unlit through f116–124.
- **The colours split in two at the point, f140–150 (PARTLY).**
  - The red half reads −2° to 0°, and the orange half 23–44°.
  - Vermilion holds only 20–40 px between them, because each strand takes the colour of the face its ray leaves.
- **The faces fading as one panel with visible edges (CONFIRMED, by design).** This is D-35.
- **The gold strand alone for about 5 frames, f105–109 (CONFIRMED).** The sweep to its neighbours starts at f108.
- **The dark band at the top, f142–150 (CONFIRMED).** Its cause is not tested.
- **Unchanged from v08:**
  - the gather;
  - the opening, the push before f104 and the bloom;
  - the dull faces at f73–104;
  - the beams and the ragged pieces;
  - the pull-back, the glint, the hold and the exit.

  f1–104 and f196–360 match v08 within 1 code value. Camera A's track is byte-identical to v08's.

## 6. Left as they are, for you (OBSERVED unless marked)
- **D-35, the faces' edges.** As the faces go they read as see-through panels with hard edges, and the V window shows a
  dark ragged patch at f134–136. Both come from V28's crossing (`sheets/crossing_v08_v09.png`).
- **D-37, the colour after the hand-back (f139–145).** The red side goes from 228 / 32 (f132) to 255 / 54 with 78 %
  clipped (f144), so it reads brighter and pinker; that is v08's level. MEASURED in §2.2.
- **The light's rise at f148 (MEASURED).** The meeting point only descends (73.7 → 77.8 → 83.5 over f146–150), but
  until f146 only 7–9 % of the top 40 rows are lit. At f148 the turn fills them (33–40 %), and the light's centroid
  rises 6 px before it falls. Both critics of render 3 read this as the point bobbing. The turn is unchanged from v08.
- **The red side's 3–4-frame lead (f112–116).** A property of a sweep that starts at the lower-left gold strand.
- **V32, the gather.** "Not now".

## 7. Lessons added this round (`lessons/entries/2026-12-02-*`; all with the cause verified)
- A rank-order check on hue fails a perfectly sorted burst when the brand gradient has hue plateaus.
- Over-exposed emissive strands clip red to R 255 and turn orange yellow where rays crowd; set the level from brand
  RGB.
- Rays born at random points on a mark's face read as a ragged brush; start each where its ray leaves the outline.
- Key-frame proofs that run only the new checks on even frames miss regressions.
- A ray easing out to a large multiple of its root's distance reaches the frame's edge on its first frame.
- Removing an element that crosses the frame can expose a stall it was hiding.
- Two overlapping eases on one face (clear × dim) multiply into a fade far shorter than either.
- Opacity = level^2.2 does not give the wanted display fade on a face whose colour sits near clipping; calibrate it
  from a proof.
- Rays grown to one multiple of their root's distance reach a rectangular frame's edge at different times by angle,
  and read as a dome.

## 8. Open decisions (yours)
- **D-35 (new), the faces' edges.** Keep them as they are, or soften the faces' edges and the window's patch over
  f133–137? A blocking change of a few frames; nothing is built.
- **D-36 (new), the crossing's pace.** Measured as continuous (FLOW 8.9, no dip). Does it read as continuous at normal
  speed, including the light's rise at f148?
- **D-37 (new), the hand-back.** Keep the burst at v08's exposure after the faces go (brighter, clipped, pinker red),
  or hold the burst's level (brand red) into the turn? Holding it would change the wall's look, so it is your call.
- **D-38 (new), the gold strand's identity in the burst.** Both critics' main concern; critic 2 ranks it first. Options:
  - (a) keep it as it is;
  - (b) give the 10 gold accents their side's colour, so that the first strand is the only #FFB35C line in the burst;
  - (c) do (b) and hold the burst's level after the faces go (D-37), so that the orange side does not clip into gold.

  Either change is a few lines and one render of shot A. Following the strand through the turn to the cut is V32
  ("Not now"). Nothing is built until you say.
- **D-16 (open)**: rules for CUT-LEAD (its window still counts the frames where V33 puts the rims out),
  WINDOW-TEXTURE and FACE-SAT; and FACE-OUT and VP-MONO measured as §4 describes.
- **Unchanged and still open:** V32 ("Not now"), D-32, D-33, D-25, D-27, D-28, D-23, D-20, D-17 and D-22.
- **Next stage.** If you are happy with the burst, the next step you named is sound. The motion stage (480×270, with
  blur) and a final render still wait for your words.
