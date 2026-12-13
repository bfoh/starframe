# Client technique map (supplement Part E), 20 Nov 2026

Status key (catalog ladder): candidate → implemented → **proof_rendered** (rendered and measured,
not yet watched at normal speed) → demonstrated (watched at normal speed) → director_approved.
**Nothing below is approved or production-ready.** Shared code improves craft. Each brand keeps
its own geometry, palette, rhythm and lighting values: values measured on one brand are never
copied to another as a "house look".

## STARBOY MOVIES (Five Legacies procession)
Brand facts come from `audit/STARBOY_AUDIT.md` and the Director's directives quoted there.

| Element | Techniques (status) | What the proof shows | Still to prove before use |
|---|---|---|---|
| Forest procession | SF-CAM-TRUCK-ALONGSIDE, SF-CAM-HANDOFF, SF-CAM-CUT-MATCH (proof_rendered, generic set); animation-motion coordinated / stagger (earlier demos) | Truck PASS with a parallax WARN (1.77 s); handoff join velocity 0.0018 vs the naive cut's 0.32 | Audit: the five symbols stay in one plane-parallel row (`E/q2_B06-B07`). Needs depth staggering in a STARBOY layout; DOF is off in the procession (audit) |
| Water contact | animation-motion water_contact (earlier demo: good PASS, bad FAIL); case study `starboy-water-crossing.md` | contact_qc separates touch from hover | Director (19 Nov): "touch the surface of the water before to increase their height". Contacts must be measured on STARBOY geometry |
| Atmospheric ascension | cinematography horizon_ascent, SF-CAM-CRANE-ASCENT (proof_rendered), lighting cloud_progression | Crane crossing 7.63 s, horizon visible 0.875 | "ocean, through the clouds … dark night sky with stars": no night-sky proof yet |
| Ring rotation | SF-EMBLEM-TURNTABLE-REVEAL + SF-GEOMETRY-INSPECTION-VIEWS (proof_rendered on HOME MADE) | Rear finish and three-quarter thickness are measurable; rotation ends exactly at the lock-up | "complete 360-degree coronation rotation with all five symbols represented on the reverse": the reverse needs STARBOY geometry and its own view_qc run; case study `starboy-ring-reverse-surface.md` |
| Star and symbol assembly | SF-LETTER-ARRIVAL pattern (seat path, ordered arrival, exact lock-up), wordmark assembly | Ordered, overshoot-free seating with exact lock (HOME MADE letters) | Director bans opacity, scale and mesh-swap formation (`FORMATION_ADDENDUM:40`). Symbols "encircle the ring … before they fall into their places" needs its own plan; Sankofa neck case study |

Keep STARBOY distinct: Adinkra symbols, water → sky → night narrative, the ring as hero object.
Lighting values from the HOME MADE gold benchmark (glint 2 W etc.) are **not** STARBOY values.
The name is always exactly **STARBOY MOVIES**.

## HOME MADE PRODUCTIONS
Brand facts: approved image `~/Desktop/homemade/APPROVED_VISUAL_REFERENCE.png` (sha256 9d04b38c…),
framing rule logo box (158,159,1600,800) at 1920x1080 (`brand.json`).

| Element | Techniques (status) | Measured on HOME MADE | Still to prove |
|---|---|---|---|
| Dimensional letter arrival | SF-LETTER-ARRIVAL (proof_rendered, c1 v6: approach along the moving camera's ray, light-up from black) | letter_qc PASS (slide 0.007 W, keyed emergence 7 frames); HOME MADE letters pass on screen (emergence 7–12 frames, growth 0.24–0.57); silhouette IoU 0.984 | PRODUCTIONS still fails the pixel checks (flash 0.64, emergence 4 frames); mesh defects on 7 glyphs; normal-speed viewing; the wording question (cg2.py "ENTERTAINMENT") stays with the Director |
| Projected-light transformation | SF-LIGHT-TO-OBJECT (proof_rendered, c4 v4: beam spent into the gold, studio lights the gold as it forms) | transform 7/7, no flash; no haze swell (halo 0.062); reel never below 0.524 mean luma after f100; gold f208 PASS | Boundary p95 0.513 px (geometry); a 2-frame negative-to-positive flip at f31–33; "studio comes up after" vs "gold lit as it forms" is the Director's choice |
| Gold reel assembly | SF-LIGHT-TO-OBJECT parts + SF-EMBLEM-TURNTABLE-REVEAL | Reel silhouette IoU 0.990 | An assembly of reel parts (rather than a sweep) is not built |
| Roof reveal / emblem turn | SF-EMBLEM-TURNTABLE-REVEAL (c2 v6: back first from 180°, rise from black) | view_qc 6/6, silhouette 0.9914, whole turn lit and unclipped (SEQ-LEGIBLE 0.498, SEQ-CLIP 2e-5), edge-on 18 frames (v5 61) | Showing the mirrored back first is a brand call; roof-specific reveal not built; reel self-intersection |
| Hut camera movement | SF-CAM-DOLLY-IN, SF-CAM-ORBIT-CONTROLLED, SF-CAM-CLOSEUP-REVEAL (generic set) | Rigs PASS camera_qc | Needs the hut set and the brand-framed lock-up at the end of the move |

Keep HOME MADE distinct: warm projector light, white satin HOME MADE over gold PRODUCTIONS,
the reel and roof motif, a black ground.

## KENYA ONE
**No KENYA ONE material exists on this machine** (searched 20 Nov 2026: no logo, brief or project).
These are candidates only, to be confirmed against an approved logo:

| Element | Candidate techniques | Needed from the Director |
|---|---|---|
| Sculptural emblem motion | SF-EMBLEM-TURNTABLE-REVEAL, SF-GEOMETRY-INSPECTION-VIEWS | Approved logo file (vector or high-res), its framing rule |
| Controlled metallic lighting | SF-BRUSHED-GOLD / SF-POLISHED-GOLD-BEVEL-RIG (generic mark), light_qc | The brand's metal and colour (gold may be wrong for it) |
| Distinctive cinematic reveal | to be designed with the cinematic-director agent from the brief; not a re-skin of HOME MADE or STARBOY | Brief in the Director's words, references, wording |
