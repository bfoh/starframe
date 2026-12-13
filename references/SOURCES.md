# STARFRAME: verified reference sources for the cinematic ident pipeline

Compiled 2026-11-20 for the pipeline stack: **Blender 3.6.23 LTS** (primary) plus Blender 4.5 LTS, **Cycles CPU only** by the Director's instruction of 13 Nov 2026 (EEVEE is not used; a GPU Workbench preview stage `blocking_wb` exists in `lib/starframe/bl.py` but is refused unless the Director agrees and `SF_ALLOW_GPU_PREVIEW=1` is set), bpy scripts, **FFmpeg 7.1** (no ffprobe installed), numpy and scikit-image.

## How to read this file

- **Fetched: yes** means the URL was retrieved during this task (by WebFetch, or by `curl` for raw text and JSON), and the attached fact was checked against the retrieved content. Nothing was executed from the web.
- **Fetched: no (book)** means a printed book cited from bibliographic memory. It was not fetched.
- **UNVERIFIED** means the page could not be retrieved (403, 404 or bot wall) or the fact was not found on any fetched page. Do not rely on these without checking.
- **(derived)** marks a number calculated from fetched facts. It is not quoted from the source.
- **Defaults:** most Blender manual pages **do not state default values**. Defaults are listed only where a page states them.
- **Version confirmation:** `https://download.blender.org/release/Blender3.6/` (fetched) lists **3.6.23 (17-Jun-2025)** as the highest 3.6.x. `https://download.blender.org/release/Blender4.5/` (fetched) lists **4.5.16 (10-Nov-2026)** as the highest 4.5.x. Only the directory listings were read, and no binaries were downloaded.
- **FFmpeg version pinning:** the ffmpeg.org HTML docs track git master. For example, master already lists `blackdetect_vulkan`, which 7.1 does not have. The **n7.1-tagged `doc/filters.texi`** was therefore fetched as the version-exact source, and the HTML page is cited for its readable anchors.

---

## 1. cinematography (12 fetched sources + 2 books)

**C1. Panning Speed Best Practices (RED Digital Cinema)** · https://www.reddigitalcinema.com/red-101/camera-panning-speed (`red.com/red-101/camera-panning-speed` returns a 301 redirect here) · cinematography
- Rule of thumb: "pan no faster than a full image width every seven seconds". The rule assumes "traditional theatrical viewing at 24 fps with a 180° shutter angle". RED calls it a starting point, not a hard limit.
- Longer focal lengths and smaller sensors need slower *rotation*, though the 7 s per frame width rule holds regardless of lens or sensor. Larger shutter angles look smoother but more smeared, smaller angles look crisper but choppier. High-contrast scenes strobe more. Swish pans are exempt.
- (derived) The max pan rate is HFOV/7 s, where HFOV = 2·atan(sensor_width / (2·focal)). For a 36 mm-wide sensor: 24 mm ≈ 10.5°/s, 35 mm ≈ 7.8°/s, 50 mm ≈ 5.7°/s, 85 mm ≈ 3.4°/s, 135 mm ≈ 2.2°/s.
- Version: camera-agnostic, 24 fps / 180° · Fetched: yes

**C2. Shutter Angles & Creative Control (RED Digital Cinema)** · https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial · cinematography
- The most common cinema setting is "near 180°, which equates to a shutter speed near 1/48 of a second at 24 fps". Above 180° motion looks more smeared, below 180° more stuttered. Angles well below 180° resemble 1950s newsreels.
- (derived) Blender's Cycles **Shutter** is measured in frames (see C12), so 180° = **0.5 frames** and 90° = 0.25 frames.
- Version: general · Fetched: yes

**C3. Practical Optics 1: Testing Different Sensor Sizes (ASC blog, Benjamin B, 8 Apr 2016)** · https://theasc.com/blog/the-film-book/practical-optics-testing-different-sensor-sizes · cinematography (lens choice)
- "Short focal lengths have wide angles of view; long focal lengths have narrow ones." Also: "the camera distance to subject is key to the perspective of the image", and "magnification and compression are created by camera distance".
- Matched framing at 5 ft needed 67 mm on 36×20 mm, 48 mm on Super 35 and 24 mm on Super 16. "larger formats require longer lenses for similar compositions"; at the same distance they also give less depth of field. (The author notes this is exploratory, not expert, testing.)
- Version: general · Fetched: yes

**C4. Tracking shot (Wikipedia)** · https://en.wikipedia.org/wiki/Tracking_shot · cinematography (camera move vocabulary)
- Tracking: the camera "follows backward, forward or moves alongside the subject". A trucking shot moves left or right. A dolly shot moves toward or away from the subject. A dolly "rides on rails similar to a railroad track". A pan pivots in place, so it is not a tracking shot.
- Version: n/a · Fetched: yes

**C5. Crane shot (Wikipedia)** · https://en.wikipedia.org/wiki/Crane_shot · cinematography (crane / ascent)
- "a shot taken by a camera on a moving crane or jib": the camera is raised, lowered or swung. Examples include the rising pull-back reveal in *Oh! What a Lovely War*, which starts on one grave and reveals "hundreds of identical crosses", and the backing, rising shot in *High Noon*.
- Version: n/a · Fetched: yes

**C6. Dolly zoom (Wikipedia)** · https://en.wikipedia.org/wiki/Dolly_zoom · cinematography
- The camera dollies while zooming the opposite way to "keep the subject the same size in the frame", while the background changes size.
- Formula: distance = width / (2·tan(FOV/2)). Example: 90° FOV at 2 m gives a 4 m width. Use it to drive Blender focal length against camera distance.
- Version: n/a · Fetched: yes

