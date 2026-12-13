---
title: Glare from bright edge rims fills a small dark window; measure darkness with the compositor off and on
date: 2026-12-01
discipline: lighting-vfx
cause_status: verified
production: micaf_ident01
---
**Symptom:** Blocking v05 f104-144: both zero-context critics said the open cut never reads as a dark window. Inside the cut, dark share (luma < 20) was 0.00, median luma 98-123, 17-30 % near white.

**Cause (verified):** The cut's rims (emission 4.0) feed Fog Glow (threshold 1.02, size 7). The open notch is only about 12 px tall at 320 px, so the glow from both edges covers it. The critics' guess (the faces' colour showing through) was wrong.

**Fix:** Proposed V20: rims 1.0-1.5 while the window is open, or mask the glare out of the notch. Whenever a design needs a dark opening framed by bright edges, check the opening's dark share with glare on, not just the geometry.

**Check that now catches it:** Same frames rendered with the compositor off: 66-67 % dark. Rims at 1.0 with glare on: 0.69 (f110), 0.51 (f120); at 1.5: 0.36/0.40; at 4.0: 0.00. Spread ratio in/out unchanged (3.0-3.3), so the strands stay visible.

**Evidence:** productions/micaf_ident01/stages/blocking/v05/BLOCKING_V05_REPORT.md section 5 and 6.5
