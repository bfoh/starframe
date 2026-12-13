# MICAF ident 01, blocking v04: V1–V7 on top of v03

**Status (1 Dec 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
After the v03 report and the question "Build v04 with V1–V7, using V1-a for the push entry?": **"Yes, build v04"**.

That is a go-ahead to revise with V1–V7 and V1-a. It is not an approval of any stage.

## Not decided, so unchanged in v04
- **D-17:** v03's cut on the last bar stays.
- **D-20:** the tear opens over f25–28, as in v03.
- **D-16:** the PLAN-ENTRY-STEP limit (≤ 8 for rises and drops) is unchanged.
- **D-22:** the end spark lands on T1 in the lock-up framing. It does not land on the opening spark's pixel; the
  17 px offset stays.
- **D-23:** the first act's timing is unchanged (the push starts at f73).
- **Still open:** D-1, D-4, D-5, D-6, D-8, D-11.
- **No paid generation.**

## What changes (v03 → v04), and the check that proves each
| | Problem in v03 (report §4) | v04 | Proving check (`scripts/plan_qc.py`) |
|---|---|---|---|
| **V1-a** | The cut card dims and warms into a flat orange, then brown, triangle as the camera reaches it (VERIFIED by diagnostic renders) | The cut's light moves to its **edges**: a white rim held at a constant ~3 px on screen, at strength 4, from f108 to the crossing. The cut's interior stays white until f118, then clears by f126 (no warm colour), so the bright bar field shows through the notch. The bars come up earlier (gain 0.8 by f122) so the window is lit when it opens. The lower cut does the same | **PLAN-CUT-LEAD**: each frame f100–146, the median luma of the cut's 3 px inner edge band ≥ the 95th percentile luma outside the cut |
| **V2** | Grey bars, flat orange boards, bars going out in groups | Bar width capped at 0.02 m (was 0.045). The lightest bucket is gold #FFE6A8 (saturation 0.34), not #FFF0D6 (0.16). The light buckets fade through #FE8F40 instead of by strength alone. The 12 bars that stay most visible go out **one a frame, nearest first** (out at f168–179). The next 40 go out f160–167; the rest f156–163 | **PLAN-BAR-GREY**: largest dim-grey share (saturation < 0.25, luma 40–170, among pixels with luma > 40) over f156–178 ≤ 0.05. **PLAN-BAR-ONEBYONE**: largest one-frame drop in lit components over f167–179 ≤ 1 |
| **V3** | The cut greys up from f238, before the keystone; the order is squeezed | The keystone's sweep (f240–247) and seal (f247) are unchanged. The cut's rim lights at the seal (f248, strength 2.5, glare). The interior fills f248–251, so it passes the grey band in about 1 frame | **PLAN-CUT-ORDER**: the first lit cut frame ≥ the keystone's seat frame. **PLAN-CUT-GREY-B**: frames f236–256 with ≥ 100 neutral px whose median luma is 40–170 ≤ 2 |
| **V4** | Two hairlines, two dots, 3 frames of black | The exit starts 5 f earlier (faces and type f337; hold 2.22 s). The faces wipe back the way they came (V6). The lower cut collapses and goes out first (f340–345). The upper cut closes into its hairline (f344–349), the hairline runs back into T1 (f348–351), and the spark flares at T1 and goes out (f349–352). Black from f353 | **PLAN-EXIT-ONE**: at most 1 lit component, f347–358. **PLAN-EXIT-T1**: the last lit frame's centroid ≤ 3 px from T1. **PLAN-EXIT-BLACK**: ≥ 8 black frames at the end |
| **V5** | Camera B barely moves f181–193 (0.04 of its pull-back) | Camera B leaves the cut already moving. It uses a quintic with start velocity 0.5 instead of minimum-jerk; it still lands at f250 at zero speed and is 0.983 there by f240. The Bridge gets a 1 cm gold edge rim at 2.2 (it glares) from f184. Its fill stays 1.3. The rim follows the bar's widening and leaves with the keystone's sweep | **PLAN-CAMB-START**: camera B progress at f193 ≥ 0.10. PLAN-KEY-CAM (≥ 0.97 at f240) still holds |
| **V6** | The faces fill uniformly through muddy brown | The face sweeps left to right along the brand gradient over f44–74, at full level behind the front (0.8), after the second strike's ignition has settled. MEASURED in v03, before the faces had any light (f28–36), 2100–3300 of the mark's 3860 px already read value ≥ 40 at saturation 0.15: the cut's glow. **The sweep alone cannot fix that**, so the cut's strength after ignition is lowered: peak 6 at f31 (was 8 at f36), 1.5 from f44 (was 4–5). The spark is gone by f40 (was f60). At the exit the faces wipe back the way they came, not by fading | **PLAN-FACE-SAT**: every frame f44–80 and f337–350, the median saturation of the block's pixels with value ≥ 40 ≥ 0.6 |
| **V7** | The glint is ≤ 22 px and cannot be seen | The glint becomes a 0.12 m streak (≈ 11 px at the lock-up) at strength 10. It runs **along the cut's edge** over the red face (VL → VA → T1), then along the lower cut's edge (T2 → B2), so it is light on colour, not white on white | **PLAN-GLINT-SEEN**: frames f283–342 with ≥ 60 px changed by > 20 levels against f286 ≥ 12 |

**Kept from v03:** everything else, including:
- the strikes, the shred and the bar field's depth and colour order;
- the last bar and the cut on it;
- the beams, the pillar sweeps and the keystone's sweep and seal;
- the type and the lock-up.

**Every new pixel check runs on v03 first,** to see it fails where v03 failed, before its v04 value is trusted.
