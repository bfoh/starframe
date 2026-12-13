# Critic notes H03: one independent zero-context critic, with every pixel claim checked

**Critic:** one `zero-context-critic` agent. It read only `review/CRITIC_BRIEF_H03.md` (the six images and the
Director's own words) and nothing from the project. It gave no numeric scores (its standing rule); it gave a one-line
standing per frame instead. **Its notes are evidence, not approval.**

Labels: **VERIFIED** = a measurement agrees; **CONTRADICTED** = a measurement disagrees; **NOT CONFIRMED** = checked,
no evidence found; **JUDGEMENT** = taste, cannot be measured, left for the Director.
Measurements: `scripts/qc_h03.py v3` (`qc/H03_qc.json`), plus region checks on the v3 PNGs against the ID-pass masks
(front / bevel / sidewall), and probe `probes/w30_refl0`.

## A: H03_A_v3, "The Impossible Surface"
| # | Critic's point | Check | Status |
|---|---|---|---|
| A1 | The gold bevel reads as one smooth, continuous rounded form, with no facets or lumps; the best material rendering in the six images | bevel CLIP 0 %, GOLD-HUE 42.9°, GOLD-SAT 0.587 | VERIFIED (no clipping, saturated gold) |
| A2 | Burnt glints of A_v2 are gone; "arc crest" (690–750, 120–150) is closest to white and may clip | that region: max channel 0.753, 0 px at or above 0.99 | burn-out improvement VERIFIED; crest clipping NOT CONFIRMED |
| A3 | The ivory face is still one nearly uniform tone | front p5–p95 0.716–0.797 (spread 0.08); H02 0.906–0.957 | VERIFIED: darker and less clipped, but still nearly flat |
| A4 | About a third of the frame is "featureless near-black": the right third and a top slab with a hard edge, "an unexplained object" | top slab: 97 % sidewall in the ID pass, luma median 0.029; right third: 73 % sidewall, 27 % bevel, luma median 0.034 | VERIFIED as dark; it is the letters' own sidewalls (intended geometry, not a stray surface). They read as void, not metal (JUDGEMENT). |
| A5 | Pale blurred shapes (60–200, 150–420), (240–370, 430–720) have no visible source; may read as haze or smoke | both are environment pixels (no letter mask), luma 0.28 and 0.37, no clipping. Probe `w30_refl0` (same frame, floor gloss off): the shapes disappear, luma 0.25 → 0.15 and 0.36 → 0.17 at probe size | VERIFIED source: **defocused floor reflections** (of the lit letters and air beyond the frame), not haze or smoke. Their stem-like shape reads as smoke to a first-time viewer (critic): JUDGEMENT |
| A6 | The receding letters show "a row of 3D letters, close up"; A_v2 was more abstract | — | JUDGEMENT (the A-direction decision in the checkpoint) |
| A7 | No letter can be identified for certain; the word cannot be read | — | the critic knew the word in advance; no letter identified (A's concealment intent met for this viewer) |
| A8 | A's gold reads deeper amber/brass than B and C | GOLD-SAT A 0.587 / B 0.355 / C 0.406; hue 42.9° / 39.7° / 40.0° | VERIFIED |

## B: H03_B_v3, "The Monumental Discovery"
| # | Critic's point | Check | Status |
|---|---|---|---|
| B1 | Palette now navy/blue, ivory, gold, black; beige gone | env mean (0.125, 0.145, 0.211), blue minus red +0.087 (H02 −0.182) | VERIFIED |
| B2 | Tile grid gone | the plaza floor of H02 is not in the H03 world | VERIFIED |
| B3 | **Hard, straight horizon at y ≈ 505** across the left field: a seam like the one named in C | largest row step 0.091 at row 505 (luma 0.260 → 0.083 over 6 rows); H02 0.023; C v3 0.008 | **VERIFIED, and worse than H02**. Cause INFERRED: at 0.5 m camera height the floor within 3 px of the horizon lies in clear air in front of the haze, and the floor's gloss has no Fresnel, so it does not brighten at grazing angles |
| B4 | Empty space unchanged or worse: blue field, bare floor and a featureless black block on the right | letters cover 46.7 % of the frame (H02 35.4 %), but 31.9 % is sidewall; the right block (870–1280, 0–540) is 100 % the Y's own sidewall, luma 0.012 | VERIFIED as an impression: more frame is letter, but most of the gain is near-black sidewall |
| B5 | "Dark mass" behind the S and the right block have no separating light | luma medians 0.018 and 0.012; LIGHT-SEPARATION 0.024 FAIL (H02 0.041 FAIL) | VERIFIED |
| B6 | Bright bevel lines on Y and S may clip | Y line max 0.773; S line max 0.980, 0 px at or above 0.99 | NOT CONFIRMED |
| B7 | Readable: T (with effort), P, S (or "5"); I a sliver; Y reads as a pillar; the word is "guessable" ("TPS"/"TIPS" + pillar) | visible front px T 753, I 781, P 3799, S 15269, Y 40282 (H02 1084 / 1099 / 4509 / 16482 / 55144) | VERIFIED direction: fewer visible fronts, **B4 (word not readable) not resolved** |
| B8 | B's floor is neutral grey, C's is navy-black | floor B (0.128, 0.133, 0.164), C (0.067, 0.067, 0.078) | brightness difference VERIFIED (B's floor is about 2x brighter: grazing view); the hue claim is CONTRADICTED (B's floor is the bluer one) |
| B9 | Parallel verticals "as with a shift lens" keep an architectural feel | B pitch +8°, no shift; verticals converge slightly | partly CONTRADICTED (no shift used); the feel is JUDGEMENT |

## C: H03_C_v3, "The Hero Revelation"
| # | Critic's point | Check | Status |
|---|---|---|---|
| C1 | Seam softened to a band | largest step within ±12 rows of the base 0.008 (H02 0.043) | VERIFIED |
| C2 | Red streak under the T gone; reflections restrained | red excess under the T p99.9 0.000 (H02 0.709); reflection band p99 0.245 (H02 0.424) | VERIFIED |
| C3 | Gold clipping reduced | bevel CLIP 0 % (H02 6.95 %) | VERIFIED |
| C4 | **Fronts flat**: "no gradient within or across letters"; tone moved towards grey | top/bottom 15 % of each front: T 0.85 / 0.72, I 0.86 / 0.74, P 0.85 / 0.74, S 0.84 / 0.72, Y 0.83 / 0.68 (H02 falloff 0.04–0.05); across the word the tops differ by only 0.03; median 0.880 → 0.800, RGB (0.812, 0.800, 0.769), R−B +0.043 (H02 +0.015) | "no gradient within" CONTRADICTED (a 13–17 % top-to-bottom falloff, about 3x H02); "none across the word" VERIFIED; fronts are darker (VERIFIED) and warmer, not greyer (CONTRADICTED on hue). That the falloff is too weak to be *seen* at display size is the critic's perception (JUDGEMENT) |
| C5 | Composition and camera identical to the rejected C; "insufficient authority" unchanged | same x, y, distance 82.2 m and 28 mm lens; only the height changed, 1.5 → 5 m | VERIFIED; authority is JUDGEMENT |
| C6 | Backdrop mid-blue, not navy-black; contrast with the fronts drops | environment median luma 0.127 (H02 0.034); front / environment 6.3 (H02 25.7) | VERIFIED (brighter and bluer than H02; v2 was brighter still, 0.203) |
| C7 | Red hairline on the T's left edge may read as a colour fringe | red excess p99 0.482 on the T's left bevel: the Card_red glint (the designed restrained red highlight) | presence VERIFIED; whether it reads as design or fringe is JUDGEMENT |
| C8 | Dark soft shapes right of letters suggest a wall close behind the letters | (355–385, 197–250): 65 % T sidewall; (1050–1095, 200–260): the underside of the Y's right arm (sidewall 36 %); the scene has no wall, the background is haze | CONTRADICTED: they are the letters' own sidewalls, not shadows on a wall |
| C9 | S–Y gap tighter than other gaps | geometry is the C2 master, read unchanged (sha256 aae8658b…); silhouette IoU 0.989 vs the approved outlines | VERIFIED as the approved spacing, not a defect |
| C10 | Bevel is a thin 4–6 px stroke, reads like a text effect | 0.6 m bevel on 20 m letters, from 82 m | geometry VERIFIED; the read is JUDGEMENT (bevel width is brand geometry: the Director's decision) |

## One world (critic §3)
- **Links (VERIFIED):** the same letter build; one floor; the same lights and world settings in all three
  (`H03_QC_REPORT.md` §7: lights identical **True**, world options identical **True**).
- **"Three different backgrounds" (partly VERIFIED):**
  - B and C environment colours are nearly identical: (0.125, 0.145, 0.211) and (0.117, 0.139, 0.209).
  - A is the outlier at (0.184, 0.188, 0.219), blue minus red only +0.036. INFERRED cause: A looks down at the floor
    and the f/1.8 defocus mixes the floor in.
- **"Three different horizons" (VERIFIED):** B is hard (0.091), C soft (0.008), A not visible.
- **"No red in A and B" (VERIFIED):** the red card's glint lands only on the T's left edge, which A and B do not show.
- **Spatial logic:** the critic inferred a wall behind the letters from C's shadows. That inference is CONTRADICTED
  (row C8): there is no wall, and B's black block is the Y's sidewall. One world holds.

## The critic's main point
"In all three frames the light is not shaped on the main surfaces: the ivory fronts are uniform flat fields and the
'dark metallic' sidewalls are featureless black." Measured:
- **Sidewall medians (VERIFIED dark):**

  | Frame | H03 v3 | H02 |
  |---|---|---|
  | A | 0.029 | 0.008 |
  | B | 0.012 | 0.083 |
  | C | 0.091 | 0.022 |

- **Fronts:** there is a falloff in C, about 3x H02's, but none across the word. A's face is nearly flat (spread 0.08).

This is the main **lighting** decision in the checkpoint: a stronger raking key and a shaped light on the sidewalls.

## Single changes proposed by the critic
- **A:** light the dark sidewall and the top slab so they read as metal.
- **B:** reframe so the receding letters fill much more of the frame.
- **C:** one directional raking key with falloff along the word and down each letter (also: backdrop back towards
  navy-black).
