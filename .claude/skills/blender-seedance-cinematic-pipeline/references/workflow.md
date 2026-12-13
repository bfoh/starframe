# Hybrid workflow in detail

## 1. Assets first (Phase 3)
List every asset of the shot and class it:

| Class | Meaning | Examples | Who may change it |
|---|---|---|---|
| identity-critical | must stay mathematically exact | letterform fronts, emblem geometry, approved proportions and colours, the lock-up framing | nobody but the Director (proportion changes need approval) |
| creative | controlled aesthetic variation | letter sides and bevels, materials, light colour, camera feel | Blender look-dev; Seedance only as "enhance", never as "replace" |
| environmental | may be generated or enhanced freely | sky, atmosphere, floor texture, distant architecture, dust, haze | Seedance (B1/B2/B3) and EffectCraft |

- Record owner, source and usage for each class (`templates/rights_template.json`).
- Client files are referenced by path and sha256, never copied into skills.

## 2. Scene and proof (Phase 4)
- Build with the existing skills.
- Render cheap proofs: blocking 320x180, then motion. Kit renders go straight to the generation size.
- Measure: camera_qc, light_qc, silhouette_compare on the lock-up.
- Make **three keyframes** (opening, hero, ending) as look-dev stills at the kit size.
- The Director approves keyframes and blocking before a kit is made "for real". A DRAFT kit may be built to test the
  tooling and must say so.

## 3. Reference kit (Phase 5)
`build_kit.py`. See `reference_kit_spec.md`. Every pass must come from one camera, one frame range and one size.

## 4. Seedance task (Phase 6)
`seedance_task.py` turns a shot spec plus the kit into three validated argument sets.

| Mode | Input shape (one per task) | Motion control | Exact start/end | Hosting needed | When |
|---|---|---|---|---|---|
| B1 edit | `video_references=[guide]` + `image_references=[hero]`, `omni_reference_task_type=edit`, `duration=-1`, `ratio=adaptive` | strongest: the model edits our footage | approximately (it is our footage) | yes | preferred, once hosting is decided |
| B2 reference-to-video | `video_references=[guide]` + `image_references=[hero]`, explicit duration | follows @Video 1 (how closely is measured, not promised) | no | yes | when an edit is too timid |
| B3 first/last frame | `first_frame=opening`, `last_frame=ending` (images are still sent to BytePlus) | words only | yes, exactly | no | the only mode available without hosting; its in-between camera is the model's own, so expect HQ-CAMERA to fail and the plate not to register with the Blender letters (INFERRED; it makes B3 a Test B, a poor Test C plate) |

Prompt structure, which the script writes:
1. The purpose.
2. Which reference does what (@Video 1 camera, @Image 1 look).
3. What must stay exactly.
4. What may be enhanced.
5. Lighting and atmosphere.
6. Motion.
7. Duration, start and end.
8. "Do not" list.

The edit prompt must name an edit verb (replace / add / remove), or BytePlus rejects the task type.

Approval needs the Director's own words naming:
- the mode;
- the USD cap;
- for B1/B2, where the guide video may be hosted.

Record them with `tools/authorize_paid.py`, then make **one** call.

## 5. After generation (Phases 7–8)
1. Download at once: `seedance_download_video` into `productions/X/seedance/out/`.
2. Run `hybrid_qc.py` against the Blender beauty with the identity masks, with `--sbs` for the side-by-side.
3. Composite: `composite_identity.py`.
   - `--layer identity` restores only the fronts.
   - `--layer letters --match-creative` restores whole letters, gain-matching only their sides.
4. Finish in EffectCraft (grade, restrained glow, grain), keeping the .ecproj editable.
5. Do the normal-speed review pack and run zero-context critics.
6. Hand to the Director, who decides.

## 6. Continuity between shots
- `return_last_frame=true` gives each generated shot's last frame.
- The next shot's Blender kit should start on the same camera pose. Its `01_opening.png` is then compared with that
  last frame (HQ-IDENTITY on the overlap) before any B3 chaining.
