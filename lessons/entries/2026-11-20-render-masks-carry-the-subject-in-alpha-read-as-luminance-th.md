---
title: Render masks carry the subject in alpha: read as luminance the reel mask was 15 stray pixels
date: 2026-11-20
discipline: qc
cause_status: verified
production: bench_homemade
---
**Symptom:** A day of c4 halo/reel numbers (halo 0.340 vs 0.163, a series 0.246 -> 0.067) were taken in a ring around the 'reel' mask; the reel area was 15 px

**Cause (verified):** final_mask_stage.png is RGBA with the subject in ALPHA (1,727 px > 127) and near-black RGB (15 px > 127). Ad-hoc measurement code used Image.convert('L') > 127. light_qc was never affected: its _mask reads alpha when alpha carries information

**Fix:** Re-measured with the alpha mask (lesson 'studio lights rising while the haze is dense' corrected in place: 0.215 vs 0.085). sequence_light_qc --mask reads the mask through light_qc._mask and fails SEQ-MASK-AREA below 0.1 % of the frame; halo/subject series come from that tool, not ad-hoc code

**Check that now catches it:** cinematic-lighting-vfx/tests/test_sequence_light_qc.py test_alpha_mask_is_read_as_alpha, test_empty_mask_fails_area

**Evidence:** productions/bench_homemade/stages/motion/c4_light_to_object_v3/final_mask_stage.png
