# Citation spot-check of STARBOY_AUDIT.md and HOMEMADE_AUDIT.md

Checked 20 Nov 2026, about 15:50–16:15 local, by an agent independent of both audits.

**Method**
- For each audit I picked the most consequential claims: those that later sections, case studies or decisions rely on.
- For each claim I opened the cited file at the cited line myself, read-only, and recorded what is there.
- Where the claim is a measurement, I re-measured it where I could do so cheaply and read-only:
  - `video_motion.py` on the delivered MP4s;
  - a parse of the Blender logs;
  - a read-only numpy load of one asset.
- Outputs went to `/private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/89dff3f8-eaf7-47d1-b32e-0a08cd450a06/scratchpad/cases/`.
- Nothing in either client project was written, moved or rendered. No process was inspected or touched.

**Verdicts**
- **CONFIRMED**: the line says what the audit says.
- **DIFFERS**: the substance is close, but a number, line or interpretation is off, as described.
- **NOT FOUND**: nothing at or near the citation supports the claim.

**Note on `cg2.py`.** `homemade/first_light/v2/scene/cg2.py` was edited by the live client session at 15:12:25 local, during the HOME MADE audit. The audit says its line numbers refer to that version. When I read the file (about 15:55) its mtime was still 15:12:25 and every cited line matched, so **no line numbers have shifted**. If the client edits it again, line numbers may move. That would not mean the audit was wrong.

---

## STARBOY_AUDIT.md

Paths:
- `P/` = `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/`
- `S/` = `P/scripts/`
- `FP/` = `P/06_FILM_PRODUCTION/`
- `PV2/` = `FP/PROCESSION_V2/`
- `R02/` = `PV2/R02/`
- `DIR/` = `FP/00_DIRECTOR/`
- `PACK/` = `~/Desktop/starboy/STARBOY_FIVE_LEGACIES_PROCESSION_V2/`
- `MEM/` = `~/.claude/projects/-Users-ebenezerbarning-Desktop-starboy/memory/`

