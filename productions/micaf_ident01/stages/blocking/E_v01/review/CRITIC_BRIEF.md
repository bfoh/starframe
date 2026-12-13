# Critic brief: MICAF ident 01 - Direction E 'First Light' - blocking proof E_v01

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
At first light a field of sleeping mirrors (face-down, bronze backs up) wakes: low in the outer rows the camera pushes toward the sunrise; the outermost mirror turns over first and, as it settles, throws the sun straight into the lens (white). Out of the white we look the other way, along the light: the mirrors turn over in one wave running away from us toward a black stone stele, and every mirror's beam swings up and over onto a dark metal M at the stele's crown; the camera rises and swings aside to see the beams converge. Cut to the M's own point of view: the field blazes with suns. Cut to the M, close, face on: it kindles at its right edge, the heat spreads into the brand's red-to-orange gradient as the camera pulls straight back; the last mirrors strike its two cuts white; the camera lands on the lock-up, the world stops down to black, MICAF STUDIOS fades in beneath, holds, leaves, and the M cools to black left to right. It should feel like a sunrise ritual: inevitable, elegant, mythic, not a solar-energy advert.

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
- Media inspection: PASS (`qc/media.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-CUT-LUMA', 'VID-POPS'] (`qc/video_motion.json`)
