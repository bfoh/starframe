# Proposed shot plan H02: "Surface → Monument → Revelation" (PROPOSAL; nothing built or rendered for it)

You asked to plan the choreography only once the compositions are approved. This is therefore a proposal for you to
react to. No camera spline exists, no animation was rendered, and nothing was sent to Seedance.

## Idea in one line
One unbroken shot. It starts in an abstract world of surface (A), discovers that the surface belongs to monuments
standing on a dusk plaza (B), and ends when the light changes from nature to theatre and the word is revealed (C). The
story is told by **light**, not by a pullback.

This answers your note that H01 was "a conventional camera pullback from recognizable letters into a static
wordmark":
- the word is not readable at the start;
- the camera travels **across** the word, not away from it;
- the reveal is a change of light and world, not just distance.

## Beats (10.0 s at 24 fps; timings from the measured norms: recognition at about 50–60 %, hold 2.2–3.9 s)
| Time | Beat | Camera | Light and world | What the audience reads |
|---|---|---|---|---|
| 0.0–2.0 s | **A, Surface** | macro on the S spine (hero A), slow slide up the diagonal, focus held, about 0.5 m/s | warm raking key; a glint travels along the gold bevel | sculpture only; no letter, no word |
| 2.0–4.2 s | **Rise** | rises and swings right, out of the S, past the Y, down to eye height at the Y's foot (hero B position) | dusk plaza appears; low sun from the front-left; ground haze | these are buildings-sized letters; scale from the slab grid |
| 4.2–5.2 s | **B, Monument** | slow lateral drift, nearly still, looking back along the word | sun touching the horizon | TIPS… in steep perspective (partial recognition, about 45 %) |
| 5.2–7.0 s | **Turn** | wide arc across the front to the centre line, ending frontal at hero C (pitch 0, lens shift) | the sun goes down, the sky darkens to navy, and the haze thickens so the horizon dissolves; the theatre lights rise (top strip, red and gold side strips) | the word straightens into the exact wordmark (full recognition at about 6.8 s, 68 %) |
| 7.0–10.0 s | **C, Revelation hold** (3.0 s) | locked | living light: one glint runs along the top bevels; the back pool breathes about ±10 % | TIPSY, with exact proportions |

Open timing question: the norms put recognition earlier (50–60 %). A 9 s version (Rise 2.0–3.8 s, Turn 4.6–6.0 s)
lands at about 63 %.

## Where each tool works (the hybrid split)
| Element | Made by | Why |
|---|---|---|
| Letters (geometry, materials, every pixel of the fronts), camera path, light on the letters, ID/alpha/depth passes | Blender | identity-critical and continuity-critical |
| Dusk-to-night sky transition, haze and atmosphere, plaza stone richness, distant world | Seedance (one B1 edit of a Blender guide in which the environment is deliberately plain) | environmental: generated richness |
| Final composite, grade, grain | EffectCraft, plus `composite_identity.py` | exact identity |

## Risks found by the composite validation, and what this plan does about them
- **Plate letters fringe outside the Blender outline in fast motion** (`review/SIM_COMPOSITE_VALIDATION.md`).
  - The fastest letter-edge motion is in "Rise" and "Turn". Keep the letter-edge speed at or below the H01 hold-to-settle
    range, where drift measured ≤ 0.29 px, or plan a letter-free plate for those seconds.
- **Tracking.** Seedance must hold our camera path through a 10 s move. This has never been measured on real output.
  - Gate B needs **one** paid test (only after your authorisation) on the 2 s "Rise" section before anything else.
- **Light continuity.** The Blender letters carry a light change (dusk → theatre), and the plate must change in step.
  - Both are driven from one timeline.
  - HQ-LIGHT-CONT measures whether they agree.

## Reference kit for H02 (prepared only after your approval of A, B and C)
1. Start frame: hero A.
2. End frame: hero C.
3. Camera guide: Blender blocking of the path above, environment plain.
4. Approved appearance references: the three hero stills.
5. Logo master: the C2 `word_3d.json` and the approved italic reference PNG, by path and sha256. Never sent to the
   model.
6. Compositing passes: ID masks, a soft motion-blur alpha (denoised), depth.

Before the submission plan, the connected model's limits are re-read from the live connection (read-only):
- model ID;
- reference-video length, size and fps;
- number of image references;
- edit duration rule.

The 22 Nov report is not assumed to still hold.
