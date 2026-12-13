# HOME MADE studio idents: production audit

Audit date: 2026-11-20 (session clock). Auditor: Claude (read-only audit, no renders, no paid calls).
Scope: `~/Desktop/homemade/` (ident → ident_v2 → ident_v3 → first_light v1 → first_light v2) and the live session transcript.

> **Errata after the independent citation check (20 Nov 2026, `audit/CITATION_CHECK.md`).** 15 of 16 checked claims confirmed, 1 differs (e-T6 said "nine letters"; HOME MADE has eight, corrected inline). Later findings from the case studies (`case_studies/homemade-*.md`): the review cut holds 0.25 s of pure warm white at the join (`assemble.sh` L32); the generated beam shot C2 is locked off (pan median 0.0 %W/s) although its brief asks for a camera moving alongside the beam; the three motion-blur sub-frame samples are not centred (−0.25, −0.083, +0.083 frame). Status after the audit: the 1080p render was paused 15:17–16:15 and resumed (client `ROUNDS.md` L272); rise/swing comparison clips exist in `V2/renders/ending_options/`. No Director decision on them was found.

## Conventions

- **Path shorthands.** `HM` = `~/Desktop/homemade`. `FL` = `HM/first_light`. `V2` = `FL/v2`. `T` = `~/.claude/projects/-Users-ebenezerbarning-Desktop-homemade/df6f5185-7a32-4dc5-a69b-c3084b279fd8.jsonl` (the transcript). `EV` = `/Users/ebenezerbarning/Desktop/STARFRAME/audit/evidence/homemade/`.
- **Citations.** `T L1234 2026-11-20T09:25:05Z` is a transcript line number plus its timestamp. Transcript timestamps are UTC.
- **Local time.** File mtimes, `ROUNDS.md` and `README.md` use local time, which is UTC+1. That offset is checked: at `T L14210` (13:30:22Z) the assistant says "The 1080p render restarted at 14:28", and `ROUNDS.md` L263 records the same restart.
- **Labels.**
  - **VERIFIED** means a file, a code line, a frame I extracted or a measurement I ran proves the point.
  - **HYPOTHESIS** means it is plausible but not proven here.
  - **DIRECTOR** means the Director's verbatim words.
  - **AI CRITIC** means a COOK critic agent's words.
- **Missing evidence.** Where nothing was found, the text says "no evidence found".
- **Read-only.** Nothing in `HM` or `~/Desktop/starboy` was created, changed or moved. `V2/renders/cg_1080` (a live render) was only read: finished PNGs and `ls` metadata.
- **`cg2.py` changed during the audit.** The client session edited `V2/scene/cg2.py` at 15:12:25 local (now 626 lines). It added an optional `--arrival swing` letter variant (L111–114, L474–484, L596–597). All `cg2.py` line numbers in this report refer to that 15:12 version.
- **What the live render uses.** The two live 1080p processes (`ps`: elapsed 46:59 at 15:14 local, so started at about 14:28) were launched with no `--arrival` flag, so they render the default `ARRIVAL = "rise"` (L113). They also loaded the module before the edit. A separate 960 px "swing" test render started at about 15:12 local, writing to the client session's scratchpad.

---

## 0. Sources read

**Memory index** (used as an index only; each claim was checked):
- `~/.claude/projects/-Users-ebenezerbarning-Desktop-homemade/memory/MEMORY.md`
- `feedback-photoreal-not-cartoon.md`
- `project-first-light.md`

**Transcript `T`** (128 MB; streamed with `python3`, never loaded whole). I extracted:
- Typed user turns (`type=="user"` with string or `text` content, tool results skipped).
- Queued typed messages (`queue-operation` enqueue entries).
- The one `AskUserQuestion` answer.
- Image attachments at L1674 and L2702.
- Seedance and Kling tool calls and their results (task ids, `total_tokens`, `creditsConsumed`).
- Critic hand-backs at L8727, L8960, L10165, L10264, L13137 and L13233.
- The assistant's long summaries at L716, L1670, L2698, L5429, L10563, L11760, L13898, L14210 and L14371.
- Artifact comment monitor entries: `everHadThreads: false` on all three watched artifacts, so there were **no artifact comment threads**.

**Brief pack:**
- `HM/HOME_MADE_HOUSE_OF_A_THOUSAND_STORIES_V3/README_FIRST.md`
- `03_PRODUCTION/CODEX_CLAUDE_MASTER_DIRECTIVE.md`
- `DIRECTORS_TREATMENT.md`
- `RESEARCH_AND_ASSET_POLICY.md`
- `SHOT_PLAN.csv`
- The board images, viewed through the Director's attachment (Image #2) and `FL/cook/refs/R04–R06, R10`.

**First Light v1:**
- `FL/cook/BRIEF.md`, `SHOTS.md`, `ROUNDS.md` (full), `critic_prompt.md`, `critic_prompt_v2.md`
- `FL/docs/QC_REPORT.md` (full), `CAMERA_PLAN.md`, `SCREENPLAY.md` (continuity section)
- `FL/renders/animatic_v1/build_report_*.json`, `FL/cook/stills/*/build_report.json`
- `FL/scene/fl_common.py`, `light.py`, `strip.py`, `emblem_anim.py`, `kids.py` (header), plus the docstrings of every other scene, tool, brand and audio module.

**First Light v2:**
- `V2/README.md`, `V2/seedance/SPEND_LOG.md`, `V2/research/REFERENCE_STUDY.md`, `V2/edit/assemble.sh`
- `V2/scene/cg2.py` (full), `strip2.py` (timing and update), `look2.py` (setup, studio, glow card), `cams2.py` (full)
- `V2/renders/cg_1080_a.log`, `cg_1080_b.log`, plus the mtimes of every finished frame in `V2/renders/cg_1080/`.

**Earlier idents:**
- `HM/ident_v3/review/index.html` (text), `hero_scene.py` (header and letter code), `comp3.py` (header), `finish.sh`
- The docstrings and render settings of `HM/ident/ident_scene.py`, `ident_v2/story_scene.py`, `anim.py`, `assets.py` and `comp.py`.

**Videos and frames I extracted and looked at myself** (all saved to `EV`, 26 files, 1.2 MB):
- `ident/preview_greybox.mp4` (info only)
- `v1_light_reveal/HomeMade_ident_v1_1080p.mp4`
- `ident_v2/storyboard/animatic.mp4`
- `ident_v3/HomeMade_Ident_v3.mp4`
- `FL/renders/animatic_v1/THE_FIRST_LIGHT_animatic_v1.mp4`
- `V2/renders/THE_FIRST_LIGHT_v2_motion_preview.mp4`
- `V2/renders/cg_1080/f0276–f0387.png` (finished frames)
- `V2/renders/stills/*`
- The contact sheets `FL/review/contact_sheet_8_shots.jpg`, `FL/cook/compare/v2r01/contact.jpg` and `FL/proofs/transform/light_to_reel_6_states.jpg`.

---

## 1. The Director's verbatim feedback timeline

Every message the Director typed (or queued while the assistant was busy), quoted exactly, typos included. Nothing else in `T` is the Director's own words. Quotes from AI summaries are not used as Director evidence.

| # | UTC | `T` line | Channel | Verbatim | What it reacted to (evidence) |
|---|---|---|---|---|---|
| 1 | 11-19 17:59:29 | L10 | typed | "@logo" | `HM/logo.jpeg` |
| 2 | 11-19 18:00:10 | L63 | AskUserQuestion answer (a tool result, the only one) | "Cinematic studio intro" | the assistant's question at L61 |
| 3 | 11-19 18:42:04 | L720 | typed | "i like what you have done but there is no wow factor to it. i need you to create a better story board,create and  animate the charactors and assets, and direct the story such that a concept will be animated into the 2D logo in the end.that is where there /cinematic-ident and the /cinematic-web-motion skill come to play." | See note A. |
| 4 | 11-19 19:03–19:48 | L1000, L1109, L1252, L1599, L1790 | queued | Five skill-install requests (x-motion, idea-to-motion, motion-graphic-director, cinematic-video-prompt, xianxia-cinematic-video-director); e.g. "install this skill for me : https://github.com/pisakhov/x-motion.git" | none |
| 5 | 11-19 19:47:03 | L1674 | typed + Image #1 | "the whole scene looks artificial and unreal. i need you to use the kling or seedance mcp to generate realistic assets for the scenes. let the hut be real but later turn into the hut in the logo. let the transition be so real and seamless. employ any of the skills at your disposal and give a hollywood standard movie intro or ident for home made. animate the letter in home made productions. create 3D cinematic assets and use it in the animation." | See note B. |
| 6 | 11-19 19:49:50 | L1857 | queued | "i have a lot of credit on seedance too" | |
| 7 | 11-19 20:40:57 | L2702 | typed + Image #2 | Pasted "THE FIRST LIGHT — OFFICIAL DIRECTOR'S MASTER PRODUCTION PROMPT", then: ".dont forget to make use of all other skills you deem useful. i have placed a folder by name "HOME_MADE_HOUSE_OF_A_THOUSAND_STORIES_V3" in the root folder for your reference and usage. please note that the image #2 that i have attached here is the concept i have chosen. please take your time and do a good job. a job that will wow viewers" | See note C. |
| 8 | 11-20 09:25:05 | L10568 | typed | "i do not like the way the children were modeled, they look cartoonish, i need you to use the seedance mcp to generate realistic characters. the reel that came out of the projection is too short. i need you to make the filmstrip longer and more cinemative. let it roll till it finally transforms into the film reel. i also need the letter to be 3D. take your time to create and model all the letters in the homemade into cinematic 3D. let the entire movie look realistic, cinematic with the wow factor. employ all the relevant skill available to you to do a much improved quality job that will stand the test of hollywood standard. you are at liberty to do a much more deeper research to get more inspiration to come up with a hollywood grade movie ident. watch and learn camera movements, lighting, cinematic animations, transitions. i'm giving you this website :https://maeditz.com/best-15-after-logo-intro-in-2026/  open and watch some interesting videos and learn some tricks and relevant knowledge to help you come up with a very great and professional movie ident with the wow factor and presence" | The First Light v1 gate-1 review (`T L10563`, 09:03Z; artifact MhW9CNvqsa94uZnzYivpZt) |
| 9 | 11-20 09:34:51 | L10980 | queued | "shw me what you generate from seedance once it's done" | |
| 10 | 11-20 09:43:56 | L11189 | queued | "while working, i need you to keep in mind that this is a movie intro or movie ident. let all the research you have done guide you all through.i need you to produce a great movie ident at the end of the work" | |
| 11 | 11-20 13:14:26 | L13909 | typed | "But the name is HomeMade Entertainment. And also if the name can come right after after the logo reveals than it showing up before it joins with the logo. feedback from the ceo of homemade entertainment. please effect these changes and keep all other parts not mentioned" (the original has line breaks) | See note D. |
| 12 | 11-20 13:37:37 | L14214 | typed | "HOME MADE arrives letter by letter from 23.0 s. Each letter's gold edges light first, then its white face fills as it settles into place.--- are the letters still 3D?" | See note E. |
| 13 | 11-20 14:07:13 | L14376 | typed | Quotes the assistant's offer ("If you want the depth to show during the arrival too, I can have each letter of HOME MADE swing in from an angle as it lands, so its gold sides catch the light before it settles flat. It would still come after the logo reveal."), then: "-- i would like to see how that also looks. if u can create a version to show this too so i can see it" | `T L14371`; the session's answer is the `--arrival swing` variant (`cg2.py` L111–114, L474–484), in test render at 15:12 local and not yet delivered |

