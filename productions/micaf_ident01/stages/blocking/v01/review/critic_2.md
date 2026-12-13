# Critic 2: zero-context notes on blocking v01

The main session saved these notes, because the critic agent had no tool for writing files. The text is the critic's
own report, unedited apart from this header. The critic read only CRITIC_BRIEF.md, strips 01–04, onion.png,
motion.png and contact.png. These notes are evidence, not approval.

Sizes are the critic's estimates from the 160×90 strip thumbnails (±2–3 px) or the 320-wide contact sheet.

## Three most serious issues
1. **f173–188: the "hidden join" is not hidden (blocks).**
   - A brown plane wipes in over 2 frames (f173–174), then the frame is flat, featureless rust-brown for 10 frames
     (f175–184). Frame-to-frame change falls from about 0.24 to about 0.
   - The image then reopens very fast (f185–188), with pan speed up to about 951 %W/s.
   - Across the hold the camera goes from a forward rush to a pull-back.
2. **f125–174: the light is in front of the mark, and the "corridor" has no depth (blocks or weakens).**
   - Streaks spray across the faces and out past the mark's outline before the camera reaches the cut (f127–136),
     and again during the pull-back (f186–212).
   - In the corridor (f148–172) every streak is parallel at one angle, with no vanishing point. No single streak
     can be followed between frames.
   - Around f137–144 the frame is nearly white.
3. **f186–343: the "precision" beats cannot be read (weakens; the glint beat is missing).**
   - The three pieces show only as stepped or doubled edges under the streaks during a fast pull-back.
   - No frame shows the keystone landing last.
   - No glint is visible anywhere in f217–343.

## 1. Observed (timeline)
- **f1–12:** black.
- **f13–24:**
  - A dot grows into a diagonal hairline that lengthens faster each frame.
  - Faint pink fringe at f19–21; yellow-green fringe at f23–24.
- **f24→25:** in one frame the hairline becomes a filled, blown-out white wedge. The part of the line outside the
  wedge disappears.
- **f25–36:** the wedge holds still while its bloom grows.
- **f37–72:** the faces fade up evenly from black. They are dark red-brown at f49 and readable by f73.
- **f44–48:** the lower slash grows. It arrives about 20 frames after the wedge, after the faces have started.
- **f73–120:** the mark is centred and nearly still, with a very slow creep in.
- **f120→121:** the mark looks clearly larger, possibly a step. This is at the limit of measurement.
- **f121–136:** the push accelerates hard. From about f125 streaks spray out of the notch, over the faces and past
  the mark's edges.
- **f137–144:** the frame is filled with white and yellow streaks. Luma peaks near f140.
- **f143–147:** red and salmon planes (the walls of the cut) cross the frame in about 5 frames.
- **f148–172:** the corridor. Parallel diagonal streaks on black, all at one angle, with no convergence.
- **f173–174:** a brown-orange plane wipes in from the top left.
- **f175–184:** a flat rust-brown frame, browner and darker than any face colour in the lock-up.
- **f185–188:** black corners open and a huge mark appears.
- **f186–216:**
  - A fast pull-back that slows down.
  - The mark is cropped at the top of the frame until about f207.
  - A dark-red step sticks out below the left half (f193–204), and the orange edge is doubled around f205–212.
  - The outline reads as one block by about f213–216.
- **f217–228:** the bloom above the notch fades out.
- **f229 to about f255:** the mark is still shrinking slowly. No single frame shows a piece landing.
- **f254 to about f268:** MICAF appears letter by letter in small red type.
- **About f260–280:** STUDIOS appears in larger orange type. It starts while MICAF still reads "MI" or "MIC".
- **f281–343:** the lock-up is fully still for about 2.6 s. No glint is visible.
- **f344–350:** faces and type darken together.
- **f351–357:** the white cut alone fades to black.
- **f358–360:** black.
- **onion.png:** a large central black disc appears in no strip frame. Treated as a tool artefact.

## Issues
| ID | Frames | Observed | Inferred | Severity | Smallest test |
|---|---|---|---|---|---|
| I-1 | f173–188 | 2-frame wipe, 10 flat frames, then a very fast reveal; the camera reverses across the hold | the Bridge face is held too long at the join; the pan-speed peak is partly the estimator failing on a featureless frame | blocks | mean RGB and frame difference f170–192; a version with ≤ 2 flat frames |
| I-2 | f125–174 | streaks cross the faces; the corridor streaks are all parallel; f137–144 nearly white | the streaks are in front of the faces or not hidden by them; they lie in the mark's plane, not along the path | blocks or weakens | f132 and f197 without streaks; overlay lines on f150 and f165 |
| I-3 | f186–343 | pieces show only as stepped edges; no landing bump; no glint | the piece moves are small and partly in depth (MOT-DEPTH-SHARE:Bridge); the glint may be white on white or too small | weakens; glint missing | camera B frozen at its end pose; largest difference from f281 inside the cut |
| I-4 | f24→25 | the hairline is replaced by the wedge in one frame | one element is switched for another | weakens | white area inside the cut per frame, f18–50 |
| I-5 | f120→121 | possible step in the push | | weakens if confirmed | mark width per frame, f105–135 |
| I-6 | f253–280 | STUDIOS starts before MICAF finishes; MICAF is small, red on black | proportions come from the logo if it is approved, but the brand name's contrast needs checking | polish or weakens | first visible frame of each letter; MICAF luminance contrast |
| I-7 | whole | f1–120 nearly still; the creep turns into a lunge; the pull-back tail runs into the type; 63-frame still hold, then a 7-frame fade | | normal speed only | |
| I-8 | minor | pink to yellow-green fringe on the hairline; f131–176 is a full-frame, high-contrast field of moving stripes and needs a photosensitive check; the notch is cropped f186–207 | | polish; PSE check needed | |

## Against the intent
- **Shown:**
  - the dark frame;
  - the hairline;
  - the faces filling;
  - the push;
  - the pull-back;
  - letter-by-letter type;
  - the faces leaving with the cut last.
- **Not shown or weakened:**
  - the tear opening, which is a one-frame switch;
  - "through the cut into a corridor of light behind the mark";
  - the hidden join;
  - "keystone last";
  - "MICAF then STUDIOS", which overlaps;
  - the glint.

**Most important single problem.** At the turning point of the main move (f173–188), the "hidden" join is a 10-frame
flat brown card. All motion stops there, between a forward rush and a reversed pull-back.
