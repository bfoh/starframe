---
title: The featureless-area proxy depends on render settings: compare paths only at identical resolution and samples
date: 2026-11-22
discipline: qc
cause_status: verified
production: tipsy_proof02
---
**Symptom:** v5 Shot 02 measured a largest flat region of 0.62-0.75 at 960x540/24 spp but 0.34-0.62 for the same frames at 480x270/8 spp, which would have exaggerated v6's improvement if compared across settings.

**Cause (verified):** Sampling noise and the denoiser at 8 spp break large flat areas into smaller connected regions; the gradient threshold is absolute. VERIFIED by re-rendering v5 frames 174-210 at the v6 test settings.

**Fix:** Re-render the reference version at the test settings before comparing (stages/path_v5/clay_480_check).

**Check that now catches it:** Any pixel metric used to compare versions: same resolution, samples, denoise and look, or state that it is not comparable.

**Evidence:** productions/tipsy_proof02/stages/path_v5/clay_480_check; stages/path_v6/flat_region.json
