# v10 render 4: the two critics' claims, measured

Critic reports, saved verbatim: `critic_1.md` (critic 3) and `critic_2.md` (critic 4). Both were recorded with
`gate.py record-critic`, which is not a gate.

Scripts: `../../diag/check_c3.py` (the gold line's position in every frame, v10 and v09) and `../../diag/check_c4.py` (beat
timing, stripe onset, the f104 shape, the keystone). Frames are render 4 at 320x180 (now in `render4/frames/`). Labels:
- **MEASURED**: read from the pixels.
- **VERIFIED**: a test reproduced the cause.
- **INFERRED**: a reading, not tested.

| # | Claim | Who | Verdict | Evidence |
|---|---|---|---|---|
| 1 | f102–117: the transformation goes by too fast to read. The clear takes ~3 frames, the gold line is alone for ~3, the striped M lasts ~2. Both critics ranked it first. | both | **CONFIRMED (MEASURED)** | See (a) below. |
| 2 | The hatching goes half by half, right before left (critic 3), or as a hard front, a wipe (critic 4), not band by band from the gold line. | both | **Partly confirmed (MEASURED)** | See (b) below. |
| 3 | At f104 a rounded dark shape reaches past the V's straight sides. | both | **The rounded shape is by design; reaching past the V is NOT CONFIRMED (MEASURED)** | See (c) below. |
| 4 | The gold line drifts right by about 11–19 px with no change of slant. | both | **CONFIRMED (MEASURED); cause VERIFIED** | See (d) below. |
| 5 | f199→f200: the strand pops into the keystone and does not widen. | both | **CONFIRMED that the widening starts with its largest step (MEASURED)** | See (e) below. |
| 6 | The gather opens on the upper-left first (critic 3); critic 4 saw it as roughly symmetric. | critic 3 | **NOT CONFIRMED (MEASURED)** | PLAN-GATHER-ORDER: the two sides differ by 0 strands as shares of their reach; the largest difference is 0.79 of a strand, at f182. |
| 7 | The wall reads two-tone, with no vermilion middle; no pulses are visible. | both | OBSERVED by both critics; not measured this round | Two-tone is D-41. The pulses dim strands by at most 35 % and travel 0.03 m per frame. At strip size they may not show. Judge at speed. |
| 8 | High frame-to-frame change on the wall (risk of crawl). | both | **INFERRED** cause | See (f) below. |
| 9 | Things in the unchanged frames. | both | **Not changed by v10 (MEASURED: these frames differ from v09 by ≤ 2 code values)** | See (g) below. |

**(a) Claim 1, timing by frame.**
- **The cut's white** (luma > 200 inside the cut) runs 440 / 316 / 121 / 45 / 17 / 3 / 0 px over f103–109. The bulk goes in f104–105.
- **The gold strand** (gold px) reads 17 at f107, 266 at f108 and 373 at f110. It spans the frame two frames after it appears.
- **The face's gaps** (share of face px with luma < 12) read 0.000 at f112, then 0.104, 0.220, 0.399, 0.455 by f116.
- **Lit px outside the M's outline** read 904 at f116 (the gold strand alone), 1441 at f117 and 18186 at f130.
- **The striped M** (gaps open, nothing grown past the outline) is f115–116: 2 frames.
- **The reference grammar** (NF_01): a hairline alone for 1.13 s, then 1 → 45 strands over 1.7 s.

**(b) Claim 2, gap onset by distance from the gold line.**
- Bands are 10 px wide, measured perpendicular to the gold line, from −60 to +50 px.
- The median frame at which a face pixel first goes dark is f114–f118 in every band.
- The 10th percentile is f113–f116 in every band, so no half opens before the other.
- The front does sweep outward, at about 8 px per frame. At that rate the eye reads it as a wipe.

**(c) Claim 3, dark pixels at the cut.**
- Dark px (luma < 12) inside the outline: 12 at f104, 9 of them on the face (v09: 368 / 23). At f105: 459, 17 of them on the face (v09: 893 / 16).
- So the cleared area stays inside the cut; it is no larger than in v09.
- The rounded shape is the iris clearing outward from the cut's centroid, before it reaches the V's sides.

**(d) Claim 4, the gold line's drift.**
- **Where the line meets the bottom row:** 105.1 px at f110, 108.9 at f130, 114.8 at f160, 117.2 at f180, 118.9 at f198.
- **Top row:** 230.6 → 244.3 px.
- **Angle:** 54.96° ± 0.02° throughout.
- **Speed:** smooth and slowing, 0.19–0.22 px per frame over f110–150 and 0.05–0.13 px per frame over f180–197.
- **Cause, VERIFIED:** camera A keeps its aim point on one pixel and pushes in. The aim point sits 19.1 px (perpendicular) from the gold strand at f110, and the push enlarges the picture ×1.591 by f198 (planned strand spacing 6.8 → 10.9 px).
  - The scale was fitted from f110 and f198 only.
  - It predicts the line's offset at f130, f150 and f170 as −9.2, −12.6, −15.2 px.
  - Measured: −9.3, −12.7, −15.2 px.
  - It is not a sideways move of the camera.
- **Why it has to move:** where the line ends is fixed by shot B's first frame (PLAN-CUT-MATCH 0.121 px), and where it starts is fixed by the unchanged f103. v09 moved the same way (111.2 → 118.6 px over f192–199).
- **Not changed in render 5:** decision D-44.

**(e) Claim 5, the keystone.** Frames f199–206 are identical to v09.
- **Mean luma:** 4.94 at f199, then 14.66, 22.36, 28.87, 34.03, 37.56, 37.85 at f205.
- **Bright px** (luma > 150): 652 → 3072 → 5038 → 6516 → 7472 → 7930.
- The keystone does widen over f200–204, but 33 % of its growth (2420 of 7278 px) lands in the first frame: an ease-out that starts at full speed.
- f198 and f199 look the same by design (PLAN-CUT-MATCH 0.121 px, PLAN-CUT-LOOK 7).
- Shot B is not changed in v10: decision D-17 (the join, already open).

**(f) Claim 8, crawl.**
- The strands are drawn 1.5 px wide while the push enlarges the picture about the aim pixel.
- Near the frame's edges, a ×1.0068 change per frame moves a strand about 1 px per frame.
- That is motion, not noise. Whether it crawls at speed is for the Director's eye.

**(g) Claim 9, the unchanged frames.** Every item below is in frames f1–102 or f199–360:
- the f19 pink frame;
- the f46–52 fill bar;
- the f73–100 push that barely shows;
- the beams that look like shards, f209–228;
- the frayed pieces, f223–240;
- the f247 pan spike;
- the f249 grey V;
- the glint spill at f285–292 (PLAN-GLINT-SPILL fails at 195 px, as since v0x);
- the mark's colour at f99 against f295;
- the exit fragments, f336–339;
- the compressed outro.

They are listed in the report for the Director; v10 does not touch them.

**What changes in render 5:** item 1 and, as a consequence, item 2. The comb's clock is retimed, as set out in
`../../V10_DESIGN.md`, "Render 5". Item 4 is the new decision D-44; item 5 belongs to the open decision D-17 (the join).
