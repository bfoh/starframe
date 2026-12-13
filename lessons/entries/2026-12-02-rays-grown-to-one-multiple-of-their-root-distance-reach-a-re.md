---
title: Rays grown to one multiple of their root distance reach a rectangular frame's edge at different times by angle and read as a dome
date: 2026-12-02
discipline: animation
cause_status: verified
production: micaf_ident01
---
**Symptom:** v09 render 3: both zero-context critics saw the burst's tips form a dome or half-disc that reached the side edges late (f121-124), not rays that each run out.

**Cause (verified):** Every tip sat at (1 + G ease) x its own outline distance with one G; the frame's edge is about 2x that distance below the M but about 3x at the sides, so rays below crossed the edge 1-3 frames after their first light and side rays 5-7 (diag/tip_front.py).

**Fix:** Give each ray its own reach from the screen geometry: G = (margin * E / o - 1) / ease(n / grow), with o and E the outline's and the frame edge's distance from the vanishing point along the ray, n frames after its birth (blocking_a reach_f).

**Check that now catches it:** diag/tip_front.py per 15-degree sector, frames from first light to 0.97 of the way to the edge: render 3 1-7 f, proof h2 1-3 f.

**Evidence:** productions/micaf_ident01/stages/blocking/v09/V09_DESIGN.md
