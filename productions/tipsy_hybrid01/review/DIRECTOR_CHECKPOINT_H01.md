# Director checkpoint H01: TIPSY Hybrid Pilot 01 (22 Nov 2026)

**Nothing here is approved.** No Seedance generation has been run, and no TIPSY material has left this computer. The
kit is a DRAFT. The decisions below are yours alone, and each one changes what happens next.

## Watch first (normal speed)
| What | File |
|---|---|
| **Test A**, Blender only, 5 s (12 spp + denoise, motion blur) | `review/testA_v1/review.mp4` |
| Three hero keyframes (96 spp): opening f1, hero f40, ending f120 | `kit/H01_v2/01_opening.png`, `03_hero.png`, `02_ending.png` |
| The camera-guide video Seedance would receive (B1/B2) | `kit/H01_v2/04_camera_guide.mp4` |
| Rehearsal, not Seedance: Blender \| simulated drifting plate | `qc/hybrid_sim_plate_v2_sbs.mp4` |
| Rehearsal, not Seedance: Blender \| composite repaired from that plate | `qc/hybrid_sim_composite_v2_sbs.mp4` (best measured; v3, listed here earlier, measured worse: see `review/SIM_COMPOSITE_VALIDATION.md`) |

## Test A: what was measured
| Check | Result | Value | Note |
|---|---|---|---|
| camera_qc: kicks, roll, eased start and end | PASS | 0 kicks; roll 0.00002°; start 0.0004, end 0 | `qc/camera_qc_v1.md` |
| CAM-CROSSING | WARN | 1.85 s per frame width (rule of thumb ≥ 7 s) | the move is fast for a 5 s shot |
| VID-PAN-SPEED / VID-PAN-KICK | WARN / WARN | 25.4 %W/s; one speed change at f28 | camera path has no kick (CAM-* PASS). The f28 change is in the image motion; cause not verified |
| VID-JITTER, VID-POPS | PASS | 0, none | |
| **Lock-up = exact C2 wordmark** (f120 front faces vs C2 outlines projected through the same camera) | IoU **0.9918** PASS; precision 0.9963, recall 0.9954 PASS; boundary p95 **1.00 px = 0.53 %** FAIL (rule ≤ 0.5 % = 0.94 px) | `qc/sil_target_35mm_d0.6.md` | at 188 px letter height, the rule is finer than one pixel. At 56 mm (299 px) the same geometry gives boundary 0.33 % PASS (`qc/sil_target_56mm_d0.6.md`) |
| Render cost | — | beauty 120 frames 27.8 min (median 14.0 s/frame); ID + depth 3.5 min; keyframes 50 s each | Cycles CPU, nice 19 |

**Gate record:** `gate.py record-qc … motion` = **FAIL**, because of that boundary item.

**Process deviation to disclose.** I went from 480x270 probes straight to 1280x720 for Test A and the kit, because
Seedance needs 720p inputs. The studio's 320x180 blocking proof and your blocking approval were not done first.
Nothing was rendered at or above 1920/1080.

**Critic and my own read** (`review/testA_v1/CRITIC_NOTES.md`, recorded; evidence only):
- The critic's main point, that the end view is off frontal, is **not supported**. The ID pass shows the symmetric
  side pattern of a centred frontal camera.
- **The end frame is weak** (critic and my OBSERVED read of f120 agree):
  - a hard floor/sky line runs through the lower half of the letters;
  - red and gold floor washes are brighter than the sky;
  - the top third is empty;
  - the hold is the darkest, flattest moment of the shot.
- **Mid-move (f49–60):** a near-clipped floor glare is the brightest thing in frame while the word is revealed.
- **Opening:** it is the T's crossbar from below with no ground, not "the foot of the T". f1–10 barely moves.
- **My recommendation:** the move and the identity hold; the **look of the hold** is the first thing to revise. A
  candidate revision for your H-2 notes is to lift the camera or lower the horizon so the line clears the letters,
  light the fronts for the hold rather than for the oblique middle, and tame the floor glare.

## Hybrid tooling rehearsal (MEASURED on the real pilot frames, with a SIMULATED plate, not Seedance)
- **What the simulated plate is:** the Test A frames, with the letters made to "breathe" by 2.5 px and the
  environment regraded (`scripts/simulate_plate.py`).
