---
title: outline_clean assumed light-on-dark when a trace did not record its foreground mode
date: 2026-11-30
discipline: identity
cause_status: verified
production: micaf_ident01
---
**Symptom:** outline_clean.py reported TRACE-IOU 0.0009 (FAIL) on the MICAF trace, whose own fidelity was 0.9988

**Cause (verified):** logo_reconstruct did not write its fg mode into the trace JSON, and outline_clean defaulted a missing fg to 'light'. The MICAF logo is dark on white (the trace used fg=auto, which resolved to dark), so the cleaned outline was compared against the inverted mask.

**Fix:** outline_clean now uses data['fg'] or 'auto' (logo_reconstruct's default); logo_reconstruct now writes 'fg' into every trace. Re-run gave TRACE-IOU 0.9967, max move 0.931 px.

**Check that now catches it:** python3 outline_clean.py brand/trace/micaf_full.json --out brand/clean/micaf_clean -> PASS IoU 0.99674; studio-identity-typography tests/test_identity.py OK after the change

**Evidence:** productions/micaf_ident01/brand/clean/micaf_clean_clean.md
