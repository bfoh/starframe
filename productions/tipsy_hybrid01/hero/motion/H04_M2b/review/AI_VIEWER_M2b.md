# AI viewer report: H04 M2b, reading test and cinematography critique

**Who:** one fresh `zero-context-critic` agent, a different instance from the M1 viewer.

**Not a human viewer, and NOT word-blind.** Before opening f001 it wrote that it suspected "TIPSY". Three things in its context pointed to it:
- project notes and memory naming the TIPSY pilot;
- the working-directory path;
- the hint in the brief that the sculpture "might spell" something.

Its reading times are therefore **optimistic**. **No human blind viewer has seen M1 or M2b.**

**Material and protocol** (the same neutral folder protocol as M1):
- 41 Workbench frames, one every 0.25 s, at 640x360.
- It opened them one at a time and wrote one line per frame before opening the next.
- Then it opened the every-frame strips, the onion skin and the speed plot.

It judged stills, not real-time playback.

## Part 1: reading (condensed from its log; its words in quotes)
| Frames | What it read | Confidence |
|---|---|---|
| f001–f043 | curved grey slabs with gold rims; "could be a ring/bowl"; then the dark sides of a row, rotating | none |
| f049–f073 | "a row of letters' top edges" seen from straight above; "I cannot name a letter" | low (row of letters) |
| f079–f085 | faces emerging as slivers; "too foreshortened to name honestly" | low |
| f091 (3.75 s) | S (medium); maybe P, T, Y (low) | medium (one letter) |
| f097 (4.00 s) | "Together it reads TIPSY. An unprimed viewer might hesitate more at this angle" | medium |
| f103 (4.25 s) | "all five letters nameable" | high (TIPSY) |
| f151 → | fully frontal | high |

**Its Part 1 answers:**
- First letter: f091 (3.75 s), S.
- First partial word: f097 (4.00 s).
- Wrong word first: **no**.
- Confident: f103 (4.25 s), TIPSY.
- Order: "**All at once**… all five faces open together", with S and P nameable one step before T, I and Y "because their curves and closed loops survive foreshortening better".

## Part 2: critique (condensed; OBSERVED / INFERRED as it labelled them)
1. **Opening (f1–f12).**
   - INFERRED: it poses a question, but "reads as a pipe, ring or tyre rather than a fragment of a letter or a monument". The curiosity "comes from ambiguity, not from a deliberate tease".
2. **Progression (f13–f72).**
   - OBSERVED: the camera climbs a black side wall, then "the whole chain rotates from a steep diagonal to level". No letter face is visible from f19 to f78.
   - INFERRED: "This is passing by, not progressing… black-on-black surfaces with no landmark."
3. **Scale.**
   - Convincing only at f1–f24, close and low.
   - **Lost at f49–f145, "the very beat meant for immense scale"**: "a distant overhead view… no reference object… the word reads as an object on a table."
   - End frame: "reads as a title over a horizon".
4. **Recognition.**
   - "The idea is purposeful… not letter by letter."
   - "But the moment is soft, like a slow dissolve" (legibility fades in over about f085–f139).
   - "The camera's energy is spent after recognition, so the reveal and the move are out of sync."
5. **Final hold.**
   - 2.0 s, eased arrival: "confident but not powerful". The frontal lock-up "flattens the deep extrusion… reads as a title card rather than a monument".
   - The horizon close to the letters' feet makes them "look perched on the horizon line".
   - 2 s is "the minimum for a brand hold".
6. **Speed and rotation.**
   - f25–f61 "likely to read as a barrel roll and is the most disorienting stretch" (the image rotates about 60°).
   - The horizon sweep at f163–f175 "may read as a wipe".
   - The segment joins at f66–f73 and f122 "may read as gear changes".
   - No clipping.
7. **One camera or pieces?** "Separate pieces stitched together: climb-and-roll, then a floating pause, then a crane-down landing… The climb has no visible target motivating it."
8. **Conventional letter-by-letter pull-back?** "**No.** The letters never appear one by one… But the last third… is a conventional logo landing, and the first third is 'travelling past giant surfaces'."
9. **First change.** Rework the middle so the camera "passes close and low over the letter tops, with strong perspective… Keep the word unreadable through that stretch, so that one continuous tip-over and descent makes the word legible exactly as the camera lands."

## Verification of its checkable claims (MEASURED: `cam_plan.json`, `qc/`, frame files)
| Claim | Measurement | Status |
|---|---|---|
| No wrong word; all five open together | proxy: "..PS." 4.21 s → ".IPS." 4.25 s → "TIPSY" 4.50 s; no partial run before the reveal | VERIFIED |
| Rotation peaks about 46 deg/s near f39 and about 37 deg/s near f155 | 46.4 deg/s at f38; 35.3 deg/s at f157 | VERIFIED (second value 35, not 37) |
| Rotation "drops to zero in a cusp at about f66" | pitch −87.2° (f60) → **−89.0° (f66)** → −87.0° (f73); rotation 0.3 deg/s at f66. The rise tilts 2° past the apex aim and comes back: **a small tilt reversal** | VERIFIED (camera_qc ANG-KICK does not flag it; it is smooth) |
| "Slope breaks… sudden changes in acceleration" at f73 and f122 | the segments join with zero acceleration on both sides (quintic by construction), so speed and acceleration are continuous and the jerk changes; camera_qc ACCEL-KICK and JERK-KICK PASS | not supported as "sudden"; whether the joins feel like gear changes needs normal-speed viewing |
| Middle speed "~18–20 m/s" | 15–18 m/s (f73–f123) | approximately |
| Horizon sweeps about 20 % of frame height in f163→f169 | 20.3 %; from 2.8 % below the top (f163) to 51.7 % (f187), so about 49 % of frame height in 1 s | VERIFIED |
| Word goes from about 95 % to about 80 % of frame width in the descent | 94 % (f121) → 90 % (f145) → 85 % (f160) → 80 % (f193) | VERIFIED |
| Texture flicker on the faces during the static hold | f199 vs f235 differ by up to 20/255 on 17,578 pixels; the camera is static (plan) | VERIFIED that frames differ. Cause SUSPECTED to be Workbench render variation; not investigated (clay preview only) |
| Camera "far from the word" in the middle | 78–80 m from the word's centre; tallest letter 22–30 % of frame height | VERIFIED |