| # | Claim (audit) | Citation | Verdict | What I found |
|---|---|---|---|---|
| S1 | The cloud is ten flat horizontal quads, 800×800 units, with an emission/diffuse/translucent material cut by noise. | `S/r02_make_scene.py:269-277` | **CONFIRMED** (one small detail differs) | The loop is at L275, `np.linspace(PP.CLOUD['base'], PP.CLOUD['top'], 10)`. Each quad runs x −400…400 and y `y0`…800, with `y0` = −9 (`S/r02_plan.py:102`), so it is 800 × 809 units. The shader is at L255–268. There is also a separate `cloud_under` proxy (L311). |
| S2 | There is no volume shader; the only "volume" match is a ray-visibility flag. | `S/r02_make_scene.py:536` | **CONFIRMED** | L536 `visible_volume_scatter`. `proc_scene.py` has no "Volume" match. |
| S3 | Transparent bounces were raised to 32 for the ten slices. | `S/r02_make_scene.py:262` | **CONFIRMED** | Verbatim, including "at 8 a ray through all of them returned black". |
| S4 | The sea is a height grid of 361×435 at about 0.05 units, rewritten every frame. | `S/proc_scene.py:571-577`, `:859` | **CONFIRMED** | `SEA_BOX` (−9, 9, −20.2, 1.5) and `SEA_N` (361, 435) give 0.050 units per cell and 157,035 vertices. L859 rewrites them. |
| S5 | The droplets are glass spheres: transmission 1.0, roughness 0.03, IOR 1.33. | `S/proc_scene.py:615` | **CONFIRMED** | Verbatim. |
| S6 | Depth of field is off in the Procession (on in the earlier film scene). | `S/proc_scene.py:737`, `S/r02_scene.py:976`, `S/film_scene.py:357` | **CONFIRMED** | `use_dof = False`, `False`, `True` respectively. |
| S7 | Motion blur is off throughout, and the R10 report's "motion blur on" was false. | `PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md:162` (I2), `:188` (J11); `MEM/…film-production.md:100` | **CONFIRMED** | I2: "The Formation Proof R10 report said "motion blur on"; that was wrong", with the measurement (6.4 levels mean difference). J11: "No motion blur (as I2)". Memory L100 states the same. |
| S8 | 127 Blender logs: 11,146 frames and 55.1 h of rendering (+ about 7.1 h overhead). | §5, logs under `P/` | **DIFFERS** (minor) | My re-parse of Blender's per-frame `Time: … (Saving: …)` lines: 144 `.log` files under `P/`, 133 with a Blender header, 123 with per-frame lines, give **11,228 frames and 52.1 h** (52.4 h with saving). Big runs come out 3–6 % lower than the audit's (r12 9.29 h vs 9.80; r11 5.69 h for 789 frames vs 5.99 h for 788; r12d 2.82 vs 3.00). Others match (hero proof 1.94 = 1.94; `render_r03_a` 1.60 vs 1.61). The audit's exact method (perhaps wall time between `Saved:` lines) is not stated precisely enough to reproduce. The order of magnitude and every conclusion stand. |
| S9 | "The movie has not been watched at normal speed by anyone; I can only read frames." and "Nobody has listened to it". | `FP/05_COOK/ROUNDS.md:136`, `:134` | **CONFIRMED** | Verbatim at both lines. |
| S10 | From r02 on, the rubric asks only "as previs". The r12 rubric says "Do not mark down noise or softness", forbids shape changes, and says "Do not call the result 'Hollywood' or 'Netflix' standard". | `R02/06_COOK/critics/RUBRIC_R02.md:25`; `RUBRIC_POLISH_r12.md` L9, L69–71, L74, L13; `PV2/06_COOK/critics/RUBRIC.md:13-15` | **CONFIRMED** | All verbatim at the cited lines. RUBRIC.md L13–15 has the dual "as previs" / "as final imagery" scores. |
| S11 | Neck: the 180° swivel until round 9; since round 10 a planar arc whose curvature changes, with the head rigid; a constant-thickness extrusion; 210° in 34 frames, at most 10.0° a frame; headroom 12.3 px. | `S/r02_plan.py:164-174, 230-237, 239`; `R02/06_COOK/ROUNDS_R02.md:760, 762` | **CONFIRMED** (with one nuance) | All present. Nuance: "curvature 0 = neck stretched up, head raised" (`:172-173`) describes iterations 1–5. Since iteration 6, curvature 0 is the head-forward start pose `g0` (`:175-187`). The mid-turn column still follows from the blend (see `case_studies/starboy-sankofa-neck.md` §2.4). |
| S12 | The rear: back never designed; 8 % deep; 33 ribbon self-overlaps; the braid 0.9 units = 0.44 px; the film rear is provisional, with options C and D open. | `FP/09_CORONATION_TURN_PROOF/REAR_GEOMETRY_AND_RIBBON_ISSUES.md:17, 26-29, 40`; `PV2/06_COOK/ISSUES.md:22, 38`; `S/proc_rear.py:1-24` | **CONFIRMED** | All verbatim. |
| S13 | Rear tone: the `rear` material mixes in dark brown (0.050, 0.022, 0.007) at roughness 0.46 through its field attribute, "This would explain the dark brown cells at 862–872". Marked VERIFIED for the material and HYPOTHESIS for its use. | `S/proc_scene.py:119, 126-129, 136` | **DIFFERS**: the cited lines are right, but the hypothesis is contradicted | `MATS['rear']` is defined (L136) but **never assigned**: the only matches are its definitions in `proc_scene.py:136` and `r02_scene.py:139`. The film ring is hung with `gold` (`S/r02_scene.py:293`) and the rear reliefs with `rear_relief` (`:348`). In `PV2/03_ASSETS/FILM_REAR_r01.npz`, `field` = 0.000 on all 81,759 ring vertices at z −20…−10 (the rear face and carved channel). The dark field (mean 0.95) is only at z 10–14, the front recess. `S/proc_rear.py:117` says so: "the reverse is polished metal, not the darker field of the front". The dark cells must have another cause; the case study suspects reflection of the dark night. |
| S14 | Critic score and observation lines: water r1 "skim 6, strike 3, glide 7" at `ROUNDS_R02.md:75`, r2 at `:284`; ascent r1 at `:76`; O1–O7 at `FORMATION_PROOF_REPORT.md:230-236`. | as given | **DIFFERS** (off by one) | The water rows are at `:74` and `:283`. `:75` and `:284` are the ascent rows, and `:76` is the docking row. In the formation report, O1 is at `:231`, O2 at `:232`, O3 at `:233`, O5 at `:235` (matches) and O7 at `:237`. The content of every quote is correct. |
| S15 | Director's directive quotes (geometry QC L16, L17, L19, L98, L114, L124; Coronation Turn L32, L48, L125; the polish directive L5–15; the pack's `CONCEPT_AND_SCREENPLAY.md:22`). | `DIR/…`, `PACK/…` | **CONFIRMED** | All verbatim. GQC L124 is a recorded choice ("Recommended" option), not a typed sentence, which the audit does not say. |
| S16 | Mean Y per shot (e.g. B09 197.7, B10 195.5, B11 179.7, B12 205.2). | §3 Q2.4, §6(a), §6(b) | **CONFIRMED** (re-measured) | `video_motion.py` on the r12d clean MP4 gives 211.5, 208.9, 190.5 and 220.3 on a full-range scale. These equal the audit's limited-range values after (Y−16)×255/219, within 0.2. |

