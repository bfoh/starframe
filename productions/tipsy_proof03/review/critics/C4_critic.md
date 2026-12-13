# Zero-context critic: Proof 03 candidate C (path C4), Workbench clay blocking

- **Source:** the `zero-context-critic` agent, 22 Nov 2026. It saw only `review/packs/C4/`: CRITIC_BRIEF, strips, onion, motion and contact. **This is AI critic evidence, not a blind test and not approval.**
- **Not blind:** the critic sees the final frames in the same strips, so it cannot give a blind reading of the word, and none was asked for.
- **Frame numbers:** "f N" below is the local review frame N. Global = N + 143.

## Production team verification of the critic's checkable claims (added after the report)
| Critic claim | Check | Result |
|---|---|---|
| Pan "kick" at f 17–23 (global 160–166) and fast opening | Plan: view rotation 11.9–12.1 °/s and speed 1.45–1.52 H/s, steady over global 144–172; camera_qc CAM-ACCEL/JERK/ANG-KICK found none | **Not in the camera animation** (MEASURED). The pixel estimator reads ~1–2 %W/s while a plain slab fills the frame (f 1–16). A steady 12 °/s turn from the first frame is real. Whether it reads as a lurch needs normal-speed viewing |
| "Stall and bump" at f 56–62 (global 199–205) | Plan: 11.5–10.8 °/s and 1.90–1.94 H/s through global 196–210 | **Not in the camera** (MEASURED). INFERRED: near and far parallax move in opposite directions there and cancel in the global pan figure |
| I–P "very tight", S–Y "look as if they touch" at the end | Hero-frame silhouette at 960x540: gaps T–I 14.0 px, I–P 18.0 px, P–S 9.0 px, S–Y 14.3 px; outline gaps 0.100 / 0.131 / 0.062 / 0.106 H | **Contradicted for the letters.** I–P is the widest gap. **Confirmed for the posts:** the I and P piers stand side by side and read as one double block |
| Change after the camera stops (f 135–168) | Raw PNGs (not the mp4): mean change 0.3–2.1 grey levels per frame over global 283–311 while the camera is within 4 mm of C | **Confirmed.** Cause SUSPECTED: Workbench cavity/shadow sampling varying per frame, not camera motion (not tested). Irrelevant to Cycles or EEVEE look-dev, but it would read as shimmer in a Workbench preview |
| Horizon crossing the lower letters | Hero frame: the navy/ground boundary lies near the letter bases | **Confirmed.** It is the far edge of the floor plane, close to the true horizon, which a level camera at mid-word height puts inside the word's band. This is a look-dev and composition item (D-P3-5) |
| Letters readable from the opening (Y f 1, S ~f 17, P ~f 25) | Proxy: C has 2–3 letters recognisable over global ~160–235 (`stages/wb/C4_metrics`) | **Consistent** |

---

# Critic report (verbatim)

I looked only at these files in `review/packs/C4/`: `CRITIC_BRIEF.md`, `strips/strip_01.png`, `strips/strip_02.png`, `onion.png`, `motion.png` and `contact.png`. I did not judge lighting or materials. I read frame positions by eye from the small strip cells, so they are accurate to about ±2 frames. Graph positions are read off the axes of `motion.png`.

## 1. Opening (f 1–56): what the forms look like and whether it is interesting
**OBSERVED**
- **f 1–16:** A large grey tilted slab, like a pitched roof or an open box lid, sits on a dark block and fills about two-thirds of the frame. It is cropped at the top and left. A smaller grey block sits at mid-right, and the background is navy. The camera is low and looks up, so the slab looms. That part does feel like big, unexplained architecture.
- **But a letter is in shot from frame 1.** At the top-left corner of f 1 (contact cell f1) the fork of a **Y** is visible, cropped. A curved **S** fragment comes in at the right edge around f 8–12 and is a whole, readable **S** by about f 17–20. A **P** appears left of the Y around f 17–24 and is readable by f 25.
- **f 25–56:** The frame plainly reads as the letters **P Y … S** on grey posts (contact f31, f47), with the slab behind them. The S has a long dark "tail" to its left (f 37–60), which looks like a smear or comet trail.
- **f 1–17:** Almost nothing moves (pan speed about 1–2 %W/s, with a small hump and dip around f 5–12). Then the speed jumps (see Q3).

**INFERRED**
- The slab is probably not a separate building. It looks like the very deep extrusion of a letter seen almost side-on, most likely the **T's crossbar**: it shortens as the T comes in at the left (f 85–96), and it is gone once the T faces the camera (f 107–122). The S's "tail" is its own extrusion side. If so, the slab is the one form that really is a disguised letter. The S, P and Y are not disguised, because their faces turn towards the camera almost at once.
- **Is the opening interesting?** Only for about the first 0.7 s, and only because of the slab's scale and diagonal. The mystery is given away straight away by a Y in frame 1 and a full S and P inside the first second. After that it reads as "signage letters on posts", not architecture.

