# PLAN — Proof 04 "The Revelation Chamber" (as built, 22 Nov 2026)

## Construction kept from Proof 03 (validated)
- Each letter i is the reference letter scaled about the hero centre C by k_i (homothety); its image from C is unchanged.
- Bodies are extruded along rays from C ("cone"), so from C no side is visible (MEASURED: 0 side pixels).
- New: every letter's foot lies on the plane PI through C and the reference baseline (z_PI(y) = C_z·(−y)/D). A ground whose
  top is PI carries all five letters at any depth with no supports, and from C it is seen edge-on (it adds nothing to the
  silhouette). This is the §5 "method A" foundation.

## Hero viewpoint (shared by all variants)
- C = (0, −152, −12) m, i.e. 0.6 H below the reference baseline: a low viewpoint looking up. Lens 40 mm, shift_y 0.16082
  (vertical lens shift keeps the letters' verticals vertical: upright, straight; §6), word centred.

## Worlds (scripts/chamber.py; specs layouts/spec_*.json)
- Forecourt in front of C with its back edge (the LIP) 5 m ahead of C and 0.541 m below the eye: at the hero the lip is the
  frame's bottom edge. A camera rising behind the lip has the whole word hidden until the lip drops below the word's top
  sight line, then fully visible once it is below the baseline sight line: a horizontal edge sweeping vertically reveals all
  five letters at once (not T→TI→TIP). Physical, in the scene, parallax-correct (§4).
- Ascent stair from the forecourt up to the plaza edge (v2: 40 steps, riser 0.305 m, frame-wide). The top step's front edge
  is kept under PI so it never trims the letter feet (VERIFIED: silhouette IoU 0.9877 → 0.9961).
- Back stair descending behind the lip (the climb), 25° pitch.
- W5/W5v2 (A3 only): stepped chamber walls (tiers 3, 4, 5 I-stem modules wide; fins every 3 modules), inner faces outside
  the word from C (|tan x| ≥ 0.33; word reaches 0.279).
- v2: distant stepped flank masses outside the word (|tan x| ≥ 0.34–0.42), tops placed by elevation from C.

## Variants (camera/path_*v2.json; global frames 144–311)
| | world | idea | reveal mechanism |
|---|---|---|---|
| A1 | W4v2 | Integrated Sculpture: letters stand on one ground (PI), no supports | convergence only (control) |
| A2 | W4v2 | Occlusion Reveal: left-flank opening under the T beam, descend behind the back stair, climb, rise over the lip | lip |
| A3 | W5v2 | Camera Chamber: low procession up the chamber stair between stepped walls, rise over the top step | lip |
Beats: mystery 144–199, relationship 200–249, reveal 250–279, hold 280–311.

## Proving checks
silhouette_p03 (studio SIL-*), conv_metrics (+ Proof 04 word_vis, partial_run, clearing interval), p04_camera QC
(clearance, speed, turn rate), video_motion, media_inspect, review_pack + zero-context critics (not blind).

## Open questions for the Director → DIRECTOR_REVIEW_PROOF04.md (D-P4-1..9)
