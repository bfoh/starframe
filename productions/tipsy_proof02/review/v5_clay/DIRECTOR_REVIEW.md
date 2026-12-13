# Director review: OFFICIAL TIPSY TV Proof 02 path v5 CLAY (local frame 0 = global 144)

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
- Camera path QC: PASS; warns ['CAM-CROSSING', 'PARALLAX-CROSSING'] (`productions/tipsy_proof02/stages/v5/camera_qc.json`)
- Word legibility proxy (fixed 3D letters, moving camera): PASS; warns ['LEG-EARLY-PARTIAL'] (`productions/tipsy_proof02/stages/v5/id/legibility.json`)
