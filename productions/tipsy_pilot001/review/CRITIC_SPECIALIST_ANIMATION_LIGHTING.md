# Specialist critic: animation (camera motion) + lighting/materials (clay vs lit)

Production: tipsy_pilot001, Proof 01 V2, path v8, global frames 144-311. Date 2026-11-21.

> Zero-context AI critic report, saved verbatim as returned (subagent output). These are critic notes: OBSERVED/INFERRED evidence, not measurements and NOT Director approval. Critics had not seen the plan, the code or each other's reports.

TIPSY Proof 01 V2 (v8), frames 1–168: critique of motion and lighting

I could only look at stills. Perceived speed, strobing, noise crawl and brightness pumping need checking in review.mp4 at normal speed.

**1. Motion**

OBSERVED
- **f1–75:** The frames are evenly and very closely spaced. A single slab and an overhead block turn slowly against flat sky, and f75 looks only modestly different from f1. It reads as a drift, not travel through architecture. The camera log shows about 2–3 m/s, pitch about 56° up and clearance flat at 3.6 m.
- **f76–92:** The spacing opens steadily and the slab's right edge sweeps toward frame right.
- **f92–97:** These are the largest frame-to-frame changes in the clip. New geometry enters from the right over f93–96, and at f97 the floor, P and S arrive together.
  - Pan speed jumps from about 15 to 48 %W/s (clay) or 53.6 (lit) within 2–3 frames. Both frame-change curves show a one-frame notch at f92.
  - In the camera log at the same moment: turn rate peaks at 53°/s around f97, five times the 10.5°/s guide; acceleration peaks at about 27 m/s² around f95; pitch is falling at its steepest; and the camera crosses the letters' front plane at f92.
- **f97–120:** A fast pull-back, with the T stem as a foreground slab. "PSY" and then "IPSY" are readable from about f103 (about 10.3 s).
- **f119–128:** Sideways image motion drops to almost nothing while the word keeps shrinking.
- **f128–150:** A second, smaller sideways drift (pan-speed hump at f136), then the settle.
- **f150–168:** A smooth decay with no overshoot or backward drift. f160–168 are effectively still, so the landing reads clean.

INFERRED
- The speed and acceleration curves have no kink at f92–97. The whip probably comes from stacking peak turn, peak acceleration and the plane crossing at 3.6 m clearance, where near-field parallax magnifies everything.
- Speed rises about tenfold (about 2.5 to 27 m/s) within about 1.2 s, so the clip plays as two shots: a crawl, then a rush.
- f119–150 may read as a second settle after an apparent stop. Check at normal speed.

**2. Lighting and materials**

OBSERVED, lit
- **Background:** Deep navy, close to black. The floor is slate-blue, lighter than the sky, with cool-white streaks between the shadows (f138–168). There is no bloom, flare or haze.
- **Letters:** They read as warm light grey (greige) rather than white. A satin sheen shows on the P and S curves (f138, f153), but the flat faces look nearly matte. Tops are brighter than fronts, and fronts separate only moderately from sides.
- **Red accent:** It shows as a thin pink line on the top and left edges of the near slab (f1–90) and a pink tint on the tops of T, I and P in the hero. It reads pink, not red, and in close-up looks like colour fringing rather than light.
- **Gold accent:** It appears only as a saturated orange pool on the floor at right (f100–118). I cannot see it on the letters in f121–168.
- **Brightness:** Mean luma goes 0.21, then 0.376 (about f106), then 0.23.
- **Possible clipping:** A near-white hot spot on the slab (f1–24) and a bright band on the T stem (f97–112).
- **Noise:** The lit pan-speed trace is jagged over f30–90, where clay's is smooth. The hold at f160–168 measures almost zero change.

OBSERVED, clay
- In the hero (f138–168) grey letters sit on a mid-grey floor under a grey-blue sky, so they barely stand out. Fronts and sides are close in value.
- In f1–60 the cast shadow on the near slab reads as a notch cut into the face. In the lit version the softer blue shadow reads as a shadow.

INFERRED
- The jagged lit trace over f30–90 is probably render noise on the large smooth face. Not confirmed.
- The red light seems to sit high or behind rather than grazing from the left, and the gold light seems aimed at the floor rather than the letters.

**3. Which version serves the reveal better**

The lit version. The navy world gives clear silhouettes from f109 to f168, with the open shapes inside P, S and Y standing out against the dark. Clay's grey-on-grey hero flattens the word. The lit version's problems are the pink fringe, the missing gold and the brightness swing, not legibility.

**4. Issues**

1. **f88–110, whip at the hinge of the reveal.** Turn rate, acceleration and the front-plane crossing all peak together, which breaks the "continuous glide". Likely blocks; confirm at normal speed. Test: a camera-only variant that delays the turn peak until clearance is over 10 m, then compare the pan-speed peak.
2. **f1–75, near-static drift.** It reads as a hold rather than travel. Weakens; needs normal speed. Test: track how far one slab corner moves on screen across f1–75.
3. **f101–120, word readable early.** "PSY"/"IPSY" is readable about 0.7 s before the 11 s target, and the T resolves last (f121–133). Against the stated intent; weakens. Test: show f105 cold to a viewer.
4. **f119–150, sideways motion stops then restarts.** Polish; needs normal speed. Test: overlay heading rate on image pan speed.
5. **f121–168, gold not visible in the hero.** Weakens. Test: f168 rendered with gold on and off, then a difference image of the right sides of the letters.
6. **f1–168, red reads as a pink fringe on the tops.** Polish to weakens. Test: f168 with the red light off, and a hue sample of the T's top.
7. **Letters read greige, not warm white.** Polish. Test: RGB sample of the T front at f168.
8. **f30–90, possible noise in lit.** Needs normal speed. Test: a high-pass difference of the slab between f40 and f41.
9. **Possible clipping.** Test: count fully clipped pixels in f10 and f105.
10. **f92–125, lit brightness swing.** It may read as an exposure pump. Needs normal speed.

**Against the stated intent**
- **Met:** One continuous camera with no cuts, the T is the last letter to resolve, and the word is readable from about f121–125 (about 11.0–11.2 s). The ending eases cleanly into a readable hero view.
- **Not met:** The glide breaks at f92–97, and part of the word reads early at about 10.3 s. Navy is achieved, satin only partly. The red and gold accents do not read as described: red appears pink and gold is missing from the hero.

**Most important single problem:** At f92–97, peak turn rate (53°/s), peak acceleration and the front-plane crossing at 3.6 m clearance land together, which turns the glide into a whip exactly at the hinge of the reveal.

Files reviewed:
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_clay/
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_lit/
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/delivery/PROOF_01_V2/PROOF_01_V2_CAMERA_PATH.png
