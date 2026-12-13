---
title: Dark metal sidewalls mirror the far glow light and match the background
date: 2026-11-22
discipline: lighting-vfx
cause_status: verified
production: tipsy_hybrid01
---
**Symptom:** H03 C v1: sidewalls median luma 0.27, as bright as the navy background (0.23): no side/background separation

**Cause (verified):** the large Glow area lights behind the word are visible to glossy rays; the sidewalls, seen near grazing, mirror them

**Fix:** Glow* lights visible_glossy = False (world_v3 opt glow_glossy=0); they still light the haze

**Check that now catches it:** probe w18 g1 vs w17 base (only glow_glossy differs): sidewall median 0.27 -> 0.136

**Evidence:** productions/tipsy_hybrid01/hero/probes/w17_base, w18_g1
