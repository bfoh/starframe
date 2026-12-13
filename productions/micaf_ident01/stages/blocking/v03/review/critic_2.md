# Zero-context critic 2: blocking v03

Saved by the main session from the agent's final report (agent ac559a8eb7db606b1, 30 Nov 2026). The critic read only
`review/` (CRITIC_BRIEF.md, strips 01–04, onion, motion, contact). Its notes are evidence, not approval. The main
session's checks against measurements are in `../BLOCKING_V03_REPORT.md` §4.

---

I read only the files the brief allows: CRITIC_BRIEF.md, strips/strip_01.png to strip_04.png, onion.png, motion.png and contact.png in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v03/review/. There are 360 frames at 24 fps (15 s). Frame numbers come from the strip labels. Positions are estimated by eye from 160 px strip cells and the 320 px contact cells, so treat them as accurate to about ±2 px or ±1 frame. Frame numbers read off motion.png are about ±2 frames.

# THE THREE MOST SERIOUS ISSUES

## 1. The push through the cut loses the light, then floods the frame (f121–169). Blocks.
**OBSERVED**
- **f121–126:** the V is still white with a halo.
- **f127–138:** as the camera speeds up, the V turns cream and then peach, and its halo fades. The camera gets closer to the light, but the light gets less bright and more coloured.
- **f139–145:** the V becomes a large salmon triangle with a dark brown rim about 3–4 px wide (in a 160 px cell). The mark's red and gold surface streaks draw across it (f141–144). At f145 that brown rim is the last thing visible, as a diagonal band in the lower-left corner.
- **f145–150:** almost the whole frame is pink-red.
- **motion.png:**
  - Mean luma rises from about 0.08 (around f110) to 0.508 (around f146), then falls to about 0.05 by around f170.
  - Frame-to-frame change rises from about f115 and peaks at 0.248 (around f150–155). It dips around f147, between two humps.
  - Global pan speed goes off the top of the chart for about f131–169, and the red flag lines cover the same span.

**INFERRED**
- The cut is no longer drawn as an opening of light. It reads as a solid pale plate with dark walls, perhaps lit sides of extruded cut geometry or an outline material, with the breakup streaks in front of it. So "passes through the cut" reads as a crash into a plate followed by a pink flash.
- Without motion blur, the f131–169 span may strobe at 24 fps.
- The brief lists a plan-metric FAIL named PLAN-ENTRY-STEP. I cannot read that QC file. My guess is that it concerns this entry around f144–147, where luma peaks and the change curve dips.

**Why it reads wrong.** This is the thesis move ("pushes toward the light in the cut… passes through the cut"), and here the light gets dimmer and turns into a surface just before we enter it.

**Smallest test**
- Sample peak luminance and saturation inside the V mask for every frame f100–145. If peak luminance falls while saturation rises, the light is being lost.
- Render f138, f142 and f145 with the breakup streaks hidden. If the brown rim stays, it belongs to the cut geometry.
- **Needs real-time viewing:** whether f120–170 strobes or reads as a flash.

## 2. The closing bookend does not mirror the opening (f343–360). Blocks the ending the intent describes.
**OBSERVED**
- **f343–350:** the block and the type fade down through dark red-brown. The white V and slashes stay bright.
- **f350→f351:** the V wedge collapses to hairlines in one frame.
- **f351–356:** there are two separate parallel hairlines, both glowing, and they shorten.
- **f357:** two separate dots, about 15 px apart in a 160 px cell.
- **f358–360:** black. That is only 3 frames before the film ends.

The opening was a single spark at f13, at roughly (0.44, 0.57) of the frame. The closing dots sit at roughly y 0.46, higher than the spark. Everything from "faces leave" to "last spark" lasts about 15 frames (0.6 s). The opening's equivalent beats ran about f13–32.

**INFERRED**
- The close is the two cut pieces retracting at the same time, not one hairline running back along its own path.
- The lock-up sits higher in the frame than the opening mark, so the end point does not land on the start point on screen.

**Why it reads wrong.** The intent asks for one hairline returning to its origin and a last spark going out. On screen there are two lines, two points, no single spark, a one-frame snap and almost no black to land on.

**Smallest test**
- Count connected bright components and take the brightest-pixel centroid at f13 and at each frame f351–357. The intent implies one component that ends at the f13 centroid.
- **Needs real-time viewing:** the pace, and whether the snap reads.

## 3. The reveal (f222–246) reads as an "M" with a black notch, then a flat grey triangle, and its three steps happen almost at once. Weakens.
**OBSERVED**
- **f222–238:** the mark is assembled as a red left piece, a cream middle piece and an orange right piece, with a black V-shaped gap at the top. Its outline reads as an "M", not the block.
- **f239–240:** a dark grey triangle fills the gap.
- **f241–243:** the triangle is mid to light grey.
- **f244–246:** it is white, and the middle piece takes on its colour.

So within about 8 frames the middle piece turns from light to colour, its light goes out, and the cut lights white. At strip scale I cannot see whether the colour change runs bottom to top.

