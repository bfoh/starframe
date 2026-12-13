# Critic brief: MICAF ident 01 - Direction A 'Light in the cut' - blocking v05 (320x180)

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
A dark frame; a spark, then a hairline of white light tears open along the cut of an unseen mark (the cut widens from the hairline); a second, lower cut strikes a moment later. The mark's faces fill in with a sweep from left to right: a red-to-orange block cut by a white V and two slashes. The camera pushes toward the light in the cut, accelerating; the cut's white clears from its centre outward and leaves a bright rim along its edges, so the cut becomes a window onto darkness. Inside that window one thin red line of light appears; then strands of colour split out of that single line, group after group, fanning toward a point above the frame. The camera passes through the cut: the strands become a burst converging on a point that crosses the frame from the top, through the centre, to the lower right and out. The view turns off the bundle, so the strands become parallel, and they roll, quickly at first and slowing, to a slant; their colours are sorted across the frame, deep red on one side through vermilion and amber to pale gold on the other. The wall of strands pushes closer and widens; the strands go out, farthest first, until a single gold strand is left. Cut. That strand widens into the middle piece of the mark, made of light with a glowing edge; the camera is already pulling back while beams of red light rise from the lower left and build the left piece, and beams of orange light descend from the upper right and build the right piece. Last, the middle piece (the keystone) turns from light into its colour, bottom to top; then the cut lights white, edge first. MICAF and STUDIOS light letter by letter (STUDIOS starts while MICAF is still arriving); a glint runs along the edge of the cut, then along the lower cut; the faces and type wipe away the way they came, the lower cut goes out, the upper cut closes back into a hairline that runs back to the point where it started, and a last spark flares there and goes out into black. The audience should feel: precision, a promise of light, a studio that opens stories.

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
- Camera path QC: PASS (`stages/blocking/v05/qc/camera_A.json`)
- Camera path QC: FAIL; fails ['CAM-EASE-ENDS-START'] (`stages/blocking/v05/qc/camera_B.json`)
- Connected-cut QC: PASS (`stages/blocking/v05/qc/cut.json`)
- Object motion QC: PASS (`stages/blocking/v05/qc/motion_beams.json`)
- Video motion & continuity (pixel-based): PASS; warns ['VID-PAN-SPEED', 'VID-PAN-KICK'] (`stages/blocking/v05/qc/video_motion.json`)
- Media inspection: FAIL; fails ['MEDIA-BLACK', 'MEDIA-FREEZE'] (`stages/blocking/v05/qc/media_beatwindows.json`)
- MICAF blocking: plan metrics: FAIL; fails ['PLAN-ENTRY-STEP', 'PLAN-SPECTRUM-COVER', 'PLAN-KEY-CAM', 'PLAN-BAR-ONEBYONE', 'PLAN-EXIT-ONE', 'PLAN-FACE-SAT', 'PLAN-WINDOW-TEXTURE', 'PLAN-CUT-GREY-A', 'PLAN-EXIT-SPARK', 'PLAN-GLINT-SPILL'] (`stages/blocking/v05/qc/plan_qc.json`)
