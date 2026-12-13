---
title: Blender shape_key_add copies the current mix unless from_mix=False
date: 2026-12-01
discipline: modeling
cause_status: verified
production: micaf_ident01
---
**Symptom:** MICAF v05 strand act, debug build: in the gather, strands of one group sat far off to the wrong side (local x about -16 m) instead of at their own wall positions.

**Cause (verified):** Object.shape_key_add(name) defaults to from_mix=True, so each new key started from the mix of the keys before it. Group offsets accumulated from key to key. VERIFIED: rebuilding with from_mix=False put every strand at its own position (debug render and vertex dump).

**Fix:** Always call shape_key_add(name=..., from_mix=False) when several keys each move a different subset of vertices from the basis.

**Check that now catches it:** After building the keys, set one key to 1 and the others to 0, then check that only that key's vertices moved from the basis (max offset of the other vertices = 0).

**Evidence:** productions/micaf_ident01/scripts/blocking_a.py strand_act; stages/blocking/v05 debug builds, 1 Dec 2026
