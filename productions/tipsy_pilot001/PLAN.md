# PLAN: OFFICIAL TIPSY TV Pilot 001 V2, Proof 01 (as executed, path v8)

These are proposals only, written from BRIEF.md and the pack's PROOF_01_SPEC. The camera keys are in
`scripts/proof01_scene.py` (`PATHS["v8"]`, timing "arc" with `PATH_SPEED["v8"]`).

## Scene
Five fixed TIPSY meshes, traced from `brand/tipsy_clean.json` (trace IoU 0.9981):
- cap height H = 20 m, depth 0.40 H = 8 m, bevel 0.012 H;
- upright in XZ, with the front faces on y = 0 facing −y;
- a floor at z = 0;
- nothing else in the scene: no portal, OFFICIAL or TV (out of scope for this proof).

Lens: 24 mm fixed (HFOV 73.7°). Roll: 0.

## Beats

| Beat | Frames (global) | Intended movement (pack wording) | Camera (v8) | Motion verb | Proving checks |
|---|---|---|---|---|---|
| 1 | 144–191 (6–8 s) | "glides near abstract oblique faces" | Inside the T–I room (0 < y < 8 m), 0.8 m up, pitched about 56° up at the T stem's side wall and the crossbar soffit | glide | LEG-EARLY-WORD/PARTIAL = 0; clearance ≥ 3 m |
| 2 | 192–239 (8–10 s) | "passes through negative space and rises; more hints emerge" | Rises (0.8 → 3.6 m), heading turns 95° → 62°, crosses the front plane at f235 | rise, turn | LEG-EARLY-PARTIAL = 0 before 240 |
| 3 | 240–263 (10–11 s) | "arcs toward alignment" | Exits forward of the faces, accelerating to 27 m/s; pitch 22° → 4° | arc out | LEG-FIRST in 252–276 |
| 4 | 264–287 (11–12 s) | "legible, monumental authority" | Retreating at about 27 m/s, then decelerating | retreat | LEG-FIRST = 268 |
| 5 | 288–311 (12–13 s) | "eases into the hero" | Eases to rest at y = −55 m, 7.6 m up, heading 25° (front-left oblique) | ease, hold | CAM-EASE-ENDS-END, LEG-LATE ≥ 0.6 |

## Open questions and the cheapest stage that answers each

| Question | Stage | Output |
|---|---|---|
| Does the word read near 11 s with no early fragments? | ID pass, every frame, 320x180 | `stages/blocking/v8_id_all/qc_legibility*` |
| Does a viewer read it at the same moment? | blind critics on clay strips | `review/CRITIC_BLIND_A.md`, `review/CRITIC_BLIND_B.md` |
| Frontal end vs 25° oblique end; can the turn happen inside the room? | blocking studies v9, v9b, v9c | `delivery/PROOF_01_V2/PROOF_01_V2_PATH_TRADEOFF_STUDY.png` |
| Lit look: warm white on navy, red left / gold right | 9 sample frames, 480x270 | `stages/motion/v8_lit2_samples` |

## Decisions that belong to the Director
Recorded in `delivery/PROOF_01_V2/PROOF_01_V2_director_review.md` (D-1 to D-8): hero angle, the opening, the speed of the exit, letter tone, accents, slant, depth/bevel, and floor contact.
