# MICAF ident 01, blocking v08: the crossing (V28 first), then V29–V31

**Status (2 Dec 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
After the v07 report, I asked "Build v08 with V28 (the crossing) first?". The Director answered **"Yes, build v08"**.
This is a go-ahead to revise; it approves no stage.

**How I read it (INTERPRETATION, stated so the Director can correct it).** As with v06 and v07, I take it as the v07
report's §7 with V28 first: **V28, V29, V30, V31**.

## Not decided, so unchanged in v08
- **D-32 (where the end spark sits) and D-33 (what "farthest first" means).** Not answered. The spark stays where it
  is, and the wall still goes out farthest from the gold strand's line first.
- **D-16 (QC exemptions).** Not answered, so no existing check changes its rule:
  - GATHER-STEP keeps its 0.5. V29's ≤ 0.3 is carried by a new check, PLAN-GATHER-SPREAD, as a PROPOSAL.
  - CUT-LEAD and WINDOW-TEXTURE are expected to fail as in v07, by V16's and V20's design.
  - BAR-ONEBYONE is expected to fail as in v07: the gather is fast by design.
- **Also unchanged:** D-27 (15 s), D-28, D-25, D-23, D-20, D-17 and D-22. Shot A's face level stays at 0.8, and the
  beams' look is unchanged.
- **No paid generation.** Toggleops is still not connected (D-12).

## What changes (v07 → v08), and the check that proves each
The new checks are `v08_checks` in `scripts/plan_qc.py`. Each was run on v07 first
(`v07/qc/plan_qc_v08checks.md`, MEASURED) and fails there on the problem it was written for. One check is the
exception: PLAN-VP-MONO, amended below.

| | Problem in v07 (v07 report §5) | v08 | Proving check | v07 |
|---|---|---|---|---|
| **V28 (first)** | (a) The faces go in two frames: solid share 0.15 → 0.02, f140–142 (CONFIRMED). (b) The meeting point rises 9–16 px over f142–145 (PARTLY CONFIRMED; corrected below) | The faces turn clear over f131–143 (v07: f137–146) and dim from f135, dark at f144 (v07: f141 → f146). The lines beyond the mark's plane are revealed with them, from f128 to f142 (v07: f136–150). (b) needed no change in the scene (see below) | **PLAN-FACE-OUT**: largest one-frame drop of the solid-face share, f128–146, ≤ 0.04. **PLAN-VP-MONO**: the strands' meeting point never rises by more than 2 px, f136–162 | **0.087** (f140→141) ✘ / 1.9 (amended; 9.0 as first defined) |
| **V29** | The wall loses 38 % of its light at f186, and f191 loses 44 % | (a) Every wall strand still lit when the push starts (f184) is scheduled, not only those on screen at f196 (118 strands; v07: 44 scheduled, the rest defaulted to f186). (b) The out frames are front-loaded (`STRAND_GATHER_SHAPE` 4.5) over f185–194 (v07: linear in count over f186–192). The last eight and the lone gold strand are unchanged | **PLAN-GATHER-SPREAD**: largest one-frame drop of lit px ≤ 0.3, f180–198, while more than 3× the lone strand is lit | **0.44** (f191) ✘ |
| **V30** | The end spark holds at full for 3 frames, then cuts to black (both critics, twice) | It flares and fades: 0 → 20 → 60 → 24 → 8 → 0 over f348–353 (v07: held at 40 for f350–352). It still ends by f352, so the 8 black frames at the end stay | **PLAN-SPARK-FADE**: after its peak, the spark's lit px never drop by more than 0.6 of the peak in one frame | **1.0** (607 px → 0) ✘ |
| **V31** | The type fades as a block (both critics, two rounds) | The letters go out in the reverse of their arrival, inside the same exit: each fades over 3 f, 7 f between the first and the last (out f333 … f340) | **PLAN-LETTER-ORDER**: Spearman of each letter's arrival against its out frame (the plan's keys, which the scene keys exactly) ≤ −0.9 | **0** (all out at f339) ✘ |

**All the new limits are PROPOSALS.**

## Key-frame proofs (before the full render; `diag/`, MEASURED)
Each proof renders only the frames in question with `diag/variant.py`, which patches `micaf_plan` and runs the
unchanged `blocking_a.py`. `diag/composite.py` then splices the frames into v07's, so the full plan QC can run.

### V28: the crossing (f128–156)
| | FACE-OUT | VP-MONO (amended) | ENTRY-STEP (≤ 8) | FLOW (≥ 5) | CUT-LEAD (== 0) | WINDOW-TEXTURE (≥ 2) |
|---|---|---|---|---|---|---|
| v07 | 0.087 ✘ | 1.9 | 7.8 | 14.3 | 2 ✘ (f144–145) | 0.64 ✘ |
| A: faces f131–143, dim f135–144 (`xA`) | 0.036 | — | **17.13 ✘** (f141→142) | 15 | 3 ✘ | — |
| **B: A + depth revealed f128–142 (`xB`; chosen)** | **0.026** | **0.5** | **7.86** | **10.6** | 3 ✘ (f143–145) | 0.82 ✘ |

- **A alone opens the window on empty depth.** The faces are gone before the strands beyond the mark's plane are
  revealed, so f142 lights up in one step. B reveals the depth with the faces and passes.
- **Cost of B: CUT-LEAD gains one frame (f143).** There the cut's edge band is 220 against 232 outside it. The strands
  around it are at full while the rims fade over f141–146 (RIM_A, unchanged). Reported, not fixed: it is a check
  already failing by design (D-16).

### V28 (b): the meeting point's rise was in the measure (VERIFIED by a test)
- **First definition.** It zeroed near-white pixels (sat < 0.3, luma > 120) before the least-squares fit, to remove the
  white rims. It measured a 7.0 px rise on B (f143 → f144) and 9.0 on v07.
