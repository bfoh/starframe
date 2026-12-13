# Case study: HOME MADE, the letter assembly (3D depth of HOME MADE, and the Director's requests)

Production: HOME MADE Entertainment ident "The First Light", v2. The CG half is `first_light/v2/scene/cg2.py`, as edited at 15:12:25 local on 20 Nov. That file was unchanged when I re-read it at about 15:55, so the audit's line numbers still hold.
Written 20 Nov 2026 from `audit/HOMEMADE_AUDIT.md` §6, with every cited line re-opened and the arrival geometry derived from the code constants. Nothing in `~/Desktop/homemade` was written, moved or rendered. The live render's folder was only listed.

**Labels.** **VERIFIED** means a measurement or a code reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is attributed.

**Times and frames.** Times are global seconds of the 28-s film. Frames are 0-based, `f` = t × 24, so 23.0 s is f552.

**Paths**

| Short | Full path |
|---|---|
| `HM/` | `~/Desktop/homemade/` |
| `FL/` | `HM/first_light/` |
| `V2/` | `FL/v2/` |
| `T` | `~/.claude/projects/-Users-ebenezerbarning-Desktop-homemade/df6f5185-7a32-4dc5-a69b-c3084b279fd8.jsonl` (`T L…` = line number) |
| `EV/` | `audit/evidence/homemade/` under the STARFRAME root (links are relative to this file) |

---

## 1. Summary

- Across five versions the letters have never *arrived* as solid objects. They fade, flip or type on in place.
- The one time their depth was unmistakable (the macro glides), they were illegible and broke the CEO's order.
- In the cut now rendering ("rise"), each letter moves almost only toward the lens, which makes it about 2 % bigger, while it fades in under an orange flash. Code reading makes the result predictable: "are the letters still 3D?"
- A "swing" variant was rendered for the Director at 16:17–16:22 (720p comparison clips).
  - The client's own contact sheet shows thick gold side walls from the first frame, and the whole word reads by about f576 (24.0 s).
  - Its last letter is still turning when ENTERTAINMENT ignites (f585).
  - Seen only in stills, not at speed. The Director has not yet chosen.

## 2. Observed evidence

### 2.1 The Director's own words (verbatim; I re-read each line in `T`)

- 19 Nov 19:47:03Z (`T L1674`): "animate the letter in home made productions. create 3D cinematic assets and use it in the animation."
- 19 Nov 20:40:57Z, the master prompt (`T L2702`): "These must be true dimensional 3D letters." Also "Avoid random rotations, rubbery bouncing and collisions." and "Make the 3D lettering arrive with exceptional elegance and precision." (I located all three in `T L2702`.)
- 20 Nov 09:25:05Z (`T L10568`), after First Light v1: "i also need the letter to be 3D. take your time to create and model all the letters in the homemade into cinematic 3D."
- 13:14:26Z (`T L13909`), relaying the CEO: "But the name is HomeMade Entertainment. And also if the name can come right after after the logo reveals than it showing up before it joins with the logo."
- 13:37:37Z (`T L14214`). He quotes the assistant's summary and then asks: "are the letters still 3D?"
- 14:07:13Z (`T L14376`). He quotes the offer of a swing-in arrival and then writes: "i would like to see how that also looks. if u can create a version to show this too so i can see it"
- **Status.**
  - At 14:17:30Z (`T L14502`) the session said that both versions were rendering ("211 frames at 720p") and that three clips would follow: current, swing, and side by side.
  - When I read `T` (14,506 lines, about 16:00 local) there was no later Director message.
  - At 16:25 local the clips existed in `V2/renders/ending_options/`:
    - `ending_A_current_rise.mp4` (16:17);
    - `ending_B_swing_in.mp4` (16:19);
    - `ending_A_vs_B_side_by_side.mp4` (16:20);
    - `ending_B_swing_in_frames_552-597.jpg` (16:22).
  - The client's `FL/cook/ROUNDS.md` L265–272 (appended 16:22) records the swing as "Ending option B", built "as an option", with "The default (`rise`) is unchanged and is what the 1080p render uses."

### 2.2 On screen (auditor observations; I re-viewed every sheet)

