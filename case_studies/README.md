# Case studies: STARBOY and HOME MADE

Six evidence-based case studies written on 20 Nov 2026 from `audit/STARBOY_AUDIT.md` and `audit/HOMEMADE_AUDIT.md`.

- Every cited code line and evidence image was re-opened, and some claims were re-measured read-only with STARFRAME tools (`video_motion.py`, plus small numpy passes on the delivered MP4s and one asset file).
- Nothing in either client project was written, moved or rendered, and no client frames were copied into STARFRAME.
- Evidence images are referenced in place under `audit/evidence/`.
- A separate spot-check of both audits' citations is in [`../audit/CITATION_CHECK.md`](../audit/CITATION_CHECK.md).

**Every case study has the same seven sections:**
1. Summary.
2. Observed evidence (the Director's own words kept apart from auditor observations).
3. Creative criticism (attributed).
4. Likely causes, each **VERIFIED** (proved by a measurement or code/data reading, cited) or **SUSPECTED** (untested).
5. Proposed tests (cheap, low-res, with pass conditions).
6. What would count as fixed (measurable checks, plus what only the Director can judge at normal speed).
7. A reusable lesson.

## Index

| Case | One-line finding | First test to run |
|---|---|---|
| [STARBOY: three-symbol water crossing (B09 skim, B10 strike, B11 glide)](starboy-water-crossing.md) | The contacts happen in order, but the sea measures orange-tan (hue 36–40°). Code shows a near-black mirror sea **and** a tan haze emission (0.50, 0.38, 0.26) over it; the audit named only the first. Spray is clear glass beads with no blur; the wakes are flat diffuse paint. | **T1:** render frame 546 at 320×180 with the haze off and/or sky reflections off, and measure the sea hue and saturation to find which makes the sea tan. |
| [STARBOY: sky ascension (B12, B12→B13 join, B13)](starboy-sky-ascension.md) | The cloud is ten translucent planes with no volume, so nothing passes the lens. The join is a cut, then the luma falls from 222 to 51 with five consecutive frames dropping more than 15 levels (max 25.3). The night gold reads brown (symbol luma ≈49–60). | **T1:** a parallax measurement on the existing frames 640–690 (gold-masked centroids against background phase correlation; no render). Then **T4**, the luma ramp of any new cut: at least 12 frames, with no step above 15. |
| [STARBOY: Sankofa neck transformation (B03)](starboy-sankofa-neck.md) | The **approved** act's neck turn is a planar blend in which the head angle sweeps from −90° to +120° and so must pass "straight up" (λ ≈ 0.35). That is the stalk, with 12.3 px headroom, seen at 116–128. The neck is a constant-thickness flat extrusion that bends only in the picture plane. | **T1** (only if the Director reopens the act): evaluate `r02_plan.plan(F)` for 100–150 without Blender, and export head angle and headroom to `motion_qc.py`. Baseline 10.0° a frame and 12.3 px. |
| [STARBOY: rotating ring reverse surface (B16)](starboy-ring-reverse-surface.md) | The rear is an 8 %-deep code-built provisional reverse with a 0.44 px braid and 2–2.7 px cells. **The audit's "dark field material" explanation for the brown cells is contradicted:** the rear vertices have field = 0 (polished gold) and the `rear` material is never assigned. Reflection of the dark night is the new suspect. | **T1:** render frame 870 at 320×180 as is, with a grey world for glossy rays, and with a rear key light. Run `light_qc.py --gold` on a cell mask to see which variant lifts the cells. |
| [HOME MADE: letter assembly (3D depth, the Director's requests)](homemade-letter-assembly.md) | The default "rise" arrival moves each letter almost only toward a front-on camera: about a 2 % size change, about 3 px of side wall, under an opacity and colour fade. Hence "are the letters still 3D?" The "swing" option, rendered for the Director at 16:17–16:22, shows thick gold side walls and reads by about 24.0 s in the client's contact sheet, but its last letter (settled ≈24.87 s) is still turning when ENTERTAINMENT ignites (24.35 s). The Director's choice is pending. | **T1:** a material-ID pass at 480×270 for rise, swing, a 12° yaw-in, and an off-axis landing. Measure the side+bevel share (≥ 15 % during the arrival) and when all **8** letters are legible (by 24.3 s). |
| [HOME MADE: projector-light transition (beam → white-out → strip → reel)](homemade-projector-transition.md) | The hinge is never shown as one event. The generated beam shot is measured locked off (pan 0.0 %W/s), and the join is a designed white-out: the preview peaks at 242/255 and the current `assemble.sh` holds 0.25 s of pure warm white. The strip peaks at 5.1 cells a frame, with three sub-frame ghosts about 0.85 cells apart. The reel comes from a planar SDF glyph and a mesh swap at 19.6 s. | **T2:** without Blender, per CG frame compute cells per frame from `strip2.speed` and the on-screen picture width through `cams2`. Count the frames that are both large (≥ 8 % width) and slow (< 0.5 cells a frame); the target is at least 72. |

## Cross-cutting lessons

- **Measure what the audience sees, not only what the plan says.**
  - The sea's hue, the night ramp's step size, the strip's cells per frame and the letters' side-wall share are all cheap numbers.
  - Each would have flagged its problem before a critic or the Director did.
- **Check the in-betweens.** A blend between two good poses, or between two media, puts its average on screen (the neck stalk, the white-out).
- **Code reading can overturn a plausible story.** The ring's "dark field" explanation looked right until the asset data was read.
- **Read-only discipline for tests that import client code.** Use `python3 -B` or `PYTHONDONTWRITEBYTECODE=1`, or importing will write `__pycache__` into the client tree.
- **Cut detection needs the cut list.** STARFRAME's `video_motion.py` missed every sea and ascent cut in STARBOY (frame differences 15–31 levels, below its threshold of 43), so its pan statistics there include cut frames.
