---
title: A transformation driven by one clock can be slowed by retiming the clock alone
date: 2026-12-03
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v10 render 4: both critics ranked first that the mark turned into strands too fast to read (the face's gaps opened over the whole face in 4 frames, the striped M lasted 2 frames)

**Cause (verified):** Every strand's narrowing, growth and lead were thresholds on one smoothstep clock (f104-140, 2.35 m) whose fast middle crossed the whole face in ~3 frames

**Fix:** Replace the clock by PCHIP keys (slow while the gold strand runs out, ~0.025 m a frame while the face narrows, then the unfold) and keep every clock-metre threshold; move frame-keyed beats (pulses, widening) and frame-windowed checks with it, before rendering

**Check that now catches it:** Gap onset by distance from the gold strand: render 4 f114-118 in every band; render 5 f120, 123, 126, 128, 131, 135 outward on the left and f122-131 on the right (diag/check_c5.py)

**Evidence:** productions/micaf_ident01/stages/blocking/v10/V10_DESIGN.md
