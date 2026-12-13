---
title: Many additive emissive strands clip to white where they overlap
date: 2026-12-01
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v05 strand act, sparse proof 2: mean luma 140-221 and up to 68 % of the frame near white in the burst; the palette's colours were lost.

**Cause (verified):** Each strand is an additive emission card. With 480 strands at strength 3 and no distance falloff, overlapping strands near the vanishing point summed far above 1.0 in linear light and clipped. VERIFIED: the same scene with less light per pixel measured near-white <= 0.03 and luma 24-91. The changes were 351 strands, strength 1.0 with per-colour factors, falloff k/(k+d) with k = 8 m, and widths of 0.25-0.7 % W.

**Fix:** Budget the light per pixel before rendering. Count the strands that overlap at the densest point (the VP), keep strength x count under about 1 in linear light, dim the strands with distance, and give lighter colours lower strength.

**Check that now catches it:** PLAN-STRAND-WHITE: largest share of pixels with all channels > 220 over the act <= 0.03; run it on every 4th frame of a sparse proof before the full render.

**Evidence:** productions/micaf_ident01 v05 sparse proofs 2-4, 1 Dec 2026
