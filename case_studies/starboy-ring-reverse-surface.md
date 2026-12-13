# Case study: STARBOY, the rotating ring's reverse surface (B16 Coronation Turn, frames 829–912)

Production: STARBOY MOVIES ident "The Five Legacies", Procession r02, round 12d (20 Nov 2026).
Written 20 Nov 2026 from `audit/STARBOY_AUDIT.md` §6(d), with every cited line re-opened and the film-rear asset data inspected read-only. **One audit hypothesis is contradicted by the data (cause 5 below).** Nothing in the client project was written, moved or rendered.

**Labels.** **VERIFIED** means a measurement or a code/data reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is attributed.

**Frames** are 1-based frames of the r12d review MP4 (640×360, 24 fps).
**Paths:** `S/`, `PV2/`, `R02/`, `DIR/`, `E/` and `SCR/` as in [`starboy-water-crossing.md`](starboy-water-crossing.md). In addition, `FP/` is `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/06_FILM_PRODUCTION/`.

---

## 1. Summary

- The turn is the cleanest section of the journey (Critic G), and the rear now carries content: five mirrored reliefs, cell frames and a braid band.
- What still fails:
  - The ring goes edge-on to a thin disc (8 % deep) twice.
  - The rear reliefs sit in dark-brown recessed cells.
  - The braid is below a pixel deep.
  - The ribbon tail is a blade.
- The dark cells are **not** the dark "field" material the audit suspected. The asset data shows the rear is polished gold (field = 0). The darkness most likely comes from what the polished metal reflects (SUSPECTED).

## 2. Observed evidence

### 2.1 The Director's own words

- 15 Nov: "The rear of the emblem must be professionally modeled. Do not show unfinished geometry, exposed construction artifacts or hollow surfaces that are inconsistent with the intended sculpture." (`DIR/DIRECTOR_CORONATION_TURN_2026-11-15.md:32`)
- "Do not suddenly stop, snap back, dissolve or reverse the rotation to conceal unfinished geometry." (`:48`)
- "Document any rear-geometry or ribbon-modeling issues that prevent a convincing rotation." (`:125`)
- 15 Nov: "A complete 360-degree coronation rotation with all five symbols represented on the reverse of the emblem." (`DIR/DIRECTOR_R02_GEOMETRY_QC_ADDENDUM_2026-11-15.md:19`). The same addendum asks for "the fully sculpted 360-degree coronation turn" (`:98`).
- 19 Nov: "the rings takes ther 360 degree turn" (`DIR/DIRECTOR_R02_HOLLYWOOD_POLISH_2026-11-19.md:12`).
- No verdict on the r12d turn is on record.

### 2.2 On screen (auditor observations; I re-viewed the sheets)

| Frames | What is visible | Evidence |
|---|---|---|
| 852, 882 | Edge-on, the emblem is a thin disc with the star standing proud. | [`E/d1_B16_turn_832-902.jpg`](../audit/evidence/starboy/d1_B16_turn_832-902.jpg) |
| 862–872 | The rear: five mirrored reliefs (four on the right, the Dwennimmen spiral on the left), each in a **dark-brown** recessed cell framed by bright gold dividers, and a braided ribbon band at the upper left. The ribbon tail at the lower right is a thin blade. Together the ring and tail read as a "Q" (as Critic C5 said of r01). | same; [`E/d2_B16_rear_870.jpg`](../audit/evidence/starboy/d2_B16_rear_870.jpg) |
| 591 (film v1, 15 Nov) | Before the film rear existed, the back was one broad, plain, bright gold plate. | [`E/d0_GOLD_ACT_V_r03_views_640.jpg`](../audit/evidence/starboy/d0_GOLD_ACT_V_r03_views_640.jpg) |

### 2.3 Data inspected for this case study (read-only)

The asset is `PV2/03_ASSETS/FILM_REAR_r01.npz`, which the film loads (`S/r02_make_scene.py:47-48`). It has 342,624 ring vertices and a `field` attribute per vertex.

| Depth band (design units; back plate at z = −20) | Vertices | Mean `field` |
|---|---|---|
| −20 to −10 (rear face and carved channel) | 81,759 | **0.000** |
| 0 to 10 | 123 | 0.000 |
| 10 to 14 (front recessed field) | 86,984 | **0.948** |
| 14 to 20 (front face and lips) | 173,758 | ≈0.0–0.08 |

- In plain terms: **every rear vertex has field = 0** (polished gold). The dark field exists only in the front recess.
- This matches the code comment at `S/proc_rear.py:117`: "the reverse is polished metal, not the darker field of the front".