- **Test.** The same scenes were re-rendered over f136–146 with only the rims dark (`RIM_A` 0): B in `diag/xBr`, v07 in
  `diag/x07r`. With the rims dark, B rises 1.3 px. v07 rises 2.9 px, gradually over f137–143. Over f142–145, v07's
  point sits at 72.9, 72.2, 72.3 and 73.3 px: no rise (`diag/vp_mono_amend.md`).
- **Cause (VERIFIED).** Zeroing a rim's pixels draws two false edges along it, and those pull the fit. Widening the
  zeroed band by 1 px made it worse (B: 7.0 → 11.1 px; `diag/vp_dilate.py`; the exclusion trials are
  `diag/vp_excl.py`).
- **Amendment (made before the v08 render).** Gradient samples within 3 px of near-white pixels are now left out of the
  fit; no pixels are zeroed. `_tensor(Y, exclude=…)`; every other caller is unchanged. Against the rims-dark renders,
  the amended measure agrees within 1.0 px: B 0.5 vs 1.3, v07 1.9 vs 2.9.
- **This corrects the v07 report**, which called the 9 px strands-only rise PARTLY CONFIRMED. The erratum is in its §5.
  The critics' "rise" may be the rims' V and the closing window rather than the strands (INFERRED; the v08 critics are
  the test).

### V29: the gather (f180–198)
| Proof | Schedule | Lit px drops f185 → f194 (%) | GATHER-SPREAD | GATHER-STEP |
|---|---|---|---|---|
| v07 | 44 strands, linear, f186–192 | −38 at f186 … −44 at f191 | 0.44 ✘ | 0.46 |
| g1 | all 118, linear, f186–192 | −3, −9, −19, −20, −34, −50, −42 | 0.50 ✘ | 0.50 |
| g2 | concave by mistake (a = 2.5): 44 strands in f191 | … −73 at f192 | 0.73 ✘ | 0.73 ✘ |
| g3 | front-loaded a = 2, f186–192 | … −28, −27, −47, −41 | 0.47 ✘ | 0.47 |
| g4 | a = 3, f186–192 | … −28, −31, −44, −32 | 0.44 ✘ | 0.46 |
| g5 | a = 3, f185–192 | −11, −22, −17, −22, −29, −25, −41, −30 | 0.41 ✘ | 0.46 |
| g6 | a = 4.5, f185–192 | −14, −29, −27, −26, −30, −18, −42, −9 | 0.42 ✘ | 0.46 |
| **g7** | **a = 4.5, f185–194 (chosen)** | **−13, −22, −18, −21, −27, −22, −27, −19, −27, −38** | **0.38 ✘** | 0.46 |
| g8 | a = 4.5, f185–193.5 | −13, −23, −21, −19, −33, −13, −27, −21, −25, −36 | 0.36 ✘ | 0.46 |

- **Why the end stays steep.** On `diag/g6_189_192.png` the bulk's last strands are long, bright diagonals
  (OBSERVED). At f190, 5,294 px are lit in 8 components of 387–1,443 px (MEASURED), so one strand is roughly a tenth
  of the light (INFERRED: a component can hold more than one line). After that, the last eight go out one a frame (V25), and each is a large share of what is left.
- **I chose g7 over g8.** Its only frame over 30 % is f194, inside V25's one-a-frame tail; g8 has two (f189 and f194).
- **The report's "ease the push's cut of the near strands" was not built separately.** After the front-loading,
  only 1 of the 47 strands the push reaches still goes out at its cut (f192); the rest go out earlier
  (`diag/gather_order.txt`, from the scene's own log, added after the render).
- **V29 departs from the report's wording by 2 frames.** The report said "spread the wall's fade over f182–192"; the
  bulk now ends at f194. The lone gold strand is still alone over f196–198, and LONE-MOVE is unchanged (2.22).
- **GATHER-SPREAD is still expected to FAIL** at about 0.38 (f194). The 3×-lone-strand floor does not exclude the whole
  one-a-frame tail, because those strands are each larger than the lone strand at f198. That is a limit question for
  D-16, not something I change now.

### V30 and V31: the ending (f325–360; `diag/e1`)
- **SPARK-FADE 0.54 PASS.** Spark px: 59, 223, 706 (peak f350), 322, 44, 0. It rises over 2 frames and falls over 3
  (v07: 607 px held for f350–352, then 0). EXIT-BLACK is still 8 frames (f353–360).
- **LETTER-ORDER −1 PASS.** Out frames 340, 339, 338, 337, 336 (MICAF) and 339 … 333 (STUDIOS). On
  `diag/e1_330_353.png` the letters go right to left (OBSERVED).
- **Unchanged:** EXIT-LEN 1 and EXIT-HUE 1.

**A caution for the full QC.** Some checks take their frame windows from the plan (STRAND_FILL, FACE_LEVEL_A). On the
splices they measured v07's frames with v08's windows, so EMANATE-OUT (0.131 → 0.060) and FACE-SAT (3 → 4) changed
there although no v07 frame did. Only the full v08 render gives their real values.

## Files
- `scripts/micaf_plan.py`: the v08 block, after the v07 code. `scripts/blocking_a.py`: `STRAND_GATHER_ALL` (strands
  lit at the push's start, `on_c`) and `STRAND_GATHER_SHAPE` (the front-loaded schedule, never later than the push's
  cut). `scripts/plan_qc.py`: `v08_checks`, and `_tensor(Y, exclude=…)`.
- `diag/`: the proofs (`xA`, `xB`, `xBr`, `x07r`, `g1`–`g8`, `e1`), the splices (`c*`), `variant.py`, `composite.py`,
  `vp_mono_amend.py` and `.md`, and the sheets.
