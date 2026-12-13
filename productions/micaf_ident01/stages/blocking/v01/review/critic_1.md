# Critic 1: zero-context notes on blocking v01

These notes were saved by the main session because the critic agent had no tool for writing files. The text is the
critic's own report and is unedited, apart from this header. The critic read only CRITIC_BRIEF.md, strips 01–04,
onion.png, motion.png and contact.png. These notes are evidence, not approval.

## Three most serious issues
1. **Push through the cut does not read as going through an opening into depth (f121–172).** The light streaks sit
   on top of the mark's faces rather than behind them (f125–136). The push turns into a lunge: the mark doubles in
   size about every 5 frames between f126 and f137. Then the frame floods nearly white (f137–143; the graph's mean
   luma peaks at about 0.85). The "passage" is about 4 frames of jumbled flat red planes (f144–147), and the
   "corridor" (f148–172) is a field of parallel diagonal streaks with no vanishing point. **Blocks.**
2. **The hidden join on the Bridge is visible (f173–192).** A brown plane wipes in at f173–174. Then the frame is
   one solid rust-brown colour for 10 frames (f175–184, 0.42 s, with almost no change between frames). The pull-back
   then starts at full speed: the graph shows a pan-speed spike of about 951 %W/s around f182–188. Forward motion
   flips to backward with a dead frame in between. **Blocks.**
3. **The back half does not deliver its beats.** The three pieces settling with the keystone last cannot be read
   (f186–228): their motion is hidden inside the camera pull-back and under the streaks, and no piece visibly
   arrives last. No glint is visible anywhere in f281–342, and the graph is flat there. So f229–342 is about 4.75 s
   of a static frame, broken only by the text write-on. **Blocks against the intent.**

## 1. Observed
Beat map (frame numbers come from the strip labels; numbers read from the motion.png graph are about ±2 f and are
marked "graph"):
- **f1–12:** black.
- **f13–24:** a point grows into a straight diagonal hairline, tearing from lower left toward upper right over 12
  frames.
- **f24→f25:** in one frame the hairline is replaced by a filled, glowing white V-notch with a short tail. The tear
  "opens" in a single frame.
- **f25–42:** the V holds still while its bloom grows slightly.
- **f43–48:** the faces start to fade up. The lower slash of the cut appears as a dot at f44 and grows over
  f45–48, so the cut completes after the faces have started.
- **f49–96:** the faces fade up evenly to a red-to-orange gradient. The mark stays the same size, so the camera is
  static f25–96.
- **f97–120:** a slow creep in (the mark grows from about 46 to 54 px).
- **f121–137:** a fast push, centred on the middle of the mark rather than on the V. Streaks come out along the
  diagonal from f125 and extend beyond the mark's outline. They are drawn over the red left face.
- **f137–143:** almost the whole frame is bright white, yellow and orange streaks (the graph's luma peaks around
  f139).
- **f144–147:** large flat coral and red planes with angular shapes. The layout changes completely every frame.
- **f148–172:** parallel diagonal streaks, lower left to upper right, on black with red slivers. The pattern looks
  much the same for 25 frames, and the lines do not converge to a point. The change between frames is high and
  jagged (graph 0.13–0.25).
- **f173–174:** a brown-rust plane wipes in from the upper left.
- **f175–184:** a solid rust-brown frame.
- **f185–192:** black corners appear at top left and bottom right. A large dark-red plane and an orange plane come
  apart as the camera pulls back fast.
- **f193–216:**
  - The pull-back slows.
  - The V is cut off by the top of the frame until about f200.
  - A doubled, stepped edge at the bottom left closes up by about f212.
  - The streaks lie over the faces until about f216.
- **f217–228:** the mark eases to rest.
- **f229–252:** the mark holds, fully static.
- **f253–281:**
  - MICAF writes on letter by letter in red, complete around f262.
  - STUDIOS writes on in orange from about f259–260 and is complete around f280.
  - The letters fade in.
- **f281–342:** the lock-up is static and no glint is visible.
- **f343–350:** the faces and text darken together.
- **f350→351:** the faces are very dark but still visible at f350, and gone at f351.
- **f351–357:** only the white cut remains, fading through grey.
- **f358–360:** black: 3 frames, against 12 at the head.