**Materials actually assigned in the film scene**
- The ring and its rear use `MATS['gold']`: roughness 0.24, field-mixed, so at field 0 it is polished gold (`S/r02_scene.py:293`; `S/proc_scene.py:135`).
- The five rear reliefs use `rear_relief`: polished gold, roughness 0.20, no field (`S/r02_scene.py:348`; `S/r02_make_scene.py:85`).
- `MATS['rear']` (`rear_gold`, roughness 0.30, field-mixed), which the audit cited, is **defined but never assigned**. Searching `proc_scene.py`, `r02_make_scene.py` and `r02_scene.py` finds only its definition (`S/proc_scene.py:136`, `S/r02_scene.py:139`).

**Scale**
- `PV2/06_COOK/ISSUES.md:38` gives 0.9 design units = 0.44 px at 640×360, about 0.49 px per unit. In `E/d2` the ring is about 300 px across a 600-unit design, which is consistent.
- At that scale (my arithmetic):
  - the carved rear channel, 4–5.6 units deep (`S/proc_rear.py:11-12` docstring), is about 2.0–2.7 px;
  - the ribbon's rear crown, +4.2 units, is about 2 px;
  - the braid, 0.9 units, is 0.44 px.

### 2.4 Documents and code (re-read)

- The ring is "40 deep; the ring is about 500 wide" (`FP/09_CORONATION_TURN_PROOF/REAR_GEOMETRY_AND_RIBBON_ISSUES.md:17`). At 90° and 270° that is 8 % (`:40`).
- "the baseline ring was built as a relief to be seen from the front … Its back was never designed." (`:29`)
- 364 unmatched open edges remain in `adinkra_dwennimmen_09` (`:45`).
- The film rear is "Provisional, class B, film only". Its docstring says it "does not replace a modeller's rebuild of the ribbon as one swept band (option C). Both remain open." (`S/proc_rear.py:1-24`)
- 33 ribbon self-overlaps remain open (`PV2/06_COOK/ISSUES.md:22`).
- The baseline README: "A hand-over to a 3D modeller is proposed and not ordered." (`P/01_LOGO/STARBOY_LOGO_V3_PRODUCTION_BASELINE/README.md:41`, where `P/` is the project root)

## 3. Creative criticism

- **AI CRITIC, logo r01:** the ribbon "lies on the ring like a laminate". Measured: "78 % of the ribbon's length lies flat" (`P/01_LOGO/V3_REFINEMENT/09_CRAFT_WORKSTREAMS/05_COOK_QC/ROUNDS.md:101, 112`, via the audit).
- **AI CRITICS G, H and I, film v1:** a "big flat mirror will flash to white or drop to black as it passes 180 degrees" (`REAR_GEOMETRY_AND_RIBBON_ISSUES.md:61`). "the plain back goes flat and very bright at 591" (`:90`).
- **AI CRITIC C5, Procession r01:**
  - "The back is plainer: 11–12 blank panels and one braid band" (`PV2/06_COOK/critics/CRITIC_5_G5_TURN.md:23`).
  - "The back is modelled but under-designed" (`:68`).
  - "The emblem reads as the letter Q" (`:71`).
  - "I saw stills, not playback." (`:6`)
- **AI CRITIC G, r12:** turn 7, "the cleanest section". Also: "the ring starts pale ivory (mean saturation of the ring pixels ≈0.34–0.37)" (`R02/06_COOK/critics/CRITIC_polish_G_r12.md:51`).
- **Auditor's criticism (from stills).**
  - The coronation is the one move every viewer watches without distraction, and its back half has less sculptural presence than its front.
  - The rear symbols read as inlays at the bottom of dark wells rather than as crowning reliefs.
  - The braid that should echo the front's weave is invisible.
  - Twice the whole emblem collapses to a line, so the "reveal" of the rear arrives between two moments of nothing.
  - The "Q" silhouette persists from r01.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The baseline ring is a front relief with an undesigned back, only 8 % deep. Edge-on it is a thin disc. | **VERIFIED** | `REAR_GEOMETRY_AND_RIBBON_ISSUES.md:17, 26-29, 40` |
