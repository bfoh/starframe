---
title: A colour check over a mark's whole mask must leave out the parts that are white by design
date: 2026-12-01
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF blocking v04: PLAN-FACE-SAT failed 6 frames (f44-46, f344, f348-349) while the faces themselves read saturation 0.85-0.88 from their first lit frame

**Cause (verified):** The block mask included the white cut; when the faces are not lit yet (f44-45) or already gone (f348-349) the only pixels with value >= 40 are the cut and its glow, so the check measured the cut

**Fix:** Subtract the white-by-design parts (near-white pixels of a reference frame, dilated 2 px) before measuring the faces; keep a separate check for glow veiling the faces if that is the concern

**Check that now catches it:** v04_diag.py faces-only rule: v04 3 frames (cut/hairline glow only), v03 23 frames (its muddy fill f44-66)

**Evidence:** productions/micaf_ident01/stages/blocking/v04/BLOCKING_V04_REPORT.md section 2
