# MICAF ident 01: Direction A "Light in the cut", blocking v08 (the crossing, the gather, the ending)

**Status (2 Dec 2026): nothing is approved.**
- **The Director's words.** To "Build v08 with V28 (the crossing) first?" the answer was **"Yes, build v08"**.
- **Not an approval.** This is a go-ahead to revise. It approves no stage. `gates.json` holds QC and critic notes only.
- **How I read it (INTERPRETATION; `V08_DESIGN.md`).**
  - V28 comes first; then V29, V30 and V31 from the v07 report.
  - Correct me if you meant less.
- **Unchanged, because they are still your decisions:**
  - D-32: where the end spark sits;
  - D-33: what "farthest first" means;
  - D-16: no existing check's rule changed;
  - D-27: the 15 s runtime;
  - shot A's face level, 0.8;
  - D-28, D-25, D-23, D-20, D-17 and D-22;
  - the beams' look.
- **What this is.** A 320×180 blocking proof, with flat brand colours and no bevels.
- **Where it stands.**
  - Four of the five v08 proving checks pass: FACE-OUT, VP-MONO, SPARK-FADE and LETTER-ORDER. Each failed on v07.
    GATHER-SPREAD improves, 0.44 → 0.38, and still fails at its proposed 0.3.
  - Plan checks: **58 of 64 pass** (v07: 54 of 59; 55 of the same 64).
  - The six that fail: GATHER-SPREAD (above); CUT-LEAD, WINDOW-TEXTURE and FACE-SAT, which wait on D-16; BAR-ONEBYONE,
    the fast gather by design; GLINT-SPILL, unchanged.
  - **The crossing.** The faces now leave over about ten frames, not two (largest one-frame drop 0.026, was 0.087).
    No dark hole opens at f142.
  - **A correction.** The meeting point's 9 px "rise" that the v07 report confirmed was in my measure, not in the
    picture. A test render VERIFIED it: with the rims dark, v07's strands rise 2.9 px, gradually. The v07 report has an
    erratum.
  - **The gather.** The −38 % at f186 is gone. f185–193 lose 13–27 % a frame; f194 still loses 38 %.
  - **The ending.** The spark flares and fades over f349–352. The letters go out right to left, in the reverse of
    their arrival.
  - **The critics' main problem is new to the report but not to the film.** Both name the same thing: the gold
    strand the cut hangs on cannot be followed. It appears at f189, as a separate object, and the wall does not
    close in on it. This is CONFIRMED (§5). Unchanged since v06 (V21), it is now the most visible problem in the strand
    act. **V32 is proposed for it (§7).**

## Watch first
- `review/review.mp4`: normal speed, 24 fps, 15 s.
- `review/review_x3_view.mp4`: the same at 960 px wide, for a small screen.
- `review/compare.mp4`: v07 | v08 side by side.
- **Sheets, each with v08 above v07 at the same frames:**
  - `sheets/crossing_v07_v08.png`: the crossing, f128–146, every 2nd frame;
  - `sheets/gather_v07_v08.png`: the gather and the lone strand, f182–197;
  - `sheets/ending_v07_v08.png`: the type's exit, f330–341, and the spark, f347–353.
- `sheets/v08_keys.png`: 24 key frames of the whole film.
- `diag/`: every key-frame proof from the design (`V08_DESIGN.md` lists them).

## 2. What v08 changes (`V08_DESIGN.md`)
- **V28 (first), the crossing.**
  - The faces turn see-through over f131–143 and dim from f135, dark at f144 (v07: clear f137–146, dim f141–146).
  - The lines beyond the mark's plane are revealed with them, over f128–142 (v07: f136–150). Without that, the
    window opened on empty depth (proof A: ENTRY-STEP 17.1).
  - The meeting point needed no change in the scene: its measured rise came from the measure (§6, VERIFIED).