| 2 | The film rear is a code-built provisional reverse. A modeller's swept ribbon (option C) and a deeper or rounded ring (option D) were never ordered. | **VERIFIED** | `S/proc_rear.py:1-24`; `REAR_GEOMETRY_AND_RIBBON_ISSUES.md:100-111` ("Options for the director (no change has been made)"); baseline `README.md:41` |
| 3 | The rear relief is too shallow to read: braid 0.44 px, channel about 2–2.7 px, crown about 2 px at 640×360. | **VERIFIED** (`ISSUES.md:38` and my scaling of the docstring depths) | |
| 4 | Ribbon self-overlaps (33) and open edges (364 in one symbol piece) remain. | **VERIFIED** | `ISSUES.md:22`; `REAR_GEOMETRY…:45` |
| 5 (audit) | The audit's hypothesis: the dark-brown cells come from the `rear` material's dark field colour (0.050, 0.022, 0.007, roughness 0.46). | **Contradicted (VERIFIED by data and code)** | The rear vertices have field = 0.000 (§2.3). The `rear` material is never assigned. The ring uses `gold`, which at field 0 is plain polished gold. |
| 5' (new) | The cells are polished gold (roughness 0.24) which, near 180°, face a dark night environment. A mirror metal shows what it faces, so the concave channel reads dark brown while the raised frames and reliefs, with different normals, catch the key and stage light. | **SUSPECTED** | The project's own decision J9: "a gold mirror shows what it faces" (`PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md:186`). Not tested. |
| 6 | The reverse symbols are the documented contours mirrored and scaled down, as crisp low reliefs with no chamfer. | **VERIFIED** | `S/r02_scene.py:348` note; `S/r02_make_scene.py:94` ("a crisp low relief: no chamfer") |
| 7 | The ring's ivory start (saturation 0.34–0.37). | **SUSPECTED** | Possibly the baked "ring drawn in light" glow on `gold`/`rear_relief` (`S/r02_make_scene.py:543-544`, `PP.ring_glow`). Not tested. |

## 5. Proposed tests

The ground rules are those of [`starboy-water-crossing.md`](starboy-water-crossing.md) §5. The ring, ribbon and reliefs are client brand geometry: any rebuild happens in the client project, ordered through the client. STARFRAME keeps only tools and measurements.

| # | Decides | Test | Measurable pass |
|---|---|---|---|
| T1 | 5' | Render frame 870 at 320×180, 16 spp: (a) as is; (b) glossy rays see a uniform mid-grey world; (c) a key light moved to light the rear. Build a mask of the cell floors (`lighting_rigs.render_mask`) and run `light_qc.py --gold` on each. | 5' is supported if (b) lifts cell luma by at least 2× and GOLD-SAT ≥ 0.30, while the geometry is unchanged. |
| T2 | 1 | From the mesh (no render), the silhouette width at 90° and 270° as a fraction of the diameter. Present option-D variants at 12 % and 16 % to the Director. | Report the numbers (now 8 %). The Director chooses. |
| T3 | 3 | From `FILM_REAR_r01.npz` and the B16 camera (`r02_plan.plan(F)`), the projected depth of every designed rear feature at 640×360 and 1920×1080. | Every feature at least 3 px deep at the delivery resolution (braid now 0.44 px). |
| T4 | 4 | Build the ring and ribbon from the npz in a scratch .blend. Run `mesh_integrity.py --closed` and the client's `S/proc_rear_check.py` (BVH overlap), reading only. | `self_intersections` 0 (now 33 overlaps); unmatched open edges 0 (now 364 in `adinkra_dwennimmen_09`); ribbon `flat_face_frac` reported against the 78 % baseline. |
| T5 | 5', 7 | Ring-pixel tone at 180° ± 20°, measured on the clean MP4 with a gold mask. | Mean saturation at least 0.6, and mean luma within ±15 % of the front view. |
| T6 | Overall | `review_pack.py` on 829–912. | The Director's verbatim verdict on "professionally modeled" and "convincing rotation". |

## 6. What would count as fixed

**Measurable**
- Every rear feature is at least 3 px deep at the delivery resolution.
- Self-overlaps and unmatched open edges are 0.
- The rear cells pass `light_qc.py --gold` at 180° ± 20° (saturation ≥ 0.30, form range ≥ 0.35).
- The ring's tone at the rear is within ±15 % of the front.
- The edge-on profile is whatever the Director picks from the option-D variants.

**What only the Director can judge, at normal speed**
- Whether the rear is "professionally modeled".
- Whether the rotation is "convincing" and "fully sculpted".
- Whether the "Q" reading matters to the brand.

## 7. Reusable lesson

A rear is a design job, not a code patch. Budget the ring's depth and every rear relief in pixels at the delivery resolution (at least 3 px) before modelling. Light the back half as deliberately as the front: polished metal facing a dark sky is dark, whatever its base colour.
