---
title: AI music follows tempo and instruments, not times in seconds: make sync in the edit
date: 2026-12-03
discipline: editing-audio
cause_status: suspected
production: micaf_ident01
---
**Symptom:** ElevenLabs Music v2.5 (Higgsfield) was prompted with a timeline in seconds (climax at 8.8 s, break at 12.4 s, resolve at 14.8 s). Three takes came back at exactly the asked 120 BPM, but none placed an event at the asked times: M1 built steadily to a peak at 15 s with no climax or break; M2a/M2b put their big hits on their own 2- or 4-second phrases.

**Cause (suspected):** The model honours tempo, metre, instruments and mood; the timecodes in the prompt were not followed in any of three takes (MEASURED: onset and RMS analysis, diag/music_analysis*.txt).

**Fix:** Ask for the tempo that fits the picture's events, then edit: delay the take so its bar downbeats sit on the picture's grid, remove whole bars (20 ms crossfade ending on the downbeat) so its biggest hit lands on the payoff, and put exact-frame hits on separate one-shot effects (D1 drum hit). See productions/micaf_ident01/stages/blocking/v14/sound/mix_v14.py.

**Check that now catches it:** Measure the take's tempo and bar phase (spectral-flux comb fit) before planning the edit; sync-check.mjs --cues-file on the muxed file (offsets within 100 ms on burst, cut, resolve).

**Evidence:** productions/micaf_ident01/stages/blocking/v14/sound/SOUND_REPORT.md
