---
title: An emissive card that fills the lens in a push-through gives a flat flash frame
date: 2026-11-30
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking pre-v01: f147 was one flat orange frame (the lit cut card filled the lens), then f148 snapped to the dark corridor

**Cause (verified):** the camera passed through the cut's emissive card; for a frame or two it covered the whole picture with one colour, then disappeared behind the camera

**Fix:** stop drawing the card (hide_render keys) before the camera reaches it, so the cut is a window onto what lies behind it; bring it back after the join

**Check that now catches it:** share of pixels within 30 code values of the median colour < 0.95 on every frame of the crossing, and no mean-luma step > 40 levels at the crossing

**Evidence:** productions/micaf_ident01 blocking v01, 30 Nov 2026 (micaf_plan.CUT_HIDDEN_A)
