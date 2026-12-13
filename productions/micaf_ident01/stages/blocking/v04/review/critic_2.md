# Zero-context critic 2: MICAF ident 01, blocking v04
(The agent's report as returned, 1 Dec 2026. It read only CRITIC_BRIEF.md, strips/strip_01–04.png, onion.png,
motion.png and contact.png in this folder. Evidence, never approval.)

# MICAF ident 01, Direction A "Light in the cut", blocking v04: zero-context critique

I read only these files in /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v04/review/ : CRITIC_BRIEF.md, strips/strip_01.png to strip_04.png, onion.png, motion.png and contact.png.

Caveat: each strip frame is about 160x90 px. Sizes and positions below are approximate readings from those thumbnails. Frame positions read off motion.png are ±3 frames.

---

## The three most serious issues

### 1. The cut stops being light just as the push begins, and no "window" ever opens (f113–146). Severity: blocks
**OBSERVED**
- f97–112: the V and both slashes are solid white on the red and orange faces.
- f113–120: a halo grows around the V. From about f116 the faces (orange side first) start breaking into streaks.
- f121–124: the V's white fill turns pale grey and translucent.
- f125–132: only thin white outline lines are left (the rim). Inside the V arms it is dark, with a few streaks (contact f132).
- f121–144: the whole block becomes red, orange and gold streaks with black holes in them. Inside the V is never brighter than the faces, and is often darker. In f139–144 the area between the arms near the top edge is close to black.
- f143–145: one white arm slides off at lower left. From f146 the frame is all streaks.
- The film's brightest moment (mean luma peak about 0.48, near f147) comes after the pass-through, in a washed salmon field, not inside the cut.

**Why it reads wrong (light, continuity):** The intent says the camera pushes toward the light in the cut, the inside opens like a window onto a separate field of bars, and the camera passes through the cut. On screen the light drains out of the cut exactly as the push speeds up. The faces break into the same slanted streaks at the same moment, so there is no inside versus outside. The pass-through reads as diving into a shattering surface, not flying through an opening. This is the idea Direction A is named after.

**INFERRED:** The face breakup and the window are timed together and share one look (same slant, same palette). The cut's own light is swapped for a rim before the window has anything bright to show.

**Smallest test:** For f100–146, compare per-frame mean luma inside a cut-interior mask with the luma inside a face mask. The intent needs the inside to be at least as bright as the faces the whole way, and getting brighter into the pass. Then render one A/B pair of stills at f132 and f140 with the face breakup held off until after f145.

### 2. The ending squeezes six beats into about 14 frames (f338–351). Severity: weakens, possibly blocks. Real-time check needed
**OBSERVED**
- f337: full lockup.
- f338: a black notch opens at the upper right of the orange piece.
- f339–340: a black diagonal band runs through the middle (the keystone area).
- f341–343: the red shrinks toward lower left and the orange toward upper right. The type dims all at once.
- f343–345: the lower cut goes out.
- f345: the white V is alone.
- f346–347: it shrinks to a line with a small head.
- f348–350: the hairline shortens toward its lower-left end.
- f351: at most a faint dot.
- f352–360: black (9 frames).
- For comparison, the opening from spark to full mark took 60 frames (f13–72).

**Why it reads wrong (timing):** "Faces and type wipe away", "lower cut goes out", "upper cut closes into a hairline", "runs back to the point where it started" and "a last spark goes out" each get 1–4 frames. At 24 fps most of these will not register as separate events. The last spark is about 1 frame and barely above black. The exit reads as a collapse, not as the precise reverse of the opening.

**INFERRED:** The exit is a reversed build compressed into the gap between the end of the glint (about f336) and a fixed black tail.

**Smallest test:** Watch review.mp4 at normal speed from f330 and list which exit events can be named. Write a table of each event's first and last frame. If the problem is confirmed, test a retime of f330–360 only.

### 3. The hairline-to-cut opening pops, and the lower cut lands on top of it (f25–32). Severity: weakens
**OBSERVED**
- f13: a spark (a 1–2 px dot).
- f14–25: it grows over 13 frames into a diagonal hairline running lower-left to upper-right, extending mostly toward the upper right.
- f19: for one frame the hairline's glow is pink/magenta, while f18 and f20 are white (low confidence at this size).
- f25 to f26 to f27: the line becomes a half wedge, then the full white V triangle, in 2 frames.
- f27: the lower cut's first dot appears, 1 frame after the widening starts.
- f28–32: the lower cut grows, with a warm yellow glow at f31–32 (mean luma bump near f32).
- f33–45: the cuts hold while the glow fades.

