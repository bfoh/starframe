# MICAF ident 01, blocking v05: V8–V13 on top of v04

**Status (1 Dec 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
After the v04 report, to the question "Build v05 with V8–V12, using V8-a (faces stay whole until the crossing)?", the
Director answered: **"Yes, build v05"**.

That is a go-ahead to revise with V8-a, V9, V10, V11 and V12. It is not an approval of any stage.

## Not decided, so unchanged in v05
- **D-25 (the exit's time).** It was not answered. V9 takes the time from a faster type build (V9's first option),
  which keeps the 15 s runtime. A longer runtime would need the Director's words.
- **D-16 (QC exemptions).** Not answered, so no recorded check changes its rule:
  - PLAN-BAR-ONEBYONE and PLAN-FACE-SAT run as they are, and `diag/v04_diag.py` reports the corrected counts beside
    them;
  - camera B keeps its ease-start check;
  - PLAN-ENTRY-STEP keeps ≤ 8.
- **Also unchanged:**
  - D-17: the cut on the last bar.
  - D-20: the tear over f25–28.
  - D-22: the end spark at T1 in the lock-up framing.
  - D-23: the first act's timing.
  - Still open: D-1, D-4, D-5, D-6, D-8 and D-11.
- **No paid generation.**

## What changes (v04 → v05), and the check that proves each
| | Problem in v04 (v04 report §4) | v05 | Proving check (`scripts/plan_qc.py`) |
|---|---|---|---|
| **V8-a** | The faces shred into the same streaks as the bar field, so the cut never reads as a window (both critics; VERIFIED by the solid-faces diagnostic) | No shred: the strands stay hidden. The faces hold at level 0.8 until the camera crosses the mark's plane (f146), so the bar field is seen only through the cut | **PLAN-WINDOW-TEXTURE**: f128–144, the luma spread inside the cut ≥ 2 × that on the faces (v04: 0.82–1.29; diagnostic: 2.15–2.41) |
| **V8-a** | The cut's white interior faded as a whole through a pale grey wash (f122–124) | The interior clears as an **iris** from the notch's centroid outward over f119–125, so each pixel goes from white to clear in about a frame, and the rim is what is left. The lower cut does the same from its own centroid | **PLAN-CUT-GREY-A**: f116–130, frames whose cut interior has ≥ 100 neutral px (saturation < 0.25) with median luma 40–200 ≤ 1 |
| **V9** | The exit gave six events 15 frames; the last spark was 2 px at luma 82 | The type builds faster: STUDIOS starts with MICAF's 2nd letter (was the 3rd), and each letter takes 0.25 s (was 0.4). The lock-up is complete at f277.2, and the exit starts at f330 (hold 2.20 s). Over f330–352:<br>• the Bridge wipes out f330–335;<br>• the pillars f332–339;<br>• the type f330–340;<br>• the lower cut collapses and goes out f336–341;<br>• the upper cut closes into its hairline f341–346;<br>• the hairline runs back into T1 f346–350;<br>• the spark flares at T1 at strength 40, like the opening one, alone at full f350–352.<br>Black f353–360 | **PLAN-EXIT-EVENTS**: each exit event ≥ 4 frames (from the plan). **PLAN-EXIT-SPARK**: frames after the hairline is gone with the last spark ≥ 6 px at luma ≥ 200, ≥ 2. PLAN-EXIT-ONE, -T1 and -BLACK stay |
| **V10** | The single gold bar was alone for 1 frame before the cut | The last 12 bars go out 3 frames earlier (f165.5–176.5), and the middle tier at f157–164. The gold bar is then alone f177–180 | **PLAN-LONE-BAR**: frames f170–180 with exactly one bar (components after a 1 px dilation) ≥ 4 |
| **V11** | The glint started on the block's top edge, and its glare sat on black above the block (f290–299) | The streak's head starts 5 cm down the VL→VA edge, with its tail growing behind it, so nothing reaches past VL. Its strength fades in over 5 frames. The lower glint ends 5 cm short of B2 and fades out. Retimed into the shorter hold: upper f283–303, lower f306–318 | **PLAN-GLINT-SPILL**: in every glint frame, pixels changed by > 20 above the block's top row or below its bottom row ≤ 30. PLAN-GLINT-SEEN stays (≥ 12 frames) |
| **V12** | The near "red" bars clipped to salmon (median saturation 0.73–0.77, f146–150) | Bucket 1 is #E3141C at 1.2 (was #E62226 at 1.6), and bucket 2 #E8301E at 1.2 (was #EE4A2D at 1.5). Modelled under the Standard view, three overlapping bars keep saturation 0.83 and 0.76 (were 0.69 and 0.62). *Corrected 1 Dec 2026: this row first said 0.73, which is #E8301E at 1.5, not at 1.2.* | **PLAN-BAR-RED-SAT**: median saturation of the red-hued lit pixels, f146–150, ≥ 0.8 |

**Kept from v04:** everything else, including:
- the rims (V1-a);
- the bar field (600 bars, V2's widths, its grey fix and tiers);
- the keystone's seal and the cut lighting after it (V3);
- camera B's moving start and the Bridge's rim (V5);
- the face sweep at the fill (V6);
- the glint's size (V7).

**Every new pixel check runs on v04 first,** to see it fails where v04 failed, before its v05 value is trusted.

**The intent given to the critics changes in one place:** the mark no longer "breaks up into streaks of its own
colours" before the crossing.

## V13: the strand act (added 1 Dec 2026, after v05's design above)

### The Director's words
With the Netflix ident attached again, the Director wrote: **"study it carefully frame by frame, especially the strands
of colors and how they come about , move and transition. use the toggleops and other skills to get these and replicate
similar for our project"**.

That asks for a study and for a similar strand act in our ident. It approves nothing. The study is
`KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/NF_01_netflix_ident/4_verified_principles/ANALYSIS.md` (seven beats, measured).
There is no "toggleops" tool connected in this session (BRIEF Q-12, PLAN D-12). Higgsfield's video analysis costs
credits, so it was not used. The study used ffmpeg and the NF_01 measurement script instead.

### Grammar, not trademark
V13 takes the reference's **grammar**:
- one line becomes many;
- long thin strands with sorted colour;
- the camera does the moving: the vanishing point crosses, the lines go parallel, then a roll with an ease-out;
- a held wall, then a push;
- the wall gathers into the mark's stroke.

It does **not** take:
- the N or the ribbon;
- Netflix red or blue/violet: the palette is MICAF's own, crimson → vermilion → amber → pale gold;
- the vertical end angle: the strands roll to the **Bridge's angle (53.7°, measured from the last strand's projection)**
  and not to upright;
- the sound.

### How it is built (`scripts/blocking_a.py` `strand_act`, plan keys `STRAND_*` in `scripts/micaf_plan.py`)
- **One bundle.** It has 351 parallel strands, each 300 m long: one hairline, 150 strands that make the wall (54 of
  them on screen once it settles) and 200 around the axis that make the burst. It is built in camera space and attached to camera A by an empty, `StrandRig`.
- **Turning the bundle about the camera is the camera turning.** So the vanishing point, the parallel turn and the roll
  are all rotations of the rig (yaw, pitch, roll), keyed per frame.
- **Push-in.** The rig moves toward the camera along the view axis, so the strands widen and spread. Scaling about
  the camera would change nothing on screen.
- **Splitting.** The strands start collapsed on the hairline, 3 m below the camera. Shape keys open them in 7 groups,
  inner first.
- **Colours.** The 8 palette buckets are sorted by each wall strand's across position on the settled wall, with ±0.6
  bucket jitter and 5 % accents from the other end of the palette.
- **Brightness.**
  - Each strand dims with distance: strength × 8 / (8 + d).
  - The wall and the burst stay dim enough that overlaps do not clip to white. Sparse proof 2 measured 54–68 % near
    white; the tuned build measured ≤ 3 %.
- **Hidden until the crossing.** A depth clip hides every strand nearer than the mark's back face, so before the
  crossing the strands are seen only through the cut. This is V8-a's window, now with strands in it.

### NF_01 beats → v05 frames (24 fps)
| NF_01 beat (ANALYSIS.md) | NF_01 (s) | v05 | v05 (s) |
|---|---|---|---|
| 1 One hairline | τ 0–1.13 (alone ≈ 0.4 before faint strands) | Hairline f104, inside the cut. The iris opens f101–107 (V8-a moved 18 f earlier) | from 4.33 |
| 2 It splits into a fan, VP above | 2.3 | Groups open f112–148 (each 12 f, every 4 f) | 1.5 |
| 3 The VP crosses the frame | 1.12 | Planned VP inside f149–162 (build log). The camera crosses the mark's plane at f146 | 0.58 |
| 4 Parallel, then the roll | turn 2.26, p 2.25, to 90° | Parallel f173. Roll f171–195, p 2.25, to 53.7° | 1.0 |
| 5 The wall, held, then pushed | ≈ 1.1 held + 0.6 push | **No held wall.** The roll is 90 % done at f187, while the push runs f184–196 | push 0.5 |
| 6 It gathers into the mark | ≈ 1.1 | Out f190–195, farthest from the gold strand first. Gold strand alone, then the cut f199 onto the Bridge (D-17's cut on the last bar) | ≈ 0.4 |
| 7 Living hold behind the mark | ≥ 6.5 | **Not built** (see below) | — |

The act runs f104–198, 3.96 s. NF_01's beats 1–6 run 9.4 s, so v05's act is **0.42× as long**. The 15 s runtime
(D-25 unanswered) and the first act's timing (D-23 unanswered) are kept. The 18 frames come from shot B: the cut moves
f181 → f199 and camera B still lands at f250, so its pull-back is 51 f instead of 69. The following were retimed to
fit, all after the cut:
- the pillars' fill and beams (f215–235);
- the Bridge's thinning (6 f) and rim;
- the beams' travel (10–14 f).

### Not built in v05
- **Beat 7, the living hold.** In shot B the black matte (the plane with the mark-sized hole that hides what is behind
  the mark) is always visible, so dim strands behind the mark would only show through the cut. To build beat 7 the
  matte would have to go in shot B. That is a look decision (proposed D-28).
- **The bars (V2, V10) and their tiers.** The strands replace the bar field (`BAR_ON = False`). V10's lone bar is now
  the gold strand, so PLAN-LONE-BAR measures it.

### Proving checks (added to `scripts/plan_qc.py`, measured with NF_01's own method)
- **PLAN-STRAND-VP:** frames f140–172 whose measured vanishing point is inside the picture, ≥ 10.
- **PLAN-STRAND-TURN:** rms of the measured strand angle minus the planned roll, f173–189, ≤ 3°.
- **PLAN-STRAND-ORDER:** min |Spearman| of hue against the across position on the settled wall f180–188, ≥ 0.6
  (NF_01 0.67–0.84).
- **PLAN-STRAND-CONT:** median share of each strand's length that is lit, f180–188, ≥ 0.85 (NF_01 0.86–0.99).
- **PLAN-STRAND-WHITE:** largest near-white share (all channels > 220), f146–198, ≤ 0.03.

Windows of the older bar-era checks now follow the act (each disclosed in the report):
- BAR-GREY: f148–197.
- BAR-ONEBYONE: the gather, up to the cut.
- LONE-BAR: f188–198.
- BAR-RED-SAT: the wall before the push, f180–189.
- CUT-GREY-A: the iris, f98–112.
- CAMB-START: 12 f after the cut.
