# OFFICIAL TIPSY TV: Proof 02, "The Impossible Perspective", Director review package

Prepared on 22 Nov 2026 for the Director of STARBOY MOVIES, HOME MADE PRODUCTIONS and OFFICIAL TIPSY TV.
**Nothing here is approved.** Every item below is a proposal or evidence. Automated checks and AI critic notes are
evidence only, never approval. Your directive is kept verbatim in `notes/DIRECTOR_PROOF02_2026-11-21_verbatim.md`.
All paths are relative to `productions/tipsy_proof02/` unless they start with `productions/`.

Labels used throughout: **MEASURED** = a script's number; **OBSERVED** = seen in frames by me or a critic;
**INFERRED** = an explanation not yet tested. Frame numbers are global (144–311) unless marked "local" (1–168).

## 1. Watch first (normal speed, full screen)
| # | File | What it is |
|---|---|---|
| 1 | `review/v6c_lit_sound/review_with_sound_timing.mp4` | **Proposed version**: path v6c, lit (look 2), with the proposed sound timing |
| 2 | `review/v6c_clay/review.mp4` | the same move in neutral material (geometry first, as you asked) |
| 3 | `review/v6c_lit/compare.mp4`, `review/v6c_clay/compare.mp4` | v6c against v5, side by side |
| 4 | `review/v5_lit/compare.mp4`, `review/v5_clay/compare.mp4` | v5 against Proof 01 (Proof 01 kept unchanged in `productions/tipsy_pilot001/delivery/PROOF_01_V2/`) |
| 5 | `review/KEYFRAMES_v6c.png`, `review/KEYFRAMES_v5.png` | key frames, clay above lit, labelled by shot |

