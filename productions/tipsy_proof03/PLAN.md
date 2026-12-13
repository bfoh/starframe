# PLAN: OFFICIAL TIPSY TV Pilot 001, Proof 03 "The Convergence" (perspective-convergence studies A, B, C)

Written 22 Nov 2026 from BRIEF.md and the Director's message (`notes/DIRECTOR_PROOF03_CONVERGENCE_2026-11-22_verbatim.md`).
**These are proposals only. Nothing is approved.**
- The slot is the same 7 s as Proof 02: global frames 144–311 at 24 fps.
- Previews are Workbench only. The Director: "Use low-resolution Workbench or simplified EEVEE previews for the next stage."

## The construction (camera projection mathematics, as the Director asked)
**Hero viewpoint C.**
- Position (0, −152, 10) m. The camera is level, 40 mm on a 36 mm sensor, and its height equals the word's mid-height.
- The reference word is the Proof 02 C2 wordmark: fronts on y = 0, cap height H = 20 m.

**Where each letter goes.**
- Each letter i is scaled about C by its own factor k_i: X = C + k_i (X_ref − C).
- A scaling about the camera centre leaves the image from C unchanged, for any k.
- So the hero image is exact and identical in all three candidates. MEASURED:
  - projection error ≤ 4.4e-7 tan units;
  - silhouette IoU 0.9972 against the target in every candidate.
- k_i is the only free parameter. It sets the letter's depth (distance k_i × 155 m), its real size (cap k_i × 20 m) and its lateral and vertical position.

**Forced-perspective extrusion ("cone").**
- Each letter's body lies inside the cone of rays from C through its outline: a point at reference depth y goes to C + k_i (1 + y/D)((x, 0, z) − C).
- From C only the front is visible, at any depth. MEASURED: 0 side or back pixels at the hero frame.
- Seen from anywhere else, each letter is a long monolith whose cross-section is the letter. That monolith is the "mysterious architecture".
- Vertical walls stay vertical. Tops and bottoms slope by at most 3.8°.

**Piers.**
- Piers are the same mapping applied to a box under each letter's foot.
- They are blocking supports only; whether to keep them is a Director decision (D-P3-4).

**Why it works and where it fails.**
- A camera offset Δ from C shifts letter i relative to the reference by Δ(1 − 1/k_i).
- Letters at different k therefore separate, change order, change relative size and overlap. They align only near C.
- After convergence the camera may only rotate or zoom about C; any translation breaks the word. See the portal lead-in study.

## Beats (all three candidates)
| Beat | Frames | Director's words | Measured target |
|---|---|---|---|
| Mystery | 144–199 | "At first: mysterious architecture." | ≤ 2 letters recognisable (proxy); monolith sides dominate |
| Concealed relationship | 200–249 | "Then: a concealed relationship." | letters visible but scrambled: order, size and height wrong |
| Convergence | 250–279 | "Finally: one extraordinary moment of recognition." | proxy recognition to E ≤ 0.01 within ~0.5 s |
| Hold | 280–311 | (leads into OFFICIAL / TV / portal) | camera exactly at C, still |

## The three studies
**A, Depth Convergence** (layout `layouts/spec_A.json`, path `camera/path_A4.json`)
- k: T 1.0, I 2.7, P 1.55, S 3.4, Y 2.05. The far S is 3.4× the size of the near T.
- The camera starts high on the left flank, looking down across the monolith ends.
- It orbits and descends 64° into C, so depth is read as receding layers.

**B, Architectural Occlusion** (`spec_B.json`, `path_B4.json`)
- k: T 0.62, I 1.55, P 0.78, S 2.05, Y 0.66. The near letters are small and close to C; the far letters are huge.
- The camera starts low inside the field, between the P and Y piers, looking up through overhanging monoliths at a distant S.
- It travels back through the colonnade (minimum clearance 0.58 H), slides right, then rises 1.5 H into C.

**C, Monumental Lateral Reveal** (`spec_C.json`, `path_C4.json`)
- k: T 1.0, I 2.3, P 1.12, S 2.6, Y 1.0. The near group T P Y is in front of the far pair I S.
- The camera starts low on the right flank under a monolith.
- It trucks left and rises 1.2 H while turning 48°. Parallax slides the far I and S behind and across the near letters until they lock.

## Open questions and the cheapest stage that answers each
| Question | Stage | Output |
|---|---|---|
| Is the word unreadable to people who have not been told it, until ~11 s? | human blind test (no render) | `review/blind_kit/` |
| Which candidate (or hybrid) carries the idea best at normal speed? | Director viewing | `review/previews/*.mp4` |
| Piers or floating forms? | Workbench still | `review/portal/SUPPORTS_QUESTION.png` |
| How the converged word becomes the portal logo (zoom about C vs a built portal) | Workbench zoom test (no look-dev) | `review/portal/PORTAL_LEADIN_STUDY.png` |
| Does the illusion survive light and materials? | EEVEE stills, only after the geometry and camera concept are approved | none yet |

## Decisions that belong to the Director
See DIRECTOR_REVIEW_PROOF03.md §9, D-P3-1 to D-P3-8.
