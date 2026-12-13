# Zero-context critic: Proof 03 candidate B (path B4), Workbench clay blocking

- **Source:** the `zero-context-critic` agent, 22 Nov 2026. It saw only `review/packs/B4/`. **This is AI critic evidence, not a blind test and not approval.**
- **Frame numbers:** "f N" is the local review frame. Global = N + 143.

## Production team verification of the checkable claims
| Critic claim | Check | Result |
|---|---|---|
| Pan kick at f 83–84 (global 226–227) after a near-stall | Plan, global 220–232: speed 1.67–1.84 H/s, rotation 4.2–4.6 °/s, smooth; camera_qc found no kicks | **Not in the camera** (MEASURED). INFERRED: the pixel pan estimator jumps when the near letters start to fill the frame |
| Stutter f 111–117 (global 254–260) | Plan, global 252–262: speed 1.52–1.65 H/s, rotation 5.3–6.9 °/s, smooth | **Not in the camera** (MEASURED) |
| Possible pop in the pillar wipe, f 60→61 (global 203→204) | ID pass at 320 px: the near Y pier's right edge moves 10, 18, 16, 14, then 5, 3, 3 px per frame over global 200–207. Camera smooth: 1.75–1.80 H/s | **Real, but not a camera pop.** A near pier sweeps about 5 % of the frame width per frame (about 130 %W/s) for 4 frames, then its silhouette edge changes from the side face to the front corner and slows. At 24 fps with no motion blur this can strobe. Fix: more clearance at that pass, or motion blur in later stages |
| Depth order S vs Y post/letter, f 107–124 (global 250–267) | Projected S front vs ID labels, global 254–266: Y pier/front/side cover 841 → 33 px of the S, falling as the camera rises; S labels inside the projected Y: 9, 2, 4, 0 px (edge rasterisation) | **No depth-order error and no intersection** (MEASURED). The letters' cones from C cannot intersect, because their hero outlines do not overlap (smallest gap 0.062 H). The "$" is the near Y pier correctly passing in front of the far S. It is a real reading risk (D-P3-6) |
| I–P and S–Y look tightest at the end | Hero silhouette gaps at 960 px: T–I 14.0, I–P 18.0, P–S 9.0, S–Y 14.3 px | **Contradicted** for the letters. **Confirmed** for the I and P posts, which touch |
| Hold not still (f 137–168) | Raw PNG change 0.3–2.2 grey levels per frame while the camera is within 4 mm of C | **Confirmed.** Cause SUSPECTED: Workbench shading sampling, not motion |
| S readable from f 1 | Proxy: B has 0–1 letters recognisable until global ~220; the one is the S | **Consistent** |

---

# Critic report (verbatim)

I read only `review/packs/B4/` (`CRITIC_BRIEF.md`, `strips/strip_01.png`, `strips/strip_02.png`, `onion.png`, `motion.png`, `contact.png`). I watched all 14 strip rows. The strip cells are about 160 px wide, so anything about letters touching or which object is in front of which must be checked at full resolution. I have flagged those points. Lighting and materials are not judged.

## 1. Observed, row by row

| Frames | What happens on screen |
|---|---|
| 1–12 | The top half of a clean, frontal letter **S** sits at bottom centre. It is the brightest thing in frame. Dark charcoal slabs lean in from the upper left (one has a soft rounded corner) and from the right edge, over a navy ground. The S rises about 1 px per cell-frame. |
| 13–24 | The S keeps rising and is still cut by the bottom of frame. Nothing else changes much. |
| 25–36 | The S is fully in frame by about f27–30 and drifts a little to the right. The left slab's silhouette changes from a rounded corner to a stepped diagonal (contact f16 → f31). |
| 37–48 | A post shows under the S, so it reads as a letter on a stand. The S comes to rest near centre. The right slab now reads as a sloped plane. Very little relative movement between the S and the slabs. |
| 49–60 | A pale vertical pillar enters from the right edge (f49–52), gets brighter and wider (f55–58), and slides left toward the S. |
| 61–64 | The pillar covers the S. At f60 the S is still whole next to the pillar's edge; at f61 it is already about half covered. By f64 only a sliver is left. |
| 65–72 | No letter on screen: just the pale pillar near centre and dark diagonal masses. At f71–72 a "Γ" corner (top of the P) appears top left. |
| 73–84 | The P comes down into frame from the top left on its own post. A second pale post at centre stays put sideways. At f81–84 a stub shows on top of the centre post. |
| 85–96 | The **Y** appears on the centre post (stub at f86, readable by f88–89). P and Y both move down, and P starts drifting right. |
| 97–108 | P and Y sit in front of a long dark diagonal beam. The **T** comes in at the left edge as a "Γ" (f104–107). A small grey fragment (the S returning) shows next to the Y's post at f107–108. |
| 109–120 | The S comes out beside the Y's post and slides left. From about f112 to f120 it overlaps the Y's post and stem. |
| 121–132 | The S moves into the gap between P and Y. Up to about f124 it still overlaps the Y; it is clear of it by about f126–128. The **I** appears between T and P at about f125–128. The dark beams leave frame to the right and top. The word reads as TIPSY from about f128–130. |
| 133–168 | TIPSY holds. The word's position and width match at f133, f138, f144, f153 and f168 (within 1 px on the contact sheet). |

