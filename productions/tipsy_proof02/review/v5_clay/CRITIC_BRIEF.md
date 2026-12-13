# Critic brief: OFFICIAL TIPSY TV Proof 02 path v5 CLAY (local frame 0 = global 144)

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
An enormous architectural environment reveals itself to be the word TIPSY: dark sculptural forms (Shot 01), a canyon of receding forms toward a glowing opening (02), a crossbar overhead and a rising turn (03), one coherent discovery of the whole word without the T arriving late (04), a gentle settle into a near-frontal monument (05).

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
- Camera path QC: PASS; warns ['CAM-CROSSING', 'PARALLAX-CROSSING'] (`productions/tipsy_proof02/stages/v5/camera_qc.json`)
- Word legibility proxy (fixed 3D letters, moving camera): PASS; warns ['LEG-EARLY-PARTIAL'] (`productions/tipsy_proof02/stages/v5/id/legibility.json`)
