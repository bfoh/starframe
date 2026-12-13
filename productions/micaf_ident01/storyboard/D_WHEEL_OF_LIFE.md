# DIRECTION D · THE WHEEL OF LIFE: MICAF STUDIOS ident 01

4 Dec 2026. A new concept and storyboard, written at the Director's request ("start a totally new concept … for now
come up with the concept and storyboard"). Direction B is on hold as delivered (v04 render 2).
- **Status:** a proposal. Nothing here is approved, no gate is recorded, and no paid generation was used.
- **Board:** `STORYBOARD_D_1.png` (D01–D06), `STORYBOARD_D_2.png` (D07–D12), `STORYBOARD_D_PLAN.png` (the camera
  path, the heartbeat, the timeline and the strobe strip), `STORYBOARD_D_OVERVIEW.png`.
- **Motion sketches** (proofs of the illusion, not animation; 24 fps, rendered at 384×160 with 32 samples, shown 2×):
  - `sketch_d/held_frame_sketch.mp4` (P1b, 5.7 s): **the board's own held frame (D03–D05)**, at rest, then the spin-up,
    then the strobe lock. Watch this one first.
  - `sketch_d/strobe_lock_sketch.mp4` (P1, 6 s): a three-quarter view, steady light at full speed, then the strobe.
- **Reviews:** `review_d/critic_1.md` (render 2) and `review_d/critic_2.md` (render 3), both zero-context critics.
  These are evidence, not approval.
- **Panels:** `panels_d/*.png`, 12 stills at 960×400 (2.40:1), and `panels_d/strip_*.png`.
  - Built in Blender 3.6 Cycles CPU from the traced logo by `scripts/sb_d_wheel.py` (it imports `sb_build.py`'s trace).
  - Settings, every sculpture's phase and every panel's time are in `panels_d/panels.json`.

---

## The idea in one sentence
**Twenty-four sculptures of the M stand frozen on a black turntable, each a different instant of one heartbeat. The
wheel spins, a ring of light strobes, and the still Ms come alive and breathe. Then the light lets go, the wheel stops
on one frame, and that frame is MICAF STUDIOS.**

The one-sentence test (what a viewer should be able to say after one viewing): *"A wheel of frozen Ms spun under a
light and came alive, then stopped on the logo."*

## Why this, for MICAF (the deeper layers)
1. **It is the machine that came before cinema.**
   - A zoetrope (Greek *zōē*, life, and *tropos*, turning) was coined as a translation of "wheel of life". It is the
     toy that first made still pictures move.
   - Horner published his drum (the *daedaleum*) in 1834. Lincoln's Zoëtrope was patented in the US in 1867.
   - An ident for a studio that makes moving pictures shows, in eighteen seconds, how pictures are made to move.
2. **Twenty-four sculptures are twenty-four frames: one second of film.**
   - The wheel turns once a second, one sculpture per frame. At 24 fps, every frame of our own film catches the next
     sculpture in the same place.
   - **The film's frame rate is the strobe.** The audience watches a zoetrope through a zoetrope.
3. **The M is already a film frame.**
   - MEASURED on the trace: the mark's block is W:H 1.512, about 3:2. That is the proportion of the 35 mm still frame
     and of VistaVision.
   - INFERRED: this is a happy fact of the artwork. Nobody has said it was designed that way, but the film can use it.
   - **So each sculpture is an M mounted on its own frame:** a dark bronze plate cut to the M's block (MEASURED in the
     scene: W:H 1.5105). From the front it is the logo; from behind, the wheel is a ring of film frames.
4. **The M has a heart.**
   - Each sculpture holds one instant of a heartbeat at 60 bpm, a resting heart: a "lub" (the M opens), a smaller
     "dub" (it opens again, half as far), then rest (closed, 40 % of the beat).
   - A warm light lives between each M and its plate. It glows on the bronze through the cuts, and floods out as the
     M opens. The logo's cuts become the place where life shows.
5. **Nothing in the wheel is animated.**
   - Every sculpture is a still object. The only things that move are the wheel and the camera; **the animation is
     made by the light**.
   - That is the whole craft of cinema in one image: still frames, a turning mechanism, and light.
6. **The logo is the last frame of the animation** (T-CONCEPT-04). It is not placed: the film's own mechanism stops
   on it. The move and the reveal are one event (cinematic-ident rule 1).

