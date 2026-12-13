# Director checkpoint H04: lighting corrections + cinematic camera feasibility (22 Nov 2026)

**Status: DELIVERED FOR REVIEW. Nothing is approved.**
- **Motion:** blocking in Workbench clay. Your order: "Produce an inexpensive Workbench or similarly low-cost blocking preview".
- **Lighting:** four 1280x720 stills at H03 settings, two studies × B and C.
- **Not used:** no Seedance or other credits, no Cycles animation, no 7 s full-quality render, no finishing.
- **Geometry:** the C2 master is unchanged.
- **Smoothed P/S:** recorded as experimental look development only, per your Part 1 decision, and not used anywhere in H04.
- **Earlier work:** the H02 and H03 renders and scenes are untouched.
- I stop here.

Paths below are under `hero/` unless noted.

## Look first (in this order)
| # | Deliverable | File |
|---|---|---|
| 5 | Normal-speed review videos | `motion/H04_M1/review/review.mp4` (H03 route, 7 s); `motion/H04_M2b/review/review.mp4` (alternative, 10 s); side by side: `motion/H04_M2b/review/compare.mp4` |
| 7 | Important moments | `motion/H04_M1/review/moments.png`, `motion/H04_M2b/review/moments.png` |
| 4 | Trajectory and speed plots | `motion/H04_compare_M1_M2b.png` (speed, rotation, letter size, legibility on one time axis; plan and side paths); per route: `motion/H04_*/qc/camera_path.png`, `camera_speed.png`, `motion_curves.png` |
| 6 | Recognition timing | `motion/H04_M1/review/STOP_REPORT_M1.md` (table) and `motion/H04_M2b/review/PROPOSAL_M2b.md` |
| 8 | Cinematography critique | the same two reports; AI viewers: `motion/H04_M1/review/AI_VIEWER_M1.md`, `motion/H04_M2b/review/AI_VIEWER_M2b.md` |
| 3 | Low-cost A→B→C motion proof | `motion/H04_M1/` (route `scripts/route_h04.py M1`) |
| 1 | Two B/C lighting comparisons | `review/H04_lighting_sheet.png`; frames `renders/H04_L{1,2}_{B,C}/`; scenes `scenes/H04_L{1,2}_{B,C}.blend` |
| 2 | Recommended lighting | `review/H04_LIGHTING_REPORT.md` (L2, corrected card = option set `L2R`) |

## What I found, in short

**1. A→B→C triggered your Part 6 stop condition** (MEASURED, ID-pass legibility proxy):
- The word builds up S → PS → IPS → **"TIPS"** (0.83 s, Y cropped) → TIPSY.
- It completes at f104 (4.29 s), at **50 m/s and 40 deg/s**, next to the speed peak.
- B→C does shrink rapidly: the tallest letter goes from 75.9 % to 33.7 % of the frame height, with linear size halving in 1.23 s at the fastest point.
- camera_qc fails on an aim kick at B, a tilt reversal.
- The AI viewer (not blind) called it "exactly the 'travel past giant letters and pull away' the intent rules out".
- I have not disguised it with lighting, atmosphere or Seedance, and I have not changed the lens or added a zoom.

**2. Minimum meaningful alternative: M2b** (a proposal):
- The same A start, C end, letters and 28 mm.
- The camera cranes up and over to an apex above the word, floats while all five fronts tip into view together, then descends the same arc to C. It runs 10 s.
- MEASURED:
  - first letters → TIPSY in **0.29 s** (M1: 1.29 s), with no wrong word;
  - the word completes at **17 m/s, 12 deg/s**;
  - 2.0 s hold;
  - camera_qc passes, apart from the CROSSING warning, which both routes share.
- The AI viewer (not blind): "**No**, the letters never appear one by one".

