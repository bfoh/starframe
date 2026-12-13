# Critic brief: C1 letter arrival v6 (HOME MADE, PRODUCTIONS without the yaw turn, motion 480x270)

You are a zero-context critic. You have not seen the brief discussions, the
earlier versions or anyone's opinion of this work. Your job is to describe
what the motion DOES on screen, frame-accurately, and where it fails.

## What you must look at, in this order
1. `strips/` - EVERY frame, 12 per row (one row = 0.5 s at 24 fps). Read
   the motion from the spacing between frames, not from single stills.
2. `onion.png` - the motion trail (older frames fainter): arcs, spacing, overshoot.
3. `motion.png` - per-frame change and global pan speed; spikes = pops or bumps.
4. `contact.png` - composition at 12 moments.
The Director judges `review.mp4` at normal speed. You cannot play video, so
say plainly which judgements need real-time viewing and do not guess them.

## Intent (what the shot must achieve)
Each letter of HOME MADE arrives from darkness in depth, decelerates and sets down onto its baseline in reading order; PRODUCTIONS follows faster; the rules draw outward; the camera settles into the exact approved lock-up and holds.

## Report format
- Per issue: frame range, what happens on screen, why it reads wrong
  (physics, timing, continuity, composition, light, legibility), severity
  (blocks / weakens / polish), and the smallest test that would confirm it.
- Separate OBSERVED (visible in the frames) from INFERRED (your explanation).
- Do NOT score the work out of 10. Do NOT approve or reject it. Scores from
  critics are not Director approval and are not used as gates.
- Do NOT suggest adding particles, flares, glow or extra elements unless the
  intent above asks for them; fix the motion first.

## Measured QC (scripts, not opinions)
- Letter arrival QC: PASS; warns ['LA-SCREEN-TRAVEL'] (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_letters.json`)
- Letter emergence on screen (pixels): FAIL; fails ['LA-EMERGE-PX', 'LA-VISIBLE-GROWTH-PX', 'LA-ARRIVAL-FLASH'] (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_emergence_px.json`)
- Camera path QC: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_camera.json`)
- Object motion QC: PASS; warns ['MOT-DEPTH-SHARE:G00', 'MOT-DEPTH-SHARE:G02', 'MOT-DEPTH-SHARE:G03', 'MOT-DEPTH-SHARE:G05', 'MOT-DEPTH-SHARE:G06', 'MOT-DEPTH-SHARE:G07', 'MOT-DEPTH-SHARE:G10', 'MOT-DEPTH-SHARE:G11', 'MOT-DEPTH-SHARE:G12', 'MOT-DEPTH-SHARE:G15', 'MOT-DEPTH-SHARE:G16', 'MOT-DEPTH-SHARE:G17', 'MOT-DEPTH-SHARE:G18', 'MOT-DEPTH-SHARE:G19', 'MOT-DEPTH-SHARE:G20', 'MOT-DEPTH-SHARE:G21', 'MOT-DEPTH-SHARE:G22', 'MOT-DEPTH-SHARE:G23', 'MOT-DEPTH-SHARE:G25'] (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_motion.json`)
- Final-frame silhouette vs authoritative logo: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_silhouette.json`)
- Sequence light QC: PASS (`productions/bench_homemade/stages/motion/c1_letter_arrival_v6/qc_sequence_light.json`)
