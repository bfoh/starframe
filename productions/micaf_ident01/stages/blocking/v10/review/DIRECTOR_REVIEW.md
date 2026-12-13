# Director review: MICAF ident 01 - Direction A 'Light in the cut' - blocking v10 (320x180)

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
- Camera path QC: PASS (`stages/blocking/v10/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v10/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v10/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v10/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v10/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v10/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-SPECTRUM-COVER', 'PLAN-FACE-SAT', 'PLAN-CUT-GREY-A', 'PLAN-GLINT-SPILL', 'PLAN-COMB-SEAM'] (`stages/blocking/v10/qc/plan_qc.json`)

## Full report
`../BLOCKING_V10_REPORT.md` covers:
- what v10 does (V36, the comb) and what render 5 changes: the transformation slowed from about 1.1 s to 2.1 s, by
  retiming the comb's clock alone;
- the eleven v10 proving checks against v09 and renders 2 and 4, and the two new fails read at 4× (COMB-SEAM at f116,
  CUT-GREY-A at f105–106);
- the transformation frame by frame (the clear, the gold strand running out, the M striping band by band outward from
  it, the unfold), the wall, the gather and the cut;
- the gold strand's drift, with its cause verified (the push's scale; D-44), and the f199→f200 widening (D-17);
- renders 1 → 5, including both pairs of earlier critics' claims checked against measurement;
- the re-render of f13–37 after the full run, with the originals kept in `../diag/fullrun_f13_37/`;
- the open decisions (D-39 to D-44, D-16, D-17 and the pace of the transformation).

The design and every proof are in `../V10_DESIGN.md` and `../diag/`. Render 5's critic notes are in `critic_1.md` and
`critic_2.md`, with their claims measured in `critic_checks.md`. Sheets comparing v09, render 4 and render 5 at the
same frames are in `../sheets/`. Renders 1–4 are kept in `../render1/`–`../render4/`. Render 2 and render 4 include
their critics' reviews. Render 4 was not shown to you before.

This pack is a 320×180 blocking proof. Nothing in it is approved, and it does not start sound, the motion stage or a
final render.
