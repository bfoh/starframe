---
title: Global clay override made a volumetric beam opaque
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: 
---
**Symptom:** Projector beam rendered as a grey solid cone blocking its own light at blocking stage

**Cause (verified):** view_layer.material_override replaces volume-only materials with an opaque surface

**Fix:** bl.set_stage disables the clay override when any used material has a Volume output

**Check that now catches it:** blender_test_render_gates (clay override disabled with a volume)

**Evidence:** demo_projector_beam v1, 20 Nov 2026
