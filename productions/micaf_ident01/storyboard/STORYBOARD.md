# STORYBOARD, SCENES AND CAST: MICAF STUDIOS ident 01

30 Nov 2026. These are proposals for the Director. Nothing here is approved.
- Sheets: `STORYBOARD_A.png` (recommended), `STORYBOARD_B.png`, `STORYBOARD_C.png`, `OVERVIEW_ABC.png`.
- Panels: `panels/*.png`, 26 stills at 480×200 (2.40:1).
  - Built in Blender 3.6 Cycles CPU from the traced logo by `scripts/sb_build.py`; sheets made by `scripts/sb_sheets.py`.
  - Render times are in `panels/panels.json` (2–11 s per panel).
- Beat timings, recipes and proving checks are in `../PLAN.md`. The research is in `../research/NETFLIX_IDENT_RESEARCH.md`.

## What the storyboard already proves (MEASURED on panel A9, the lock-up)
| Check | Value | Logo (received JPEG) |
|---|---|---|
| Mark colour at 10 / 50 / 66 / 90 % of its width | #E62226 / #EE4A2D / #F77535 / #FF9041 | #E62226 / #EE4A2D / #F77635 / #FE8F40 (each channel within 1 code value) |
| Mark width in frame | 26.2 % of frame width | target 25–30 %. WB_01 measured 25.6 % |
| Mark aspect | 1.518 | 1.512 |
| Frame mean luma at the lock-up | 15.5 / 255 | dark key; six of eleven studied idents sit under 20 |

Why it matches:
- the white cuts render as light at emission 1.0;
- the faces render as emission 1.0 under the Standard view transform.

The final frame can therefore look exactly like the artwork on a black field, with no recolouring. Whether Standard
survives look-dev (it clips the glare and the blades hard) is a risk listed in PLAN.md.

## The idea in one sentence (Direction A, recommended)
**Two strikes of light cut the dark into an M. We fly into the cut, find it full of warm light (the stories), and come
back out to MICAF STUDIOS.**

How it relates to the Netflix grammar:
- **Netflix:** the N is a folded ribbon, and its spectrum lives in the ink.
- **MICAF:** the logo's most distinctive feature is the cut (a V-notch and two slashes). On black, the white of the
  cut becomes light, so the spectrum lives in the cut.
- **Kept from Netflix:**
  - the logo's own construction drives the film;
  - one brand colour opens into a spectrum;
  - a dark field;
  - two sound beats on two picture events;
  - a long theatrical cut and a mark-first sting.
- **Not kept:** the N, the ribbon fold, vertical multicolour bars, "ta-dum", Netflix red.

## Scenes (Direction A, theatrical 15.0 s, 360 frames at 24 fps)
| Scene | Time | Frames | Panels | What happens |
|---|---|---|---|---|
| 1 · STRIKE | 0.0–3.0 s | 1–72 | A1–A3 | Black. A spark at the upper slash tip, the point where the eye will end. Strike one tears the upper cut open (hit 1 at f25); its spill rims the red mass. Strike two opens the lower slash (hit 2 at f49) and rims the orange mass. |
| 2 · INTO THE CUT | 3.0–7.5 s | 73–180 | A4–A7 | The whole M is lit and readable for ≥ 1.3 s (faces ≥ 50 % by f72, PLAN C-3). The camera accelerates toward the throat (×3.3–4.4) and the cut's light reaches out to the lens as blades. We never fly through the 24 px slit (PLAN C-1). Inside the light is a corridor of warm light-blades at the slash's own angle: deep red near, white-gold far. The Bridge crosses the lens in dark brand colour, with no flash: the hidden join (PLAN C-5; a bright blade is the alternative, A7b, D-17). |
| 3 · RETURN | 7.5–10.4 s | 181–250 | A8–A9 | The camera pulls back out, pivoting on the slash tip. The blades fold back into the faces, and the gradient settles exactly. It lands on the front lock-up (the resolve at f250). |
| 4 · NAME | 10.4–15.0 s | 251–360 | A10–A11 | MICAF lights up letter by letter from f251. STUDIOS joins at MICAF's 3rd letter, and the lock-up is complete at f283. Read in strict sequence, the hold would fall under the 2.2 s norm (PLAN C-4). The hold lasts 2.42 s: one glint runs down the cuts, shown as glare above white (C-6). Exit: the faces and the type go first, the cuts last, to black. |

