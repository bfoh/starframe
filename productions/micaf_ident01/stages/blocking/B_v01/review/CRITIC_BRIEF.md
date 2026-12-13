# Critic brief: MICAF ident 01 - Direction B 'The gradient opens' - blocking motion test v01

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
A flat, graphic M on black assembles piece by piece (red pillar, the diagonal bridge, orange pillar). It holds readable for a moment, then one continuous frontal push starts slowly and accelerates into the exact place on the mark where red turns orange, until that colour band fills the frame. The surface then dissolves and the camera travels on through broad translucent sheets in the gradient's own warm hues, rushing towards a small window of the same band, which fills the frame. Out of that same colour, with no visible cut, the camera pulls back fast and lands softly on the flat frontal lock-up; the cuts in the mark stay dark. MICAF STUDIOS fades in under it and holds, then everything leaves to black. It should feel like one unbroken dive into the brand's colour and back out, graphic and confident, never a slideshow.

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
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`qc/media.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED'] (`qc/video_motion.json`)