**Notes on what each message reacted to:**

- **A (message 3).** It reacted to the first ident. At `T L716` (18:23Z) the assistant offered `ident/preview_greybox.mp4` ("the plain grey timing test") while the 1080p gold render was still running ("roughly 25 minutes"). The finished `v1_light_reveal/HomeMade_ident_v1_1080p.mp4` has mtime 19:50 local, which is 18:50Z, **after** this message. **VERIFIED by mtime**: the "no wow factor" verdict came before the gold render existed.
- **B (message 5).** The attached image is a screenshot of `animatic.mp4` at 00:08/00:18: the ident_v2 "Movie Night" paper-theatre animatic, with a projector beam and a countdown "3" on a sheet. Copy: `EV/q2_director_attachment_L1674_identv2_animatic_screenshot.jpg`. It was delivered at `T L1670` (19:37Z).
- **C (message 7).** Image #2 is the chosen eight-shot board (`EV/q0_director_attachment_L2702_chosen_board.jpg`). It replaced ident_v3, which was delivered 4 minutes earlier at `T L2698` (20:36Z). **No Director reaction to ident_v3 itself was found.**
- **D (message 11).** It reacted to the v2 motion preview (`T L13898`, 12:25Z: "was playing on your Mac"). That preview shows macro glides over HOME MADE at 21.3–23.0 s, before the lock-up (`EV/e05_v2preview_macro_letters_21.25-23.9s.jpg`).
- **E (message 12).** It reacted to `T L14210` (13:30Z) and to `V2/renders/stills/name_after_logo_21-25.5s_sheet.jpg`. The assistant replied at `T L14371`: "In the film itself you see less of that depth. The camera now ends straight-on".

**Key lines from the master prompt (message 7, `T L2702`), quoted where later sections rely on them:**

- **Shot 04:** "The camera moves alongside the beam." · "Create a continuous, motivated transition from the interior or exterior doorway toward the emerging projection." · Avoid: "Opaque gold cones." "Random flashes." "Abrupt environment replacement." "Unmotivated camera cuts."
- **Shot 05:** "It should resemble light becoming a cinematic medium, not a physical strip being thrown through space." · "Prefer three or four legible glimpses over dozens of unrecognizable miniatures."
- **Shot 06:** "Do not simply replace the filmstrip with a completed reel using a sudden mesh swap." · "The viewer must understand how the movement of the light becomes the reel."
- **Shot 08:** "These must be true dimensional 3D letters." · "Each letter approaches its final position, decelerates naturally and settles onto a precisely aligned baseline." · "Avoid random rotations, rubbery bouncing and collisions."
- **§6:** "Avoid white-out, excessive bloom or overexposure."
- **§9 Gate 5:** "Do not mark the work approved simply because technical checks pass."
- **§11:** "Do not mistake high contrast, bright gold materials or impressive still frames for good filmmaking."
- **§12:** "Make the filmstrip-to-reel transformation the signature cinematic spectacle." · "Make the 3D lettering arrive with exceptional elegance and precision."

**Memory-note check:**
- `feedback-photoreal-not-cartoon.md` L11 says "an earlier all-CG world 'artificial and unreal'". The image attached to that quote is the ident_v2 **paper-theatre** animatic. `ident_v2/story_scene.py`'s docstring reads: "A paper-theatre world (black card, gold foil) shot like a miniature". So "all-CG world" is imprecise: it was a deliberately stylised 2D-look world.
- "keep in mind that this is a movie intro… produce a great movie ident" is confirmed (row 10).

---

## 2. Answers Q1–Q7

### Q1. Why do the animations often fail to communicate the intended movement?

1. **The critic loop never sees motion. VERIFIED.**
   - Critics get "three frames rendered from the film for the same shot" plus a contact sheet (`FL/cook/critic_prompt.md` L3). They score motion as "what you can infer from the three frames… (say "inferred" if unsure)" (L13).
   - `ROUNDS.md` L144: "motion inferred from stills". Almost every motion score in the critic hand-backs is tagged "(inferred)" (`T L8727`, `L8960`, `L10165`, `L13137`, `L13233`).
   - Movement problems that only show at speed (strobing strip, roof sliver, letter fade) are therefore outside the feedback signal.

2. **The written briefs disagree on what should move. VERIFIED.**
   - `SHOT_PLAN.csv` L6 (S05): "No unnecessary filmstrip: brief luminous frame impressions only if they aid the transform".
   - `DIRECTORS_TREATMENT.md` L11: "avoid an unmotivated filmstrip wipe".
   - Against those, the master prompt has a "luminous filmstrip" in Shot 05, and the Director wrote "make the filmstrip longer… let it roll" (row 8).
   - `ROUNDS.md` L16 logs a compromise ("strip is built to *aid* the transform"). That 5-frame compromise is exactly what the Director rejected as "too short".

3. **The motion designed for the roof did not read, so it was replaced by the motion the treatment forbids. VERIFIED.**
   - Treatment L9: "The roof is revealed through one continuous arc drawn by the light; avoid a second unrelated object swooping in". Directive L15: "Roof: reveal by the returning edge of the same beam, no unrelated spinning roof".
   - v1 followed it (`emblem_anim.py` L23: `"roof": (482, 520)  # an arc of light draws the roof`). In the frames the arc starts as a small detached sliver at f487–492 (`EV/q1_fl1_roof_arc_f482-517.jpg`).
   - AI CRITIC r13-B (`T L8960`, S07): "Roof entry (f490, top-left): a small sliver flies in and reads as debris or a glitch. Fix: the gold roof descends from above as one sweep, lands with a slight overshoot".
   - v2 adopted the critic's version: `cg2.py` L424–429 drops roof and chimney from +3.4 units with `expo_out`. It is visible landing by f468 (`EV/q1_v2preview_roof_drop_19.0-20.2s.jpg`).

4. **Key hinges happen off screen or behind a flash. VERIFIED.**
   - v1: the camera turns to empty compound at f284–292 before the strip appears (`QC_REPORT.md` L136; `EV/f03_fl1_beam_hinge_S04_f246-302.jpg`).
   - v2: the light-to-film hinge is a white-out between two unrelated spaces (`V2/edit/assemble.sh` L25, L31–32; `EV/f05`). Details in case (f).

5. **Speeds are chosen beyond legibility. VERIFIED by computation from `V2/scene/strip2.py` L24–28 and L52–69.**
   - The strip accelerates from 0.36 to 34.94 stage-units/s (×97).
   - At the peak (strip-local 5.8 s = global 16.8 s, f403) the film passes **5.1 picture cells per 24 fps frame**. For 1.30 s the rate is above 2 cells per frame.
   - 97.3 % of the 42.5-unit strip is fed in 4.2 s.
   - In the preview, 8 consecutive frames f399–406 (`EV/f07`) show the strip as an unreadable thread at frame edge.

6. **Generated footage does not follow the requested motion. VERIFIED (prompt versus result).**
   - C2 was prompted with "brilliant golden light pours out of the doorway toward the camera as sharp, clean volumetric rays" (`T L11466`).
   - AI CRITIC v2r01 (`T L13137`, S04): "the doorway beam is a faint haze cone that rises vertically above the roof… It reads as a light leak".
   - Seedance A was prompted for "five Ghanaian children" (`T L10946`) and produced six (`SPEND_LOG.md` L7).
   - Seedance C turned into smoke and was rejected (`SPEND_LOG.md` L9).

7. **The letter motion is along the view axis, so it reads as a fade. VERIFIED.**
   - v1: letters travel 2.4 units in depth with opacity reaching 1 at 35 % of the move (`emblem_anim.py` L162, L167).
   - v2: in the default "rise" arrival (the cut being rendered), letters translate (0, 0.8, −0.18) with **no rotation** (`cg2.py` L486–491) toward a front-on 85 mm camera (`CAM_LOCK`, `cg2.py` L143–146).
   - The Director had to ask "are the letters still 3D?" (row 12), then asked to see a version where the letters swing in (row 13). See case (e).

8. **Code documentation drifts from behaviour. VERIFIED.** The `cg2.py` docstring L3–7 still describes "21.6-23.6 two macro glides over the 3D letters", which the CEO change removed (L106–110). This is still true in the 15:12 version. That is a risk for anyone reusing this as a template.

### Q2. Why do some scenes look like flat motion graphics rather than 3D cinema?

1. **The v2 CG half has no world. VERIFIED.**
   - `look2.studio_world` returns black to every camera ray (`look2.py` L80–95, the "Is Camera Ray" mix at L94). Its softboxes are `visible_camera = False` (L75).
   - The only "atmosphere" is camera-facing emission billboards (`glow_card`, `look2.py` L285–331) used for the source, halo and haze (`cg2.py` L335–339, each with a `TRACK_TO` constraint toward the camera) and the reel backlight (L355).
   - The haze card is commented "a warm volume, not space" (`cg2.py` L339), but no volume shader exists anywhere in `V2/scene` (grep for Volume finds only `volume_bounces`).
   - Frames: `EV/f06` (preview) and `EV/f09` (finished 1080p f276–387) show a ribbon in a black or brown void.
   - AI CRITIC v2r01-B (`T L13233`): "the black starfield… read as outer space". `ROUNDS.md` L232: "the CG half goes cold and empty after the photoreal half".

2. **Planar layouts parallel to the lens. VERIFIED.**
   - v1 S05: "The strip travels flat and parallel to the lens" (`QC_REPORT.md` L140); see `EV/f04` f312–360.
   - The v2 wound pack is a flat-capped cylinder (`strip2.py` L370–375: "sides smooth, flat caps"), seen face-on: AI CRITIC "an eclipse or planet, not a wound film reel" (`T L13233`, S06).
   - The reel transformation is a 2D signed-distance threshold on that flat cap (`pack_burn_material`, `cg2.py` L151–272).

3. **Every version ends on the flat raster or a front-on view. VERIFIED.**
   - The brief requires this: "The final animation must resolve into the approved flat logo" (master prompt §2).
   - v1 dissolves the 3D lock-up into the approved PNG over 600–620 (`QC_REPORT.md` L48; `tools/plate_resolve.py`).
   - ident_v3 dissolves to `logo.jpeg` pixels at 15.70–16.30 (`ident_v3/comp3.py` docstring).
   - The first ident's type "isn't retyped: it's the actual pixels from your logo" (`T L716`).
   - v2 lands front-on at 85 mm (`cg2.py` L143–146, camera logic L532–550).

