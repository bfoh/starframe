---
title: Dark fronts are not light gating: a back panel and a low graze outline the letters anyway
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_proof02
---
**Symptom:** Front light off before the reveal, yet the pull-back frames read I-P-S (v4 f250) and T-I-P-S (v5 f236-256); dark fronts L* 12-25 were outlined by gold side walls and bright bevels.

**Cause (verified):** Isolation renders (scratchpad frontsrc, scout v2 view 10): with all lights 82 mean in the letter band; GoldBehind off 42 (p95 255 -> 131); WarmGraze off 53; both off 11. The gold panel behind the word spills through the passages and over the letters onto the floor and side walls; the low sun draws every bevel.

**Fix:** Schedule all three: the gold 'opening' peaks in Shots 02-03 and falls to 12-15 % during the pull-back, the graze to 28 %, the front light rises f256 -> f278 (path_v5 gold_light / graze_light / front_light).

**Check that now catches it:** lit_measure.py front L* per key frame plus a look at the pull-back frames for outline-reading; blind reviewers decide whether partial words still read.

**Evidence:** productions/tipsy_proof02/stages/path_v5/lit_keys, scratchpad frontsrc