**Sting, 4.5 s / 108 frames** (mark-first, Archetype B): S1 → S2 → S3 (≈ A5) → S4 (≈ A6) → S5.
- Black f1–2. Both cuts strike, hits at f3 and f8, and the M is there (f3–11).
- Readable, slow push (to f38).
- Push into the upper cut (to f65).
- Corridor (to f84).
- The light recedes and ends as the spark it began as. The film starts.
- The spark ending was chosen to avoid the Netflix sting's last red bar. A mini lock-up ending is the other option (D-18).

**Bumper, 2.0 s** (trailers, social, end of credits): both strikes, then the full lock-up, held.

## Cast (the "characters" of the ident)
| Character | What it is | Colour (measured or proposed) | Personality / motion verb | Rule |
|---|---|---|---|---|
| **THE CUT** (lead) | the light in the V-notch + upper slash, and in the lower slash | white-gold #FFF4E2 while striking, pure white #FFFFFF at the lock-up | **strike**: ignites in ≈ 0.12 s (T-LIGHT-11) and never drifts | it always lives exactly in the logo's cut shapes; at the lock-up it *is* the logo's white |
| **THE SPARK** | the seed of the cut: a point at the upper slash tip (T1) | white-gold | appears, waits, ignites | the brightest thing sits where the eye must end (T-LIGHT-08); it bookends the sting |
| **THE RED PILLAR** | left stem + left diagonal | #E62226 | heavy, still, the anchor | in A it never moves; light reveals it (rim-first, T-LIGHT-05) |
| **THE BRIDGE** | the "/" diagonal band where red turns orange | ramp #EE4A2D → #F77635 | the gradient's home | in A it is the wipe at the join; in B the camera enters it; in C it rises up its own diagonal like a keystone |
| **THE ORANGE PILLAR** | right stem | #FE8F40 | warm, answers strike two | arrives second |
| **THE BLADES** (chorus: "the stories") | ≈ 300 thin light-sheets at the slash angle (52–58°, a few at 44°) | warm only, by depth: #8E0F1A near → #E62226 → #FE8F40 → #FFF0D6 far | **glide**, stream | never vertical bars, never cool hues (they are not the Netflix spectrum); widest event of the film (T-ANIM-07) |
| **MICAF / STUDIOS** (narrators) | the type lines | #E92525 / #F79A59 (measured on the JPEG; the vector must confirm) | confirm, never perform | arrive only after the camera lands (T-EDIT-01) |
| **THE VOID** | the black field | #000000; lock-up mean 15.5/255 | stillness | first and last frames true black |
| **THE CAMERA** | the viewer | | **dive**, return | one continuous move with one hidden join; push curve `exp(0.262·(t−0.8)^1.85)` to ×3.3–4.4 on the throat; sine-eased pull-back on distance, pivoting on T1 |
| **THE VOICE** | the sonic logo | | **strike · strike … resolve** | two transients on the two cuts, a warm resolve on the landing; never the Netflix rhythm or timbre |

The mark is one polygon in the artwork. The three "pieces" (red pillar, bridge, orange pillar) are cut along the two
slashes extended to the far edges (`sb_build.py: PIECES`).
- In A they appear only in the join (the Bridge wipe) and the assembly. Splitting the M at all is question D-9.
- The plan swaps to the one-piece M at f250 only if a seam test shows no line (PLAN R-5, the butt-joint lesson).
- B and C use the pieces throughout.

## Sound sync points (for the composer or a code-synth temp; this studio has no audio evidence)
| Event | Theatrical | Sting |
|---|---|---|
| Spark (breath in, shimmer) | f13 (0.50 s) | — |
| HIT 1, strike one | f25 (1.00 s) | f3 |
| HIT 2, strike two | f49 (2.00 s) | f8 (0.33 s) |
| Push begins to accelerate (riser) | f104 (4.30 s) | f39 |
| Into the light (whoosh, the widest sound) | f139/140 (5.80 s) | f66 |
| Hidden join (the Bridge crosses the lens) | f180\|181 | — |
| Type | f251–283 | — |
| RESOLVE, the landing | f250 (10.40 s) | — |
| Last light out | f360 | f108 |

