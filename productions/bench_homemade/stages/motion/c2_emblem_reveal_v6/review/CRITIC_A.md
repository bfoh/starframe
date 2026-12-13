# CRITIC A: C2 emblem reveal v6 (HOME MADE, back first from 180 degrees, rig rises from black, motion 480x270)

Saved by the orchestrating session from the zero-context critic's hand-back. The critic read the brief,
strips, onion, motion and contact sheets and 46 frames at 480x270. It could not play the video. Pixel numbers
are its estimates. Critic notes are evidence, not approval.

## Most important single problem (critic's words)
"At the moment the turn should prove the emblem is a thick, solid object, it breaks apart (f61–f83,
edge-on): the roof goes unlit and the emblem reads as a floating finial block and a thin bar in
near-darkness, while the only frames that show its thickness (f48–f58, f86–f96) go by at the fastest part
of the turn."

## Issues (summary, critic's severity)
1. **Blocks:** f61–83 edge-on, the roof is unlit and the emblem reads as fragments (about 0.85 s; v5: 2.75 s).
2. Weakens: f56–60 / f83–89, the finial sits left, then right, of the roof peak.
3. Weakens (brand call): f8–44, a flat, near face-on back reads as a mirrored logo (play triangle pointing left).
4. Weakens: the easing spends its time on the face-on views; the oblique views that show thickness pass fastest.
5. Polish/weakens: shading changes f124–141 after the outline has almost stopped; the lower reel is darker at the lock-up.
6. Polish (unconfirmed): faint vertical stripes in the black at f1–f18.

## What improved (critic's observations)
It comes up out of black (f1–30) with the back face-on. No overshoot; centred spin with no wobble; a still
1.5 s hold (f145–180).

## Orchestrator's measurements against these notes (MEASURED, not critic)
- #4: track yaw, turn frames f1–144: 66 within 15° of face-on (front or back), 30 at 30–60° oblique,
  18 within 20° of edge-on. Confirmed: min_jerk on one 180° yaw gives the oblique views the least time.
- #5: by construction the turn light falls to 30 % while the strip ring rises over f100–144, so a light IS
  animated there. Subject mean luma falls 15 % f118 → f142 (v5 27 %), then holds (SEQ-SETTLE 0 from f145).
- #6: f1 max 1/255; 53,236 px at value 1; column means vary 0.22–0.62 code values. A column pattern
  exists at the one-code level, invisible at normal gain. Source not investigated.
- #1: lit-pixel versus silhouette area at f62–82 not yet measured (the critic's test 1).
- #1 VERIFIED (critic's test 1, silhouette from lighting_rigs.render_mask on the saved scene): at f62/f72/f82 the
  emblem's silhouette is connected top to bottom (rows 71–158), but only 33 % / 48 % / 34 % of it is lit above
  0.05 luma, and 22 / 27 / 20 of 88 rows have no lit pixel. The "fragments" are unlit roof and edges, not
  missing geometry.
