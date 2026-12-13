# Director review: MICAF ident 01 - Direction A 'Light in the cut' - blocking v03 (320x180)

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
- Camera path QC: PASS (`stages/blocking/v03/qc/camera_A.json`)
- Camera path QC: PASS (`stages/blocking/v03/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v03/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v03/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED'] (`stages/blocking/v03/qc/video_motion.json`)
- Media inspection: PASS (`stages/blocking/v03/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-ENTRY-STEP'] (`stages/blocking/v03/qc/plan_qc.json`)

## Full report
See `../BLOCKING_V03_REPORT.md`. It has the v02 → v03 measurements (§2), what I saw (§3), both critics' notes checked against measurements (§4: both independently found that the light in the cut stops being light as the camera reaches it, VERIFIED by diagnostic renders in `../diag/`), the v04 proposals V1–V7 (§5) and the decisions D-19, D-17, D-20, D-16, D-22 and D-23 (§6). The design is in `../V03_DESIGN.md`. Nothing is approved.
