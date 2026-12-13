---
title: First over-glow negative control measured PASS and looked legible
date: 2026-11-20
discipline: qc
cause_status: verified
production: 
---
**Symptom:** title_bloom overglow branch (FOG_GLOW threshold 0.15, mix 0 = +100 %, size 9) passed GLOW-HALO (0.221 <= 0.25) and LEGIBILITY (0.846 >= 0.80); by eye a visible halo, every letter readable

**Cause (verified):** The preset was chosen before seeing the frame and was not excessive on a gold title whose faces sit near 0.3-1 linear; a dose sweep recomposited from the raw EXR showed the checks fail only from threshold 0 (+100 %, size 9: HALO 0.265, LEGIBILITY 0.742) upward, in step with what looked over-glowed.

**Fix:** Renamed the v1 preset to 'halo' (visible, within budget, a comparison point) and made 'overglow' threshold 0 / +100 % / size 9; thresholds left unchanged. Look at a negative control before relying on it, and keep a dose sweep (title_comp.recomposite) beside it.

**Check that now catches it:** python3 light_qc.py title_bloom/overglow/f0001.png --mask title_bloom/mask.png --ref title_bloom/reference/f0001.png --glow --gold --studio must exit 1; tests/test_glow_qc.py controlled vs over-glow

**Evidence:** demos/renders/cinematic-lighting-vfx/title_bloom_sweep (recomposite sweep, 20 Nov 2026)