**Why it reads wrong (timing):** "The cut widens from the hairline" becomes a 2-frame switch, not a widening. The "moment later" between the two cuts is about 1 frame, so they read as one event. The hairline takes 13 patient frames and is then followed by a snap.

**Smallest test:** Plot white-pixel area per frame for f20–35, measured separately for the upper-cut and lower-cut regions. Then watch 0–2 s at normal speed.

---

## Further issues

4. **The bars do not go out one by one, and the single gold bar is not held (f145–181). Severity: weakens.**
   - OBSERVED:
     - f145–156: a dense field fills the frame (salmon/red, orange and gold, all at one slant of about 55–60°).
     - f156–158: the dense near layer drops out within about 2 frames, and black appears between the bars.
     - f158–168: roughly 10–15 orange and gold bars remain.
     - f169–179: about 6 bars fall to 1–2. They mostly dim to brown and shorten rather than switch off, and their fades overlap.
     - f180: the only frame where the gold bar is alone. By f181 it is already hard-edged and widening.
   - Partly shown: "nearest first" (the red layer goes first, as a group).
   - Not legible: "one by one".
   - The hinge beat "a single gold bar is left. Cut." lasts about 0.04 s.
   - This is consistent with the PLAN-BAR-ONEBYONE fail listed in the brief.
   - Test: count bars per frame for f150–182 (connected components above a luma threshold). One-by-one would show step-downs with holds. Also count the frames that contain exactly one bar.

5. **The "red near" layer reads salmon/pink and washed out (f145–152). Severity: weakens.**
   - OBSERVED: The near layer is a light salmon, not the deep red of the faces at f73–108. These are the brightest frames of the film.
   - INFERRED: Overlapping emissive bars add up and desaturate or clip.
   - The red, then orange, then gold depth order therefore reads mostly as orange and gold.
   - Test: compare mean hue and saturation of the bar pixels in f146–150 with the face red at f80.

6. **Possible pops at f181–188 and f248–250, plus a pull-back that is not visibly "already" moving. Severity: weakens/polish. Real-time check needed.**
   - OBSERVED, f181–187: the bar widens from a line into a wide parallelogram in about 6 frames.
     - Mean luma jumps from about 0.02 to about 0.17.
     - Global pan speed hits the top of its scale (about 49.9 %W/s) near f186.
     - On screen the keystone keeps getting bigger until about f192–194 and only shrinks from about f195. So the widening hides the pull-back, and the intent's "camera already pulling back" is not visible.
   - OBSERVED, f248: thin white outlines appear on the V. This is the "edge first" phase, and it lasts 1 frame.
     - f249–250: full white fill with a large soft halo spilling onto the black.
     - The pan speed spikes to about 35 near f253 (±3).
     - Smaller pan spikes appear around f210–224 while the beams arrive.
   - INFERRED: The pixel-based pan estimator may be reading shape change and bloom as camera pan. A start with no ease on the second camera would also fit the CAM-EASE-ENDS-START fail and the VID-PAN-KICK warning listed in the brief.
   - Test: render f180–200 every frame with only the camera moving (beams and widening hidden) to separate a camera kick from shape change. Watch f240–256 at normal speed.

7. **Near-static hold between fill and push (f73–108). Severity: polish. Real-time check needed.**
   - OBSERVED:
     - Mark width goes from about 45 to 48 px out of 160 over about 1.5 s.
     - The push becomes visible about f109 and strong from f121: about 60 px at f121, about 98 px at f133, about 140 px at f138.
   - The acceleration curve itself matches "accelerating". Whether the hold reads as a breath or a stall can only be judged at speed.

8. **The keystone touches the top edge of the frame (f190–204, contact f197). Severity: polish.**
   - OBSERVED: The upper-right end of the parallelogram kisses the top edge, and the lower left of the frame is empty until the beams arrive.

9. **Glint (f290–336). Severity: polish.**
   - OBSERVED: At f290–296 the glint starts at the V's upper-left corner as a soft white blob above the mark, sitting on black (contact f295). It reads like a smudge, not light running along an edge.
   - The lower-cut glint (about f314–336) is a small, dim point at this resolution.
   - Check at 480x270 and at normal speed.

