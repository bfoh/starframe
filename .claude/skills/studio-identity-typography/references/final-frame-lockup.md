# Final-frame lock-up: exact silhouette match

**Summary.** The ident's last frame must reproduce the approved 2D logo's silhouette, and this is measured, not judged by eye.
`frame_final` maps the logo's front plane onto the master pixel for pixel. `silhouette_compare` measures IoU, boundary distance, precision and recall.
A plain extrusion matches only through an orthographic camera. A ray-aligned extrusion matches exactly at the one lens it was aligned for.

> **Measured in this library** (800x450 masks, IoU limit 0.98; measured, STARFRAME demo, 20 Nov 2026; latest run `PIPELINE_SUMMARY.md` sections 2-3, aligned for 85 mm)
>
> | Geometry | ortho | 300 mm | 200 mm | 135 mm | 85 mm | 50 mm |
> |---|---|---|---|---|---|---|
> | plain extrusion | **0.992 PASS** | 0.967 | 0.958 | 0.940 | 0.909 | 0.866 |
> | ray-aligned for 85 mm | 0.901 | 0.926 | not run | 0.959 | **0.992 PASS** (p95 0.0 %, precision 0.9938, recall 0.9986) | 0.935 |
>
> - In every plain perspective FAIL, precision drops while recall stays at about 0.999: the extrusion's back edges project toward the frame centre on off-axis glyphs.
> - The animated assembly (85 mm, ray-aligned) ends at **SIL-IOU 0.9924 PASS**, boundary p95 0.00 px, Hausdorff 1.00 px on a logo 170 px high.
> - The STARBOY reference silhouettes were IoU 0.9934-0.9971 (`audit/STARBOY_AUDIT.md:324`).

---

## 1. frame_final: a camera that maps the front plane onto the master

**Principle.**
- `logo_to_3d.build` puts the front faces on the plane y = 0, upright in XZ, centred at `(0, 0, z_center)`.
- `frame_final` sets the camera:
  - sensor fit HORIZONTAL, sensor width 36 mm, shift 0;
  - location `(0, -d, z_center)`, rotation (90°, 0, 0).
- Orthographic: `ortho_scale = frame_width_m`.
- Perspective: `d = frame_width_m * lens / sensor`, so the frame width at distance d equals the logo's frame width. This is the pinhole relation behind SOURCES C6, `distance = width / (2 tan(FOV/2))`.
- Resolution is 800 px wide at the logo's aspect (`logo_to_3d.py:93-116`).

**When to use.** For every shot that ends on the lock-up, and for the lock-up still itself.

**Steps (in a Blender script)**
```python
import logo_to_3d as L3
data = L3.load("productions/NAME/brand/logo.json")
glyphs = L3.build(data, depth_frac=0.035, bevel_frac=0.004, mat=gold, z_center=1.0)
cam = bl.add_camera("Camera")
L3.frame_final(cam, data, "persp", 85.0, z_center=1.0)   # or "ortho"
```
- Call `frame_final` again **after** `bl.set_stage`. The stage preset overwrites the resolution, so the demos call it from the `after_stage` hook (`examples/demo_logo_final_frame.py:62-64`).

Lens sweep demo:
```bash
nice -n 19 blender36 -b --factory-startup --python-exit-code 1 \
  --python ${CLAUDE_SKILL_DIR}/examples/demo_logo_final_frame.py -- --out OUT --render 1 --stage lookdev \
  --res 800x450 --samples 32 --save-blend 0 --opt logo=productions/NAME/brand/logo.json \
  --opt cam=85 --opt lenses=ortho,300,135,85,50 [--opt align=rays --opt align_lens=85]
```

**Scripts**
- `${CLAUDE_SKILL_DIR}/scripts/logo_to_3d.py`: `build`, `frame_final`, `lockup_distance`, `final_matrices`.
- `lighting_rigs.render_mask`: an alpha-only clay render of the named objects at 16 spp.

**References.** SOURCES **C7** Cameras, Blender 3.6: lens type, sensor fit, shift. https://docs.blender.org/manual/en/3.6/render/cameras.html. SOURCES **C6** Dolly zoom (distance formula): https://en.wikipedia.org/wiki/Dolly_zoom.

