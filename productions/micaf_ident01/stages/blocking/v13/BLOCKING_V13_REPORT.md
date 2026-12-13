# MICAF ident 01: Direction A "Light in the cut", blocking v13 (V40 the mirror, V41 light in the strands)

**Status (3 Dec 2026): nothing is approved.**
- v13 is a 320×180 blocking proof built from v12 render 2, after your two messages below.
- No sound, motion stage or final render was started. Nothing paid was used.

## Your words (verbatim; `notes/DIRECTOR_NOTES.md`, "v13 brief")
- Asked "D-50: rebuild the unfold as the mirror of the fold (about +1.25 s)?": "Build the mirror"
- While v13 was being set up:

  > "the animations of the color strands look flat and lame. make it exciting and more cinematic. add this what you
  > are currently doing"

**How v13 reads them** (an interpretation, for you to judge; `V13_DESIGN.md`).
- **V40 the mirror.** The way back is now the way in, reversed: roll out, upright, fold, burst, hold, unfold, upright,
  roll back. v12 unfolded the fan while the wall was already rolling back.
- **V41 light in the strands.** The strands' geometry, spacing, colours and the roll are unchanged (D-39, D-41, D-46,
  D-47). The life goes into the light:
  - **packets:** each strand carries comets of light, a bright head with a fading tail;
  - **energy:** the packets speed up, and the strands between them dim, as the wall turns upright and folds. They calm
    down as it unfolds and turns back;
  - **the burst:** as the fan arrives, light floods out of the point to the frame's edges and settles back into the
    packets;
  - **the gold strand** is never dimmed, so it stays the brightest line.

## Where it stands (MEASURED unless marked)
- **Length.** 468 frames, **19.5 s**, 32 frames (1.33 s) more than v12. Shot A runs f1–306; the cut is f306 | f307.
  - The box said "about +1.25 s". The extra 2 frames are the upright beat after the unfold, which mirrors the one
    before the fold.
- **Unchanged frames (VERIFIED, every frame; `diag/check_reuse.txt`).**
  - f1–135 are v12 render 2's (differences 0–1 code values on the overlap); there is no packet before f140.
  - Shot B f321–468 is v12's f289–436.
- **The mirror (V40; `diag/check_v13.txt` §1, `sheets/v13_mirror_f186-250.png`).**
  - Frame for frame about f218, the fold (f190–218) and the unfold (f218–246) agree within **1.30°**. That is the
    difference between the lines' directions in the two upper corners.
  - V goes straight down on the way out: its x drifts **≤ 0.40 px**. In v12 it left down and to the left
    (x 174 → 37).
  - Parallel within 2°: f186–192 on the way in, f244–251 on the way back.
  - The roll back f248–286 is the roll out (f150–188) on the same curve (`micaf_plan` COMB_ROLL).
- **The light (V41; `check_v13.txt` §2–§6, `sheets/light_v12_vs_v13.png`).**
  - Along an upright strand, brightest against dimmest: **1.96** at f188 and **2.18** at f247. v12 was 1.26 at f188.
  - The gold strand against the median strand: **3.02** (f188) and **3.07** (f247). v12 was 2.02.
  - Packet speed on screen (plan, camera A): 4.4 px a frame at f150, 8.4 at f188, **16.9 at f200** (the fold), 13.7 at
    f218, 7.8 at f246. Packets are about 74–86 px apart.
  - **The frame is darker than v12 through the act.** Mean luma 18.2 at f188 (v12 24.9). In the fan it peaks at 39.0
    at f212 (the burst), against v12's steady 44.0, and settles to 31.8 by f218.
  - No new clipping: the share of lit px at R 255 is 0.007–0.033 over f150–290, and PLAN-COMB-CLIP passes.
- **The burst (`check_v13.txt` §4).** Mean luma by distance from V, above V:
  - f208, before: 55 → 12 from 10 to 190 px;
  - **f210: 79–81 within 50 px of V;**
  - **f212: 63.5 out to 70 px, and 41–47 at 70–130 px;**
  - f216: settled back to the packets (58 → 15).
- **Camera A.** It follows v12's path to f218, then eases over 24 frames into a slower creep (1.23 → 0.71 mm a frame).
  It reaches the cut at exactly v12's distance (0 mm), so the line still meets shot B's first frame. PLAN-CUT-MATCH 0.12°
  (offset 0.03 px).
