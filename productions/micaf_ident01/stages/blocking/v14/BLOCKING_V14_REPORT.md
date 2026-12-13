# MICAF ident 01: Direction A "Light in the cut", blocking v14 (V42 packets at their own speeds)

**Status (3 Dec 2026): nothing is approved.**
- v14 is a 320×180 blocking proof: v13 with one change, after your answer below.
- No sound, motion stage or final render was started. Nothing paid was used.

## Your words (verbatim; `notes/DIRECTOR_NOTES.md`, "v14 brief")
Asked "After watching v13, how should the light in the strands go?", you chose: "Packets at own speeds".

**How v14 reads it** (`V14_DESIGN.md`).
- Each strand's packets now travel at their own speed: between 0.75× and 1.25× the act's speed curve, chosen at random
  per strand, so neighbours overtake one another.
- Every strand keeps the curve's shape: faster into the fold, calmer after.
- Nothing else changes: the mirror, the timing, the dim between packets, the burst and the gold strand.

## Where it stands (MEASURED unless marked)
- **Length and frames.** 468 frames, 19.5 s, cut f306 | f307, as v13.
  - Only f138–292 were rendered. The packets are off before f140 and after f290, so the rest are v13's frames.
  - The overlap f138–140 and f290–292 is identical to v13 (0 code values, `diag/check_reuse.txt`).
- **The speeds** (`diag/check_speeds.py` → `diag/speeds_v14.txt`). Each strand's packet speed is measured from
  consecutive frames: the shift along the strand that best matches the next frame.

  | f160–279, 62 frame pairs on the parallel wall | v13 | v14 |
  |---|---|---|
  | fastest strands against slowest (90th / 10th percentile), median | ×1.15 | **×1.53** |
  | the same, range | ×1.03–1.63 | ×1.40–1.97 |
  | median speed against the plan (e.g. f188, plan 8.7 px a frame) | 8.7 | 8.6 |

  - On the upright wall at f188, v13's strands ran at 8.5–8.7 px a frame. v14's run at 6.6–10.2 (10th–90th
    percentile).
  - ±25 % should give about ×1.5, as measured.
- **Nothing else moved.** Frame brightness within 0.1 luma of v13 at ten frames f150–280, for example 18.2 / 18.2 at
  f188 and 39.1 / 39.0 at the burst (f212). Along-strand contrast 1.94 (v13 1.96) at f188 and 2.19 (2.18) at f247.
  Gold against the median strand 3.00 / 3.09 (v13 3.02 / 3.07). See `diag/check_v14_light.txt`.
- **The packets still flow one way.** The global pan estimate still locks onto them in 34 of the 62 frame pairs (v13:
  40), at about 50–64 %W/s on the upright wall.
  - Spreading the speeds breaks the lock-step between neighbours but not the shared upward direction. INFERRED: a pan
    estimate will read any field flowing one way at similar speeds.
  - Whether it still reads as one block at speed is for your eye.
