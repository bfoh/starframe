# Director review: C1 letter arrival v5 (HOME MADE, approach along the moving camera's ray, letters light up from black, motion 480x270)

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
- Letter arrival QC: PASS; warns ['LA-SCREEN-TRAVEL'] (`productions/bench_homemade/stages/motion/c1_letter_arrival_v5/qc_letters.json`)
- Camera path QC: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v5/qc_camera.json`)
- Object motion QC: PASS; warns ['MOT-DEPTH-SHARE:G00', 'MOT-DEPTH-SHARE:G02', 'MOT-DEPTH-SHARE:G03', 'MOT-DEPTH-SHARE:G05', 'MOT-DEPTH-SHARE:G06', 'MOT-DEPTH-SHARE:G07', 'MOT-DEPTH-SHARE:G10', 'MOT-DEPTH-SHARE:G11', 'MOT-DEPTH-SHARE:G12', 'MOT-DEPTH-SHARE:G15', 'MOT-DEPTH-SHARE:G16', 'MOT-DEPTH-SHARE:G17', 'MOT-DEPTH-SHARE:G18', 'MOT-DEPTH-SHARE:G19', 'MOT-DEPTH-SHARE:G20', 'MOT-DEPTH-SHARE:G21', 'MOT-DEPTH-SHARE:G22', 'MOT-DEPTH-SHARE:G23', 'MOT-DEPTH-SHARE:G25'] (`productions/bench_homemade/stages/motion/c1_letter_arrival_v5/qc_motion.json`)
- Final-frame silhouette vs authoritative logo: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v5/qc_silhouette.json`)
- Sequence light QC: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v5/qc_sequence_light.json`)
