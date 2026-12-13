# Director's review: OFFICIAL TIPSY TV V2

**Proof:** PROOF_01_V2_7S_IMPOSSIBLE_PERSPECTIVE (camera path v8)
**Global time window:** 6–13 s (global frames 144–311)
**Local proof time:** 0–7 s (frames 0–167)
**Tool versions:** Blender 3.6.23, Cycles CPU, headless, 12 spp, denoise, motion blur; ffmpeg 7.1. Not a git repository; nothing committed.
**Scene and scripts:** `PROOF_01_V2_scene.blend` (lit), `PROOF_01_V2_scene_clay.blend`, `../../scripts/proof01_scene.py`; reproduce with `../../scripts/render_proof01_v8.sh`.

**Rendered previews and references** (this folder unless noted):

| What | File |
|---|---|
| Version A, clay | `PROOF_01_V2_7S_CLAY_24FPS.mp4` |
| Version B, lit | `PROOF_01_V2_7S_LIT_24FPS.mp4` |
| Clay vs lit, side by side | `../../review/proof01_v8_lit/compare.mp4` |
| Camera path | `PROOF_01_V2_CAMERA_PATH.png` |
| Legibility | `PROOF_01_V2_LEGIBILITY_CONTACT_SHEET.png`, `PROOF_01_V2_legibility_frames.md` |
| Geometry | `PROOF_01_V2_LETTER_GEOMETRY_INSPECTION.png` |
| Logo comparison | `PROOF_01_V2_LOGO_COMPARISON.png` |
| Path study | `PROOF_01_V2_PATH_TRADEOFF_STUDY.png` |
| Reports | `PROOF_01_V2_qc_report.md`, `PROOF_01_V2_unresolved_defects.md` |

Optional finishing test (EffectCraft, not part of the delivered MP4s): `~/Desktop/STARFRAME/sandbox/effectcraft/testC/TestC_side_by_side.mp4`.

## Review at 24 fps, without captions

The boxes are for the Director. The notes under each are evidence for the Director's review, not ticks.

- [ ] **True 3D TIPSY letters, correct from the beginning.**
  MEASURED: the same five meshes in every frame, no swap. Mesh integrity: 50/50 checks PASS. Silhouette IoU 0.9895 vs the logo crop.
- [ ] **Oblique forms feel monumental, genuinely unreadable early.**
  Unreadable: yes. The proxy scores 0 before 240, and no critic read anything before about f243.
  Monumental: questioned. Critics saw the 6–9.8 s opening as one slab and empty sky (D1).
- [ ] **Deliberate camera journey with sophisticated parallax and no disguised cut.**
  No cut, roll or zoom. But the turn peaks at 53°/s at f241 and the move is concentrated in about 1.2 s (D2). This needs your eye at normal speed.
- [ ] **First full reading of TIPSY at about global 11 s.**
  Proxy: f268 (11.17 s). Blind critics: confident at f267–270. Specialist critics: f264 (T cut) to f270. "PSY"/"IPSY" reads from about f246–252 (D3).
- [ ] **Fully clear by 13 s; visually captivating without lens-flare tricks.**
  Clear from about f270. No flare, bloom or particles. The lit letters read greige, not warm white (D7). Accents read pink or are missing (D8).
- [ ] **Brand geometry and typography plausible versus the selected PNG.**
  Front ortho matches (IoU 0.9895). In the end-frame perspective the T:Y height ratio is 1.63, and P/S/Y overlap (D6). The italic vs "upright" question is open (D-5).
- [ ] **Normal-speed emotional impact and wow factor proven.**
  Not proven by anyone yet. The critics saw only stills. This is the Director's judgement.

**Actual first-recognition time observed:** blind critics f267–270 (11.1–11.25 s); proxy f268. Director at normal speed: _____

| Time/frame | Problem | Evidence | Priority | Proposed revision |
|---|---|---|---|---|
| 6.0–9.8 s (f144–235) | Opening is one slab and sky; reads as a drift, not a journey (D1) | Critics B, C and A; T nearest in every frame | High | Lower the camera along the T–I room, layered parallax, earlier rise |
| 9.5–11.1 s (f229–267) | Turn, tilt, crossing and speed-up stacked: possible whip at recognition (D2) | 53°/s turn at f241; 27 m/s² at f238 | High | Spread the exit over about 2.5 s; turn ≤ 30°/s |
| 10.25–11.1 s (f246–267) | "PSY/IPSY" before the T (D3); I reads as "1", T as "Γ" (D4) | Proxy 3–4 letters; critics B and M | Medium | T occludes longer; adjust key and heading |
| 11–12 s (f255–288) | Authority beat during a 27 m/s retreat (D5) | Camera log | Medium | Decelerate before 264 |
| 12–13 s (f276–311) | Hero "TIPSy": T dominant, overlap, left of centre (D6) | T:Y 1.63; span 5–87% | Your call (D-1) | Oblique vs near-frontal end |
| Whole clip, lit | Greige letters (D7); pink or missing accents (D8); brightness swing (D9) | L\* 65 vs 98, ΔE 22.7; luma 53 → 95 → 57 | Medium | Raise albedo and key; re-aim the accents |

## Decisions that belong to the Director

| | Question | Options (my recommendation first) |
|---|---|---|
| D-1 | Hero view at 13 s | (a) **Keep a front-left oblique perspective hero (about 15–25°)**: the reveal stays a 3D discovery, and the flat logo lock-up arrives later in the film. (b) A near-frontal end like v9c: fixes "1", "Γ" and the overlap, but measured either an empty opening or a 55–134°/s turn. |
| D-2 | Next step | (a) **Iterate a v10 path at blocking (320x180 clay + ID pass), fixing D1–D5, then show you a new clay MP4.** (b) Proceed to look-dev with v8. (c) Stop here. |
| D-3 | Letter tone | (a) **Make it warm white in the render** (albedo and key, target L\* 85–92, measured). (b) Grade it in finishing: the EffectCraft test lifted L\* 65 → 73 with no clipping. |
| D-4 | Red/gold accents | Keep them as grazing light on the side walls (re-aimed and re-measured), or drop them until the portal exists. |
| D-5 | Slant | Keep the raster's about 10.4° lean (as drawn), or an upright variant for comparison. Changing it alters brand geometry, so it needs your documented approval. |
| D-6 | Depth and bevel | Depth 0.40 H and bevel 0.012 H (hairline), or a deeper "polished bevel" (for example 0.03 H) as a test. |
| D-7 | Floor | Keep the floor (the S sinks 0.24 m, reads as planted), raise the word, or no floor. |
| D-8 | Gate exemption | CAM-EASE-ENDS-START fails because the excerpt starts mid-move by design. Accept it as a documented exemption, or ask for a different start. |

**Director decision:** APPROVE / REVISE / REJECT

**Explicit approval and date:** _____
(Recorded only from the Director's own message: `gate.py approve productions/tipsy_pilot001 blocking --quote "<your words>" --source "..."`. AI critic notes and scores are not approval.)
