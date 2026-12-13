# Director review: MICAF ident 01 - Direction A 'Light in the cut' - blocking v09 (320x180)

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
- Camera path QC: PASS (`stages/blocking/v09/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v09/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v09/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v09/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v09/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v09/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-CUT-LEAD', 'PLAN-BAR-ONEBYONE', 'PLAN-FACE-SAT', 'PLAN-WINDOW-TEXTURE', 'PLAN-GLINT-SPILL', 'PLAN-FACE-OUT', 'PLAN-VP-MONO', 'PLAN-GATHER-SPREAD'] (`stages/blocking/v09/qc/plan_qc.json`)

## Full report
`../BLOCKING_V09_REPORT.md` covers:
- what v09 changes in the burst;
- the five v09 proving checks against v08 and renders 1–3;
- the burst's reach, growth, colour and pace, and the faces' fade;
- every plan check that changed, and the two measurement fails tested by render;
- both critics' notes checked against measurement (`critic_checks.md`);
- the open decisions (D-35, D-36, D-37, D-38, D-16).

The design and every proof are in `../V09_DESIGN.md` and `../diag/`. The critic notes are in `critic_1.md` and
`critic_2.md`. Sheets comparing v09 with v08 (and render 3) at the same frames are in `../sheets/`. Renders 1–3 are kept
in `../render1/`–`../render3/`; renders 2 and 3 include their critics' reviews.

This pack is a 320×180 blocking proof. Nothing in it is approved, and it does not start sound, the motion stage or a
final render.
