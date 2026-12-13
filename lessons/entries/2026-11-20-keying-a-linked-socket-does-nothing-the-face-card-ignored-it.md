---
title: Keying a linked socket does nothing: the face card ignored its 'rise from black'
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** HOME MADE emblem back-first look test: every rig light and the world keyed to 0 at f1, yet the back read p99.9 luma 0.27 at f1

**Cause (verified):** looks.face_card drives Emission Strength through a Map Range link; a keyframe on a linked input's default_value is ignored. A/B on the saved scene: hiding the backdrop 0.274, hiding the card 0.004. The same no-op applies to c4's fx.key_socket on the card: in c4 v1-v4 the face card never followed the studio track

**Fix:** looks.keyable_input(node): inserts a Math MULTIPLY after a linked input and returns its factor to key. Emblem K3: f1 p99.9 0.004, f12 0.46, f40 0.66; lock-up gold all PASS

**Check that now catches it:** probe the saved scene at the first frame: every light/emitter/world strength, then a hide-one A/B render

**Evidence:** productions/bench_homemade/stages/motion/c2_looktest_K2, c2_looktest_K3
