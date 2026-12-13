# Critic brief: MICAF ident 01 - Direction A 'Light in the cut' - blocking v09 (320x180)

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
A dark frame; a spark, then a hairline of white light tears open along the cut of an unseen mark (the cut widens from the hairline); a second, lower cut strikes a moment later. The mark's faces fill in with a sweep from left to right: a red-to-orange block cut by a white V and two slashes. The camera pushes toward the cut, accelerating; the cut's white clears from its centre outward and leaves a thin lit edge, so the cut becomes a dark window. From the mark's lower edge, below and left of the cut, one gold strand of light leaves the mark and runs toward the camera, alone for a moment. Then, sweeping out to both sides from that gold strand, strands of colour leave the mark's outline: each runs out from the edge of the mark, over a few frames, to beyond the edge of the frame, one long, even, thin ray, none crossing the mark's faces, coloured by its direction (deep red to the left, through vermilion below, to orange on the right), both sides finishing together, like rays from the mark, while the camera keeps pushing. As the camera nears the cut, the mark's faces fade and turn see-through gradually, over about half a second, and the cut's thin white edges fade with them; the strands show across the faces only as the faces fade, revealing the strands that run on beyond them and more strands arriving between them, so the mark dissolves into its own strands and the camera passes into them without the motion ever pausing: a burst converging on a point that drifts down through the centre and then sweeps out of the frame, while pulses of light run along the strands toward the camera. The view turns and banks, so the strands become parallel, and, without stopping, they roll on, quickly at first and slowing, to a slant; their colours are sorted across the frame, deep red on one side through vermilion to orange on the other. The wall of strands pushes closer and widens; the strands go out from the outer edges of the wall inward toward the gold one, many at first and fewer each frame, the last few one at a time, until a single thin gold strand is left, running from edge to edge and still drifting outward as the cut lands. Cut. That strand widens into the middle piece of the mark, made of light with a glowing edge; the camera is already pulling back while beams of red light rise from the lower left and build the left piece, and beams of orange light descend from the upper right and build the right piece. Last, the middle piece (the keystone) turns from light into its colour, bottom to top; then the cut lights white, edge first, with no glow spilling outside the mark. MICAF and STUDIOS light letter by letter (STUDIOS starts while MICAF is still arriving); a glint runs along the edge of the cut, then along the lower cut; the letters go out one by one in the reverse of their arrival (the last letter to arrive goes first), the faces wipe away the way they came, the lower cut goes out, the upper cut closes into a hairline, which runs down into the point where it started without growing, and a last spark flares there and fades over a few frames into black. The audience should feel: precision, a promise of light, a studio that opens stories, a mark that gives off its own light.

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
- Camera path QC: PASS (`stages/blocking/v09/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v09/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v09/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v09/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v09/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v09/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-CUT-LEAD', 'PLAN-BAR-ONEBYONE', 'PLAN-FACE-SAT', 'PLAN-WINDOW-TEXTURE', 'PLAN-GLINT-SPILL', 'PLAN-FACE-OUT', 'PLAN-VP-MONO', 'PLAN-GATHER-SPREAD'] (`stages/blocking/v09/qc/plan_qc.json`)
