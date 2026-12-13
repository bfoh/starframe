---
name: studio-identity-typography
description: Turn an approved 2D studio logo into exact 3D geometry and an ident whose final frame matches the logo pixel-for-pixel — sub-pixel logo tracing with holes and provenance (sha256), round-trip fidelity check, extruded bevelled glyphs, final-frame camera matching, ray-aligned extrusion so a perspective lock-up still reproduces the 2D silhouette, silhouette comparison (IoU, boundary distance, precision/recall, overlay), and wordmark/letter assembly solved backwards from the lock-up (container / nested / letter roles, no collisions). Use when building or checking a logo reveal, lettering, wordmark or lock-up, when "the letters don't look 3D", when the end frame drifts from the approved logo, or when brand wording/geometry must be protected.
when_to_use: Triggers include "logo to 3D", "trace the logo", "lock-up", "final frame must match the logo", "letters assemble / swing in", "wordmark", "are the letters 3D", "silhouette", "kerning", "STARBOY MOVIES wording", "HomeMade logo", and any ident end card.
argument-hint: "[logo image or lock-up task]"
metadata:
  library: STARFRAME
  blender: "3.6.23 LTS"
---

# Studio identity and typography

The approved 2D logo is the authority. Everything is measured against it:
the trace must reproduce it, the 3D build must reproduce it orthographically,
and the animation's last frame must reproduce it through the real camera.

## Workflow
1. **Trace** (system python; logo read in place, outputs to the production folder):
   `python3 ${CLAUDE_SKILL_DIR}/scripts/logo_reconstruct.py LOGO.png --out PROD/identity/logo --height-m 1.0 [--fg auto|light|dark|alpha]`
   → `logo.json` (glyph groups: outer + holes, metres, source sha256), overlay, SVG,
   and a fidelity report (TRACE-IOU ≥ 0.99, boundary p95 ≤ 1 px). Check the hole count.
2. **Build and frame** (Blender, `scripts/logo_to_3d.py`):
   `build(data, depth_frac=0.035, bevel_frac=0.004, mat, z_center=1.0)` → one object per glyph;
   `frame_final(cam, data, mode="persp"|"ortho", lens, z_center)` puts the logo's front plane
   exactly on the reference framing; `ray_align(objs, data, lens, z_center=...)` scales back
   faces onto the lock-up camera's view rays so a perspective lock-up is exact.
3. **Compare** the rendered lock-up silhouette (alpha) with the logo:
   `python3 ${CLAUDE_SKILL_DIR}/scripts/silhouette_compare.py LOGO.png FINAL_MASK.png --out OUT/qc_silhouette`
   (SIL-IOU ≥ 0.98, SIL-BOUNDARY-P95 ≤ 0.5 % of logo height, precision/recall ≥ 0.98; overlay:
   red = missing, cyan = extra).
4. **Animate** the assembly backwards from the lock-up (`examples/demo_wordmark_assembly.py`
   pattern) and run animation-motion `motion_qc.py` (final pose 1e−5 m, clearance, order).
5. Everything end to end on any logo:
   `python3 ${CLAUDE_SKILL_DIR}/examples/run_logo_pipeline.py --out OUT [--logo LOGO.png] [--lens 85] [--every 24]`

## Supplement techniques (proof_rendered on HOME MADE, 20 Nov 2026; none approved)
Each has a script, a negative control and its own QC. Brand framing: pass the
brand rule's logo box (`--opt box=X,Y,W,H`, HOME MADE 158,159,1600,800) so
`brand_frame_data` + `frame_brand` frame by lens shift (ray alignment stays exact).
- **Premium letter arrival** (`scripts/letter_arrival.py`, `examples/demo_letter_arrival.py`,
  QC `scripts/letter_qc.py` on the keyed values and `scripts/letter_emergence_px.py` on the pixels):
  each letter approaches along the render camera's ray, lights up from black, decelerates on a seat
  path and sets down onto the baseline in reading order; camera settles into the lock-up. Judge
  emergence in the PIXELS: a keyed 7-frame light-up still popped on screen (c1 v5). Recipe:
  [references/premium-letter-arrival.md](references/premium-letter-arrival.md)
- **Monumental emblem reveal** (`scripts/emblem_reveal.py`, `examples/demo_emblem_reveal.py`,
  QC `scripts/view_qc.py`): per-part depth, turntable ending exactly at the lock-up,
  orthographic front/three-quarter/side/rear inspection of the TRUE solids. Recipe:
  [references/emblem-reveal.md](references/emblem-reveal.md)
- **Light-to-object** (`scripts/light_to_object.py`, `examples/demo_light_to_object.py`,
  QC `scripts/transform_qc.py --mask`, reference `scripts/trace_ref.py`): projector light
  becomes gold through an area-uniform forming edge, no flash. Recipe:
  [references/light-to-object.md](references/light-to-object.md)
- Final masks for silhouette checks render at **1600x900** (thin strokes fail at 960x540
  with no geometry change) against `trace_ref.py` references of the same size.

## Demos (generic test logo, no client artwork)
```
blender36 -b --factory-startup --python-exit-code 1 --python ${CLAUDE_SKILL_DIR}/examples/make_test_logo.py -- --out OUT
python3 ${CLAUDE_SKILL_DIR}/examples/run_logo_pipeline.py --out OUT
```
Measured on the test logo (800x450): trace IoU 0.9905 (thresholded-mask
tracing gave 0.972); plain extrusion matches only in orthographic (0.992),
perspective 300 mm 0.967 → 50 mm 0.866, all FAIL; ray-aligned for 85 mm
matches at 85 mm (0.9924) and only there; the animated assembly's last
frame matches the logo at 0.9924, clearance 6.73 mm, final error 0.

## Recipes
- [references/logo-reconstruction.md](references/logo-reconstruction.md)
- [references/final-frame-lockup.md](references/final-frame-lockup.md)
- [references/wordmark-assembly.md](references/wordmark-assembly.md): with animation-motion `dimensional-lettering.md` (**priority benchmark**)
- [references/brand-integrity.md](references/brand-integrity.md)
- [references/premium-letter-arrival.md](references/premium-letter-arrival.md), [references/emblem-reveal.md](references/emblem-reveal.md), [references/light-to-object.md](references/light-to-object.md)

## Rules
- The studio's name is always written exactly **STARBOY MOVIES**. HOME MADE
  wording follows the approved logo file. Never retype a logo's text when
  the traced geometry exists.
- Brand geometry is deterministic: traced and built by script, never
  regenerated by an image/video model. Proportions change only with Director approval.
- Client logos are read in place; traces, meshes and renders go to the
  production folder, never into this shared skill library.
- A trace that fails its own round-trip check must not become geometry.
- Ray alignment is camera-specific: re-run it whenever the lock-up camera
  or lens changes, and re-check the silhouette.
- Glyphs enclosed by another glyph arrive along the view axis or before
  their container; never through it in the same plane.
- Geometry inspection uses the true (un-aligned) solids; ray-aligned backs flare
  0.7-1.1 % and read as wall leaks in an orthographic view.
- Lighting values found on one client's subject (e.g. HOME MADE glint 2 W) are
  benchmark values, not a house look: re-measure per brand.

## Needs the Director
Approval of the lock-up frame itself, the extrusion depth and bevel size,
letter materials, and the assembly's character at normal speed.