- **V29, the gather.**
  - (a) Every wall strand still lit when the push starts is scheduled, not only those on screen at f196: 118
    strands (v07: 44; the other 74 all went out at f186).
  - (b) Their out frames are front-loaded over f185–194, so the light left falls by a similar share each frame (v07:
    linear in count over f186–192).
  - The last eight (one a frame, f189–196) and the lone gold strand are unchanged.
  - The report's "ease the push's cut" was not built separately: after the front-loading, only 1 of the 47
    strands the push reaches still goes out at its cut (MEASURED from the scene's log).
  - The bulk now ends at f194, 2 frames past the report's "f182–192" (`V08_DESIGN.md` gives the reason).
- **V30, the end spark.** It flares and fades, 0 → 20 → 60 → 24 → 8 → 0 over f348–353 (v07: held at 40 for
  f350–352, then black). It is still on the same pixel (D-32).
- **V31, the type's exit.** The letters go out in the reverse of their arrival. Each fades over 3 frames, from STUDIOS'
  last S at f333 to MICAF's M at f340 (v07: all twelve together, out at f339).

## 3. Measured (all MEASURED; recorded in `gates.json` with `gate.py record-qc`)

### 3.1 The v08 proving checks, v07 → v08 (the same check run on both)
| | Check | v07 | v08 | Rule |
|---|---|---|---|---|
| V28 | PLAN-FACE-OUT: largest one-frame drop of the solid-face share, f128–146 | 0.087 (f140 → 141) | **0.026** (f136 → 137) ✔ | ≤ 0.04 |
| V28 | PLAN-VP-MONO: largest rise of the strands' meeting point, f136–162 (amended measure, §6) | 1.9 (9.0 by the first measure) | **0.5** ✔ | ≤ 2 px |
| V29 | PLAN-GATHER-SPREAD: largest one-frame drop of lit px while more than 3× the lone strand is lit | 0.44 (f191) | **0.38** (f194) ✘ | ≤ 0.3 |
| V30 | PLAN-SPARK-FADE: largest one-frame drop of the end spark after its peak, as a share of the peak | 1.0 (607 px → 0) | **0.54** (706 → 322 → 44 → 0) ✔ | ≤ 0.6 |
| V31 | PLAN-LETTER-ORDER: Spearman of arrival against out frame | 0 (all out at f339) | **−1** (out f333 … f340, exactly reversed) ✔ | ≤ −0.9 |

All five checks were written before the render, and each was run on v07 first (`v07/qc/plan_qc_v08checks.md`).
**All five limits are PROPOSALS.** VP-MONO's measure was amended before the v08 render, after a test render showed
the first measure was wrong (§6). On the amended measure v07 also passes (1.9), so VP-MONO no longer separates the two
versions.

### 3.2 The crossing in numbers
| | f134 | f135 | f136 | f137 | f138 | f139 | f140 | f141 | f142 | f143 |
|---|---|---|---|---|---|---|---|---|---|---|
| Solid-face share, v07 | 0.051 | 0.065 | 0.085 | 0.108 | 0.134 | 0.152 | 0.151 | **0.064** | **0.017** | 0.003 |
| Solid-face share, v08 | 0.050 | **0.060** | 0.044 | 0.018 | 0.010 | 0.006 | 0.008 | 0.010 | 0.009 | 0.006 |

- **v08's faces never become as solid as v07's.** They begin to clear at f131, so their share peaks at 0.06 (f135)
  instead of 0.15 (f139–140), then falls over three frames.
- **Mean luma rises through the crossing instead of dipping.** Over f134–146 (every 2nd frame) it is 85.0, 91.5, 92.0,
  92.2, 95.7, 94.6, 91.8; v07 had 83.1, 83.0, 82.3, **75.3**, 79.4, 90.8, 91.8. v07's dip at f140 is the dark
  interior before the window opened.
- **The meeting point (amended measure), y px of 180:** 72.2, 72.2, 72.2, 71.7, 71.8, 71.8, 72.0, 72.3, 73.5, 74.1,
  74.5 over f136–146, then it descends on every frame to 149.7 at f162. The worst rise is 0.5 px (f136 → 139).
- **FLOW is lower: 10.6** (smallest frame difference over f138–165, at f143; v07: 14.3 at f138). It is still above its
  5. The faces no longer jump at f141–142, so the crossing changes less from frame to frame.

### 3.3 The gather in numbers (lit px, luma > 40)
| | f184 | f185 | f186 | f187 | f188 | f189 | f190 | f191 | f192 | f193 | f194 | f195 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v07 | 28398 | 26437 | **16423** | 15903 | 13760 | 11515 | 8661 | **4811** | 2813 | 2341 | 1892 | 1026 |
| v08 | 28264 | 24579 | 19064 | 15638 | 12332 | 9018 | 7071 | 5169 | 4208 | 3061 | **1913** | 1026 |
| v08 drop | | −13 % | −22 % | −18 % | −21 % | −27 % | −22 % | −27 % | −19 % | −27 % | **−38 %** | −46 % |

- **The −38 % at f186 is gone** (v08: −22 %). From f185 to f193 no frame loses more than 27 %.
- **f194 still loses 38 %.** About three strands are lit there and one of them goes out. That is V25's
  one-a-frame tail, which GATHER-SPREAD's floor (3× the lone strand) was meant to exclude, but the strands at f193 are
  each larger than the lone strand at f198. GATHER-STEP (f184–198, limit 0.5) passes at 0.46, as in v07 (f194 → 195).
- **The wall goes dark a little later in the middle and earlier at the end.** Mean luma at f186 / 188 / 190 is 32.5 /
  20.9 / 12.2 (v07: 30.6 / 24.4 / 14.1).
- **The lone strand is unchanged:** LONE-MOVE 2.22, LAST-THIN 1.0, LAST-EDGE 2, GOLD-SAT 0.678.

### 3.4 The other plan checks
**Plan checks: 58 of 64 pass.** v07 passed 54 of its 59. On the same 64, v07 passes 55 (the four new checks above
fail on it, and VP-MONO passes on the amended measure).

**Changed in v08:**
- **CUT-LEAD 2 → 3.** It adds f143, where the cut's edge band is 220 against 232 outside it. The strands around the cut
  are at full sooner, while the rims still fade over f141–146 (RIM_A, unchanged). It was found in the proofs and left,
  because the check already fails by design (D-16).
- **FACE-SAT 3 → 4.** The new frame is f338, at median saturation 0.12. v07's f338 measures the same, 0.13: the white V
  is all that is left of the block. It was skipped in v07 only because the mask held 45 px, under the check's 50-px
  minimum; v08 holds 50 (MEASURED). This comes from the count threshold, not from a change of colour.
- **BAR-ONEBYONE 110 → 139.** It counts connected shapes, which are noisy on thin lines. It is the fast gather by design
  (D-16).
- **WINDOW-TEXTURE 0.64 → 0.82** (still fails, by V20's design; D-16).
- **EMANATE-OUT 0.131 → 0.060 and WINDOW-DARK 0.74 → 0.715.** The measured frames hold the same values as in v07.
  Both checks end their window where the depth fill starts, which V28 moved from f136 to f128, so they now take their
  median over fewer frames (lesson on splices, §9).
- **WHITE-SHARE 0.054 → 0.062** (worst frame f142; limit 0.6). **STRAND-ORDER 0.89 → 0.908.**

**Still failing, for the same causes as in v07:** GLINT-SPILL 195 (the compositor's glare, VERIFIED in v05).

**Passing as in v07:** STRAND-VP 18 (f146–163), STRAND-TURN 0.58°, STRAND-CONT 1.0, ROLL-CONT 1.0, GATHER-STEP 0.46,
LONE-MOVE 2.22, EXIT-LEN 1, EXIT-HUE 1, SEAL-HALO 2, EXIT-BLACK 8, EXIT-SPARK 3, ENTRY-STEP 7.86 (v07 7.8; limit 8),
JOIN-MATCH 0.792 and KEY-CAM 0.98.

### 3.5 Other QC
| | v07 | v08 |
|---|---|---|
| Camera A / cut / beams | PASS / PASS / PASS | PASS / PASS / PASS |
| Camera B | ease-start FAIL 0.30 (V5's moving start; D-16) | the same, 0.30 |
| Video motion | PASS. Warns pan speed 525 %W/s and kicks at f158, f162 and f343 | PASS. Warns pan speed 510 %W/s and **one kick, at f158**. The causes of the two that went are not tested |
| Media, beat windows | FAIL: black 8.125–8.25 s and 14.04–14.96 s; freeze 11.38–11.92 s | the same (D-16) |
| Flash proxy (not certified) | peak 0.257 at f148; at most 2 transitions in any second | peak **0.267 at f142**; at most 2. The crossing is brighter (§3.2) |
| Render cost (Cycles CPU, 320×180) | f1–103 0.87 s/f; strand frames 2.9 s/f (max 7.6); shot B 0.41 s/f; 433 s | f1–103 0.88 s/f; strand frames **3.21 s/f** (max 7.3); shot B 0.41 s/f; **463 s** |

## 4. What I saw (OBSERVED on the sheets)
- **The crossing.** From f134 the strands show through the faces, and by f138 the faces are gone: the burst reads
  as one fan converging on a point a little above the centre. v07 keeps the faces solid to f140, then shows a dark
  hole with strand tips around it at f142 (`sheets/crossing_v07_v08.png`).
- **What did not change.** The white rims still cross the burst as a V until they leave the frame at f143–145.
- **The gather.** The wall thins from its outer edges toward the gold strand over f185–193, with no frame where a large
  block goes at once. v07 loses most of its left side at f186 (`sheets/gather_v07_v08.png`).
- **The type's exit.** The letters go right to left: STUDIOS' final S first, then each letter to its left, with MICAF's
  letters going from the F back to the M. At f336 "MICA" and "STU" are left; at f338, "M" and "S". In v07 the type
  dims as a block from f334 (`sheets/ending_v07_v08.png`).
- **The spark.** It flares at f350 with a soft halo, is smaller at f351 and a point at f352, then black at f353.
  v07 holds the same size and halo over f350–352.

## 5. Critic notes, checked against measurements
Two zero-context critics read only `review/CRITIC_BRIEF.md` and the files it names (`review/critic_1.md`,
`review/critic_2.md`; recorded with `gate.py record-critic`). The checks are in `diag/critic_checks.py`, with output in
`diag/critic_checks_v08.txt` and `diag/critic_checks_v08_b.txt`. The scene's own out-order log is
`diag/gather_order.txt`.

**Their main problem (both critics; critic 1 calls it "blocks"): the gold strand cannot be followed into the cut.**
- **CONFIRMED.** The lone strand is a separate object (`LastBar`), keyed visible only from f189
  (`micaf_plan.LAST_BAR_T0`).
- Until then, the line it ends on is held by a red wall strand: hue 10–15°, saturation 0.8, f176–189. Gold (hue 37–42°)
  is on that line only from f194 (MEASURED).
- The burst's gold strand, from T1, leaves the frame at f160–166. It is a different strand.
- So the eye has nothing gold to follow from f166 to f193. This has been so since v06 (V21). v08 did not change it.
  INFERRED: it is easier to see now that the wall no longer collapses at f186.

**Other claims:**

| Claim | Critic | Verdict | Measurement |
|---|---|---|---|
| The wall goes out by a global fade, not "from the outer edges inward toward the gold one" (f186–192) | 1, 2 | **PARTLY CONFIRMED** | The out order is strictly farthest-first, by screen distance from the gold line at f196 (Spearman −1.00; scene log). The lit wall's outer edge moves in every frame: its 99th-percentile distance from that line is 178–174 px over f182–185, then 151, 131, 113, 100, 89 and 76 px over f186–191. But apart from the last eight, no wall strand lies within 70 px of the gold line. So the narrowing stops at about 72 px and jumps to the eight at f194. Over f185–190 the 3-frame fades overlap, so strands dim across the whole wall at once (median distance about 83 px until f186) |
| Survivors on the right at f190–192, then strands left of centre at f193 | 1, 2 | **CONFIRMED** | The bulk's last strands are about 72 px to the right of the gold line (mean x ≈ 259; 1,430, 1,328 and 743 lit px at f191–193). The last eight sit within 10 px of the line |
| The lone strand does not drift into the cut (f196–199) | 1, 2 | **PARTLY CONFIRMED** | It moves 1.2–1.8 px a frame (LONE-MOVE 2.22, unchanged since v07), about 0.5 % of the width. The critics' 160-px strips cannot resolve that. Whether it reads at speed is for `review.mp4` |
| The meeting point jumps up over f145–150, then descends | 2 | **CONTRADICTED for the strands** | Their point descends on every frame, from y 71.7 (f139) to 149.7 (f162). The low point the critic places at f145–147 (about y 120 of 180) matches the rims' V: its own intersection is at y 122–164 over f138–143, and the rims leave at f144–145. INFERRED that this is what was read; not tested. Critic 1 saw no jump |
| A kick in the motion at the pass-through, about ×6 in 2–4 frames | 1, 2 | **PARTLY CONFIRMED** | Mean \|dY\| rises 11.8, 18.6, 25.2, 33.0, 44.9, 49.2, 53.3 over f144–150 (×4.5). From f148 the frames match v07's within 1 code value (f146 and f147 differ in 52 and 7 px), and these values are identical from f146. v07's rise started from 18.9, because the faces jumped at f141–143. V28 made the frames before calmer, so the rise is steeper by ratio (×2.8 over f144–147; v07 ×1.7). VID-PAN-KICK flags only f158. Real-time question |
| The burst loses more than half its brightness, f143–161 | 2 | **CONFIRMED, unchanged** | Mean luma 95.7 → 39.9 (−58 %). From f148 the frames match v07's within 1 code value |
| The left face fades before the right | 2 | **CONTRADICTED** | Both faces' solid share falls in the same frames: left 0.042 → 0.008, right 0.047 → 0.012 (f136 → f138). The left is lower throughout; INFERRED: its darker red falls under the measure's luma > 60 |
| The roll jumps at f180 → 181 | 1 | **CONTRADICTED** | 40.3, 42.4, 44.3, 46.1° over f179–182, a smooth ease, identical to v07 (also contradicted in v07) |
| The exit is compressed: about 1.5 letters a frame, faces and letters together | 1, 2 | **CONFIRMED, as built** | 12 letters go out over f333–340, inside the same 10-frame exit (V31's design). How long the exit is remains your decision D-25. The faces' wipe is unchanged |
| The end spark sits about 7 px above the opening spark | 2 | **CONFIRMED, unchanged** | D-32 (shot B frames the mark higher) |
| A one-frame pink halo at f19 | 1, 2 | **CONFIRMED. NEW finding; not new in the film** | The glow's mean hue is 4° at f19, against 14–35° at f17, 18, 20 and 21 (saturation 0.12). v07's f19 is the same (1°). Cause not tested |
| The rest: the push reads as a hold f72–112 (1 E, 2 §4); the clear takes about 2 frames (1 F, 2 5b); bloom above the mark f97–102; the T1 gold strand at f109–113 is hard to separate; the wing-shaped emission f115–126; the cut's opening and the lower strike (1 B–C, 2 2a/3); shot B's hold then pull-back (1 K, 2 13); the beams read as debris (2 14); the dark-cut gap f246–247; the opening's red is darker than the lock-up's (1 O) | 1, 2 | **Not re-measured; unchanged** | These frames match v07 within 1 code value (MEASURED diff of all 360 frames), except f13–38. There the keys are identical, but a few hundred px differ (max 67; mean luma within 0.14); INFERRED: render noise from the changed scene. The darker opening red is shot A's face level 0.8, your decision. The push's ease is D-23 |
| The faces and the cut's edges separate, f117–136 | 1 | **Not checked this round** | f117–127 are v07's frames; it needs a layer test (critic 1's own suggestion) |

**What the critics say v08 now delivers (both, OBSERVED):** the faces going see-through over about half a second; a
pass-through with no pause; the strands parallel and rolling with sorted colours; the cut on a matching line; letters
going out in reverse; the spark fading over about four frames.

## 6. Causes found in this round
- **The meeting point's "rise" was in the measure (VERIFIED by a test render).**
  - The first measure set the white rims' pixels to zero before the least-squares fit. That draws two false edges
    along each rim, and they pulled the fit down until the rims left the frame.
  - The test: v07's scene and V28 variant B were re-rendered over f136–146 with only the rims dark. Their meeting
    points rise 2.9 px (v07, gradually over f137–143) and 1.3 px (B), against 9.0 and 7.0 by the first measure.
  - Over f142–145 v07's point sits at 72.9, 72.2, 72.3 and 73.3 px: it does not rise where the v07 report said it
    did. The v07 report now carries an erratum in §5, and the v06 report a note.
  - The amended measure leaves out gradients within 3 px of near-white pixels. It agrees with the rims-dark renders
    within 1.0 px (`diag/vp_mono_amend.md`).
- **The −38 % at f186 in v07 (VERIFIED).** Only the 44 wall strands on screen at f196 had out frames. The other 74
  still lit during the push all went out at the gather's first frame, f186. Scheduling them (proof g1) removed it.
- **Why a gather schedule linear in count fails (MEASURED across proofs g1–g8).** It removes about the same light
  each frame, so each frame takes a growing share of what is left (g1: −34, −50, −42 % at f189–191). The last strands
  are also long and bright.
- **FACE-SAT's +1 and EMANATE-OUT's lower value (MEASURED).** Both come from how the checks count, not from a change
  in the picture (§3.4).

## 7. Proposals for v09 (only if you ask for them)
| | Problem (§5) | Proposal | Proving check (written before any render) |
|---|---|---|---|
| **V32 (first)** | The gold strand the cut hangs on cannot be followed: it appears at f189, and the wall does not close in on it (both critics' main problem) | (a) The lone strand is in the wall from about f170, at its own line, in gold and a little brighter than its neighbours; it slides as now. (b) Wall strands are kept, or placed, between 10 and 70 px of the gold line, so the closing-in is continuous. (c) A larger option: carry the burst's gold strand (from T1) through the turn instead of letting it whip out at f160–166. That changes the turn, so it needs your choice | **PLAN-GOLD-TRACE**: gold-hue px on the lone strand's line on every frame f170–198. **PLAN-GATHER-CLOSE**: the lit wall's 99th-percentile distance from the gold line never steps in by more than 25 px a frame, f184–196 (v08: 61 px at f193 → 194) |
| V33 | The rims' V may be read as a low meeting point that jumps up as they leave (critic 2; INFERRED) | The rims leave with the faces, by about f140 (RIM_A; now f141–146) | The rims' white px under 100 by f141; VP-MONO stays ≤ 2. CUT-LEAD's frames move, a D-16 question |
| V34 | The one-frame pink halo at f19 (both critics; also in v07) | First find the cause with a test render of f17–21 with the denoiser off, as for the exit's green (v07, VERIFIED) | The glow's hue on f17–21 within 10° of its neighbours |

V32 (a) and (b) are tested in key-frame proofs (f166–199) first, like V28 and V29 this round.

## 8. Decisions for you
- **D-34: revise into v09 with V32, and which of (a), (b) and (c)?**
  - My recommendation is (a) + (b) first. They keep the turn, and can be proved in key frames.
  - (c) is the stronger story (one gold strand from the cut to the keystone), but it reshapes the turn.
- **D-16 (QC exemptions) grows.** Two more checks are counting faults rather than picture faults:
  - GATHER-SPREAD's f194 is V25's one-a-frame tail, which its 3×-lone-strand floor does not fully exclude;
  - FACE-SAT's +1 comes from its 50-px minimum.
- **D-33 is partly answered by the build.** "Farthest first" is by screen distance from the gold line at f196
  (Spearman −1.00). Say if you meant depth.
- **D-25 (the exit's length).** Both critics find the exit compressed: twelve letters in about 8 frames, with the
  faces going out over the same frames. A longer exit takes frames from the hold or from black.
- **Still open:** D-32 (the spark on the screen or on the mark), D-27 (more time for the strands), D-28 (beat 7),
  D-23 (the push's ease, which both critics name again), and shot A's face level 0.8 (critic 1's darker red).
- **No motion stage** (480×270, blur) and no v09 start without your words. No paid generation.

## 9. Lessons added or updated (`lessons/entries/`)
- **New:**
  - "Zeroing pixels before a line or vanishing-point fit draws false edges along them; leave their gradients out
    instead" (verified);
  - "A go-out schedule linear in count takes a growing share of what is left each frame; front-load it" (verified);
  - "Elements scheduled only by their visibility on one frame leave the rest at the default time" (verified);
  - "A splice of proof frames into an old version measures the old frames with the new plan's windows" (verified);
  - "macOS seq -s leaves a trailing separator; build comma lists with paste -sd, -" (verified);
  - "The element a cut hangs on must be traceable for the whole beat before the cut, not introduced just before it"
    (verified: from the critics' main problem, §5).
- **Updated:** "Check a critic's claim over the critic's whole frame range…" now notes that the size of the climb
  it cites was partly the measurement.