**Severity:** blocks (against the intent). **Smallest test:** show f 1, 25 and 40 to someone who does not know the word and ask what they see. Alternatively, plot the angle between the camera's view direction and each letter's face normal over f 1–56: any letter facing the camera at less than about 30° is readable.

## 2. Depth: can you tell the forms stand at different distances?
**OBSERVED**
- **Overlap:**
  - The S goes behind the slab and dark blocks over f 69–84 and is gone by about f 85–102.
  - From about f 103 it reappears overlapping the Y.
  - A thin bar between P and Y (f 69–96) slides behind the P, and from f 121 comes out on the P's left as the **I**.
- **Parallax:** Over f 61–84 the P and Y drift right while the S drifts left and shrinks. They move in opposite directions, which is the clearest sign of depth in the shot. Over f 73–96 thin posts slide past each other at different rates.
- **Size and perspective:**
  - The slab's top edge recedes strongly (f 1–56).
  - The S's extrusion tail (f 37–60) and the dark offset copies behind P and Y (f 97–120) show depth.
  - The bar that becomes the I looks much smaller and lower than the P at f 77 (contact) and in f 92 (strip).
- **Letter order changes:** Before f 85 the order is **P Y S**, and **P | Y** with the bar. By the end it is **T I P S Y**. The S and the I each cross behind a neighbour.
- **Final frame (f 140–168):** Most depth cues are flattened on purpose. The only remaining hint is that the posts differ in width (see Q5).

**INFERRED:** Depth reads clearly from about f 37 to f 127. The strongest cue is the opposite-direction parallax in f 61–84. Swapping the letter order through overlap is the shot's real "concealed relationship": the word is hidden, but the letterforms are not.

## 3. Camera: deliberate and graceful?
**OBSERVED (from the `motion.png` pan-speed curve, checked against the strips)**
- **f 1–17:** A near-static creep (about 1–2 %W/s) with a small hesitation around f 5–12.
- **f 17–23: kick.** Speed climbs from about 1.5 to about 15 %W/s in about 6 frames. This matches VID-PAN-KICK [19]. In the strips, spacing between frames is clearly wider in row 3 (f 25–36) than in row 1.
- **f 23–56:** The fastest stretch of the whole shot (about 13–15 %W/s, which is VID-PAN-SPEED 14.83). It falls in the "mysterious" opening.
- **f 56–62: stall and bump.** Speed falls to almost zero by about f 60, spikes once at about f 61, dips again at about f 62, and is back to about 9 by f 66. In the strips the character of the motion changes around f 60: before it, everything drifts together; after it, P and Y hold roughly still while the S moves the other way.
- **f ~75:** A small dip (about 9 to about 7.5). **f 85–97:** about 11–12. **f 97–121:** slow fall to about 9.
- **f 121–137:** Slows to zero over about 12–16 frames. **f 137–168:** Pan speed is exactly flat at zero.
- The frame-to-frame change curve has sharp spikes at about **f 93, f 99 and f 108–110**. At f 109 a spike sits right next to a dip.
- After the pan stops (f 135–168), frame-to-frame change stays non-zero (about 0.002–0.005 with spikes), and mean luma jitters. The strips show no visible motion there.
- CAM-CROSSING 4.0 is flagged "outside guide". I cannot tell from the frames what that metric refers to.

**INFERRED**
- The speed profile is back to front for the intent: it is fastest when the shot should be slow and contemplative (f 23–56).
- The f 17–23 ramp is likely to read as a lurch out of a hold.
- The f 56–62 collapse may be one of two things:
  - **(a)** A real stall or reversal in the camera curves. That would be a bump.
  - **(b)** A measurement effect where the orbit pivot passes through the middle of the scene, so foreground and background cancel out in the global pan figure. That might not be visible.
- The spike next to a dip at f 108–110 is consistent with one uneven frame step, either a short step followed by a long one, or a key with a bad tangent.
- The leftover change after f 135 is probably anti-aliasing or encode noise, not camera movement. That is not verified.

**Severity:** the f 17–23 kick and f 56–62 stall weaken the shot; f 108–110 is polish or needs checking.

**Smallest test:** export the camera's world location and rotation for every frame and plot linear and angular speed. If the f 17–23 ramp and the f 57–62 dip appear there, they are in the animation; if not, they come from the estimator. Also diff the raw rendered frames at f 140–168, not the mp4.

