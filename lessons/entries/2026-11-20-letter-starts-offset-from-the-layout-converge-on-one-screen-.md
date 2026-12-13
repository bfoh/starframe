---
title: Letter starts offset from the layout converge on one screen point: letters slide and emerge through the emblem
date: 2026-11-20
discipline: animation
cause_status: verified
production: bench_homemade
---
**Symptom:** c1 v3 passed letter_qc but a critic saw 'a sideways slide-in', the H moving ~95 px at 480 against the reading direction, H/O/M/E emerging through the reel's openings and PRODUCTIONS letters in the HOME MADE word gap

**Cause (verified):** Measured from the track: start = final + (lateral, depth, lift) for every letter, so under perspective every start projects near one point (behind the emblem). Visible screen path 0.15-0.24 frame widths for HOME letters, largest for the letters farthest from that point

**Fix:** letter_arrival.plan_word approach='ray': each letter starts on the lock-up camera's ray through its own final position, the seat path follows the ray (lead 1,1,1), then sets down. Visible path 0.06-0.07 FW. QC corrections found on the way: OVERSHOOT is measured on the final approach only (as documented), and BASELINE-DIP as seen from the lock-up camera

**Check that now catches it:** letter_qc on the v4 build: all PASS, SCREEN-TRAVEL WARN 0.006; v4 render + critic pending

**Evidence:** productions/bench_homemade/stages/motion/c1_letter_arrival_v3/review/CRITIC_A.md
