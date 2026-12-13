---
title: Blending the aim toward the final camera direction adds rotation; zero-rate ends meeting an orbit make an aim kick
date: 2026-11-22
discipline: camera
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H04 M2 v1: view rotation 56 deg/s at f129 although the orbit rate there was 34 deg/s (48 m/s on an 81 m radius); camera_qc CAM-ANG-KICK at the apex (f66-67): rotation 0 -> 0.4 -> 2.2 deg/s.

**Cause (verified):** (1) The aim was a normalised blend from look-at-pivot to C's level direction over the last 40 % of the arc: it pitched the camera up ahead of the word (pitch -1.4 deg vs look-at -8.7 deg at f141), adding up to ~22 deg/s. (2) The rise's heading/pitch Hermite ended with zero rate while the arc's look-at starts at the orbit rate. Verified: M2b aims at a point gliding from the pivot to C's aim point and gives the rise an end pitch rate = |T_K| / R; descent peak 35 deg/s, CAM-ANG-KICK PASS. Residual (MEASURED, found by the AI viewer): because the rise pitches DOWN to the apex while the arc pitches UP, an end rate of the opposite sign makes the Hermite overshoot: pitch -87.2 -> -89.0 (f66) -> -87.0, a smooth 2 deg tilt reversal that ANG-KICK does not flag.

**Fix:** Aim at a moving target point (smootherstep between look-at targets), never blend directions; give a Hermite aim segment the end rate of the segment it joins (pitch rate per unit u = |tangent| / radius); if the joining segment turns the other way, choose a join point where the aim rate passes through zero, or the aim overshoots and reverses.

**Check that now catches it:** camera_qc CAM-ANG-KICK; the sign of pitch/heading rate across joins (a reversal is a cusp in the rotation curve); compare per-frame turn with speed/radius on any orbit (turn > v/R means the aim is doing extra work).

**Evidence:** productions/tipsy_hybrid01/hero/scripts/route_h04.py m2_geometry vs m2b_geometry; motion/H04_M2/qc/camera_qc.md, motion/H04_M2b/qc/camera_qc.md
