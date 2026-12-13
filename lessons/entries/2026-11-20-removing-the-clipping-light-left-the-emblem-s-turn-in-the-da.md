---
title: Removing the clipping light left the emblem's turn in the dark; light the move, not only the lock-up
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** c2 v4: the strip ring ramped in late to stop mid-turn clipping; a critic saw 'a dark smudge followed by a fade-up on a flat logo'

**Cause (verified):** Measured: p99.9 luma 0.065-0.08 over f1-100 (v2/v3 0.5-1.0 with clipping). The ring was the only light the flat fronts mirrored during the turn; the final-frame gold QC passed every version

**Fix:** turn_env: a soft warm band in the world seen only by glossy rays (black to camera, no backdrop light), rising f1-40 and handing over to the ring by f144. 0.5: p99.9 >= 0.42 from f20, f100 GOLD-SAT 0.44; 1.5 washed to beige (SAT 0.27). New sequence_light_qc: v2/v3 FAIL SEQ-CLIP, v4 FAIL SEQ-LEGIBLE 0.065, v5 PASS 0.494

**Check that now catches it:** cinematic-lighting-vfx/tests/test_sequence_light_qc.py; sequence_light_qc on every turn

**Evidence:** productions/bench_homemade/stages/motion/c2_emblem_reveal_v4/review/CRITIC_A.md