**STARBOY tally (16 claims): 13 CONFIRMED, 3 DIFFERS, 0 NOT FOUND.**
- The DIFFERS are S8 (hours and frames about 5 % lower in my parse), S13 (hypothesis contradicted by the data) and S14 (line numbers off by one).
- S1 is counted as CONFIRMED despite its 800 × 809 detail.

---

## HOMEMADE_AUDIT.md

Paths: `V2/` = `~/Desktop/homemade/first_light/v2/`, `FL/` = `~/Desktop/homemade/first_light/`, `T` = the session transcript `df6f5185-….jsonl` (streamed by line number).

| # | Claim (audit) | Citation | Verdict | What I found |
|---|---|---|---|---|
| H1 | The v2 light-to-film join is a white-out: a warm-white colour source, an exponential blend to white, and a CG fade-in from warm white. | `V2/edit/assemble.sh` L25, L31–32 | **CONFIRMED** | L25 `color=c=$WARM` (`WARM=0xFFF0DC`, L15). L31 is the `exp((T-1.0)/0.433)` blend, full at the join. L32 is `fade=in:st=0.25:d=0.7:color=$WARM`. In addition, L32 means the assembled review cut will hold 0.25 s of pure warm white. |
| H2 | Measured mean luma in the preview: f228 84 → f246 113 → f258 179 → **f261 224/255** → f270 139 → f282 60. | §7 table | **CONFIRMED** (re-measured) | `video_motion.py` on `V2/renders/THE_FIRST_LIGHT_v2_motion_preview.mp4` gives 79 / 113 / 190 / **242** / 143 / 52 on a full-range scale. That equals the audit's limited-range figures after (Y−16)×255/219. |
| H3 | The roof and chimney drop from +3.4 units with `expo_out`. | `V2/scene/cg2.py` L424–429 | **CONFIRMED** | Verbatim (chimney lag 0.12 s). |
| H4 | The pack is hidden and the reel mesh shown at `T_GOLD1` = 19.6 s: a mesh swap masked by gold. | `cg2.py` L414, L423 (L98) | **CONFIRMED** | `self.strip.pack.hide_render = tg >= T_GOLD1` (L414); `em["reel"].hide_render = tg < T_GOLD1` (L423); `T_GOLD1 = 19.6` (L98). |
| H5 | Strip speed: 0.36 → 34.94 units/s (×97); 5.1 cells a frame at f403; over 2 cells a frame for 1.30 s; 97.3 % fed in 4.2 s. | `V2/scene/strip2.py` L24–28, L52–69 | **CONFIRMED** (recomputed) | `V_FAST` = 34.942, ×97.1, `PITCH` = 0.2850; peak 5.108 cells a frame; 1.31 s over 2 cells a frame; 41.35 of 42.5 units fed between 3.2 and 7.4 s. |
| H6 | Critics get "three frames rendered from the film for the same shot" and score motion by inference. | `FL/cook/critic_prompt.md` L3, L13 | **CONFIRMED** | Verbatim at both lines. |
| H7 | Motion blur by full re-render: 3 sub-renders where the film moves faster than 3 units/s, 6 in the pull-back whip, at `max(8, samples//2)`, averaged. | `cg2.py` L591–615 | **CONFIRMED** (one nuance) | All present (L591–620). Nuance: the default is `--blur 1` (L571), so the ×3 comes from the launch flag (the logs show `sub=3`). The sample offsets (k/n − 0.5)·0.5/24 are not centred (−0.25, −0.083, +0.083 frame). |
| H8 | The default "rise" arrival translates (0, 0.8, −0.18) with no rotation toward a front-on 85 mm camera. | `cg2.py` L486–491, L143–146 | **CONFIRMED** | The location is set at L489, and the rise branch sets no rotation. Reveal at L491. `CAM_LOCK` is 85 mm (L144–146). |
| H9 | The swing variant turns each letter from 88°, moves it 0.4 units in depth, and makes it opaque after 8 %. | `cg2.py` L111–114, L474–484 | **CONFIRMED** (client-code inconsistency noted) | `SWING_DEG = 88.0` (L114). The comment at L112 says "from 80 degrees". The value is 88, as the audit states. |
| H10 | The docstring still describes "two macro glides over the 3D letters", which the CEO change removed. | `cg2.py` L3–7, L106–110 | **CONFIRMED** | Verbatim. |
| H11 | Spend: Seedance v2 1,710,950 tokens; ident_v3 880,875; total 2,591,825; 538,650 (20.8 %) on rejected or unused takes; Kling 20.0 credits. | `V2/seedance/SPEND_LOG.md` L7–17; `T L10630`; `T L1902` | **CONFIRMED** | The log rows sum to 1,710,950. `T L10630` lists 390,825 + 245,025 + 245,025. `T L1902` has `"creditsConsumed":20.0`. 293,625 + 245,025 = 538,650 = 20.8 %. |
| H12 | The Director's verbatim messages and timestamps. | `T L1674`, `L10568`, `L13909`, `L14214`, `L14376`; master prompt `T L2702` | **CONFIRMED** | All verbatim with matching UTC timestamps. Master-prompt phrases I located: "The camera moves alongside the beam.", "Random flashes.", "not a physical strip being thrown through space", "three or four legible glimpses", "sudden mesh swap", "true dimensional 3D letters", "Avoid white-out, excessive bloom or overexposure.", "Do not mark the work approved simply because technical checks pass." |
| H13 | The v2 world is black to camera rays, the softboxes are invisible to the camera, the glow cards light nothing, the output is 8-bit, Filmic MHC, CPU. | `V2/scene/look2.py` L80–95 (L94), L75, L329, L52, L48–49, L29 | **CONFIRMED** | All present at the cited lines. |
| H14 | v1 letters: start 553, stagger 3, 26 frames; depth 2.4·(1−back_out); tilt −26°; opacity to 1 at 35 %. v1 strip: 5 slots (4 pictures + blank). | `FL/scene/emblem_anim.py` L26, L162, L163, L167; `FL/scene/strip.py` L32–33 | **CONFIRMED** | Verbatim. |
| H15 | The brief conflicts: "No unnecessary filmstrip"; "avoid an unmotivated filmstrip wipe"; "avoid solid neon cone and white-out"; boards "mood/composition only"; "No Kling/Seedance spending … authorized". | `SHOT_PLAN.csv` L6; `DIRECTORS_TREATMENT.md` L9, L11; `CODEX_CLAUDE_MASTER_DIRECTIVE.md` L13, L15; `README_FIRST.md` L8, L13 | **CONFIRMED** | All present (treatment L11 contains the filmstrip phrase). |
| H16 | Test e-T6: "the frame at which all nine letters are ≥ 80 % of their settled face area". | §6 e-T6 | **DIFFERS** (minor) | HOME MADE has 8 letters. The swing window at `cg2.py` L596 uses 7 × `NAME_STAGGER`, which is consistent with 8. |

