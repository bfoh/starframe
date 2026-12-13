# Case study: STARBOY, the sky ascension (B12 ascent, the B12→B13 join, B13 night)

Production: STARBOY MOVIES ident "The Five Legacies", Procession r02, round 12d (20 Nov 2026).
Written 20 Nov 2026 from `audit/STARBOY_AUDIT.md` §6(b), with every cited line and image re-opened, plus new read-only measurements. Nothing in the client project was written, moved or rendered.

**Labels.** **VERIFIED** means a measurement or a code reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is attributed.

**Frames** are 1-based frames of `R02/02_ANIMATIC/PROCESSION_ANIMATIC_r02_t42_r12d_review.mp4` (640×360, 24 fps): B12 637–690, the join at 690/691, B13 691–726. Critic frame numbers refer to the cut each critic saw: F saw r11, G saw r12.

**Paths:** `S/`, `PV2/`, `R02/`, `DIR/`, `E/` and `SCR/` as in [`starboy-water-crossing.md`](starboy-water-crossing.md).

---

## 1. Summary

- The climb reads as five flat gold cut-outs drifting up in front of a cloud backdrop. "Entering the cloud" is a cream void, and "emerging into the night" is a cut plus a five-frame plunge from cream to navy.
- Code reading verifies that the cloud is ten stacked translucent planes with no volume, that the join is a cut, and that depth of field and motion blur are both off. The luma plunge is measured.
- Two things are not established: how much parallax the camera gives, and why the gold stays brown in the night after the reflection-card fixes.

## 2. Observed evidence

### 2.1 The Director's own words

- 15 Nov: "A clearly visible ascent from the ocean, through the clouds and beyond the horizon before the ring appears." (`DIR/DIRECTOR_R02_GEOMETRY_QC_ADDENDUM_2026-11-15.md:17`)
- The same addendum asks for an "unmistakable sky ascension" (`:98`).
- 19 Nov: "let the ascencion of the symbols into the sky be natural and cinematic.once they enter the clouds, let them emerge into a dark night sky with stars, here make sure the lighting and camera works is perfect." (`DIR/DIRECTOR_R02_HOLLYWOOD_POLISH_2026-11-19.md:9-11`)
- No Director verdict on the r12d ascent is on record.

### 2.2 On screen (auditor observations; I re-viewed every sheet)

| Frames | What is visible | Evidence |
|---|---|---|
| 640–682 | The five climb in a diagonal, flat-on to the lens. **Correction to the audit's "pale, featureless sky":** from 652 on, soft cream cloud masses with blue-grey gaps are visible *behind* the symbols. Nothing passes in front of a symbol or across the lens. | [`E/b1_B12_ascent_640-682.jpg`](../audit/evidence/starboy/b1_B12_ascent_640-682.jpg) |
| 688–690 | A cream void with the five. | [`E/b2_B12-B13_join_688-702.jpg`](../audit/evidence/starboy/b2_B12-B13_join_688-702.jpg) |
| 692–694 | A new set-up: one large Sankofa against a grey horizon line. | same |
| 696–702 | 696: Sankofa half-hidden in a grey floor (the deck top). 698: only a speck. 700–702: a dark brown silhouette against blue. | same |
| 704–725 | Small dark-brown symbols on navy. From 716 the ring enters from the top edge as an ivory band. The floor is flat lavender. | [`E/b3_B13_night_704-725.jpg`](../audit/evidence/starboy/b3_B13_night_704-725.jpg) |

### 2.3 Measured

- **B12 brightness reproduced (VERIFIED).** The audit gives mean Y 205.2 for B12, the highest in the film, and saturation 7.4, the lowest. `video_motion.py` (`SCR/sb_r12d*`) gives 220.3 on its full-range scale, which is 205.2 converted with (Y−16)×255/219.
- **Night arrival (new).** Mean gray per frame, full-range, whole frame, from `SCR/sb_r12d_raw.json`:

  | Frame | 691 | 692 | 693 | 694 | 695 | 696 | 697 | 698 | 699 | 700 | 701 | 702 | 703 | 704 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Gray | 222 | 220 | 217 | 205 | 194 | 169 | 148 | 127 | 104 | 84 | 71 | 64 | 57 | 51 |

  - The largest one-frame fall is 25.3 levels (695→696).
  - Five consecutive frames (696–700) each fall by more than 15 levels.
  - Critic G measured "196→145→100→81→65" over 696–700 by another method (`CRITIC_polish_G_r12.md:48`). The shape is the same.