4. **Deliberately stylised looks. VERIFIED.**
   - ident_v2: "A paper-theatre world (black card, gold foil) shot like a miniature" (`ident_v2/story_scene.py` docstring). The Director's reply was "the whole scene looks artificial and unreal" (row 5).
   - v1 children: "Bodies are metaball volumes… heads are a separate smooth analytic surface" (`FL/scene/kids.py` L22–24). DIRECTOR: "they look cartoonish" (row 8). Side by side: `EV/q4_children_v1_code_vs_v2_seedance.jpg`.

5. **Proxy render settings. VERIFIED.**
   - v1 animatic: Eevee, 960×540, 16 TAA samples, **no motion blur** (`ROUNDS.md` L19; `fl_common.setup_render` defaults `motion_blur=False`, L116 and L142; `film.py` L216 does not enable it).
   - Fast moves therefore render as crisp, separated frames (`EV/f04b` f366–373: the strip changes shape abruptly frame to frame).

6. **Thin extrusion in ident_v3. VERIFIED by code numbers.** `hero_scene.py`: `EXTRUDE, BEVEL = 0.05, 0.022`, i.e. 7.2 logo-px of depth. Against a cap height of about 90 px (the HOME MADE cap height given in `T L14371`) that is about 8 %. v2 raised it to 26 px on 90 px (29 %, `T L14371`). ident_v3's letters read as flat white text flipping (`EV/e03`).

### Q3. Why do camera movement and transitions sometimes lack continuity?

1. **v2 is a concatenation of independent generations bridged by a flash. VERIFIED.**
   - `assemble.sh` L27–33 hard-cuts A (0–4 s), B (4–8.5 s) and C2 (8.5–11 s), then fades the CG in from warm white (`fade=in:…:color=$WARM`, L32) after an exponential blend to white (L31).
   - Each clip has its own camera: A is a low push; C2 was **prompted "locked-off camera that does not move"** (`T L11466`), against Shot 04's "The camera moves alongside the beam."
   - The CG camera begins with a 56.1°/s turn (114 % of frame width per second) at f273, 11.4 s. That is computed from `CAM_STRIP` (`cg2.py` L117–130) through `cams2.py`'s Hermite (script `hm_audit/cam_measure.py`). v1's own target was "75-85 %W/s 'floating pan' peak" (`ROUNDS.md` L84).
   - Frames: `EV/q3_v2_cuts_A-B_f94-97_B-C2_f202-205.jpg`, `EV/f05`.

2. **Set and sky continuity across generated clips. VERIFIED.**
   - The C2 sky measured 33/59/96 against the opening's 71/68/96 before regrading (`ROUNDS.md` L248).
   - AI CRITIC v2r01-B (`T L13233`, S04): "The hut is also a different design (no palm, different roof)". My frames f94 (A) and f202 (C2) show different roof profiles (`EV/q3`).
   - Character identity A→B depends on a text-only A (`T L10946`, refs=None) and a reference-conditioned B (`T L11170`, refs = `ref_children_group.jpg`, `ref_children_near.jpg`, `ref_doorway_light.jpg`).
   - HYPOTHESIS: wardrobe or identity drift between A and B. No measurement was found.

3. **v1 render-pass continuity bugs. VERIFIED, all fixed in the ledger.**
   - Frames 250–477 were rendered with the children absent (`renders/animatic_v1/build_report_250-477.json`: `"kids": "absent"`), yet "Ama is visible through the doorway at 246" (`ROUNDS.md` L115).
   - A "Lone H across the S07/S08 cut" (`ROUNDS.md` L161).
   - Mixed-round frames (480–547 and 600–671 predate the round-13 bloom change) were measured as joins (`QC_REPORT.md` L43).

4. **The v1 S04 camera leaves the subject. VERIFIED.** "the camera turns to an empty stretch of compound for about 0.4 s (284 to 292)" (`QC_REPORT.md` L136); `EV/f03`.

5. **The v2 hard cut into the lock-up. VERIFIED, since fixed.** AI CRITIC A noted a "Cut from EMAD straight to the logo" and the ledger confirmed "TRUE (hard cut at 23.6)" (`ROUNDS.md` L240). It was replaced by a continuous pull-back (L246, then L260).

6. **Not a cause** (checked, no evidence of a problem): the 1080p restarts mix frames from three launches (12:23, 13:09 and 14:28 local). I measured PSNR between consecutive finished frames:
   - At the join f285→286: 17.10 dB, against 16.92 and 17.49 dB on either side.
   - At the join f381→382: 20.30 dB, against 19.30 and 20.31 dB.
   - Neither join is an outlier.

### Q4. Why do material, atmosphere (light beam, haze) and character interactions look weak?

1. **v2: the light does not physically interact. VERIFIED.**
   - The haze and source cards have `visible_diffuse = False` (`look2.py` L329), so they illuminate nothing.
   - The "light streaming through the openings" is a compositor `SunBeams` pass on the Emit layer (`cg2.py` L383–384, L443–448) plus a glow card behind the reel (L355). It is 2D post, not volumetric scattering.
   - Dust motes were removed because "motes read as stars (space)" (`cg2.py` L527).

2. **v1: the beam is an Eevee volume tuned by hand. VERIFIED settings; HYPOTHESIS on the cause.**
   - Settings: `volumetric_tile_size "8"`, `volumetric_samples 48`, start 0.1 m, end 120 m (`fl_common.py` L138–141).
   - The beam is a 13 kW, 14° spot with a fog box whose density ramps to offset the 1/d² fall-off (`light.py` L32–36; `ROUNDS.md` L99).
   - Outcome: "still a soft volume, not the board's hard, frame-filling cone" (`QC_REPORT.md` L137). The QC itself says "The next round should build one light system, not tune energies" (L144).
   - HYPOTHESIS: coarse froxels (tile 8 at 960 px, 48 slices over 120 m) blur the beam edge.

3. **Materials. VERIFIED.**
   - v1 strip "cream-white plastic" and "matte khaki cardboard" (AI CRITIC `T L8960`, `L10264`).
   - v2 letter sides "crumpled foil" from flat shading, fixed by auto-smooth at 28° (`ROUNDS.md` L237, L245; `look2.py` L168–169).
   - Tone mapping (Filmic Medium High Contrast) turned white letters grey: measured median 204/198/186 against 252/251/252 (`QC_REPORT.md` L47). It also clips gold's blue channel when saturated in linear light (`ROUNDS.md` L252).

4. **Characters. VERIFIED.**
   - The v1 children were code-built proxies that "share one head and face, their skin reads waxy, and their poses are stiff" (`QC_REPORT.md` L134). They passed every physical check: foot slide 0.00 mm, overlap 0 (`QC_REPORT.md` L70–71).
   - The v2 Seedance children have generation artefacts: "at about 4.5 s the sphere passes in front of the youngest boy's face" (`T L11760`). A critic's "ghosted girl" claim was measured false (`ROUNDS.md` L234).
   - Character–light interaction in v2 is whatever the generator produced; nothing can be adjusted afterwards.

5. **The burn is a shader event, not a material event. VERIFIED.** The ember line is an emission band on a noise-wobbled SDF threshold (`cg2.py` L204–235). The reel's real mesh replaces the pack at `T_GOLD1` = 19.6 s (`cg2.py` L98; L414 `self.strip.pack.hide_render = tg >= T_GOLD1`; L423 `em["reel"].hide_render = tg < T_GOLD1`). That is a mesh swap masked by gold. Whether it is visible is untested (case f).

### Q5. Why does full rendering take so long?

See the render-time table in §4. In short:

1. **Weak, shared hardware. VERIFIED.**
   - i7-4770HQ (4 cores/8 threads), Iris Pro, 16 GB (`BRIEF.md` L10; `QC_REPORT.md` L149).
   - Two render processes run at once "while sharing the CPU with another project's render" (`ROUNDS.md` L216).
   - Cycles is forced to CPU (`look2.py` L29).

2. **Motion blur by full re-render. VERIFIED.**
   - Native motion blur is off (`look2.py` L26, L46; `cg2.py` L315 passes no `motion_blur`).
   - Each frame where the film moves faster than 3 units/s is rendered **3 times**, and 6 times during the pull-back "whip", at `max(8, samples//2)` samples, then averaged (`cg2.py` L591–615).
   - The new swing variant adds 3 sub-frames on the letter frames too (L596–597).
   - Log: three sub-renders of 48–94 s each per frame (`cg_1080_a.log`, e.g. "Time: 00:57.58", "Sample 8/8"). FRAME lines show 172.1–213.1 s per frame per process with `sub=3`, against a 61–116 s per-process interval on non-blur frames (from frame mtimes).
   - Every sub-render re-syncs the scene, denoises (OIDN; `look2.py` L33–35), writes a PNG (0.4–2.2 s "Saving") and reloads it.
   - HYPOTHESIS: native blur was avoided because the strip mesh is rebuilt with a changing face count every frame (`strip2.py` L447–448). No comment in the code states that reason.

3. **More samples on metal. VERIFIED.** `sc.cycles.samples ×1.5` after 18.2 s (`cg2.py` L556).

4. **Shader compiles (v1 Eevee). VERIFIED.** 270–577 s on the first frame of every fresh process, and about 420 s again when the children first appear (`QC_REPORT.md` L151; `ROUNDS.md` L103, L174–175). Every partial re-render pays this cost.

5. **Iteration volume. VERIFIED.**
   - v1 rendered most of its 672 frames in at least 4 passes. The build reports total about 32,100 s ≈ 8.9 h of frame time; see the table.
   - v2 1080p was restarted 3 times (12:23, 13:09 and 14:28 local; `ROUNDS.md` L216, L253, L263).

### Q6. Why does COOK sometimes report acceptable technical quality while the Director still finds the work artistically inadequate?

**Machine verdict against the Director's verdict, at the same moments:**

| When (UTC) | What the machine reported | The Director's next words |
|---|---|---|
| 18:23Z (`T L716`), ident 1 | "Faithful to your logo… The gold uses the same light-to-dark gradient as your artwork"; checks planned for alignment and true black | 18:42Z: "there is no wow factor to it" |
| 19:37Z (`T L1670`), ident_v2 | "At 1080p the 3D logo lands about 1 px from your artwork… (0.998 overlap)" | 19:47Z: "the whole scene looks artificial and unreal" |
| 20:36Z (`T L2698`), ident_v3 | Review-page "Checks": first and last frame max 0/255; morph IoU 0.981; final plate IoU 0.999 (`ident_v3/review/index.html`) | No direct reaction found; 20:40Z new directive |
| 09:03Z (`T L10563`), First Light v1 gate 1 | See note 1 below | 09:25Z: "they look cartoonish… the reel that came out of the projection is too short… i also need the letter to be 3D… with the wow factor" |
| 11:28–11:32Z, v2r01 critics | Mean of medians 6.84; S03 story 8.75 (from 5.75). Verdicts: "promising rough ident and not yet a Hollywood-standard one" (`T L13137`); "does not yet work as a Hollywood-grade ident" (`T L13233`) | 13:14Z: CEO name and order change; 13:37Z: "are the letters still 3D?"; 14:07Z: "i would like to see how that also looks" (swing-in letters) |

