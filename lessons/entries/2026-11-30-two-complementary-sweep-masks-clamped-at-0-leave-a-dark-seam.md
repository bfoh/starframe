---
title: Two complementary sweep masks clamped at 0 leave a dark seam where they meet
date: 2026-11-30
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v03 sparse proof: the keystone's gradient sweep (brand material behind the front, gold light ahead of it) showed a dark line along the sweep front.

**Cause (verified):** Each mask was clamp((d - thr)/soft) and clamp((thr - d)/soft): at the front both are 0, so the two layers sum to 0 there and the seam is black. Their sum is 1 only far from the front.

**Fix:** Build one mask m = clamp((d - thr)/soft + 0.5) and use m and 1 - m (or add 0.5 to both before the clamp), so the layers always sum to exactly 1 across the soft edge.

**Check that now catches it:** Render a still at the sweep's midpoint and sample a profile across the front: the summed layer weight must stay at 1 (no luma dip below both sides).

**Evidence:** productions/micaf_ident01/scripts/blocking_a.py add_sweep(); v03 sparse proof logs run_sparse2.log/run_sparse3.log
