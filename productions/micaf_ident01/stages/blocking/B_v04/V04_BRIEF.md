# MICAF ident 01, Direction B: blocking motion test v04, the brief

4 Dec 2026. The Director, in their own words:
- to "Build a B v04 with panes on black (no lit wall) to fix the tunnel wash?": **"Yes, employ the recently installed
  skills to build v04"**;
- then: **"make it more animatic. introduce the wow factor. make it captivating. make it elegant and extraordinarily
  amazing"**.

"More animatic" is read here as *more animated: more life and more motion on screen* (an open question, D-B9).
Everything below is a PROPOSAL for a blocking test. Nothing is approved.

## How the installed skills were used
The pack (`charlie947/motion-graphics-skills`, installed 4 Dec 2026) builds HTML/Three.js pieces. STARFRAME keeps all
3D in Blender (rules 4 and 6), so its methods were applied to the brief, the design and the checks, not its build route.

| Skill | What it gave v04 |
|---|---|
| `reference-to-motion` | The five-line breakdown of v03 (as the moves reference), below. |
| `motion-prompt-writer` | The brief's eight parts (the bar, format, the one rule, look, motion, never, before you finish, the scene). |
| `motion-brief-writer` | States with timings; targets kept apart from measured results; keep the earlier version (v03 stays reproducible). |
| `motion-effects` | "One object changing shape" (the M becomes a doorway); "a ghost of the start state" (the window frame); "stagger by a beat"; from Flowing paths: "the line is drawn by the pulse, it does not switch on" and "the nodes respond on arrival"; from Perspective shift: "every layer shares one vanishing point". |
| `title-sequence-3d` | "Cards that move in depth, not lines"; "one slow, steady dolly, no shake, no spins"; "check it at phone size"; "sound is not optional" (open: the blocking test is silent). |
| `brand-intake` | Not used: it writes a rule into CLAUDE.md, and STARFRAME's brand rules already live in `BRIEF.md` and CLAUDE.md. |
| the rest | Not relevant to this shot (charts, covers, reels, newsletters, explainers, launch films). |

## v03 as the moves reference (`reference-to-motion`, five lines)
- **Pace:** build 1 s, hold 0.9 s, a slow approach (0.7 m/s) for 1 s while the face dissolves, a 1.2 s acceleration,
  2.3 s of tunnel at 2.2 m/s, a 3 s deceleration, a 3 s hold on the lock-up.
- **Change:** the M's face dissolves into an outlined doorway; the camera passes through it; panes stream past; the
  far M grows until it is the lock-up. One unbroken move, no cuts.
- **Type:** MICAF STUDIOS fades in only after landing (unchanged).
- **Colour and light:** brand red to orange; a lit orange wall made the tunnel a flat wash (CONFIRMED in v03).
- **The one idea:** the mark opens, and you travel through it to the mark.

## The brief (`motion-prompt-writer`, eight parts, adapted to Blender)
1. **The bar:** a studio ident that holds up next to the best measured in `cinematic-ident`, elegant and captivating.
   If a beat would not hold a viewer's eye at normal speed, it is not done.
2. **Format:** 15.0 s, 360 frames at 24 fps, 432x180 (2.40:1) blocking, Cycles CPU, silent. Plays once (hold, no loop).
3. **The one rule:** one hero, the M, and one change: the M opens into a doorway, the corridor behind it lights up
   toward a second M, and the camera travels through to land on it.
4. **Look:** black ground; only brand colours (`SB.RAMP`, #E62226 to #FE8F40); no lit wall. The panes become **glass
   blades**: a translucent face with a lit outline in the same colour, so they read as objects with edges, not a wash.
   Colour by depth: red at the doorway, orange at the far end, spread over the whole corridor.
5. **Motion:** the camera is unchanged from v03 (one 30 mm lens, a straight frontal dive, no shake or roll). New: **the
   ignition**. As the face dissolves, the doorway is dark; then a wave of light runs from the doorway to the far M in
   about 1 s. Each blade's outline is drawn along its length as the wave passes (staggered), then its face fills. When
   the wave arrives, **the far M answers**: its outline lights first, then its face fills. A near layer of smaller blades
   just behind the doorway keeps the motion going after the window frame has passed.
6. **Never:** a lit wall or any full-frame wash; a fog ellipse; rounded shapes in this angular world (the window frame's
   cut tips get square caps); a pane in the line of sight to the far M; a change to the brand geometry or the lock-up;
   a camera shake, spin or cut.
7. **Before you finish:** render a still every second, judge each as a director, then again at 200 px wide (phone
   size); measure every aim on the frames (below) and send the frames to a zero-context critic.
8. **The scene:** an M on black opens into a dark doorway; lights race away down a corridor of glass blades and a
   second M lights up at the end; we dive through the doorway, blades streaming past from red to orange, and settle on
   the M as MICAF STUDIOS appears.

## States with timings (`motion-brief-writer`; targets, not results)
| State | Time | Target |
|---|---|---|
| Start | 0–1.9 s | Unchanged from v03 (build, readable hold; D-B1 open). |
| The doorway | 2.3–2.8 s | The face dissolves; the inside is black with the window frame lit. |
| The ignition | about 2.75–3.75 s | The wave runs from the doorway to the far M; every blade outlined, then filled. |
| The answer | about 3.75–4.7 s | The far M: its outline at about 3.75 s, its face full by about 4.7 s. |
| The dive | 3.3–7.0 s | Accelerate to 2.2 m/s through the doorway; near blades right after it; red to orange. |
| The landing and lock-up | 7.0–15 s | As v03. |

## What is measured (targets)
- The wash: the lit pixels' value spread at f140–148 well above v03's 16–17; a black share well above v03's.
- The drop after the window: the frame change at f111–116 much closer to f105–109 than v03's 84 % fall.
- Colour: the mean hue rising across the tunnel and the landing, not mostly in the first second.
- The window: the whole outline with alpha ≤ 0.5 still in frame for about 30 frames; the far M dark until the wave
  arrives, then lit; no pane in its corridor.
- No new camera kick; the lock-up identity unchanged from v03 (same pieces, same camera).
