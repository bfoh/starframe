# Test C: proposed hybrid composite for H01 (PLAN ONLY: nothing generated, nothing authorised)

Goal (the Director's words): "A proposed hybrid composite using exact Blender typography and selected Seedance
environmental or atmospheric elements."

## Inputs
| Layer | Source | Class |
|---|---|---|
| Plate | ONE Seedance task, preferably B1 edit of `kit/H01_v1/04_camera_guide.mp4` (else B3 first + last frame), 1280x720, about 5 s, silent | environmental |
| Letters (sides, bevels) | `stages/testA_beauty_v1/` through `kit/H01_v1/06_masks/letters/` | creative |
| Letter fronts | `stages/testA_beauty_v1/` through `kit/H01_v1/06_masks/identity/` | identity-critical |
| Depth | `stages/testA_id_v1/depth/` (16-bit, 5–600 m linear) | for atmosphere ordering |

## What Seedance contributes, and what it does not
| Seedance may contribute | Never taken from Seedance |
|---|---|
| sky (blue hour, slow high cloud, faint warm horizon glow) | any pixel inside the identity mask |
| plaza surface (stone, veining, wetness) | letter shapes, count, spacing, proportions |
| distant ground haze | brand colours on the letter fronts |
| overall light quality within the stated direction (key front-left, red rim back-left, gold rim back-right) | the camera path: if the plate's camera differs (HQ-CAMERA FAIL), the plate is rejected, because Blender letters would slide on it |

## Steps (each measured)
1. **Download** the generated clip at once into `seedance/out/` (URL valid 24 h). Run `media_inspect`.
2. **Plate QC:**
   `hybrid_qc.py --blender stages/testA_beauty_v1 --generated seedance/out/<task>.mp4 --identity-masks kit/H01_v1/06_masks/identity --out qc/hybrid_plate --sbs`
   - HQ-CAMERA must PASS, or the plate does not register.
   - HQ-IDENTITY is expected to fail on a raw plate; that is why step 3 exists.
3. **Composite:**
   `composite_identity.py --plate … --blender stages/testA_beauty_v1 --identity-masks …/identity --letters-masks …/letters --layer letters --match-creative --out stages/testC_composite --mp4`
   - The whole letters come from Blender.
   - The sides are gain-matched 0.85–1.15 to the plate.
   - The fronts are exact (COMP-IDENTITY-EXACT).
4. **Reflections.** This step is **open: not yet built.**
   - The plaza's reflection of the letters is a mirror image of the wordmark, so a model may draw it wrong.
   - Proposal:
     1. render a Blender reflection-only pass (letters as holdout, floor glossy only);
     2. replace the plate's floor inside the mirrored letters zone with it, feathered 6 px;
     3. measure with HQ-IDENTITY on the mirrored mask.
   - Until it is built, the composite keeps the plate's floor and the reflection is judged by eye.
5. **Finish in EffectCraft** (`effectcraft-motion-compositor`): one grade over the whole frame, about 2 % grain, no glow
   on identity edges. Save the `.ecproj`.
6. **QC the composite:**
   - run `hybrid_qc.py` on the composite (HQ-IDENTITY must PASS);
   - build `review_pack.py --compare` against Test A;
   - run zero-context critics.
7. **Director** compares Test A against Test C at normal speed and decides whether it is "actual aesthetic
   improvement".

## Rehearsed without Seedance (22 Nov 2026)
- Steps 2, 3 and 6 were run on a **SIMULATED** plate (`stages/sim_plate_v1/`, `scripts/simulate_plate.py`): the Test A
  frames warped by a 2.5 px breathing field and regraded.
- That proves the tools catch letter drift and restore the exact letters on real pilot frames.
- It says nothing about Seedance's quality. Results are in `review/DIRECTOR_CHECKPOINT_H01.md`.