- **Checks** (recorded with `gate.py record-qc`). Plan checks: **44 of 52 pass.**
  - Five fails are v11's own, in unchanged frames: SPECTRUM-COVER, FACE-SAT, CUT-GREY-A, GLINT-SPILL and COMB-SEAM.
  - JOIN-TAIL (8 frames, f316–323) is v12's keystone corner, 32 frames later.
  - **Two are new, COMB-EVEN 0.829 (f270) and ROLL-COVER 0.7176 (f224).** Both are caused by the packets, not the
    geometry (VERIFIED, §2). Rendered with the packets off, the same frames pass both.
  - v12's ROLL-COVER fail (0.9412 at f230, the unfold during the roll) is gone with packets off: 0.990–1.000.
- **Line motion in the fan (D-48).** The median shift peaks at 1.47 spacings a frame (f234). 18 frames are above the
  roll's 0.4 (f201–209 and f228–236). That is the same as v12, now on both sides of the fan.

## Watch first
- `review/review.mp4`: v13 at normal speed, 320×180 with a caption band.
- `review/review_x3_view.mp4`: the same, scaled ×3 to 960×540 for viewing (not a higher-resolution render).
- `review/compare_aligned.mp4`: v12 render 2 | v13, labelled, on v13's clock.
  - Up to f254 the two show the same frame numbers. v12's unfold and roll back are in its own time.
  - f255–286: v12 has already rolled back, so its f254 is shown dimmed.
  - From f287: v12's f255 onward, the gather, the cut and shot B, 32 frames later.
- `review/compare.mp4`: the same pairing without labels, from `review_pack`.
- `sheets/`:
  - `v13_mirror_f186-250.png`: upright, fold, burst, hold, unfold, upright, every 4th frame;
  - `light_v12_vs_v13.png`: the light, v12 | v13 at f160, f188, f210, f212, f218 and f240;
  - `v13_rollback_f246-298.png`: the roll back, the packets fading out and the gather;
  - `v13_key_frames.png`: key frames.
- `review/critic_1.md`: critic 13, verbatim; its claims measured in §3.1.

## 1. What v13 does (`V13_DESIGN.md`, `micaf_plan.py` v13 block, `blocking_a.py` comb_material)
| | way in | way back |
|---|---|---|
| the roll | out f150–188 (38 f) | back f248–286 (38 f, the same curve) |
| upright, parallel | f188–190 | f246–248 |
| the fan | folds f190–218 (28 f, minimum jerk of 1/distance) | unfolds f218–246 (the same curve reversed) |
| V | rises straight up into the frame | goes straight down out of the frame |

- Every key after f218 (v12 numbering) moves 32 frames later, shot B included (B_SHIFT3).
- The colour switches back from "by ray" (the fan) to "by x" (the turning wall) over f246–252, mirroring f184–190.
  Upright the two agree.
- **The packets.** Each strand's light is `(1 − pa) + pa · exp(−3 (1 − phase)) · (soft end)`, travelling at the
  speed below. Each strand starts at its own random phase. Heads reach the brand level and never pass it (the clipping
  lesson). The gold strand is exempt.

  | | f140 | 152 | 188 | 200 | 204 | 218 | 246 | 262 | 280 | 286 | 290 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | depth of the dim (pa) | 0 | 0.50 | 0.80 | | 0.85 | | 0.85 | 0.80 | 0.60 | | 0 |
  | speed, m a frame | 0.030 | | 0.050 | 0.100 | | 0.080 | 0.045 | | | 0.035 | |

  In the fan the packets run outward from V along each ray. They fade out over f280–290, before the gather, so the gather
  and the gold line are as in v12.
- **The burst** (tunnel only). A front at full brand level races out of V, radius 320·(1 − (1 − u)³) px over f209–229.
  Behind it a 70 px wake fades toward V. Strength 1 at f210, 0.85 at f216, 0 at f229.
