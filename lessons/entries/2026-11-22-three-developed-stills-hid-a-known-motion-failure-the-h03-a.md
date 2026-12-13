---
title: Three developed stills hid a known motion failure: the H03 A-B-C route reads letter by letter
date: 2026-11-22
discipline: direction
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 keyframes A/B/C were developed as stills for a full round; in motion (H04 M1, Workbench) the word built up S -> PS -> IPS -> TIPS -> TIPSY, read 'TIPS' for 0.83 s (Y cropped) and completed at the speed peak (50 m/s, 40 deg/s at f104). Director's stop condition triggered.

**Cause (verified):** Coplanar fronts seen from a camera coming round the end of the row are foreshortened in order of distance, so they become readable near to far (already recorded for Proof 02: 'true simultaneity needs vertical cropping (a tilt)'). Verified by measuring two routes on identical letters: M1 (lateral) first letter -> full word 1.29 s with a wrong word; M2b (vertical arc round the word's centre, whole word in frame) 0.29 s, no wrong word (word_legibility ID passes).

**Fix:** Prove the reveal in motion (Workbench + ID pass, a few minutes) before any still-frame round; for a simultaneous discovery change elevation with the whole word in frame (M2b) instead of travelling past the row.

**Check that now catches it:** analyze_h04.py events_proxy (first_letter -> first_confident_word gap, wrong-word run) and the per-frame reading string on every route candidate; LEG-EARLY-PARTIAL.

**Evidence:** productions/tipsy_hybrid01/hero/motion/H04_M1/review/STOP_REPORT_M1.md; motion/H04_M2b/qc/motion_metrics.json
