# Notes

`CRITIC_*.md` (zero-context critic notes: evidence, never approval), `QC_SUMMARY.md` (film-qc agent),
and `DIRECTOR_NOTES.md` (the Director's words, verbatim, with date). Add lessons that cost time with
`lessons.py add` so the next production starts from them.

## 20 Nov 2026 — supplement benchmarks (Parts C/D)
Motion-stage proofs (480x270, 12 spp, motion blur) were rendered here under the Director's
supplement instruction "For every skill: Build a short test scene. Render a low-cost
normal-speed proof." No stage of this production is approved; nothing here is final.
Brand source (read in place, never copied): APPROVED_VISUAL_REFERENCE.png sha256
9d04b38ccdd74811124c462f4d1367061dfda22988baba40a0f6c176e90b2b0f -> brand/hm_logo.json
(trace IoU 0.9906), roles in brand/roles.json.

## Run log (motion 480x270; every render under nice -n 19; costs measured with other renders running)
| Proof | What changed (only the failing element) | Key MEASURED result | Critic's main point |
|---|---|---|---|
| c1 v3 | offset approach, deep start, gate at 1.5 H | letter_qc PASS; LA-SLIDE 0.207 (added later) | "a sideways slide-in" |
| c1 v4 | approach along the lock-up camera's ray; rule specks hidden | specks gone (luma 1); LA-SLIDE 0.054 | "parallel slide down-left; letters pop on" |
| c1 v5 | rays from the camera at each frame; light_up + curtain; PRODUCTIONS travel 28 | LA-SLIDE 0.007, keyed EMERGE 7 | "PRODUCTIONS bright specks; HOME MADE snaps" (snap confirmed on the bright part, p95 3-4 frames) |
| c1 v6 | PRODUCTIONS yaw 30° → 0° | arrival flash 4.58 → 0.64 (pixels) | "HOME MADE letters snap to full size and white in one frame at landing" (bright part 3-4 frames; open) |
| c2 v3 | rig look, no rims | 2,430 clipped px at f79 | — |
| c2 v4 | strip ring ramped in f100–144 | max 1 clipped px; turn dark (p99.9 0.067) | "a dark smudge then a fade-up" |
| c2 v5 | glossy-only turn light 0.5 | SEQ-LEGIBLE 0.494 | "floating glints for 2.75 s; the back never shown" |
| c2 v6 | yaw from −180°; rig + world rise from black; 30 % turn light kept | edge-on 61 → 18 frames; f40 subject luma 0.033 → 0.356 | "breaks apart edge-on f61–83" (VERIFIED unlit, not missing: silhouette connected, 33–48 % lit) |
| c4 v2 | rig gold look | halo swell 0.100 → 0.215 (alpha mask) | "the beam swells" |
| c4 v3 | beam spent into the gold, studio after | no swell; reel dips to 0.320 | "light draining off the reel" |
| c4 v4 | rig split (haze / surface); studio follows the gold | reel ≥ 0.524 after f100; halo 0.062 | "the studio never comes up" (by design; intent wording conflict) |

Look tests (stills only) are in `stages/motion/*looktest*`. Gates: motion QC recorded and FAIL overall
(c4 silhouette p95; c1 pixel emergence). No stage approved.
