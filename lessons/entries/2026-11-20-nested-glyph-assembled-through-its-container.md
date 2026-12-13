---
title: Nested glyph assembled through its container
date: 2026-11-20
discipline: animation
cause_status: verified
production: 
---
**Symptom:** Star passed through the ring during assembly (clearance 1.18 mm)

**Cause (verified):** Every glyph arrived in the same plane and direction, so the inner glyph crossed its container

**Fix:** Assign roles from bounding-box containment: container arrives along the view axis from behind, nested glyphs rise first, letters stagger in

**Check that now catches it:** MOT-CLEARANCE (motion_qc.py --min-clearance)

**Evidence:** demo_wordmark_assembly, 20 Nov 2026: clearance 6.73 mm after the fix