Note 1 (First Light v1 gate 1). The machine reported:
- "Measured" all pass: true black; hold Δ = 0; foot slide 0.00 mm; letter overlap 0; brand IoU 0.97 with 99.6–100 % of edges within 1 px; −16.0 LUFS; 14/14 cues (`QC_REPORT.md` §2).
- The assistant's summary: "It meets the story and timing, but it does not yet match the look".
- Critics r14: mean of medians 5.77, **0 of 48 cells at the bar** (computed from `ROUNDS.md` L181–190).

**Causes:**

1. **COOK's measured QC tests conformance, not appeal. VERIFIED.** Every v1 "Measured" item checks a constraint (`QC_REPORT.md` §2). The master prompt anticipated this: "Do not mark the work approved simply because technical checks pass" (§9). To its credit, COOK did **not** call v1 artistically acceptable: "Every dimension of every shot is below the bar" (`ROUNDS.md` L157); "No shot meets it on any dimension" (`QC_REPORT.md` L131). The gate was delivered below the bar by design ("Gate: stopped here for the director's first review", `ROUNDS.md` L195).

2. **The critic rubric cannot see three of the Director's four v1 complaints. VERIFIED.**
   - The rubric is story, composition, light, colour, materials and motion, per shot, against the board, from three stills (`critic_prompt.md` L3–13).
   - The Director's complaints were realism of the children, **strip length**, **3D-ness of the letters** and "wow".
   - The critics flagged the children ("mannequin-like kids", `T L8960`). They never said the strip was too short; they flagged a blank fifth frame and flatness. They never said the letters were not 3D; they flagged grey colour and "letter-by-letter pop… looks cheap", `T L10264`.
   - One critic recommended a 2D solution: "reveal the full wordmark from the center with a light-sweep wipe" (`T L8727`, S08).

3. **The v2 critic prompt primes and excuses. VERIFIED.** `critic_prompt_v2.md` L3 narrates the whole story to the critic ("the wound film burns through into a gold film reel…"), so "does the shot read" is pre-answered. L5: "Do not mark them down for softness, noise or aliasing". HYPOTHESIS: story scores on the CG shots are inflated by the narration.

4. **Critic scores are noisy. VERIFIED.** "the S07 sheet is identical in r13 and r14 (mean pixel difference 0.01), yet its median moved by up to 0.5" (`ROUNDS.md` L192).

5. **Critics optimise toward the AI-generated board's spectacle, which the brief bans. VERIFIED.**
   - Critics repeatedly asked for "orbiting light streaks" (`T L8727`), "spark particles" and "3 to 5 curved emissive ribbons" (`T L8960`).
   - The brief: "Avoid: Excessive particle explosions" (master prompt Shot 04). `README_FIRST.md` L8: the boards are "mood/composition only".
   - The ledger declined these as "slop-list risk" (`ROUNDS.md` L162). So the critic signal partly points the wrong way.
   - Critic r13-B (`T L8960`, S05) also recommended "transition to deep black-brown space with drifting gold dust". v2 built a dark void, and the next critic round then penalised it: "the black starfield… read as outer space" (`T L13233`).

6. **Brand and semantic order are not scored. VERIFIED.** Neither v2r01 critic objected that the name appears before the emblem joins it. They objected only to cropping and materials (`T L13137` S07; `T L13233` S07). The CEO did.

7. **Post-critic changes went unreviewed. VERIFIED.**
   - The CEO change was "Checked: low-res sequence 21.0-25.5 s (every 4th frame) and 1080p frames at 23.45 and 26.4" (`ROUNDS.md` L262). No critic round followed.
   - The Director asked within 7 minutes of the summary (`T L14210` → `T L14214`) whether the letters were still 3D. At 14:07Z he asked for a swing-in version (`T L14376`).
   - No critic ever raised letter depth as a problem.

### Q7. Which existing scripts, geometry, camera rigs, materials and animation systems are reusable?

See §8 (inventory table). The verdict, in short:

- **Most reusable, with low coupling:**
  - `V2/scene/cams2.py` (keyed Hermite camera)
  - `FL/tools/plot_motion.py`, `contact_sheet.py`, `critic_sheets.py`, `assemble_animatic.py`
  - `FL/audio/analyze_score.py`
  - `FL/scene/lanterns.py`
  - `V2/scene/look2.py` once its brand constants are split out
  - `FL/brand/inset_rings.py`, `check_3d_front.py`, `check_glyphs.py` (raster to 3D brand fidelity tooling) once their hard-coded paths are removed
- **Client brand property:** everything derived from `logo.jpeg` or `APPROVED_VISUAL_REFERENCE.png`.
- **Paid generation output, which must stay in the client project:** Kling and Seedance clips and stills, and frames extracted from them (`V2/scene/story_frames*`).
- **Not self-contained:** `ident/ident_scene.py` and `ident_v3/hero_scene.py` import a third-party skill kit from `~/.claude/skills/cinematic-ident/scripts` (L27–30 and L25–28 respectively).

---

## 3. Revision and score history

### Versions

| Version | Files | Built (local mtimes) | Concept | Director-facing deliveries | Internal iterations evidenced | Director's response |
|---|---|---|---|---|---|---|
| ident (light reveal) | `HM/ident/` (greybox, `.blend`, `ident_scene.py`); output `HM/v1_light_reveal/HomeMade_ident_v1_1080p.mp4` (12 s, 288 f) | 19:17–19:50 | light in the play button, pull-back, type fades in (`T L716`; `EV/f00`, `EV/e01`) | 1 (`T L716`) | greybox at 960 px, then the gold render at 1920 px | "no wow factor" (row 3) |
| ident_v2 "Movie Night" | `HM/ident_v2/` (`storyboard/index.html`, `animatic.mp4` 18.5 s, 480×270) | 20:28 (animatic) | paper-cut kid, projector, countdown; the world aligns into the logo (`T L1670`; `EV/f01`) | 1 (`T L1670`, artifact 427Djb2YLsJphzDkHhPkLK) | animatic only; a 1080p final was estimated at 4–5 h and never run | "artificial and unreal" (row 5) |
| ident_v3 | `HM/ident_v3/HomeMade_Ident_v3.mp4` (20 s, 480 f), ProRes, `gen/`, `renders/hero` (96 f), `renders/comp` (480 f) | 21:03–21:36 | Kling still → Seedance fly-in to a stone cottage → Seedance morph to gold → 3D letters flip up → artwork (`EV/f02`, `EV/e03`) | 1 (`T L2698`, artifact Na6CGUotSyuPo27V8H393i) | 2 morph takes (B1 used, B2 alternate) | no evidence found of a direct reaction; replaced 4 min later by the master prompt |
| First Light v1 | `FL/` (animatic 28 s, 672 f) | 21:47 (11-19) to 10:05 (11-20) | 8-shot board, all code-built, Eevee proxy | 2 (progress `T L5429`; gate 1 `T L10563`, artifact MhW9CNvqsa94uZnzYivpZt) | COOK rounds 00–14 (9 ledger entries); 2 critic rounds × 2 critics; 2 full animatic cuts (`previous_round12/`, final r13) | row 8 (cartoonish / too short / letters 3D / wow) |
| First Light v2 | `V2/` | 10:36 onward (in progress) | Seedance live action 0–11 s, then Cycles CG 11–28 s | 4 (Seedance clips `T L11760`; motion preview `T L13898`; CEO-change stills `T L14210`; 3D answer `T L14371`); no 1080p review cut yet | 1 COOK round + critics (v2r01); CEO change; 1080p launched 3× | rows 9–13 |

### COOK ledger rounds (First Light, `FL/cook/ROUNDS.md`)

| Round | Local time | Focus (ledger wording) | Line |
|---|---|---|---|
| 00 | 21:47–21:58 | audit and brand gate | L30 |
| 01 | 21:58–23:00 | 3D brand, light, strip, emblem, cameras (placeholder world) | L44 |
| 02–03 | 23:00–23:15 | "the beam and the strip read as light" | L62 |
| 04 | 23:15–23:55 | camera motion measured | L71 |
| 05–06 | 01:30–02:40 | the real world in the film | L89 |
| 07–10 | 02:40–03:50 | children, score, S03/S04 camera | L106 |
| 11–12 | 03:50–04:50 | S04–S05 against the board | L125 |
| 13 | 05:40–10:05 | first critic round; light made the hero; S08 resolves onto the artwork | L141 |
| 14 | (with 13) | second critic round, then gate stop | L179–196 |
| v2 r1 | 11-20 | photoreal + Cycles, first motion preview, critics | L200–254 |
| CEO change | 11-20 | ENTERTAINMENT; name after the logo | L256–263 |

### Critic scores (median of 2 critics; dimensions: story, composition, light, colour, materials, motion; bar from `BRIEF.md` L5 = 9 / 8.5 / 8 / 8 / 7 / 8.5)

Computed from `ROUNDS.md` L146–155, L181–190 and L221–230.

| Round | Mean of 48 medians | Story | Comp | Light | Colour | Mat | Motion | Cells ≥ bar |
|---|---|---|---|---|---|---|---|---|
| v1 r13 | 5.25 | 6.03 | 5.16 | 4.75 | 5.53 | 4.91 | 5.12 | 0/48 |
| v1 r14 | 5.77 | 6.44 | 5.78 | 5.25 | 6.09 | 5.38 | 5.66 | 0/48 |
| v2 r01 | 6.84 | 7.16 | 7.03 | 6.62 | 6.88 | 6.66 | 6.72 | 5/48 |

**Shot-level medians:**

| Round | S03 (the awakening) | S06 (transformation) | S08 (signature) |
|---|---|---|---|
| v1 r13 | 5.5, 4.5, 5, 5.75, 3.5, 4 | 6, 6, 4.75, 4.75, 4.75, 6 | 7.5, 6.75, 5.75, 6.25, 6, 5.5 |
| v1 r14 | 5.75, 4.5, 5, 6, 4.25, 4.5 | 6, 6.25, 4.75, 5.25, 5, 5.75 | 7.75, 7.25, 6, 6.75, 6.5, 6.5 |
| v2 r01 | 8.75, 8, 7.5, 8.25, 7.75, 7.25 | 5.5, 7, 6, 6, 5, 6.25 | 7.5, 8, 6.5, 6.25, 6.25, 6.75 |

**Caveats:**
- The v2 critics used a different prompt (`critic_prompt_v2.md`: Hollywood framing, story narrated, leniency on the CG). The rows are not strictly comparable.
- The measured noise floor is ±0.5 (`ROUNDS.md` L192).
- Weakest shot by round: r13 S04/S03, r14 S03/S04, v2r01 S06 for both critics.

---

## 4. Render-time table

