# Case study: HOME MADE, the projector-light transition (beam → white-out → filmstrip → reel)

Production: HOME MADE Entertainment ident "The First Light", v1 (Eevee animatic) and v2 (Seedance live action 0–11 s, then Cycles CG 11–28 s).
Written 20 Nov 2026 from `audit/HOMEMADE_AUDIT.md` §7, with every cited line re-opened, the preview re-measured with STARFRAME's `video_motion.py`, and one newly finished 1080p frame viewed. Nothing in `~/Desktop/homemade` was written, moved or rendered. One finished PNG was read into the scratch dir at low resolution.

**Labels.** **VERIFIED** means a measurement or a code reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is attributed.

**Times and frames.** Global seconds; frames are 0-based, `f` = t × 24. The CG half starts at f264 (`G0 = 11.0`, `cg2.py` L32). Strip-local time is global − 11.0.

**Paths:** `HM/`, `FL/`, `V2/`, `T` and `EV/` as in [`homemade-letter-assembly.md`](homemade-letter-assembly.md). `SCR/` is `/private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/89dff3f8-eaf7-47d1-b32e-0a08cd450a06/scratchpad/cases/`.

---

## 1. Summary

- The hinge the brief calls "the signature cinematic spectacle", light becoming film, has never been on screen as one event.
  - v1 turned the camera away from it.
  - v2 joins two media (a generated live-action beam and a CG strip) under a white-out that was designed in. The current edit script holds pure warm white for 0.25 s.
- The "longer" v2 strip is spent partly at a speed where pictures smear: up to 5.1 picture cells a frame, with three ghost copies 0.85 cells apart.
- The reel is born from a glowing glyph on a flat disc, not from wound film.
- What is not yet established: whether the pack-to-reel mesh swap pops (the frames are not rendered), and whether viewers read the pack as a reel.

## 2. Observed evidence

### 2.1 The Director's own words (verbatim; I re-located each in `T`)

- 19 Nov 19:47:03Z (`T L1674`): "let the hut be real but later turn into the hut in the logo. let the transition be so real and seamless."
- The master prompt (`T L2702`):
  - "The camera moves alongside the beam."
  - "Create a continuous, motivated transition …"
  - Avoid "Random flashes."
  - "It should resemble light becoming a cinematic medium, not a physical strip being thrown through space."
  - "Prefer three or four legible glimpses over dozens of unrecognizable miniatures."
  - "Do not simply replace the filmstrip with a completed reel using a sudden mesh swap."
  - "Avoid white-out, excessive bloom or overexposure."
  - "Make the filmstrip-to-reel transformation the signature cinematic spectacle."
- 20 Nov 09:25:05Z (`T L10568`): "the reel that came out of the projection is too short. i need you to make the filmstrip longer and more cinemative. let it roll till it finally transforms into the film reel."
- **The brief pack contradicts itself on the strip.**
  - Against a strip: "No unnecessary filmstrip: brief luminous frame impressions only if they aid the transform" (`HM/HOME_MADE_HOUSE_OF_A_THOUSAND_STORIES_V3/03_PRODUCTION/SHOT_PLAN.csv` L6), and "avoid an unmotivated filmstrip wipe" (`DIRECTORS_TREATMENT.md` L11).
  - Against a white-out: "avoid solid neon cone and white-out" (`CODEX_CLAUDE_MASTER_DIRECTIVE.md` L13).

### 2.2 On screen (auditor observations; I re-viewed every sheet)

