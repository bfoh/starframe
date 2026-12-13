# EffectCraft MCP integration: delivery report (21 Nov 2026)

**Status.** Tests A, B and C pass their measured checks. The six recipes are rendered, measured demos.
The integration is **not declared successful for production**, and no recipe is production-ready. Both
calls belong to the Director. Paths below are relative to `~/Desktop/STARFRAME/`.

| # | Required item | Where | Summary |
|---|---|---|---|
| 1 | MCP connection audit | `.claude/skills/effectcraft-motion-compositor/references/audit_and_capabilities.md` | See note A below |
| 2 | Installed-version capability report | same file | See note B below |
| 3 | STARFRAME skill and references | `.claude/skills/effectcraft-motion-compositor/` (SKILL.md, README, scripts, references, templates, examples, tests) | Covers all 12 topics, with failure modes and troubleshooting. `tests/run_tests.sh` passes in about 1 min |
| 4 | Six recipes | `references/recipes.md`; outputs in `sandbox/effectcraft/recipes/R01–R06/`; overview `recipes/recipes_contact.png` | All six rendered, with media_inspect PASS. Each has `.ecproj`, assets by path, MCP log, preview MP4, render settings, QC and limitations. See note C below |
| 5 | Blender → EffectCraft pipeline | `references/pipeline_roles_safety.md`; Test B in `sandbox/effectcraft/testB/` | See note D below |
| 6 | Editable test projects | `testA/SF_TestA.ecproj`, `testB/testB.ecproj`, `recipes/R0*/project.ecproj`, `testC/TestC_tipsy_finish.ecproj` | Saved under the sandbox write root |
| 7 | Preview videos | `recipes/R0*/preview.mp4`, `testB/out/TestB_treatment.mp4`, `testC/TestC_finish.mp4` | 24 fps, normal speed |
| 8 | Before / after | `testB/out/testB_compare_f36.png`, `testC/TestC_side_by_side.mp4`, `testC/TestC_compare_stills_f168_f264_f311.png` | See note E below |
| 9 | COOK evaluation | `references/validation_tests.md` § COOK evaluation | Technical QA PASS. Motion review: stills and measurements only; no critic has watched the recipe or Test C MP4s yet |
| 10 | Next integration steps | `references/validation_tests.md` § next steps | Six steps; the first is to attach `effectcraft-live` only if wanted |

**A. Connection audit.**
- `effectcraft-live` is configured at user scope with `mcp --bridge 9877`, and the app is listening on 127.0.0.1:9877.
- **It is not attached to this Claude Code session.** It needs a new session or `/mcp`.
- All work used STARFRAME's own confined headless client: read root STARFRAME; write roots `sandbox/` and `productions/`.
- Scripts are refused under confinement, by design.

**B. Capability report.**
- EffectCraft 0.24.1, self-described as stage alpha.
- 27 MCP tools, 763 commands, 308 effects.
- Exports H.264, ProRes, EXR and more.
- CPU when headless.
- What works and what was not tested is listed in the file.

**C. Recipe fixes, each found by measurement.**
- R01 clipping: 6.4% → 0.27%.
- Light Sweep units.
- Wipe direction.
- Lock-up collision.
- R04's final glint is very faint (+9 levels).

**D. Pipeline results.**
- Straight-alpha PNG sequence: max 1 level vs a NumPy reference, no frame offset, fps and duration kept.
- 16-bit mist pass works as a luma matte.
- ProRes 4444 keeps alpha.
- EXR is read as premultiplied linear and matches the PNG path.
- Blending is display-referred, which is documented.

**E. Test C (TIPSY finishing).**
- The original comp is identical to the Blender frames (0.0 levels).
- The finish lifts the letter faces from luma 138 to 157 and b\* from 1.7 to 4.2.
- Navy ΔE ≤ 2.04; no clipping; no added flicker.
- OBSERVED: visible but restrained. The letters still read greige; fix that in Blender (TIPSY defect D7).

## Responsibilities (Phase 3, summary)

| Tool | Responsibilities |
|---|---|
| Blender | All 3D: letters, cameras, light, materials, reflections, and the TIPSY perspective reveal |
| EffectCraft | 2D typography, graphic keyframes, restrained optical finishing, masked transitions, brand lock-up animation, approved templates |
| FFmpeg | Editorial and inspection |
| COOK | QA and evidence. The Director approves |

EffectCraft replaces no Blender system.

## Decisions for the Director
1. Attach `effectcraft-live` (the live UI) or stay headless-only.
2. Is the Test C finishing direction right? Recommended: fix the letter tone in Blender first.
3. Which recipe, if any, should become an approved template? Real TIPSY versions of R04 and R06 need the traced OFFICIAL/TV/portal artwork, which is not built yet.