| Job | Engine / device | Resolution | Samples | Motion blur | Frames | Per-frame time | Total | Source |
|---|---|---|---|---|---|---|---|---|
| ident: greybox test | Eevee (cinematic-ident kit) | 960 | 16 | on (`ident_scene.py` L136) | 288 | no evidence found | no evidence found | `ident_scene.py` L41–44, L73 |
| ident: gold 1080p | Eevee | 1920 | 64 | on | 288 | "about 5 s each" | "roughly 25 minutes" | `T L716` (assistant statement); mp4 mtime 18:50Z |
| ident_v2: animatic | Eevee | 640 (render) / 480×270 (mp4) | 12 (preview) | off in preview (`story_scene.py` L80) | 336 rendered + 2D comp to 444 | "about 5 s per frame" | "roughly half an hour" | `T L1447`; `story_scene.py` L70 |
| ident_v2: final (never run) | Eevee | 1920 | 24 | on | 444 | "a busy frame took just under 2 minutes" | est. 4–5 h | `T L1670` |
| ident_v3: hero letters | Eevee | 1920 | 32 | on (`hero_scene.py` L117) | 96 | no evidence found | no evidence found | `hero_scene.py` L3, L55 |
| ident_v3: Seedance clips | remote generation | 1080p | — | — | 8 s + 5 s + 5 s | — | ≤ about 3 min per job (A queued 19:54:34Z, downloaded 19:57:44Z; B2 queued 20:00:14Z, succeeded by 20:02:27Z) | `T L2037`, `L2092`, `L2269`, `L2285` |
| FL v1: frames 0–249 | Eevee 3.6, Iris Pro | 960×540 | 16 TAA | off | 250 | 24.16 s (build 436 s) | 6,040 s ≈ 1.7 h | `renders/animatic_v1/build_report_0-249.json` |
| FL v1: frames 240–479 | Eevee | 960×540 | 16 | off | 240 | 24.51 s (build 428 s) | 5,882 s ≈ 1.6 h | `build_report_240-479.json` |
| FL v1: frames 250–477 (no kids) | Eevee | 960×540 | 16 | off | 228 | 21.63 s | 4,932 s ≈ 1.4 h | `build_report_250-477.json` |
| FL v1: frames 478–671 | Eevee | 960×540 | 16 | off | 194 | "23-26 s per frame" | ≈ 1.3 h (my computation at 24.5 s) | `ROUNDS.md` L94 |
| FL v1: r13 (0–479 + 548–599) | Eevee | 960×540 | 16 | off | 532 | 19.78 s mean; 16.5 s steady; compiles 421 s (f0) and 360 s (f72) | "about 3 h wall (06:51 to 09:52)" | `build_report_r13_*.json`; `ROUNDS.md` L175; `QC_REPORT.md` L150 |
| FL v1: still rounds | Eevee | 640 | 8 | off | 11–14 per round | 35.0 s (r05), 44.3 s (r12); first frame 415–476 s | — | `cook/stills/r05_world`, `r12_s04s05` build reports; `ROUNDS.md` L138, L174 |
| FL v1: children proof pass | Eevee | 640 | 8 | off | — | — | 1,221 s | `T L6528` (background-task notification) |
| **FL v1 subtotal** (logged animatic passes) | | | | | ≈ 1,444 | | ≈ 32,100 s frame time + 1,279 s builds ≈ **9.3 h** | sum of the rows above |
| FL v1: projected 1080p / 64 (not run) | Eevee | 1920×1080 | 64 | — | 672 | ~6 min | ~67 h | `QC_REPORT.md` L156 |
| V2 motion preview | Cycles CPU, 2 processes | 640 (upscaled) | 12 | — | 408 | 15–21 s per frame per process | ≈ 1 h wall (my estimate) | `ROUNDS.md` L208 |
| V2 1080p f264–285 (launch 12:23) | Cycles CPU, 2 processes, shared CPU | 1920×1080 | 16 | sub-frame where fast | 22 | 166 s mean per-process interval (128–215) | 28 min | frame mtimes (12:40:24–13:08:17) |
| V2 1080p f286–367 (launch 13:09) | as above | 1920×1080 | 16 | none (slow strip) | 82 | 90 s (f286–330), 75 s (f331–367) per process | ≈ 56 min | frame mtimes |
| V2 1080p f368–381 | as above | 1920×1080 | 8 per sub-frame × 3 | 3 sub-frames | 14 | 188 s per process (146–263) | ≈ 21 min | frame mtimes |
| V2 1080p f382–387 (launch 14:28) | as above | 1920×1080 | 8 per sub-frame × 3 | 3 sub-frames; sub-render 48–94 s | 6 | 172.1, 172.1, 174.8, 175.6, 213.1, 212.0 s | — | `cg_1080_a.log`, `cg_1080_b.log` FRAME lines |
| **V2 1080p overall** | | | | | 408 (124 done at 14:41 local) | 51.4 s/frame wall across f286–387 | estimates: "13 h" (`ROUNDS.md` L216), "about 9 hours" (`T L13898`), "~12 h" (memory) | see note below |

Note on the v2 total: the remaining 284 frames include f388–432 (3 sub-frames each), about 21 whip frames at 6 sub-frames (`cg2.py` L592–595) and 24 spp after 18.2 s (`cg2.py` L556). HYPOTHESIS: about 5–7 h more at current throughput, which I did not measure.

---

## 5. Spend record (from logs and transcript only; no tools were called)

| Date (UTC) | Service | Job / task id | Output | Size | Cost as logged | Verdict | Source |
|---|---|---|---|---|---|---|---|
| 11-19 19:50:46 | Kling (`image_to_image`, model `gemini-3-pro-image`, 2k) | generation `AcJhwfRN…bgakTZ8wJpnyXLvmfzbuGFuZ` | `ident_v3/gen/key_cottage.png` (`dl_k/`), `key_cottage_1080.png` | still | **20.0 credits** (account 23.0 → ~3) | used | `T L1742` (23.0 available), `T L1902` (`creditsConsumed: 20.0`), `T L1907` |
| 11-19 19:54 | Seedance 2.5 | cgt-20261120035433-8vycy | `ident_v3/gen/A_flyin.mp4` | 8 s 1080p | 390,825 tokens | used | `T L10630` (task list) |
| 11-19 20:00 | Seedance 2.5 | cgt-20261120040007-un2c6 | `ident_v3/gen/B1_gold.mp4` | 5 s 1080p | 245,025 tokens | used | `T L10630` |
| 11-19 20:00 | Seedance 2.5 | cgt-20261120040012-6xx92 | `ident_v3/gen/B2_molten.mp4` | 5 s 1080p | 245,025 tokens | alternate take, unused | `T L2285`, `T L10630`, `T L2698` |
| 11-20 09:33–09:54 | Seedance 2.5 | 9 jobs (A, B, C, C2, s1–s5) | `V2/seedance/*` | see the log | 1,710,950 tokens | C rejected (293,625) | `V2/seedance/SPEND_LOG.md` L7–17 (sum re-checked) |
| 11-19 21:47 to 11-20 10:05 | — | First Light v1 | — | — | **0 credits** | — | `QC_REPORT.md` L153 |

**Totals:**
- Seedance: 880,875 tokens (ident_v3) + 1,710,950 (v2) = **2,591,825 tokens**. Of that, 538,650 tokens (20.8 %) went to rejected or unused takes (C and B2).
- Kling: **20.0 credits**.
- Money: no evidence found. No price or currency appears in the logs.

**Authorisation trail (VERIFIED):**
- The Director asked for paid generation at 19:47Z ("use the kling or seedance mcp") and at 19:49Z ("i have a lot of credit on seedance too").
- The V3 pack then said "No Kling/Seedance spending … authorized" (`README_FIRST.md` L13), and the master prompt said "Do not spend paid credits without explicit Director approval" (§8). v1 spent 0.
- The Director re-authorised at 09:25Z ("use the seedance mcp to generate realistic characters").

---

## 6. Case study (e): the HOME MADE letter assembly

Every version, in order: ident → ident_v3 → First Light v1 → v2 preview (macro) → v2 post-CEO. The ident_v2 ending sets the name over a dissolve to the flat artwork (`ident_v2/comp.py` docstring; `EV/f01` f336–390).

### Observed evidence (frames and code I looked at)

| Version | Frames (`EV`) | What happens on screen | Code |
|---|---|---|---|
| ident (light reveal) | `e01_v1_light_reveal_letters_5.0-6.75s.jpg` (f120–162) | The whole name fades up from black as flat type, front-on; no letter motion | "The type isn't retyped: it's the actual pixels from your logo" (`T L716`) |
| ident_v3 | `e03_identv3_letters_flip_13.25-14.4s.jpg` (f318–339) | Letters flip up one at a time left to right; they look like thin white text, small in frame | `hero_scene.py` L9 "each letter flips up from flat into place, 0.09 s apart, settling with a small overshoot"; L241–249 rotation 90+92·(1−back_out(s, 1.1)); `EXTRUDE, BEVEL = 0.05, 0.022`; 50 mm front camera |
| First Light v1 | `e04_fl1_letters_f552-580.jpg` | H appears alone at f556, then HOM, HOME, HOME M…; letters are silver-grey and front-on; the arrival reads as a left-to-right fade-on, and depth is not perceptible at 960 px | `emblem_anim.py` L26 `"home": (553, 3.0, 26)`; L162 depth 2.4·(1−back_out(u, 0.6)), rise 0.20; L163 tilt −26°→0; L167 opacity reaches 1 at u = 0.35; alpha-hashed (`brand3d.py` L94); "The camera transform is identical on every frame from 566 to 671" (`QC_REPORT.md` L62) |
| v1 resolve | `FL/review/contact_sheet_8_shots.jpg` (f592, f631) | From 600–620 the 3D lock-up dissolves to the approved raster | `QC_REPORT.md` L48; `tools/plate_resolve.py` |
| v2 preview (macro) | `e05_v2preview_macro_letters_21.25-23.9s.jpg` | Thick letters with gold sides seen at grazing angles: "HOME", "OME MA", "EMAD"; then the front-on lock-up at 23.5 s. The only version where depth is unmistakable, and the name appears before the lock-up | `REFERENCE_STUDY.md` L15 "Macro first, readable last" and L35; `cg2.py` L131–143 (`CAM_MACRO_*`, now unused) |
| v2 post-CEO | `e06_v2_post_CEO_name_after_logo_sheet_21-25.5s.jpg`, `e08_v2_lockup_frontal_26.4s.jpg`, `e07_v2_lockup_3D_angled_check.jpg` | Emblem alone; then HOME MADE fades on left to right with an orange glow; ENTERTAINMENT ignites centre-out. Front-on, depth shows only as gold rims. The angled check proves the geometry is 3D, but that view is not in the film | `cg2.py` L109–110 (`T_NAME0 23.0`, stagger 0.11, duration 0.8); "rise" branch L486–491: location += (0, 0.8·(1−e), −0.18·(1−e)) with `expo_out`, **no rotation**, colour drives the reveal (L491); camera lands front-on by 22.9 s (L109, L532–550) |
| v2 "swing" variant (in test, not delivered) | none (test render in progress at 15:12 local; I did not read its output) | Director-requested (row 13) | `cg2.py` L111–114 (`SWING_DUR, SWING_DEG = 1.1, 88.0`), L474–484: each letter turns from 88° about its vertical axis with ease 1−(1−u)², moves 0.4 units in depth and is fully opaque after 8 % of the move ("a solid object from the start; real light does the work"); 3 sub-frames on letter frames (L596–597) |

**Measured or verified facts:**
- v2 letter depth is 26 px on 90 px letters (`T L14371`).
- ident_v3 depth is 7.2 px from code.
- The v1 lock-up front-on silhouette matches: HOME MADE IoU 0.974, 100 % of edges within 1 px (`QC_REPORT.md` L46).
- The v1 letters before the resolve measured median 204/198/186 against the artwork's 252/251/252 (`QC_REPORT.md` L47).

