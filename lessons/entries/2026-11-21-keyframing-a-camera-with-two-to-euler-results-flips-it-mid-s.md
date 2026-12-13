---
title: Keyframing a camera with two to_euler() results flips it mid-shot
date: 2026-11-21
discipline: camera
cause_status: verified
production: tipsy_pilot001
---
**Symptom:** EffectCraft Test B v1: the object left frame from about f30

**Cause (verified):** Euler angles from two independent to_track_quat().to_euler() calls wrapped; Blender interpolated the long way

**Fix:** Aim with a Track To constraint (or make_compatible) and check subject coverage per frame

**Check that now catches it:** alpha coverage per frame of the beauty pass

**Evidence:** sandbox/effectcraft/testB/src_v1_bad vs src
