# Director review: MICAF ident 01 - Direction A 'Light in the cut' - blocking v02 (320x180)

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
- Camera path QC: PASS (`stages/blocking/v02/qc/camera_A.json`)
- Camera path QC: PASS (`stages/blocking/v02/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v02/qc/cut.json`)
- Object motion QC: PASS; warns ['LAYOUT-CLEARANCE'] (`stages/blocking/v02/qc/motion_B.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-POPS'] (`stages/blocking/v02/qc/video_motion.json`)
- Media inspection: PASS (`stages/blocking/v02/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: PASS (`stages/blocking/v02/qc/plan_qc.json`)

## Full report
See `../BLOCKING_V02_REPORT.md`. It has the v01 → v02 measurements, the critic notes checked against measurements (§5), the v03 proposals P1–P9 (§6) and the decisions D-19, D-17, D-20 and D-16 (§7). Nothing is approved.
