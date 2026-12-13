# Zero-context critic: H01 Test A v1 (22 Nov 2026)

These notes are evidence only: an AI critic's reading of the strips, onion, motion and contact images. **They are not
approval.** The critic had not seen the plan, the code or the QC.

## Critic's three weaknesses, each checked
1. **"f85–120 end view slightly off frontal: a red sliver on the right of every glyph."** **NOT SUPPORTED by
   measurement.**
   - Visible side pixels around each letter front in the f120 ID pass (left / right of the letter centre):
     T 199 / 2410, I 211 / 1718, P 717 / 253, S 500 / 835, Y 2229 / 839.
   - That is the mirror-symmetric pattern of a centred frontal camera: the outer letters show their inner sides. The
     word centre sits at x ≈ 634 of 1280.
   - The lock-up matches the C2 outlines projected frontally (IoU 0.9918).
   - The red the critic saw is the inner sides of T and I. They are lit by the red rim, so they read more strongly
     than the gold-lit sides on the right (INFERRED).
2. **"f61–120: the end frame is weak in composition and light."** **Agrees with my own read of keyframe f120
   (OBSERVED).**
   - A hard floor/sky line crosses the lower half of the letters.
   - The floor is brighter than the sky, with red and gold washes at the edges.
   - The top 37 % of the frame is empty.
   - The hold is the darkest part of the shot: mean luma about 0.163 against a 0.227 peak (critic's reading of
     motion.png).
   - The fronts read flat and grey.
3. **"f1–31 and f57–82: possibly uneven speed; near-clipped floor glare at f49–60."**
   - camera_qc finds no kick in the 3D path (CAM-* PASS).
   - video_motion flags one image-motion speed change at f28 (VID-PAN-KICK WARN).
   - The critic's steps at f13–17 and f28–31 are consistent with that WARN. The cause (parallax or glare versus the
     path) is not verified.
   - The glare sweep is OBSERVED in the strips, and in keyframe f40 as well.

## Also noted by the critic
- The opening shows the T's crossbar and upper stem from below, with no ground until about f31. It does not show "the
  foot of the T" that the intent describes.
- f1–10 is almost static, so the move may read as starting late.

## Not checked by the critic (needs normal speed)
- whether f1–10 reads as frozen;
- whether the f28 speed change is felt;
- whether the f82–92 creep reads as a deliberate landing;
- glare flicker.
