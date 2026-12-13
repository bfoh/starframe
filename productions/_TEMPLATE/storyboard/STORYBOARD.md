# STORYBOARD — {TITLE}

Proposals for the Director. Nothing here is approved. The storyboard comes after the plan and the traced logo, and
before any scene is built. Its job: let the Director choose ONE direction while changing it is still cheap.

Rules
- Offer 2–3 directions that differ in their idea, not only in their look (one, if the Director asked for one).
- Every panel that shows the logo uses the traced logo geometry. Never an image or video model for brand geometry.
- Panels are stills from a rough Blender scene, Cycles CPU, up to 960 px wide, in the delivery aspect ratio
  (e.g. `bl.set_stage("lookdev", res=(960, 400), samples=48)`). Simple shapes are fine: this is not the final scene.
- If a panel is posed (it cannot happen that way in the real move), say so on the panel and here.

## Directions
| | A | B | C |
|---|---|---|---|
| Name |  |  |  |
| The idea in one sentence |  |  |  |
| What a viewer should say after one viewing |  |  |  |
| Why it fits this client |  |  |  |
| Biggest risk, and the cheapest test of it |  |  |  |
| Sheet | `STORYBOARD_A.png` | `STORYBOARD_B.png` | `STORYBOARD_C.png` |

## Panels (one table per direction; every beat of PLAN.md has at least one panel)
| Panel | Time | Frames | What we see | Camera (lens, move) | Light | Sound | Join to the next shot |
|---|---|---|---|---|---|---|---|
| A1 |  |  |  |  |  |  |  |

## Cast (what "acts" in the film)
| Character | What it is | Colour | Motion verb | Rule it never breaks |
|---|---|---|---|---|

## Checks
| Check | Value | Target |
|---|---|---|
| Last panel against the approved logo (`silhouette_compare.py`) |  |  |
| Brand colours at the lock-up |  |  |
| Beats add up to the brief's duration |  |  |

## Files
`panels/` (stills), `scripts/` (how they were made), `STORYBOARD_*.png` (sheets with time, action, camera and sound
under each panel), `STORYBOARD_OVERVIEW.png` (all directions on one page), `review/` (critic notes).

## The Director's choice (verbatim, with date)
> 

Record it: `gate.py approve PROD storyboard --quote "<their words>" --source "..."`. "On hold" or "revise" is not an
approval: write it here and make the next board round.
