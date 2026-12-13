---
title: A production-wide gate approval given for one version silently unlocks every later direction in that production
date: 2026-12-04
discipline: process
cause_status: verified
production: micaf_ident01
---
**Symptom:** Starting Direction E's blocking proof, gate.py status showed blocking, motion, look-dev and final all APPROVED with the quote 'Yes, skip to final', which the Director gave on 3 Dec 2026 for a 1080p render of v14 (Direction A). bl.set_stage and guard_resolution read the production's gates.json, so E's motion, look-dev and even a 1920x1080 render would have passed the hard guard.

**Cause (verified):** gates.json is per production folder, not per direction or version; approvals carry no scope. VERIFIED: gate.py status productions/micaf_ident01 printed 'final can-start=yes ... director=APPROVED: Yes, skip to final' while E had no approval of any kind.

**Fix:** Give a new direction its own gate record (gate.py init productions/X/direction_e, then export SF_GATES=.../direction_e/gates.json for every job of that direction); never revoke the old approvals without the Director, they are the record for the version they were given for.

**Check that now catches it:** SF_GATES=productions/micaf_ident01/direction_e/gates.json gate.py can-start productions/micaf_ident01/direction_e motion exits 1 ('blocking has no Director approval'), while the production gates.json still reports v14's approvals.

**Evidence:** MICAF ident 01, Direction E blocking E_v01, 4 Dec 2026
