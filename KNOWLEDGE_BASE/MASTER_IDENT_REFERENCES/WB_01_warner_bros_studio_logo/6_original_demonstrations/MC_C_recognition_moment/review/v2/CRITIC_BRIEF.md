# Critic brief: WB_01 MC-C The Recognition Moment v2 (EEVEE blocking 480x270)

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
Pale stone fragments float in a dark room and mean nothing. A light at the viewpoint throws a complete mark onto the back wall as a shadow; the camera then glides to the one viewpoint where the fragments line up over their own shadow and become that mark, slows to a stop and holds while warm light drifts slowly on the wall.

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
- Camera path QC: PASS; warns ['CAM-CROSSING'] (`MC_C_recognition_moment/qc/track_v2_camera_qc.json`)
- Video motion & continuity (pixel-based): PASS (`MC_C_recognition_moment/qc/video_motion_v2.json`)
