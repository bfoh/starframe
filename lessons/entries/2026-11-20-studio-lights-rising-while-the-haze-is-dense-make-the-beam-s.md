---
title: Studio lights rising while the haze is dense make the beam swell instead of being spent
date: 2026-11-20
discipline: lighting-vfx
cause_status: verified
production: bench_homemade
---
**Symptom:** c4 v2 (light-to-object): a critic saw the beam 'get brighter and bigger while the gold is forming ... then cut out', and 'the studio comes up' was invisible. Mean luma in a ring 3-40 px around the reel rose 0.100 -> 0.215 (f100 -> f126; peak 0.220 at f130) although the plan held the beam constant

**Cause (verified):** A/B at f126 from the saved scene: studio-keyed rig lights (strips, glint, face card) held at their f100 values -> halo 0.085 instead of 0.215, reel 0.476 instead of 0.646. The studio rise (100-150) lit the haze volume (density 1.0 until 120). On a black ground the studio rise itself was only visible through the haze

**Fix:** timing=spent (v3): spot = rise x (1 - share^2), haze density = 1 - share, studio 0.15 until 140 then 1.0 by 170. v3 full render: halo falls 0.099 (max f60-100) -> 0.022 (f126) -> 0.005 (f140), no swell. But the gold was then lit at 0.15 through the whole sweep (reel 0.645 f108 -> 0.320 at f142) and a v3 critic saw 'light draining off the reel'. v4 fix: rig_volume=split (each rig light becomes a haze-only copy on the v3 timing plus a surface-only original) and studio=follow (0.15 + 0.85 x share). Look test H: beam unchanged (f30/f80), halo 0.036 f108 / 0.012 f126, reel 0.746 f108 / 0.631 f126 / 0.530 f145

**Check that now catches it:** halo/reel luma series on every rendered frame; transform_qc; light_qc --gold on the last frame

**Evidence:** productions/bench_homemade/stages/motion/c4_light_to_object_v2/review/CRITIC_A.md, c4_looktest_spent

**Erratum (20 Nov 2026, same day):** the first version of this lesson gave halo 0.340 vs 0.163, reel 0.435 vs 0.223, and a look-test series 0.246 -> 0.067. Those were measured with the mask read as RGB luminance (`convert("L") > 127`): final_mask_stage.png carries the subject in its ALPHA channel, so that mask was 15 stray pixels, not the reel (1,727 px). Every value above is re-measured with the alpha mask. The direction of the A/B and the cause are unchanged.