**Common mistakes**
- Setting the resolution before the stage preset.
- A non-zero `shift_x`/`shift_y`.
- A sensor fit other than HORIZONTAL.
- A different aspect from the master. `silhouette_compare` notes an "aspect mismatch".
- A camera that is still moving on the last frame. The lock-up camera must hold the final framing.

**How to test.** The `SIL-*` checks below at the lock-up frame.

**Needs Director approval.** The lock-up framing, if it differs from the master's own frame.

---

## 2. silhouette_compare: the measured match

**Principle.**
- The final frame is rendered as an alpha mask containing only the glyph geometry: film transparent, clay override, no glow or bloom.
- The master's **coverage** (not a thresholded mask) is resampled to the render size, and both sides are cut at 0.5.
- Four measures come out:
  - IoU;
  - boundary p95, as a % of logo height;
  - precision: extra pixels from visible extrusion sides, glow or bloom;
  - recall: missing pixels from bevel rounding, occlusion or a wrong pose.
- `OUT_overlay.png` colours: white = both; red = in the logo, missing from the render; cyan = in the render, not in the logo (`silhouette_compare.py:44-84`).

**When to use.** Every candidate lens and geometry, and the last frame of every assembly proof.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/silhouette_compare.py /path/to/APPROVED_MASTER.png OUT/final_mask_85mm.png \
    --out OUT/qc_sil_85mm --min-iou 0.98 --max-p95-pct 0.5 --align none
