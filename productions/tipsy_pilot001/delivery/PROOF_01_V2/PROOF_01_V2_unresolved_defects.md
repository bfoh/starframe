# PROOF 01 V2: unresolved defects (path v8, 21 Nov 2026)

How to read this:
- Frames are **global** (local = global − 144).
- "Evidence" names the source:
  - **MEASURED**, with a check ID or log value;
  - **OBSERVED**, by the critics (B = blind A and B, C = cinematography/story, M = modelling/brand, A = animation/lighting);
  - **VERIFIED**, when a measurement reproduced it.
- Severity uses the critics' scale: blocks / weakens / polish.
- The proposed revisions are **proposals for a v10**. Nothing has been started.

## Picture and motion

| ID | Frames | Defect | Evidence | Severity | Proposed revision (cheapest test) |
|---|---|---|---|---|---|
| D1 | 144–235 (6.0–9.8 s) | The opening is one lit slab (the T stem's side) under the crossbar soffit, with about half the frame empty sky. Beat 2 ("passes through negative space and rises; more hints emerge") does not appear on screen. It reads as a slow drift, not travel through architecture. | B, C, A OBSERVED. MEASURED: T nearest in every frame, clearance 3.6–5.2 m, HORIZON-VISIBLE 0.42 | **Blocks** the 8–10 s beat (C); weakens (A) | Lower the camera and point it along the T–I room so the I stem, the P beyond the gap and the floor give layered parallax. Start the rise earlier. Test: ID + clay blocking every 4th frame, and a blind viewer asked "what is the camera travelling through?" |
| D2 | 229–267 (9.5–11.1 s) | Turn, tilt, front-plane crossing and the speed-up all land in about 1.2 s. It risks reading as a whip or "abrupt orbit" at the moment of recognition, which is a rejection condition in the pack. | MEASURED: turn > 20°/s over f229–267, peak 53.0°/s at f241 (5× the HFOV/7 guide), accel 27.1 m/s² at f238, crossing at f235, CAM-CROSSING WARN 1.39 s. VERIFIED that the peaks coincide (camera log). C and A OBSERVED | **Weakens; blocks if it reads as a whip** at normal speed | Spread the exit over about 2.5 s: start it earlier (speed ramp r0 74 → about 55) with a lower peak, and target turn ≤ 30°/s and accel ≤ 15 m/s². v9c reached 31°/s but emptied the opening. Test: camera_qc and the proxy on a blocking pass |
| D3 | 246–267 (10.25–11.1 s) | The right-hand fragment "PSY"/"IPSY" is readable 0.5–0.9 s before the T. The word is completed letter by letter rather than discovered in one alignment. | MEASURED: proxy, 3–4 readable letters at f252–267. All five critics OBSERVED it | Weakens (no hard limit broken) | Keep the T stem occluding P/S/Y until about f258 on the way out, or align from the left. Test: proxy on the ID pass, then blind viewers pressing a key when they read the word |
| D4 | 246–281 | The I reads as "1": the crossbar's shadow notches its top-left (f246–263). The cropped T reads as "Γ"/"7" at the left edge (f261–269). The T arm touches the frame edge until about f281. | B, M OBSERVED; not measured | Weakens | Key light at −15° vs a key that keeps the I's left wall dark. Heading at f264 ≥ 5° further right so the T arm clears the edge. Test: f252, f264 and f276 stills in clay and lit |
| D5 | 255–288 | The "legible, monumental authority" beat (11–12 s) plays during a 27 m/s retreat, so the word shrinks instead of holding. | MEASURED: speed 27.0–27.3 m/s over f255–270. C OBSERVED | Weakens | Decelerate before 264 so recognition happens as the camera slows and settles. Test: speed curve plus a normal-speed review |
| D6 | 276–311 | Hero view: T dominant, P/S/Y overlapping, reads "TIPSy"; word left of centre; horizon through the letters; the slant looks uneven across the word. | MEASURED: front-face heights T:Y = 1.63; span 5.3–86.9% of width. M, C, B OBSERVED | Weakens; blocks if the Director wants a logo-like end at 13 s | Director decision D-1 (oblique perspective hero vs near-frontal). v9c shows a frontal end is reachable |
| D7 | 144–311, lit | Letters read as light warm grey ("putty/greige"), not the logo's warm white. | MEASURED and VERIFIED: T front face L\* 65.0 vs logo fill L\* 98.4, ΔE2000 22.7 (f311) | Weakens (brand colour) | Raise albedo and key (WarmWhiteSatin 0.80 → about 0.9; key 2.0 → about 3), target L\* 85–92 on the faces. The finishing grade alone took it to L\* 73 (EffectCraft Test C). Test: f311 lit at 480x270, measured |
| D8 | 144–311, lit | The red accent reads as a pink fringe on the bevels. The gold is not visible on the letters in the hero; it shows only as an orange floor pool at about f243–261. | M, A OBSERVED; not measured | Weakens | Red sun: lower elevation, more saturated, aimed at the left side walls. Gold sun aimed at the right-side faces. Test: f311 with each accent on/off, plus a difference image |
| D9 | 236–260, lit | Brightness peaks during the reveal (floor and T stem); the hero is darker than the reveal. | MEASURED: mean luma 52.7 (f144) → 95.4 (f248) → 56.7 (f311); ≤ 3.22 levels per frame, so gradual | Polish; possibly weakens (normal speed) | Balance the floor/stem exposure at f248 or lift the hero. Test: luma curve |
| D10 | geometry | The S's bottom overshoot sinks 0.236 m into the floor; the P sinks 0.006 m. | MEASURED and VERIFIED (`letters_world.json`, z min) | Polish | Keep it (sunk 1.2% of cap height reads as planted, and the overshoot is the logo's optical correction), or raise the word so the S touches. Director decision D-7 |
| D11 | 173–233, lit | Possible render noise on the large smooth face (the lit pan-speed trace is jagged where the clay one is smooth). | A OBSERVED; not measured | Polish | Test: high-pass difference of f183 vs f184; if confirmed, raise spp from 12 to 24 for lit only |

## Brand and scope (documented ambiguities, not silently resolved)

| ID | Item | Status |
|---|---|---|
| A1 | The raster's TIPSY leans about 10.4°, while the brand bible says "upright" and "no aggressive sporting italics". Built as drawn. | Director decision D-5 |
| A2 | The reference is a raster concept. The clean outline straightened 27 runs and sharpened 31 corners (max move 0.44 px at crop scale). | Documented in `PROOF_01_V2_LOGO_COMPARISON.png` |
| A3 | Depth 0.40 H and bevel 0.012 H are proof choices; the reference shows no extrusion. The bevel reads as a hairline at 960x540, and the directive mentions "polished bevels". | Director decision D-6 |
| A4 | The portal frame, OFFICIAL and TV are not in this proof (out of scope for 6–13 s). | Next stage |
| A5 | The hero at 13 s is a perspective view by design, so it cannot match the flat logo pixel for pixel. The flat lock-up comparison is the front orthographic view (SIL-IOU 0.9895). | Documented |

## Process

| ID | Item | Status |
|---|---|---|
| P1 | CAM-EASE-ENDS-START FAIL (value 0.10): the excerpt starts mid-move by design, so blocking QC records FAIL. | Recorded honestly in gates.json; needs the Director's view or an exemption (`--despite-qc`) |
| P2 | The 960x540 clay and lit passes used motion-stage presets before any stage approval, because the pack's proof spec asks for 960x540. Size is under the 1920/1080 gate. | Reported |
| P3 | No one has watched the MP4s at normal speed except as strips. Speed feel, whip, pump and noise crawl are open. | The Director's review |
