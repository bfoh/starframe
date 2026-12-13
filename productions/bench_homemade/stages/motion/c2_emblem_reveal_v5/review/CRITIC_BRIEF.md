# Critic brief: C2 emblem reveal v5 (HOME MADE, reflection-only turn light + strip ring at the lock-up, motion 480x270)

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
The HOME MADE emblem turns slowly out of darkness as a solid, weighty gold object, showing its thickness and finished back, and comes to rest exactly at the approved lock-up, then holds.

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
- Emblem geometry views (orthographic face classes): PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_views.json`)
- Camera path QC: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_camera.json`)
- Object motion QC: PASS; warns ['MOT-DEPTH-SHARE:roof', 'MOT-DEPTH-SHARE:chimney'] (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_motion.json`)
- Final-frame silhouette vs authoritative logo: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_silhouette.json`)
- Lighting QC (measured): PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_light_final.json`)
- Sequence light QC: PASS (`productions/bench_homemade/stages/motion/c2_emblem_reveal_v5/qc_sequence_light.json`)
