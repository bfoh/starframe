# Critic brief: H04 M1 motion proof: H03 route A-B-C (Workbench blocking, value-coded, 28 mm, 7 s)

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
A must make us curious; B must make us feel the immense scale; C must make us feel the authority of the brand. One continuous camera; the identity should be revealed through purposeful cinematography, not by travelling past giant letters and pulling away.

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
- Camera path QC: FAIL; fails ['CAM-ANG-KICK']; warns ['CAM-CROSSING'] (`qc/camera_qc.json`)
- Word legibility proxy (fixed 3D letters, moving camera): FAIL; fails ['LEG-EARLY-WORD', 'LEG-FIRST']; warns ['LEG-EARLY-PARTIAL'] (`qc/legibility.json`)
