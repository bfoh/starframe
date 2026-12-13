# DIRECTION E · FIRST LIGHT: MICAF STUDIOS ident 01

4 Dec 2026. A new concept and storyboard, written at the Director's request: "give a totally new concept all together"
(after Direction D, when the box asked whether D should go forward and the answer was "Revise concept first").
Direction D is on hold as delivered (board render 3, proofs P1 and P1b); Direction B stays on hold (v04 render 2).
- **Status:** a proposal. Nothing here is approved, no gate is recorded, and no paid generation was used.
- **Board:** `STORYBOARD_E_1.png` (E01–E06), `STORYBOARD_E_2.png` (E07–E12), `STORYBOARD_E_PLAN.png` (the real field
  and cameras from above and from the side, the heat strips, the hue chart, the wave and the heat over time, the
  timeline), `STORYBOARD_E_OVERVIEW.png`.
- **Panels:** `panels_e/E01.png`–`E12.png`, 12 stills at 960×400 (2.40:1), 48 samples, Standard view.
  - Built in Blender 3.6 Cycles CPU from the traced logo by `scripts/sb_e_firstlight.py` (it imports `sb_build.py`'s
    trace: the M, its two cuts and the type are only scaled and placed).
  - The beams are drawn in 2D by `scripts/sb_e_beams.py` from each mirror's exact reflected ray, hidden by the
    render's own depth. A test with 3D ribbons (and 2,298 smaller mirrors) took up to 235 s per panel at a quarter of
    this size; without ribbons, about 11 s. Two things changed at once, so the ribbons are the suspected cause, not
    a verified one.
  - Every mirror, every panel's camera, time and state, and the heat curve are in `panels_e/panels.json`,
    `panels_e/field.json` and `panels_e/raw/*_beams.json`; the measurements are in `panels_e/measure.json`.
- **This is board render 2b**: render 2, made after critic 1, with E06–E07 re-rendered after critic 2 ("Render 2" and
  "Render 2b" below). Render 1 and render 2 as the critics saw them are kept in `review_e/render1/` and `review_e/render2/`.
- **Review:** `review_e/critic_1.md` (render 1) and `review_e/critic_2.md` (render 2), zero-context critics; evidence,
  not approval.

---

## The idea in one sentence
**Before dawn, a valley of mirrors lies face-down around a black stone. The sun clears the ridge, the mirrors turn
over in one wave and aim the first light at a dark metal M, and the M heats until it glows in its own colours. The
world goes dark; the burning M is MICAF STUDIOS.**

The one-sentence test (what a viewer should be able to say after one viewing): *"A field of mirrors caught the sunrise
and set the M on fire."*

## Why this, for MICAF (the deeper layers)
1. **Filmmaking is directing light.**
   - On every exterior set, crews bounce the sun with reflectors and mirror boards. E is that craft at the scale of a
     valley: 1,247 mirrors (MEASURED in the scene) directing one sunrise onto one subject.
   - A studio's ident should be about what a studio does. This one shows light being gathered, aimed and turned into
     an image.