## Precedent: what is borrowed and what is MICAF's
The 3D strobe zoetrope is a known device, with well-known works. The Director should know this before choosing D.
- **Precedents (sources in `references/SOURCES.md`, 4 Dec 2026):**
  - the Ghibli Museum's Totoro zoetrope (Mitaka);
  - Pixar's Toy Story Zoetrope (214 maquettes on a turntable, now shown by the Academy Museum);
  - John Edmark's spinning strobe-lit sculptures.
- **What we take:** the device itself (sculptures, a turntable, a strobe), as public as a dolly or a lens flare.
- **What we never take:** any character, layout, base or exhibition design of those works. Our wheel holds only the
  traced M.
- **What is MICAF's own:**
  - the logo's three traced pieces as the frames, each mounted on a plate of the M's own 3:2 block;
  - the heartbeat and the heart light through the cuts;
  - the film's frame rate as the strobe;
  - the wheel stopping on the logo, then the world-to-plate landing.
- **Netflix:** none of the N, the ribbon fold, Netflix red, vertical multicolour bars or "ta-dum". The colours are the
  M's own gradient.

---

## The heartbeat (the choreography inside the wheel)
- **Curve:** `beat(φ) = bump(φ/0.34) + 0.5·bump((φ − 0.38)/0.22)`, with `bump(u) = sin²(πu)` on [0, 1].
  - lub peaks at φ = 0.17 (fully open);
  - a near-close at φ ≈ 0.36;
  - dub peaks at φ ≈ 0.49 (half open);
  - closed from φ = 0.60 to 1.0.
- **Sculpture i holds phase (−i/24) mod 1.**
  - 12 of the 24 are closed (i = 0–9, and 15–16 at the near-close between lub and dub). The most open is i = 20.
- **The sculpture:**
  - the M's three traced pieces are pinned 0.04 (logo units) in front of a bronze plate of the M's block, with the
    heart between them;
  - one slender brass post carries each sculpture.