- **The join is not an exposure cut.** `video_motion.py` did not flag 690→691 as a cut: the mean frame difference is 6.2 levels. The break the critics see is in content (a new camera and a single big Sankofa), not in brightness.
- **Cloud contrast, 657–690 (new; Rec.709 luma at 320×180).**
  - The 5th percentile runs 180–194 and the 95th 240–244.
  - The 5th–95th spread has a median of 55 levels (range 49–61).
  - Critic G reported "≈205–244" (`CRITIC_polish_G_r12.md:43`); the methods differ.

### 2.4 In code (read-only)

- **Cloud deck.** `S/r02_make_scene.py:275` builds ten planes with `np.linspace(PP.CLOUD['base'], PP.CLOUD['top'], 10)`.
  - The deck spans ZS+12 to ZS+18, with `y0` = −9 (`S/r02_plan.py:102`).
  - Each plane is one quad, x from −400 to 400 and y from −9 to 800 units.
  - The material is emission, diffuse and translucent, cut by 3D noise (`:255-268`).
  - A separate `cloud_under` proxy exists (`:311`).
  - **No volume shader exists.** The only "volume" in the file is a ray-visibility flag (`:536`).
- **Cost of the planes.** `transparent_max_bounces = 32`, "at 8 a ray through all of them returned black" (`S/r02_make_scene.py:262`).
- **Air inside the cloud.** "inside the cloud the air is white" (`S/r02_make_scene.py:434`). Above the cloud, the 'sky' haze blends from the sea colour to the night colour by the `navy` weight (`:430-432`).
- **No depth of field.** `S/r02_scene.py:976`.
- **No motion blur.** J11 (`PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md:188`).
- **Night gold.** Decision J9 (`DECISIONS_AND_CONFLICTS.md:186`):
  - Before the stage light, the ring and the five "rendered black (proof 3), then dark brown, about 100/80/60 of 255 (proof 4), against the navy; a gold mirror shows what it faces."
  - The fixes were a reflection card and the studio environment at half strength (`S/r02_make_scene.py:533-541`).

## 3. Creative criticism

- **AI critic, r02 r1:** 3, "The passage *through* is cut out (563→565) … the deck reads as snow" (`R02/06_COOK/ROUNDS_R02.md:75`; the audit cites `:76`). r2: 3 (`:284`).
- **AI CRITIC F, r11:** 5. "The cloud itself is only a 3-frame fade (699→702) and 7 frames of empty cream (702–708)" (`CRITIC_animatic_F_t42.md:21`). Also: "The cloud is a fade, not a passage. Nothing passes the lens or wraps the symbols; they simply disappear and reappear." (`:99`)
- **AI CRITIC G, r12:** ascension 5, night **4** (`CRITIC_polish_G_r12.md:23-24`).
  - "f0690→f0691, the hidden join is not hidden" (`:44`).
  - At f0697, "a flat mid-grey sky (≈146,144,151) that reads as overcast rather than night. At 24 fps it may read as a flicker (needs playback)." (`:48`)
  - The gold "read[s] as brown blobs" (`:49`).
  - "The cloud has no volume, so there is nothing to break through." (`:87`)
- **AI self-report:** "About six frames inside the cloud … are close to flat cream: the passage itself does not read. Three iterations were spent on it." (`DIRECTOR_R02_PRODUCTION_REPORT.md:191`)
- **Auditor's criticism (from stills and the luma curve).**
  - Altitude in film comes from things passing: wisps across the lens, the heroes ducking into and out of billows, the horizon falling away, scale changing. Here the five keep their size and spacing over a backdrop, so the climb reads as a slide.
  - The breakthrough into night is the emotional peak of the journey, and the Director asked for its light and camera to be "perfect". It lands as a cut, a grey flash and a plunge to navy. At that point the heroes are unreadable brown specks.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The cloud is a stack of flat translucent planes with no volume. A lens moving through them sees full-frame washes, not forms. | **VERIFIED** (construction) | `S/r02_make_scene.py:255-277, 536`. `DIRECTOR_R02_PRODUCTION_REPORT.md:318` says "slices of 3D noise, not volumetric cloud". |
