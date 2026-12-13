---
title: The visible 'projector beam' was the studio rig scattering in the haze; keeping the rig dim to save the beam starved the gold
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** c4 v3 (spent timing): a critic saw 'the gold side much darker than the white side ... light draining off the reel'; the reel fell to 0.320 mean luma at f142 (v2 0.521)

**Cause (verified):** A/B look test F (rig invisible to volume scatter): f30 halo 0.060 -> 0.003, f80 halo 0.095 -> 0.038 (alpha mask): the beam seen f15-30 came from the rig at studio 0.15, not the projector spot (off until f30). So the studio could not rise without swelling the haze (v2), and held at 0.15 it left the forming gold unlit

**Fix:** rig_volume=split: every rig light becomes a haze-only copy on the v3 timing (camera/diffuse/glossy/transmission off) plus a surface-only original (volume scatter off) on studio=follow (0.15 + 0.85 x solid share). Look test H: beam unchanged (f30 halo 0.053, f80 0.097); v4 full render: halo peak after f100 0.062 (v2 0.220), reel min after f100 0.524 (v3 0.320), transform 7/7, gold f208 all PASS

**Check that now catches it:** sequence_light_qc --mask (subject and halo series) on every turn or transformation

**Evidence:** productions/bench_homemade/stages/motion/c4_light_to_object_v3/review/CRITIC_A.md