**C7. Cameras (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cameras.html · cinematography
- Lens Type: Perspective, Orthographic or Panoramic (Cycles only). Focal Length, or Field of View via Lens Unit. Shift moves vanishing points without tilting. Clip Start/End.
- Depth of Field: Focus Object (disables Distance), Focal Distance, F-Stop (lower means more blur), Blades (min 3), Rotation, Ratio (1.0 = no anamorphic distortion).
- Sensor Fit: Auto, Horizontal or Vertical, plus Size/Width/Height. The page states **no numeric defaults**.
- Version: Blender 3.6 · Fetched: yes

**C8. Follow Path Constraint (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/animation/constraints/relationship/follow_path.html · cinematography (dolly / track / orbit rails)
- Options: Target (must be a Curve), Offset (frames), Forward Axis, Up Axis, Fixed Position, Curve Radius, Follow Curve, Animate Path, Influence.
- Precise timing: keyframe the curve's **Evaluation Time** F-Curve (first frame value, then last frame value). A flat Speed F-Curve parks the owner. Don't confuse this with Clamp To, which is location-driven rather than time-driven.
- Version: Blender 3.6 · Fetched: yes

**C9. Track To Constraint (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/animation/constraints/tracking/track_to.html · cinematography (aim / orbit)
- Options: Target, Track Axis (negative values point away), Up (kept toward global Z), Target Z (use the target's local Z), Influence. **Track Axis and Up must differ** or the constraint stops working.
- The camera convention of Track −Z with Up Y is general Blender knowledge. The page does not state it.
- Version: Blender 3.6 · Fetched: yes

**C10. Damped Track Constraint (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/animation/constraints/tracking/damped_track.html · cinematography
- Options: Target, Track Axis (−X…Z), Influence. It "uses a pure Swing rotation, i.e. the shortest possible single axis rotation", with no Up-axis option.
- Version: Blender 3.6 · Fetched: yes

**C11. F-Curve Modifiers (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/editors/graph_editor/fcurves/modifiers.html · cinematography (procedural camera shake), animation
- **Noise** options: Scale, Strength, Phase (seed), Offset, Depth, Blend Type (Replace/Add/Subtract/Multiply).
- **Cycles**: Before/After Mode (No Cycles, Repeat Motion, Repeat with Offset, Repeat Mirrored), Count (0 = infinite). It "can only be the first modifier".
- **Stepped Interpolation**: Step Size, Offset, Start/End Frame. Other types: Generator, Built-in Function, Envelope, Limits. Restrict Frame Range takes Start/End and Blend In/Out.
- Version: Blender 3.6 · Fetched: yes

**C12. Cycles Motion Blur (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html · cinematography
- Position: Start on Frame, Center on Frame or End on Frame. **Shutter** is the "time in frames" from opening to closing; the page's example is 1.0. Rolling Shutter: None or Top-Bottom, plus Rolling Shutter Duration. Shutter Curve: X is time, Y runs 0–1.
- Limitations: bake physics first. **Deformation blur does not work on objects with Auto Smooth enabled** (this conflicts with Bevel Harden Normals / Weighted Normal in 3.6; see M1 and M4). No blur for orthographic cameras or for light movement. The page does not mention Motion Steps.
- Version: Blender 3.6 (in 4.2+ the position property moved; see the compatibility section) · Fetched: yes

Books (not fetched):
- *American Cinematographer Manual*, ASC Press. It reportedly contains "Critical Panning Speed" tables keyed to focal length and frame rate. **UNVERIFIED**: the table values and the current edition's details were not accessible.
- Christopher J. Bowen, *Grammar of the Shot*, 4th ed., Routledge, 2017. Not fetched; details from memory.

UNVERIFIED for this library:
- American Cinematographer, Feb 1963, Q&A on the Manual's panning tables ("Section 4"): https://lantern.mediahist.org/catalog/americancinemato44unse_0078 (blocked by a bot wall; known only from a search snippet).
- Ohio State "Introduction to Film", Cinematography II (camera movement definitions): https://ohiostate.pressbooks.pub/introfilm/?p=372 (HTTP 403).
- ASC podcast page on the AC Manual: https://theasc.com/podcasts/ac-manual-mullen-hummel-holben (HTTP 404).

---

## 2. 3d-modeling-materials (12 fetched sources)

**M1. Bevel Modifier (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/bevel.html · 3d-modeling-materials
- Affect: Vertices or Edges. Width Type: Offset, Width, Depth, Percent or Absolute. Width. Segments. Limit Method: None, Angle, Weight or Vertex Group (the default angle is not stated). Profile: Superellipse (Shape has no effect below 2 segments) or Custom Profile.
- Geometry: Miter Inner/Outer (Sharp/Patch/Arc), Spread, Intersections (Grid Fill/Cutoff), Clamp Overlap, Loop Slide.
- Shading: **Harden Normals** ("you need custom normals data", meaning **Auto Smooth on in 3.6**), Mark Seam/Sharp, Material Index (−1 = nearest face's material), Face Strength (None/New/Affected/All).
- Version: Blender 3.6 · Fetched: yes

**M2. Solidify Modifier (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/modifiers/generate/solidify.html · 3d-modeling-materials
- Mode: **Simple (default)** or Complex. Thickness. Offset ranges −1…1 (0 = centred). Even Thickness, High Quality Normals, Rim Fill, Only Rim, Flip Normals, Material Offset, Crease Inner/Outer/Rim, Clamp (0–2) and Angle Clamp, Shell/Rim output vertex groups.
- Non-uniform object scale varies the thickness, so apply the scale first. For precise walls use Complex with Thickness Mode = Constraints.
- Version: Blender 3.6 · Fetched: yes

**M3. Curve Geometry: Extrude & Bevel (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/curves/properties/geometry.html · 3d-modeling-materials, studio-identity-typography (Text objects share these settings)
- Offset, Extrude (along ±local Z), Taper Object, Taper Mode (Override/Multiply/Add), Map Taper.
- Bevel: Round (Depth, Resolution, Fill Caps), Object, or Profile (curve widget).
- Factor Start/End with Mapping (Resolution/Segments/Spline): useful for "draw-on" reveals of logo strokes.
- Version: Blender 3.6 · Fetched: yes

**M4. Weighted Normal Modifier (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/modifiers/modify/weighted_normal.html · 3d-modeling-materials
- Weighting Mode: Face Area, Corner Angle or Face Area and Angle. **Weight 50 = uniform** weighting; above 50 adds contrast, below 50 reduces it. Threshold, Keep Sharp, Face Influence (reads Bevel's Face Strength), Vertex Group.
- "requires custom normals to be enabled": Auto Smooth in Object Data ‣ Normals (3.6). In 3.6 the page lives under *modify/*; the `normals/` path returns 404.
- Version: Blender 3.6 · Fetched: yes

**M5. Mesh Clean Up (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/meshes/editing/mesh/cleanup.html · 3d-modeling-materials
- Decimate Geometry (Ratio, Vertex Group, Weight, Invert, Symmetry), Delete Loose, Degenerate Dissolve (zero-length edges, zero-area faces), Make Planar Faces (Factor, Iterations), Split Non-Planar Faces, Split Concave Faces, **Merge by Distance** (Merge Distance, Unselected), Fill Holes. The fetched content did not cover Limited Dissolve.
- Version: Blender 3.6 · Fetched: yes

**M6. Select All by Trait: Non-Manifold (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/meshes/selecting/all_by_trait.html · 3d-modeling-materials
- Select Non-Manifold works in Vertex/Edge mode only. Options: Extend, Wire, Boundaries, Multiple Faces (3+ faces per edge), Non Contiguous (opposed normals), Vertices. Also Select Loose Geometry and Interior Faces.
- Version: Blender 3.6 · Fetched: yes

**M7. BMesh Module (bmesh), API 3.6** · https://docs.blender.org/api/3.6/bmesh.html · 3d-modeling-materials
- `bmesh.new(use_operators=True)`, `bm.from_mesh(me)` / `bm.to_mesh(me)`, `bmesh.from_edit_mesh(me)`, `bmesh.update_edit_mesh(mesh, loop_triangles=True, destructive=True)`, `bm.free()`.
- Custom data layers are reached through `bm.loops.layers.uv.active` and similar. Tessellation is not stored in BMesh, so recalculate it after edits. Submodules: ops, types, utils, geometry.
- Version: Blender 3.6 API · Fetched: yes

**M8. BMesh Types (bmesh.types), API 3.6** · https://docs.blender.org/api/3.6/bmesh.types.html · 3d-modeling-materials
- `ensure_lookup_table()` is required for int subscription (`bm.verts[i]`) and "needs to be called again after adding/removing data".
- `from_mesh(mesh, face_normals=True, vertex_normals=True, use_shape_key=False, shape_key_index=0)`. `normal_update()` returns zero normals for wire vertices.
- Version: Blender 3.6 API · Fetched: yes

**M9. mathutils.bvhtree, API 3.6** · https://docs.blender.org/api/3.6/mathutils.bvhtree.html · 3d-modeling-materials (proof tests: ray hits, overlap)
- Constructors: `FromBMesh(bmesh, epsilon=0.0)`, `FromObject(object, depsgraph, deform=True, render=False, cage=False, epsilon=0.0)`, `FromPolygons(vertices, polygons, all_triangles=False, epsilon=0.0)`.
- Methods: `ray_cast(origin, direction, distance)` and `find_nearest(origin, distance)` both return (location, normal, index, distance) or Nones. `find_nearest_range` returns a list. `overlap(other_tree)` returns index pairs.
- Version: Blender 3.6 API (4.0: FromObject needs an *evaluated* depsgraph; see the compatibility section) · Fetched: yes

**M10. Principled BSDF (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/principled.html · 3d-modeling-materials
- 3.6 socket names: Base Color, Subsurface, Subsurface Radius, Subsurface Color, Subsurface IOR, Subsurface Anisotropy, Metallic, **Specular**, Specular Tint, Roughness, Anisotropic, Anisotropic Rotation, Sheen, Sheen Tint, **Clearcoat**, Clearcoat Roughness, IOR, **Transmission**, Transmission Roughness, **Emission**, Emission Strength, Alpha, Normal, Clearcoat Normal, Tangent.
- Distribution: GGX or Multiple-scattering GGX. Subsurface methods: Christensen-Burley, Random Walk (Fixed Radius), Random Walk.
- Specular = ((ior−1)/(ior+1))²/0.08, so (derived) 0.5 corresponds to 4% F0 (IOR 1.5).
- Version: **Blender 3.6 only** (renamed in 4.0) · Fetched: yes

**M11. Physically Based API: materials (physicallybased.info data)** · https://api.physicallybased.info/materials · 3d-modeling-materials
- **Gold**: `color` [1.059, 0.773, 0.307], `specularColor` [1.001, 0.985, 0.523], metalness 1, `complexIor` [0, 6.59401, 0.351563, 2.08143, 1.85894, 1.49631]. Its optical source is refractiveindex.info Au (Babar).
- Other metals' `color`: Brass [0.91, 0.778, 0.423], Copper [0.932, 0.623, 0.522], Silver [0.991, 0.985, 0.974], Aluminum [0.916, 0.923, 0.924], Chromium [0.654, 0.685, 0.701].
- The red channel of gold's `color` exceeds 1.0, so clamp it for a 3.6 Base Color. Mapping `specularColor` to 4.x **Specular Tint** (F82 edge tint) is an inference; the JSON does not state it.
- Version: live data as of 2026-11-20 · Fetched: yes (WebFetch and raw JSON via curl)

**M12. Optical constants of Au (Johnson & Christy), refractiveindex.info** · https://refractiveindex.info/?shelf=main&book=Au&page=Johnson · 3d-modeling-materials
- Dataset: P. B. Johnson & R. W. Christy, "Optical constants of the noble metals", *Phys. Rev. B* 6, 4370–4379 (1972). Range 0.188–1.937 µm, room temperature.
- The n/k numbers render via script and were **not visible** in the fetch, so no n/k values are quoted. Use the page's CSV download if you need them.
- Version: n/a · Fetched: yes (values not extracted)

---

## 3. animation-motion (10 fetched sources + 3 books)

**A1. Robert Penner's Easing Functions (index page)** · http://robertpenner.com/easing/ · animation-motion
- "A collection of swappable functions that add flavor to motion". Code is "Open Source under BSD and MIT Licenses". Links the "Tweening chapter of my book" (A2).
- Version: n/a · Fetched: yes

**A2. Penner, Chapter 7 "Motion, Tweening, and Easing" (PDF)** · http://robertpenner.com/easing/penner_chapter7_tweening.pdf · animation-motion
- Signature `function (t, b, c, d)`, where t = time, b = beginning position, c = total change, d = duration. `Math.easeInQuad = function (t, b, c, d) { return c*(t/=d)*t + b; };`
- Families covered: Quadratic, Cubic (t³), Quartic (t⁴), Quintic (t⁵), Sinusoidal, Exponential (2^(10(t−1))), Circular (1−√(1−t²)). Back, Elastic and Bounce are **not** in this chapter.
- Version: book chapter, 2002 · Fetched: yes (text extracted locally from the fetched PDF)

**A3. Easing Functions Cheat Sheet (easings.net)** · https://easings.net/ · animation-motion
- 30 named functions: easeIn/Out/InOut × Sine, Quad, Cubic, Quart, Quint, Expo, Circ, Back, Elastic, Bounce. Input x runs 0→1. The site credits Andrey Sitnik and Ivan Solovev and does not mention Penner on the fetched page. The fetched page shows no per-function formulas.
- Version: n/a · Fetched: yes

**A4. Spring-It-On: The Game Developer's Spring-Roll-Call (theorangeduck.com, 2021)** · https://theorangeduck.com/page/spring-roll-call · animation-motion
- Critical damping when `damping = 2*sqrt(stiffness)`; damping ratio r = d/(2√s).
- `halflife_to_damping(h) = (4*0.69314718056)/(h+eps)`. `fast_negexp(x) = 1/(1+x+0.48x²+0.235x³)`. Exact `critical_spring_damper_exact` and `simple_spring_damper_exact` updates. Good for frame-rate-independent settles.
- Author: the page text does not name one. The site is linked to the *orangeduck* GitHub (Daniel Holden), so treat attribution as likely, not confirmed.
- Version: n/a · Fetched: yes

**A5. Damped Springs (Ryan Juckett, 2012)** · https://www.ryanjuckett.com/damped-springs/ · animation-motion
- Damping ratio ζ: <1 under-damped (overshoot), =1 critically damped, >1 over-damped. Angular frequency ω = √(k/m).
- Closed-form solution. `CalcDampedSpringMotionParams` precomputes coefficients for a fixed timestep, and `UpdateDampedSpringMotion` applies them. Fits fixed 24 fps baking well.
- Version: n/a · Fetched: yes

**A6. Twelve basic principles of animation (Wikipedia)** · https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation · animation-motion (arcs and spacing summary)
- The 12 principles: Squash and stretch, Anticipation, Staging, Straight ahead action and pose to pose, Follow through and overlapping action, Slow in and slow out, Arc, Secondary action, Timing, Exaggeration, Solid drawing, Appeal.
- Arc: natural motion follows curved paths. Slow in/out: drawings concentrate at the ends and spread out in the middle. Timing: the number of frames sets speed and weight.
- Version: n/a · Fetched: yes

**A7. F-Curve Properties (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/editors/graph_editor/fcurves/properties.html · animation-motion
- Interpolation: Constant, Linear or Bézier. Easing by strength: Sinusoidal, Quadratic, Cubic, Quartic, Quintic, Exponential, Circular. Dynamic effects: Back, Bounce, Elastic (parameters Back, Amplitude, Period). Easing type: Automatic Easing, Ease In, Ease Out, Ease In Out.
- Handle types: Automatic, Auto Clamped, Vector, Aligned, Free. Handle Smoothing: None or Continuous Acceleration.
- Version: Blender 3.6 · Fetched: yes

**A8. F-Curve Editing (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/editors/graph_editor/fcurves/editing.html · animation-motion
- Interpolation Mode `T`, Easing Type `Ctrl-E`, Handle Type `V`. Clean Keyframes `X` (Key ‣ Density). Decimate (Ratio or Allowed Change). Smooth `Alt-S` and Smooth (Legacy) `Alt-O`. The fetched content had no Extrapolation section.
- Version: Blender 3.6 · Fetched: yes

**A9. Graph Editor: Introduction (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/editors/graph_editor/introduction.html · animation-motion
- Curves plot value (Y) against time (X). Playhead, 2D Cursor. **Normalize** scales curves to ±1.0, with an Auto option. Ghost curves, auto-snap, proportional editing. Sidebar has View, F-Curve and Modifiers tabs.
- Version: Blender 3.6 · Fetched: yes

**A10. F-Curves: Introduction (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/editors/graph_editor/fcurves/introduction.html · animation-motion
- Linear example: keys (frame 0, value 0) and (frame 25, value 10) give 2 at frame 5. Control points cannot go back in time, and an F-Curve cannot be closed.
- Version: Blender 3.6 · Fetched: yes

Books (not fetched):
- Frank Thomas & Ollie Johnston, *The Illusion of Life: Disney Animation*, 1981, Abbeville Press. Wikipedia (A6) cites the Hyperion 1997 edition.
- Richard Williams, *The Animator's Survival Kit*, 2001, Faber & Faber. The standard text on spacing charts and arcs; not fetched.
- Robert Penner, *Robert Penner's Programming Macromedia Flash MX*, 2002, McGraw-Hill/Osborne. The title and 2002 date are confirmed in the A2 PDF's running header; the publisher is from memory.

---

## 4. cinematic-lighting-vfx (12 fetched sources)

**L1. Cycles Volumes render settings (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/volumes.html · cinematic-lighting-vfx
- **Step Rate Render** and **Step Rate Viewport** are global multipliers on the automatic step size, which Cycles estimates from voxel size. Higher values are faster but lose detail. **Max Steps** caps the steps per volume. The page states no defaults.
- Version: Blender 3.6 · Fetched: yes

**L2. Principled Volume (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/shader_nodes/shader/volume_principled.html · cinematic-lighting-vfx
- Inputs: Color, Color Attribute ("color" grid), Density, Density Attribute ("density"), Anisotropy, Absorption Color, Emission Strength, Emission Color, Blackbody Intensity (1 = physically accurate), Blackbody Tint, Temperature (K), Temperature Attribute ("temperature").
- Version: Blender 3.6 · Fetched: yes

**L3. Light Paths (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/light_paths.html · cinematic-lighting-vfx
- Max Bounces: Total (0 = direct only), Diffuse, Glossy, Transmission, **Volume**, Transparent. Clamping: Direct/Indirect Light (0.0 disables). Caustics: Filter Glossy ("1.0 is a good starting value"), Reflective, Refractive.
- Fast GI: Replace or Add, with AO Factor, AO Distance, and Viewport/Render Bounces.
- Version: Blender 3.6 · Fetched: yes

**L4. Light Objects (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/lights/light_object.html · cinematic-lighting-vfx
- Point and Spot: Power (W) and Radius (larger is softer). Spot Size 1–180°, Blend 0–1 ("0.0 results in very sharp spotlight edges").
- Area: Shape Rectangle, Square, Disk or Ellipse, with Size X/Y. Sun: Strength in W/m² (clear sky 1000, overcast 200 in the table) and Angle.
- Version: Blender 3.6 · Fetched: yes

**L5. Cycles Light Settings (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/light_settings.html · cinematic-lighting-vfx
- Max Bounces (per light), Cast Shadow, Multiple Importance Sample ("By default lights use only direct light sampling"), Shadow Caustics.
- **Spread** (Area ‣ Beam Shape): narrower is like a gridded softbox. Portal is for interiors only. No defaults are stated.
- Version: Blender 3.6 (4.2+: `light.cycles.cast_shadow` becomes `light.use_shadow`) · Fetched: yes

**L6. World (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/lights/world.html · cinematic-lighting-vfx
- Surface uses a Background node (Color, Strength). For HDRI use an **Environment Texture** (Equirectangular or Mirror Ball), not an Image Texture.
- With a World Volume active, the world surface shader and sun lights have no effect. For fog, a volume object around the scene is preferred.
- Version: Blender 3.6 · Fetched: yes

**L7. Cycles World Settings (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/world_settings.html · cinematic-lighting-vfx
- Mist: Start, Depth, Falloff (Quadratic, Linear or Inverse Quadratic).
- Surface: Sampling (Auto/Manual/None, where None disables MIS), Map Resolution, Max Bounces, Shadow Caustics.
- Volume: Sampling Method (Distance, Equiangular or Multiple Importance), Interpolation (Linear or Cubic), Homogeneous, Step Size. Ray Visibility tricks use Is Camera Ray.
- Version: Blender 3.6 · Fetched: yes

**L8. Fluid Domain Settings: Mantaflow (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/settings.html · cinematic-lighting-vfx
- Domain Type (Gas or Liquid, not changeable dynamically), Resolution Divisions, Time Scale, CFL Number, Use Adaptive Time Steps, Timesteps Max/Min, Gravity, Empty Space, Delete in Obstacle, Border Collisions.
- Smoke: Buoyancy Density (>0 rises) and Buoyancy Heat, Vorticity, Dissolve (Time, Slow).
- Version: Blender 3.6 · Fetched: yes

**L9. Fluid Domain Cache (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/physics/fluid/type/domain/cache.html · cinematic-lighting-vfx
- Type: Replay (needs "Play Every Frame"), Modular or All (Bake All cannot be paused). Start/End, Offset, Use Resumable Cache.
- Volume format: Uni Cache or **OpenVDB** (one .vdb per frame), with Compression None/Zip/Blosc and Precision Full/Half/Mini.
- Modifiers on colliders use render settings when baking. Fluids use their own cache, not General Baking.
- Version: Blender 3.6 · Fetched: yes

**L10. The Real-Time Volumetric Cloudscapes of Horizon Zero Dawn (Guerrilla Games / SIGGRAPH 2015 Advances)** · https://www.guerrilla-games.com/read/the-real-time-volumetric-cloudscapes-of-horizon-zero-dawn · https://advances.realtimerendering.com/s2015/index.html · https://advances.realtimerendering.com/s2015/The%20Real-time%20Volumetric%20Cloudscapes%20of%20Horizon%20-%20Zero%20Dawn%20-%20ARTR.pdf · cinematic-lighting-vfx
- Andrew Schneider (Guerrilla) spoke in Advances in Real-Time Rendering in Games, SIGGRAPH 2015, LA, 10 Aug 2015. The Guerrilla page targets a 2 ms GPU budget.
- The deck (text extracted locally) covers ray marching with Perlin and Worley noise (fBm) plus height gradients per cloud type (stratus, stratocumulus, cumulus). Lighting uses **Beer's law** and the **Henyey-Greenstein** phase function (anisotropic forward scatter), plus a "powder" (powdered-sugar) dark-edge effect. Budget: "64-128 potential march samples, 6 light samples per march in a cone". These map onto Principled Volume density textures plus Anisotropy.
- Version: n/a (real-time technique, used here as an art reference) · Fetched: yes (all three)

**L11. Color Management (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/color_management.html · cinematic-lighting-vfx
- View Transform: Standard, **Filmic (the default; "The default Filmic transform")**, Filmic Log, Raw, False Color. Display Device: sRGB, XYZ or None. Look is based on measured film response data.
- Exposure in stops (output = render × 2^exposure). Gamma is applied after conversion. Sequencer defaults to sRGB. Use Curves.
- Version: **Blender 3.6** · Fetched: yes

**L12. Color Management (Blender 4.5 LTS Manual)** · https://docs.blender.org/manual/en/4.5/render/color_management.html · cinematic-lighting-vfx
- View Transform: Standard, Khronos PBR Neutral, **AgX**, Filmic ("deprecated, superseded by AgX"), Filmic Log, False Color, Raw. Display: sRGB, Display P3, Rec. 1886, Rec. 2020.
- Working space is "scene_linear" (Rec. 709 primaries, D65). Also High Dynamic Range (macOS only) and White Balance (Temperature/Tint).
- AgX **Look names were not found** on the fetched page.
- Version: **Blender 4.5** · Fetched: yes (read with offsets because of the page length)

---

## 5. studio-identity-typography (11 fetched sources)

**T1. Text Properties (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/modeling/texts/properties.html · studio-identity-typography
- Font slots: Normal, Bold, Italics, Bold & Italics. Size, Shear, Object Font, Text on Curve, Underline Position/Thickness, Small Caps Scale.
- Paragraph: Horizontal Left/Center/Right/Justify/Flush, Vertical Top…Bottom; Character/Word/Line Spacing, Offset X/Y. Text Boxes overflow: Overflow, Scale to Fit, Truncate.
- **Extrude, Taper and Bevel are shared with curves** (see M3). Fast Editing shows outlines only.
- Version: Blender 3.6 · Fetched: yes

**T2. Scalable Vector Graphics (SVG) import (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/addons/import_export/curve_svg.html · studio-identity-typography
- Menu: File ‣ Import ‣ Scalable Vector Graphics (.svg). It "is limited to path geometry only" and supports import only. The add-on has no properties.
- Version: Blender 3.6 · Fetched: yes

**T3. Scalable Vector Graphics (SVG) import (Blender 4.5 LTS Manual)** · https://docs.blender.org/manual/en/4.5/addons/import_export/curve_svg.html · studio-identity-typography
- Same menu path. "This add-on is enabled by default". The limitations are unchanged: import only, path geometry only.
- Version: Blender 4.5 · Fetched: yes

**T4. Convert (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/scene_layout/object/editing/convert.html · studio-identity-typography
- Object ‣ Convert to **Mesh** works on curve, metaball, surface and **text**, and respects source resolution. Converting to Curve takes mesh or text (mesh conversion uses only edges with no faces). Converting to Grease Pencil offers Keep Original, Thickness, etc.
- Version: Blender 3.6 · Fetched: yes

**T5. skimage.measure (scikit-image 0.26.0 docs)** · https://scikit-image.org/docs/stable/api/skimage.measure.html · studio-identity-typography (silhouette extraction)
- `find_contours(image, level=None, fully_connected='low', positive_orientation='low', *, mask=None)` uses marching squares with linear interpolation. The level defaults to (max+min)/2. It returns a list of (K,2) arrays in **(row, column)** order, and contours touching the edge stay open.
- `approximate_polygon(coords, tolerance)` uses Douglas-Peucker (tolerance 0 returns the input). `subdivide_polygon(coords, degree=2, preserve_ends=False)` uses B-splines.
- Version: scikit-image 0.26.0 (the "stable" docs on the fetch date) · Fetched: yes

**T6. skimage.metrics (scikit-image 0.26.0 docs)** · https://scikit-image.org/docs/stable/api/skimage.metrics.html · studio-identity-typography, film-quality-production
- `hausdorff_distance(image0, image1, method='standard'|'modified')` measures between nonzero points of same-shape boolean arrays. `hausdorff_pair` returns the two farthest points.
- `structural_similarity(..., data_range=None, channel_axis=None, win_size=None, gaussian_weights=False)`: pass `data_range` for floats. `peak_signal_noise_ratio`.
- **No Jaccard/IoU function** exists in skimage.metrics, so compute IoU in numpy (T7).
- Version: scikit-image 0.26.0 · Fetched: yes

**T7. Jaccard index (Wikipedia)** · https://en.wikipedia.org/wiki/Jaccard_index · studio-identity-typography
- J(A,B) = |A∩B| / |A∪B|, also called intersection over union (IoU), ranging 0–1. Jaccard distance = 1 − J. Used to score predicted versus ground-truth regions in computer vision.
- (derived) numpy form: `np.logical_and(a,b).sum() / np.logical_or(a,b).sum()`.
- Version: n/a · Fetched: yes

**T8. Imaginary Forces: Thunderbolts\* Marvel Studios Logo Reveal (Motionographer)** · https://motionographer.com/quickie/imaginary-forces-thunderbolts-marvel-studios-logo-reveal/ · studio-identity-typography
- A 3D wordmark that the camera moves "in, around, and through the passageways of each letter", with comic panels projected onto it. The logo never fully resolves and dissolves to black. A sound effect is layered over Giacchino's fanfare. CD: Tosh Kodama. Duration not stated.
- Version: n/a · Fetched: yes

**T9. The many faces of Maleficent (fxguide)** · https://www.fxguide.com/fxfeatured/maleficent/ · studio-identity-typography
- MPC rebuilt the Disney castle logo: they could not use the original 3D files, so they matchmoved and matched the fireworks and swapped in a CG castle. They followed studio guidelines on "color, shape, and screen time" and hybridized lenses by dissolving between the original and new lens. The camera then pushes over the castle into the film world.
- Version: n/a · Fetched: yes

**T10. The Interview (2014), Art of the Title** · https://www.artofthetitle.com/title/the-interview/ · studio-identity-typography
- Laundry made the Point Grey production logo as a series of per-film variants ("different and unique for each film"), using animated etchings on a classroom desk. The fetched article gives no logo-specific technique or timing details.
- Version: n/a · Fetched: yes

**T11. Nathan Love: "NBC Peacock" (Motionographer, 2010)** · https://motionographer.com/2010/07/28/nathan-love-nbc-peacock/ · studio-identity-typography
- A 34-second station ID for NBC Artworks. "Entirely 3D" except a paint-stroke motion-blur pass in After Effects. Shapes were illustrated first, then rigged in 3D.
- Version: n/a · Fetched: yes

---

## 6. film-quality-production (8 fetched source documents; FFmpeg filters expanded per filter)

**Q1. FFmpeg Filters Documentation, version-pinned to 7.1** · https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/filters.texi (7.1 source of truth) · https://ffmpeg.org/ffmpeg-filters.html (HTML, git master) · film-quality-production
Each filter below was checked against the **n7.1 texi**. The HTML anchors were checked in the fetched HTML.
- **blackdetect** (`#blackdetect_002c-blackdetect_005fvulkan` in master HTML): `black_min_duration`/`d` default **2.0** s, `picture_black_ratio_th`/`pic_th` default **0.98**, `pixel_black_th`/`pix_th` default **0.10**. Metadata keys `lavfi.black_start` and `lavfi.black_end`.
- **freezedetect** (`#freezedetect`): `noise`/`n` default **−60dB (0.001)**, `duration`/`d` default **2 s**. Keys `lavfi.freezedetect.freeze_start`, `freeze_duration` and `freeze_end`.
- **silencedetect** (`#silencedetect`): `noise`/`n` default −60dB (0.001), `duration`/`d` default 2 s, `mono`/`m`. Keys `lavfi.silence_start`, `silence_duration` and `silence_end`.
- **ebur128** (`#ebur128-1`): logs M (momentary, 400 ms), S (short-term, 3 s), I and LRA at 10 Hz. `target` defaults to **−23 LUFS** "as specified by EBU R128". `peak=true` enables true-peak (TPK, needs libswresample). `metadata=1` adds `lavfi.r128.*` keys. `meter` 9 or 18. `dualmono`, with `panlaw` default −3.01 dB.
- **signalstats** (`#signalstats-1`): YMIN/YLOW/YAVG/YHIGH/YMAX (0–255), U/V equivalents, SATMIN…SATMAX (0–~181.02), HUEMED/HUEAVG, YDIF. `stat=tout+vrep+brng` and `out=brng` for out-of-broadcast-range pixels. Example key `lavfi.signalstats.YMAX`.
- **ssim** (`#ssim`): two inputs with the same resolution, pixel format and frame count. `stats_file`/`f` logs per-frame Y, U, V, All and dB.
- **psnr** (`#psnr-1`): PSNR = 10·log10(MAX²/MSE). `stats_file`/`f`, `stats_version` default 1, `stats_add_max` default 0.
- **scdet** (`#scdet-1`): `threshold`/`t` default **10** (range 0–100, good values **8–14**), `sc_pass`/`s` default 0. Keys `lavfi.scd.mafd`, `lavfi.scd.score` and `lavfi.scd.time`.
- **select scene** (`#select_002c-aselect`): `scene` ranges 0–1. "Comparing scene against a value between 0.3 and 0.5 is generally a sane choice". Example `select='gt(scene\,0.4)',scale=160:120,tile`.
- **tile** (`#tile-1`): `layout` default **6x5**, `nb_frames` 0, `margin` 0, `padding` 0, `color` black, `overlap`, `init_padding`. Use it for contact sheets.
- **drawtext** (`#drawtext-1`): needs `--enable-libfreetype` and `--enable-libharfbuzz` (libfontconfig for `font` and fallback). `fontsize` default 16, `box` default 0, `boxcolor` default white, `boxborderw`. Options also include `fontfile`, `text`, `textfile`, `x`, `y` and `fontcolor`, and expansion supports `pts` and `n`/`frame_num` (useful for frame-number burn-ins).
- **metadata** (`#metadata_002c-ametadata`), the **ffprobe substitute**: `mode=print` prints all frame metadata (or one `key`), and `file=` writes to a file ("-" = stdout). (derived) Example: `ffmpeg -i in.mov -vf "signalstats,metadata=mode=print:file=stats.txt" -f null -`.
- Version: FFmpeg **7.1** (texi at tag n7.1). The HTML is master and newer · Fetched: yes (both, via curl)

**Q2. ffprobe Documentation** · https://ffmpeg.org/ffprobe.html · https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/ffprobe.texi · film-quality-production
- `-show_entries section=entries:...`, `-output_format`/`-of`/`-print_format` writers (default, compact/csv, flat, ini, json, xml), `-select_streams`, `-show_frames`, `-show_streams`, `-show_format`, `-count_frames`, `-count_packets`.
- **Not installed in this pipeline**: use the Q1 `metadata=mode=print` approach or `ffmpeg -i` stderr parsing instead.
- Version: FFmpeg 7.1 texi plus master HTML · Fetched: yes (via curl)

**Q3. EBU R 128: Loudness normalisation and permitted maximum level of audio signals** · https://tech.ebu.ch/publications/r128 · https://tech.ebu.ch/files/live/sites/tech/files/shared/r/r128.pdf · film-quality-production
- Target Level **−23.0 LUFS**, with tolerance ±0.5 LU since v3. "Where attaining the Target Level is not achievable practically (for example, live programmes), a tolerance of ±1.0 LU is permitted."
- Max True Peak **−1 dBTP** during production, measured with a meter compliant with ITU-R BS.1770 (gated, Eq. 7) and EBU Tech 3341. Loudness Range is per Tech 3342.
- Current version is **v5.0, November 2023**. (The minus signs are separate glyphs in the PDF and were lost in text extraction; ffmpeg's docs in Q1 corroborate −23 LUFS.)
- Version: R 128 (2023) · Fetched: yes (page plus PDF, with text extracted locally)

**Q4. Command Line Arguments (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/advanced/command_line/arguments.html · film-quality-production
- `-b`, `-a`, `-f <frame>` (lists and `..` ranges), `-s`/`-e`, `-j`, `-o <path>` (`#` gives zero padding, and `####` is appended if there is no `#`), `-F` (PNG, JPEG, OPEN_EXR…), `-x`, `-E` (`-E help`), `-t <threads>` (0 = all), `-P`, `--python-expr`, `--python-exit-code`, `-y`/`-Y`, `--factory-startup`. After `--`, arguments go to `sys.argv`.
- "Arguments are executed in the order they are given": the blend file first, then `-o`, then `-f` or `-a`.
- `--cycles-device`: **UNVERIFIED** (not on this page or on the GPU page Q8).
- Version: Blender 3.6 · Fetched: yes

**Q5. Cycles Sampling (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/sampling.html · film-quality-production
- Adaptive sampling: Noise Threshold (typical 0.1–0.001; 0 = auto), Min Samples (0 = automatic), Time Limit.
- Denoiser: **OpenImageDenoise (CPU)** or OptiX. Input Passes None/Albedo/Albedo + Normal ("Albedo is recommended at minimum"). Prefilter None/Fast/Accurate (OIDN only).
- **Path Guiding is CPU only**: Training Samples (128–256 is usually enough), Surface/Volume toggles. Light Tree, Light Threshold, Seed / Use Animated Seed, Min Light Bounces.
- Version: Blender 3.6 · Fetched: yes

**Q6. Cycles Performance (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/performance.html · film-quality-production
- Threads Mode: Auto-Detect or Fixed. Use Tiling plus Tile Size (no default stated). **Persistent Data**, which is faster for animations at a memory cost. Use Spatial Splits, Use Compact BVH, Use Curves BVH. Presets: Default, Faster Render, Lower Memory.
- Version: Blender 3.6 · Fetched: yes

**Q7. Intel Open Image Denoise (official site)** · https://www.openimagedenoise.org/ · film-quality-production
- A deep-learning Monte Carlo denoiser under Apache 2.0. Runs on x86-64 CPUs with SSE4.1 and on **ARM64/Apple silicon** CPUs. Optional albedo and normal auxiliary buffers. `cleanAux` (since 1.4); prefiltering is recommended for final frames. The latest version listed is v2.5.1.
- Which OIDN version ships inside Blender 3.6 vs 4.5 is **UNVERIFIED**.
- Version: OIDN site as of fetch · Fetched: yes

**Q8. GPU Rendering (Blender 3.6 Manual)** · https://docs.blender.org/manual/en/3.6/render/cycles/gpu_rendering.html · film-quality-production
- GPU rendering is opt-in in *both* Preferences ‣ System ‣ Cycles Render Devices (CUDA, OptiX, HIP, oneAPI, Metal) and Properties ‣ Render ‣ Device. With no GPU configured, scenes render on CPU (implied, not stated). No CLI device flag is documented here.
- Version: Blender 3.6 · Fetched: yes

---

## 7. Blender 3.6 → 4.x API compatibility (official release notes)

Sources (all fetched):
- R1: 4.0 Python API: https://developer.blender.org/docs/release_notes/4.0/python_api/
- R2: 4.0 Shading: https://developer.blender.org/docs/release_notes/4.0/shading/
- R3: 4.0 Cycles: https://developer.blender.org/docs/release_notes/4.0/cycles/
- R4: 4.0 Color Management: https://developer.blender.org/docs/release_notes/4.0/color_management/
- R5: 4.0 Animation & Rigging: https://developer.blender.org/docs/release_notes/4.0/animation_rigging/
- R6: 4.1 Python API: https://developer.blender.org/docs/release_notes/4.1/python_api/
- R7: 4.1 Modeling: https://developer.blender.org/docs/release_notes/4.1/modeling/
- R8: 4.2 EEVEE: https://developer.blender.org/docs/release_notes/4.2/eevee/
- R9: 4.2 Python API: https://developer.blender.org/docs/release_notes/4.2/python_api/
- R10: 4.4 Python API: https://developer.blender.org/docs/release_notes/4.4/python_api/
- R11: 4.5 Python API: https://developer.blender.org/docs/release_notes/4.5/python_api/
- R12: 4.5 Principled BSDF manual: https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/principled.html

**4.0: Principled BSDF socket renames (R1, R2; R12 confirms the 4.5 names)**
- `Subsurface` → `Subsurface Weight`. `Subsurface Color` is **removed** (use `Base Color`).
- `Specular` → `Specular IOR Level`. `Specular Tint` changes from **float to colour**; on metals it is an F82-style edge tint (R2: "based on the F82 tint model").
- `Transmission` → `Transmission Weight`, `Sheen` → `Sheen Weight`, `Emission` → `Emission Color`, `Coat` → `Coat Weight`.
- R1 lists the coat rename as "Coat → Coat Weight", but **3.6's socket is `Clearcoat`** (M10). (derived from M10 vs R12) 3.6 `Clearcoat` / `Clearcoat Roughness` / `Clearcoat Normal` become 4.x Coat Weight / Roughness / Normal. 3.6 `Transmission Roughness` has no 4.5 counterpart.
- Look changes: layering is more energy-conserving, so materials "can render slightly darker or lighter". Sheen uses a new microfiber model. Multiple-scattering GGX is now the default (R2, R3).
- Script fix (derived): look sockets up by name with a fallback, for example `inp.get("Specular IOR Level") or inp.get("Specular")`.

**4.0: Filmic → AgX (R4)**
- "The AgX view transform has been added, and replaces Filmic as the default in new files." Filmic remains selectable but is deprecated in 4.5 (L12). Pin `scene.view_settings.view_transform` explicitly in both versions so renders match.

**4.0: other bpy breaks for 3.6 scripts (R1)**
- The `bpy.ops` context-override dict argument is removed; use `context.temp_override(...)`.
- `BVHTree.FromObject` and `bmesh_from_object` now need an **evaluated** depsgraph (affects M9).
- `MeshEdge.bevel_weight` and `MeshEdge.crease` are removed. Use the attributes `bevel_weight_edge`/`bevel_weight_vert` and `crease_edge`/`crease_vert`.
- `Mesh.calc_normals` and Face Maps are removed. Node group `tree.inputs`/`tree.outputs` become `tree.interface`.
- OBJ/PLY `import_scene`/`export_scene` operators are removed (use `bpy.ops.wm.*`). `bpy.app.version_char` is removed. `blf.size()` loses its `dpi` argument.
- Bone layers and groups become Bone Collections (R5). Graph Editor Blend to Neighbor / Breakdown / Ease slider ranges change from 0…1 to −1…1 (R5).

**4.1: mesh Auto Smooth removed (R6, R7)**
- `Mesh.use_auto_smooth` and `auto_smooth_angle` are removed; Auto Smooth "has been replaced by a modifier node group asset". `create_normals_split`, `calc_normals_split` and `free_normals_split` are removed; use `Mesh.corner_normals`. `MeshLoop.normal` is read-only; set custom normals with `normals_split_custom_set(...)`.
- The base mesh state equals old "Auto Smooth on at 180°". "Custom normals are used if available."
- New operators: "Set Sharpness by Angle" (edit mode) and "Shade Smooth by Angle".
- Impact: 3.6 scripts that enable Auto Smooth for Bevel Harden Normals or Weighted Normal (M1, M4) will raise AttributeError on 4.1+.
- The exact asset name ("Smooth by Angle") and whether Harden Normals still needs anything in 4.1+ are **UNVERIFIED**.
- Also changed: light probe types `CUBEMAP`/`PLANAR`/`GRID` become `SPHERE`/`PLANE`/`VOLUME`. `displacement_method` moves from Cycles material settings to `bpy.types.Material`.

**4.2: EEVEE rewrite (EEVEE Next) plus Cycles-relevant moves (R8, R9)**
- "The EEVEE render engine was rewritten" (R8). "EEVEE identifier has been changed to `BLENDER_EEVEE_NEXT`" (R9). Not used by this pipeline, but scripts that hard-code `'BLENDER_EEVEE'` break.
- **Affects Cycles CPU scripts:** motion blur settings were "moved to `bpy.types.RenderSettings`". `scene.cycles.motion_blur_position` → `scene.render.motion_blur_position`, and EEVEE's shutter → `scene.render.motion_blur_shutter`. R9's text for `eevee.use_motion_blur` reads "`scene.render.user_motion_blur`", apparently a typo for `use_motion_blur`; the exact name is **UNVERIFIED**.
- `light.cycles.cast_shadow` → `light.use_shadow`. `Material.blend_method` → `Material.surface_render_method`. Statically typed IDProperties no longer change type from Python.

**4.4: slotted Actions (R10)**
- `action.fcurves`, `action.groups` and `action.id_root` are deprecated "legacy API". They operate on the first slot only, and "This legacy API will be removed in Blender 5.0".
- The new path is `action.layers[0].strips[0].channelbag(action.slots[0]).fcurves`.
- Assigning `animation_data.action` may not auto-assign a slot, so set `animation_data.action_slot = action.slots[0]`. `keyframe_insert` "still works in 4.4" unchanged.

**4.5 (R11)**
- Bump/displacement node default distance changed (importers may need to set it back to 1.0). `scene.render.frame_path()` can now fail when Path Templates contain errors. `gpu.types.GPUShader` constructor is deprecated (removal in 5.0).

**Inconclusive:** 4.2 Extensions notes (https://developer.blender.org/docs/release_notes/4.2/extensions/, fetched) do not list which add-ons stayed core. However, the 4.5 manual (T3) confirms SVG import is "enabled by default".

---

## 8. Master reference academy (WB_01, 22 Nov 2026)

Full detail, page hashes and verbatim quotes: `KNOWLEDGE_BASE/MASTER_IDENT_REFERENCES/WB_01_warner_bros_studio_logo/1_source_metadata/SOURCES.md`.

| Source | URL | Fetched | Used for |
|---|---|---|---|
| Devastudios, "Warner Bros. Studio Logo 2023" | https://devastudios.com/work/logo/warner-bros-studio-logo-2023/ | yes (22 Nov 2026) | DOCUMENTED statements about the 2023 ident (forced perspective, gold "with just a touch of roughness", ACES) |
| Devastudios, "Warner Bros. Logo: Making Of" | https://devastudios.com/work/logo/warner-bros-logo-making-of/ | yes (22 Nov 2026) | DOCUMENTED process: bevel studies, turntables, blended reflection maps, Terragen skies, lighting tests |
| Devastudios, "Warner Bros. Studio Logo" (2020) | https://devastudios.com/work/logo/warner-bros-studio-logo/ | yes (22 Nov 2026) | DOCUMENTED: "the lot transforms into a reflection in the side of the famous shield emblem" |
| Vimeo oEmbed for videos 896663143, 511339870 (+ 5 making-of loops) | https://vimeo.com/api/oembed.json?url=… | yes (metadata only) | titles, durations, upload dates. **Video files not downloaded** (bot check not bypassed); the 2023 film was studied from the Director's screen recording |
| REA-Video 0.1.0 | https://github.com/JuneYaooo/rea-video | yes (plugin install, 22 Nov 2026) | video decomposition (offline, no VLM) |
| PyAV 17.1.0 | https://pypi.org/project/av/ | yes (pip install) | decoding in the REA-Video venv; the ffprobe shim |

## 9. Seedance / BytePlus ModelArk (hybrid pipeline, 22 Nov 2026)
| Source | Used for | Fetch status |
|---|---|---|
| https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md | model IDs (2.5, 2.5 flash), sizes, reference limits, edit/extend rules, first/last frame, audio, retention | fetched 22 Nov 2026 by a web-fetch agent; ~60 k chars (edit/extend examples) seen only as a summary |
| https://docs.byteplus.com/en/docs/ModelArk/2607688, .../1520757, https://docs.byteplus.com/docs/modelark/model-pricing | API reference, pricing | body NOT extractable (navigation only) |
| https://www.cometapi.com/seedance-2-5-api-pricing/, https://seedance2.so/de/blog/seedance-2-5-pricing | USD 10.70 / 6.40 per 1M tokens | third-party: UNVERIFIED |
| `~/mcp-servers/byteplus-seedance-mcp` (local, commit da39a7b) | what our connection accepts (capabilities.py, README) | read in place |
| `seedance_list_tasks` (this account) | model activation, 24 fps output, token formula | MEASURED 22 Nov 2026 |

## Summary of UNVERIFIED items

| Item | Reason |
|---|---|
| ASC *American Cinematographer Manual* panning-speed table values | Not accessible. lantern.mediahist.org (1963 AC Q&A) was blocked by a bot wall, and the theasc.com podcast URL returned 404 |
| Ohio State "Introduction to Film", Cinematography II | HTTP 403 |
| blender.org/download/lts/3-6/ | HTTP 403 (the version was confirmed via the download.blender.org listing instead) |
| `--cycles-device` CLI flag | Not documented on the fetched CLI or GPU pages |
| AgX Look names (e.g. "Punchy") | Not found on the fetched 4.5 manual or 4.0 notes |
| 4.1 "Smooth by Angle" asset name; Harden Normals behaviour in 4.1+ | Release notes say only "modifier node group asset" |
| `scene.render.use_motion_blur` exact name (4.2 notes typo) | Release-notes text reads `user_motion_blur` |
| Blender UI defaults (focal length, shutter, step rate, samples, etc.) | Not stated on the fetched manual pages; deliberately omitted |
| Gold n/k values at specific wavelengths | refractiveindex.info renders values via script; none were visible |
| OIDN version bundled with Blender 3.6 / 4.5 | Not checked |
| Daniel Holden as author of Spring-It-On | Not named in page text (inferred from the site's GitHub link) |

---

## Netflix ident research for MICAF STUDIOS ident 01 (added 30 Nov 2026)

Full annotated list with labels: `productions/micaf_ident01/research/NETFLIX_IDENT_RESEARCH.md` §9.

| Source | URL | Fetched |
|---|---|---|
| Netflix blog, 1 Feb 2019: new ident animation | https://about.netflix.com/en/news/your-new-netflix-ident-animation-cue-netflix-sound | yes (301 from media.netflix.com) |
| Imaginary Forces, "Netflix Originals" (credits, theatrical-first) | https://imaginaryforces.com/project/netflix-originals | yes |
| Imaginary Forces, "Netflix" | https://imaginaryforces.com/project/netflix | yes |
| CNBC, 1 Feb 2019 | https://www.cnbc.com/2019/02/01/heres-netflixs-new-intro-that-the-company-worked-on-for-two-years.html | yes |
| It's Nice That, 4 Feb 2019 | https://www.itsnicethat.com/news/netflix-originals-new-ident-graphic-design-040219 | yes |
| Audiovisual Identity Database, Netflix | https://www.avid.wiki/Netflix_(streaming_service) | yes (6th/7th logo sections read only as a summary: SECONDARY) |
| Creative Bloq, 4 Feb 2019 | https://www.creativebloq.com/news/netflix-channels-the-magic-of-the-cinema-in-new-ident | header only |
| Creative Review, "Netflix updates its ident" | https://www.creativereview.co.uk/netflix-updates-its-ident/ | UNVERIFIED (HTTP 403) |
| Variety, 2019 | https://variety.com/2019/digital/news/netflix-new-logo-animation-exploding-colors-1203125961/ | UNVERIFIED (redirect to another host, not followed) |
| Vimeo 315781345 (IF reel) | https://vimeo.com/315781345 | UNVERIFIED (bot check) |
| Hans Zimmer theatrical version (Engadget, MPA) | https://www.engadget.com/netflix-hans-zimmer-extended-ta-dum-intro-animation-123546424.html | search result only |
| "Ta-dum" origin (20K podcast report, MusicRadar) | https://www.20k.org/episodes/netflix | search result only |
| Antfood, Netflix sonic brand | https://www.antfood.com/work/netflix | search result only |

## MICAF ident 01, Direction D "The Wheel of Life" (added 4 Dec 2026)
Found by web search on 4 Dec 2026. The pages were **not fetched**: the facts below come from the search results'
summaries and must be read on the page before they are quoted outside the studio.
- **Z1. Zoetrope (Wikipedia)** · https://en.wikipedia.org/wiki/Zoetrope · history of the device
  - W. G. Horner published his cylindrical "Dædaleum" in January 1834.
  - W. E. Lincoln applied for a US patent on his Zoëtrope on 27 Jul 1866 (assignor to Milton Bradley); granted 23 Apr
    1867.
  - The name: Greek *zoe* "life" + *tropos* "turning", "as a translation of 'wheel of life'".
  - Conflict: the Oxford Museum of the History of Science page (https://www.mhs.ox.ac.uk/exhibits/fancy-names-and-fun-toys/zoetrope/)
    gives 1833 and "1887"; the 1834 / 1867 dates are the better supported. Fetched: no.
- **Z2. Toy Story 3D Zoetrope (Academy Museum)** · https://www.academymuseum.org/en/content/article/toy-story-3d-zoetrope
  - Pixar mounted 214 Toy Story maquettes on a turntable, lit by a strobe; inspired by the Ghibli Museum's Totoro
    zoetrope (Mitaka). Precedent for the device only; nothing of it is used. Fetched: no.
- **Z3. John Edmark's strobe-lit 3D-printed sculptures** · https://www.dezeen.com/2018/01/02/patterns-spinning-3d-printed-sculptures/
  - Spinning sculptures that appear to animate under a strobe. Precedent for the device only. Fetched: no.
- **Z4. Broadcast flash limits (Ofcom guidance on photosensitive epilepsy; the Harding/PSE test)** · UNVERIFIED: cited
  from general knowledge, not searched or fetched. Check before any broadcast delivery.

## MICAF ident 01, Direction E "First Light" (added 4 Dec 2026)
Found by web search on 4 Dec 2026 (standard mode). The pages were **not fetched**: the facts below come from the
search results' summaries and must be read on the page before they are quoted outside the studio.
- **F1. Noor III (Noor Ouarzazate III), Morocco** · https://solarpaces.nrel.gov/project/noor-iii (NREL SolarPACES),
  https://acwapower.com/en/what-we-do/projects/nooro-iii-noor-ouarzazate-iii/ (ACWA Power),
  https://group.sener/wp-content/uploads/2022/05/nooroIII-thermosolar-plant.pdf (SENER)
  - A molten-salt solar tower: about 7,400 heliostats around one receiver tower, about 250 m tall (NREL lists 247 m).
    Used as inspiration for the setting only. Fetched: no.
- **F2. PS10, Sanlúcar la Mayor near Seville** · https://solarpaces.nrel.gov/project/planta-solar-10-ps10,
  https://visibleearth.nasa.gov/images/40204/solar-towers-near-seville-spain
  - 624 heliostats, a 115 m tower; the reflected beams become visible in dust and humid air (the well-known photographs).
    Precedent for the look of visible beams converging on a tower. Fetched: no.
- **F3. Atlas Studios (Atlas Corporation Studios), Ouarzazate** · https://en.wikipedia.org/wiki/Atlas_Corporation_Studios
  - Founded 1983 near Ouarzazate. "The largest film studio in the world" is a popular claim in travel writing, not a
    verified fact: do not repeat it. The link between the studio and Noor's desert is INFERRED (same region). Fetched: no.
- **F4. The Benben and the obelisk** · https://en.wikipedia.org/wiki/Benben,
  https://www.worldhistory.org/Egyptian_Obelisk/
  - The Benben stone at Heliopolis: the mound where the sun first rose in the creation myth, the prototype of the
    obelisk's pyramidion; pyramidions were sometimes capped with gold or electrum to catch the first light. Fetched: no.
- **F5. "Heliostat logo ident"** · search "heliostat mirrors logo reveal ident animation" found no ident built on a
  heliostat field (absence in one search, not proof that none exists).
- **F6. Incandescence colour** · MEASURED in the studio, not a web source: black-body sRGB hue by the CIE 1931 2°
  observer (Wyman, Sloan and Shirley 2013 analytic fit) in `storyboard/scripts/sb_e_sheets.py`; the brand ramp's ends
  were measured on the received logo.
