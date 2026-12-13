---
title: Exiting the letter room forces a big turn: it lands at the reveal as a whip
date: 2026-11-21
discipline: camera
cause_status: verified
production: tipsy_pilot001
---
**Symptom:** v8 peak turn 53 deg/s at f241 with 27 m/s2 and the face-plane crossing in the same second; v9b probes 55-134 deg/s; critics call it a possible whip at recognition

**Cause (verified):** From inside the room the camera looks along the letters (heading ~95 deg); the hero needs ~25 deg (or ~0 deg frontal): a 70-105 deg change that the path packs into the exit

**Fix:** Start turning earlier, inside the room, at low speed, or end on a more oblique hero; budget turn <= 30 deg/s and check camera_qc CAM-CROSSING

**Check that now catches it:** camera log turn_rate_dps and CAM-CROSSING per path version

**Evidence:** productions/tipsy_pilot001/stages/blocking/v8_id_all/camera_log.json, v9b_probe, v9c_id
