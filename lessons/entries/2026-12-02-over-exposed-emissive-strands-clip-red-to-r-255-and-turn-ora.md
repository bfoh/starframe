---
title: Over-exposed emissive strands clip red to R 255 and turn orange yellow where rays crowd; set the level from brand RGB
date: 2026-12-02
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** In the v09 burst proofs at v08's strand level, 74-79 % of the red side's pixels clipped at R 255 and the orange side's p90 G reached 218-223 (brand orange G 143), reading yellow where rays overlap.

**Cause (verified):** Emission level tuned for a few short strands; with 250 long rays, neighbours within 0.5 deg overlap on screen and add. Halving the level (b3 -> b4) moved the red side from R 255 to 251 and orange G from 140 to 104 (p90 218 -> 161).

**Fix:** Measure side medians and p90 against the brand RGB on proof frames; thin strands closer than the line width in angle (min_sep 0.5 deg), scale each by median density / its density (1.5 deg kernel), and set exposure per colour (0.5 red to 0.7 orange), handing back as the scene changes.

**Check that now catches it:** productions/micaf_ident01/stages/blocking/v09/diag/side_rgb.py on proofs b3, b4, s0.5, b5 at f124 (proofs_v09checks.txt): b5 left 224/31 (brand 230/34), right 172/94, p90 G 137.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