Other notes:
- **Hairline colour (f19–24):** the halo looks pink at f19 and yellow-green at f23–24 in the thumbnails, which is
  off the palette. Check it at full resolution.
- **Lock-up type:** MICAF is smaller, thinner and darker (red on black) than STUDIOS. At 320×180 it is only a few
  pixels tall.
- **onion.png:** a large black disc covers the centre of `onion.png`, and no frame in the strips contains one.
  INFERRED: an artefact of the review tool. No judgements about arcs were made from it.

## Issues
| ID | Frames | Observed | Why it reads wrong | Severity | Test |
|---|---|---|---|---|---|
| A | f24→25 | the hairline becomes a filled V in one frame | the intent says "tears open"; the frames show a pop | weakens (check at speed) | plot the opening width per frame, f20–30 |
| B | f43–48 | the lower slash starts after the faces have begun | order | polish | compare the keyframe times |
| C | f25–120 | about 4 s that is nearly static | all the energy goes into one later lunge | weakens | normal speed |
| D | f121–137 | the scale keeps accelerating, doubling about every 5 f | INFERRED: an ease-in with no linear stretch | weakens | plot camera distance, f97–145 |
| E | f125–136, f186–216 | the streaks cover the faces and pass outside the outline | depth: "corridor behind the mark" reads as "lines sprayed over the mark" | weakens / blocks | render f130 with the faces only and the streaks only |
| F | f137–147 | a near white-out, then 4 f of flat planes whose layout changes every frame | INFERRED: the camera passes through the face geometry rather than lining up with the opening | blocks | top and front views of the camera path against the cut, with clearance and near clip per frame |
| G | f148–172 | parallel diagonal streaks with no vanishing point | INFERRED: the streaks lie parallel to the image plane, not along the travel; possible strobing | blocks | overlay f150, f160 and f170; render a side view of the corridor |
| H | f173–184 | a wipe, then a 10-frame solid rust-brown frame | a hidden join reads as a blank or stalled frame | blocks | shorten the solid stretch to 1–2 f; check the colour across f184→186 |
| I | f185–192 | the pull-back starts at peak screen speed (about 951 %W/s, graph) | INFERRED: the outgoing camera has no ease-in | weakens | plot signed camera speed, f165–200 |
| J | f186–228 | no piece visibly lands last | INFERRED: the pieces move mostly in depth (matches the MOT-DEPTH-SHARE:Bridge warning) | blocks against the intent | render f186–235 with the camera locked at the lock-up; plot each piece's screen path |
| K | f281–342 | no glint visible; the graph is flat | INFERRED: not animated, or white on a clipped white cut | blocks against the intent | per-pixel difference against f281 inside the cut outline |
| L | f229–252, f281–342 | about 3.5 s of static hold | | weakens | normal speed |
| M | f262 on | MICAF is the smallest, lowest-contrast word | hierarchy | weakens, pending a check against the approved logo | render f300 at 960×540 against the lock-up |
| N | f350–360 | the faces step off at f350→351; only 3 f of black at the tail | | polish | |

## Against the intent
- **Shown:** the dark frame, the hairline tear, the faces filling, the push, the pull-back to the lock-up, MICAF then
  STUDIOS letter by letter, and the faces leaving first with the cut leaving last.
- **Not shown or contradicted:**
  - the tear "opening" (A);
  - the light coming from behind the mark (E);
  - passing through the cut (F);
  - a corridor with depth (G);
  - a hidden join (H);
  - the pieces settling with the keystone last (J);
  - the glint (K).
- **Must be checked at normal speed:**
  - the pacing;
  - the f24→25 snap;
  - the white-out and possible strobing (f137–172);
  - the stall and jolt at the join (f175–192);
  - the legibility of the write-on;
  - the length of the end hold.

**Most important single problem.** The central move doesn't read as passing through an opening into depth: pushing
through the cut into a corridor of light and back out through a hidden join (f121–192). It reads as a lunge into
flat parallel streaks drawn over the mark, then 10 frames of solid brown and a sudden reverse.
