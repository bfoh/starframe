# Logo reconstruction: 2D logo -> measured outline polygons

**Summary.** Turn the approved 2D logo image into outline polygons in metres (y up, holes nested) that 3D glyphs can be built from.
A trace is accepted only when it rasterises back onto its own source: `TRACE-IOU >= 0.99` and boundary p95 `<= 1 px`.
The client file is read in place. Only the derived polygons and the master's sha256 are written, to the production folder.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - Tracing the anti-aliased **coverage field** at 0.5: round-trip IoU **0.9905**, boundary p95 **<= 1 px**. Test logo 1600x900: **11 glyph groups, 5 holes, 652 vertices**. The latest pipeline run reproduced this (`PIPELINE_SUMMARY.md` section 1).
> - Tracing a **thresholded mask** of the same logo: IoU **0.972**. Every edge loses up to half a pixel.
> - PIL polygon fill is unbiased in edge coordinates: centroid exact, about **0.05 px** outward at 4x supersampling.
> - Test logo v1 had its ring clipped by the frame edge. The ring became a C-shape with **no hole**. Lesson: keep margins and check hole counts.

---

## 1. Coverage-field tracing (sub-pixel contours)

**Principle.** An anti-aliased edge pixel stores where the edge crosses it as a partial coverage value. Marching squares with linear interpolation (`skimage.measure.find_contours`) traces the continuous field at level 0.5 and puts the outline at 50 % coverage, between pixel centres. Thresholding first throws that information away and snaps every edge to the pixel grid. The script traces the field and never traces a mask (`logo_reconstruct.py:35-63`).

**When to use.** For every raster master (PNG or JPEG) before any 3D work. Use it also when a vector file exists but the Director names a raster as the master: the approved master is the authority.