- **Checks** (recorded with `gate.py record-qc`). Plan checks: 44 of 52 pass, the same eight fails as v13:
  - five of v11's own (SPECTRUM-COVER, FACE-SAT, CUT-GREY-A, GLINT-SPILL, COMB-SEAM);
  - JOIN-TAIL (v12's keystone corner);
  - COMB-EVEN 0.846 and ROLL-COVER 0.7204, the packets dimming strands below the checks' luma 40.
    - v13 verified this by rendering the same frames with the packets off; they passed.
    - With the packets off, v14's shader draws exactly v13's: the speed only scales the packets' phase.
- **Pan kicks** (`diag/check_kicks.py` → `diag/check_kicks.txt`). video_motion warns [154, 195, 199, 236, 276, 451]
  (frame-list indices; frame = index + 1).
  - f200–202 and f234–237: V entering and leaving the frame, as in v13. f234–237 were verified with the packets off in
    v13; f200–202 is the same motion reversed (INFERRED).
  - f155 and f277: no kick on the PNGs (≤ 0.6 %W/s, v14 and v13 alike). INFERRED: the mp4 encode.
  - Where v13's packets read as a pan, at f193–195 (88–101 %W/s) and f278 (45.7), v14 reads 0.1–0.3. At f239 v14
    still reads 73 %W/s (v13 71).
  - Camera A: PASS. Camera B: CAM-EASE-ENDS-START (by design since v04). Cut and beams: PASS. Media: v13's windows.
    Flash proxy: at most 2 transitions a second, peak 0.08 at f323.

## Watch first
- `review/review_x3_view.mp4`: v14 at normal speed, ×3 to 960×540 for viewing (not a higher-resolution render).
- `review/compare_v13_v14.mp4`: v13 | v14 side by side, labelled, each ×2. The two differ only in f141–289.
- `review/review.mp4`: v14 at 320×180 with a caption band; `review/compare.mp4`: the same pairing from `review_pack`.
- `sheets/kymograph_v13_v14.png`: light along six neighbouring strands against time (f152–189), v13 above v14. Each
  packet is a streak whose slope is its speed. In v13 every slope is the same; in v14 they differ.
- `sheets/light_v13_vs_v14.png`: v13 | v14 at f186, f188, f190, f200, f204, f246, f248 and f250.
- `review/act_full/`: every frame of seven stretches of the act at full size (made for the critic).
- `diag/p1_sheet.png`: the proof, f186–191 consecutive, v13 above v14, ×3.
- `review/critic_1.md`: critic 14, verbatim; its claims measured in §1.1.

## 1. What the critic saw (critic 14, `review/critic_1.md`, verbatim, recorded with `record-critic`)
This time the critic also had every frame of seven stretches of the act at full size (`review/act_full/`). It ranked
three problems (OBSERVED by it, with its own INFERRED readings):
1. **The light does not read as alive.** On the slanted wall on the way in (f145–170) it could not see packets. Upright
   (f180–195, f242–255) the strands look broken into evenly bright dashes with no readable head or tail. Stills cannot
   show overtaking, and it saw faint diagonal banding in the thumbnails. "The act's life comes from the geometry, not the
   light."
2. **The flood (f210–211)** is a hard-edged, solid-filled disc that crosses the frame in about two frames. It reads as a
   pop or shockwave, not light flooding out along the rays.
3. **The point is cluttered** (f203–231): mottled light near it, rays massing into an aliased blob, and the gold strand
   and other rays continuing below it, so it reads as lines crossing.

It also found that the turn back is the turn in reversed and that the wall turns about the gold strand without sliding.
The unfold mirrors the fold, with the point rising and descending on matching eased curves. The gather goes from the
edges inward, both sides alike. The gold strand was the clearest line in every frame it examined.

### 1.1 Its claims, measured (`diag/check_critic14.py` → `diag/check_critic14.txt`)
| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Neighbouring strands' packets do not visibly overtake; the thumbnails hint at one diagonal pattern. | **REFUTED (MEASURED)** | Its own test, a kymograph (`sheets/kymograph_v13_v14.png`, f152–189, six neighbouring strands). Each packet is a streak whose slope is its speed: one slope in all six of v13's panels, different slopes in v14's. Per strand speed ×1.53 between the 90th and 10th percentile (v13 ×1.15). INFERRED: the banding is the thumbnails' half-size view of random phases. |
| 2 | Upright, the strands look like evenly bright dashes with near-black gaps and no head or tail. | **"Near-black" REFUTED; "no head or tail" REFUTED (MEASURED); the look is for your eye** | No part of a strand falls below luma 40. The median minimum is 50–57 against a maximum of 108–111 (f188, f247, f256). Around each peak, the light falls to half-way within **3 px ahead** of it (up the strand, the way it travels) and **18–26 px behind**: a sharp head and a long tail, also visible in the kymograph. Two critics in a row have read the upright packets as dashes at this size. |
| 3 | On the slanted wall on the way in (f145–170) no packets can be seen; on the way back they can. | **CONFIRMED in part (MEASURED); by design** | On a slanted 1-px line the pixel steps alone vary the light 1.25–1.44 along a strand (the same frames rendered with packets off). With packets: 1.86–1.89 at f160–172 on the way in, 2.07–2.17 at the same angles on the way back (f262–268). The dim deepens as the wall turns in (pa 0.44 at f150, 0.61 at f160, 0.80 at f188) but is already 0.80 at f262 on the way back. So the light is weakest at the start of the turn. The plan builds the energy into the fold and lets it calm after, so the light is not mirrored (D-51). |
| 4 | Fast packets at 24 fps risk a wagon-wheel effect (seeming to stand still or run backward). | **REFUTED (computed from the plan)** | The fastest strand moves at most 21.1 px a frame (f200) against a packet spacing of 84 px: 0.25 of the spacing. The critic's own threshold is 0.5. |
| 5 | Frame-to-frame change nearly stops in the holds, so the light adds little change. | **CONFIRMED, relative (MEASURED)** | In the upright holds (f182–189, f244–252), where only the packets move, the mean change is 2.1–10.7 luma a frame. While the geometry moves it is about 20–40. The light is quieter than the geometry (D-51). |
| 6 | The flood is a 2-frame, hard-fronted, solid disc and could read as a flash. | **As v13 (MEASURED there; v14 within 0.1 luma)** | Mean luma +33 % over three frames to f212, settling over six. The front is fast by design: radius 46 → 124 → 185 px at f210/212/214. Its edge falls about 37 luma over 30 px. A flood along the rays instead is open in D-51. |
| 7 | The gold strand and other rays continue below the point, so it reads as a crossing; light near the point is mottled. | **By design; mottling INFERRED** | Every ray continues below V with its own side's colour, as in your v09 f159 (v12 render 2, D-49). Near V the rays are under 2 px apart, so packet heads and the rays alias there (v12 `check_cover_tunnel.txt`). |
| 8 | The pan warnings during the turns may mean the turning wall looks as if it slides. | **INFERRED: the packets, not a slide** | Where the estimate locks during the turn it equals the packets' speed: 37.8 %W/s at f168 is 5.0 px a frame, and the packets move at 5.2. The same estimate on packets-off frames at the start and end of the turns reads 0.0–0.4 (v13 `diag/check_kicks.txt`). The peak of 190.8 %W/s is V leaving the frame (f235). |
| 9 | At f288 maybe only the top-left corner goes black. | **REFUTED (MEASURED)** | Lit share of the two corners: top-left 0.205 → 0.152 → 0.081 → 0.014 → 0 (f287–291); bottom-right 0.270 → 0.216 → 0.154 → 0.069 → 0.024. Both go out together. |
| 10 | After the cut the line's top end leaves the frame edge at f309–312; a needle-thin tail at f316–318. | **Top end REFUTED; tail CONFIRMED, known** | The upper end touches the frame edge in every frame f305–319 (v13 `diag/check_critic13.txt` §6; these are v13's frames). The tail is PLAN-JOIN-TAIL (8 frames, f316–323), the keystone's corner, open in D-16. |
| 11 | f25/26 pop, f19 tint, f46–48 bar, f97–106 cut clearing, beams as flecks (f321–341), grey V (f357). | **Frames v14 does not change** | Seen by earlier critics. Open: the beam build, CUT-GREY-A, D-25 and the earlier items. |

