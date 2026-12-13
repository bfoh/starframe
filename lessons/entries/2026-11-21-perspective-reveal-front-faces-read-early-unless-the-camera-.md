---
title: Perspective reveal: front faces read early unless the camera stays inside the extrusion band
date: 2026-11-21
discipline: camera
cause_status: verified
production: tipsy_pilot001
---
**Symptom:** v1-v3 paths showed readable front faces (fragments) before 10 s or revealed too late (LEG-FIRST 280)

**Cause (verified):** Any camera position with y < 0 (in front of the face plane) sees front faces; only inside 0 < y < depth (between letters) are faces edge-on or hidden

**Fix:** Keep the camera in the T-I room (0<y<8 m) until about 9.8 s, cross y=0 just before the reveal; measure with word_legibility on an every-frame ID pass

**Check that now catches it:** word_legibility.py LEG-EARLY-WORD/PARTIAL/FIRST on the ID pass

**Evidence:** productions/tipsy_pilot001/stages/blocking/v3_id, v8_id_all/qc_legibility.json
