---
title: Key-frame proofs that run only the new checks on even frames miss regressions in the old checks and on odd frames
date: 2026-12-02
discipline: qc
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09's proofs b1-b5 passed every v09 check, but the full render 1 failed three plan checks v08 passed or that the proofs had read as passing: PLAN-RIM-OUT 470 at f139 (the proof read 46 on even frames), PLAN-EMANATE-ROOT 0.70 (v08 1.0) and PLAN-FACE-OUT 0.057 (v08 0.026). One extra full render (~30 min) was needed.

**Cause (verified):** diag/v09only.py ran only plan_qc.v09_checks, and the proofs rendered every 2nd frame; the rims crossed luma 150 between f139 and f140, and the soft root's dim 1-2 px at the outline only shows in v06's EMANATE-ROOT.

**Fix:** Prove on every frame of the window the change touches and run every check family that skips missing frames (diag/proofcheck.py: v06, v13, v07, v08, v09 checks, filtered to the burst and crossing).

**Check that now catches it:** proofcheck.py on render 1 reproduces all three failures; on proofs r1/r2 (every frame f116-146) EMANATE-ROOT 0.97 and RIM-OUT 1.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
