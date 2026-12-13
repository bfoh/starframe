# Critic notes H02: zero-context critic on the three hero keyframes (22 Nov 2026)

The critic read only `CRITIC_BRIEF_H02.md` and the three images. Its notes are evidence. They are not approval, and
it gave no scores (its own standing rule). Below, first my check of its factual claims, then its main points in
short. The full text is kept in the session transcript.

## Check of its factual claims (MEASURED with the ID pass: R = front, R+G = bevel, G = side)
| Critic claim | Check | Verdict |
|---|---|---|
| C: "dark offsets to the right of each letter … cast shadows on a backdrop right behind the letters" | Box right of the T crossbar: 71 % side wall. Right of the I: 89 % side wall. Right of the P: 96 % background. Right of the Y (x 1200): background | **Partly.** T and I: their own graphite side walls, seen from the centred camera. P and Y: shadows on the cove wall (from the fill) |
| C: the floor/background junction sits at the baseline, with a faint coloured line | Letter-free columns x 20–120: luma 0.028 at row 435 → 0.064 (437) → 0.080 (439). The letters' bottom row is 438 | **Supported.** A seam runs tangent along the feet. It does not cross the letters, but it is a line along their base |
| C: fronts "neutral to slightly cool grey rather than warm #F7F6F2" | Median of the flat fronts (0.886, 0.878, 0.871): R > G > B | **Not supported** on "cool": slightly warm, about 9 % darker than the brand white. "Grey-white" is consistent with darker |
| C: S–Y spacing is tight (about 10–15 px) | The C2 target projected through this camera has the same gap (row 245: S ends at x 889). Silhouette IoU 0.9924 | **It is the logo's own spacing (C2),** not a render error. Whether C2 is the approved geometry is still H-1 |
| B: gold bevels read orange rather than #E7AF55 | Bevel hue 29.6° against brand gold 37.0° (A 39.4°, C 37.8°) | **Supported.** The dusk sun (1.0, 0.72, 0.42) pushes it about 7° towards orange |
| A: gold lumpy, highlight zig-zags, bumpy edge | Traced S outline turn per vertex: median 2.2°, p95 8.6°, max 17.7° | **Supported** (my own finding too, lesson recorded) |
| A: gold "may not be the same model or rim profile as C's" | All three stills are built by the same `build_letters(data, 20, 0.5, 0.03)` call | **Not supported.** It is the same 0.6 m bevel, seen at macro distance |
| A: the word is unreadable | — | Consistent with my read |

## Its main points (OBSERVED unless marked)
- **A:**
  - Unreadable, frame-filling diagonals, layered depth.
  - But the gold is lumpy ("melted rather than machined"), and the white face is the largest and brightest area and
    is flat ("matte plastic").
  - Large crushed blacks.
  - The S terminal reads as a "pipe cap".
- **B:**
  - The strongest sense of scale and physicality: the cropped Y, deep extrusions, contact reflections.
  - But about 40 % of the frame is empty haze, and its brightest area is the empty horizon glow.
  - T, I and P are crushed into about 110 px.
  - The T's foot meets the horizon (a tangent).
  - The right 20 % is a formless dark slab with a gold sliver at the edge.
  - INFERRED: the slab grid reads as "lobby-sized"; fog plus tiles is a generic look.
- **C:**
  - The closest to its brief: frontal, centred, legible, about 80 %W, crisp gold rims, closest to the brand palette,
    no bloom.
  - But the fronts are evenly lit ("standard 3D-text template"), and the baseline seam is tangent to the feet.
  - The red light hits only the T, and its reflection is a sharp saturated streak (x 205–225) inconsistent with the
    other soft reflections.
- **Continuity (its single most important problem):** the three frames sit in three worlds (no environment / dusk
  plaza with fog / navy cove) with three gold looks, so "as they stand they cannot read as the start, middle and end of
  one continuous shot".
- **Its single change per image:**
  - A: a crisp, machined gold edge (fix the wobble);
  - B: a less oblique camera so T-I-P gain width and fill the empty left half;
  - C: shaped light across the fronts (gradient or specular sweep), then move the floor/wall seam off the baseline.