10. **Type hierarchy (f254 onward). Severity: polish, or not an issue if it matches the approved logo.**
    - OBSERVED: MICAF is red, darker, and about one-third the width of STUDIOS (contact f295). The orange STUDIOS dominates.
    - On exit (f340–345) the type dims as one block. I cannot resolve any letter order at this size.
    - Test: silhouette and lockup comparison against the approved logo.

11. **Build texture (f217–229). Severity: polish, low confidence.**
    - OBSERVED: The left and right pieces stay streaky and ragged-edged until about f228. The orange piece's right edge still looks soft at f229.

**Onion (onion.png)**
- OBSERVED: It is dominated by the bar field's parallel diagonal streaks, all at one slant. It also shows the pale keystone at upper right, red beam streaks at lower left, and the orange STUDIOS. The mark area is a solid black rounded rectangle, and part of the "U" is covered.
- INFERRED: The mark is on screen in more than half the frames, so it was probably removed as background. That would make the black box an artefact of how the onion is made, not something that happens in the film.
- The onion shows no camera arc and no overshoot. The only useful read is that the slant of the bars is consistent.

**Motion plot (motion.png), observed**
- Frame-to-frame change:
  - Near zero until about f120.
  - Rises from about f125 to a peak of about 0.24 around f150–160, with a dip near f149.
  - Near zero again by about f170.
  - Small step near f186, a hump at f200–225 (about 0.03), a blip near f253, and a tiny blip near f350.
- Red dashed markers fill about f135–169. Orange vertical markers sit at about f13, f135 and f169 (INFERRED: beat-window boundaries).
- Pan speed is off-scale over the black head and tail (INFERRED: an artefact of black frames).

---

## Observed timeline (24 fps)

| Frames | Time | On screen |
|---|---|---|
| f1–12 | 0.00–0.46 s | Black |
| f13–15 | 0.50 s | Spark, a 1–2 px dot left of centre |
| f16–25 | 0.62–1.00 s | Hairline grows diagonally (lower-left to upper-right) with a glow; pink glow at f19 |
| f26–27 | 1.04–1.08 s | Hairline snaps into the white V triangle |
| f27–32 | 1.08–1.29 s | Lower cut strikes and grows, warm flash at f31–32 |
| f33–45 | 1.33–1.83 s | White cuts hold on black, glow fading |
| f46–72 | 1.88–2.96 s | Faces wipe in left to right: a thin red sliver at the left edge (f46–52), red reaches the V (about f56), right side goes red then orange (f61–72) |
| f73–108 | 3.00–4.46 s | Full red-to-orange mark with white V and slashes, near-static (very slow creep) |
| f109–120 | 4.50–4.96 s | Push picks up; halo builds on the V; faces start streaking |
| f121–132 | 5.00–5.46 s | V fill drains to a thin white rim with a dark interior; faces fully streaked |
| f133–144 | 5.50–5.96 s | Hard acceleration; mark overfills the frame; dark interior between the arms |
| f145–146 | 6.00–6.04 s | White arm exits lower left; frame is all streaks |
| f145–156 | 6.00–6.46 s | Dense salmon/orange/gold slanted field; brightest frames; highest frame-to-frame change |
| f157–168 | 6.50–6.96 s | Near layer gone; orange and gold bars on black |
| f169–180 | 7.00–7.46 s | Bars dim and shorten; gold bar alone only at f180 |
| f181–192 | 7.50–7.96 s | Match "cut" on the bar; it widens into a glowing pale-gold parallelogram (keystone) |
| f193–216 | 8.00–8.96 s | Keystone shrinks slowly (pull-back); red beams rise from lower left (from f198); orange beams descend from upper right (from f202) |
| f217–228 | 9.00–9.46 s | Left and right pieces solidify from streaks |
| f229–241 | 9.50–10.00 s | Three-piece mark, pale keystone with glowing edge, cuts black |
| f242–246 | 10.04–10.21 s | Keystone turns orange from bottom to top |
| f247 | 10.25 s | Mark in colour, cuts still unlit |
| f248–252 | 10.29–10.46 s | Cut lights: outlines (f248), full white with large halo (f249–250), settles |
| f254–about f280 | 10.54–11.6 s | MICAF letters fade up (red); STUDIOS starts about f260–261 while MICAF is at "MIC"; STUDIOS complete about f280 |
| f281–289 | about 11.7–12.0 s | Lockup holds |
| f290–about f312 | 12.04–12.96 s | Glint along the upper cut |
| about f314–336 | 13.08–13.96 s | Glint along the lower cut |
| f337 | 14.00 s | Lockup holds |
| f338–345 | 14.04–14.33 s | Faces vanish (middle first, red to lower left, orange to upper right); type dims as a block; lower cut out about f343–345 |
| f345–350 | 14.33–14.54 s | V closes to a hairline that shortens toward its lower-left end |
| f351 | 14.58 s | Faint dot at most |
| f352–360 | 14.62–14.96 s | Black |