| Version | What is visible | Evidence |
|---|---|---|
| First Light v1 (f552–580) | H appears alone at f556, then HOM, HOME, HOME M… The letters are silver-grey and front-on. The arrival reads as a left-to-right fade-on, and no depth is perceptible. | [`EV/e04_fl1_letters_f552-580.jpg`](../audit/evidence/homemade/e04_fl1_letters_f552-580.jpg) |
| v2 preview, pre-CEO (21.25–23.87 s) | Thick letters with gold side walls at grazing angles ("HOME", "OME MA", "EMAD"), cropped, before the emblem lock-up at 23.5 s. Depth is unmistakable, but the order is wrong. | [`EV/e05_v2preview_macro_letters_21.25-23.9s.jpg`](../audit/evidence/homemade/e05_v2preview_macro_letters_21.25-23.9s.jpg) |
| v2 post-CEO stills (21.0–25.5 s; the panel labels read as hundredths of a second) | The emblem alone shrinks into the lock-up framing. "HO" appears in an orange glow at 23.16 s, and HOME MADE is complete by 24.0 s. ENTERTAINMENT ignites from the centre out, 24.5–25.3 s. Everything is front-on. | [`EV/e06_v2_post_CEO_name_after_logo_sheet_21-25.5s.jpg`](../audit/evidence/homemade/e06_v2_post_CEO_name_after_logo_sheet_21-25.5s.jpg) |
| v2 lock-up, 26.4 s | Front-on. Depth shows only as thin gold rims round the white faces. | [`EV/e08_v2_lockup_frontal_26.4s.jpg`](../audit/evidence/homemade/e08_v2_lockup_frontal_26.4s.jpg) |
| v2 angled check (not a film frame) | Thick gold side walls: the geometry *is* 3D. | [`EV/e07_v2_lockup_3D_angled_check.jpg`](../audit/evidence/homemade/e07_v2_lockup_3D_angled_check.jpg) |
| **v2 "swing" option, f552–597, every 3rd frame (client's contact sheet, viewed in place at 16:25, after the audit)** | Seen at 555: H with a thick gold side wall, O as an edge-on gold sliver. Every turning letter shows its gold side; the depth is unmistakable. "HOME" is legible at 564 (23.5 s), and "HOME MADE" reads at 576 (24.0 s) with D and E still part-turned. At 585 (24.375 s) the first ENTERTAINMENT letter ignites while the final E still shows its gold side. Flat by about 591–597. Brief warm-red fringes on some side walls at grazing angles (561, 564, 579, 582), which the client also notes (`ROUNDS.md` L271). | `V2/renders/ending_options/ending_B_swing_in_frames_552-597.jpg` (client file; not copied) |
| ident and ident_v3 | A flat raster fade; thin white letters flipping up. | [`EV/e01…`](../audit/evidence/homemade/e01_v1_light_reveal_letters_5.0-6.75s.jpg), [`EV/e03…`](../audit/evidence/homemade/e03_identv3_letters_flip_13.25-14.4s.jpg) |

### 2.3 In code (read-only; `V2/scene/cg2.py`, version 15:12:25)

**Timeline**
- `T_PULL0, T_CAMLAND = 21.45, 22.9` (L109).
- `T_NAME0, NAME_STAGGER, NAME_DUR = 23.0, 0.11, 0.8` (L110).
- ENTERTAINMENT ignites at `T_PROD0 = 24.35` (L105).

**Camera**
- One continuous pull-back from the emblem shot to the front-on lock-up (L531–552).
- `D_LOCK = 16·85/36` ≈ 37.8 units, so "the 1600 px artwork fills the frame width on the logo plane" (L143–146).

**"rise"** (the default, `ARRIVAL = "rise"` at L113, which the live render uses)
- Movement: `location = rest + (0, 0.8·(1−e), −0.18·(1−e))`, with `e = expo_out(u)` and **no rotation** (L485–491).
- Reveal by object colour (L491; `add_reveal` L56–90, assigned at L371–372):
  - the gold sides' alpha is smoothstep(0, 0.35, u), with an orange emission flash;
  - the white faces' transparency mix is smoothstep(0.25, 0.75, u).

**"swing"** (an option, L111–114 and L474–484)
- Each letter turns about its vertical axis from `SWING_DEG = 88.0` with ease 1−(1−u)², moves 0.4 units in depth, and is opaque after 8 % of the move ("a solid object from the start; real light does the work", L482).
- Duration 1.1 s per letter.
- When `--blur` > 1, three sub-frames are rendered on letter frames (L596–597).
- Inside the client code, the comment at L112 says "from 80 degrees" while L114 sets 88.0.

**Earlier versions (VERIFIED)**
- v1 (`FL/scene/emblem_anim.py`): L26 starts at 553 with a 3-frame stagger and a 26-frame duration; L162 travels 2.4 units in depth; L163 tilts from −26° to 0; L167 brings opacity from 0 to 1 over the first 35 % of the move.
- v1 camera: "identical on every frame from 566 to 671" (`FL/docs/QC_REPORT.md:62`).
- ident_v3: `EXTRUDE, BEVEL = 0.05, 0.022` (`HM/ident_v3/hero_scene.py:43`).

### 2.4 Derived from the constants (my arithmetic, not rendered)

**Assumption.** The "26 px deep on 90 px tall letters" in `T L14371` is measured in the 1600-px artwork that L143 maps to 16 units. On that assumption, the cap height is about 0.9 units, the depth about 0.26 units, and 1 unit is 120 px of a 1920-px frame.

**"rise"**
- The 0.8-unit depth travel at a distance of 37.8 units changes a letter's size by about **2.1 %**.
- The 0.18-unit lift is about 20 % of the cap height, about 22 px at 1920.
- The travel vector is about 97 % along the camera axis. `motion_qc.py`'s MOT-DEPTH-SHARE (warn above 0.5) would flag it.
- Front-on at 37.8 units, the side wall of a letter 4 units off-axis projects to about 0.26 × 4 / 37.8 ≈ 0.03 units, **about 3 px at 1920**. Those are the "gold rims".

**"swing"**
- A letter's face reaches 80 % of its settled width (cos θ = 0.8, θ ≈ 37°) at u ≈ 0.35, about 0.39 s after it starts.
- At the 8 % opacity point it is still turned about 74° (its face about 27 % visible), so it appears as a gold sliver.
- HOME MADE has **8** letters (the L596 window uses 7 × stagger). The 8th letter starts at 23.77 s, is 80 % open by about 24.16 s and settles at about **24.87 s**.
- ENTERTAINMENT ignites at 24.35 s, **while the last letters are still turning**. That leaves about 1.5 s of still hold before 26.4 s.

## 3. Creative criticism

- **The Director's words** (§2.1) are the governing criticism. He asked three times for 3D letters (19 Nov, the master prompt, 20 Nov 09:25), then asked whether the current ones were still 3D (13:37), then asked to see them swing (14:07).
- **AI CRITICS** (quoted from the audit; I did not re-open these `T` lines):
  - r13-A: "a stray H… looks like a glitch. Fix: reveal the full wordmark from the center with a light-sweep wipe" (`T L8727`). This recommends a 2D solution.
  - r14-B: "the letter-by-letter pop ("HOME M") looks cheap" (`T L10264`).
  - v2r01-A: "the letters are cropped by the frame and shown at extreme angles, so HOME MADE can't be read" (`T L13137`).
  - v2r01-B: "matte grey plaster with hard 90° edges… crumpled-foil texture" (`T L13233`).
- **Auditor's criticism.**
  - In film, depth is read in motion against light: a side wall catching a key as the object turns, or parallax against the emblem. The current arrival offers neither.
  - What the eye gets is a staggered, colour-led fade with a warm flash travelling left to right. That is the grammar of a motion-graphics type-on.
  - The brief's "elegance and precision" is met in the landing (the final pose is exact). The "true dimensional 3D letters" are not felt.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The motion is almost pure translation toward a front-on camera with no rotation. Its depth reads only as a 2 % size change, and the landed side walls are about 3 px. | **VERIFIED** (code L485–491, L143–146; the arithmetic in §2.4 depends on the stated px-to-unit assumption) | The assistant's own reply: "In the film itself you see less of that depth. The camera now ends straight-on" (`T L14371`) |
| 2 | The reveal is driven by opacity or colour, not motion. | **VERIFIED** | v2 L491 with `add_reveal` L56–90; v1 `emblem_anim.py` L167 |
| 3 | The brief contradicts itself: the film must "resolve into the approved flat logo", the name must come after the emblem (CEO), and the letters must be "true dimensional 3D". The macro solution that showed depth broke the order, and it came from template grammar. | **VERIFIED** | `V2/research/REFERENCE_STUDY.md:15` ("Macro first, readable last") and `:35`; `T L13909` |
| 4 | Tone mapping greyed the whites (Filmic MHC: 204/198/186 against 252/251/252). v2 compensates with self-lit faces at 1.5. | **VERIFIED** | `FL/docs/QC_REPORT.md:47`; `cg2.py` L529; `FL/cook/ROUNDS.md:247` |
| 5 | ident_v3's letters were thin (0.05 extrude), and the overshoot was later banned. | **VERIFIED** | `hero_scene.py:43` |
| 6 | The 0.11 s stagger plus a left-to-right gold flash reads as a type-on convention. | **SUSPECTED** | Audit H7. Untested. |
| 7 | The swing variant shows depth early but may cost legibility (each letter starts about 88° turned and first appears about 74° turned), and its last letters overlap the ENTERTAINMENT ignition (24.35 s against 24.87 s). | **Partly observed.** The timing is VERIFIED arithmetic, and the overlap is visible at f585 in the client's sheet. The legibility cost looks small in stills (the word reads at 24.0 s). Perception at speed is still SUSPECTED. | §2.4; the swing row of §2.2 |
| 8 | No critic ever scored letter depth or brand order. | **VERIFIED** | `FL/cook/critic_prompt.md` L7–13 (the rubric dimensions); audit Q6.2 and Q6.6 |

## 5. Proposed tests

**Ground rules**
- Wait until the client session's renders have finished. According to the client's `ROUNDS.md` L272, the 1080p render was paused with SIGSTOP from 15:17 to 16:15 and then resumed, and it was writing frames again at 16:24. I did not inspect processes.
- Render in a STARFRAME scratch production that reads `cg2.py` by path, with `python3 -B`. Never write into `V2/`.
- These are 480×270 proxies. The client geometry stays where it is.

| # | Decides | Test | Measurable pass |
|---|---|---|---|
| T1 | 1, 7 | A material-ID pass (face / bevel / side) over f552–600 for: (a) rise; (b) swing; (c) a 12° yaw-in that resolves by landing; (d) the camera still 8° off-axis during the arrival, landing at 25.1 s. Per frame, compute side+bevel pixels ÷ letter pixels, and the frame at which all **8** letters reach at least 80 % of their settled face area. | Side share at least 15 % during the first half of each letter's arrival. Whole word legible by 24.3 s, leaving at least 2 s of still hold before 26.4 s. Report (a) as the baseline. |
| T2 | 2 | A variant at full opacity from the first frame, with depth travel only plus a 6° tilt resolve. | Blind panel, "were the letters 3D?": yes from at least 4 of 5 viewers. |
| T3 | Brand order (CEO) | On the T1 material-ID passes: does any letter pixel exist before the emblem's reveal completes (`T_PULL0` = 21.45 s, after the glint)? | 0 letter pixels before then, for every variant. |
| T4 | Lock-up integrity | Render 26.4 s with film transparency and run `silhouette_compare.py` against the approved artwork, with `--align none`. | IoU ≥ 0.98 (v1 measured 0.974 for HOME MADE, `QC_REPORT.md:46`). Any depth change must not break the lock-up. If off-axis side walls show, consider `logo_to_3d.ray_align`. |
| T5 | 1, 7 | Evaluate the letter formulas (L474–491) in plain Python for each variant and export to `track.json`. Run `motion_qc.py` for MOT-FINAL-POS/ROT (≤ 1e-5), MOT-CLEARANCE (no letter collisions during the swing; the brief bans collisions) and MOT-DEPTH-SHARE. | Rise is expected to warn at about 0.97 depth share. A passing variant has a depth share of 0.5 or less, or adds rotation. |
| T6 | Overall | The session's three clips, which now exist in `V2/renders/ending_options/` (current, swing, side by side), viewed by the Director at speed with music. Read-only `video_motion.py` on `ending_B_swing_in.mp4` can add a POPS/JITTER check over 23.0–25.0 s. | The Director's verbatim choice, recorded with `gate.py approve --quote`. |

## 6. What would count as fixed

**Measurable**
- Side+bevel share of at least 15 % during the arrival.
- Whole word legible by 24.3 s, with at least 2 s of still hold.
- No letter pixel before the emblem completes.
- Lock-up IoU ≥ 0.98.
- No letter collisions.
- Final pose exact to 1e-5.

**What only the Director (and the CEO, on order) can judge, at normal speed**
- That he no longer needs to ask whether the letters are 3D.
- That the arrival has "exceptional elegance and precision".
- Which of rise and swing he prefers, in his own words.

## 7. Reusable lesson

Depth is seen only in motion against light. A front-on letter that slides toward the lens shows its depth as a 2 % size change. Plan each arrival so the side walls face the key light for part of the move, then resolve to the flat lock-up, and score depth and brand order explicitly in critic rubrics.