**HOME MADE tally (16 claims): 15 CONFIRMED, 1 DIFFERS, 0 NOT FOUND.**

**Time-dependent statements (not errors).**
- The audit says the v2 fast-spool frames (f388 onward) were not yet rendered. At 15:12 local f0388–f0407 existed (log FRAME lines show `sub=3`, 174.8–284.9 s a frame).
- When I listed `V2/renders/cg_1080/` at 16:14, its newest files were f0407.png (15:12:04) and two `_sub.png` leftovers (15:15). The logs were last written at 15:16.
- The client's `FL/cook/ROUNDS.md` L272 (appended 16:22) explains the gap: the render "was paused with SIGSTOP from 15:17 to 16:15 and then resumed". By 16:24, f0408–f0413 existed.
- At `T L14502` (14:17:30Z) the session reported rendering two 720p versions (rise and swing) for the Director. By 16:22 they were in `V2/renders/ending_options/` (rise, swing, side by side, and a swing contact sheet).
- I did not inspect any process.
- `FL/cook/ROUNDS.md` grew from 263 to 272 lines through an append (L265–272, "Ending option B"). Every line I cite from it (16, 19, 84, 144, 157, 192, 208, 216, 232, 237, 240, 245–248, 252, 253, 260, 262, 263) is unchanged.

