# Specialist critic: 3D modelling + brand fidelity (logo comparison, geometry inspection, strips)

Production: tipsy_pilot001, Proof 01 V2, path v8, global frames 144-311. Date 2026-11-21.

> Zero-context AI critic report, saved verbatim as returned (subagent output). These are critic notes: OBSERVED/INFERRED evidence, not measurements and NOT Director approval. Critics had not seen the plan, the code or each other's reports.

**Critic report: TIPSY Proof 01, modelling and brand fidelity (v8 clay and lit)**

I read only the files named in the brief: the logo comparison sheet, the geometry inspection sheet, the legibility contact sheet, and the lit and clay strip_01, strip_02 and contact.png. Frame numbers below are strip numbers, f1–168.

**1. Letterform fidelity**

OBSERVED
- The front orthographic view matches the logo crop closely:
  - the T's crossbar ends are cut at an angle;
  - the I is a parallelogram;
  - the P's counter is closed and open to view;
  - the S's flat-cut terminals are there;
  - the Y's arms meet as they do in the logo;
  - the spacing between letters matches the logo.
- In the silhouette overlay, only thin slivers appear, at the right end of the T's crossbar and on the Y's right arm.
- The roughly 10° lean is kept as drawn.
- The back face is a designed, mirrored "YSPIT", not an open shell.
- In f109–120 the T is out of frame. The word reads "IPSY", with a large foreground I and a dark wedge of the T's crossbar at top left. At speed this could read as "1PSY".
- In f121–126 the left edge of the frame cuts off the T's left arm, so it may read as Γ or 7.
- In the clay view around f122, the I's front face and side face have almost the same value. The I reads as a double-width slab, or "II".

INFERRED: The traced geometry is faithful. The wrong readings come from framing and viewing angle, not from the meshes.

**2. Geometry quality**

OBSERVED
- From f97 to f168 the shapes stay consistent. I saw no swap, morph or missing face. Clay and lit show the same forms.
- The mesh integrity table reports no non-manifold, boundary or loose geometry.
- Depth is 0.40 of cap height, which suits monumental letters.
- The bevel is 0.012 of cap height. In the end frame it reads only as a hairline edge.
- The wireframe shows fan-triangulated n-gons with long, thin triangles, dense on the S and P. At proof resolution I see no shading artefacts from this.
- In f93–96 the clay version shows a stepped, saw-tooth light edge at the right of frame. In the lit version (f92–96) there are bright specks.
- f108→109 and f120→121 look like the largest single-frame changes in the strips. I suspect near-letter parallax, but at thumbnail size I cannot rule out a jump. This must be checked at normal speed.
- The front orthographic view on the geometry sheet shows a small dark mark under the S at the baseline.

INFERRED: The stepped edge is probably the I, P and S showing past the near slab, but it could be faceting. The mark under the S may be the bottom curve's overshoot cutting through the floor.

**3. Brand fidelity in the end frame (f168)**

OBSERVED
- **Colour:** the lit letters read as a light warm grey, like putty. They are clearly darker than the logo's cream white.
- **Pink edges:** the top bevels of the T, I and P have a pink or magenta edge. So do the slab edges throughout f1–96. This does not appear in the clay version.
- **Perspective:** the low front-left view makes the T roughly 1.7–1.8× the height of the Y (by eye).
  - The P and S touch, and the S and Y overlap.
  - In the thumbnails from f133 on, the word reads "TIPSy".
  - The T's stem seems to lean more than the logo's 10°, and the letters on the right seem to lean less, so the italic is not even across the word.
- **Spelling:** correct.
- **Missing parts:** OFFICIAL, TV and the portal are absent. The sheet says they are out of scope, but a brand owner will notice.
- **First 3.8 s:** in f1–92 no letter can be identified. The viewer sees only a lit planar slab with a cast-shadow notch and a dark block above it. The brief bans "fake blocks replaced by letters", and this is exactly what a viewer may think they are seeing, even though the meshes never change.

INFERRED: The colour difference could come from exposure or from albedo; the frames cannot tell which. The pink edges are probably a red or warm rim light catching the bevel. The uneven slant is keystoning from a camera pitched upward, added to the built-in lean.

On upright versus italic: the meshes lean about 10°, as the raster does. The hero angle makes the T look more aggressively italic than the logo. I have not resolved the ambiguity.

**4. Issues**

| # | Where | What I see | Why it matters | Severity | Smallest test |
|---|---|---|---|---|---|
| A | f168 and f133–168 | T dominates; S and Y overlap; "TIPSy" reading; slant uneven across the word | The brand owner sees a distorted wordmark, not the logo | Weakens (blocks if the Director expects a logo lock-up) | In f168, measure stem lean of T, I and Y and the T:Y height ratio |
| B | f168 lit | Letters are putty grey, not cream warm white | Brand colour rule | Weakens | Compare the mean RGB of the T's front face in f168 with the logo fill in the crop |
| C | f1–96, f168 lit | Pink or magenta line on the bevels | Off-brand tint on "warm white" letters | Polish to weakens | Render f168 with the coloured rim light off; check the bevel pixel hue |
| D | f1–92 | No identifiable letter for 3.8 s; looks like blocks | Invites the "fake blocks" reading the brief forbids | Weakens | Object-ID colour pass for the whole clip (one flat colour per letter): proves which letter is seen and that nothing swaps |
| E | f109–126 | "1PSY" and Γ-like cropped-T readings | Brief moments of misreading | Weakens, to be checked at normal speed | Normal-speed viewing by someone who has not seen the brief |
| F | Geometry sheet, front view | Dark mark under the S's baseline | Possible floor intersection | Polish | Lowest Z of each letter compared with floor Z |
| G | Wireframe; f92–96 | Long, thin fan triangles; specks or stepped edge | Shading risk at full resolution | Polish | Render a 1:1 crop of the S's front face at a grazing angle with strong specular |
| H | f108→109, f120→121 | Largest single-frame changes in the strips | Possible pop | Must be checked at normal speed | Frame-difference plot of f100–125 |

**Most important single problem:** the meshes trace the logo almost exactly, but in the end frame (f168) the low front-left perspective and the grey look leave the brand owner with a lopsided, uneven-slant "TIPSy" in putty grey, not the cream-white TIPSY of the logo.

Files reviewed:
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/delivery/PROOF_01_V2/PROOF_01_V2_LOGO_COMPARISON.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/delivery/PROOF_01_V2/PROOF_01_V2_LETTER_GEOMETRY_INSPECTION.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/delivery/PROOF_01_V2/PROOF_01_V2_LEGIBILITY_CONTACT_SHEET.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_lit/strips/strip_01.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_lit/strips/strip_02.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_lit/contact.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_clay/strips/strip_01.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_clay/strips/strip_02.png
- /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_pilot001/review/proof01_v8_clay/contact.png
