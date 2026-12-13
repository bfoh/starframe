# AI viewer report: H04 M1 (H03 route), reading test + cinematography critique

**Who:** one `zero-context-critic` agent. **Not a human viewer, and NOT word-blind:** in its own words, "My session
context names an active production 'TIPSY', so I went in expecting it." Its reading times are therefore **optimistic**
(it says so itself). **No human blind viewer was available**; the human test remains open.

**Material it saw:**
- A neutral folder with no project path, holding 29 Workbench frames, one every 0.25 s, at 640x360.
- It opened them one at a time in order and wrote one line per frame before opening the next.
- Then it opened the every-frame strips, the onion skin and the speed plot.

It judged stills one at a time, not real-time playback.

## Part 1: reading log (as written, frame by frame)
| Frame | What it could read | Confidence |
|---|---|---|
| f001–f013 | curved grey slabs with gold rims; nothing readable | none |
| f019 | "maybe an S-like curve" | low |
| f025–f043 | edge-on strokes; a flat grey slab close on the right; "S-like curl, vertical stem" | low |
| f049–f061 | a row of letters seen almost along its length; "possible S", "P-like shape uncertain" | low-medium |
| f067 (2.75 s) | P, S, a big near stem | medium for S |
| f073 (3.00 s) | "T, I, P, S, and the near letter's top splits into two arms… Y-like. Possible word: TIPSY" | medium-high for "TIPS" |
| f079–f091 (3.25–3.75 s) | "'TIPS' now reads clearly… The Y is pushed to the right edge and cropped… From this frame alone the word reads as 'TIPS'" | high for "TIPS" |
| f097 (4.00 s) | Y's arm comes back in; "TIPSY now reads from this frame" | medium-high |
| f103 (4.25 s) | "TIPSY reads clearly" (Y still cropped) | high |
| f109 (4.50 s) | all five letters in frame | high |
| f115–f168 | frontal, held | high |

## Part 1 answers
1. **First single letter at medium confidence:** f067 (2.75 s), S.
2. **First partial word:** f073 (3.00 s), "TIPS".
3. **Different word first:** yes, "TIPS". From f079 to f096 the Y is cropped to one arm or a corner sliver. "A blind viewer would likely read 'TIPS' for about 0.75 s, then see it become 'TIPSY'."
4. **Confident of the complete word:** f103 (4.25 s). All five letters are fully in frame from f109 (4.50 s).
5. **All at once or piece by piece:** "piece by piece, and not in reading order":
   - S first;
   - then the near stem (the Y);
   - then P;
   - then T and I ("TIPS");
   - the Y lost, then back.
6. **Honesty:** it suspected the word from its session context. See the top of this file.

## Part 2: cinematography critique (its words, condensed; OBSERVED / INFERRED as it labelled them)
1. **Opening (f001–f024).** OBSERVED: extreme close curved grey face with gold rim; left half dark; no floor or horizon until about f031. INFERRED: "abstract… but murky rather than curious… the shapes could be a small ring shot in macro"; the first half second "reads as an unmotivated near-hold."
2. **Progression.** INFERRED: "mostly passing by… brushes past S and Y surfaces without framing any letter part as a deliberate image." The one composed moment is the low view along the row (f049–f072), but "the letters are too oblique to mean anything yet, so the pause doesn't pay off."
3. **Scale.**
   - Strongest at f043–f091: low camera, letters rising out of the top of frame.
   - Lost at f109–f168: "nearly orthographic-looking… lower 45 % empty floor… reads as an ordinary-sized title card. The scale built up in the middle is thrown away at the lock-up."
4. **Recognition.** "Not deliberate. The word assembles as the camera swings round the end of the row and backs away… that instant is the fastest, most rotating moment in the shot. The 'TIPS' crop is a staging accident, and a risky one for a brand name."
5. **Final hold.** About 1.5 s fully static. "Stable and orderly, but not powerful: frontal, distant and flat, so it reads like a slide rather than a monument." Length is "borderline."
6. **Speed and wipes.**
   - Rotation exceeds the comfort line for about 60 % of the shot, peaking at about 46 deg/s, about five times the line.
   - Near-wipe passes at f019–f030 and f031–f041.
   - "f073 to f103 will likely read as a whip-like sweep"; a corner in the rotation curve at f61–f63.
   - No clipping seen.
7. **One camera or pieces?** "It reads as two moves joined at a waypoint… The slowdown at f61 isn't motivated by anything revealed at that moment."
8. **Conventional pull-back reveal?** "Yes, essentially… it is exactly the 'travel past giant letters and pull away' the intent rules out."
9. **First change.** "Re-time the second move so the camera is already slow and composed when the word becomes readable, with all five letters (Y included) in frame… Don't let legibility arrive at the f97 speed peak."

## Verification of its checkable claims (MEASURED in `qc/`)
| Claim | Measurement | Status |
|---|---|---|
| Y cropped f079–f096, word reads "TIPS" | proxy reading sequence 3.46 s "TIPS." → 4.29 s "TIPSY" (`qc/motion_metrics.json`) | VERIFIED |
| Word completes at the speed/rotation peak | peak 54.9 m/s at f97, 45.9 deg/s at f94; full word (proxy) from f104 | VERIFIED |
| Rotation above HFOV/7 for about 60 % of the shot | turn rate > 9.4 deg/s on 103 of 168 frames (61 %) | VERIFIED |
| Corner in the rotation curve at f61–f63 | camera_qc CAM-ANG-KICK at f62 | VERIFIED |
| No surface fills the whole frame | largest single-letter front fill 44.6 % (S, f18); any face 54.3 % (S, f23) | VERIFIED |
| Final hold about 1.5 s | camera at rest from f133: 1.50 s | VERIFIED |
