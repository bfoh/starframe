# Critic brief: MICAF ident 01 - Direction A 'Light in the cut' - blocking v02 (320x180)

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
A dark frame; a hairline of white light tears open along the cut of an unseen mark (the cut widens from the hairline), the mark's faces fill in, and the camera pushes into the light seen through the cut, through the cut into a corridor of light behind the mark. Hidden join: the Bridge piece wipes across the lens. The camera pulls back while the two outer pieces settle; the keystone (Bridge) waits below the mark with the light showing through its empty slot, then slides up into place last and seals the light. MICAF and STUDIOS light letter by letter (STUDIOS starts while MICAF is still arriving); a single glint runs down the cut; the faces leave, the cut leaves last. The audience should feel: precision, a promise of light, a studio that opens stories.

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
- Camera path QC: PASS (`stages/blocking/v02/qc/camera_A.json`)
- Camera path QC: PASS (`stages/blocking/v02/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v02/qc/cut.json`)
- Object motion QC: PASS; warns ['LAYOUT-CLEARANCE'] (`stages/blocking/v02/qc/motion_B.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-POPS'] (`stages/blocking/v02/qc/video_motion.json`)
- Media inspection: PASS (`stages/blocking/v02/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: PASS (`stages/blocking/v02/qc/plan_qc.json`)
