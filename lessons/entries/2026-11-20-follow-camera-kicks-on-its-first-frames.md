---
title: Follow camera kicks on its first frames
date: 2026-11-20
discipline: camera
cause_status: verified
production: 
---
**Symptom:** CAM-ANG-KICK at frame 3 of a follow camera

**Cause (verified):** The follower started at rest while the subject was already moving

**Fix:** smooth_follow pre-roll: extend the subject's first motion backwards and run the follower on it first

**Check that now catches it:** CAM-ANG-KICK (camera_qc.py); blender_test_camera_plan

**Evidence:** demo_water_contact camera, 20 Nov 2026