- **Proofs before the full render** (`diag/p1`–`p4`):

  | Proof | What | MEASURED / OBSERVED |
  |---|---|---|
  | p1 | first build, pa 0.30–0.55, a bare ring | mirror correct; packets barely read: along-strand 1.28 at f188 |
  | p2 | pa 0.40–0.70 | 1.47: still faint |
  | p3 | pa 0.50–0.85, tails longer | 1.96 at f188; the bare ring added only 1–2 luma at f214 |
  | p4 | the ring with a wake | f210 a flood about 70 px round V, f212 the fan lit, f216 back to comets |

## 2. The QC, and what was tested
### 2.1 The two new plan fails are the packets (VERIFIED)
Both checks find strands by luma > 40. Between packets a strand sits at 15–20 % of its brand level, often below 40.

**Test.** I rendered 11 frames again with the same script and the packets off (`SF_PLAN_SET COMB_PULSE_A 0`,
`diag/nopk/`). I then ran plan_qc's own code on one frame at a time (`diag/check_fails.py` →
`diag/check_fails.txt`):

| Frame | COMB-EVEN (≤ 0.08), packets on | packets off | ROLL-COVER (≥ 0.97), packets on | packets off |
|---|---|---|---|---|
| f160 | 0.339 | **0.036** | 0.9745 | **1.0000** |
| f166 | 0.502 | **0.027** | 0.9801 | **1.0000** |
| f207 | – | – | 0.7412 | **0.9899** |
| f219 | – | – | 0.7392 | **0.9912** |
| f224 | – | – | 0.7176 | **0.9913** |
| f262 | 0.176 | **0.015** | 0.9654 | **1.0000** |
| f268 | 0.674 | **0.029** | 0.9832 | **1.0000** |

(All 11 in the file; COMB-EVEN does not run in the fan.) The geometry is unchanged. What the checks see is the light.
A lesson was added (`lessons/entries/2026-12-03-light-that-travels-along-strands-fails-every-geometry-check-.md`).
Proposed amendment (D-16): judge both on a packets-off render of the same frames. Nothing was changed in the checks.

### 2.2 The new pan kicks are the fan and the packets, not the camera (VERIFIED)
`video_motion` (on the mp4) warns VID-PAN-KICK at [158, 236, 279, 280, 451]. v12 had [199, 419]; 451 is v12's 419
moved 32 frames. Camera A's own track passes camera_qc. The same global-motion estimate on the PNGs, packets on and
off (`diag/check_kicks.py` → `diag/check_kicks.txt`, 28 frames rendered in `diag/nopk_kick/`):
- **f233–237:** a vertical "pan" of up to 226 %W/s, the same with the packets off. This is V travelling down out of
  the frame as the fan unfolds; phase correlation reads it as a tilt. v12's 199 was the same thing in the fold.
- **f239–240 and f278:** 46–71 %W/s with packets on, 0.2–0.3 with them off. This is the packets running along the
  strands.
- **f155–162:** no kick on the PNGs either way. INFERRED: an effect of the mp4 encode.

### 2.3 The other QC (v12's, 32 frames later)
- camera A: PASS. camera B: CAM-EASE-ENDS-START 0.3018 (by design since v04). Cut: PASS. Beams: PASS.
- Media: black 12.42–12.63 s, 12.88–13.08 s and 18.54–19.46 s; freezes 15.88–16.42 s and 17.71–18.29 s. These are v12's,
  1.33 s later (the thin-line beats and the end).
- Flash proxy (`v05/diag/pse_proxy.py`, a proxy, not a certified PSE analysis): at most 2 transitions in any second,
  peak mean relative luminance 0.08 at f323 (shot B). The burst (f209–216) is not the peak.

## 3. What the critic saw (critic 13, `review/critic_1.md`, verbatim, recorded with `record-critic`)
It read only the brief and its strips, at about 160×90 a frame. It says plainly that single strands and packets cannot
be resolved at that size, and that the light, the burst and the pace must be judged in `review.mp4`. Its ranking
(OBSERVED by it, with its own INFERRED readings):
1. **The strand act does not show packets** with heads and tails travelling at their own moments. It saw a faint
   diagonal banding moving through the wall (f181–196, f241–256), strands that look like dashes (f256), and a changing
   smudge round the point in the fan (f205–233). From the pan reading it inferred that the packets move as one block,
   which at speed could read as a texture scrolling up the wall.
