---
title: Periodic kicks in a skimming emblem
date: 2026-11-20
discipline: animation
cause_status: verified
production: 
---
**Symptom:** Acceleration kicks every 11-12 frames between water contacts

**Cause (verified):** Swell sampled at the lowest tip plus tip switching as the star spun moved the centre in steps

**Fix:** Sample swell at the centre, follow the minimal-lowest-offset envelope for the pitch, phase the spin so a tip is lowest at each contact

**Check that now catches it:** MOT-ACCEL-KICK and CONTACT-* (contact_qc.py)

**Evidence:** demo_water_contact, 20 Nov 2026: contact QC PASS after the fix