**`motion.png` (frame numbers read off the x-axis):**
- **Pan speed:** about 4 at f1, rising to about 9–10 around f15–25, then easing to about 2–3 by f45. It stays at about 1–3 from f50 to f83. At **f84 it jumps to about 26 in one step**. It then falls in a straight line to about 17 by f111, swings between about 3 and 17 from **f111 to f117**, eases to 0 by about f137, and stays at 0 to f168.
- **Frame-to-frame change:** low until about f50. The two biggest spikes of the shot are at about **f58–59 (0.0267)** and **f60–61**. It stays high (0.010–0.017) from f62 to f125. During the hold (f133–168) it is still jagged at about 0.002–0.006, not flat.
- **Mean luma:** peaks at about **f57 (0.158)**, the pale pillar. There is a second hump around f88–95. During the hold it saw-tooths between about 0.124 and 0.132.

**`onion.png`:** The ghost letters (T, P, Y) are larger and sit higher and further left. They travel down and to the right toward the final TIPSY, in roughly straight diagonal lines rather than arcs. There is a ghost of the big opening S low in the centre. The trail shows the camera's overall move is a rise plus pull-back. There are too few ghost samples to judge spacing.

**`contact.png`:** f1–47 is a single centred S between dark masses. f62 is a big pale pillar with the S cut. f77 and f92 show P and Y on posts. f107 shows T, P and Y with the S fragment at the Y's post. f122 shows the S overlapping the Y. f138, f153 and f168 are the identical lock-up.

## 2. Answers to the questions for this round

### Q1. Opening (f1–56)
- **Observed:** The S is legible from frame 1: its top bowl and end stroke are in frame, and it is unmistakable by about f8–12. It is front-facing, central and the brightest object. The only forms you cannot identify are the dark slabs. They read as heavy, leaning planks or the undersides of bent sheets, one with a rounded corner. They are close in value to the navy, sit mostly at the frame edges, and their outlines read faintly. For about 48 frames the only event is the S rising about 25–30% of frame height and settling at centre. The S and the slabs barely move against each other.
- **Interesting or not:** Moderately at best. What helps is the low angle and the "window" framing: the S is seen through a gap between masses, which hints at scale. What hurts:
  - The letter gives the game away at once, so there is no mystery.
  - The masses have no strong outline, no converging lines and no scale cue, so they read as dark shapes, not monumental architecture.
  - Almost nothing moves for 2 s.
- **Inferred:** The S is placed and faced toward the camera's opening position, so it looks like a letter from frame 1. Showing it edge-on or foreshortened would make it read as a block.
- **Smallest test:** Show stills f1, f24 and f48 to someone with no context and ask "what is this?" If they answer "an S", the mysterious opening has failed.
- **Needs normal speed:** whether f1–48 feels like a deliberate slow reveal or like dead time.

### Q2. Depth
**Observed, by cue:**
- **f1–48: weak.** The S sits inside a gap between masses (overlap only). There is almost no parallax between them, so they read like flat layers.
- **f50–64: unambiguous.** The pale pillar crosses in front of the S and covers it. This is overlap plus fast foreground parallax.
- **f73–108: clear.** P and Y stand on posts of visibly different widths and move against each other (the gap between them narrows). The dark diagonal beam passes behind the letters. The T comes in at a different rate.
- **f107–128: strongest cue for the letters themselves.** The S comes out from behind or beside the Y's post and slides left across it. The S is clearly smaller than the other letters at f107–118 and matches their size by about f124–128. The I appears last from a gap.
- **f133–168: only the posts give depth away.** The letters are the same size and evenly spaced, but the five posts differ in width and spacing. The post under the I is the widest and touches the P's post.