Route (Director's choice, D-11 in PLAN.md):
- (a) a code-synthesised temp score with the `soundtrack` skill, for timing only (free);
- (b) a composer;
- (c) paid generation (Higgsfield `generate_audio` or similar), only with recorded authorisation.

## The other two directions (for comparison)
- **B · THE GRADIENT OPENS** (B1–B6).
  - The flat M arrives piece by piece; we push into the bridge where red turns orange; the gradient opens into broad
    translucent sheets at 45°.
  - It is the closest to the Netflix sting, and so has the **highest risk of reading as a copy**.
  - The cuts stay dark, which wastes the logo's best feature.
- **C · THE BRIDGE SLIDES HOME** (C1–C6).
  - Three monoliths in a dark world. The Bridge rises out of the floor and up its own diagonal between the pillars, and
    light blazes through the closing gaps. The pieces seat and only the true cuts keep the light.
  - The seams open 2.5° downward, so the Bridge can only seat by moving **up**, like a keystone (PLAN §9).
  - It is the least like Netflix and the most monumental.
  - It needs a world: haze and ground, so look-dev and render cost are higher.
  - The pieces' seams must vanish exactly.

**Option worth considering (INFERRED):** C's opening (the monoliths seating) could replace A's scene 1 in the
theatrical cut only. The sting would stay pure A. This is Archetype J: journey → join → assembly, with the calmer part
after the join.

## Variant system (optional, like Netflix's per-title idents)
The M geometry, the two strikes and the timing never change. **Only the light inside the cut changes per film**:
- a thriller's cold steel;
- a romance's rose;
- a documentary's daylight;
- an animated film's painted texture.

One template can then carry every MICAF release. This needs the Director's decision (D-13).

## C, fuller board (4 Dec 2026)
The Director, 4 Dec 2026: "Yes, fuller board" (to "Want a fuller C storyboard (more panels, larger), built the same way
from the logo?").

- **Sheets:**
  - `STORYBOARD_C_FULL_1.png` (C01–C06, 0–6.5 s) and `STORYBOARD_C_FULL_2.png` (C07–C12, 7.2–15 s), 1880×958 each;
  - `STORYBOARD_C_FULL_OVERVIEW.png`, all 12 beats on one sheet (1880×528).
- **Panels:** `panels_c_full/C01–C12.png`, 960×400 (2.40:1).
  - `panels_c_full/panels.json` holds the beats, camera notes, render times and motion arrows.
  - `panels_c_full/SHA256SUMS.txt` holds the hashes.
- **How it was made:**
  - The scene is the 30 Nov board's (`sb_build.py`): the traced logo (TRACE-IOU 0.9988) cut into three pieces.
  - Blender 3.6.23 Cycles CPU, 64 samples, under `nice -n 19`; 277 s for the 12 panels.
  - Fog Glow size 9 at 960 px keeps the 480 px board's glow in proportion (lesson 2026-12-04).
  - Scripts: `scripts/sb_c_full.py` (panels; `--only`, `--arrows-only`) and `scripts/sb_c_full_sheets.py` (sheets).
- **What changed from the 30 Nov board:**
  - Six panels are C1–C6 unchanged: C02, C04, C06, C08, C10 and C11.
  - Six in-between beats are new:
    - C01, the rim light comes first;
    - C03, floor level as the Bridge starts to rise;
    - C05, the counter-angle from the right;
    - C07, a macro down the Bridge–Orange seam as it closes to a hairline;
    - C09, the arc nearing frontal as the world falls away;
    - C12, the exit (faces and type first, the cuts last).
- **Arrows:**
  - Blue, from each piece's centre to where it seats, projected from the scene to scale.
  - They are not drawn for moves under 16 px (C06) or for centres outside the frame (C07).
- **OBSERVED:**
  - C07's macro also catches a blown-out patch of cut light at upper left.
  - C01 and C02 are close in framing: C01 is the same shot before the key light rises.
- Times and acts on the timeline are proposals read off the panel times, not a cut. Nothing here is look-dev or approved.

## B, fuller board (4 Dec 2026)
The Director, 4 Dec 2026, quoting B ("the flat M, then a push into the band where red turns orange…"): "do same for the
B concept" (as for C: a fuller board and a blocking motion test).

- **Sheets:**
  - `STORYBOARD_B_FULL_1.png` (B01–B06, 0.4–4.1 s) and `STORYBOARD_B_FULL_2.png` (B07–B12, 5.2–12.8 s), 1880×958 each;
  - `STORYBOARD_B_FULL_OVERVIEW.png`, all 12 beats on one sheet (1880×528).
- **Panels:** `panels_b_full/B01–B12.png`, 960×400 (2.40:1).
  - `panels_b_full/panels.json` holds the beats, camera notes, render times and motion arrows.
  - `panels_b_full/SHA256SUMS.txt` holds the hashes.
- **How it was made (unlike C, the board is the motion test):**
  - The panels are stills of the B blocking test's own timeline (`../scripts/blocking_b.py --panels`), so the board and
    the test cannot disagree.
  - The scene is the 30 Nov board's (`sb_build.py`): the traced logo (TRACE-IOU 0.9988), the B sheets field, pure
    emission on black.
  - Blender 3.6.23 Cycles CPU, 64 samples, under `nice -n 19`; 361 s for the first 12 panels (the sheet panels 34–91 s
    each). B06–B11 were re-rendered after the motion test's fixes (`--only`); the final set took 310 s.
  - Sheets: `scripts/sb_c_full_sheets.py B` (the C sheet builder, now taking the direction; the C sheets rebuild
    byte-identical).
- **What changed from the 30 Nov board:**
  - Six panels carry B1–B6: B01, B02, B05, B06, B08 and B12.
  - Six in-between beats are new:
    - B03, the push begins on the point where red turns orange;
    - B04, the push accelerates and the M's edges leave the frame;
    - B07, inside the sheets;
    - B09, the hidden join: the frame is the band again;
    - B10, the pull-back out of the band;
    - B11, the flat lock-up before the type.
  - New in the design: a **window of the band** (a 0.8 m plate carrying the brand gradient) at the end of the sheets.
    It fills the frame at the join, so the picture is the same on both sides of the cut (MEASURED in the final render:
    mean |difference| 2.6/255 between f158 and f159).
- **Arrows:** the pieces slide only 8 cm (about 20 px at 960), so no arrow passes the 16 px minimum. B01's only arrow
  was for the orange pillar before it lights, and was removed (the script now skips unlit pieces).
- **OBSERVED:**
  - B01 catches the Bridge mid-fade, so it reads brown.
  - B07 shows the window far ahead as a faint square; in B08 it reads as a flat square inside the sheets.
- Times and acts on the timeline are proposals read off the panel times, not a cut. Nothing here is look-dev or approved.

## D · THE WHEEL OF LIFE, a new concept (4 Dec 2026)
After B v04, the Director put B on hold and asked for "a totally new concept". The full concept is
`D_WHEEL_OF_LIFE.md`: the idea, the deeper layers, the heartbeat, the beat sheet, camera, light, sound sync points,
variants, risks, proofs and open decisions D-D1–D-D8.
- **One sentence:** twenty-four sculptures of the M stand frozen on a black turntable, each a different instant of one
  heartbeat. The wheel spins, a ring of light strobes, and the still Ms come alive and breathe. Then the light lets go,
  the wheel stops on one frame, and that frame is MICAF STUDIOS.
- **Sheets:** `STORYBOARD_D_1.png`, `STORYBOARD_D_2.png`, `STORYBOARD_D_PLAN.png` (the top view from the real cameras,
  the heartbeat curve, the strobe strip, the timeline) and `STORYBOARD_D_OVERVIEW.png`.
- **Built by:** panels `panels_d/` by `scripts/sb_d_wheel.py` (Blender 3.6 Cycles CPU, 960×400); sheets by
  `scripts/sb_d_sheets.py`; the motion sketch of the strobe lock is `sketch_d/strobe_lock_sketch.mp4`.
- **How it differs from A, B and C:**
  - the M's three traced pieces are 24 frames of one movement, each M mounted on a bronze plate of its own 3:2
    block (a film frame);
  - the motion is made by light (a strobe) on still objects;
  - the logo is the last frame of the animation.
- **Its device** (a 3D strobe zoetrope) has known precedents: Ghibli Museum, Pixar, John Edmark. They are listed in
  the concept, with what is and is not taken.
- **Board render 3** (after critic 1, `review_d/critic_1.md`):
  - D03–D05 are one held long-lens frame;
  - an index jewel in the rim;
  - a gentler opening;
  - one post per sculpture;
  - D10 is lock-matched to D11.
- **Motion sketch (proof P1):** `sketch_d/strobe_lock_sketch.mp4`, `sketch_d/SKETCH_FRAMES.png` and
  `sketch_d/sketch_qc.json`. It found that at 24 fps the camera itself freezes the wheel, so on screen the strobe
  turns blur into sharp. See the concept's "Proof P1" section.
- **Critic 2** (`review_d/critic_2.md`) read render 3. Its main problem: the wonder rests on a small change seen for
  about 1.2 s. **Proof P1b** answers with the board's own held frame at normal speed:
  `sketch_d/held_frame_sketch.mp4`, `sketch_d/HELD_FRAMES.png` and `sketch_d/held_qc.json`. Changes proposed for the
  next board round are D-D9 (not built).

## E · FIRST LIGHT, a new concept (4 Dec 2026)
After D's board render 3, the Director answered "Revise concept first", then wrote "give a totally new concept all
together". D is on hold as delivered. The full concept is `E_FIRST_LIGHT.md`: the idea, the deeper layers, what is
borrowed, the physics and where it is stylised, the three shots, the beat sheet, light and colour, sound sync points,
variants, risks, proofs and open decisions D-E1–D-E8.
- **One sentence:** before dawn, a valley of mirrors lies face-down around a black stone. The sun clears the ridge,
  the mirrors turn over in one wave and aim the first light at a dark metal M, and the M heats until it glows in its
  own colours. The world goes dark; the burning M is MICAF STUDIOS.
- **Sheets:** `STORYBOARD_E_1.png`, `STORYBOARD_E_2.png`, `STORYBOARD_E_PLAN.png` (the real field and cameras from
  above and the side, the heat strips and hue chart, the wave and heat curves, the timeline) and
  `STORYBOARD_E_OVERVIEW.png`.
- **Built by:** panels `panels_e/` by `scripts/sb_e_firstlight.py` (Blender 3.6 Cycles CPU, 960×400); beams drawn in
  2D by `scripts/sb_e_beams.py` from each mirror's exact reflected ray; sheets by `scripts/sb_e_sheets.py`;
  measurements by `scripts/sb_e_measure.py` (`panels_e/measure.json`).
- **How it differs from A–D:**
  - the logo's gradient is shown as heat: its red and orange ends match the hues of heating metal (MEASURED; the middle
    and the brightness differ, so the claim is narrow);
  - the light comes from a real source (the sunrise), gathered by 1,247 mirrors aimed by the law of reflection;
  - three shots: the field wakes; the M's point of view; the heat and a pull-back to the lock-up;
  - the world-to-plate is the exposure: no join.
- **Board status (4 Dec 2026): render 2b.** Render 1 → critic 1 → render 2 (field in shot 1, dark cuts, the M's
  brightness rising with heat, E05 from the M's face) → critic 2 → E06–E07 re-rendered face on, so the partly heated
  M is drawn. Critic reports `review_e/critic_1.md`, `critic_2.md`; boards as reviewed in `review_e/render1/`,
  `render2/`. Render 2b is not critic-reviewed. Open from critic 2: how the arriving light reads in shot 3, E01's
  mirrors reading as benches or solar panels, E02's flash reading as an orb, E03's lines past the stele, the solar-plant
  reading. Found on the way: the E02 flash is posed (not on the mirror's real turn); 2D beams must be frustum-clipped
  (lesson, VERIFIED).