| Version / time | What is visible | Evidence |
|---|---|---|
| v1, f246–302 | A soft amber shaft leaves the doorway. At f278–286 the camera is on the tree and compound, with no subject. At f302 a flat ribbon appears. | [`EV/f03_fl1_beam_hinge_S04_f246-302.jpg`](../audit/evidence/homemade/f03_fl1_beam_hinge_S04_f246-302.jpg) |
| v1, f312–480 | A 5-frame strip slides parallel to the lens, whips into a coil (frame-to-frame jumps at f366–373), and becomes a disc and then the reel. It is one object, not a swap. | [`EV/f04…`](../audit/evidence/homemade/f04_fl1_strip_to_reel_S05-S06_f312-480.jpg), [`EV/f04b…`](../audit/evidence/homemade/f04b_fl1_strip_into_coil_8consec_f366-373.jpg) |
| v2 preview, 9.5–11.25 s | The doorway glows, with a hard-edged vertical light wedge above the roof. The bloom fills the frame (f252–258). At f264 there is a washed cream frame with a strip ghosting in, and at f270 a filmstrip close-up. | [`EV/f05_v2_whiteout_join_9.5-11.5s.jpg`](../audit/evidence/homemade/f05_v2_whiteout_join_9.5-11.5s.jpg) |
| v2 preview, 11.5–18.5 s | A large, legible strip at 11.5 s, then a thin ribbon over a black void with an orb. At the peak (f399–406) the strip is a thread at the frame edge. Then a dark disc, and a glowing glyph. | [`EV/f06…`](../audit/evidence/homemade/f06_v2_strip_run_11.5-18.5s_1s.jpg), [`EV/f07…`](../audit/evidence/homemade/f07_v2_strip_peak_speed_8consec_f399-406.jpg) |
| v2 1080p, f276–387 | A warmer stage. The strip is closer and readable at f300–360. At f387 the pictures show as stacked, ghosted multiple exposures. | [`EV/f09…`](../audit/evidence/homemade/f09_v2_1080p_final_strip_f276-387.jpg), [`EV/f10…`](../audit/evidence/homemade/f10_v2_1080p_f387_crop_subframe_blur.jpg) |
| **v2 1080p, f403 (new; the peak-speed frame, finished after the audit)** | The strip enters at the top right as a band about one-eighth of the frame high, and its pictures are smeared into overlapping copies. The pack is a smooth dark disc with a bright rim and a small hub, with no flange, spokes or visible winding. The stage is warm brown, not black. | My 640-px copy: `SCR/hm_f0403_640.jpg` and `SCR/hm_f0403_crop_tr.jpg` (scratch only, not copied into STARFRAME) |
| v2 preview, 18.0–19.16 s | A flat dark disc with a gold hub ("eclipse"); an ember line climbs from the bottom; a bright cream reel silhouette with radiating wedges. | [`EV/f08_v2_burn_to_reel_18.0-19.3s.jpg`](../audit/evidence/homemade/f08_v2_burn_to_reel_18.0-19.3s.jpg) |

### 2.3 Measured for this case study (`video_motion.py` on `V2/renders/THE_FIRST_LIGHT_v2_motion_preview.mp4`; output `SCR/hm_v2preview*`)

- **White-out curve reproduced (VERIFIED).**

  | Frame | f228 | f246 | f252 | f258 | f261 | f264 | f270 | f276 | f282 |
  |---|---|---|---|---|---|---|---|---|---|
  | Full-range mean gray | 79 | 113 | 151 | 190 | **242** | 211 | 143 | 66 | 52 |

  - These equal the audit's 84 / 113 / 179 / 224 / 139 / 60 (limited range, at f228 / 246 / 258 / 261 / 270 / 282) after conversion with (Y−16)×255/219.
  - Six frames, f260–265, are at 200 or above.
- **The C2 beam shot is locked off (VERIFIED, measured).** Global pan over f203–261 has a median of 0.0 %W/s and a maximum of 0.2 (58 frames with a confident correlation). It was prompted that way: "Single continuous shot, no cuts, locked-off camera that does not move." (`T L11466`, re-read). This contradicts "The camera moves alongside the beam."
- **The CG strip opening is fast.** At f262–300 the global pan reaches 75.7 %W/s on the 10 confidently correlated frames, against RED's 14.3 %W/s rule of thumb. The audit computed 114 %W/s at f273 from the camera plan, by a different method.
- **Detected cuts** (0-based): f202 (B→C2), f261 (white-out → CG), then f516, f541 and f564 (the pre-CEO macro section).
- **Frame count.** The preview decodes to **669 frames, not 672** (28.0 s container at 24 fps), so late frame numbers in the preview may be off by up to 3. `media_inspect.py` would flag MEDIA-FRAMES.
- **1080p render log** (read-only): f0384–f0406 were rendered with `sub=3`, at 174.8–284.9 s a frame (`V2/renders/cg_1080_a.log`, `cg_1080_b.log` FRAME lines). At 16:14 the newest finished frame was f0407 (15:12).
  - The client's `FL/cook/ROUNDS.md` L272 (appended 16:22) says the render "was paused with SIGSTOP from 15:17 to 16:15 and then resumed".
  - By 16:24, f0408–f0413 had been written.