---

## Audit claims I found wrong or imprecise

1. **STARBOY §6(d) cause 5 (rear tone): contradicted.**
   - The `rear` material the audit cites is never assigned in the film scene.
   - The ring's rear vertices carry `field` = 0, so they are polished gold. The dark field exists only in the front recess.
   - The dark-brown cells at 862–872 therefore are not a dark base colour.
   - Re-analysed in `case_studies/starboy-ring-reverse-surface.md`.
2. **STARBOY §5 totals: not reproduced exactly.** I get 11,228 frames and 52.1 h, not 11,146 and 55.1 h, with per-run hours 3–6 % lower on the long runs. The magnitude stands.
3. **STARBOY critic line numbers off by one.** `ROUNDS_R02.md:75/:284/:76` should be `:74/:283/:75`; `FORMATION_PROOF_REPORT.md` O1–O3 and O7 are one line later than cited.
4. **STARBOY §6(b) observation: imprecise.** "the five are flat gold cut-outs on a pale, featureless sky" (640–682). From 652 on, soft cloud masses with blue-grey gaps are visible behind the symbols in `E/b1`. The audit's real point stands: nothing passes in front of the symbols or the lens.
5. **STARBOY §6(c) cause 2: imprecise.** "At curvature 0 the neck is 'stretched up from the chest, the head raised'" quotes the iteration 1–5 comment. In the approved iteration 6, curvature 0 is the head-forward pose. The column comes from the blend's in-between instead.
6. **STARBOY §6(a): an omitted cause.** The audit hypothesised that the cream sea comes only from the near-black mirror material. It did not mention that the sea shots wrap the water shader in a haze emission of tan colour (0.50, 0.38, 0.26) at 0.010 per unit (`S/proc_scene.py:60-75, 594, 790`; `S/r02_plan.py:953`). Which dominates is untested.
7. **HOME MADE e-T6: "nine letters" should be eight.**