## 2. Deliverables (your list)
| # | Deliverable | Where | State |
|---|---|---|---|
| 1 | Three typography candidates | `brand/candidates/GATE_A_candidates_v4.png`, `metrics_v4.json`, `review/gateA_typography_critic/` | done; C2 proposed for the motion proof |
| 2 | Revised 3D geometry | `brand/candidates/C2_PRESTIGE_WIDE_REFINED/`, `stages/scout/geom_clay/GEOMETRY_CLAY_SHEET.png` | done; mesh_integrity PASS ×5 |
| 3 | Five-beat camera plan | `PLAN.md` (v6c at the top; v5 below) | done |
| 4 | Camera-path visualisation and statistics | `camera/v6c/PROOF_02_CAMERA_PATH_v6c.png`, `camera/v6c/camera_stats.json`; v5 under `camera/v5/` | done |
| 5 | 7 s clay | `stages/v6c/PROOF02_v6c_CLAY_7S_24FPS.mp4`; `stages/v5/PROOF02_v5_CLAY_7S_24FPS.mp4` | done (both paths) |
| 6 | 7 s lit | `stages/v6c/PROOF02_v6c_LIT_7S_24FPS.mp4`; `stages/v5/PROOF02_v5_LIT_7S_24FPS.mp4` | done (both paths) |
| 7 | Optional EffectCraft comparison | `stages/v6c/effectcraft_finish/TestC_side_by_side.mp4` (and v5's) with `testC_measures.json` | done (§6) |
| 8 | Keyframe contact sheet | `review/KEYFRAMES_v6c.png`, `review/KEYFRAMES_v5.png` | done |
| 9 | Reveal-timing and legibility analysis | §4 D; `stages/*/id/legibility.md`; `review/critics/`; `review/blind_kit/` | proxy and AI critics done; **human blind test not run** |
| 10 | Self-critical report | §5 | done |
| 11 | Director review package | this file | done |

Everything is preview resolution, 960x540, Cycles CPU. Nothing was rendered at final size, and no paid generation
was used.

## 3. What changed after the first 7 s render (v5 → v6c)
The v5 clay was reviewed before anything was shown to you, and it failed one of your own conditions:
- **Shot 02 became "one featureless slab".** A zero-context critic wrote "one light plane fills about 85–90 % of the
  frame (f43–55)… This reads as one featureless slab, not a canyon. Severity: blocks." MEASURED: the largest
  featureless region was 62–75 % of the frame at 186–198.
- The pull-back after the crossbar was fast.
- The word shrank 17 % after it was complete.
- The lit critic called the front-light reveal "closer to a fast fade or switch than a restrained reveal".

**Path v6c** keeps your five beats and v5's Shot 01, and changes the rest. Path numbers come from the plans;
picture numbers from the rendered 7 s files:

| MEASURED | v5 | v6c |
|---|---|---|
| Peak view rotation | 20.0°/s | 20.6°/s |
| Rotation in the recognition window (266–278) | 8.0°/s, 14.2°/s² | 9.5°/s, 14.3°/s² |
| Fastest pull-back (distance to the fronts, log-rate) | 1.68/s | 1.36/s |
| Word size change after all letters are in frame | −17.4 % | −7.1 % |
| Proxy first full-word frame (LEG-FIRST) | f267 | f269 |
| Partial readings before f240 (LEG-EARLY-PARTIAL) | 3 (WARN) | 0 |
| Closest approach to a letter | 7.0 m | 9.2 m |
| Shot 02 largest featureless region, 7 s clay, every frame 173–203 | mean 0.54, max 0.77 | mean 0.48, max 0.62 |
| Front L* across the reveal (`stages/*/qc/lit_measure_lit.json`) | 10 (256) → 55 (262) → 80 (268) | 10 (256) → 15 (262) → 30 (266) → 51 (270) → 75 (276) → 85 (284) |
| Whole-frame clipped pixels under the crossbar (229–240), max | 3.1 % | 1.7 % |

Look 2 is the front light rising over 250–290 instead of 256–268, from a slightly warmer source, with a lower gold
peak. The v6c lit critic: the fronts brighten "with no one-frame step, so it is not a switch".

## 4. Gates A–F
**A: Typography.**
- Three upright candidates (A logo-proportioned, B monument grotesk, C prestige wide).
- The refined C2 is used for the motion proof. MEASURED:
  - stem angle ≤ 0.09°;
  - flat tops and bases within 0.0003 H;
  - I stem 0.215 H;
  - front gaps T–I 0.100 H, I–P 0.128 H, P–S 0.057 H, S–Y −0.033 H;
  - P counter 0.102 H².
- The zero-context critic ranked C, then A, then B as a monumental title. Its fixes went into C2.
- In the v6c hero the lit critic OBSERVED that the I–P gap "looks wider than P–S and S–Y" at strip size. That
  matches the measured front gaps. Changing it is a proportion change, so it is yours (D-P2-9).
- **The approved italic logo is unchanged.** Replacing it needs your approval.

**B: Architectural depth.**
- Geometry: 0.5 H (10 m) deep letters with a 0.6 m rounded rim on every letter. mesh_integrity PASS on all five.
- v5 Shot 02 failed (§3).
- In the v6c lit the critic OBSERVED "real parallax across 2–3 planes" (local 42–60: a near dark slab holds while lit
  faces slide behind it). It also saw that the near slab "is flat and has no surface detail, filling about 35 % of
  the frame", "no glowing opening", and "a corridor, not a canyon receding toward light".
- MEASURED in clay: the featureless region fell modestly (table in §3). That proxy merges same-shade clay surfaces
  across soft bevels, so it understates the separation the lit look gives.

**C: Camera.**
- camera_qc PASS for v5 and v6c: no acceleration, jerk or angular kicks in the plans. Warnings: CAM-CROSSING
  2.6–2.7 s and PARALLAX-CROSSING ~1.1 s.
- Lens study (`camera/lens_study/LENS_STUDY.md`): 35 mm fixed, no focal-length change. At the hero the front
  proportions are identical at 35/40/50 mm. The lens only changes how much side wall shows: 0.30 / 0.27 / 0.24 of
  the front area.
- **Rotation through Shots 03–04 peaks at ~20°/s**, far above the 7.8°/s "7-second pan" guide. It has to be judged
  at normal speed.
- Both v6c critics flagged local f96→97 (global 239→240) as the largest step. **It is not a pop.** MEASURED from the
  plan, the T's projected height falls 4.5, 4.6, 4.7, 4.8, 4.9, 5.0 % per frame through 236–243. The two strip images
  meet at that frame pair. It is, however, the fastest part of the pull-back (~5 % size change per frame).
- Pixel motion warnings (video_motion): VID-PAN-SPEED 40.4 (clay) and 39.8 (lit) against a 14.3 %W/s rule of thumb.
  VID-PAN-KICK lit at 169, 173, 224, 225, 255. The plan has no kink at those frames (camera_qc), so they are INFERRED
  to be estimator failures on smooth surfaces.

**D: Reveal timing.**
- Geometric proxy (`stages/*/id/legibility.md`):
  - v5: T 236, TI 238, TIP 246, TIPS 257, TIPSY 267;
  - v6c: T 241, TI 242, TIP 249, TIPS 259, TIPSY 269.
- v6c critics (OBSERVED, strips at thumbnail size, ±2 frames):

  | Reading | v6c clay critic | v6c lit critic |
  |---|---|---|
  | T alone | 236–239 | 228–239 |
  | "TII" (the P's stem reads as a second I) | 240–244 | 240–244 |
  | "TIF" (the P's bowl cropped) | 245–251 | 245–251 |
  | "TIP" | 252–255 | 252–255 |
  | "TIPS" (a real word) | 255–267 | 256–269 |
  | **Whole word first** | **~268–270** | **270** (11.25 s) |

- The proxy (269) and both critics agree within about one frame.
- The AI "blind" viewer on v5 **was not blind** (it had seen the title in the project context). Its letter notes
  are in `review/critics/v5_clay_blind_viewer.md`.
- **The human blind test you asked for has not been run.** Kit: `review/blind_kit/` with neutral numbered videos
  `sequence_A` (v5 clay), `B` (v5 lit), `C` (v6c clay) and `D` (v6c lit), `PROTOCOL.md` and `responses.csv`.

**E: Material and light separation** (v6c lit, `stages/v6c/qc/lit_measure_lit.json`).
- MEASURED front L*:
  - Shots 01–03: 24–25;
  - while the word builds: 12 → 10 (246–256);
  - reveal: 15 (262), 30 (266), 51 (270), 75 (276), 85 (284);
  - hero: 86.4, ΔL* 82 against the surround, 2.1 % of front pixels clipped (v5: 88.5, 84, 3.3 %).
- The lit critic OBSERVED:
  - Shots 01–03: warm satin bronze; thin bright bevel lines separate fronts from sides well; the background separates
    mostly by hue, not brightness; the upper half of these frames is muddy;
  - the light pool near clipping at local 43–60 and the crossbar underside at local 86–96 (MEASURED whole-frame
    clipping there: max 1.35 % and 1.67 %);
  - Shot 04: "dark grey-brown fronts against near-black navy… the letters read only through bevel rims and lit side
    walls", and "the darkest frame of the shot (local 117) falls in the middle of the reveal";
  - Shot 05: bright silver-white fronts with chrome bevels, and "the material changes from warm bronze to cool
    chrome, which is a continuity issue";
  - the hero (INFERRED by the critic) "reads as a chrome sports or broadcast logotype more than a monumental cinematic
    title"; the v5 lit critic said the same.

**F: Normal speed with sound timing.**
- `review/v6c_lit_sound/` and `review/v6c_clay_sound/` (cues `review/sound/cues_v6c.json`); v5's are under `review/v5_*_sound/`.
- The guide is synthesized (no recording, no existing music). v6c: EBU R128 −23.0 LUFS, sample peak −12.1 dBFS
  (MEASURED, media PASS).
- The hit is on f269, the proxy's first full-word frame. That is also where the fronts pass L* 50. The hit, the
  light and the completed word therefore land together. INFERRED: this may read as a "lights on" sting; judge it at
  normal speed and re-time it after the human blind test.
- Nobody has listened to it critically yet.

## 5. Self-critical report (what is weak, most serious first)
1. **The word is read left to right, not discovered.** Both v6c critics name this as the single most important
   problem: "T, TII, TIF, TIP, TIPS" at the shot's peak speed, with the whole word only at 270.
   - With five complete letters standing in one plane, any camera closer than ~4.3 H crops the word, so cropping
     decides the reading order.
   - v6c chooses T first and whole (never "PSY long before the T"). But "TIF" and the real word "TIPS" are readable
     for about half a second. That is not your "one coherent discovery", and more tuning of this path will not
     change it (D-P2-3).
2. **The hero reads as a chrome logotype, not a monument** (two lit critics, INFERRED). Fronts are silver-white and
   frontally lit, while the side walls and the build are warm bronze: a material change across the shot (OBSERVED).
3. **The word builds in the dark.** This is look 2's trade-off: the switch is gone, but the fronts stay at L* 10–15
   until 262, and the darkest frames (MEASURED mean frame luma 26–32 at 255–266, against v5's 28–52) fall
   mid-build. The letters read only through rims and side walls. The full brightening then coincides with
   recognition.
4. **Letters touch in silhouette at the hero** (MEASURED, `scripts/silhouette_gaps.py`, whole extruded silhouettes,
   960 px):
   - T–I 0 px, I–P 8.0 px, P–S 9.0 px, S–Y 0 px (v5: 0 / 8.5 / 8.5 / 0.6);
   - the T bar's 10 m end face reaches the I, so the clay critic saw a "1"-like flag ("T1PSY"); the lit critic read a
     plain I at the hero but a flag at local 97–101;
   - only material tone separates them.
   - Options:
     - rely on the look;
     - widen T–I to ~0.136 H and S–Y (a proportion change, so your approval);
     - a longer hero lens;
     - shallower letters.
5. **Rotation is ~20°/s in Shots 03–04.** It is spread rather than stacked at the reveal (8–10°/s in the recognition
   window), but it is fast.
6. **Shot 02 is improved, not solved.** There is real parallax across 2–3 planes (lit critic), but one flat dark
   slab holds ~35 % of the frame. The clay still shows a near-uniform plane at 176–189. "A distant opening emits
   soft golden light" is not there: gold lights the walls; no aperture glows ahead.
7. **An apparent stall at ~213–230.**
   - Both v6c critics saw a near-hold before the crossbar turn, then "a stop followed by a surge".
   - MEASURED in the plan, the camera is not stopped there: the view turns at 18–19°/s while it translates slowly
     (0.37–0.40 H/s; the pull-back later reaches 3.1 H/s at 256).
   - MEASURED image change is low (0.007–0.014 per frame in clay).
   - INFERRED: large uniform surfaces fill the frame, so the turn barely shows.
8. **Shot 01 is nearly static** (critics: "almost a still"; view rotation ≤ 3°/s).
9. **Render noise:** the v5 lit critic saw grain at v5 local 61–64 (48 spp with denoise). The v6c lit critic did not
   report it.
10. **Nobody independent has watched it.** The AI critics read strips; they cannot play video, and the AI "blind"
    viewer was contaminated.

## 6. EffectCraft (optional; Blender remains the source)
The same restrained finish ran on both lit versions: Curves (face lift, warm mids, highlight roll-off) plus
Vignette 12. No glow, flare, grain or text. MEASURED (`stages/*/effectcraft_finish/testC_measures.json`):

| | v5 lit | v6c lit |
|---|---|---|
| Identity comp against the Blender frames (mean difference) | 0.0 | 0.0 |
| Clipped pixels, worst frame | 3.4 % → 0.55 % | 1.9 % → 0.58 % |
| Letter-face luma | 184 → 196 | 181 → 194 |
| Letter-face warmth (b*) | 12.0 → 14.0 | 13.0 → 15.1 |
| Navy drift (ΔE2000 mean) | 1.4 | 1.4 |
| Per-frame change correlation (added flicker if low) | 0.9995 | 0.9996 |

- OBSERVED: a subtle change. It does not hide or alter lettering, camera or geometry.
- My view: it is a small, legitimate finishing gain. It fixes nothing in §5, so it is not needed to judge the proof.

## 7. What was run, and the cost
| Render (960x540, Cycles CPU, `nice -n 19`) | Total | Median per frame |
|---|---|---|
| v5 clay (24 spp, motion blur) | 2274 s | 11.9 s |
| v5 lit (48 spp) | 4402 s | 24.3 s |
| v6c clay | 2628 s | 14.1 s |
| v6c lit (look 2) | 3066 s | 14.9 s |

- Why v6c lit is faster per frame than v5 lit was not investigated.
- QC recorded in `gates.json` (motion stage): camera_qc, legibility, media and video_motion for v5 and v6c, all PASS
  with the warnings above. Five critic notes are recorded as evidence.
- **No stage has your approval.** The look-dev and final stages cannot start.

## 8. Decisions that are yours
| ID | Decision | Proposal (not a decision) |
|---|---|---|
| D-P2-1 | Letterforms for the motion proof | C2 PRESTIGE WIDE REFINED. The approved italic logo stays unchanged unless you approve otherwise |
| D-P2-2 | Camera path | v6c (a smaller size change after recognition, a gentler pull-back, Shot 02 improved but not solved); v5 kept for comparison |
| D-P2-3 | The reading build (coplanar limit) | (a) accept the T-first build; or (b) a study of letters at different depths that align only from the hero view, which matches "the separate architectural masses begin to align in perspective" more literally. (b) changes the letters' arrangement in every frame except the hero, so it needs your view first |
| D-P2-4 | Lens | 35 mm fixed |
| D-P2-5 | Look | Look 2 for this proof. If you agree with the critics, a look-dev round: one material family from start to hero (not bronze to chrome); some front light during the build so the word is not built in the dark; a raking, warmer hero key |
| D-P2-6 | Sound hit frame | after the human blind test |
| D-P2-7 | EffectCraft finish | optional; small gain |
| D-P2-8 | Human blind test | who and when; the kit is ready (sequences A–D) |
| D-P2-9 | Spacing at the hero: T–I and S–Y touch in silhouette; I–P looks wide | rely on the material for now; adjusting T–I, I–P and S–Y is a proportion change and needs your approval |
| D-P2-10 | Next stage | a further motion round (D-P2-3) or look-dev stills (D-P2-5). A final render only with your recorded approval |

Approval is recorded only from your own words:
`python3 .claude/skills/film-quality-production/scripts/gate.py approve productions/tipsy_proof02 STAGE --quote "<your words>" --source "<where you said it>"`