### 2.4 In code (read-only)

**The edit, `V2/edit/assemble.sh` (14:28)**
- A–B–C2 hard cuts (L27–29, L33).
- A warm-white source `0xFFF0DC` (L15, L25).
- C2 is blended to that white exponentially, from 9.5 s to full white at 11.0 s (L31).
- The CG fades in **from** warm white starting 0.25 s in (L32), so the review cut, which has not been assembled yet, contains **0.25 s (6 frames) of uniform warm white**, luma about 242 out of 255.
- The comment at L6–7 states this intent.
- The flash was planned: "blooms to a warm white-out at 3.3-4.0 s (the hidden join into the CG strip)" (`V2/seedance/SPEND_LOG.md` L15). "White-out flash (hidden join)" is taken from template grammar (`V2/research/REFERENCE_STUDY.md` L24, L32, L39).

**The strip, `V2/scene/strip2.py`**
- `PITCH` = 0.285 units (L26).
- The speed rises from 0.36 to 34.94 units/s, ×97 (L52–69).
- Recomputed:
  - 5.11 cells a frame at strip-local 5.8 s (global 16.8 s, f403);
  - more than 2 cells a frame for 1.31 s;
  - 97.3 % of the 42.5 units fed in 4.2 s.
- **New (my computation):** the strip moves at under 0.5 cells a frame (slow enough to read a picture) for 4.86 s in all: f264–368 and f430–441. Whether the pictures are *large enough* to read in those frames is not measured.
- The pack is a 160-vertex cylinder with smooth sides and flat caps (L370–375).

**The burn and swap, `V2/scene/cg2.py`**
- `pack_burn_material` (L151–272): an SDF of the traced reel (L159, L179) thresholded on the flat cap, with an ember line from L204.
- The pack is hidden and the reel mesh shown at `T_GOLD1` = 19.6 s, about f470 (L98, L414, L423).

**Atmosphere**
- Camera-facing glow cards for the source, halo, haze and reel back (`cg2.py` L335–355; `look2.py` L285–331), with `visible_diffuse = False` (`look2.py` L329), so they light nothing.
- The haze card is commented "a warm volume, not space" (L339), but it is a card.
- A compositor SunBeams pass (L383).
- Dust removed (L527).

**Motion blur**
- Sub-frame accumulation (`cg2.py` L591–620) at times tg + (k/n − 0.5)·0.5/24.
- For n = 3 the offsets are −0.25, −0.083 and +0.083 frame. The samples are 1/6 frame apart and centred 1/12 frame early.
- At 5.11 cells a frame, the three copies are therefore about **0.85 picture cells apart**, three discrete ghosts (VERIFIED arithmetic; consistent with `EV/f10` and my f403 view).
- The samples are averaged from 8-bit PNGs after the Filmic view transform (`look2.py` L48–49, L52).
- The default is `--blur 1` (L571). The ×3 comes from the launch flag.

**v1**
- The strip has five slots, four pictures and a blank (`FL/scene/strip.py` L32–33).
- The beam is a 13 kW, 14° spot in a fog box (`FL/scene/light.py` L32–36).
- "the camera turns to an empty stretch of compound for about 0.4 s (284 to 292)" (`FL/docs/QC_REPORT.md:136`).

## 3. Creative criticism