**Steps**
1. Ask the Director which file is the approved master. Record its path and their words (see `brand-integrity.md`).
2. Trace it in place. The output goes to the production folder, never into the skill:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/logo_reconstruct.py /path/to/APPROVED_MASTER.png \
       --out productions/NAME/brand/logo --height-m 1.0 --fg auto --tolerance 0.25 --min-area 20 --upscale 1
   ```
   - `--fg auto` uses alpha when the file has real transparency. Otherwise it uses luma normalised between the two Otsu class means, and the class that touches the border **less** is foreground.
   - Use `--fg light|dark|alpha` when the overlay shows the wrong polarity, for example a logo on a panel that touches the frame edge.
   - `--tolerance` is the Douglas-Peucker tolerance in px. The parser default is **0.25** (the docstring's usage line said 0.5 until 20 Nov; it now matches). Pass it explicitly anyway.
   - `--min-area` drops contours under N px². A tiny dot or mark smaller than that disappears, so check the glyph count.
   - `--upscale 2` resamples bicubically before tracing. Boundary p95 is still reported in **source** pixels (`:187`).
3. Read the console line `PASS|FAIL N glyphs OUT.json`. The exit code is 0 only on PASS.
4. Open `logo_overlay.png` (red trace over the darkened source) and `logo.svg` at 100 % to look for dropped details.

**Scripts.** `${CLAUDE_SKILL_DIR}/scripts/logo_reconstruct.py` (`coverage`, `trace`, `rasterize`, `boundary_stats`, `iou`, `run`).

**References.** SOURCES **T5** `skimage.measure`: `find_contours` (marching squares, linear interpolation, output in (row, col), contours touching the edge stay open) and `approximate_polygon` (Douglas-Peucker). https://scikit-image.org/docs/stable/api/skimage.measure.html · scikit-image 0.26.0.

**Common mistakes**
- Tracing a thresholded mask: IoU 0.972 instead of 0.9905 on the same logo (measured, STARFRAME demo, 20 Nov 2026).
- Trusting `--fg auto` on a framed or panelled logo without looking at the overlay.
- Prefer a PNG master. JPEG ringing around edges distorts coverage (practice note, unsourced).

**How to test.** `TRACE-IOU >= 0.99` and `TRACE-BOUNDARY-P95-PX <= 1.0` in `logo_fidelity.json`.

**Needs Director approval.** The choice of master file. A passing trace is not brand approval: "Technical geometry validation does not constitute creative approval." (`audit/STARBOY_AUDIT.md:114`).

---

## 2. Nesting and holes

**Principle.**
- The script assigns every closed contour a nesting depth: the number of larger contours that contain its first vertex.
- Even depth means an outer outline. Odd depth means a hole. Each hole goes to the smallest even-depth outline one level up.
- One glyph group is one outer outline plus its holes. Groups are sorted left to right (`logo_reconstruct.py:84-102`).
- In y-up metres, outer outlines run counter-clockwise and holes clockwise (`_orient`, `:105-108`). The SVG uses `fill-rule="evenodd"`.

**When to use.** For any mark with counters (A, B, O, R) or enclosures (a star inside a ring).

**Steps**
1. Read the fidelity note: `N glyph groups, H holes, V vertices`.
2. Count the groups and holes on the master by eye, one per closed shape and one per counter, and compare.
3. If a count is wrong, fix the cause (margin, `--fg`, `--min-area`) and re-trace. Never edit the JSON by hand.

**Scripts.** `logo_reconstruct.trace()`. Downstream, `logo_to_3d.build()` builds one solid per group, with the origin at the group's centre so it can be animated.

**References.** SOURCES **T5**, as above. The script pads the field by 1 px so that contours touching the edge close (`:70`). Any shape cut off by the frame edge is still lost.

**Common mistakes**
- **Logo touching the frame edge.** The ring in test logo v1 was clipped and became a C-shape with no hole (measured, STARFRAME demo, 20 Nov 2026; fixed with margins at `examples/make_test_logo.py:44-45`). A clipped ring also breaks role detection in `wordmark-assembly.md`.
- **Accepting a count of 0 holes on a mark that obviously has counters.**

**How to test.** The hole count in `logo_fidelity.md` notes matches the manual count. For the test logo that is 11 groups and 5 holes.

**Needs Director approval.** None for the count itself. If the master is clipped or has no margin, ask for a better master; do not redraw the missing part.

---

## 3. Fidelity check (round trip)

**Principle.** "A trace that does not reproduce its own source must not become 3D geometry" (`logo_reconstruct.py:11-12`).
- The polygons are rasterised back with 4x4 supersampling and the holes cut out (`rasterize`, `:111-122`). The result is cut at 0.5 and compared with the source mask.
- Two numbers come out:
  - IoU, the Jaccard index.
  - The symmetric boundary distance: mean, p95, and max (the Hausdorff distance).
- PIL's fill is unbiased in edge coordinates (measured above), so a failure points at the trace, not at the check.

**When to use.** Every trace, every time the master or a flag changes.

**Steps**
1. Run section 1 and open `OUT_fidelity.md`.
2. On FAIL, inspect `OUT_overlay.png` and look at the 95th-percentile boundary misses. The usual causes are a lost thin stroke, a dropped dot, wrong polarity, or too high a `--tolerance`.
3. Lower `--tolerance` before raising `--upscale`.

**Scripts.** `logo_reconstruct.run()` writes `OUT_fidelity.{json,md}` through `starframe.report.Report`. Every check there is labelled MEASURED.

**References**
- SOURCES **T7**, Jaccard index: J = |A∩B| / |A∪B|. https://en.wikipedia.org/wiki/Jaccard_index
- SOURCES **T6** `skimage.metrics`: `hausdorff_distance`; there is **no IoU function**, so IoU is computed in numpy. https://scikit-image.org/docs/stable/api/skimage.metrics.html · 0.26.0.

**Common mistakes**
- Approving a trace from the overlay by eye.
- Comparing at a different resolution than the source.
- Loosening the 0.99 threshold to make a trace pass.

**How to test**

| Check | Rule | Why |
|---|---|---|
| `TRACE-IOU` | >= 0.99 | the trace reproduces its own source |
| `TRACE-BOUNDARY-P95-PX` | <= 1.0 (source px) | 95 % of the outline lies within 1 source pixel |

**Needs Director approval.** Only when a master cannot reach 0.99. Then show the overlay and let them choose a better master or accept it; record the words with `gate.py approve ... --despite-qc`.

---

## 4. Metres, axes and edge coordinates

**Principle.**
- Polygons are in **edge coordinates**: pixel i spans [i, i+1), x runs right and y runs down, so they map 1:1 onto SVG, PIL and metres (`:66-69`).
- Metres: `s = height_m / H` per pixel. The origin is the **image centre**, not the logo's bounding box. y is flipped up. `frame_width_m = W * s` (`:151-165`).
- Keeping the whole image frame as the reference frame is what lets `logo_to_3d.frame_final` map the front plane onto the master pixel for pixel. See `final-frame-lockup.md`.

**When to use.** Before any 3D build, camera match or clearance threshold. Clearances in `motion_qc.py` are in these metres. With `--height-m 1.0`, 2 mm is 0.2 % of the frame height.

**Steps**
1. Keep `--height-m 1.0` unless the scene scale demands otherwise, and use the same value everywhere downstream.
2. Read `image_size`, `metres_per_px` and `frame_width_m` from `logo.json`. Never recompute them from a cropped copy.

**Scripts.** `logo_reconstruct.py`. `logo_to_3d.build(data, depth_frac=0.035, bevel_frac=0.004)`: depth and bevel are fractions of the logo height.

**References.** SOURCES **T4** Convert (Blender 3.6), for when a text or curve object must become a mesh: https://docs.blender.org/manual/en/3.6/scene_layout/object/editing/convert.html. SOURCES **T2** and **T3**: Blender's SVG import is "limited to path geometry only", 3.6 and 4.5.

**Common mistakes**
- Re-centring on the logo's bounding box breaks the pixel-exact camera match.
- Mixing pixel and metre thresholds.

**How to test.** `frame_width_m / height_m == W / H` from `image_size`.

**Needs Director approval.** None.

---

## 5. Provenance: path and sha256

**Principle.** `logo.json` records the master's absolute `source` path and its `source_sha256`, so every polygon and every render traces back to one exact file (`:162-165`). A changed master invalidates everything downstream.

**When to use.** At trace time, and before every build, review pack or render.

**Steps**
1. Record the hash at intake:
   ```bash
   shasum -a 256 /path/to/APPROVED_MASTER.png
   ```
2. Before building, compare it with the trace:
   ```bash
   python3 -c "import json,hashlib,sys;d=json.load(open(sys.argv[1]));h=hashlib.sha256(open(d['source'],'rb').read()).hexdigest();print('OK' if h==d['source_sha256'] else 'MASTER CHANGED')" productions/NAME/brand/logo.json
   ```
3. On `MASTER CHANGED`, re-trace and re-run the lock-up and the assembly QC, then log it in the production ledger.

**Scripts.** `logo_reconstruct.py`. Hash manifests are covered in `brand-integrity.md`.

**References.** No SOURCES entry. This is studio practice taken from the audits:
- STARBOY froze a block by SHA-256 fingerprint (`audit/STARBOY_AUDIT.md:228`).
- HOME MADE verified with a SHA-256 manifest (`audit/HOMEMADE_AUDIT.md:598`).

**Common mistakes**
- Copying the client master into the skill library or the repo. The script reads it in place (`:13-15`).
- Brand data "stays; reference by path" (`audit/STARBOY_AUDIT.md:674`).

**How to test.** The one-liner prints `OK`. `find .claude/skills lib -name '*.png' -o -name '*.svg' -o -name '*.json'` lists no client file.

**Needs Director approval.** Any change to which file is the master.
