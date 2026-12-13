# Director review: MICAF ident 01 - Direction A 'Light in the cut' - blocking v05 (320x180)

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
- Camera path QC: PASS (`stages/blocking/v05/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v05/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v05/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v05/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v05/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v05/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-ENTRY-STEP', 'PLAN-SPECTRUM-COVER', 'PLAN-KEY-CAM', 'PLAN-BAR-ONEBYONE', 'PLAN-EXIT-ONE', 'PLAN-FACE-SAT', 'PLAN-WINDOW-TEXTURE', 'PLAN-CUT-GREY-A', 'PLAN-EXIT-SPARK', 'PLAN-GLINT-SPILL'] (`stages/blocking/v05/qc/plan_qc.json`)

## Full report
`../BLOCKING_V05_REPORT.md` covers:
- the frame-by-frame study of the Netflix strands (NF_01) and how v05's strand act measures against it;
- V8–V12 against v04, check by check;
- the causes found this round;
- proposals V14–V19;
- decisions D-27 (more time for the strand act), D-28 (beat 7, the living hold) and D-29 (revise with which), with
  D-16, D-17, D-20, D-22, D-23 and D-25 still open.