- **How the three traced pieces part** (`pose()` in `sb_d_wheel.py`; open distance 0.11 × the M's width at a = 1):
  - **Red pillar:** moves up-left, perpendicular to the upper slash, and turns 12° away from the centre.
  - **Orange pillar:** moves down-right, perpendicular to the lower slash, and turns 12° the other way.
  - **Bridge:** comes forward 0.15 W and rolls 25° about its own length. The rolled edge catches the light; this is
    the image on panel D01.
  - **Why this amount:** render 2 used 0.15 W and 35°, and its fully open M read as "red shards" (critic 1, D08). At
    0.11 W and 25° the open M stays an M. P2 tests the amount at normal speed.
- **The index jewel:**
  - one small warm light set into the turntable's rim between two spokes. It is the only thing on the wheel that is
    not repeated every 15°.
  - Under the strobe everything else stands still while the jewel races round once a second, the way the strobe dots on
    a record platter show its speed. It is the cue that the wheel never stopped (critic 1's most important problem).
- **Under the strobe (why it works; geometry, not a claim about the render):**
  - At frame f the sculpture at the front is i = (−f) mod 24, so the front M's phase is f/24 mod 1. It beats once a
    second, on the second.
  - Every other slot also beats once a second, offset by its place on the ring. The most open M therefore runs round
    the wheel once a second: **the heartbeat circles** (panel D06).
- **Proposed for the motion proof (not in the board):** offset the pieces' clocks (T-ANIM-02 overlapping action). The
  red pillar leads by one frame and the orange pillar follows one frame late, so the M opens like a muscle, not a
  hinge.

## Beat sheet (theatrical 18.0 s, 432 frames at 24 fps)
| Act | Time | Frames | Panel | What happens |
|---|---|---|---|---|
| I · STILLNESS | 0.0–0.4 s | f1–10 | — | Black. Room tone. |
| | 0.4–2.0 s | f11–48 | **D01** | Macro (100 mm, f/2) on one frozen sculpture mid-breath. A rim of warm light draws the Bridge's rolled edge first, then its face (T-LIGHT-05). Behind the parting pieces, the heart glows on the bronze plate. |
| | 2.0–3.6 s | f49–86 | **D02** | One eased pull-back on distance (T-CAM-03), 100 → 24 mm, low and looking up. It reveals 24 frozen sculptures on a black lacquered turntable, and above them the ring of light. A brass rim and 24 brass spokes, one per frame. |
| | 3.6–4.8 s | f87–115 | **D03** | The pull-back continues while the lens lengthens to 85 mm (a slow dolly-zoom): the ring flattens into a strip. Five Ms in a row (sculptures 16–20), closed → open, like frames on a film strip, in soft warm light. **The camera now holds until 7.2 s.** |
| II · IT LIVES | 4.8–6.0 s | f116–144 | **D04** | The same frame. The turntable spins up to one revolution a second (ease-in); in steady light the row smears (180° shutter). The brass catches travelling glints (T-LIGHT-06). |
| | **6.0–7.2 s** | **f145–172** | **D05** | **THE STROBE LOCKS.** The same frame again. The ring light hardens to a short white flash on every frame, and in one frame the smear snaps into the same row of sharp Ms: the wheel seems to stop, and every M breathes. Below, the index jewel keeps racing round. *This is the moment of wonder: same frame, before and after.* |
| | 7.2–9.0 s | f173–216 | **D06** | The camera rises high in front of the wheel (z 7 m, looking down 37°): the ring of light that makes it live comes into frame, and the heartbeat circles below, sculpture to sculpture, once a second. |
| | 9.0–10.4 s | f217–250 | **D07** | A descending spiral from the right toward the front of the wheel, the gate. The beat keeps circling. |
| III · ONE FRAME | 10.4–11.6 s | f251–279 | **D08** | In the gate, front and centre, the M opens; its heart floods the bronze behind it; it closes. Under the strobe this is a new sculpture every frame, seen as one M. The camera slows. |
| | 11.6–12.9 s | f279–311 | **D09** | **THE LIGHT LETS GO.** The strobe stops; in steady light the wheel is a smear again. It decelerates, the smear resolves, and it comes to rest. |
| | 12.9–13.6 s | f311–327 | **D10** | It stops with one closed M in the gate, already at the size and place of the logo (the lock-up camera scaled onto the sculpture). The other 23 fall dark. That M's heart beats once more, and it is still. |
| IV · THE NAME | 13.1–14.3 s | f316–344 | **D11** | World to plate (T-EDIT-08): the turntable and ring fade to black. The M's lit faces settle into the flat mark at the lock-up framing. MICAF STUDIOS fades in under it, fully readable at **14.3 s (79 % of the film)**. |
| | 14.3–17.0 s | f344–409 | — | Hold, **2.7 s**. A living hold (T-HOLD-01): the M's own light swells about 15 % and back, once, like a breath. Nothing else moves. |
| | 17.0–18.0 s | f409–432 | **D12** | Exit: the name leaves first (17.0–17.5 s), then the M's light (17.2–18.0 s). The last frame is black. |

**Against the measured ident norms** (`cinematic-ident` skill; these describe that skill's 14-ident study and are not
laws):
- **Name fully readable:** at 79 % of the film. The study's long idents (15–17 s) reach it at 74–80 %.
- **Hold:** 2.7 s, inside the study's 2.2–3.9 s.
- **Exit:** 1.0 s, inside the study's 0.3–1.55 s.
- **Type:** it starts within 0.2 s of the stop, strictly after the camera lands (T-EDIT-01).
- **Key:** dark, like six of the study's eleven lock-ups (mean luma under 20/255). The A9 lock-up measured 15.5/255.

**Sting, about 5 s (mark-first):**
- open on the wheel already living under the strobe (2.0 s);
- the light lets go and the wheel stops on the M (1.5 s);
- world to plate, with a short name (1.5 s).

**Bumper, 2 s:** the strobe lock (one beat), then the stop on the lock-up.

## The camera (one unbroken take, then one hidden join)
The camera never cuts. It performs one continuous move. The lens animates with the move, and
`STORYBOARD_D_PLAN.png` draws the top view from the panels' real coordinates.
1. A macro.
2. One pull-back (low, the ring above), whose lens lengthens into a strip.
3. **A hold** (still → smear → lock, all in one frame).
4. One rise, high in front of the wheel, looking down 37°.
5. One descending spiral to the gate (50 mm, 2.4 m from the front sculpture).
6. **The stop, framed as the logo:** while the wheel slows, the camera eases straight back to 8.5 m from the front sculpture
   and the lens lengthens from 50 to 135 mm (the lock-up lens scaled onto the sculpture). The closed M shrinks only from
   about 37 % to 26 % of the frame width (computed from the panel cameras; D10's 26 % is also measured on the panel) while the ring behind it flattens and falls dark: a slow dolly-zoom that
   turns the world into the plate before the join.
   - This is the path's one reversal (in to the gate, then back on the same axis). It rides the deceleration, so the
     camera and the wheel come to rest together. P4 has to show that it reads as a settle, not a retreat.

Render 2's path went out and back twice (D03 far, D04 near, D06 up 9 m, D07 down 10 m). The critic called it a yo-yo,
and the coordinates confirm it.
- **The wheel leads.** While the wheel spins up and locks (D03–D05), the camera holds, so the motion belongs to the
  wheel and the illusion has a before and an after in the same frame. When the camera moves (D06–D07), the wheel looks
  still under the strobe.
- **The landing** is frontal, level and on a long lens, so the 3D sculpture's silhouette flattens toward the 2D
  artwork. The only join is the world-to-plate dissolve inside the stop (T-EDIT-08). It hides inside an event, as the
  study's idents do (T-EDIT-05).
- **D10 is framed exactly as the lock-up.** The A9 lock-up camera is scaled by the sculpture's scale onto the
  sculpture, so D10 and D11 put the mark on the same pixels and the world-to-plate swap needs no move (critic 1 found
  the render 2 mismatch).

## Light (each source has one job)
| Light | Job | On the board |
|---|---|---|
| **Rim** (warm area light, behind and high) | draws edges first; the first light in the film | 600 W at (0, 7, 6.5) |
| **The ring halo** (the strobe) | the projector's lamp. Steady and soft in Act I, short and white under the strobe, off at the stop | emission #FFF0DC |
| **Top spot** | the stage pool on the turntable; the brass glints | 1500 W, 62° cone |
| **24 hearts** (warm point lights between each M and its plate) | life through the cuts, pooling on the bronze, brighter as each M opens (T-LIGHT-08, light at the focal point) | #FFC27A, energy 0.25 + 4.0·open |
| **Hero spot** | the last frame's light: one M kept, the world let go | 400 W, 11° |
| **The index jewel** (a warm light in the turntable rim) | the one thing that betrays the wheel's speed under the strobe | emission #FFE6C4 |
| **Haze** | lets the halo and the spot read as light in air | density 0.0025 |

**Colour script:**
1. black;
2. a gold rim;
3. the brand gradient (#E62226 → #FE8F40) on lacquered faces;
4. a white strobe;
5. one warm heart;
6. the flat brand colours on black.

No cool hues anywhere.

## Sound sync points (for a composer or a code-synth temp; this studio has no audio evidence)
| Event | Theatrical | What it could be (proposal) |
|---|---|---|
| First light (rim) | f11 (0.42 s) | a breath, a glass shimmer |
| The pull-back reveals the wheel | f49–86 | a low swell, room tone opening up |
| The wheel engages | f116 (4.8 s) | one deep mechanical click, then the purr of a bearing rising |
| **STROBE LOCK** | **f145 (6.0 s)** | **the purr locks into a pitched hum; the first heartbeat, "lub-dub"** |
| Heartbeats | f145, 169, 193, 217, 241, 265 (every whole second); the dub about 0.38 s later | the front M's beat. Sound follows the sculpture in the "gate" (front centre) |
| The light lets go | f279 (11.6 s) | the hum drops; the mechanism winds down (ritardando) |
| The stop | f311 (12.9 s) | a soft mechanical seat |
| **The last heartbeat** | about f318 (13.2 s) | **lub-dub, alone: the sonic logo** |
| The name | f316–344 | a warm resolve under the last beat |
| Last light out | f432 | — |

The last heartbeat could become MICAF's sonic logo: two soft beats, a recognisable rhythm that is not Netflix's.
- Route: the Director's choice, as for A.
  - (a) a code-synth temp with the `soundtrack` skill (free);
  - (b) a composer;
  - (c) paid generation, only with recorded authorisation.

## Variant system (per-title wheels)
The wheel, the ring, the strobe, the stop and the lock-up never change. **Only the 24 sculptures change**: any one-second
animation of the M can be loaded into the wheel.
- a thriller: the M shatters and re-forms;
- a romance: its pieces drift apart like petals and return;
- an animated film: the M bounces;
- a documentary: it turns slowly like a page.

Each film's ident is that film's one second of the M, stopped on the logo. This needs the Director's decision (D-D8).

---

## Risks (what could make D fail)
1. **Photosensitivity.**
   - A real 24 Hz flicker over the whole frame would fail broadcast flash rules: the Harding/PSE test, and the
     three-flashes-a-second limit in Ofcom's guidance (cited from general knowledge, not fetched this session).
   - **Design:** the strobe is never seen flickering. Each film frame catches one flash, so on screen the halo simply
     hardens and the smear snaps sharp. The lock is shown by sharpness, not by flashing.
   - Any "flicker as it syncs" is ruled out. A flash test is needed before broadcast.
2. **The illusion is frame-exact.**
   - It needs exactly 15° of turn per frame and a short shutter while the strobe is on.
   - Platform frame-rate conversion breaks the lock; 24 → 30 fps by repeated frames makes the wheel judder.
   - **Plan:** render native masters per delivery rate (the wheel turns one slot per frame at any rate).
3. **The beat may be too fast or too subtle.** 60 bpm at 0.11 W of opening is a guess. The motion proof (P1) answers
   it at normal speed.
4. **The device could read as a museum display or a toy instead of cinema.**
   - INFERRED mitigation: macro lenses, haze, lacquer and brass, and a camera that performs.
   - Scale is a decision (D-D2). At one revolution a second, a 7 m wheel's rim moves at 85 km/h and reads violent; a
     0.7 m wheel's rim moves at 8 km/h and reads precise (derived).
5. **Identity at the landing.** The closed sculpture must match the logo (silhouette ≥ 0.99, as A9's 0.9926). If
   perspective spoils it, the flat plate takes over inside the dissolve.
6. **Render cost.**
   - The scene has 24 sculptures × 3 pieces, 24 plates, 24 point lights and haze.
   - MEASURED on this Mac (Cycles CPU, 960×400, 64 samples): 51–69 s per 3D panel; the first panel took 143 s with
     the scene build. Per-panel times are in `panels_d/panels.json`.
   - 432 frames at that cost would take about 7–8 h (derived). The motion stage at 480×270 is far cheaper. A cost test
     comes before any look-dev.
7. **Precedent.** See "Precedent" above. The device is public; the works are not, and we copy none of them.
8. **Found and fixed on the board (VERIFIED):**
   - The first render's one-sided Ms showed the far side of the ring from behind: mirrored, with the slash reversed
     and the gradient running orange → red. A mirrored M reads close to an N.
   - Two Ms back to back read correctly but tangled when open (test).
   - The plate solves both: the back is a clean frame.
   - Evidence: `review_d/evidence/`; lesson `2026-12-04-a-one-sided-3d-logo-on-a-ring…`.

## Review: critic 1 → board render 3 (4 Dec 2026)
A zero-context critic read board render 2 (`review_d/critic_1.md`, evidence, not approval).
- **Its most important problem:** the moment of wonder would read as "the wheel stopped and the Ms animate", and
  D05 nearly repeated D02 and D03.
- **Render 3's answers** (each checked on the new panels):
  - **D03–D05 are one held 85 mm frame:** soft and still, then the smear, then the hard lock.
    - D05 is three frames later than D03, so the same places hold other instants. OBSERVED: the centre M is closed in
      D05 and parting in D03.
    - The index jewel shows on the far rim in D05.
    - MEASURED, D03 → D05: blue/red 0.40 → 0.51; mean luma 37.6 → 38.8.
  - **Opening 0.11 W, roll 25°.** OBSERVED: D08's open M still reads as one M in three parts.
  - **One post per sculpture.**
  - **The camera path** is one pull-back, a hold, a rise (D06 OBSERVED as high above, with the ring in frame), a
    descent and the stop.
  - **D10 matches D11.** MEASURED: the same mark bounds, x 354–605 and y 76–242 px at 960×400, mask IoU 0.996.
    Render 2 was about 235 against 156 px.
- **Still open:**
  - OBSERVED: D01's brightest point is still the heart glimpsed through the cut, not the edge.
  - D09 remains the busiest frame (two large blurred Ms).
  - The path keeps one reversal (the stop).

### Critic 2 → render 3 (4 Dec 2026)
A second zero-context critic read render 3 (`review_d/critic_2.md`).
- **It confirmed the improvements:**
  - the spin, smear and lock now happen in one held frame;
  - D10 resolves exactly into the logo (its strongest image).
- **Its most important problem:** the wonder rests on a small change (0.11 W, about a third of each beat), seen for
  only about 1.2 s before the camera leaves, and the strobe itself is invisible. The audience may read "the wheel
  stopped" rather than "spinning yet alive".
- **Checked:**
  - D06 is high in front of the wheel, not above it (now corrected);
  - the heartbeat wave travels at the wheel's own speed, as in every zoetrope (VERIFIED by arithmetic);
  - D11's mark is 5 % brighter than D10's (MEASURED).
- **Answered now by proof P1b (below);** the board changes it suggests are D-D9.

## Proof P1: the motion sketch (4 Dec 2026, board render 3)
`sketch_d/strobe_lock_sketch.mp4` (6 s, 768×320, 24 fps): 24 rendered frames in steady light at full speed, then 48 under
the strobe, each part looped twice. Fixed 35 mm camera at a three-quarter angle; 384×160, 32 samples.
`sketch_d/SKETCH_FRAMES.png` shows consecutive frames; the numbers are in `sketch_d/sketch_qc.json`
(`scripts/sb_d_sketch_qc.py`, luma on 8-bit frames).
- **MEASURED (the strobe lock):**
  - frame f and frame f + 24 are pixel-identical: LOOP_MAD_24 = 0.0 (max 0.0). The wheel's look repeats exactly
    every second;
  - between consecutive strobe frames, 5.0 % of pixels change by more than 8/255 (mean 2.105 levels). OBSERVED in the
    sheet: they are the M pieces, the heart lights and the jewel. Posts, plates, spokes and rim stay where they were.
- **OBSERVED:** under the strobe every M opens and closes in place, the beat runs round the ring, and the index jewel
  steps round the rim (15° a frame). In steady light the ring is one continuous smear with the hearts as points.
- **VERIFIED, and a design finding:** at 24 fps, **the camera is already the stroboscope.**
  - In steady light at exactly 15° a frame, consecutive frames differ by a mean of only 1.451 levels (3.1 % of
    pixels). The smeared band does not travel; only the jewel's streak moves.
  - So, in the film:
    - the wheel reads as turning only while its speed differs from the lock (the spin-up, D04, and the slow-down,
      D09), and through the jewel;
    - at lock speed the 24 fps camera freezes the wheel on its own;
    - what the strobe light changes on screen is **blur → sharp**, and the colour and hardness of the light. That
      change is the moment of wonder.
  - The spin-up will alias. Above 7.5° a frame the wheel's 24-fold pattern appears to slow, reverse and settle as the
    speed nears 15° a frame (the wagon-wheel effect), half-hidden by the blur. This is exactly what a real zoetrope does
    on film.
  - **Proposed answer:**
    - shape the spin-up so the apparent motion is a smooth deceleration into the lock, a "settling" the audience feels
      before the light hardens;
    - keep the jewel visible through it.
  - P5 must test this at normal speed.
- **MEASURED, a first look at flash safety (not P6):**
  - under the strobe, each frame's mean luma stays within 42.7–44.5 /255, and the largest frame-to-frame step is
    0.57;
  - the switch from steady light to strobe is a +2.2 step.
  - So the strobe never reaches the screen as flicker: every frame is lit by one flash. P6 still has to test the full
    blocking, including the light's spin-up and release.
- **Not shown by this sketch:** the spin-up and the held framing (P1b below shows both) and the release. This sketch
  is a fixed three-quarter view for legibility.

## Proof P1b: the board's own held frame at normal speed (4 Dec 2026, after critic 2)
`sketch_d/held_frame_sketch.mp4` (5.7 s, 768×320, 24 fps): the D03–D05 camera (85 mm f/2).
- **What it shows, in order:**
  - 12 frames at rest in D03's soft warm light;
  - a 29-frame spin-up in steady light (180° shutter), whose speed eases in and out from 0 to 15° a frame (smoothstep);
  - 48 frames under the strobe in D05's light;
  - the strobe part plays twice.
- 384×160, 32 samples. Frames sheet `sketch_d/HELD_FRAMES.png`; numbers `sketch_d/held_qc.json`
  (`scripts/sb_d_held_qc.py`).
- **MEASURED** (8-bit luma; mean |difference| between consecutive frames):

  | Segment | Whole frame | Ms' band | Below the Ms (posts, floor, rim) |
  |---|---|---|---|
  | At rest | 0.0 | 0.0 | 0.0 |
  | Spin-up | 5.178 | | 1.761 |
  | Strobe | 1.63 | 3.352 | 1.002 |

  - Rest is exactly 0: the renders are deterministic, so any change is real.
  - Under the strobe, LOOP_MAD_24 = 0.015 (one turn later is identical to within rounding).
  - Mean luma is 38.4–40.49 under the strobe; the largest frame-to-frame step is 0.756; the step at the lock is
    -0.102. No flicker reaches the screen.
  - At the lock the Ms' band changes by 18.37 on average: the hard white light and the new instants.
- **OBSERVED in the frames sheet:**
  - the row smears more and more during the spin-up, and at full speed it is a static band;
  - at the lock, sharp Ms return to the same places;
  - over the next frames the opening travels left to right across the row, one place a frame (the wheel's own
    direction, as critic 2 inferred).
- **INFERRED:** the change under the strobe is concentrated in the Ms (3.4 in their band against 1.0 below). It is a
  wave through Ms that stay in place, not a turning wheel. Whether an audience reads it as "alive" or as "stopped and
  animating" is the Director's call, made by watching it at normal speed (critic 2's main problem).

## Proofs (cheapest first; all free, Blender CPU, under 1920×1080)
| ID | Question | How | Measure |
|---|---|---|---|
| P1 | Does the strobe lock read, and does every M breathe? | **Done (above):** 24 steady + 48 strobe frames at 384×160, fixed 35 mm camera | loop identity, changed-pixel share; the critic reads the frames sheet. **P1b done:** the held 85 mm frame with the spin-up. Still to do: a viewer at normal speed |
| P2 | How much opening reads at 60 bpm? | P1 at 0.10 / 0.15 / 0.20 W, side by side | critic at normal speed |
| P3 | Does the landing match the logo? | the closed hero through the landing lens | silhouette_compare ≥ 0.99 against the logo |
| P4 | Does the one-take camera flow? | clay blocking at 320×180 | camera_qc (kicks, ease, crossing time) |
| P5 | Spin-up, lock, release, stop: any pops? How does the spin-up alias as it nears 15°/frame (P1's finding)? | blocking at 320×180, motion blur switched by the strobe | video_motion, media_inspect |
| P6 | Is it flash-safe? | per-frame mean luma of P5 | flashes per second ≤ 3 (a simple luma-transition count) |

## Open decisions for the Director
- **D-D1:** develop D (and keep B on hold)?
- **D-D2:** scale: a precious tabletop object shot with macro lenses (recommended), or a monumental installation?
- **D-D3:** the gesture: the heartbeat (60 bpm, lub-dub), or another one-second gesture (a breath, a bow)?
- **D-D4:** the cuts at the lock-up: lit white by the heart (like the artwork on white), or dark (the field)?
- **D-D5:** the strobe: a visible ring of light (as boarded), or invisible (the light simply hardens)? P1 shows that
  at 24 fps the camera already freezes the wheel, so the ring is the motivation for the change of light, not the
  mechanism. Critic 1 asked for it in frame at the lock; the held 85 mm frame (D03–D05) does not include it.
- **D-D6:** lengths: 18 s theatrical, about 5 s sting, 2 s bumper?
- **D-D7:** sound: is the last heartbeat the sonic logo? Which route (a, b or c)?
- **D-D8:** the per-title wheel variant system?
- **D-D9:** the next board round, proposed after critic 2 (`review_d/critic_2.md`) and not built:
  - hold the lock to about 8.4 s;
  - one crane that bows over the front of the wheel and lands on the lock-up axis, with no reversal and no D07;
  - the gate on a 200 mm lens easing to 135 mm as the wheel stops;
  - D02 reframed;
  - a larger, cleaner gesture tested in P2.