## 2. Open decisions (yours)
- **D-51 answered after delivery (3 Dec 2026): "Keep v14 as built"** (`notes/DIRECTOR_NOTES.md`). v14's light stays as
  it is; the options below are not taken. This is not a stage approval. The rest of this list stays open.
- **D-51, the light, as it stood at delivery.** Built: packets at their own speeds (±25 %), and they now overtake (§1.1, claim 1).
  Critics 13 and 14 both found the light quieter than the geometry. MEASURED: in the holds the packets change the frame
  2–11 luma a frame, against 20–40 while the geometry moves. Still open, none built:
  - **the light at the start of the turn:** a deeper dim from f150 (now 0.44 rising to 0.80 by f188), so the packets
    read from the start of the turn. This would make the light symmetric with the way back (claim 3);
  - **more contrast**: a deeper dim, or brighter heads against the tail. Two critics read the upright packets as dashes
    at 320×180;
  - a wider spread of speeds (for example ±40 %);
  - brighter between packets;
  - a burst that runs out along the rays instead of a round front (critic 14's second point);
  - faster or slower packets overall.
- **D-50, what is left:** a longer hold at the fan; a longer upright beat; a beat at the slant before the gather (the
  gather starts 4 frames before the roll back ends, as in v11–v13).
- **D-48**, the line motion near the point: keep, slow it, or judge it at the motion stage with blur.
- **D-49**, how close to v09 f159, and spreading the fan's colour evenly by angle.
- **D-4**, the length: 19.5 s, 2.5 s over the 17.0 s that "Add about 2 s" set.
- **D-16**: the proposed amendments, unchanged from v13 (COMB-EVEN and ROLL-COVER on a packets-off render;
  JOIN-TAIL by the strand's own pixels; JOIN-WIDEN's limit).
- **Unchanged and still open:** D-17 the join (for your eye), the beam build (f318–343), D-25 the exit, the two short
  states, and D-32, D-33, D-27, D-28, D-23, D-20 and D-22.
- **Next stage.** Sound, the motion stage (480×270, with blur) and a final render all wait for your own words.
