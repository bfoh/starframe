---
title: Swapping a ray-aligned solid for a flat polygon is visible off the lock-up rays: copy the solid and its surface
date: 2026-12-03
discipline: modeling
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 swap test: replacing the M (a ray-aligned solid) by a flat polygon of its face at f104 changed 189 px by more than 10 code values (largest 95), along the top edge and the cuts' walls

**Cause (verified):** Camera A is off the lock-up camera's rays, so the solid's walls show as thin slivers; the flat face has none. The rest (74 px) was the M's specular 0.35 reflecting the rims and glare, which a pure emission shader lacks

**Fix:** Build the replacement from a copy of the solid's mesh (same matrix, no shared animation) with the same Principled surface (albedo 0, specular 0.35, roughness 0.38) and the new emission; opaque, so its back face never shows through

**Check that now catches it:** Render the swap frame twice with SF_PLAN_SET (keep the old object one more frame) and count px differing by > 2: 0 after the fix

**Evidence:** productions/micaf_ident01/stages/blocking/v10/diag/swap_one_r0, p2, p3, p4
