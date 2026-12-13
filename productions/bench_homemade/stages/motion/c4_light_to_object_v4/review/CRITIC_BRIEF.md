# Critic brief: C4 light-to-object v4 (HOME MADE reel, studio lights the gold as it forms, beam unchanged, motion 480x270)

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
Projected light reaches the HOME MADE film reel and the reel becomes solid gold before your eyes: a forming edge sweeps across it along the beam, no flash, no white-out; the beam is spent into the gold, then the studio comes up on the finished reel, which holds at the approved lock-up.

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
- Light-to-object transformation QC: PASS (`productions/bench_homemade/stages/motion/c4_light_to_object_v4/qc_transform.json`)
- Camera path QC: PASS (`productions/bench_homemade/stages/motion/c4_light_to_object_v4/qc_camera.json`)
- Final-frame silhouette vs authoritative logo: FAIL; fails ['SIL-BOUNDARY-P95'] (`productions/bench_homemade/stages/motion/c4_light_to_object_v4/qc_silhouette.json`)
- Lighting QC (measured): PASS (`productions/bench_homemade/stages/motion/c4_light_to_object_v4/qc_light_final.json`)
- Sequence light QC: PASS (`productions/bench_homemade/stages/motion/c4_light_to_object_v4/qc_sequence_light.json`)