2. **The field is an audience; the stele is the screen.**
   - A heliostat field is laid out like an amphitheatre: rings of seats around one stage (see the plan sheet's top
     view, drawn from the scene's real mirrors).
   - The mirrors sleep, wake, turn and all look at one point. That is what an audience does when the picture starts.
3. **The logo's gradient can be read as heat (the hue ends MEASURED; the rest is a design choice).**
   - The logo runs from red (hue 358.8°) to orange (24.9°), measured on the received artwork.
   - Black-body light (the colour of heated metal) passes through hues close to those ends on the way up: 800 K 0.0°,
     900 K 5.6°, 1,500 K 25.0° (CIE 1931 2° observer, sRGB; computed in `sb_e_sheets.py`).
   - What this does and does not show (critic 1, accepted): the ends agree; in the middle the logo stays near 0° for
     its first third while black-body light climbs steadily, about 8–10° apart at the widest; and brightness and
     saturation differ (metal at 850 K is a dull glow, the logo's red is bright). The scene's heat ramp uses the brand
     stops as its temperature scale, so the strips cannot prove the claim; they show the design.
   - So the M is not coloured in: it is heated, its hot side (more mirrors aim at the right) is the logo's orange and
     its cooler side the logo's red, and the heat is carried by brightness as well as hue (render 2: dark metal first,
     a dim kindling, the M's emission scaled 0.3 → 0.55 → 1.6 from E06 to E07 to E08, the cuts black until they flare).
4. **The cuts burn white.**
   - In hot metal, a crack or cavity glows brighter than the face around it: a cavity traps its own light and radiates
     closer to an ideal black body (cavity radiation).
   - The logo's two white cuts become the two hottest places on the M. The last 6 % of the mirrors to lock aim into
     the cuts, so they flare last, one then the other.
5. **First light, and a stone that waits for it.**
   - The stele echoes the Benben of Heliopolis: in the creation myth, the mound where the first sunrise fell, and the
     prototype of the obelisk's capstone, which was sometimes covered in gold or electrum to catch the first rays
     (search-result summaries, `references/SOURCES.md` F4; INFERRED as a theme, not a claim the audience must know).
   - A film studio is a place where light is made to tell stories. An ident about the very first light of a day is an
     ident about the first frame.
6. **An African dawn (INFERRED from the Director's sound).**
   - The kept soundtrack (`library/sound/micaf_sound`) is African drum and trumpet. A desert sunrise suits it.
   - Ouarzazate in Morocco holds both Atlas Studios (founded 1983) and the Noor solar complex, whose Noor III tower is
     ringed by about 7,400 heliostats (search-result summaries, F1 and F3). That is inspiration for the setting only:
     nothing of either place is reproduced, and the setting is decision D-E2.
7. **The logo is the last frame of an action** (T-CONCEPT-04), and the world-to-plate is the exposure (T-EDIT-08).
   - The M is in the world from the first frame of shot 3, at its size and place. When the camera stops down for the
     white-hot metal, everything else falls below black, and what is left is the artwork, with no join and no swap.

## Precedent: what is borrowed and what is MICAF's
- **Precedents (sources in `references/SOURCES.md`, 4 Dec 2026):**
  - solar-tower photography: beams made visible by dust converging on a tower (PS10 near Seville, F2);
  - Noor III as a place (F1).
- **What we take:** the device (mirrors aiming the sun at one point) and the photographic look of visible beams. Both
  are physics and public infrastructure.
- **What we never take:** any real plant's layout, tower, receiver or branding. There is no tower: the target is a
  stone stele holding the traced M.
- **What is MICAF's own:**
  - the M as the receiver, heated into its own gradient (the gradient measured as heat);
  - the cuts as cavities that burn white;
  - the wave of mirrors turning over, timed to the M's construction (face first, cuts last);
  - the reverse shot from the M;
  - the stop-down to the lock-up.
- **A search for an ident built on a heliostat field found none** (F5; one search, not proof).
- **Netflix:** none of the N, the ribbon fold, Netflix red, vertical multicolour bars or "ta-dum".
- **Summit (from the cinematic-ident study):** a sun on a ridge recalls Summit's sun in the saddle of its peak. E's
  sun is never at the mark: it sits behind the camera from the M's point of view, and the light reaches the M only by
  the mirrors. Keep the sun away from any notch in the ridge.

## The physics that keeps it honest, and where it is stylised
| | What the board does | Label |
|---|---|---|
| Aim | Each mirror's face bisects the sun and its target (law of reflection). Worst miss over 1,247 mirrors: 0.159 mm. | MEASURED (`aim_check`) |
| Why face-down | Aimed, a mirror here is only about 7° off face-up, because the sun is behind the field and the crown ahead. A face-up stow would barely move, so the mirrors sleep face-down and turn over (about 173°). | stylised (a design choice; not a claim about real heliostats) |
| Turn speed | 2.0 s per mirror, min-jerk; the first mirror starts at 2.1 s, the last starts 7.2 s later and locks at 11.3 s. Real heliostats move far slower. | stylised (time compressed) |
| Beams | Each beam lies on the mirror's exact reflected ray and is hidden where the render's depth is nearer. Width, brightness and the strength spread are designed. In shot 3 only each beam's last 30 m before the M is drawn, as thin threads (a beam from a mirror behind the camera passes under the lens and would sweep the whole lower frame). | geometry MEASURED, look designed |
| A thousand suns (E05) | From the M, a mirror shows the sun only if it is aimed within a few metres of the viewpoint, so the far field blazes in a pattern. That is the renderer's own reflection of the sun lamp. | rendered |
| The heat | Concentrated sunlight could not heat a sculpture this fast; the heat follows a designed lag curve (the red line on the plan sheet). | designed |
| The flash (E02) | **Posed.** The hero mirror is set to the one normal that reflects the sun into E02's lens (63.6° up, azimuth −21°). On its real turn it hinges in the plane x = 0 (azimuth −90°), and E02's lens stands 2.5 m aside, 8.5° off that plane, so the real turn never hits it. With the lens moved into the plane at the same height (17 m from the mirror), the sun's reflection reaches it at t = 3.86 s, sweeping at 60°/s. At 3.5 s the reflection points 69° up, so a 3.5 s flash needs the lens about 19 m up and 6 m toward the stele. | the numbers MEASURED (computed from the scene's mount and sun); the pose is a cheat for the still |
| Flash length | A flat mirror shows the sun's image while that image crosses its face: about 3.2 m of mirror seen from 17 m, at 60°/s, gives roughly 0.18 s (about 4 frames). | INFERRED estimate; P1 measures it |

## The choreography: three shots
- **Shot 1 (0–7.0 s), one take, the field wakes.**
  - E01 (1.2 s): an 85 mm lens 4 m up, inside the outer rings, looking out past rows of face-down mirrors (their bronze
    backs, out of focus in front, f/2.8) to the sun's first edge on the horizon (the sun 0.25° up).
  - E02 (3.5 s): the camera has risen to 8.5 m; below it the first mirror is turning over, and for an instant it throws
    the sun into the lens. (Posed in the still; see the physics table for what the real turn needs.)
  - E03 (4.9 s): the camera turns to follow that mirror's beam as it swings up toward the stele, and rises to 16 m;
    the wave runs away from us, a beam swinging up from every mirror as it turns.
  - E04 (6.6 s): still rising (26 m), the camera drifts 40 m aside, and the beams make a fan converging on the dark M at
    the stele's pointed crown.
- **Cut on a beat to shot 2 (7.0–8.0 s): the reverse shot from beside the M (E05).**
  - A 20 mm lens on the M's own face, 0.9 m out, looking down the beams at the field. Every mirror aimed near this
    point holds the sun: the far rings, already locked, blaze in a band; the near rings are still turning. Exposed
    3 EV down. (A first render-2 try stood the lens at the stele's edge: the edge was black on a black sky and gave no
    cue, and few mirrors aimed near it, so only one or two held the sun. Re-rendered before review.)
  - One second only. It is the film's emotional centre: the audience (the field) looks at the screen (the M).
- **Cut on a beat to shot 3 (8.0–18.0 s), one take, the heat and the name.**
  - E06 (8.2 s): close and face on at 35 mm, f/2.8: the dark metal M in the light, the cuts black, and a first dull
    ember at its right edge, where about twice as many mirrors aim as at its left (MEASURED, 262 vs 125 per fifth).
  - E06 → E09: the camera pulls back along the axis for 4.0 s (a sine ease on distance; the study's long pull-backs
    take 3.7–4.3 s), lengthening the lens from 35 to 85 mm. At 9.4 s (E07) the M runs from dark metal at its left edge
    through red to orange at its right, and it gets brighter as it heats; by 11.0 s (E08) the whole face is the logo's
    gradient and the two cuts flare white, one then the other. Faint beams are drawn in E08–E09 only (see Render 2b).
  - At 12.0 s it lands on the lock-up framing, the same framing as A9 and D11, and stops down. The world and the beams
    fall to black; the M is alone (E10); the name fades in (E11); the hold; the exit, in which the M cools from its
    cooler left edge to black (E12).

## Beat sheet (theatrical 18.0 s, 432 frames at 24 fps)
Frames here count from 0; the board's f-numbers count from 1.

| Time | Frame | Beat | Panel |
|---|---|---|---|
| 0.0–0.6 | 0–14 | black; the pre-dawn field fades up | — |
| 1.2 | 29 | before dawn: the sleeping field, the sun's first edge | E01 |
| 2.1 | 50 | the first mirror starts to turn | — |
| 3.5 | 84 | the first flash (on a beat) | E02 |
| 4.9 | 118 | the camera follows the beam; the wave runs away from us | E03 |
| 6.6 | 158 | the fan of beams converges on the crown | E04 |
| 7.0 | 168 | **CUT** to the reverse shot from beside the M | — |
| 7.6 | 182 | a thousand suns | E05 |
| 8.0 | 192 | **CUT** close on the M; the pull-back begins | — |
| 8.2 | 197 | the dark M, face on; kindling at the right edge | E06 |
| 9.4 | 226 | the gradient forming: dark, red, orange | E07 |
| 10.59 / 10.98 | 254 / 263 | the M's upper and lower cuts flare white (median lock of their mirrors) | E08 (11.0) |
| 11.3 | 271 | the last mirror locks | — |
| 12.0 | 288 | the camera lands on the lock-up and stops down (12.0–13.0) | E09 (12.4) |
| 13.2 | 317 | the M alone, in the brand colours | E10 |
| 13.2–14.3 | | the name fades in | — |
| 14.3 | 343 | MICAF STUDIOS fully readable (79 % of the film) | E11 |
| 14.3–17.0 | | hold, 2.7 s (the study's complete idents hold 2.2–3.9 s) | — |
| 17.0–18.0 | 408–432 | exit: the name leaves first, then the M cools left to right to black | E12 (17.5) |

## Light and colour
- **One key, one source.** The sun is the only light in the world, 1° above the ridge, behind the field. Everything
  bright in the film is the sun, direct or reflected: the rim on a bronze back (E01), the flash (E02), the beams
  (E03–E04), the thousand suns (E05), and finally the heat it puts into the M.
- **Colour script.** Pre-dawn indigo and a thin orange horizon (Act I) → warm beams over a dark field (Act II) → the
  red-to-orange of the M against a black stele (Act III) → the brand colours on black (Act IV). The whole film is
  graded toward the logo's own hues, so the hand-over to the flat artwork needs no hue change (T-GRADE-01).
- **The heat.** `T = (850 + 650·x)·g` (x: 0 at the M's left, 1 at its right), with g rising from 0.5 to 1.0 between
  7.4 and 10.6 s. The ramp runs black → dark red (#2A0303 at 700 K, #8E0F1A at 790 K) → **the brand ramp's own stops**
  between 850 and 1,500 K → pale gold → white for the cuts (2,200 K).
  - Early on, the temperature carries a texture (the metal heats unevenly: amplitude 6 % in E06, 4 % in E07,
    1.5 % in E08). It is zero from the lock-up on, so the gradient there is exactly the brand's.
  - Brightness carries the heat as well as hue: the M's emission is scaled 0.3 in E06 (a dull ember), 0.55 in E07
    (dark to red to orange), 1.6 in E08 (white-hot spill), then follows the exposure from E09 on.
  - The cuts are cavities: they stay dark (700 K × g) until their own mirrors' median lock (upper 10.59 s, lower
    10.98 s), then flare to 2,200 K. At the exit the M cools by 32 % from its cooler left edge (17.0–18.0 s).
- **The stop-down.** The M's emission is scaled by 2^(−exposure) while the world is not. At −10 EV the M shows the
  brand's sRGB values and the world is black. The glare threshold follows the exposure, and glare is off at the
  lock-up.

## Sound sync points (for a composer, the kept soundtrack, or a code-synth temp)
This studio has no audio evidence from the ident study. The kept soundtrack `library/sound/micaf_sound` (kept, not
approved) is 120 BPM in 4/4: a beat every 0.5 s and a bar every 2.0 s.
| Event | Time | Nearest beat of the kept track | Sound |
|---|---|---|---|
| first light fades up | 0.0 | bar 1 | a low breath, no attack |
| the first mirror turns | 2.1 | 2.0 (bar 2, +0.1 s) | one soft drum touch |
| first flash | 3.5 | 3.5 (a beat) | the first bright hit |
| the wave | 3.8–7.0 | beats | the drum pattern builds, one tick per row of mirrors |
| cut to the M's view | 7.0 | 7.0 (a beat) | a break: the drums stop |
| cut to the M | 8.0 | 8.0 (bar 5) | the drums return |
| the M's two cuts flare | 10.59 / 10.98 | 10.5 / 11.0 | two hits, "one, two" |
| landing and stop-down | 12.0 | 12.0 (bar 7) | the trumpet's long note |
| name readable | 14.3 | 14.0 (bar 8) | the resolving chord |
| exit | 17.0–18.0 | bar 9 | the decay |
The board puts the first flash at 3.5 s; the motion proof must place the lens where the hero mirror's real turn sends
the sun at that moment (physics table). Every cut lands on a beat (soundtrack skill: cuts on downbeats; mark them
with harmony, not volume).

## Variants and cut-downs
- **Per-title variants** keep the field and change the hour: a dawn (this board), a dusk, or a moonlit field for a
  dark title. The brand colours are safe in every variant, because the colour comes from the heat ramp, whose stops
  at full heat are the brand's.
- **Cut-downs.** A 6 s sting: shot 3 from 8.0 s, shortened (kindling, pull-back, stop-down, name). A 10 s version:
  E03–E05, then shot 3.

## Render 2: what changed after critic 1
Critic 1's notes (`review_e/critic_1.md`) are evidence, not instructions; each answer below is a design decision
made for the board, open to the Director.
| Critic 1 (render 1) | Render 2 |
|---|---|
| E01–E02 show no mirrors or field; E01 reads as a sunset over water; the whole sun is up | E01 is shot from inside the outer rings at 85 mm, across face-down bronze backs, with only the sun's first edge (0.25° up); E02 looks down on the turning mirror with the field around it |
| E01 → E02 → E03 camera turn not drawn; the side view shows a hook | the camera turns to follow the first mirror's beam as it swings toward the stele; the side view draws each shot's path |
| E03 reads as a searchlight burst from the tower; the M too small | E03 rises toward the stele with the wave running away from us (unchanged idea); the stele now has a pointed crown (it was read as a tower) |
| E04: the M is not readable; the stele reads as a bridge pylon | E04 is higher and further aside, framed on the crown; the dark M is in the frame |
| E05: no point-of-view cue; the sun lost among its reflections | the lens is on the M's own face, looking out along the beams, so the locked far rings blaze in a band (the cue is the light itself: everything is aimed at us); −3 EV and less glare. Whether the sun still reads as the source is for critic 2 |
| E06 reads as a red painted wall; the M is never seen dark | E06 at 35 mm: dark metal with a dim red kindling at its right edge, cuts black (no beams show this close: the near fade) |
| The heat reads as a fill: hue changes at near-constant brightness | the emission rises 0.15 → 0.7 → 1.6 through E06–E08 (a first render-2 pass at 0.5 → 1.8 → 2.6 still read as a red wall in E06 and clipped to salmon in E07); uneven heating texture; the cuts stay dark until they flare |
| The beams vanish at the cut to shot 3, so the heat has no visible cause | thin beams run into the M in E07–E09 (only their last 30 m are drawn) and fall to black with the world; E06 is too close for them to show |
| The hue chart supports only a narrow claim | accepted; the claim is narrowed in "Why this" (layer 3) |
| The plan's heat curve does not show the exit cooling; the E12 caption is confusing | the curve now cools from 17.0 s; E12 says "cools from its cooler left edge to the right" |
| Solar-plant risk: tower plus plate, one-sided field | open: the field must be on the sun's side for the geometry, so it stays one-sided; the stele has a pointed crown and no receiver; still a risk (Risks 1) |
| E09 and E10 are nearly the same frame | kept: E09 is the landing with the world still faintly there, E10 the M alone; whether to merge them is part of D-E6 |

## Render 2b: what changed after critic 2
Critic 2 (`review_e/critic_2.md`) read board render 2 as it is frozen in `review_e/render2/`. Its single most important
problem: "The heat, which is the whole idea, is never seen". After it, E06 and E07 were re-rendered (board render 2b,
the sheets delivered). Render 2b has not been reviewed by a critic.
| Critic 2 (render 2) | Render 2b, or open |
|---|---|
| No panel shows the M partly heated; E07 already looks like the finished logo; the M is never seen dark | E06 (8.2 s) is face on: the dark metal M in the light with a first ember at its right edge. E07 moved to 9.4 s: dark metal at the left edge, red, orange at the right. The finished gradient first appears in E08 |
| E06's subject cannot be read; the eye goes to a line at the frame edge | face on, the M reads (OBSERVED by me, not by a critic) |
| Nothing shows why the right edge heats first | MEASURED: about twice as many mirrors aim at the M's right fifth as at its left (262 vs 125). Now on the plan sheet and in E06's caption. On screen the reason is still not visible: open |
| Shot-3 beams read as scratches or straw and do not enter the M | removed from E06–E07: seen near the axis, the beams' last metres cross the frame in every direction. Kept faint in E08–E09. **Open, and the main question for the motion proof:** how the arriving light reads in shot 3 (a side view through haze; the mirrors' sunlit patches on the metal; light on the stele) |
| E01 reads as benches or a solar-panel farm, not bronze mirrors | open (look-dev: the bronze backs). The brief's "macro across one mirror" is out of date: E01 is a long lens across rows |
| E02's disc reads as an orb, not a reflection; the real sun is cramped at the top | open; the pose is also not on the mirror's real turn (physics table). P1 |
| E03's lines continue past the stele, so the stele reads as the source | open: those are mirrors still turning, their beams sweeping the sky. P1 decides whether that reads at speed, or E03 shows only locked beams |
| E04 is near frontal; "swings out to the side" is not evident | open: the camera is 40 m off the axis at 26 m up; give it more swing in P1 |
| E05 is the strongest image, but could read as city lights; one blob is green | the green blob is real: one sun image clips to pale yellow-olive (core 255/255/219) where the others are pink-white; suspected cause, per-channel clipping in the Standard view; look-dev |
| E07–E11 read as a flat card: no metal surface, no light on the stele, even brightness | E06–E07 now show the metal and the uneven heat. The lock-up is flat by design (the brand's colours). Light thrown on the stele around the M is open (look-dev) |
| Solar-plant risk high (E01, E03, E04) | open (Risks 1). The critic's suggestion: make the stele and the M read as sculpture in shot 1 |
| E01 85 mm to E02 24 mm inside one shot; a 180° turn in 1.4 s may whip | open, P1 |
| About 2.4 s of readable name | by the timeline the name is readable from 14.3 s and leaves at 17.0 s, a 2.7 s hold (the critic read 16.7 by eye) |

Board-tool fix found on the way (VERIFIED, `lessons/entries/2026-12-04-2d-beam-lines-that-pass-near-the-lens-must-be-clipped-to-the.md`):
beams that pass near the lens were sampled along their whole off-screen projection, which printed them as dotted
speckle (a "carpet" in render-2 tests). Each beam is now clipped to the view frustum before it is sampled.

## What the board measures (`panels_e/measure.json`, board render 2b, 4 Dec 2026)
| ID | Check | Value |
|---|---|---|
| E-AIM | worst aim miss, law of reflection, 1,247 mirrors in 21 rings | 0.159 mm |
| E-ID-1 | lock-up M against D11 (the same lock-up framing at 960×400; pixels with max(RGB) > 40) | bounding boxes within 1 px; every D11 M pixel is lit in E11 (0 missing); 6,086 extra lit pixels, which are exactly the M's two cuts (`review_e/id_check_D11_E11.png`); IoU 0.857 because of them |
| E-ID-1 | type MICAF STUDIOS against D11 | IoU 0.965; bounding boxes within 1 px |
| E-ID-2 | colour inside the shared M mask, E10 / E11 against D11 | mean \|ΔRGB\| 2.85 / 2.86 codes; p99 120, but 571 of the 607 pixels over 60 lie within 2 px of the mask edge (anti-aliasing and the cuts' glow); 2 px inside the edge, mean 0.5, p99 3.0 |
| E-ID-2 | hue at the M's left and right ends (row 159) | E10 and E11 358.8° / 25.1°; D11 358.8° / 25.3°; brand ramp 358.8° / 24.9° |
| E-BLK | the world at the lock-up, outside the M and type (max channel) | E10 mean 1.3, p99 16; E11 mean 1.9, p99 22 (the M's glow) |
| E-BEAM | beams drawn, and the mean light the 2D pass adds (sRGB codes) | E03 98 (+13.3), E04 394 (+23.9), E08 1,247 (+9.3), E09 1,247 (+2.1); none drawn in E01, E05, E06, E07 (removed in render 2b) and E10–E12; E02 5 (+0.0) |
| E-COST | Cycles CPU, 960×400, 48 samples, `nice -n 19` | 46–144 s per panel, 894 s for 12; the 2D beam pass under 1 minute for all |

**The cuts are the one identity question.** On the received artwork the cuts are white, and A9 rendered them as white
light; D11 showed them black (negative space on a black field). E makes them white-hot (#FFF4E2), which is the
concept's point. Which is right on black is decision D-E8.

## Risks (what could make E fail)
1. **It could read as a solar-energy commercial.** Industrial heliostats, a tower, pipes, a corporate sunrise.
   - Mitigation: no tower or receiver, only a stone stele; bronze-backed mirrors; one sun, no blue sky; a mythic, not
     technical, tone. The critic was asked about this.
2. **The optics are stylised** (the flip speed, the beams' visibility, the heat's speed). Disclosed above; the
   one-sentence test does not depend on them.
3. **Photosensitivity.** The first flash (E02) and the field of suns (E05) are bright events. Keep the flash a single
   event, not a flicker, and check the motion proof against broadcast flash limits (the Harding/PSE test; not yet
   verified, SOURCES Z4).
4. **The flash is short and posed.** A real glint from a turning mirror lasts roughly 4 frames (INFERRED, physics
   table), and the board's E02 pose is not on the mirror's real turn. The motion proof must put the lens on the hero
   mirror's sweep plane at the height that gives 3.5 s, and decide whether 4 frames is enough or the mirror should
   ease through the angle (a designed dwell).
5. **Render cost.** 1,247 mirrors and volumetric haze render in 8–15 s per panel at 480×200 with 16 samples and
   46–144 s at 960×400 with 48. The 2D beam pass takes about 3–6 s per panel. A full motion render needs the beam pass per frame and must be gated (no
   final, nothing ≥ 1920×1080 without approval).
6. **The wave must read in motion.** The board shows instants. Whether a 7.5 s wave of 1,247 turning mirrors reads as
   one gesture, rather than as noise, is unproven: proof P1.
7. **Board quality.** These are 48-sample storyboard stills with no look-dev: no mirror wear, no ground detail, a
   simple sky.

## Proofs (cheapest first; all free, Blender CPU, under 1920×1080)
- **P1, the wave (shot 1, 7 s) at 384×160 and 24 fps,** every 2nd frame first. Does the wave read as one gesture? Do
  the beams swing as one motion? Put the lens on the hero mirror's sweep plane so the real turn makes the flash (no
  pose); measure its peak brightness and duration.
- **P2, the heat and the stop-down (shot 3, 10 s)** at the same size. Does the gradient arrive as heat? Does the world
  go to black without a visible join? Run `silhouette_compare` on the last frame against the master.
- **P3, the reverse shot (shot 2, 1 s):** does the cut read as the M's point of view?
- **P4, flash safety** on P1–P3.

## Open decisions for the Director
- **D-E1.** Does E go forward (instead of D, or B)?
- **D-E2.** The setting: an African desert at dawn (Ouarzazate as inspiration only), or a neutral desert?
- **D-E3.** Three shots with the reverse shot from the M (proposed), or one unbroken take without E05?
- **D-E4.** The M is black until it heats; it shows the brand colours only from about 10.6 s. Is a black M for the
  first ten seconds acceptable?
- **D-E5.** The mirrors' stylised turn (face-down to aimed in 2.0 s): accept, or slower?
- **D-E6.** The length (18.0 s theatrical) and the cut-downs (6 s and 10 s).
- **D-E7.** Sound: build on the kept 120 BPM track, or score E fresh?
- **D-E8.** On black, are the M's cuts white (the artwork, A9 and E) or black (D11)?