2. **The burst and the point.** The point seems to move in steps (f204/205, f209/210, f228/229). The flood is a
   hard-edged disc that reaches the edges in about 2 frames (f210–212) and collapses in about 1 (f212/213). It could
   read as a pop or a flash.
3. **Continuity at both ends of the change from wall to mark.** It saw a step at the start of the gather (f288/289),
   and the line seemed to lengthen again at f312/313.

It also found the roll back the roll out reversed, the gather ending symmetrically (f298), the gold line alone from
edge to edge, and the gold strand the clearest line except at the burst (f210–212) and early in the gather (f289–292).

### 3.1 Its claims, measured (`diag/check_critic13.py` → `diag/check_critic13.txt`)
| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Packets move as one block, in step from strand to strand. | **Phase REFUTED; speed CONFIRMED by design (MEASURED)** | Neighbouring strands are out of step. Correlation along the strand at zero offset has a median of −0.21 (f188) and −0.18 (f247). Each strand's brightest point falls anywhere in the 84-px packet spacing. But every packet moves at one speed in one direction (the plan), so the whole pattern travels up together. That is why phase correlation reads it as a pan (§2.2). Locally, 3–5 neighbours happen to sit at similar offsets (f188, pairs 23–27 at −22 to −26 px), which may be the "diagonal banding" (INFERRED). Whether it reads as a scrolling texture is for your eye at speed (D-51). |
| 2 | The strands are dimmed almost to off between packets and look broken into dashes (f256). | **"Off" REFUTED (MEASURED); the look is for your eye** | No part of any strand falls below luma 40 at f188, f247, f256 or f262. Between packets a strand sits at about half its peak on screen: median minimum 50–56 against maximum 105–112. With the packets off it is 105–128. The 15–20 % in `V13_DESIGN.md` is light energy; the display curve lifts it to about half. |
| 3 | The point moves in steps (f204/205, f209/210, f228/229). | **REFUTED (MEASURED, plan and pixels)** | V's height every frame eases smoothly: it enters the frame at f205 moving 10.5 px a frame, then 8.1, 6.4, 5.0, 3.9, 3.1 (f210) … 0.3 (f220). It leaves the same way: 4.0 (f228), 5.0 (f229) … 10.5 (f232). There is no step. INFERRED: at cell size the point becomes visible only once the rays near it separate, and the burst changes its look at f210. |
| 4 | The fold takes about 17 frames and the unfold about 12, so the unfold does not mirror it. | **REFUTED (MEASURED)** | V's path is symmetric about f218: y 178.7 at f205 and 179.1 at f231, 152.3 at f210 and 152.5 at f226. The corner lines agree within 1.30° frame for frame (`check_v13.txt` §1). |
| 5 | The burst roughly doubles the frame's mean luma and collapses in one frame (f212/213). | **Doubling REFUTED; collapse REFUTED (MEASURED, PNGs)** | Mean luma 29.3 (f209), 33.7, 37.3, **39.0 (f212)**, 38.4, 36.5, 34.7, 33.4 (f216), 31.8 (f218). That is +33 %, risen in 3 frames and settled over 6. The mean change per frame stays 26–29 through f205–212 (the fast packets) and falls to 6 by f217. The burst makes no spike in it. |
| 6 | The flood is a hard-edged, solid-looking disc that reaches the frame's edges in about 2 frames. | **Speed CONFIRMED by design; "hard" in part (MEASURED); "solid" INFERRED** | Brightness by distance from V at f210: 67, 79, 81, 75 within 60 px, then 52 and 38 by 75–90 px. The edge falls about 37 luma over about 30 px. The front reaches the top edge (about 145 px above V) by f213. Near V the rays are under 2 px apart (v12's `check_cover_tunnel.txt`), so lighting them all fills the area. That may be why it reads as a disc rather than as light along rays. |
| 7 | The gather starts with a step (f288/289), the wall brightens before it goes out, and neighbours near the middle rival the gold strand (f289–292). | **Brightening CONFIRMED, new in v13; the rest as v12 (MEASURED)** | Mean luma rises 20.6 → 25.3 over f280–288 as the packets fade out and the strands return to full level (v12 was steady at 24–26). From f290 the frames are v12's gather (mean difference 3.4 at f290, falling to 0.0 at f306). GATHER-ORDER passes: the outermost strand's index only falls. |
| 8 | The roll back runs straight into the gather, with no beat at the slant. | **CONFIRMED (plan), as v11 and v12** | The gather starts at f282, 4 frames before the roll ends (f286). In v12: f250 and f254. |
| 9 | The roll back is the roll out reversed. | **CONFIRMED (MEASURED)** | The gold strand's angle: f150+t against f286−t agree within 0.16° (every 3rd frame), and both are within 0.02° of the plan. |
| 10 | The line lengthens again at f312/313, against "ends retreating smoothly". | **REFUTED (MEASURED)** | Its upper end is at the top edge of the frame in every frame f305–319 (−107 to −112 px along the axis; −107.1 at both f312 and f313). The lower end draws in 110.7 → 68.6 (f308–312) and stays at 65.8–68.4 until the beams arrive (f318). f305–322 are v12 render 2's f273–290 exactly. |
| 11 | f25/26 hairline to wedge; beams as shards (f319–340); glint bloom (f397–399); grey cut (f357); the exit (f439–447). | **Frames v13 does not change** | Seen by earlier critics. Open: the beam build, GLINT-SPILL, CUT-GREY-A, D-25 the exit. |

