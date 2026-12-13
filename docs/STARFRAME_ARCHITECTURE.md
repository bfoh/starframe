# STARFRAME architecture (updated 22 Nov 2026: hybrid Blender → Seedance → EffectCraft → COOK)

STARFRAME is not rebuilt; one skill and one documented stage are added. Each stage has a single owner and ends at a
gate that only the Director can open.

```
 BRIEF (Director's words) ─► PLAN (cinematic-director)
        │
        ▼
   (added 13 Dec 2026) trace the logo ─► STORYBOARD ◄── GATE: Director chooses a direction
        │              ─► SCENE (assets, sets, light, cameras) ◄── GATE: Director approves the built scene, then blocking
        ▼
 1 AUTHORITATIVE ASSETS ── studio-identity-typography (trace ≥ 0.99, logo_to_3d, silhouette_compare)
   identity-critical │      3d-modeling-materials (mesh_integrity)
   creative          │      rights.json (owner / source / usage per class)
   environmental     ▼
 2 SCENE + CAMERA + LIGHT ─ cinematography (camera_qc) · animation-motion (motion_qc) · cinematic-lighting-vfx (light_qc)
        │  blocking 320x180 → motion proof → 3 hero keyframes            ◄── GATE: Director approves keyframes + blocking
        ▼
 3 REFERENCE KIT ───────── blender-seedance-cinematic-pipeline/build_kit.py (01–07, masks, depth, manifest, KIT_CHECK)
        │                                                                  ◄── GATE: Director approves the kit
        ▼
 4 SEEDANCE TASK PLAN ──── seedance_task.py + seedance_caps.py (B1 edit / B2 reference / B3 first+last; cost per mode)
        │                                                                  ◄── GATE: Director's words → authorize_paid.py
        ▼
 5 ONE GENERATION ──────── byteplus-seedance MCP (create → wait → download at once); starframe_guard hook asks again
        ▼
 6 TECHNICAL QC ────────── hybrid_qc.py (HQ-CAMERA, HQ-IDENTITY, HQ-FLICKER, HQ-LIGHT-CONT, HQ-LENGTH) + film-quality-production
        ▼
 7 PRECISION COMPOSITE ─── composite_identity.py (identity pixels from Blender, COMP-IDENTITY-EXACT)
        │                  effectcraft-motion-compositor (grade, restrained finishing, editable .ecproj)
        ▼
 8 NORMAL-SPEED REVIEW ─── review_pack (compare with the Blender proof) · zero-context-critic · COOK loop
        │                                                                  ◄── GATE: Director decides "genuinely beautiful"
        ▼
 9 LESSONS ─────────────── lessons.py add (every failure that cost time)
```

## What each tool is trusted with
| Tool | Trusted with | Never trusted with |
|---|---|---|
| Blender (Cycles CPU, headless) | geometry, brand identity, camera path, timing, light direction, masks, depth | — |
| Seedance 2.5 (BytePlus, via MCP) | environment, atmosphere, surface richness, light quality within the stated direction | letterforms, emblem geometry, proportions, brand colours, the camera path (measured, not assumed) |
| EffectCraft 0.24 | compositing, grading, restrained finishing, 2D type and motion graphics | 3D reveals faked with flat tricks |
| COOK + film-qc + critics | measuring, finding defects, independent eyes | approval |
| The Director | approval of every gate, spending, hosting of client material, "genuinely beautiful" | — |

## Guards that enforce it
- **`.claude/hooks/starframe_guard.py`:**
  - paid tools are denied without `authorizations/paid_generation.json`, and the hook asks before each call;
  - writes to client folders are blocked;
  - killing Blender by name is denied.
- **`lib/starframe/bl.py`:** `set_stage` / `guard_resolution` block final and ≥ 1920/1080 renders without recorded
  approval.
- **`seedance_caps.validate`:** rejects task shapes our connection would reject, and warns on cost traps (duration
  `-1`, audio on, 1080p).
- **`build_kit.py`:** refuses to overwrite a kit; a kit stays DRAFT until approval is recorded.
- **`seedance_task.py`:** never submits; marks a mode `ready` only for an APPROVED kit.

## Current state (22 Nov 2026)
- The skill is built and its 9 unit tests pass.
- Pilot `productions/tipsy_hybrid01`:
  - Test A rendered (Blender only);
  - kit built as DRAFT;
  - Tests B and C are plans only.
- **No Seedance generation has been run.** Nothing is approved.
- Known limitation: our connection cannot upload a local reference video, so B1 and B2 wait on the Director's
  hosting decision.
