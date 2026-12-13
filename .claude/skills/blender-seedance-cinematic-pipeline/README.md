# blender-seedance-cinematic-pipeline

STARFRAME's bridge from Blender to Seedance and back, added 22 Nov 2026 on the Director's "Hybrid Cinematic
Production Pipeline" directive. See SKILL.md for the workflow and rules.

| Path | What |
|---|---|
| `scripts/build_kit.py` | per-shot reference kit from Blender passes + consistency checks |
| `scripts/seedance_task.py` | validated, costed Seedance task plans (B1 edit / B2 reference / B3 first+last); never submits |
| `scripts/seedance_caps.py` | our connection's limits, the MEASURED token formula, cost estimates, payload validator |
| `scripts/hybrid_qc.py` | generated vs Blender: camera, identity, flicker, light, length (+ side-by-side) |
| `scripts/composite_identity.py` | exact Blender identity pixels over any plate (EffectCraft finishes) |
| `scripts/hybrid_io.py` | shared I/O (PNG sequences, ffmpeg decode/encode, sha256) |
| `references/` | workflow, kit spec, brand protection + compositing, QC checklist |
| `templates/` | rights and shot-spec templates |
| `tests/test_pipeline.py` | 9 unit tests on synthetic data with known defects |

Pilot: `productions/tipsy_hybrid01/`. Capability report: `docs/SEEDANCE_CAPABILITY_REPORT.md`.
Status: tools tested on synthetic data; **no generation has been run through this pipeline**; nothing approved.
