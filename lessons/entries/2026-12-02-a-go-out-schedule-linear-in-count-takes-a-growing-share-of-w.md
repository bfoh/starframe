---
title: A go-out schedule linear in count takes a growing share of what is left each frame; front-load it
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v08 gather proof g1 (all 118 wall strands, out frames linear over f186-192): lit px drops of -19, -20, -34, -50, -42 % in the last frames, worse than v07's worst.

**Cause (verified):** Equal numbers of strands per frame remove about equal light per frame, so the share of the remaining light grows toward the end; the last strands are also the long, bright ones. MEASURED across proofs g1-g8: front-loading t(i) = G0 + (G1-G0)(-ln(1-(1-e^-a) i/(N-1))/a) with a = 4.5 over f185-194 kept f185-193 at 13-27 % a frame.

**Fix:** Schedule exits so the light left falls by a similar share each frame (geometric, not linear), in the order they already go, never later than any forced cut; when the last elements are large, let the tail run longer. Check the formula's direction first: the concave inverse (proof g2) back-loads (44 of 118 in one frame).

**Check that now catches it:** PLAN-GATHER-SPREAD (largest one-frame drop of lit px while the wall is lit) on a key-frame proof before the full render.

**Evidence:** productions/micaf_ident01/stages/blocking/v08/V08_DESIGN.md (V29); diag/g1-g8