- **AI CRITICS** (quoted from the audit's `T` extraction; I re-read only `ROUNDS.md` L232):
  - r13-B, S04: "Story hinge happens off-screen" (`T L8960`).
  - v2r01-A, S04: "a flat cream wash with a washed-out ghost of the scene, so the white-out looks muddy and low-contrast" (`T L13137`). S05: "the strip is just drifting, with no reel winding visible until S06".
  - v2r01-B, S04: "a bright light wedge rises from the roof with a hard, perfectly vertical right edge, like a matte line" (`T L13233`). S06: "a glowing alien glyph … there is no fire or ember".
  - Both v2r01 critics: weakest shot S06, "the hinge reads as an eclipse turning into a glowing glyph, cream not gold" (`FL/cook/ROUNDS.md` L232).
- **Auditor's criticism.**
  - The brief's central image is light turning into film, and the cut never lets the audience see the light *do* anything to the film or the air.
  - The beam is a bloom in a locked-off generated shot. The join is a flash between two worlds. The film then appears in an empty studio lit by cards that cast no light.
  - The strip's best moments, large and slow at about 11.5–12.5 s, are early. The "roll" the Director asked for is mostly a smear. The reel is born from a graphic glyph on a disc that reads as an eclipse.
  - Each step is competent in isolation, but the causal chain from beam to strip to reel is never visible.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The hinge is hidden by design: a white-out between two media, now with 0.25 s of pure warm white in the edit script. This contradicts the master prompt §6 and directive L13. | **VERIFIED** | `assemble.sh` L15, L25, L31–32, L6–7; `SPEND_LOG.md` L15; `REFERENCE_STUDY.md` L24/L32/L39; peak luma measured (§2.3) |
| 2 | The generated beam shot cannot "move alongside the beam": it was prompted and delivered locked off. | **VERIFIED** (measured pan 0.0 %W/s; prompt at `T L11466`) | |
| 2b | The vertical wedge and bloom (rather than rays toward the camera) result from the locked-off prompt plus the "blooms in the lens" instruction. | **SUSPECTED** | One take, C2. C was rejected as smoke (`SPEND_LOG.md` L9). |
| 3 | v1's strip was 5 frames long, which is the "too short" reel. | **VERIFIED** | `strip.py` L32–33; the compromise logged at `FL/cook/ROUNDS.md` L16 |
| 4 | v2's strip peaks at 5.11 cells a frame and is above 2 cells a frame for 1.31 s. Only 4.86 s is below 0.5 cells a frame. | **VERIFIED** (computation from `strip2.py` L26, L52–69) | |
| 4b | So the viewer still perceives a short, whippy strip. | **SUSPECTED** | Untested at speed. |
| 5 | The pack has no reel identity (a flat-capped cylinder). The "transformation" is a planar SDF threshold followed by a mesh swap at 19.6 s, which is technically the swap the brief forbids. | **VERIFIED** | `strip2.py` L370–375; `cg2.py` L151–272, L414, L423 |
| 5b | The swap is invisible in practice. | **SUSPECTED** | f469–472 are not rendered at 1080p yet. |
| 6 | Light and atmosphere are 2D cards and compositor effects, so "light becoming a medium" has no physical carrier. | **VERIFIED** | `look2.py` L285–331, L329; `cg2.py` L335–355, L383, L527 |
| 7 | The ghosting comes from 3 point samples spaced 1/6 frame, which is about 0.85 cells at the peak. | **VERIFIED** (code plus arithmetic; `EV/f10`; f403) | |
| 7b | Highlights dim in motion because the averaging is display-referred and 8-bit. | **SUSPECTED** | |
| 8 | v1 had no motion blur, so the strip jumped between frames into the coil. | **VERIFIED** | `FL/cook/ROUNDS.md` L19; `EV/f04b` |
| 9 | v1's coarse Eevee volumetrics softened the beam. | **SUSPECTED** | `fl_common.py` L138–141 (via the audit) |
| 10 | The brief conflicts on the strip, and the agent's compromise satisfied neither side. | **VERIFIED** | `SHOT_PLAN.csv` L6 and treatment L11 against the master prompt Shot 05 and `T L10568` |

## 5. Proposed tests

**Ground rules**
- Wait for the client's renders to finish; do not compete for CPU.
- Write only to a scratch dir outside both projects, and read client clips and frames by path. The Seedance output is paid client material and is never copied into STARFRAME.
- Use `python3 -B` when importing `strip2` or `cams2`.

| # | Decides | Test | Measurable pass |
|---|---|---|---|
| T1 | 1 | `media_inspect.py` and `video_motion.py` on the 1080p review cut once it is assembled: per-frame luma, and the share of pixels above 240, over 9.0–12.5 s. Before that, a 480-px variant of `assemble.sh` written in scratch, with the white hold removed and a match-dissolve. | Brief-compliant if no frame has more than 60 % of its pixels above 240. The current script fails by construction (6 frames at 100 %); record it. |
| T2 | 4, 4b | Without Blender: for each CG frame f264–442, compute cells per frame from `strip2.speed` and the screen width of the largest story picture, by projecting cell corners through `cams2.sample(CAM_STRIP, t)` and the rail. | Frames with a picture at least 8 % of frame width **and** under 0.5 cells a frame: at least 72 (3 s). The speed condition alone holds for 4.86 s; the size condition is unknown. |
| T3 | 7, 7b | On f400–405 (the 1080p frames now exist), compare the existing 3-sample frame with a 16-sample accumulation of the same frame, on a 480×270 crop. Also try centred offsets, (k+0.5)/n − 0.5. | Ghosting is confirmed if the edge-profile autocorrelation shows discrete peaks at about 0.85-cell spacing at 3 samples and not at 16. Highlight dimming is confirmed if peak luma falls by more than 10 % relative to a linear-light accumulation. |
| T4 | 5b | When f469–472 exist: PSNR for f469→470→471→472, plus `video_motion.py` VID-POPS on f440–500. | The f470→471 PSNR is within ±1 dB of its neighbours, and no pop is flagged at f470. |
| T5 | 5 | Show f432 (1080p) to 5 naive viewers: "what is this object?" | At least 4 of 5 say "film reel". |
| T6 | 6 | Previs in STARFRAME with generic geometry only: `lighting_rigs.projector_beam()` (scattering confined to the cone, noise dust) with a plain strip passing through it. 320×180, 16 spp, 24 frames. Then `light_qc.py --beam-mask` and `render_bench.py`. | BEAM-CONTRAST ≥ 0.06 and the strip visibly lit by the beam. Report seconds per frame, which decides whether a real volume beam is affordable. |
| T7 | 1, 2 | A continuous hinge previs, no spend: `camera_rigs.dolly_track` alongside the beam into strip formation in one move, then `camera_qc.py`. | CAM-ANG-KICK empty. Peak pan within the project's own 75–85 %W/s "floating pan" target (`FL/cook/ROUNDS.md` L84), noting that RED's 14.3 %W/s rule warns. Naive viewers asked "where did the film come from?": at least 4 of 5 answer correctly. |
| T8 | Overall | `review_pack.py --compare` (current against the previs), at speed with sound. | The Director's verbatim verdict. |

## 6. What would count as fixed

**Measurable**
- No frame has more than 60 % of its pixels above 240 across the hinge.
- The camera is continuous through the hinge (a single move, or a cut the Director approves).
- At least 3 s of the strip is both large (≥ 8 % of width) and slow (< 0.5 cells a frame).
- No discrete ghosting at the peak, or a peak speed low enough that 3 samples are within 0.3 cells.
- No pop at the swap.
- 4 of 5 naive viewers name the reel and the origin of the film.

**What only the Director can judge, at normal speed with sound**
- "real and seamless".
- "longer and more cinemative".
- "let it roll till it finally transforms into the film reel".
- Whether it feels like "the signature cinematic spectacle".

## 7. Reusable lesson

If a transition needs a flash to hide the join, the join is the problem. Keep the light-to-film hinge in one medium and one camera move. Measure legibility in picture cells per frame and on-screen picture size before rendering: 5 cells a frame is a blur, however long the strip is.
