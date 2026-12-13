# Recipe: monumental emblem reveal (supplement Skill 2)

Status: **proof_rendered** on the HOME MADE emblem (c2 v5; v6 back-first is rendering). Not approved,
not production-ready.

## Intent
The emblem turns out of darkness as a solid, weighty object. Its thickness and a
designed back are visible, and it comes to rest exactly at the approved lock-up.

## Build (`scripts/emblem_reveal.py`)
1. `build_parts(data, {name: glyph}, {name: depth_frac}, bevel=0.006)`. Use per-part depth
   (HOME MADE: reel/play 0.06 H, roof/chimney 0.05 H, side arc 0.04 H). Fronts stay
   coplanar, so `ray_align` keeps the lock-up exact.
2. `pivot(parts)`, then `turntable(piv, frames, 1, 144, yaw_from=...)`. min_jerk, ends exactly at 0.
   `-110` (v2–v5) never shows the back face-on. The v5 critic saw "a few detached floating glints" for
   2.75 s, because the emblem sits within about 20° of edge-on for f1–66 (MEASURED yaw: f1 −110°, f46 −90°,
   f66 −64°). `--opt yaw_from=-180` (v6) starts with the finished back square to the camera and passes
   edge-on in about 20 frames (f60–80). Showing a mirrored emblem first is the Director's call per brand.
3. `camera_settle(cam, frames, 144, yaw_deg=0, pitch_deg=-6, dist_scale=1.08)`. Hold 144–180.
4. Lighting: Skill 5 `looks.title_light_rig(c, lock_cam, subject_size, ring_power=50,
   card_strength=0.2, glint_power=2, pool_strength=0)`, **no rims**
   (`--opt look=rig --opt rim=0`). The **strip ring is ramped in only as the turn ends**
   (`--opt ring_ramp=100-144`, default): mid-turn, the flat fronts mirror the strips.
   The **turn light** is a soft warm band in the world that only glossy rays see
   (`--opt turn_env=0.5`, default): black to the camera, no light on the backdrop. It rises over
   f1–40 (out of darkness) and hands over to the ring (0 by f144), so the lock-up frame is unchanged.
   Without it (v4) the turn was near-black. At 1.5 the gold washes to beige (f100 GOLD-SAT 0.27).
   `--opt env_hold=0.3` keeps 30 % of it at the lock-up. Look test K: the mean-luma drop during the settle
   f118→f142 is 16 % (v5 26 %, which the critic saw as "dims while settling"), and the lock-up gold all
   PASS (FORM 0.447; v5 0.541).
   `--opt rise_in=1-40` (with a back-first start): every rig light, rig emitter and the world
   background rise from black, so the shot still comes "out of darkness" (K3: f1 p99.9 luma 0.004, f12 0.46).
   Emitters are keyed through `looks.keyable_input`. The face card's Strength is a linked input, and
   keying it directly did nothing (K2: f1 still 0.27).

## Prove the geometry (front, three-quarter, side, rear)
`post_render` rebuilds the TRUE solids (no ray_align) and renders orthographic class
views (front red / wall green / back blue) plus clay views at 0/35/90/145/180°:
```
python3 scripts/view_qc.py OUT/views --out OUT/qc_views
python3 ../cinematic-lighting-vfx/scripts/sequence_light_qc.py OUT/frames --out OUT/qc_sequence_light --range 30-144 --hold-from 145 --mask OUT/final_mask_stage.png
```
MEASURED c2 v2: VIEW-COVERAGE, FRONT-WALLS 0, REAR-MIRROR 0.9929, REAR-FINISH 1.0,
3Q-THICKNESS 0.396, SIDE-PROFILE 0.137, all PASS. Silhouette at 1600x900 IoU 0.9914.
`ray_align_flare.json` records how far the backs are scaled for the lock-up (0.7–1.06 %).

## Failures met and fixed
- Every inspection view was empty: `bl.add_camera` aims with a quaternion, so
  `rotation_euler` was ignored. view_qc passed a blank frame. Fix: rotation_mode XYZ, plus VIEW-COVERAGE.
- FRONT-WALLS 0.059 from the ray-align flare, not the bevel (A/B 0.053 vs 0). Fix: inspect the true solids.
- REAR-MIRROR 0.979 under motion-stage denoise and blur. Fix: deterministic inspection settings → 0.993.
- Turn clipping up to 2,739 px (57 % of the lit subject at f87) with metal_studio + 260 W rims.
  The rig with 60 W rims lit the backdrop grey. Rig with no rims (v3): final-frame gold all PASS, but
  a full clip scan still found 2,430 px at f79. The look test had sampled the wrong frames.
  Single-light A/B at f79: ring off → 0 px. Ring ramp 100–144 (v4): **max 1 clipped px over all
  180 frames**, with the final-frame gold unchanged (all PASS). But the turn went dark: p99.9 luma 0.067,
  and a critic saw "a dark smudge followed by a fade-up on a flat logo". The fix is the turn light (v5).
  sequence_light_qc now catches both: v2/v3 fail SEQ-CLIP (0.021/0.019), v4 fails SEQ-LEGIBLE (0.065).
  v5 (turn light 0.5): SEQ-CLIP 8e-6, SEQ-LEGIBLE 0.494, SETTLE 0, all PASS; view_qc 6/6; IoU 0.9914;
  gold f180 all PASS. Its critic still saw the blocks above: an edge-on sliver for 2.75 s and the back never
  shown. Fix: v6 (yaw_from −180, rise_in, env_hold).

## Open
- reel: 3 self-intersecting cap/bevel face pairs (GEO-SELF-INTERSECT on reel.001, every version).
- v5 critic, not yet addressed: the front reads as an even, flat gold face f85–115. An azimuth gradient in
  the turn light (look test B, `env_sweep=0.7`) only darkened it (f100 FORM 0.42 vs 0.66), so it was rejected.
  The turn is also packed into about 1.2 s with no settle, and the ease-out creeps for about 2 s.
- The flat negative control (`--opt variant=flat`) and the 360° loop (`--opt loop=N`) are not rendered yet.
- Untested on the STARBOY ring. Whether showing the back first suits each brand is the Director's call.