### Q3. Camera
**Observed and measured:**
- **f1–48:** Gentle rise and drift. Pan speed rises to about 10 by about f20, then eases off. Smooth in the strips. It reads as a drift rather than a move with a clear purpose. (Feel needs normal speed.)
- **f45–83: background pan almost stops (about 1–3).** The foreground pillar meanwhile makes the most violent change of the shot (frame-change spikes at about f58–61, luma peak at about f57). The pan figure misses this wipe because the background barely moves.
  - From the strips, the overlap on the S jumps between **f60 and f61** (whole at f60, half covered at f61). It then progresses slowly from f61 to f64.
  - Inferred: this may be a pop or a velocity spike, not just fast parallax. I cannot settle it at strip resolution.
  - Weakens; blocks if it is a pop.
  - Test: plot the pillar's left-edge x per frame from f55 to f66 at full resolution; difference images f59/60, f60/61 and f61/62.
- **f65–84:** Sideways motion slows almost to a hold. From f73 to f80 the P drops into frame (vertical move). From about f80 to f84 the P is nearly still. This is a near-stall just before the kick.
- **f83–84: KICK (VID-PAN-KICK 83, 84).** Pan speed goes from about 1 to 26 in one frame, the shot's peak (VID-PAN-SPEED 25.74, outside guide). In the strips the letters start to slide right and down from f85, and the direction changes from vertical-only to diagonal.
  - Inferred: the sideways move starts at full speed with no ease-in, right after a near-stall.
  - Weakens.
  - Test: track the P's top-left corner per frame f76–92 at full resolution, and watch at normal speed.
- **f84–111:** A straight-line slowdown from 26 to 17. That is steady deceleration, not an ease.
- **f111–117: stutter (VID-PAN-KICK 111, 114).** Pan speed swings between about 3 and 17. This happens while the S slides across the Y's post.
  - Inferred: either a real stutter, or the pan estimator confused by layers moving in opposite directions. The strips show no obvious jump at this size.
  - Needs normal speed and per-frame tracking of the S and the Y's post from f105 to f120.
- **f117–137:** Pan eases to 0 over about 20 frames. This landing looks gradual and is the most graceful part of the move.
- **f137–168:** A position hold. However, frame-to-frame change and mean luma keep a saw-tooth (see Q6).

### Q4. When each letter can be identified (observed)

| Letter | Frames |
|---|---|
| **S** | Readable from f1 (top half); whole f27–60; cut f61–64 (reads as a fragment, roughly a "c" or "ʃ"); gone f65. It comes back as an unreadable fragment at f107–110, reads as an S again from about f113, overlaps the Y's post and stem f112–124, and is clean from about f126. |
| **P** | Only a "Γ" corner at f71–76 (not readable as P). Readable from about f78–80, clear from f81. |
| **Y** | Post stub only at f81–86. Readable from about f88. |
| **T** | A "Γ" at the left edge f104–107 (could read as Γ or a reversed 7). Readable as T from about f108–109. |
| **I** | A thin bar appears about f125–127; readable as I in context from about f127–128. |
| **Whole word** | TIPSY legible about f128–130; settled from about f133. |

### Q5. Final composition (f140–168)
**Observed** (on the 324 px contact cells):
- **Centring:** The word spans about 61–258 of 324 px, so it is centred sideways to within about 1% (a hair left). Its vertical centre is at about 49% of frame height. The horizon (navy above, dark ground below) is at about 52% and runs behind the lower part of the letters.
- **Balance:** Everything is centred and symmetrical. The top third is empty navy and the bottom half is dark ground with posts. It is stable but plain; acceptable for an end card.
- **Letter spacing:** Looks roughly even. I–P and S–Y look tightest and may be touching or within a pixel. This cannot be settled at this size.
  - Test: measure the gaps between letter bounding boxes on f168 at full resolution.
- **Posts:** Five posts, about the same grey as the letters, with uneven widths and spacing. The I and P posts touch and read as one double column with a seam. There is a wide gap before the S post and a smaller one before the Y post. Each post continues a letter's stem, so the letters read as signs on stilts: T and Y as long-stemmed shapes, I as a tall bar.
  - Inferred: the uneven posts are the leftover clue to the depth trick. That may be wanted, but in blocking they compete with the word.
  - Polish to weakens; value contrast may change at look-dev, which I am not judging.