### Creative criticism

- **DIRECTOR**, 11-19 19:47:03Z (`T L1674`): "animate the letter in home made productions. create 3D cinematic assets and use it in the animation."
- **DIRECTOR**, master prompt (`T L2702`): "These must be true dimensional 3D letters." · "Animate the characters with controlled staggered depth motion." · "Avoid random rotations, rubbery bouncing and collisions." · "Make the 3D lettering arrive with exceptional elegance and precision."
- **DIRECTOR**, 11-20 09:25:05Z (`T L10568`), after seeing v1: "i also need the letter to be 3D. take your time to create and model all the letters in the homemade into cinematic 3D."
- **DIRECTOR (relaying the CEO)**, 13:14:26Z (`T L13909`): "if the name can come right after after the logo reveals than it showing up before it joins with the logo."
- **DIRECTOR**, 13:37:37Z (`T L14214`): "are the letters still 3D?"
- **AI CRITIC** r13-A (`T L8727`, S08): "The reveal is a letter-by-letter fade with the first letter appearing alone, off-position, at the lower left… a stray H… looks like a glitch. Fix: reveal the full wordmark from the center with a light-sweep wipe".
- **DIRECTOR**, 14:07:13Z (`T L14376`), replying to the offer of a swing-in arrival: "i would like to see how that also looks. if u can create a version to show this too so i can see it"
- **AI CRITIC** r13-B (`T L8960`, S08): ""HOME MADE" renders grey-silver and "PRODUCTIONS" is dim" · "a letter-by-letter dither dissolve leaves noisy half-letters, and a lone grey "H" hangs alone across the S07/S08 cut".
- **AI CRITIC** r14-B (`T L10264`, S08): "the letter-by-letter pop ("HOME M") looks cheap. Make it pure white from the first frame and reveal it with a soft mask wipe or a tracking fade."
- **AI CRITIC** v2r01-A (`T L13137`, S07): "the letters are cropped by the frame and shown at extreme angles, so HOME MADE can't be read… chopped to "HOME" then "EMAD"".
- **AI CRITIC** v2r01-B (`T L13233`, S07): "they read as matte grey plaster with hard 90° edges… the gold extrusions have stretched horizontal streak bands and a crumpled-foil texture".

### Likely technical causes

1. **VERIFIED: the front-on lock-up hides the extrusion, and the letter motion adds no parallax.**
   - The motion is pure translation toward a front-on 85 mm camera, with no rotation ("rise" branch, `cg2.py` L486–491) and a camera that has already landed (L109).
   - The Director's question (`T L14214`) and the assistant's reply (`T L14371`, "In the film itself you see less of that depth. The camera now ends straight-on") confirm the perceptual result.
   - The Director's 14:07Z request to "see how that also looks" (`T L14376`) is about this cause. The session's answer adds an 88° per-letter turn (`cg2.py` L474–484), but only as an option; the live 1080p render uses "rise".
   - v1 had the same issue: a locked camera from 566 (`QC_REPORT.md` L62), −26° tilt only, opacity complete at 35 % of the move. The Director's 09:25Z "i also need the letter to be 3D" came although the v1 letters were bevelled solids (`brand3d.py` docstring).
2. **VERIFIED: a structural conflict between brief constraints.** The ending must "resolve into the approved flat logo" (master prompt §2), the name must come after the emblem (CEO), and the letters must read as "true dimensional 3D". The one v2 solution that showed depth (macro glides first) broke the brand order. The reference grammar adopted from After Effects templates ("Macro first, readable last", `REFERENCE_STUDY.md` L15, L35) is what caused it.
3. **VERIFIED: tone mapping made the white letters grey.** Filmic Medium High Contrast (`fl_common.py` L147–148; `look2.py` L48–49): 204/198/186 against 252/251/252 (`QC_REPORT.md` L47). In v2 the faces are self-lit to 1.5 to compensate (`ROUNDS.md` L247; `cg2.py` L529).
4. **VERIFIED: the reveal is dominated by opacity or colour, not motion.** v1 is alpha-hashed opacity 0→1 over the first 35 % of the move (`emblem_anim.py` L167; `brand3d.py` L94). v2 drives the face reveal through `ob.color` into a transparency mix (`cg2.py` L491; `add_reveal` L56–90). A fade reads as a 2D type-on.
5. **VERIFIED: ident_v3's letters were thin** (about 8 % of cap height, from `hero_scene.py` constants), with a `back_out(s, 1.1)` overshoot that the later brief bans ("rubbery bouncing").
6. **VERIFIED: the macro shading artefacts.** Flat-shaded curved sides mirrored the softboxes facet by facet, and the OIDN denoiser left blotches at 24 spp (`ROUNDS.md` L237). Fixed by auto-smooth at 28° (`look2.py` L168–169).
7. **HYPOTHESIS: the 0.11 s stagger with a left-to-right gold-edge flash (`cg2.py` L110, L490–491) reads as a "type-on" motion-graphics convention rather than physical arrival.**

### Proposed tests

| # | Hypothesis | Test | Pass criterion |
|---|---|---|---|
| e-T1 | Front-on translation hides depth | Render f552–600 (v2 timing) with a material-ID pass (face / bevel / side) at three arrival variants: (a) current; (b) a 12° yaw-in that resolves to 0° by landing; (c) the camera still 8° off-axis during arrival, landing at 25.1 s. For each frame, measure **side+bevel pixels ÷ letter pixels** | ≥ 15 % during the first half of each letter's 0.8 s arrival for (b)/(c); report (a)'s value. Show the three to the Director blind; record which reads as "3D" |
| e-T2 | Opacity- or colour-led reveal reads as 2D | Variant with full opacity from the first frame, depth travel only (0.8 units) plus a 6° tilt resolve | Director or blind panel answers "were the letters 3D?" yes ≥ 4/5 viewers |
| e-T3 | Brand order versus depth | Variant: emblem lands first (CEO order), then the camera does a short 1.2 s three-quarter glide **across the already-arrived** HOME MADE before settling front-on; keep the hold ≥ 2.2 s | CEO order preserved (name never on screen before the emblem completes: frame-check that no letter pixel exists before T_PULL end); side pixels ≥ 15 % for ≥ 0.8 s |
| e-T4 | Tone mapping greys the white | At the 26.4 s lock-up, measure HOME MADE face median (face-only mask, excluding bevels) under Filmic MHC against Standard | Median ≥ 240/240/240 without the self-lit hack, or document the hack's value |
| e-T5 | ident_v3 depth too thin | Measure side-pixel share in `ident_v3/renders/hero` f20–40 | Expect < 5 %; confirms the thin-extrusion cause |
| e-T6 | The session's new swing variant (`cg2.py` L474–484) shows depth but may cost legibility. It is close to e-T1(b), but starts at 88°, so each letter begins almost edge-on (HYPOTHESIS) | On the swing test frames: (i) the e-T1 side-pixel share; (ii) the face-pixel share against the settled letter, per frame; (iii) the frame at which all eight letters (*[corrected]*: HOME MADE has 8) are ≥ 80 % of their settled face area | Side share ≥ 15 % early in the move; whole word legible (iii) by 24.3 s at the latest, leaving ≥ 2 s of still hold before 26.4 s; Director picks rise or swing |

---

## 7. Case study (f): the projector-light transition (light/beam → filmstrip → reel)

Versions found:
1. ident_v2 "Movie Night": projector beam onto a sheet, then a viewpoint alignment into the logo.
2. ident_v3: a projector-lit round window, then a Seedance morph to gold (no beam, no strip).
3. First Light v1: an Eevee beam, then a 5-frame light strip, then a coil, then the reel.
4. First Light v2: a Seedance doorway light, a white-out, the CG strip, the pack burn and the reel.
5. The board reference: `EV/f11_board_R04_R05_R06_R10_transformation.jpg` (R10: "Light beam emerges → Film frames materialize → Reel takes form → Roof arc draws → Complete emblem").

### Observed evidence

| Version | Frames (`EV`) | What I saw | Code / measurements |
|---|---|---|---|
| ident_v2 | `f01_identv2_animatic_overview_0.5-16.25s.jpg` | Silhouette paper-cut world; projector on a scaffold throws a cone onto a sheet with a countdown (f174, f228); at f282 the world's shapes align into the emblem, then it cuts to black and the logo | `ident_v2/story_scene.py` docstring ("paper-theatre world"); `T L1670` ("The house's gold roof (45 m away), the crescent moon (70 m away) and the spinning reel (1.6 m away) slide together into your logo") |
| ident_v3 | `f02_identv3_cottage_to_gold_9.5-12.5s.jpg` | The cottage's round window glows amber; roof edges, window and moon turn gold while the world goes black (f228–291). No beam or strip; a material morph by the generator | Seedance first/last-frame job (`T L2256` prompt: "locked-off camera that never moves… the round glowing window becomes a solid gold film reel"); "Morph's last frame vs the 3D emblem IoU 0.981" (`ident_v3/review/index.html`) |
| First Light v1, beam | `f03_fl1_beam_hinge_S04_f246-302.jpg` | f246–270: a soft amber shaft leaves the doorway; f278–286: the camera is on the tree and compound, the beam is a faint haze, no subject; f294: thin rails appear at left; f302: a flat ribbon with empty frames | `light.py` L26–36 (beam 13 kW, 14°, fog 0.05/m, ramp ×4); `QC_REPORT.md` L136–137 |
| First Light v1, strip → reel | `f04_fl1_strip_to_reel_S05-S06_f312-480.jpg`, `f04b_fl1_strip_into_coil_8consec_f366-373.jpg`, `FL/proofs/transform/light_to_reel_6_states.jpg` | A flat strip of 5 frames (4 pictures + 1 blank) slides parallel to the lens over the dusk plate (f312–360). f366–373: seen edge-on, then whips into an arc, with large shape changes between consecutive frames and no motion blur. f384–408: a coil of frames; f432: frames flatten to circles in a glowing disc; f456: cream disc with holes; f480: metal reel. The six-state proof shows it is one object throughout (no swap) | `strip.py` L1–8 docstring, L32–33 (`SLOT_IMAGES` = None + 4 stories), L36–44 timing (`T_FORM` 290 … `T_CIRCLES_OUT` 456); `ROUNDS.md` L19 (no motion blur) |
| First Light v2, white-out | `f05_v2_whiteout_join_9.5-11.5s.jpg` | f228–240: the doorway glows, with a bright vertical light wedge above the roof at left; f246–258: the bloom grows to fill the frame; f264: a washed cream frame with a strip ghosting in; f270: a filmstrip close-up (story frames) | `assemble.sh` L25 (warm-white colour source), L31 (exponential blend to white), L32 (CG `fade=in` from warm white); C2 prompt "locked-off camera… the light blooms in the lens until warm gold-white light fills the whole frame" (`T L11466`). **Measured mean luma** (preview, 480 px): f228 84 → f246 113 → f258 179 → **f261 224/255** → f270 139 → f282 60 |
| First Light v2, strip | `f06_v2_strip_run_11.5-18.5s_1s.jpg` (preview), `f09_v2_1080p_final_strip_f276-387.jpg` (finished 1080p, after the r1 fixes) | Preview: a large legible strip at 11.5 s, then a thin ribbon across a black void with a large soft orb and star-like specks (12.5–15.5 s). 1080p: a warmer haze and a small hot source, the strip closer and readable at f300–360, then racing toward the pack (f372–387). Both are on an empty dark stage | `strip2.py` L52–69: `V_FAST` 34.94 units/s, ×97 the slow speed; computed **5.11 picture cells per frame at f403**, > 2 cells per frame for 1.30 s, 97.3 % of the film fed in 4.2 s |
| First Light v2, peak speed | `f07_v2_strip_peak_speed_8consec_f399-406.jpg` | 8 consecutive frames: the strip is a thin unreadable thread at the top right; the pack is a dark disc; almost no readable change frame to frame (preview) | — |
| First Light v2, sub-frame blur | `f10_v2_1080p_f387_crop_subframe_blur.jpg` (native-resolution crop) | The story pictures show as stacked, ghosted multiple exposures with vertical striations, not a smooth blur | `cg2.py` L591–615 (3 sub-renders averaged from 8-bit PNG: `look2.py` L52) |
| First Light v2, pack → reel | `f08_v2_burn_to_reel_18.0-19.3s.jpg` | f432–440: a flat dark disc with a gold hub ("eclipse"); f440–448: a pale glowing burn line climbs from the bottom; f452–460: a bright cream reel silhouette with radiating wedges | `cg2.py` L151–272 (`pack_burn_material`: SDF burn on the pack face, ember line from L204, gold spreading from the centre); L97–98 timeline; L414 and L423: the pack is hidden and the reel mesh shown at `T_GOLD1` = 19.6 s (≈ f470) |

