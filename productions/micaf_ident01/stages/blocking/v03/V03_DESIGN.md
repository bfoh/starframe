# MICAF ident 01, blocking v03: back to the Netflix reference

**Status (30 Nov 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
- After the v02 report: **"Yes, build v03"**. That was the answer to "build v03 with proposals P1–P9?".
- Then: **"note that the second is deviating from the netflix reference. let v3 return to the reference with much
  improvements"**.

## Why v02 left the reference (INFERRED; my reading of the Director's note)
I read "the second" as blocking v02. Against the Netflix beats (research pack §2; the `cinematic-ident` tile study,
MEASURED/OBSERVED on a 720×540 thumbnail), v02 departed in five places:

| Netflix beat | v01 | v02 (deviates) |
|---|---|---|
| The push accelerates and the strokes shred into streaks (1.4–2.4 s) | streaks sprayed over the faces | the faces dimmed to 0.3, so the mark went dark instead of turning into light |
| Through the letter: wall-to-wall bars of colour (2.4–3.05 s) | parallel bars at one angle, but in front of the mark and near-white | a radial warp around a dark centre, seen through a matte. Peak frame luminance 0.168, white share 0.064. The bright field was gone |
| The bars thin, separate and go out; one bar left (3.05–4.0 s) | a flat brown card for 10 f | an orange swish across the lens |
| Theatrical: beams of light converge to form the logo (research §1, SOURCE: Imaginary Forces) | the pieces fly in as solid objects | the pieces settle as objects; the keystone slides in from below; the light fades out with no seal |
| A dark field with one colour, until the spectrum | yes | yes |

## v03: the reference's beats, in MICAF's own shapes
The Netflix grammar is taken beat by beat. The trademark stays out (research §6, `cinematic-ident` rule 1):
- no N and no ribbon fold;
- no Netflix red #E50914;
- no **vertical** multicolour bars;
- no "ta-dum".

The MICAF form:
- **Angle:** every bar, strand and beam runs at the M's own slash angles (44–57°, "/").
- **Colours:** the M's own gradient opens into a warm spectrum: crimson → #E62226 → vermilion → #FE8F40 → amber →
  white-gold (T-GRADE-10).

| # | Frames | Netflix beat | v03 MICAF beat | Fixes it carries |
|---|---|---|---|---|
| 1–3 | f1–72 | the mark appears on black | spark f13, upper tear f13–24, **HIT 1 f25**, lower tear f26–31, **HIT 2 f32**; the faces fill by f72 | **P7:** the strikes are 7 f apart (v02: 24) |
| 4 | f73–103 | readable hold, slow push | unchanged | **P2:** the push aims at the centroid of the notch, not its throat, so the light stays in frame |
| 5 | f104–146 | the push accelerates and the strokes shred into streaks | the M shreds into strands of its own colours. Strands appear on the faces from f106. The faces dissolve from 0.8 to 0 over f122–146 while the strands brighten. The warm cut fades instead of being hidden. Bars show through the notch from f112 | **P1:** no hard hide. The light rises into the entry instead of dropping |
| 6 | f147–158 | through the letter: wall-to-wall bars of colour | the camera crosses the notch into a wall-to-wall field of slanted bars at the M's angles (lens-facing, many depths, parallax): red near, then orange, gold far | **P3:** the move ends somewhere bright (gold and white-gold far bars). The radial warp is removed |
| 7 | f156–180 | the bars thin, separate and go out; one bar is left | the bars go out one by one (each fades over 3 f, f156–178). The camera slows from 3.3 to 0.6 m/s. **One white-gold bar is left** | |
| join | f180\|181 | (none in the sting) | **a cut on the last bar.** The A-bar is a scaled copy of shot B's first frame of the Bridge light, so it lands on the same pixels | D-17 is not chosen; this follows the reference's one-bar ending. The swish is removed |
| 8 | f181–250 | theatrical: beams converge to form the logo | the bar widens into the **Bridge made of light** (f181–193), like the tear. Beams converge to form the pillars:<br>• 70 red beams rise from the lower left into the Red pillar (landing f200–228);<br>• 70 orange beams descend from the upper right into the Orange pillar (landing f204–232).<br>Each pillar fills from light to its brand gradient as its beams land. **Keystone last:** the Bridge's light turns into its gradient over f240–247, and the light goes out on the seat frame (the seal). The cut is warm and low, then white | **P5:** the keystone happens after the camera has landed 97 %. **P6:** the cut starts at 0 and peaks at 1.3 (v02: 6.0). The safe frame is checked |
| 9–10 | f251–341 | the end card | type, then the hold with the glint, unchanged | **P8:** the glint is judged at the motion stage |
| 11 | f341–360 | | the faces and type leave. Then **the cut closes back into its hairline**, the hairline runs back to T1, and a last spark goes out: the opening reversed | **P9** |

## Not built in v03
- The pieces no longer move, so v02's piece-motion checks (MOT-*, KEYSTONE-GAP, KEYSTONE-SCREEN) have nothing to
  measure. Their place is taken by the fill order, the camera's progress at the keystone and the seal checks below.
- PLAN-JOIN-COVER (the lens fully covered at the join) does not fit a join that cuts on one bar. It is replaced by
  PLAN-JOIN-BAR and PLAN-JOIN-MATCH.

## Proving checks added for v03 (`scripts/plan_qc.py`). Each limit marked P is a proposal.
| Check | Rule | For |
|---|---|---|
| PLAN-ENTRY-STEP | largest frame-to-frame mean-luma step f110–160 ≤ 8 (P) | P1 |
| PLAN-NOTCH-CENTROID | screen drift of the notch centroid f1–146 ≤ 0.002 W | P2 |
| PLAN-SPECTRUM-COVER | mean share of lit pixels (luma > 40) over f148–158 ≥ 0.5 (P) | beat 6, "wall-to-wall" |
| PLAN-JOIN-BAR | lit share at f180 in (0, 0.35] (P) | "one bar is left" |
| PLAN-JOIN-MATCH | IoU of the lit masks of f180 and f181 ≥ 0.6 (P) | the cut on the bar |
| PLAN-FILL-GAP | Bridge at 95 % of its lock-up level ≥ 8 f after the last pillar | keystone last |
| PLAN-KEY-CAM | camera B progress at the start of the Bridge's fill ≥ 0.97 | P5 |
| PLAN-SEAL | the Bridge light on its seat frame ≤ 50 % of its value 3 f earlier | P5, the seal |
| PLAN-SAFE-B | the whole mark inside the 2.39:1 picture from the pillars' half-fill to f250 | P6 |
| PLAN-STRIKE-GAP | 6 ≤ HIT 2 − HIT 1 ≤ 8 f | P7 |
| PLAN-SHRED-INSIDE | ≥ 99 % of shred-strand corners inside the mark's outline | no light sprayed over the faces (v01) |
| PLAN-BARS-BEHIND | nearest bar behind the mark's back face > 0 | v02 rule, kept |

Every pixel check is first run on v02, to see that it fails where v02 failed, before its v03 value is trusted
(lesson of 30 Nov 2026).