---

## Against the intent

| Intent | Status | Frames and notes |
|---|---|---|
| Dark frame, spark | Shown | f1–12 dark, spark f13–15 (tiny at 320x180) |
| Hairline tears open along the cut | Shown | f14–25 |
| The cut widens from the hairline | Not as described | f26–27, a 2-frame switch |
| Second, lower cut a moment later | Partly | f27–32, overlaps the widening |
| Faces fill with a sweep from left to right; red-to-orange block, white V and two slashes | Shown | f46–72 |
| Camera pushes, accelerating | Shown | f109–144, after a near-static f73–108 |
| Pushes toward the light in the cut | Not shown | The cut loses its fill at f121–125 |
| Light gathers into a bright rim | Shown | f113–132 |
| Inside opens like a window onto slanted bars | Not shown | The interior is dark (f125–145); the bars appear as the faces' own breakup |
| Surface breaks into streaks of its own colours | Shown | f116–144, but at the same time as the window, which hides the window |
| Camera passes through the cut into the bar field | Partly | f143–146 reads as passing through the surface |
| Field fills the frame, red near, orange, gold far | Partly | Fills f145–156; the red reads salmon; depth layering needs real-time viewing |
| Bars go out one by one, nearest first, until one gold bar is left | Partly | Nearest layer first but all together (f156–158); the rest fade overlapping; bar alone about 1 frame (f180) |
| Cut | Shown as a match on the bar | Only perceptible as a texture change at f181 |
| Bar widens into the middle piece of light with a glowing edge | Shown | f181–192, fast |
| Camera already pulling back | Not visible | Keystone grows until about f192–194, then shrinks |
| Red beams from lower left build the left piece; orange beams from upper right build the right piece | Shown | f198–228 |
| Keystone turns from light to colour, bottom to top | Shown | f242–246, about 5 frames |
| Then the cut lights white, edge first | Shown, edge phase 1 frame | f248–250, with a large bloom |
| MICAF and STUDIOS letter by letter, STUDIOS overlapping | Shown | f254–about f280 |
| Glint along the cut, then the lower cut | Shown | f290–336; lower glint faint |
| Faces and type wipe away the way they came | Partly | Faces retreat as a reversed beam build (f338–343); type fades as a block; too fast |
| Lower cut goes out | Shown | About f343–345 |
| Upper cut closes back to a hairline at its start point | Shown | f345–350; end point roughly matches the f13 spark position, to be confirmed by overlaying f13 on f350 |
| Last spark goes out into black | Barely | f351, about 1 frame |

**Audience feelings**
- **Precision:** helped by the measured hairline (f13–25) and the steady lockup (f253–337). Undercut by the pops at f26–27 and f248–250 and by the compressed exit.
- **A promise of light:** undercut by the cut going dark exactly when the camera heads into it.
- **A studio that opens stories:** the bar field exists, but it is entered through a shattering surface, not through an opening.

---

## Needs real-time viewing (the strips cannot settle these)
- Whether f26–27 reads as a tear or a pop, and whether the lower cut reads as "a moment later".
- Whether the f73–108 hold reads as a breath or a stall, and how the push acceleration feels.
- Whether the bar field (f140–165, where frame-to-frame change peaks) flows or strobes, and whether red, orange and gold read as depth (needs parallax in motion).
- Whether f180/181 is perceived as a cut, and whether f181–195 reads as one move or a kick.
- How strong the white flash at f248–250 feels.
- Whether the glints are visible and at what speed.
- Whether each exit event (f338–351) registers, and whether the last spark is seen at all.
- Type legibility at delivery resolution.
- Sound: nothing in the pack shows it.

---

## Most important single problem
Just as the camera starts pushing in (f121–145), the cut stops being the light: its white fill drains to a thin rim around a dark interior while the faces break into the same streaks the bar field is made of, so the audience never sees a lit window open in the mark and passes through a shattering surface instead of through the light in the cut.
