---
name: blender-seedance-cinematic-pipeline
description: STARFRAME's hybrid production workflow (Director, 22 Nov 2026) - build authoritative assets and stage the shot in Blender, prove the camera and light cheaply, export a standard per-shot reference kit (opening, ending, hero, camera-guide video, beauty pass, identity/creative/set masks, depth, identity reference, rights), prepare a validated and costed Seedance task (edit, reference-to-video or first/last frame) WITHOUT submitting it, then measure generated footage against the Blender proof (camera, identity, flicker, light) and composite the exact Blender identity pixels back (EffectCraft for finishing). Use when a shot should combine Blender precision with Seedance generation, when preparing anything for Seedance, or when checking or repairing generated footage. Never use it to let a model redraw a logo or typography, and never submit a paid task without the Director's recorded authorisation.
---

# Blender -> Seedance -> EffectCraft -> COOK (STARFRAME)

> "Blender guarantees precision. Seedance contributes cinematic generation. EffectCraft provides finishing and
> compositing. COOK verifies the work. The Director decides whether the result is genuinely beautiful." (Director,
> 22 Nov 2026)

This skill adds the generation bridge; it replaces nothing. Geometry, camera, light, motion and finishing stay in
the existing skills, and every stage still ends at a Director gate.

## The pipeline (one shot at a time)
| # | Stage | Who / which skill | Output | Gate |
|---|---|---|---|---|
| 1 | Brief, asset list, rights | `cinematic-director` agent, this skill's `templates/rights_template.json` | BRIEF.md, PLAN.md, rights.json with each asset classed identity-critical / creative / environmental | — |
| 2 | Authoritative assets | `studio-identity-typography` (trace ≥ 0.99, logo_to_3d), `3d-modeling-materials` | exact Blender models; silhouette_compare on the lock-up | identity PASS |
| 3 | Scene, camera, light, timing | `cinematography`, `animation-motion`, `cinematic-lighting-vfx` | blocking/motion proof, camera_qc, light_qc | **Director: keyframes + blocking** |
| 4 | Hero keyframes | `cinematic-lighting-vfx` (look-dev stills) | 3 stills at the kit size | (same gate) |
| 5 | Reference kit | `scripts/build_kit.py` | `KIT/` 01–07 + manifest + KIT_CHECK | **Director: kit approved** |
| 6 | Seedance task (prepared, not sent) | `scripts/seedance_task.py`, `seedance_caps.py` | task_plan.json, SEEDANCE_TASK.md (prompt, references, protected/allowed/forbidden, cost per mode) | **Director: mode, cap in USD, hosting; `tools/authorize_paid.py`** |
| 7 | One generation | `byteplus-seedance` MCP (`seedance_create_video` → `wait` → `download` at once) | generated.mp4 in the production | hook asks before the call |
| 8 | Technical QC | `scripts/hybrid_qc.py` (+ `film-quality-production` media/video_motion) | HQ-* checks, side-by-side | — |
| 9 | Precision composite | `scripts/composite_identity.py`, then `effectcraft-motion-compositor` for finishing | composite with the exact Blender identity | COMP-IDENTITY-EXACT PASS |
| 10 | Normal-speed review | `film-quality-production` review_pack, `zero-context-critic`; COOK's loop | review.mp4, compare.mp4, critic notes | **Director decides** |

## Commands
```
# 5. kit (system python 3 + ffmpeg; renders at the Seedance output size, e.g. 1280x720)
python3 scripts/build_kit.py --plan STAGE/plan.json --beauty STAGE_BEAUTY --id STAGE_ID --depth STAGE_ID/depth \
  --keyframes KEYS --opening 1 --ending 120 --hero 40 --identity-asset WORD.json --rights rights.json --out KIT
# 6. task plan (never submits)
python3 scripts/seedance_task.py --spec shot_spec.json --kit KIT --out SEEDANCE [--video-url https://…]
# 8. QC generated vs Blender
python3 scripts/hybrid_qc.py --blender STAGE_BEAUTY --generated generated.mp4 --identity-masks KIT/06_masks/identity --out QC/h --sbs
# 9. composite exact identity over the generated plate
python3 scripts/composite_identity.py --plate generated.mp4 --blender STAGE_BEAUTY --identity-masks KIT/06_masks/identity \
  [--letters-masks KIT/06_masks/letters --layer letters --match-creative] --out COMP --mp4
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Rules this skill enforces or assumes
- **No paid generation without the Director's recorded words** for that job (CLAUDE.md rule 2). The scripts never
  call BytePlus; the hook denies `seedance_create_video` without `authorizations/paid_generation.json`.
- **One task at a time.** No batches, no automatic retries. Seedance 2.5 has no seed, so a result cannot be reproduced.
  The result is downloaded at once: URLs expire in 24 h.
- **Identity-critical pixels never come from a model.** The identity mask (letter/emblem fronts) is composited from
  the Blender render, and COMP-IDENTITY-EXACT checks this to the 8-bit value. `07_identity_reference.png` is never sent.
- **Our connection takes reference video only as a public URL or `asset://` ID.** Hosting client renders outside is
  the Director's decision; until then only first/last-frame tasks (B3) are possible
  (docs/SEEDANCE_CAPABILITY_REPORT.md).
- **Kit size = generation size** (1280x720 for 720p 16:9), so masks register pixel for pixel. Nothing ≥ 1920 or
  ≥ 1080 without recorded approval, so 1080p generation also needs it.
- **Draft kits say DRAFT** in manifest.json and seedance_task marks every mode `ready: false` until the kit status
  reads APPROVED (set only after the Director's words are recorded with gate.py).
- **Measured is not beautiful.** hybrid_qc's PASS means the generated clip did not measurably break the proof.
  Composition, plausibility, story and "actual aesthetic improvement" are judged at normal speed. Reject results that
  look better as stills but worse in motion.

## References
- `references/workflow.md`: stage-by-stage detail, the input shapes (B1/B2/B3) and when to use each.
- `references/reference_kit_spec.md`: the kit's files, sizes, colour management, asset classes and rights.
- `references/brand_protection_compositing.md`: what Seedance may and may not touch, and the composite plan.
- `references/qc_checklist.md`: the Director's 10 checks, split into measured and judged.
- `docs/SEEDANCE_CAPABILITY_REPORT.md`: verified capability matrix and costs (22 Nov 2026).

## Reproducible examples
- `tests/test_pipeline.py`: synthetic cases with known defects (warped identity, flicker, 2x camera speed, size
  mismatch, invalid task shapes), each caught; clean cases pass; the token formula matches the account's records.
- `productions/tipsy_hybrid01/`: the first pilot (OFFICIAL TIPSY TV, 5 s). It has the scene script, Test A renders,
  the kit, `seedance/` task plans for B1/B2/B3, the Test C composite plan and a stand-in composite. **Nothing in it is
  approved.**
