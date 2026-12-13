# SCENE — {TITLE}

The real assets, sets, light and cameras of the direction the Director chose on the storyboard. Starts only when
`gate.py can-start PROD scene` exits 0. No animation is judged here: that is blocking.

Direction built: ___ (the Director's words: "___")

## Assets
| Asset | Panels | Built by (script) | Class (identity / creative / environment) | Real size | Faces | mesh_integrity | Rights / source |
|---|---|---|---|---|---|---|---|
| Logo mark |  |  | identity: from the trace, never generated |  |  |  | approved logo, BRIEF.md |

## Scenes
| Scene | Panels | Frames | Set | Light states | Camera(s) | .blend |
|---|---|---|---|---|---|---|

## Board against scene
One still per storyboard panel, from the built scene at that panel's camera and time, side by side with the panel.
| Panel | Still | What differs, and why |
|---|---|---|

## Checks
| Check | Value | Target |
|---|---|---|
| `mesh_integrity` on every asset |  | PASS |
| `silhouette_compare.py` at the lock-up camera |  | PASS |
| `light_qc` on the hero still |  | PASS |
| Asset and set scale agree (one unit = 1 m) |  |  |
| Render cost per frame at blocking size (`render_bench.py`) |  | fits the plan |

## Files
`assets/`, `scenes/` (.blend), `scripts/` (they rebuild everything from the trace), `stills/`,
`SCENE_SHEET.png` (assets, plan view with the cameras, board against scene), `review/` (critic notes).

## The Director's decision (verbatim, with date)
> 

Record it: `gate.py approve PROD scene --quote "<their words>" --source "..."`. Blocking starts after this.
