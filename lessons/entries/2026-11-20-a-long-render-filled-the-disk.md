---
title: A long render filled the disk
date: 2026-11-20
discipline: render
cause_status: verified
production: 
---
**Symptom:** STARBOY render stopped at frame 806 when the disk filled

**Cause (verified):** No free-space check during a sequence render

**Fix:** bl.render_frames stops cleanly below SF_MIN_FREE_GB (default 3 GB) and logs why

**Check that now catches it:** render_log.json 'stopped' field

**Evidence:** audit/STARBOY_AUDIT.md