- **Raw plate:** `hybrid_qc` → HQ-IDENTITY **FAIL**, outline drift worst-frame p95 **4.6 px** (values above about 3 px
  are capped by the ±3.5 px search). HQ-CAMERA PASS 0.011 %W. HQ-IDENTITY-TONE WARN 0.084.
- **Composite v2 (letters from Blender, no ring):** COMP-IDENTITY-EXACT PASS (0 difference) but HQ-IDENTITY **FAIL
  1.86 px**.
  - Cause (OBSERVED at f43, INFERRED as the main one): the plate's own drifted letters fringe out past the exact
    Blender outline.
  - **Correction (22 Nov 2026):** this checkpoint first said a "clean ring" fix was VERIFIED (1.53 → 0.15 px). That
    test was circular (it refilled the ring with Blender's own pixels).
- **Composite v3** (6 px clean ring): HQ-IDENTITY **3.54 px FAIL, worse than v2**. The ring also wipes Blender's own
  edge light. v4 (soft motion-blur alpha): 2.47 px FAIL. Full results, remaining contamination, tracking limits and
  colour mismatches: `review/SIM_COMPOSITE_VALIDATION.md`.
- **Two of my own tool defects were found and fixed this round** (both recorded as lessons):
  - the first identity check (shape IoU) passed the 2.5 px breathing plate;
  - the first lock-up silhouette compared against the wrong plane (front face, not bevel depth) and gave a false
    0.944.
- **Skill tests:** see `docs/TEST_RESULTS_blender-seedance.md` (re-run 22 Nov 2026 after the tool changes).

## Proposed Seedance task (not submitted)
`seedance/H01_v3/SEEDANCE_TASK.md` holds the prompt, references, unchanged / allowed / forbidden lists and the exact
arguments. Prices are estimates: the token formula is measured, but the USD rates are third-party and UNVERIFIED.

| Mode | What Seedance gets | Est. tokens | Est. USD | Blocker | Can it give a Test C plate? |
|---|---|---|---|---|---|
| **B1 edit** (recommended) | the 5 s camera-guide video + hero still | 217,800 | ≈ 1.39 | the guide must be at a public URL or BytePlus asset (H-5) | likely; this is the only mode built to keep our camera |
| B2 reference | same inputs; new video "following" the guide | 217,800 | ≈ 1.39 | same | uncertain |
| B3 first + last frame | opening + ending stills | 108,900 | ≈ 1.17 | the stills (with TIPSY) still go to BytePlus | unlikely (INFERRED): the camera between the frames is the model's own, so the Blender letters will not register |

At 1080p, cost is ×2.25, and the output is 1920 wide, which is gated.

## Decisions for the Director
| # | Question | Options |
|---|---|---|
| H-1 | Is **C2 PRESTIGE WIDE REFINED** (Proof 02, D-P3-2 still open) "the exact approved upright TIPSY geometry"? | yes / name another / revise |
| H-2 | Do you approve the **three keyframes** and the **motion blocking** of Test A, or what must change? | approve / revise with notes |
| H-3 | Do you approve **kit H01_v2** as the Seedance reference (only after H-1 and H-2)? | approve / rebuild after changes |
| H-4 | Which **mode** for the single generation? | B1 (recommended) / B2 / B3 / none yet |
| H-5 | May TIPSY material leave the studio? B1/B2 need the 5 s guide video at a public URL or BytePlus asset; B3 sends two stills. Where, for how long, who can read it? | allow (state where and for how long) / allow only an identity-free guide (letters as grey blocks) / no |
| H-6 | **Spending:** one task, cap in USD. | e.g. "one B1 task, 720p, 5 s, no audio, max USD 2" / not now |
| H-7 | **Resolution:** 720p (inside the current limit) or 1080p (1920 wide: needs your recorded approval, and costs ×2.25)? | 720p / 1080p |

After your words on H-4 to H-6, they are recorded with `tools/authorize_paid.py`. The hook still asks before the call,
exactly one task is submitted, and it is downloaded at once and measured with `hybrid_qc` and the composite. Nothing
else runs automatically.
