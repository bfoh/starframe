# Critic brief: MICAF ident 01 - Direction A 'Light in the cut' - blocking v14 (320x180)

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
A dark frame; a spark, then a hairline of white light tears open along the cut of an unseen mark (the cut widens from the hairline); a second, lower cut strikes a moment later. The mark's faces fill in with a sweep from left to right: a red-to-orange block cut by a white V and two slashes. The camera pushes toward the cut, accelerating; the cut's white clears from its centre outward and leaves a thin lit edge. Then, without any cut or jump, one gold line narrows out of the mark's face along the slant of its slashes and runs out to both edges of the frame, alone for a moment, while the cut's thin white edges take on the mark's own red and orange and fade. From that gold line outward, band by band, the mark's red and orange faces narrow into evenly spaced, thin, slanted strands of their own colours, so that for a moment the mark is drawn in stripes, its V and slashes still showing as gaps. The stripes then grow along their length beyond the mark's outline, unfolding outward from the gold line until the whole frame is a wall of evenly spaced, parallel, slanted strands, their colour changing evenly across the frame from deep red at the left edge through vermilion to orange at the right edge, with the gold one among them. As the wall completes, the whole wall turns in place about the gold strand, smoothly and at an even pace, until every strand stands vertical (each upright strand is then a single colour, red at the left through orange at the right); Upright, the wall folds into a tunnel: every strand tilts toward one point on the gold strand low in the frame, so the parallel wall becomes a fan of straight rays bursting out of a small dark point near the bottom of the frame, red to the left and orange to the right, each ray keeping the colour it had upright. The fan holds for a moment, then unfolds the way it folded, its point going straight back down out of the frame, until the strands stand upright and parallel again; the upright wall holds for a beat, then turns back to its original slant the way it came. While the wall turns, the colours stay where they are across the frame and the strands turn through them. Nothing slides sideways; the camera keeps drifting in, slower and slower, almost still while the wall turns. Light runs along the strands: packets of light, each a bright head with a fading tail, travel up every strand, each strand's packets at their own speed so that neighbouring strands' packets overtake one another, all faster and with the strands dimmer between them as the wall turns upright and folds, and calmer as it unfolds and turns back; in the fan they shoot outward from the point. The gold strand stays fully lit throughout. As the fan arrives, light floods out of the point to the frame's edges within a few frames and settles back into the racing packets. Then the strands go out from the outer edges of the wall inward toward the gold one, both sides alike, many at first and fewer each frame, until a single thin gold strand is left, running from edge to edge and brightening as the cut lands. Cut. That strand draws in to the length of the mark's middle piece, its ends retreating smoothly with nothing left hanging below, and widens smoothly into the middle piece of the mark, made of light with a glowing edge; the camera is already pulling back while beams of red light rise from the lower left and build the left piece, and beams of orange light descend from the upper right and build the right piece. Last, the middle piece (the keystone) turns from light into its colour, bottom to top; then the cut lights white, edge first, with no glow spilling outside the mark. MICAF and STUDIOS light letter by letter (STUDIOS starts while MICAF is still arriving); a glint runs along the edge of the cut, then along the lower cut; the letters go out one by one in the reverse of their arrival (the last letter to arrive goes first), the faces wipe away the way they came, the lower cut goes out, the upper cut closes into a hairline, which runs down into the point where it started without growing, and a last spark flares there and fades over a few frames into black. The audience should feel: precision, a promise of light, a studio that opens stories, a mark that gives off its own light.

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
- Camera path QC: PASS (`stages/blocking/v14/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v14/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v14/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v14/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v14/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v14/qc/media_planwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-SPECTRUM-COVER', 'PLAN-FACE-SAT', 'PLAN-CUT-GREY-A', 'PLAN-GLINT-SPILL', 'PLAN-COMB-EVEN', 'PLAN-COMB-SEAM', 'PLAN-ROLL-COVER', 'PLAN-JOIN-TAIL'] (`stages/blocking/v14/qc/plan_qc.json`)
