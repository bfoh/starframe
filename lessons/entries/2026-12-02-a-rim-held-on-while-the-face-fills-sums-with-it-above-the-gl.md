---
title: A rim held on while the face fills sums with it above the glare threshold and haloes
date: 2026-12-02
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v06 f248-251: when the cut lights white after the keystone, up to 877 px of glow spill outside the mark; both critics saw a flash.

**Cause (verified):** The rim (2.5) stayed lit while the cut's interior rose to 1.0, so edge pixels carried 2.0-3.5, above the Fog Glow threshold 1.02. Seal test on v06's scene: rim peak 2.5/1.6/1.2/1.0 -> max halo 877/413/188/102 px; a rim of 1.2 alone, before the interior fills, leaves 2 px.

**Fix:** Light the rim at about 1.2 and fade it out over the same frames the interior fills (v07 RIM_B (247,0),(248,1.2),(250,0)), so rim + interior stays near 1.

**Check that now catches it:** PLAN-SEAL-HALO: px with luma > 20 outside the lock-up's lit area (f325, dilated 2 px), f246-254, <= 100 (v06 877).

**Evidence:** productions/micaf_ident01/stages/blocking/v07/diag/seal_test/RESULT.md