| 2 | Inside the deck the air is deliberately white, which helps produce the cream void at 657–690 (spread 55 levels). | **VERIFIED** (code); its share of the flatness is **SUSPECTED** | `S/r02_make_scene.py:434` |
| 3 | The cloud-to-night change is a cut inside a white-out, with a new camera, not one continuous move. | **VERIFIED** | `E/b2` (690 against 692); `CRITIC_polish_G_r12.md:44` |
| 4 | The exposure change is compressed: five frames each fall more than 15 levels, 25.3 at most. | **VERIFIED** (measured, §2.3) | `SCR/sb_r12d_raw.json` |
| 5 | Nothing softens or streaks: no depth of field and no motion blur. | **VERIFIED** | `S/r02_scene.py:976`; J11 |
| 6 | The follow camera climbs with the five, so there is little parallax between the symbols and the cloud. | **SUSPECTED** | `E/b1` shows the backdrop drifting, but relative motion is not measured. |
| 7 | The gold in B13 is underlit: symbol pixels ≈49–60 against a sky of ≈18–23. | **VERIFIED** (Critic G's measurement, `:49`) | |
| 7b | *Why*, after J9's card and studio environment: a mirror metal facing a dark world has too little to reflect, and there is no rim or kicker designed for the night. | **SUSPECTED** | J9's own reasoning. Not tested. |
| 8 | The iteration cap stopped the passage, and volumetric cloud was never built. | **VERIFIED** | "Round 3c (third and last iteration on the passage)" (`ROUNDS_R02.md:162`); `DIRECTOR_R02_PRODUCTION_REPORT.md:327` |

## 5. Proposed tests

The ground rules are those of [`starboy-water-crossing.md`](starboy-water-crossing.md) §5: nothing written in the client tree, `python3 -B`, and Blender only with a go-ahead and an idle CPU.

| # | Decides | Test | Measurable pass |
|---|---|---|---|
| T1 | 6 (parallax), no render | On the existing r12d MP4, frames 640–690 at 320 px: mask gold pixels (hue 25–60°, saturation ≥ 0.3). Track each symbol's centroid. Estimate background motion by phase correlation on the masked-out background (`starframe.media.phase_shift`). | Hypothesis 6 is supported if the symbol-minus-background motion stays under 1 px a frame for most frames. The audit's target, at least 4 px a frame for at least 24 frames, means the move has real parallax. |
| T2 | 1, 2 (cloud definition) | The same luma measurement as §2.3 on any new version of 657–690. | 5th–95th spread of at least 80 levels (now 55 by this method), and at least two dark-to-light cloud edges crossing the frame. |
| T3 | Is volume affordable | In a STARFRAME scratch scene, `lighting_rigs.cloud_slab()` (Principled Volume with 4D noise) with the B12 camera baked from `r02_plan.plan(F)` (import read-only), `camera_rigs.crane_ascent` as an alternative. Render three frames at 320×180, 16 spp, and summarise with `render_bench.py`. | Report seconds per frame against the slice deck at the same settings. A proposed threshold: at most 2× the slice cost. The Director decides. |
| T4 | 3, 4 | `video_motion.py` luma curve over 686–720 of the new cut. | No adjacent-frame change above 15 levels, and a ramp of at least 12 frames (now 25.3 and 5 frames). |
| T5 | 7, 7b | Gold masks for 704–726 at 320×180 (`lighting_rigs.render_mask`), then `light_qc.py FRAME --mask M --gold`. Run with and without an added rim/kicker. | LIGHT-SEPARATION ≥ 0.12; GOLD-HUE 25–60°; GOLD-SAT ≥ 0.30; symbol mean luma ≥ 110/255 (now ≈49–60). |
| T6 | 3 | Export the camera from `r02_plan.plan(F)` for 637–726 to `track.json` and run `camera_qc.py --horizon down`. | CAM-ANG-KICK is empty and HORIZON-MONO passes. Either the 690/691 camera positions are continuous (the step is within one frame's velocity), or the cut is kept only on the Director's explicit say-so. |
| T7 | Overall | `review_pack.py` over 630–730, with `--compare` against r11. | The Director watches at speed with sound, and the verdict is recorded verbatim. |

## 6. What would count as fixed

**Measurable**
- **Cloud.** The 657–690 spread is at least 80 levels, and cloud forms cross in front of the symbols or the lens on at least 24 frames (T1 and T2).
- **Night arrival.** It takes at least 12 frames and no frame changes by more than 15 levels (T4).
- **Night gold.** The B13 gold passes `light_qc.py --gold`, with symbol luma of at least 110 (T5).
- **Join.** Either the camera is continuous across 690/691, or the cut is approved by the Director.

**What only the Director can judge, at normal speed with sound**
- Whether the ascent is "natural and cinematic".
- Whether entering the clouds and emerging into a "dark night sky with stars" reads as one event.
- Whether the "lighting and camera works is perfect".
- Whether 696–700 flickers. It can only be judged in playback, as Critic G noted.

## 7. Reusable lesson

A camera cannot fly through a stack of planes: a passage needs volume, parallax and something crossing the lens. When the exposure must change by about 150 levels, spread it over at least 12 frames and keep a key or rim light on the hero all the way through.