**INFERRED**
- The cut's emission ramps up from 0 with no glow. Its middle values read as an unlit grey surface inside the brand mark, not as light coming on.
- The intent's order (middle piece takes its colour, then its light goes out, then the cut lights) has been squeezed into one event.

**Smallest test**
- Sample RGB at the V's centre and along the middle piece's long axis (bottom, middle, top) for every frame f225–250. This shows the order of the three events and the grey plateau.
- **Needs real-time viewing:** whether the grey reads as a fade or a pop.

# OTHER ISSUES
1. **The cut widens in a snap (f25→f27).** Weakens.
   - **OBSERVED:** from f16 to f25 the hairline grows slowly from the spark toward the upper right. At f26 it is a wedge with a flat top. At f27 it is the full V.
   - **INFERRED:** the widening keys are too close together.
   - **Test:** measure the width of the cut's bright area for every frame f20–32.
   - **Needs real-time viewing:** whether this reads as "tearing open" or as a pop.

2. **The faces fill in as a uniform fade through muddy brown (f37–85).** Weakens.
   - **OBSERVED:** the whole block brightens at once. Over f43–60 it reads as desaturated dark brown (contact f66), not red-to-orange. The type does the same at f262 ("ST" is dim brown).
   - **Test:** sample hue and saturation at the block centre for f37–90.

3. **The first act is nearly static (f33–110, about 3.2 s).** Weakens.
   - **OBSERVED:** at contact scale the mark is about 88 px wide at f66 and about 93 px at f99, so the push barely shows. Frame-to-frame change and pan speed are close to 0 until about f115.
   - **Then:** all the energy arrives in f115–170.
   - **Test:** measure the mark's bounding-box width for every frame f33–144.
   - **Needs real-time viewing:** whether this reads as anticipation or as a stall.

4. **The halo spills over the mark's top edge (f33–110).** Polish.
   - **OBSERVED:** the glow around the V spills above the block (contact f34, f66, f99), so the top edge near the V is lost.

5. **There are grey and slab-like bars in the bar field (f157–177).** Weakens.
   - **OBSERVED:**
     - Several bars are desaturated grey (contact f164). They read as unlit geometry, not light, and grey is not in the brief's red, orange and gold.
     - Wide flat orange slabs with hard edges cross the frame (f159–173).
   - **What is shown:** the red-then-orange-then-gold order is there in time: pink-red f145–152, orange and gold f153–170, a single gold bar at f178.
   - **Test:** sample bar colours at f160, f168 and f175.

6. **The bars may not go out "one by one" (f169–178).** Needs real-time viewing.
   - **OBSERVED:** about 9–10 bars are gone within about 9 frames, roughly one per frame.

7. **The "Cut." is not visible (f180/181).** Weakens if a visible cut is intended.
   - **OBSERVED:** the single gold bar is in the same place in f178–181. There is no change of framing, so the strips show no cut.
   - **motion.png:** the largest pan-speed spike in the film (271 %W/s) is at about f182, with a smaller one at about f173. This matches the VID-PAN-SPEED warning.
   - **INFERRED:** either the cut is an exact match cut with a small mismatch, or the widening diagonal bar is being misread as a pan.
   - **Test:** make difference images f179–183 and overlay the bar outlines at f180 and f181.
   - **Needs real-time viewing:** whether a jump is visible.

8. **The middle piece "made of light" does not look like light (f185–200).** Weakens.
   - **OBSERVED:**
     - It is a flat, hard-edged cream shape with no glow (contact f197), while the opening's cut has a large halo.
     - It is cropped by the top of the frame and holds still for about f187–200 before the pull-back starts.

9. **The beams read as a spray (f199–216).** Polish; needs real-time viewing.
   - **OBSERVED:** the red and orange "beams" are scattered short jagged dashes, not continuous beams.
   - **What is shown:** they do rise from the lower left and descend from the upper right, and the pieces resolve by about f224–226.
   - **Also:** the pull-back continues slowly to about f250. The mark is about 98 px wide at f229 and about 86 px at f262 (contact scale).

10. **The glint is missing and the hold is dead (f281–342).** Weakens.
    - **OBSERVED:**
      - I cannot see any glint in any frame from f246 to f342.
      - Contact f295 and f327 look identical.
      - Frame-to-frame change is flat from about f252 to about f340.
    - **INFERRED:** the glint is absent, or it is a white highlight on a cut that is already white and so cannot show.
    - **Test:** take the per-frame maximum absolute difference inside the cut mask for f246–342.

11. **The type timing and hierarchy need checking (f254–280).** Polish; check against the approved logo.
    - **OBSERVED:**
      - MICAF arrives one letter at a time over f254 to about f262. STUDIOS starts at about f259–260 and completes at about f279. The overlap is only about 2–4 frames, so it will probably read as one word after the other.
      - In the lock-up, "MICAF" is visibly smaller and shorter (about 47 px wide) than "STUDIOS" (about 87 px wide, the full width of the block).
      - In the strips the type is illegible. In the contact sheet it is legible.
    - **Needs checking:** the size relationship against the approved logo, and legibility at full resolution.