**Needs normal-speed viewing:**
- Whether f 17–23 reads as a whip.
- Whether f 57–62 reads as a hitch.
- Whether the f 121–137 slowdown lands as a settle or a dead stop.
- Whether f 135–168 shimmers.

## 4. Letter level: when can each letter be identified?
All OBSERVED.

| Letter | First fragment | Readable as the letter | Notes |
|---|---|---|---|
| Y | f 1 (fork at top-left, cropped) | about f 1–12 partly; clearly from f 25 | S overlaps it f 103–120 |
| S | f 8–12 (right edge) | about f 17–68 | Partly hidden f 69–84; not visible about f 85–102; merged with Y f 103–120; clean from about f 121 |
| P | f 17–24 | from f 25 | The I overlaps it f 121–127 |
| T | f 85 (a "[" shaped piece at the left edge) | from about f 97 | |
| I | thin bar between P and Y, f 69–96 (looks like a post, not a letter) | from about f 128 | Hidden behind P about f 97–120; overlaps P f 121–127 |
| Whole word TIPSY | about f 125–128 (I still touching P) | clean from about f 133 | |

## 5. Final composition (f 140–168)
**OBSERVED**
- From about f 137 to f 168 the frame is static, a hold of about 1.3 s. TIPSY spans about 61% of the frame width.
- **Centring:** The horizontal margins are about 60 px on the left and 66 px on the right in a 322 px contact cell. The word sits about 1% left of centre, roughly centred. Its vertical centre is at about 48% of frame height.
- **Spacing is uneven:**
  - T–I: moderate gap.
  - **I–P: very tight.**
  - P–S: wider.
  - **S–Y: very tight.** At strip size the S's upper-right end and the Y's left arm look as if they touch.
- **Posts:** There are five, but the **I and P posts stand side by side and touch**, making one double-width block with a seam. Under the word you see four "legs", not five. All posts run off the bottom of the frame.
- The line where navy meets the dark ground seems to cross the lower part of the letters. This needs a full-resolution check.
- A lighter grey patch sits in the lower-left corner (contact f138, f153, f168).
- Nothing in the final frame reads as a numeral or symbol.
- **During the move:**
  - **f 103–120:** the S over the Y makes a glyph like **"$" or "¥"**.
  - **f 121–127:** the I fused to the P looks like a thick-stemmed P, so the word reads "T PSY" or "TPSY".

**INFERRED:** The tight I–P and S–Y pairs and the touching I/P posts are probably small alignment errors in the solved camera or letter positions. They are not an intended kern.

**Severity:** weakens to polish. **Smallest test:** measure letter and post bounding boxes at full resolution on f 168 and check for a zero-pixel gap between S and Y and between the I and P posts. Render a top view at f 168 to see whether those pairs actually intersect in 3D or only line up in the picture.

## 6. Anything that breaks the illusion
**OBSERVED**
- There is no cut, and no letter visibly changes shape.
- **The S drops out at about f 85–102.** Its occluders are dark forms on a dark navy ground, so in the strips it looks more like it fades or vanishes than like it is hidden.
- **f 103–120:** S and Y overlap. The strips cannot show whether this is real geometry intersecting or just a coincidence of perspective.
- **f 121–127:** I and P overlap.
- The S's extrusion tail (f 37–60) looks like a smear rather than a solid side.
- The frame-to-frame spike next to a dip at about f 109–110 may be a one-frame pop or uneven step. I cannot see it in the strip cells.

**INFERRED and to check at normal speed:**
- Whether the S's disappearance reads as occlusion or as vanishing.
- Whether f 109–110 shows a hitch.

Test: a top view or wireframe pass over f 100–127 to confirm there is no real intersection.

## Against the stated intent
- **"At first mysterious monumental architecture": not shown.** Only the slab (f 1–16) supports it, and a Y is already in frame from f 1. S and P are readable within the first second.
- **"Then a concealed relationship": partly shown.** The word is hidden, because the order is scrambled (P Y S, then P | Y) and fixed through occlusion. The letterforms are not hidden.
- **"Finally one moment where five forms resolve into a single word": not shown as one moment.** The word builds up in stages:
  - P and Y are readable early.
  - The T arrives about f 97.
  - The S separates from the Y about f 117–121.
  - The I comes out from behind the P about f 121–130.

  The resolve is spread over about 1.5 s (f 97–133). It also arrives at the same time as the camera slows, so there is no single click.

## Most important single problem
The forms read as ordinary letters almost from frame 1 (Y at f 1, S by about f 17, P by f 25), so the shot never has a "mysterious architecture" phase. The word then builds up letter by letter over f 97–133 instead of five abstract forms snapping into a word at one moment.
