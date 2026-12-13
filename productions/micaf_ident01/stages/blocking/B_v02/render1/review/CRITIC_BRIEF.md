# Critic brief: MICAF ident 01 - Direction B 'The gradient opens' - blocking motion test v02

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
A flat, graphic M on black is built piece by piece: the red pillar slides in from the left, the diagonal bridge up into place, the orange pillar from the right, each already lit as it travels. It holds readable for a moment, then one continuous frontal push starts slowly and accelerates towards the place on the mark where red turns orange. Before the colour can fill the frame, while the M's edges are still visible, the M turns into a window: through it, a tunnel of broad translucent panes at the M's own 45 degrees, in the mark's red-to-orange colours, and far down it, small, the M again. The camera goes straight through the window without slowing and on down the tunnel, the panes streaming past and fading before they reach the lens, the walls turning from red to orange, the far M growing. It leaves the tunnel and lands softly on that M, flat and frontal on black; the cuts in the mark stay dark. MICAF STUDIOS fades in under it and holds, then everything leaves to black. It should feel like one unbroken forward dive through the brand's colour to the brand, graphic and confident: no stops, no reversal, no pops, never a slideshow.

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
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK', 'VID-CUT-LUMA'] (`qc/video_motion.json`)
