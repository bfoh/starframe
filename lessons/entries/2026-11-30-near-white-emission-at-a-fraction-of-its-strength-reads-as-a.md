---
title: Near-white emission at a fraction of its strength reads as a flat beige or grey plane, not as light
date: 2026-11-30
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v03 sparse proofs: the warm cut (#FFF4E2 mixed toward #FE8F40) lit at low strength from f196, then f214, before the pillars existed; on screen it was a flat beige/khaki shape, read as a card, not as light. In the full render the cut's fade-up to white still shows as a neutral grey triangle for ~4 frames (f240-242).

**Cause (verified):** Under the Standard view an unshaded emitter is a single flat colour; a low-saturation colour at 0.2-0.6 of full strength maps to a mid grey or beige with no gradient, glare or edge to say it is emitting. MEASURED in v03 frames: cut pixels (sat < 0.15) median luma 91 (f240) -> 160 -> 211 -> 243 -> 255 (f248). The same happens to fading white-gold bars: dim grey share of lit pixels 0.09 (f156) -> 0.24 (f176).

**Fix:** Keep a near-white light dark until the moment it should read as light, then ramp it fast (or ramp it with glare/edge first); fade warm or white elements through a more saturated warm colour, not by strength alone.

**Check that now catches it:** Measure the neutral (sat < 0.15-0.25) lit pixels during every fade of a white or near-white emitter: count frames with median luma between 40 and 170; flag more than ~3.

**Evidence:** productions/micaf_ident01/stages/blocking/v03/BLOCKING_V03_REPORT.md section 3; v03 sheets full_build.png, full_corridor.png

**Also (same cause, worse place):** in v03 the cut was faded and warmed as the camera pushed into it (CUT_U 4.5 -> 0 over f118-146, CUT_WARM f122-136) to avoid v01's white flood and v02's hard hide. Diagnostic renders (`stages/blocking/v03/diag/`) with the bars removed show the cut card alone as one flat orange triangle at f138 (median 242,136,60) and a flat brown one at f142 (156,85,35); with only the mark's pieces kept, the frames are black. Both zero-context critics independently named it the most important problem ("a crash into a plate"). Fading the goal of a push is a trap: the thing the camera travels toward must stay the brightest thing in frame until the camera is through it (check: luma inside it >= 95th percentile outside, every frame of the approach).
