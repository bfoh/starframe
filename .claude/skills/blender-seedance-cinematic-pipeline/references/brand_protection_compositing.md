# Brand protection and compositing plan

## What Seedance may touch
| Layer | Seedance | How it reaches the final frame |
|---|---|---|
| Identity-critical (letter/emblem fronts, lock-up framing, approved colours) | **never authoritative.** It may appear in the generated plate, but its pixels are always replaced | `composite_identity.py --layer identity` (alpha = the Blender mask; core pixels exact) |
| Creative (sides, bevels, materials) | may enhance, under "keep unchanged" prompt rules | Blender letters with `--layer letters`; optional `--match-creative` gain 0.85–1.15 on sides only |
| Environmental (sky, atmosphere, floor, distance) | may generate and enhance | taken from the generated plate |

## Prompt rules
- Every task lists the brand geometry under "Keep exactly", and "Do not" includes:
  - redesign, re-letter, add or remove letters;
  - change proportions, spacing or colours;
  - add text or logos;
  - warp, melt or morph objects;
  - cuts;
  - camera-path changes.
- `07_identity_reference.png` and the client's logo are **never** sent to the model as a reference to redraw.
- The model is told what to keep, then the kept pixels are replaced anyway. Trust the composite, not the prompt.

## Composite order
1. **Plate:** the generated clip, scaled to the kit size. Its length must match within 0.4 s (HQ-LENGTH), or it is
   re-timed only by dropping or duplicating frames, never by warping identity.
2. **Clean ring** (`--clean-ring PX`, default **0 = off; EXPERIMENTAL, not validated**): refill the plate in a
   PX-wide ring outside the letters from the plate's own surroundings.
   - The problem it targets is real: a generated plate draws its own letters, and wherever they drift past the exact
     Blender outline their edges stay visible as fringes (OBSERVED on the TIPSY simulated plate, f43).
   - **It made things worse on the TIPSY pilot** (22 Nov 2026, simulated plate, MEASURED): outline drift worst-frame
     p95 was 1.86 px without a ring (v2) and 3.54 px with a 6 px ring (v3). The ring also wipes Blender's own bevel
     glints and blur trails that extend past the 50 % mask.
   - Correction: an earlier version of this page said the ring was "VERIFIED" (1.53 → 0.15 px). That test refilled
     the ring with Blender's own pixels, so it was circular. See `productions/tipsy_hybrid01/review/SIM_COMPOSITE_VALIDATION.md`.
   - Untested alternatives for the fringe: a letter-free plate, a guide with neutral holdout letters, a denoised
     motion-blur alpha (`--alpha`), and slower letter-edge motion.
3. **Letters layer** (optional): the Blender beauty through `06_masks/letters`, with creative gain matched to the
   plate's local level.
4. **Identity layer:** the Blender beauty through `06_masks/identity`.
   - The core is exact (COMP-IDENTITY-EXACT).
   - The feather crosses only the 1–2 px edge.
5. **Contact and occlusion:** where the generated plate puts atmosphere in front of the letters, use the depth pass
   (16-bit) to decide what may overlay them. Default: nothing overlays identity pixels.
6. **Finishing in EffectCraft** (`effectcraft-motion-compositor`):
   - import the composite and the masks as straight-alpha PNG sequences;
   - grade, restrained glow (never on identity edges) and grain;
   - keep the `.ecproj` editable;
   - keep every source untouched.

A composite passes only when `hybrid_qc` on the composite gives HQ-IDENTITY PASS (outline drift ≤ 0.5 px) as well as
COMP-IDENTITY-EXACT.

## When the composite cannot save a shot (reject the generation)
- The generated camera differs from the guide (HQ-CAMERA FAIL). The plate no longer registers with the Blender
  letters, so the letters would slide on the set.
- The generated light contradicts the letters, for example a sun from the opposite side. Look for HQ-LIGHT-CONT WARN
  plus a visual check.
- The plate occludes or reflects the letters in a way the Blender layer cannot reproduce.