## 4. Open decisions (yours)
- **D-51 (new), the light in the strands.** This is the act's one new idea, and critic 13 ranked it first: it could not
  see packets with heads and tails at cell size. The light has to be judged in `review.mp4`. As built:
  - between packets a strand sits at 15–20 % of its brand level in light, about half its peak on screen;
  - all packets move at one speed, in random phase, so the pattern travels up the wall together (§3.1, claims 1–2);
  - the frame is about a quarter darker than v12 through the act (mean luma 18.2 against 24.9 upright). The burst
    lifts the fan to 39.0 at f212, still below v12's steady fan at 44.0.

  Options, which can be combined:
  - **keep as built**;
  - **packets at their own speeds** (each strand ±20–30 % about the curve), so the field stops moving as one;
  - **more contrast**: shorter, brighter-looking heads (a tighter tail) or a deeper dim. A deeper dim darkens the wall
    further;
  - **brighter between packets**: a fuller wall with less contrast (p2 measured 1.47 along a strand at a shallower dim);
  - **a different burst**: light running out along the rays instead of a round front, or a longer flood. A front above
    the brand level is ruled out by the clipping lesson;
  - **faster or slower packets** (now 4–17 px a frame on screen).

  Whichever you choose gets a short proof first.
- **D-50, what is left.** The mirror is built. Still open, none built:
  - a longer hold at the fan (as built the burst fills it: f209–229);
  - a longer upright beat (as built 2 frames each way, f188–190 and f246–248);
  - a beat at the slant before the gather. As built, and as in v11 and v12, the gather starts 4 frames before the roll
    back ends (f282, f286). Critic 13 saw the two run together.
- **D-48, the tunnel's line motion.** Unchanged: 1.47 spacings a frame at peak, 18 frames above 0.4 (f201–209,
  f228–236). Keep, slow (×1.5 or ×2, computed in v12), or judge at the motion stage with blur.
- **D-49, how close to your image** (v09 f159). Unchanged: A as built (V on the upright gold strand, even 3° rays) or B
  closer to v09 (V right of centre, denser red rays; this needs a new fold). The fan's colour sweep still sits in the
  middle 75°, with the outer 45° each side one flat colour; spreading it evenly by angle is a small shader change.
- **D-4, the length.** 19.5 s. That is 2.5 s more than the 17.0 s your "Add about 2 s" set. D-48 or a longer D-50
  hold would add more.
- **D-16 (extended).** Proposed amendments (none applied):
  - COMB-EVEN and ROLL-COVER measured on a packets-off render of the same frames (§2.1);
  - JOIN-TAIL by the strand's own pixels; the PROPOSAL limit of JOIN-WIDEN (0.15);
  - the earlier items.
- **D-17 (for your eye), the join.** As v12 render 2, 32 frames later.
- **Unchanged and still open:**
  - the beam build (shot B, now f318–343);
  - D-25, the exit;
  - the two short states (the gold line alone, the striped M);
  - D-32, D-33, D-27, D-28, D-23, D-20 and D-22.
- **Next stage.** Sound, the motion stage (480×270, with blur) and a final render all wait for your own words.
