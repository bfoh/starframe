# MICAF ident 01: Direction A "Light in the cut", blocking v09 (the burst)

**Status (2 Dec 2026): nothing is approved.** This is v09's third render; renders 1 and 2 are kept in `render1/` and
`render2/`.
- **The Director's words.** With a frame of v08 at 0:05: **"i need you to work on the busting forth of the color
  bars. streamline it, let it look clean and more professional. this will be the last round of iteration before we
  add sound to it. take your time and do a good job"**.
- **Not an approval.** This is a go-ahead to revise. It approves no stage, and it does not start sound, the motion
  stage (480×270, blur) or a final render. `gates.json` holds QC and critic notes only.
- **How I read it (INTERPRETATION; `V09_DESIGN.md`).**
  - The burst is the strands leaving the M, f104–146, through to where the camera passes into them. The rims (V33)
    are included because they cross the burst's fan.
  - **"Clean and professional"** I took to mean: no strand over a solid face; each strand one long, even line that
    grows out from the M; colours sorted by direction; one line weight; brand colours not clipped; nothing else
    crossing the fan; no stall.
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
  - **White crossing the fan, f139–146:** 1,310 near-white px → 4.
  - **Clipping on the red side at f124:** 71 % of px → 32 % (orange side 55 % → 13 %).
- **The rays now grow out of the M.** The gold strand is lit 0.32, 0.66, then 0.99 of the way from the outline to
  the frame's edge over f105–107 (render 2: 0.88 on its first frame).
- **The burst opens at an even pace.** The picture changes 3.3–4.7 code values a frame on every frame f114–130.
  v08 crept, then rushed: 0.5–2.0 until f117, then 10.7 by f129.
- **No hesitation in the crossing by the check.** PLAN-FLOW 8.2, with a limit of 5. Render 2 sat at 5.0, and both of
  its critics saw a stall at f141–143. The smallest change a frame in the crossing (f134–144) is now 7.5, at f143
  (v08: 8.7, at f134).
- **Plan checks: 61 of 69 pass.** v08 passes 59 of the same 69.
  - **Six fails are as in v08:** CUT-LEAD, WINDOW-TEXTURE and FACE-SAT wait on D-16; BAR-ONEBYONE is the fast gather
    by design; GLINT-SPILL and GATHER-SPREAD are unchanged.
  - **Two fails are new, FACE-OUT and VP-MONO.** For each, a test render VERIFIED that its step comes from how the
    check measures, not from a pop or a jump on screen (§4).
- **Only the burst changed.** f1–104 and f196–360 match v08 within 1 code value. After f150 the differences are small
  (a mean of at most 7 code values a frame), from the wall's colours and the strands that arrive late.
- **Three things for you to judge at normal speed (OBSERVED; §6):**
  - the faces read as see-through blocks for a few frames as they go (f133–137; D-35);
  - the red side turns brighter and pinker once the faces have gone (f139–145; D-37);
  - the red side starts about 3 frames before the orange (f112–116), by design.
[CRITICS-SUMMARY]

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v08 | v09 side by side.
- **Sheets (`sheets/`):**
  - `burst_v08_v09.png`: the burst, f104–132, every 4th frame; rows v08, render 2, render 3;
  - `growth_v08_v09.png`: the first strand, f104–111, every frame; v08 above v09;
  - `crossing_v08_v09.png`: the crossing, f130–145, every frame; v08 above v09;
  - `v09_keys.png`: 16 key frames of the burst, f100–146.
- `V09_DESIGN.md` covers the design, the proving checks, the proofs and every render's changes.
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
- **V35 (f), growth (render 3).** Each ray grows out over 16 frames, easing out, to 4× the outline's distance, which
  is past every edge of the frame (v08: 10 frames to 6×).
- **V35 (g), the inside part (render 3).** The part of a ray that lies behind a face shows only as that face clears.
- **V35 (h), pulses (render 3).** The pulses that already ran along the strands rise from 0.35 to 0.6 over
  f138–150.
- **V33, the rims.** The white edges of the cut go out with the faces' visible fade, one frame behind, by f141 (v08:
  full until f141, out by f146).

