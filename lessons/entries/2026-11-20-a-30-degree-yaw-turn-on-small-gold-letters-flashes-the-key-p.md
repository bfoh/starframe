---
title: A 30-degree yaw turn on small gold letters flashes; the key passed while the pixels popped
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** c1 v5: critic saw PRODUCTIONS letters 'arrive as bright specks ... the newest letter is often the brightest'; it also saw HOME MADE letters 'jump to full size and white in one frame' while LA-EMERGE (keyed visibility) passed at 7 frames

**Cause (verified):** New letter_emergence_px (pixels in each letter's own screen box): PRODUCTIONS emerged in 1-2 frames and peaked up to 4.6x its landed rise (LA-ARRIVAL-FLASH). A/B yaw2 30 -> 0 (look test Y): emergence 4-14 frames, flash 0.64. HOME MADE: box mean 7-12 frames (largest one-frame step 9-15 % of the range), but the bright part (box p95) rose in 3-4 frames, and two independent critics (v5, v6) saw a snap at the same frames: confirmed on the bright part, while the geometric growth is continuous (track): the white letters sit on the Filmic shoulder (linear 0.5 = 88 % of full display). The track shows continuous growth, largest step 3.6-6.4 % of landed size

**Fix:** PRODUCTIONS yaw 0 (c1 v6). light_up(stops=S) keys in exposure stops; look test S (stops 3.5): PRODUCTIONS emergence 9-14 frames but on-screen visible growth fell to 0.02-0.36, so it stays an option, not the default

**Check that now catches it:** letter_emergence_px.py (LA-EMERGE-PX, LA-EMERGE-PX-PEAK, LA-VISIBLE-GROWTH-PX, LA-ARRIVAL-FLASH); tests/test_letter_emergence_px.py

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v5/review/CRITIC_A.md

**Correction (21 Nov 2026):** the first version said the HOME MADE snap was 'not confirmed' on the strength of the box mean. The v6 critic saw it again at the same landing frames; the bright-part measure (3-4 frames) agrees with both critics. LA-EMERGE-PX-PEAK now warns below 6 frames (it was 3).