12. **The white light briefly tints (f19, f23–24, f31–32).** Polish, low confidence.
    - **OBSERVED:** a magenta tint at f19 and a yellow-green tint at f23–24 and f31–32 around the white hairlines.

**Onion skin.** The trail is dominated by the bar field. Every bar shares one slant (about 55–60°) and leaves a straight trail, with no arcs. That is consistent with a straight dolly. The lock-up shows as a dark silhouette with a soft round glow. The onion adds nothing to the issues above.

# OBSERVED TIMELINE
| Frames | What is on screen |
|---|---|
| f1–12 | Black. |
| f13–15 | A spark, a dot of about 1–2 px. |
| f16–25 | A hairline grows from the spark toward the upper right. |
| f26–28 | It snaps open into the V. A second spark appears below at f27. |
| f28–32 | A second, lower slash grows. |
| f33–48 | The white V and slashes with a large halo. A faint brown block appears from about f37. |
| f49–96 | The block fades up to red-to-orange. Almost no motion. |
| f97–120 | A slow push. Streaks start on the surface from about f112. |
| f121–144 | The push accelerates. The surface breaks into red and gold streaks. The V dims to cream and salmon and gains a brown rim. |
| f145–156 | Frame-filling pink-red slanted bars, the brightest frames of the film. |
| f157–168 | Thinner orange and gold bars, some grey bars, wide orange slabs. |
| f169–178 | The bars go out, leaving one gold bar. |
| f178–181 | The bar continues with no visible cut. |
| f181–192 | The bar widens into a flat cream parallelogram. |
| f193–200 | Hold, cropped at the top of the frame. |
| f199–228 | Pull-back. Red dashes rise from the lower left, orange dashes descend from the upper right, and the pieces form. |
| f222–238 | The mark reads as an "M" with a black V notch. |
| f239–246 | The V goes dark grey, then light grey, then white. The middle piece takes its colour. |
| f246–253 | Lock-up with no type yet. |
| f254–280 | MICAF, then STUDIOS, letter by letter. |
| f281–342 | Static hold, no visible event. |
| f343–350 | The block and type fade. The V stays white. |
| f351–356 | Two hairlines. |
| f357 | Two dots. |
| f358–360 | Black. |

# AGAINST THE INTENT
**Shown**
- The dark frame.
- The spark (very small).
- The hairline tearing open along the cut.
- A second, lower cut a moment later.
- The red-to-orange block with a white V and slashes.
- An accelerating push (visible only f115–144).
- The surface breaking into streaks in its own colours.
- A frame-filling field of slanted bars, in the order red, then orange, then gold.
- The bars thinning to a single gold bar.
- The bar widening into the middle piece.
- The pull-back.
- Red building from the lower left and orange from the upper right.
- The cut lighting white.
- MICAF and STUDIOS letter by letter.
- The faces and type leaving.

**Not shown as described**
- The cut "widens from the hairline": it happens as a 2-frame snap (f25–27).
- "Toward the light in the cut": the light in the cut dims and turns into a surface before we enter (f127–145).
- Bars "of light": some are grey and some are flat slabs.
- "Cut.": not visible on the strips (f180/181), with a measured pan spike at about f182.
- The middle piece "made of light": it is flat, with no glow.
- The middle piece turning to its colour "bottom to top", then its light going out, then the cut lighting: compressed into about 8 frames (f239–246), with a grey triangle. The direction cannot be resolved in the strips.
- STUDIOS starting "while MICAF is still arriving": only about 2–4 frames of overlap.
- The "single glint": not visible anywhere.
- The cut closing "into a hairline that runs back to the point where it started": two hairlines, two points, apparently not at the start point.
- "A last spark goes out": no single spark (f357).

**Feel.** "Precision" is present in the opening and the lock-up. "A promise of light" breaks at the moment it matters most (f127–145). "A studio that opens stories" is weakened by the ending: it shuts, it does not echo the opening.

# NEEDS REAL-TIME VIEWING (review.mp4)
- Whether the spark at f13–15 registers.
- Whether the snap at f25–27 reads as a tear or a pop.
- Whether f33–110 reads as anticipation or a stall.
- Whether f120–170 strobes, and whether the luma swell at about f146 reads as a flash.
- Whether the bars go out one by one.
- Whether there is a visible jump at about f181–182.
- Whether the beams read as beams.
- Whether the grey V phase reads as a fade.
- The type overlap, and legibility at full resolution.
- The 0.6 s ending with 3 frames of black after it.
- Sound, which the strips cannot show at all.

# MOST IMPORTANT SINGLE PROBLEM
As the camera pushes "toward the light in the cut" (f127–145), the light stops being light: the V dims to salmon, gets a dark brown rim and is covered by streaks, so the central move reads as a crash into a pale plate and a pink flash rather than a passage through the light.