## 2. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 2.1 The v09 proving checks
| Check | v08 | Render 1 | Render 2 | **Render 3** | Rule |
|---|---|---|---|---|---|
| PLAN-BURST-OVERFACE: largest share of the face with strand light over it, f110–127 | 0.49 | 0.0 | 0.0 | **0.0** ✔ | ≤ 0.02 |
| PLAN-BURST-CONT: median share of a ray lit from the outline to the frame's edge, f116–127 | 0.36 | 1.0 | 1.0 | **1.0** ✔ | ≥ 0.85 |
| PLAN-BURST-HUE-ORDER: largest step back of the hue across the fan (amended before render 1, `V09_DESIGN.md`) | 15.3° | 2.3° | 2.5° | **2.4°** ✔ | ≤ 3° |
| PLAN-BURST-RISE: largest one-frame rise of the light outside the M, f104–131 | 0.15 | 0.098 | 0.096 | **0.087** ✔ | ≤ 0.15 |
| PLAN-RIM-OUT: most near-white px within 4 px of the cuts' edges, f139–146 | 1,310 | 470 ✘ | 1 | **4** ✔ | ≤ 100 |

All five limits are PROPOSALS.

### 2.2 The burst's timing, colour and pace
**Growth of the gold strand** (`diag/burst_timing.py`: how far it is lit, from the outline to the frame's edge).
| | f105 | f106 | f107 |
|---|---|---|---|
| Render 2 | 0.88 | 1.00 | 1.00 |
| **Render 3** | **0.32** | **0.66** | **0.99** |

**When each side fills** (lit px outside the M as a share of f128's).
| | 10 % | 50 % | 90 % |
|---|---|---|---|
| Left (red) | f113 | f119 | f125 |
| Right (orange) | f116 | f121 | f125 |

The sides finish together. The left starts 3 frames early because the sweep starts at the gold strand, which sits
lower left.

**Side colours** (`diag/side_rgb.py`; median R / G of the lit px on each single-colour side, and the share of px
clipped at R 255). The brand red is 230 / 34 and the brand orange 254 / 143.
| | f124 left | f124 right | f132 left | f132 right | f144 left | f144 right |
|---|---|---|---|---|---|---|
| v08 | 255 / 50, 71 % | 255 / 139, 55 % | 255 / 55, 82 % | 255 / 159, 70 % | 255 / 58, 84 % | 255 / 173, 76 % |
| Render 2 | 224 / 31, 30 % | 172 / 94, 12 % | 252 / 36, 49 % | 211 / 116, 24 % | 255 / 53, 81 % | 255 / 156, 66 % |
| **Render 3** | **227 / 31, 32 %** | **180 / 100, 13 %** | **221 / 31, 27 %** | **205 / 113, 10 %** | **255 / 54, 78 %** | **255 / 155, 62 %** |

- The right side's medians include the anti-aliased edges of thin lines, so they sit below the brand orange. OBSERVED:
  the rays read orange, not yellow.
- **By f144 the burst is back at v08's exposure** (the hand-back follows the faces' fade, V35 (e)), so it clips as
  v08 did. That is D-37 (§8).

**Face coverage** (`diag/face_region.py`; share of the face crossed by lines).
- f128–133: 7–10 %, while the faces are solid.
- Then 20 % (f134), 61 % (f135) and 88 % (f137), as the faces fade.
- Render 2: 29 % at f131 and 55 % at f132, while the faces were still at 98–100 % of their level.

**Pace** (mean change of a frame's pixels from the frame before, code values).
| Frames | 110 | 114 | 118 | 122 | 126 | 130 | 134 | 136 | 138 | 140 | 141 | 142 | 143 | 144 | 145 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v08 | 0.6 | 1.1 | 2.2 | 3.4 | 6.9 | 9.8 | 8.7 | 11.8 | 12.7 | 12.4 | 11.5 | 10.7 | 9.6 | 10.7 | 16.7 |
| Render 2 | — | — | — | — | — | 4.3 | 8.2 | 11.3 | 11.6 | 9.0 | 7.3 | 5.3 | 4.6 | 7.7 | 16.3 |
| **Render 3** | 1.1 | 3.3 | 4.3 | 4.4 | 4.1 | 4.1 | 8.2 | 11.8 | 13.6 | 11.7 | 10.3 | 8.4 | 7.5 | 9.8 | 17.6 |

- From f145 the turn begins (17.6 → 50.7 by f150), as in v08; camera A is unchanged.
- f126–131 is the calmest stretch of the burst (4.1–4.8): the fan is complete and the camera pushes in before the
  faces start to go. In v08 strands were still arriving there.

### 2.3 Every plan check that changed
| Check | v08 | Render 2 | **Render 3** | Rule | Note |
|---|---|---|---|---|---|
| PLAN-FLOW | 10.6 | 5.0 | **8.2** | ≥ 5.0 ✔ | smallest change, every 3rd frame f138–165, at f143 |
| PLAN-EMANATE-OUT | 0.060 | 0.326 | **0.298** | ≥ 0.005 ✔ | five times more light outside the M during f118–127 |
| PLAN-EMANATE-ROOT | 1.0 | 0.971 | **0.986** | ≥ 0.9 ✔ | render 1: 0.70 ✘ (§3) |
| PLAN-EMANATE-HUE | −27.6 | −25.6 | **−25.6** | ≤ −5 ✔ | red left, orange right |
| PLAN-ENTRY-STEP | 7.86 | 6.45 | **6.3** | ≤ 8 ✔ | |
| PLAN-WHITE-SHARE | 0.062 | 0.040 | **0.040** | ≤ 0.6 ✔ | |
| PLAN-STRAND-ORDER | 0.908 | 0.875 | **0.875** | ≥ 0.6 ✔ | the wall's colours now follow the angle |
| PLAN-STRAND-WHITE | 0.017 | 0.021 | **0.021** | ≤ 0.03 ✔ | |
| PLAN-SPECTRUM-COVER | 0.603 | 0.593 | **0.590** | ≥ 0.5 ✔ | |
| PLAN-GOLD-SAT | 0.678 | 0.694 | **0.694** | ≥ 0.6 ✔ | |
| PLAN-GATHER-STEP | 0.46 | 0.47 | **0.47** | ≤ 0.5 ✔ | |
| PLAN-BAR-RED-SAT | 0.806 | 0.808 | **0.808** | ≥ 0.8 ✔ | |
| PLAN-FACE-OUT | 0.026 | 0.057 | **0.125** | ≤ 0.04 ✘ | §4 |
| PLAN-VP-MONO | 0.5 | 3.8 | **4.3** | ≤ 2 px ✘ | §4 |
| PLAN-CUT-LEAD | 3 | 9 | **8** | == 0 ✘ (D-16) | counts f138–145, where V33 puts the rims out on purpose |
| PLAN-WINDOW-TEXTURE | 0.82 | 1.01 | **1.14** | ≥ 2 ✘ (as v08; D-16) | |
| PLAN-BAR-ONEBYONE | 139 | 146 | **146** | ≤ 1 ✘ (as v08) | |

FACE-SAT, GLINT-SPILL and GATHER-SPREAD fail with the same values as v08.

**The other QC is unchanged from v08:**
- camera A: PASS;
- camera B: CAM-EASE-ENDS-START fails, as in v08;
- cut and beams' motion: PASS; video motion: PASS, with the same two warnings (VID-PAN-SPEED, VID-PAN-KICK);
- media: the same black and freeze windows as v08, all planned.
- **Flash proxy (not certified):** peak 0.228 at f148, at most 2 transitions in any second (v08: 0.267 at f142).
- **Render cost:** shot A 276 s for 198 frames, at most 4.2 s a frame (f144).

## 3. Render 1 → render 2 → render 3 (MEASURED)
**Render 1 → render 2.** Render 1 failed two checks that the key-frame proofs had missed: they rendered every second
frame and ran only the v09 checks.
- **PLAN-RIM-OUT 470 at f139.** The rims faded with the faces' level, but the faces also turn see-through, so the
  faces were gone by f138 while the rims were still at half. Fix: the rims follow the faces' visible fade, one frame
  behind.
- **PLAN-EMANATE-ROOT 0.70 at f124.** A 15 % soft root kept the red rays' roots dark for 1–2 px beyond the outline.
  Fix: a 6 % soft root.
- Both fixes were proved on every frame f116–146 (`diag/r1`, `diag/r2`). `diag/proofcheck.py` now runs every check
  family on a proof.

**Render 2 → render 3.** Render 2 passed every v09 check. Two zero-context critics then read it, and I checked each
of their claims by measurement (`render2/review/critic_checks.md`). Three burst problems were CONFIRMED and are fixed:
- **Rays appeared at full length** (0.88 of the way on their first frame). Fix: V35 (f).
- **Lines crossed the solid faces at f129–132** (29–55 % of the face). Fix: V35 (g).
- **The picture changed little at f141–143** (7.8, 5.8, 5.0 a frame). Removing v08's white rims, which crossed the
  frame there, exposed the stall. Fix: V35 (h).
- All three were proved on every frame f104–150 (`diag/g1`, `diag/g2`) before render 3.

## 4. The two new fails, tested
**PLAN-FACE-OUT 0.125 at f134 → 135 (v08: 0.026; render 2: 0.057).**
- **What it measures.** The largest one-frame drop of the solid-face share (7×7 luma variance < 30, saturation >
  0.4, luma > 60).
- **Why v09 reads higher.** v09 leaves the faces clean until they fade: 7–10 % of the face has lines over it through
  f133. In v08, strands covered 86–91 % of it, so the faces' own fade was hidden.
- **Test (VERIFIED, `diag/faces_only`).** The same scene with every strand dark. The faces alone fade gradually:
  their median luma goes 88 → 83 → 71 → 53 → 33 → 15 → 4 over f135–141, at most 20 levels a frame. The same check on
  those faces alone reads 0.241.
- **Conclusion.** The step comes from the check's thresholds, not from a pop in the faces. In render 3 it is larger
  because the lines now arrive as the faces fade (V35 (g)), so the share of "solid" face drops as the lines cross it.

**PLAN-VP-MONO 4.3 px (v08: 0.5; render 2: 3.8).**
- **What it measures.** The largest rise on screen of the strands' meeting point, estimated by least squares from
  the image, f136–162.
- **The true meeting point does not rise (MEASURED).** The strands run along camera A's travel, so they meet at its
  vanishing point. From the camera track, that point holds at y 71.1 on every frame through f143, then only
  descends (`blocking_log.json` `vp_px`, the same in v08).
- **The estimate converges on it.** It reads 76.4 at f137 and 72.1 at f141: 5.3 px below the true point, then 1.0.
  The "rise" is that error shrinking.
- **The cause of the error (VERIFIED on render 2, `diag/norim`; INFERRED for render 3, which shows the same
  pattern).** The dim edges of the fading rims and faces enter the fit. With the rims dark, render 2's reading fell
  from 3.8 to 2.2 px.
- **Conclusion.** The meeting point does not move up on screen. The measure would need to leave out the cuts' and
  faces' edges (a proposal for D-16). No rule was changed after a render.

[CRITICS-SECTION]

## 6. Left as they are, for you (OBSERVED unless marked)
- **D-35, the faces as they go (f133–137).** The faces read as see-through blocks with hard edges for a few frames,
  and the V window shows a dark ragged patch at f134–136. This is V28's crossing, unchanged from v08
  (`sheets/crossing_v08_v09.png`).
- **D-37, the colour after the hand-back (f139–145).** The red side goes from 221 / 31 (f132) to 255 / 54 with 78 %
  clipped (f144), so it reads brighter and pinker; that is v08's level. MEASURED in §2.2.
- **The red side's 3-frame lead (f112–116).** A property of a sweep that starts at the lower-left gold strand. MEASURED
  in §2.2.
- **V32, the gather.** "Not now".

## 7. Lessons added this round (`lessons/entries/2026-12-02-*`; all with the cause verified)
- A rank-order check on hue fails a perfectly sorted burst when the brand gradient has hue plateaus.
- Over-exposed emissive strands clip red to R 255 and turn orange yellow where rays crowd; set the level from brand
  RGB.
- Rays born at random points on a mark's face read as a ragged brush; start each where its ray leaves the outline.
- Key-frame proofs that run only the new checks on even frames miss regressions.
- A ray easing out to a large multiple of its root's distance reaches the frame's edge on its first frame.
- Removing an element that crosses the frame can expose a stall it was hiding.

## 8. Open decisions (yours)
- **D-35 (new), the crossing's faces.** Keep V28's fade, or soften the faces' edges and the window's patch over
  f133–137 so they do not read as blocks? A blocking change of a few frames; nothing is built.
- **D-36 (new), the hesitation at f141–143.** Measured as fixed (FLOW 8.2). Does it read as continuous at normal
  speed?
- **D-37 (new), the hand-back.** Keep the burst at v08's exposure after the faces go (brighter, clipped, pinker red),
  or hold the burst's level (brand red) into the turn? Holding it would change the wall's look, so it is your call.
- **D-16 (open)**: rules for CUT-LEAD (its window still counts the frames where V33 puts the rims out),
  WINDOW-TEXTURE and FACE-SAT; and FACE-OUT and VP-MONO measured as §4 describes.
- **Unchanged and still open:** V32 ("Not now"), D-32, D-33, D-25, D-27, D-28, D-23, D-20, D-17 and D-22.
- **Next stage.** If you are happy with the burst, the next step you named is sound. The motion stage (480×270, with
  blur) and a final render still wait for your words.
