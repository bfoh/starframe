# Director review: C2 emblem reveal v6 (HOME MADE, back first from 180 degrees, rig rises from black, motion 480x270)

Watch `review.mp4` at normal speed, full screen, at least twice, before
looking at anything else. Then watch `compare.mp4` (before | after).

| Question | Your answer |
|---|---|
| Does the movement do what you intended? Where does it not? | |
| Does anything look like flat motion graphics rather than objects in a world? | |
| Do camera and transitions feel continuous? | |
| Do materials, light and contacts (water, air, surfaces) convince? | |
| Anything to change before the next stage? | |

## Decision (your words are recorded verbatim)
- [ ] Approved for the next stage: ______________________
- [ ] Revise (notes above)
- [ ] Reject this direction

Approval is recorded only from your own words:
`python3 .claude/skills/film-quality-production/scripts/gate.py approve PRODUCTION STAGE --quote "<your exact words>"`
Automated QC results and critic notes are evidence for you, never a substitute
for this decision.

## Evidence in this pack
- review.mp4 (normal speed, 24 fps), strips/ (every frame), onion.png, motion.png, contact.png
- Emblem geometry views (orthographic face classes): PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_views.json`)
- Camera path QC: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_camera.json`)
- Object motion QC: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_motion.json`)
- Final-frame silhouette vs authoritative logo: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_silhouette.json`)
- Lighting QC (measured): PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_light_final.json`)
- Sequence light QC: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v6/qc_sequence_light.json`)