**3. M2b's weakness, and the real decision: scale.**
- To keep the whole word in frame at 28 mm, the camera must be about 66–80 m away. At that distance the letters are 22–36 % of the frame height, and both viewers and I see "an object on a table".
- Closeness gives scale but crops the word, and cropping is what makes the reading sequential (M1, and the Proof 02 lesson).
- Without a zoom, the scale beat and the recognition beat cannot be the same image. Retiming does not change this.

**4. Lighting:**
- **L2 (reflected environment)** is the only study that fixes B's dark sidewalls without lifting the blacks:
  - sidewall detail 0.016 → 0.158;
  - black level unchanged at 0.0042;
  - C contrast 6.3 → 7.2;
  - darker backdrop.
- **L1 (raking key)** lifts everything: B black level 8× higher, and C's front falloff flattened from 0.149 to 0.049.
- **L2's floor defect in C** (corner 0.044 → 0.196) is corrected in `L2R`, which brings the corner to 0.074. That is verified at probe size only.
- C's front faces are still not sculptural in either study.

## Decisions only you can make
| ID | Decision | Options (none started) |
|---|---|---|
| D-H4-1 | **Reveal structure** | (a) M2b as is; (b) M2b with a close, low pass along the letter tops first (scale without legibility; about +2 s); (c) a low, monumental route like M1 with a choreographed reading order (T first, whole letters, no wrong word), which stays a build-up; (d) something else |
| D-H4-2 | **Duration** | M2b runs 10 s (7 s measured 76 m/s and 80 deg/s on this geometry). Is 9–10 s acceptable? |
| D-H4-3 | **End frame C** | keep it frontal at 5 m (provisional), or end lower (about 2 m, slight up-tilt) so the lock-up keeps monumental scale. Both viewers called the current C "a slide" / "a title card" |
| D-H4-4 | **Opening** | keep the H03 A frame (the S curve is visible at f001, which your A note warns against), or start above the S's top |
| D-H4-5 | **Lighting direction** | adopt L2R? If yes, render L2R at full size for B and C (about 40 min) after D-H4-1, and give C's front faces sculptural shaping as the next small study |
| D-H4-6 | **Human blind viewer** | both AI viewers knew the word, so Part 5's real answer needs people who don't. Who should view `review.mp4` cold? |
| D-H4-7 | **C2 status** | your H04 order calls C2 "the authoritative C2 brand geometry", but D-P3-2 (formal approval) is still recorded as open. I record approval only from your own words |

## Evidence notes
- **AI viewers:**
  - Two separate `zero-context-critic` agents, each working from a neutral folder of stills.
  - **Both said they suspected "TIPSY" from project context** before the first frame, so their times are optimistic. Neither is a human blind viewer.
  - Their checkable claims were verified against the measurements. One correction: the M2b descent peaks at 35 deg/s, not 37.
  - One of their findings was real and new: a smooth 2° tilt reversal at M2b's apex (f66) that camera_qc does not flag.
- **M2b's LEG-FIRST:** recorded as FAIL against a target frame carried over from M2 v1 by my error. The first legible frame (f109) lies inside the design's float window (f73–f123). The check was not re-run with a window chosen after the result.
- **Workbench clay** judges choreography only. Its hold frames differ slightly frame to frame: render variation, cause not investigated.
- **M2 v1** (`motion/H04_M2/`, with NOTE.md) was the first build of the alternative. Its measured faults (recognition at 42 m/s, an aim kick, extra rotation from an aim blend) led to M2b and two new lessons.
- **Lighting comparisons** are at H03's exact settings. 32 spp probes bias clipping and gold saturation, so they were used only to steer.
- `scenes/H04_L2_C.blend1` is Blender's backup from the first L2 C run, which I stopped to render M2b first. It is harmless; I have left it.
- **Lessons added:** three-stills route failure; aim blending and joins; reflection card in the floor and grazing boost (`lessons/INDEX.md`).
- **QC and critic notes** recorded in `gates.json` (blocking stage). The gates hold no approval.