- **Numeral or symbol risk:**
  - Final hold: nothing reads as a numeral.
  - During the resolve, **f112–124**: the S with a vertical post through or behind it reads as **"$"**. This is the strongest symbol risk in the shot. f121–124 can read "TP$Y". Weakens.
  - Minor: the "Γ" edge fragments at f71–76 and f104–107.

### Q6. Anything that breaks the illusion
**Observed:**
- **No hard cut.** Adjacent frames look continuous throughout, including across the strip boundary (f96 → f97).
- **Possible pop at f60 → f61:** the overlap on the S jumps, at the same time as the biggest frame-change spikes and the luma peak. See Q3 for the test.
- **Possible change in which object is in front, f107–124 (unresolved at this size):** at f107–110 the S looks partly hidden behind a post. At f121–124 it overlaps the Y letter and may be drawn over it.
  - Inferred: if the S is behind the Y's post but in front of the Y letter, either the depth order flips or there is an intersection. Blocks if confirmed.
  - Test: a full-resolution or ID-coloured render of f105–126.
- **The "hold" is not still:**
  - Observed: frame-to-frame change stays at about 0.002–0.006 with a saw-tooth, and mean luma saw-tooths about 0.124–0.132 from f137 to f168, while position is unchanged and VID-JITTER is 0.0.
  - Inferred: shading or sampling flicker (possibly on the streaked faces of the posts), not camera movement.
  - Polish, but could show as shimmer in a held end frame.
  - Test: difference image f150 vs f151 at full resolution; check at normal speed.
- **Shape changes:** the slab silhouettes at f1–31 and the narrowing pillar at f58–65 look like ordinary perspective change. No popping seen.
- **Exits:** the dark beams leave frame by about f125–127 with no visible pop, and the frame-change curve shows no spike there. Check at speed.

## 3. Against the stated intent
- **"At first mysterious monumental architecture": not shown.**
  - Observed: the first readable thing (f1) is a clean letter S, and the architecture is low-contrast edge mass.
  - The only letter-free stretch, f65–76, is mid-shot. That is where the frames come closest to this beat.
- **"Then a concealed relationship": partly shown.**
  - Observed: from f88 onward P and Y, then T, sit in reading order at matching heights and sizes, so it is plain early that they spell a word.
  - What stays hidden is only where the S and the I are: S behind or near the posts, I appearing last.
  - Inferred: every letter faces the final camera, so each reads as a letter as soon as it enters. Perspective never disguises a form as anything else.
- **"One moment where five separate forms resolve into a single word through perspective": spread out, not one moment.**
  - Observed: parallax does drive it (S sliding across the gap, I coming out of a gap), so "through perspective" is partly true.
  - But it is a gap-closing slide over about f112–133, including the "$" overlap at f112–124, rather than a single click.
  - The I appearing at about f125–128 is the closest thing to one moment.
  - Needs normal speed to judge whether a "moment" is felt.

## 4. Issues by severity
1. **Opening S fully legible from f1 (f1–48), blocks against the intent.** Test: the blind-still question in Q1.
2. **The resolve is a slide over f112–133, with the S over the Y's post reading as "$" (f112–124), weakens.** Test: show f118 and f122 as still frames to a viewer with no context.
3. **Possible depth-order inconsistency or intersection, S vs Y post and letter (f107–124); blocks if confirmed.** Test: ID-coloured or full-resolution render of f105–126.
4. **Possible pop or velocity spike in the pillar wipe (f57–61); weakens, blocks if it is a pop.** Test: per-frame pillar-edge track.
5. **Pan kick at f83–84 after a near-stall (f65–84), and stutter at f111–117; weakens.** Test: per-frame feature tracks, and watch at normal speed.
6. **Final posts: I and P posts touching, uneven rhythm, posts continuing the letter stems (f133–168); polish to weakens.** Test: full-resolution gap measurement.
7. **Flicker during the hold (f137–168); polish.** Test: frame-difference check.

**Must be checked at normal speed:** whether f1–48 reads as dead time; the f57–61 wipe; the f84 kick; the f111–117 stutter; whether the resolve lands as "one moment"; shimmer in the hold.

## 5. Most important single problem
Every form reads as a letter from the frame it enters (S from f1, P f80, Y f88, T f108). So the shot never shows mysterious architecture or separate forms, and the ending is letters sliding into gaps (f112–133) instead of five forms clicking into a word.