### Creative criticism

- **DIRECTOR**, 19:47:03Z (`T L1674`): "let the hut be real but later turn into the hut in the logo. let the transition be so real and seamless."
- **DIRECTOR**, master prompt (`T L2702`), Shot 04–06: "The camera moves alongside the beam." · "Avoid: … Random flashes. Abrupt environment replacement. Unmotivated camera cuts." · "It should resemble light becoming a cinematic medium, not a physical strip being thrown through space." · "Do not simply replace the filmstrip with a completed reel using a sudden mesh swap." · "The viewer must understand how the movement of the light becomes the reel." · §6: "Avoid white-out, excessive bloom or overexposure."
- **DIRECTOR**, 09:25:05Z (`T L10568`): "the reel that came out of the projection is too short. i need you to make the filmstrip longer and more cinemative. let it roll till it finally transforms into the film reel."
- **AI CRITIC** r13-A (`T L8727`, S04): "The cut inside the shot to a tree landscape with a floating film strip (frame 306) loses the connection; the shot reads as three different things."
- **AI CRITIC** r13-B (`T L8960`, S04): "Story hinge happens off-screen: at f280 the camera pans to an empty landscape with a tree trunk in the centre, and at f306 the film strip is simply there."
- **AI CRITIC** r13-B (`T L8960`, S05): "the strip lies flat and parallel to the lens, small, in the middle of the frame."
- **AI CRITIC** r13-B (`T L8960`, S06): "The disc at f440 is blown-out cream-white with no detail, so it reads as plaster or paper, not fire-gold."
- **AI CRITIC** v2r01-A (`T L13137`, S04): "The 10.6s frame is a flat cream wash with a washed-out ghost of the scene, so the white-out looks muddy and low-contrast".
- **AI CRITIC** v2r01-A (`T L13137`, S05): "It is unclear how the strip is "rolling until it transforms into the reel": the strip is just drifting, with no reel winding visible until S06."
- **AI CRITIC** v2r01-B (`T L13233`, S04): "a bright light wedge rises from the roof with a hard, perfectly vertical right edge, like a matte line splitting the sky into two exposures."
- **AI CRITIC** v2r01-B (`T L13233`, S06): "the shape reads as a glowing alien glyph with wavy tentacles inside a grey disc, and there is no fire or ember."
- **AI CRITIC**, both v2r01 critics (`ROUNDS.md` L232): weakest shot S06, "the hinge reads as an eclipse turning into a glowing glyph, cream not gold".

### Likely technical causes

1. **VERIFIED: the hinge is never on screen as one continuous event.**
   - v1: the camera turns away (f278–292).
   - v2: the beam and the strip live in different media (Seedance live action against Cycles CG), joined by a white-out (`assemble.sh` L31–32; peak luma 224/255 at f261).
   - The white-out was a deliberate choice taken from template grammar ("White-out flash (hidden join)", `REFERENCE_STUDY.md` L24, L32, L39). It contradicts the master prompt §6 and directive L13 ("avoid solid neon cone and white-out").