```
- `--align bbox` fits the master's box onto the render first and reports the scale and offset it needed. Use it **only to diagnose** framing, never for the gate.
- Read the overlay:
  - cyan on the centre-facing side of off-axis glyphs means extrusion walls are showing (go to section 4);
  - red along every edge means the bevel is too large.

**Scripts.** `${CLAUDE_SKILL_DIR}/scripts/silhouette_compare.py`, which reuses `coverage`, `iou` and `boundary_stats` from `logo_reconstruct.py`.

**References.** SOURCES **T7** (IoU) and **T6** (Hausdorff; no IoU in skimage) · scikit-image 0.26.0.

**Common mistakes**
- **Comparing a beauty frame with bloom.** Precision falls for reasons that have nothing to do with geometry.
- **Treating a pass as approval.** Measured QC "checks the plan, not the experience" (`audit/STARBOY_AUDIT.md:323-325`).
- **Hiding a mismatch with a dissolve to the master raster.**
  - HOME MADE v1 dissolved its 3D lock-up into the approved PNG over frames 600-620 (`audit/HOMEMADE_AUDIT.md:181`), with a front-on IoU of 0.974 (`:460`).
  - ident_v3 dissolved to `logo.jpeg` pixels (`:182`).
  - A raster resolve is a creative choice for the Director, never a repair.

**How to test**

| Check | Rule |
|---|---|
| `SIL-IOU` | >= 0.98 |
| `SIL-BOUNDARY-P95` | <= 0.5 % of logo height |
| `SIL-PRECISION` | >= 0.98 |
| `SIL-RECALL` | >= 0.98 |

**Needs Director approval.** Any lock-up delivered below these limits (`gate.py approve ... --despite-qc`), and any raster resolve at the end.

---

## 3. Lens choice

**Principle.**
- In perspective, an extruded glyph away from the optical axis shows the side walls that face the frame centre. The silhouette grows on that side, precision falls and recall does not.
- Longer lenses converge on the orthographic match, but no plain-extrusion perspective lens passed, not even 300 mm (0.967).
- Orthographic matches exactly, but it has costs:
  - it has no perspective, and "the camera distance to subject is key to the perspective of the image" (SOURCES C3);
  - Cycles 3.6 gives **no motion blur for orthographic cameras** (SOURCES C12).
- So an ortho lock-up camera cannot carry a blurred move into the final frame. A perspective lock-up needs ray-aligned geometry (section 4).

**When to use.** At design time, before animating anything that lands on the lock-up.

**Steps**
1. Choose the lock-up lens as a creative decision. `run_logo_pipeline.py --lens` defaults to 85 mm and its help text says "a creative choice".
2. If the camera moves into the lock-up, check the pan budget for that lens. SOURCES C1 (derived) gives the maximum rate as HFOV/7 s: about 5.7°/s at 50 mm, 3.4°/s at 85 mm and 2.2°/s at 135 mm on a 36 mm-wide sensor.
3. Run the lens sweep (section 1). Pick a lens, then ray-align for it.

**Scripts.** `demo_logo_final_frame.py`, `run_logo_pipeline.py`.

**References**
- SOURCES **C3**, ASC Practical Optics (8 Apr 2016): https://theasc.com/blog/the-film-book/practical-optics-testing-different-sensor-sizes
- SOURCES **C12**, Cycles Motion Blur (Blender 3.6): https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html
- SOURCES **C1**, RED panning speed: https://www.reddigitalcinema.com/red-101/camera-panning-speed

**Common mistakes**
- Choosing a long lens to "make it pass". 300 mm still failed with plain extrusion.
- Choosing ortho, then wondering why the final move has no blur.
- Front-on lock-ups hide depth: "In the film itself you see less of that depth. The camera now ends straight-on" (`audit/HOMEMADE_AUDIT.md:102`). Depth must show in the moves before the lock-up (`wordmark-assembly.md`).

**How to test.** The lens table: plain extrusion FAILs at every perspective lens, which is the expected negative control.

**Needs Director approval.** The lock-up lens and whether the ending is front-on. Both are creative decisions.

---

## 4. Ray-aligned extrusion

**Principle.**
- `logo_to_3d.ray_align` scales every glyph's **back-face** vertices by `k = (d + depth) / d` about the optical axis: x about 0 and z about `z_center` (`logo_to_3d.py:70-86`).
- After that, every side wall lies on a view ray from the lock-up camera. The walls vanish at the lock-up, the silhouette equals the 2D logo at any focal length, and the letters keep their real depth for the moves before the lock-up.
- The taper is tiny:
  - k = 1.014 at 50 mm and 1.002 at 300 mm (measured, STARFRAME demo, 20 Nov 2026);
  - 1.008 at 85 mm, derived from d = 1.778 m x 85/36 = 4.20 m and a depth of 0.035 m.
- The geometry and the lock-up camera are now one design. Change the lens, the camera position or `z_center`, and you must re-align.

**When to use.** For any perspective lock-up of an extruded logo.

**Steps**
1. `glyphs = L3.build(data, z_center=1.0)`
2. `L3.ray_align(glyphs, data, lens=85.0, z_center=1.0)`. Run this **before** animating: it uses each object's rest `matrix_world`.
3. `L3.frame_final(cam, data, "persp", 85.0, z_center=1.0)`, with the same lens and the same `z_center`.
4. End to end, without a client logo:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/examples/run_logo_pipeline.py --out OUT --lens 85 --every 24 --stage motion
   ```
   This generates the generic test logo (`examples/make_test_logo.py`). Pass `--logo` with a master path only inside a production.

**Scripts.** `logo_to_3d.ray_align`, `demo_logo_final_frame.py --opt align=rays --opt align_lens=85`, `run_logo_pipeline.py` (writes `PIPELINE_SUMMARY.md`; exit 1 if a required check fails).

**References.** SOURCES **C7** (perspective camera model). The method itself is STARFRAME's own, measured above.

**Common mistakes**
- **Changing the lens after alignment.** At 135 mm the 85 mm-aligned geometry scores 0.959, "no better than plain" (`PIPELINE_SUMMARY.md` §2-3).
- **Aligning after keyframing.** The function reads the current placement.
- **Expecting ortho to still pass.** Aligned geometry fails ortho (0.901) because the taper is visible there.

**How to test**
- `SIL-IOU >= 0.98` at the aligned lens.
- Keep one other lens in the sweep as a negative control: it must FAIL. That proves the alignment is lens-specific and was actually applied.

**Needs Director approval.** The lens, which is creative. Any later camera change re-opens the lock-up approval.
