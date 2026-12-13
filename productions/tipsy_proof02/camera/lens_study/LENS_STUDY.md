# Lens study at the hero view (Proof 02, path v4, frame 311), 22 Nov 2026

Director: "Avoid a 24 mm wide-angle lens by default. Evaluate a small lens study and select the focal length
that best balances architectural scale with final-word proportions. ... Do not create abrupt changes in focal length."

Method: the f311 camera of `camera/v4/camera_plan.json` was moved along its own view axis so that the word keeps
the same width (78.5 % of the frame) at 35, 40 and 50 mm (`scripts/lens_variants.py`); only perspective changes.
Measurements by projecting the real letter outlines (front y = 0, back y = 10 m) through each camera
(`scripts/lens_measure.py` -> `lens_measure.json`); lit stills at 480x270, 48 spp in `stages/lens_study/*_lit`,
sheet `stages/lens_study/lens_sheet.png`.

## MEASURED
| Lens | Camera to fronts | HFOV | Word width | Visible side wall / front area (word) | T | I | P | S | Y | Outer-letter view angle | Back/front scale (depth convergence) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 35 mm | 105 m | 54.4 deg | 0.785 | **0.300** | 0.427 | 0.341 | 0.260 | 0.115 | 0.448 | -17.2 / +16.9 deg | 0.913 |
| 40 mm | 120 m | 48.5 deg | 0.785 | 0.273 | 0.379 | 0.311 | 0.256 | 0.102 | 0.397 | -15.2 / +14.9 deg | 0.923 |
| 50 mm | 150 m | 39.6 deg | 0.785 | 0.235 | 0.314 | 0.257 | 0.253 | 0.083 | 0.322 | -12.3 / +12.0 deg | 0.938 |

- The fronts are parallel to the sensor at the hero (heading -0.6 deg, pitch 0.4 deg), so **front proportions are
  identical at every lens**: the cap-height spread between letters is 2.5 % at all three lenses. It is the S's
  round overshoot, not perspective.
- What the lens changes at the hero is how much of the 10 m deep side walls is seen: 35 mm shows 28 % more side
  wall than 50 mm overall; the outer T and Y show the most.
- Rectilinear stretch of a round form at the outer letters (1/cos^2 of the view angle): 1.10 at 35 mm, 1.07 at 40,
  1.05 at 50. Only the S is round, and it sits at 5-7 deg (stretch <= 1.015).

## OBSERVED (lens_sheet.png)
- At 35 mm the gunmetal side walls show as dark slivers on the right of T and I and on the left of Y, with a gold bevel
  line; at 50 mm they are thinner and the word reads flatter, more like a printed title on a plane.
- Composition is the same in all three (the word sits just above the frame centre, the floor below).

## Proposal (INFERRED; the Director decides)
Keep **35 mm for the whole 7 s with no focal-length change**:
1. Shots 01-03 are filmed 6-8 m from 20 m tall surfaces. At 50 mm (HFOV 39.6 deg) one slab fills the frame, which
   was the path v1 failure ("slabs filling the frame"). 35 mm shows the several planes that Shot 02 asks for.
2. At the hero, 35 mm keeps the fronts exactly proportioned and shows the most of the letters' depth, which
   supports "reveals the depth and craftsmanship of the letters" (Shot 05).
3. Any lens change across the move would be a zoom; a fixed lens removes that risk completely.
Alternative for the Director: 40 mm throughout would need the whole path re-planned about 14 % farther from every
surface; it shows 9 % less side wall at the hero and less scale in Shots 01-03.