2. **VERIFIED: the generated beam has no direction or travel.** C2 was prompted locked-off (`T L11466`). The result reads as a vertical wedge and a bloom (my frames f228–258; AI CRITIC `T L13233`). The first attempt C became smoke and was rejected (`SPEND_LOG.md` L9).
3. **VERIFIED: v1's strip was 5 frames long.** `strip.py` L32–33: four story pictures plus one blank, on the reel's five opening angles. That is the "too short" reel the Director rejected, a by-product of the brief compromise logged in `ROUNDS.md` L16.
4. **VERIFIED: v2's "longer" strip is mostly spent at illegible speed.** Peak 5.11 cells per frame; 97.3 % of the 42.5-unit film fed in 4.2 s (`strip2.py` timing). HYPOTHESIS: the viewer still perceives a short, whippy strip.
5. **VERIFIED: the pack and reel have no physical identity before the burn.** The pack is a 160-vertex flat-capped cylinder (`strip2.py` L370–375) with no flange, spokes or visible wound edge. The "transformation" is a planar SDF threshold on its cap (`cg2.py` L151–272) followed by a swap to the reel mesh at 19.6 s (L414, L423). That swap is technically the "mesh swap" the brief forbids, hidden behind gold. HYPOTHESIS: invisible in practice; untested at 1080p (frames not yet rendered).
6. **VERIFIED: atmosphere and light are 2D cards and post effects in v2** (`look2.py` L285–331; `cg2.py` L335–355, L383–384, L443–448). The "light becoming film" therefore cannot cast light on the film or haze. The dust removal (L527) left an empty stage.
7. **VERIFIED: v1 had no motion blur** (`ROUNDS.md` L19). The strip racing into the coil jumps between frames (`EV/f04b` f369→f372).
8. **VERIFIED: v2's motion blur is a 3-sample accumulation of display-referred 8-bit frames** (`cg2.py` L599–615; `look2.py` L52). At ≥ 1.7 cells per frame the samples are about 0.3 cells apart, which produces visible ghost copies (`EV/f10`). Averaging after Filmic is not energy-correct. HYPOTHESIS: highlights in motion dim.
9. **HYPOTHESIS: the coarse v1 Eevee volumetrics** (tile 8, 48 samples to 120 m; `fl_common.py` L138–141) contributed to the "soft smudge" beam (AI CRITIC: "faint thin horizontal smudge", `T L8727`).
10. **VERIFIED: the brief itself conflicts on the strip** (`SHOT_PLAN.csv` L6 and treatment L11 against master prompt Shot 05 and the Director's row 8).

### Proposed tests

| # | Hypothesis | Test | Pass / fail criterion |
|---|---|---|---|
| f-T1 | The white-out hides the hinge and violates the brief | Measure per-frame mean luma and the share of pixels > 240 over the join in the 1080p review cut (when assembled) | Brief-compliant if no frame has > 60 % of pixels above 240; record the current peak (preview: mean 224 at f261) |
| f-T2 | The strip is illegible during most of its length | For every CG frame 264–442 compute (a) picture-cell speed in cells per frame (from `strip2.speed` + PITCH) and (b) the screen width of the largest story picture (project the cell corners through the camera) | Count frames with a picture ≥ 8 % of frame width **and** < 0.5 cells per frame; target ≥ 3 s total (the Director asked for a "longer" readable strip) |
| f-T3 | Sub-frame accumulation causes ghosting | On f400–405 (1080p, when rendered) compare the 3-sample result against a 16-sample accumulation of the same frame (crop) | Ghosting confirmed if the edge-profile autocorrelation shows discrete peaks at 1/3 spacing in the 3-sample version and not at 16 |
| f-T4 | The pack-to-reel swap at T_GOLD1 pops | Frame difference (PSNR) for f469→470, f470→471, f471→472 at 1080p | Pass if the f470→471 PSNR is within ±1 dB of its neighbours (method as for the restart joins in Q3) |
| f-T5 | The pack does not read as a film reel | Show f432 (1080p) to 5 naive viewers: "what is this object?" | ≥ 4/5 say "film reel" or "reel of film" |
| f-T6 | v1 Eevee volumetric resolution blurs the beam | Re-render v1 f262 at tile 2, 128 samples, end 40 m (no other change) and measure beam-edge 10–90 % rise distance across a scanline | Hypothesis supported if the rise distance drops ≥ 40 % |
| f-T7 | Generated beam direction | Before spending: test C2-style prompts on a still frame, or require a camera-move instruction; log each take | The beam visibly travels from the door toward or along the camera; the critic's "rises vertically" absent |
| f-T8 | A continuous medium hinge works better than a flash | Previs (no spend): in CG, bring the hut doorway into the CG scene (a matched plate or a projection of the C2 last frame) and let the beam condense into sprockets within one camera move | Story question "where did the film come from?" answered correctly by ≥ 4/5 viewers, against the current cut |

---

## 8. Reusable asset inventory

Ownership classes: **C** = studio code written in this project (reusable if decoupled); **B** = client brand property (derived from `logo.jpeg` or `APPROVED_VISUAL_REFERENCE.png`; stays with the client); **P** = paid or third-party generation output (Kling/Seedance; **must stay in the client project; a shared library may only reference it by path**); **X** = third-party code dependency; **D** = client deliverable or content.

| Path (under `HM`) | What it does | Project coupling (evidence) | Class | Library verdict |
|---|---|---|---|---|
| `first_light/v2/scene/cams2.py` | Keyed camera paths (loc, target, lens, f-stop, focus) via time-aware cubic Hermite; zero velocity at the ends; log-space lens and f-stop | none (52 lines, no constants) | C | **Reuse as is.** Add a turn-rate check (the strip keys peak at 114 %W/s) |
| `first_light/v2/scene/look2.py` | Cycles setup; reflection-only studio (black to camera); `mat_gold` / `mat_enamel`; `extrude2` bevelled solid from inset rings; `glow_card`; `comp_glow`; `dust` | medium: `RINGS` → client JSON (L19), `GOLD` calibrated to the client logo (L21) | C (functions) / B (constants) | Reuse after moving the brand constants to config. `glow_card` is a fake atmosphere; label it so |
| `first_light/v2/scene/strip2.py` | 35 mm filmstrip rebuilt every frame from one rail; growing wound pack; speed and spin integration; per-cell moving pictures | high: reel centre and radii from the client emblem (L30–33); `STORY_DIR` = Seedance frames (L20) | C + B | Reuse the rail and strip system with parametrised geometry; never ship the story frames |
| `first_light/v2/scene/cg2.py` | v2 CG half: timeline, SDF burn material (`pack_burn_material`), per-object reveal (`add_reveal`), sub-frame motion-blur loop, letter arrival, lighting rigs | high: timeline constants and brand; stale docstring L3–7 | C + B | Extract `pack_burn_material`, `add_reveal` and the accumulator as library functions; the rest is project-specific |
| `first_light/v2/scene/reel_sdf.png`, `.json`, `reel_sdf_px.npy`; `film_base_cell.png` | SDF of the traced client reel; film-base texture | client reel geometry | B (SDF) / C (film base) | SDF stays with the client; the film-base generator is reusable |
| `first_light/v2/edit/assemble.sh` | ffmpeg review cut: trims, white-out blend, display-space saturation ramp, grain, scope matte | absolute paths L11–12; clip names | C | Pattern only; note it implements the brief-banned white-out |
| `first_light/scene/fl_common.py` | Eevee `setup_render`, stage mapping, `hide_outside`, easing helpers, shot table | `SHOTS`, `STAGE_LOC`, hut origin | C | Reuse the helpers; drop the project tables |
| `first_light/scene/cameras.py` | v1 per-frame keyed rig for 3 cut set-ups plus one continuous 240–671 move | world coordinates of the hut and stage | C | Pattern (camera-plan-to-keys) only |
| `first_light/scene/light.py` | One-light system: bowl embers, wake, Eevee spot beam in a fog box with along-beam density ramp, studio rig, fades, true-black exposure trick (L30, L373–374) | hut doorway coordinates, frame numbers | C | Reuse the beam-in-fog-box and true-black techniques |
| `first_light/scene/strip.py` | v1 ribbon on a rail; frames detach onto reel openings; SDF rounded-rectangle → circle morph (no swap) | client reel holes (`SLOT_HOLES`) | C + B | Reuse the morph technique; geometry is the client's |
| `first_light/scene/emblem_anim.py` | Reveal-wipe, glow-drain and depth-grow emblem animation; staggered letter arrival; `rest_check` (every part at its approved value after `REST`) | brand dictionaries, frame table | C | `rest_check` pattern highly reusable |
| `first_light/scene/brand3d.py` | Emblem and wordmark as editable bevelled solids from `brand.json` | client geometry | B (output) / C (builder) | Builder reusable; outputs are client property |
| `first_light/scene/world.py` (2,511 lines) | Procedural Ghanaian-inspired hut (outside and inside), compound, village, trees, blue-hour sky; draft/proxy/final densities | culturally specific; needs cultural review (`docs/REVIEW_CHILD_SAFETY_AND_CULTURE.md`) | C | Client-specific; reuse elsewhere only with cultural sign-off |
| `first_light/scene/kids.py` (+ `test_kids.py`) | Procedural children (metaball bodies, SDF heads, IK, foot planting, PBD cloth) plus automated foot-slide, overlap and clearance checks with positive controls | Director rejected the look ("cartoonish") | C | **Reuse the checks** (foot-slide with control, clearance); do not reuse the character look |
| `first_light/scene/lanterns.py` | Procedural hurricane lantern (tin, glass, flame, bail) with a flickering point light | placement constants only | C | **Reuse** (generic prop) |
| `first_light/scene/film.py` | Full assembly, render, `--dump` of camera and letter motion, `--passes` (depth and AO), clay mode | high | C | Pattern (motion dump + passes) |
| `first_light/tools/plot_motion.py` | Camera speed, acceleration, turn rate, roll and pops; letter overlap QC from the dump; no derivatives across cuts | dump format | C | **Reuse** |
| `first_light/tools/frame_checks.py` | Frame count, true black, fades, hold stillness, lock-up colour against the artwork | absolute path to the client artwork (L15) | C | Reuse after parametrising |
| `first_light/tools/plate_resolve.py` | Registers and dissolves the 3D lock-up onto the approved raster (sub-pixel phase correlation) | absolute path to the client artwork (L25) | C | Reuse the technique |
| `first_light/tools/contact_sheet.py`, `critic_sheets.py`, `assemble_animatic.py`, `make_proofs.py`, `transform_strip.py`, `ab_compare.py`, `manifest.py` | Review tooling: contact sheets, zero-context critic sheets, timecoded animatic, proofs, A/B, SHA-256 manifest verification | low (frame naming conventions) | C | **Reuse** |
| `first_light/brand/build_brand.py`, `refit_emblem.py`, `inset_rings.py`, `check_3d_front.py`, `check_glyphs.py` | Raster → vector → 3D brand reconstruction; bevel insets in shapely; front-on IoU, edge and glyph checks | absolute paths (`build_brand.py` L20 etc.) | C (tools) | **Reuse the tools** |
| `first_light/brand/brand.json`, `brand_3d_rings.json`, `logo_reconstruction.svg`, `params.json`; `first_light/v2/brand/*.json` | Reconstructed client geometry; v2 rings; ENTERTAINMENT derivation (no approved artwork: `V2/README.md` L56) | client | B | Stays with the client |
| `first_light/v2/brand/tools/make_entertainment.py`, `inset_rings_v2.py` | Derive a new wordmark from traced glyphs; bevel insets for thick letters | client glyphs | C / B | Technique reusable |
| `first_light/audio/generate_score.py` | Code-synthesised score (numpy/scipy) with cue table | cue times for this cut | C (engine) / D (WAVs) | Engine reusable; the score is a client deliverable |
| `first_light/audio/analyze_score.py` | LUFS, true peak, LRA, format, cue-sync and startle checks | low | C | **Reuse** |
| `first_light/tex/story/storylib.py` (+ `story_0*.py`, `figures.py`) | Procedural painterly-silhouette illustration toolkit | low (lib) / content (stories) | C / D | Lib reusable; the story images are client content |
| `ident/build_mark.py`, `emblem.svg`, `mark.json`, `roof_cols.npy`, `type_*.png`, `home_made_ident.blend` | First emblem rebuild from `logo.jpeg`; type pixels | client | B | Stays with the client |
| `ident/ident_scene.py`, `ident_v3/hero_scene.py` | Eevee ident scenes built on the cinematic-ident kit | import `~/.claude/skills/cinematic-ident/scripts/blender_ident_kit.py`, `ident_curves.py` (L27–30; L25–28) | C + **X** | Not self-contained; reference the kit by path or vendor it under its licence (licence not checked) |
| `ident_v2/anim.py`, `assets.py`, `story_scene.py`, `comp.py`, `preview.py`, `qc.py` | Paper-theatre puppet system: every channel a pure function of time; silhouette assets; 2D ending | look rejected ("artificial and unreal") | C | `anim.py`'s pure-function-of-time pattern is reusable; the look is not |
| `ident_v3/comp3.py`, `qc3.py`, `finish.sh`, `glyphs.json` | v3 compositing with join-step QC; review stills and web encode | absolute path to `logo.jpeg` (`comp3.py` L24) | C / B (glyphs) | QC-at-joins pattern reusable |
| `ident_v3/gen/` (`key_cottage.png` in `dl_k/`, `key_cottage_1080.png`, `A_flyin.mp4`, `B1_gold.mp4`, `B2_molten.mp4`, `B_first.png`, `B_last.png`, `G_emblem_3d.png`, `guide_emblem.png`, `A_flyin-last-frame.png`) | Kling still + 3 Seedance clips, plus guides and frames derived from them | paid generation (`T L1902`, `L10630`) | **P** (guides/frames: B/C derivatives) | **Stays in the client project**; reference by path only |
| `first_light/v2/seedance/` (A, B, C, C2 mp4s, `strip/s1–s5.mp4`, `*_frames/`, `*-last-frame.png`, contact sheets, `refs/*.jpg`) | Live-action footage, story clips, extracted frames | paid generation (`SPEND_LOG.md`). `refs/` were created 10:42 local, after A downloaded at 10:40; HYPOTHESIS: they are stills from A/C | **P** | **Stays in the client project** |
| `first_light/v2/scene/story_frames/`, `story_frames_half/` (5 × 97 JPG) | Frames extracted from the Seedance strip clips (97 frames = 4 s at 24 fps) | Seedance-derived | **P** | **Stays in the client project** |
| `logo.jpeg`; `HOME_MADE_…_V3/01_BRAND/APPROVED_VISUAL_REFERENCE.png`; `02_STORYBOARDS/*.png` | Client logo; approved raster; AI-generated boards ("mood/composition only", `README_FIRST.md` L8) | client | B | Stays with the client |
| `first_light/renders/**`, `first_light/v2/renders/**`, `ident_v3/*.mp4/.mov`, `v1_light_reveal/*.mp4`, `first_light/audio/*.wav`, `v2/audio/*.wav` | Rendered frames, cuts and scores | client | D | Stays with the client |

---

## 9. Open questions I could not resolve

1. **The Director's view of ident_v3.** No evidence found of any reaction; it was superseded 4 minutes after delivery. Was it rejected, or just overtaken by the pre-planned V3 pack? The pack files carry local mtimes of 20:21–20:24 (19:21–19:24Z), which predates v3's delivery.
2. **Money spent.** No price or currency for Seedance tokens or Kling credits appears in any log.
3. **ident and ident_v3 render times.** No logs exist. The ident timing (~5 s per frame) is only the assistant's statement (`T L716`, `L1447`); the ident_v3 hero render time: no evidence found.
4. **v2 fast-spool and whip frames** (f388–f432, f516–f536) are not yet rendered (the live render was at f387 when I read it). The session's own check ("Wait until the fast-spool frames exist") ended with exit 144 (`T L14112`). Strobing and ghosting at peak speed are therefore untested at 1080p; f387 already shows ghosting.
5. **The pack→reel swap at 19.6 s** (≈ f470): not yet rendered at 1080p; whether it pops is untested (test f-T4).
6. **Final 1080p wall time.** Projections conflict (13 h in `ROUNDS.md` L216; 9 h in `T L13898`; ~12 h in memory). My throughput measurement covers only f264–387.
7. **Character continuity between Seedance A and B** (wardrobe and identity) was not measured. A was text-only (`T L10946`); B used references (`T L11170`).
8. **Provenance of `V2/seedance/refs/*.jpg`** (likely stills from Seedance A and C; not proven).
9. **ENTERTAINMENT lock-up approval.** No evidence of brand-owner sign-off (`V2/README.md` L56). HOME MADE versus HOMEMADE spelling was also left open (`T L14210`).
10. **Licence of the third-party cinematic-ident kit** imported by `ident_scene.py` and `hero_scene.py`: not checked.
11. **Whether the Director watched the review artifacts.** No comment threads exist (`everHadThreads: false`), so no evidence either way.
12. **Authorship of the V3 brief pack** (it addresses "Codex"): no evidence of where it was produced.
13. **The look of the swing-in letters** that the Director asked to see at 14:07Z (`T L14376`). The code exists (`cg2.py` L474–484), but its test render was still running at 15:14 local. I did not read its output, and it had not been delivered. Its effect on legibility and "3D-ness" is unverified (test e-T6).
