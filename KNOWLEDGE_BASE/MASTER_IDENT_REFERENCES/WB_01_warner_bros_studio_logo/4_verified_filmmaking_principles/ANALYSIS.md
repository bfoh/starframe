# WB_01: Master reference analysis. Warner Bros. Pictures studio ident (Devastudios, 2023)

STARFRAME academy, 22 Nov 2026. Private study. Nothing here grants any right to reuse Warner Bros. marks or Devastudios
footage.

## What was actually analysed
- **Moving film: the 2023 ident only.**
  - It was screen-recorded by the Director from the official Vimeo player on 22 Nov 2026 (download not offered).
  - The file is `_private_study_media/WB_screenrec_2026-11-22_0954.mov`, sha256 ca605e12…39a8.
  - The player timer reads 00:14, consistent with Vimeo 896663143 "WBL_WB_Lgo_v06_18_ACES-2065".
  - Recording facts (MEASURED): 2850x1176, about 58.4 fps (nominal 60), **no audio track**.
- **The 2020 ident (Vimeo 511339870) was not recorded.** It is known here only from its page text and 5 published stills.
- **Rebuild of the source frames** (`tools/recon_source_frames.py`): the measurement crop is 2848x1070 at the top
  left (it excludes the player controls, watermark and about the bottom 9 % of the picture).
  - The picture changes fit a 24 fps grid (MEASURED): 229 change times, 88 % within 17.5 ms of the grid, median
    residual 8.3 ms.
  - Rebuilt length: **338 frames = 14.08 s** (end change at 14.13 s; Vimeo lists 14 s).
  - 17 of 338 frames repeat their predecessor because the recording missed them. Every time below is therefore
    **±1 frame (±0.04 s)**, in seconds of film time.
- **Tools:** REA-Video 0.1.0, run offline with no cloud VLM (survey, decompose, review, apply-review), and STARFRAME
  measurements (`tools/measure_clip.py`, the cinematic-ident `camtrack.py`). Outputs are in `../3_rea_video_output/`.
- **Labels:**
  - MEASURED: a number from the frames, with its tool.
  - OBSERVED: seen in the frames.
  - INFERRED: a reading, not verified.
  - DOCUMENTED: the makers' words, quoted in `../1_source_metadata/SOURCES.md`.

## 1. Overall cinematic structure
One continuous camera journey in three movements. No hard cut was found: the tool's detector found none, and a
frame-by-frame review across 4.29–4.50 s found the image continuous (MEASURED/OBSERVED). The image travels from a place
to the mark through in-camera devices.

| Movement | Film time | What happens | Label |
|---|---|---|---|
| I. Place | 0.00–3.5 s | Fade up into a magic-hour aerial over the studio lot; the water tower crosses the frame in the foreground | OBSERVED; lot and tower DOCUMENTED |
| II. Passage | 3.5–4.75 s | A gold surface sweeps in from frame left in the near foreground and fills the frame, carrying a reflection of the sunlit lot; a prismatic flare blooms (4.3–4.5 s); sky appears behind gold extrusions | OBSERVED; "the lot transforms into a reflection in the side of the famous shield emblem" DOCUMENTED (2020 page) |
| III. Mark | 4.75–14.08 s | Macro passes over bevels against the sky, then an ease-out pull-back from a low three-quarter angle to a frontal centred hold, then the tagline | OBSERVED + MEASURED (below) |

REA-Video's segmentation, from my survey answers: shot_001 0.00–3.71, shot_002 3.71–4.54, shot_003 4.54–14.08
(scene boundaries at the two in-camera transitions). Its editing read: "8.5 cuts per minute, 4.69 s average shot".
That counts these scene changes, not hard cuts.

## 2. Shot boundaries and duration (MEASURED, film time)
| Event | t (s) | Evidence |
|---|---|---|
| First frame | 0.00 | luma 24.6 (not black): the film opens very dark |
| Fade-up complete | about 0.29 | luma 24.6 → 61 (0.125 s) → 77 (0.29 s); aerial plateau median 88 |
| Water tower enters (frame left) | about 1.0 | OBSERVED, 0.25 s sheet |
| Gold foreground enters | about 3.5 | OBSERVED; warm ratio R/B rises from 1.47 to a peak of **3.92 at 3.92 s** |
| Prismatic flare | 4.3–4.5 | OBSERVED, frame by frame |
| Sky first visible behind extrusions | about 4.75 | OBSERVED |
| Largest frame-to-frame change (fastest image motion) | 4.5–6.0 | frame-difference curve peaks (up to 42/255) |
| Sash lettering partly readable | about 5.5 | OBSERVED ("…TURES", k 132) |
| Gold box clear of left and right edges | 6.25 or earlier | `measure_clip.py`, gold mask (measurement starts at 6.25 s) |
| Fastest pull-back | 6.71 | emblem shrinking at 91 %/s |
| Colour crosses neutral (R/B < 1.0) | 7.38 | `measure_clip.py` |
| Whole emblem clear of every frame edge | **8.04** (upper bound: the bottom edge is the crop line) | gold mask |
| Tagline fades in | 9.46 (10 %) → 9.63 (50 %) → 10.08 (90 %) | glyph contrast; REA-Video OCR first reads it at 9.5 s |
| Emblem size within 5 % / 1 % / 0.5 % of final | 9.67 / 10.42 / 11.04 | gold-box width |
| End | 14.08–14.13 | end change in the recording |

Durations:
- place: about 3.5 s (25 %);
- passage: about 1.25 s (9 %);
- mark until full read: about 3.3 s (23 %);
- settle and tagline: about 2.4 s (17 %);
- **near-static hold: about 3.7 s from 10.42 s (26 %)**.

## 3. Camera choreography and apparent lens behaviour
- **Aerial (0.4–3.4 s), MEASURED with camtrack on the upper sky band:**
  - the background pans about 152 px of 1600 (9.5 % of the width) in 3 s, about 3.2 %W/s;
  - cumulative roll +2.6°: a gentle bank;
  - the background scale falls to 0.90.
  - INFERRED: a lateral fly-past with a slight bank while moving away.
  - DOCUMENTED: "as the camera flies past the iconic water tower".
- **Passage, OBSERVED:** the foreground object crosses the lens at very close range, a classic foreground wipe.
- **Pull-back (6.5–9.5 s), MEASURED:**
  - the emblem's gold box shrinks from 96 % to 26 % of the frame width while the cloud background shrinks only to
    0.85. That parallax fits a camera dollying back from a near emblem (INFERRED).
  - the frame rotates about −6° as the emblem comes level (camtrack cumulative rotation).
  - The size curve is an **exponential approach to the final size**: w − w_end ∝ exp(−t/τ), **τ = 0.68 s**, R² 0.977
    over 6.25–11.0 s. Fastest at the start of the measured segment (91 %/s at 6.71 s), then continuously slowing: an
    ease-out with no visible stop.
- **Hold (10.5–14.0 s), MEASURED:**
  - the emblem's width changes by ±0.24 % (noise level) in the last 2 s;
  - the sky's scale still changes by 3.1 % over 3.5 s.
  - INFERRED: the mark is locked while the sky keeps drifting, so the hold stays alive without the logo moving.
- **Lens, OBSERVED only:**
  - the macro passes have very soft backgrounds (shallow depth of field);
  - the aerial shows strong foreground/background separation.
  - The focal lengths are not documented and are not inferred here.

## 4. Composition and visual hierarchy (OBSERVED unless marked)
- **Place:**
  - horizon in the upper third;
  - the sun in frame upper right as the brightest point;
  - a big dark foreground object cropped by the frame edge;
  - three depth layers (tower, lot, hills).
- **Passage:** the frame is filled edge to edge with one surface, with no horizon and no subject; the reflection is
  the image.
- **Macro:** diagonals of bevels and extrusions cut the frame; the sky fills the gaps; no complete letterform.
- **Final hold:**
  - the mark is centred: gold-box centre at x 0.503 of the width, y 0.508 of the measured crop height, i.e.
    slightly above the full picture's centre (MEASURED).
  - It is small, **25.6 % of the frame width** across the sash (MEASURED).
  - One flat line of type sits below it.
  - Everything else is sky: the negative space is the clouds.

## 5. Scale and depth cues
- **Place:**
  - DOCUMENTED detail density: "numbers on the sound stages, a red carpet outside the SJR theater, and mist rising
    from the commissary roof".
  - OBSERVED: hundreds of roofs receding into haze; hills beyond; the tower large in the foreground.
- **Mark:**
  - OBSERVED: the emblem is shown so close that one bevel fills the frame;
  - clouds behind give a far layer.
  - MEASURED: the background-vs-emblem parallax during the pull-back.

## 6. Monumental 3D geometry
- DOCUMENTED (2023): "a wider shield shape, a gently forced perspective on the WB extrusions, and the traditional
  sash across the shield."
- OBSERVED:
  - deep extrusions;
  - stepped rims;
  - the lettered sash stands proud of the shield and wraps it;
  - the macro frames read as architecture because the extrusion depth is large relative to the stroke width.

## 7. Bevels, surfaces and material
- DOCUMENTED:
  - "a gold material with just a touch of roughness to add a classic patina";
  - "Detailed studies explored how to best add subtle bevels, curvature and details … to ensure that the shield caught
    beautiful reflections and glints as it moved";
  - "Multiple reflection maps were tested and then blended together".
- OBSERVED:
  - gold mid-tones with soft, broad reflections rather than mirror-sharp ones;
  - bright glints travel along bevel edges as the camera moves;
  - a deep blue inset contrasts with the gold.

## 8. Lighting and reflection progression (MEASURED colour; OBSERVED light)
- **Warm → cool** (warm ratio R/B):
  - aerial median **1.47**;
  - peak **3.92** (the gold reflection fills the frame at 3.92 s);
  - neutral by **7.38 s**;
  - **0.69** in the hold.
- The film's light changes from a low backlit sun (in frame) to open daylight sky.
  - DOCUMENTED: "the virtual sun to achieve a warm magic hour glow".
  - Brightness steps up at the passage: luma about 88 in the aerial, peak 139 in the flare region, then settling at
    about 100 in the hold.
- Reflections carry the story:
  - first the lot is seen in the gold;
  - later the sky and "idealized studio lighting" (DOCUMENTED) are seen in it.

## 9. Atmosphere and environmental depth
- DOCUMENTED: the sky and clouds were made in Terragen with "real world physics for the cloud volumes, the sun, and
  even the moisture in the air".
- OBSERVED:
  - haze on the hills (aerial);
  - volumetric cumulus in the hold;
  - the sky keeps drifting during the hold (MEASURED above).

## 10. Timing of visual recognition (MEASURED times, OBSERVED readings)
- 0–4.75 s: no mark is legible except on the water tower (a secondary, small emblem in the world: OBSERVED).
- About 5.5 s: fragments of lettering.
- About 6.75–7.0 s: the shield silhouette is recognisable, cropped.
- **≤ 8.04 s: the whole mark is in frame, i.e. full recognition at about 57 % of the running time.**
- 9.5–10.1 s: the tagline completes the read.
- 10.4 s onward: hold.
- **About half of the film comes after the mark is legible:** the ident spends its second half settling and presenting,
  not revealing.

## 11. Final hero framing and hold
- Frontal, level (camtrack roll −0.02° cumulative in the hold).
- Centred; small (sash 25.6 % of the width).
- Tagline below.
- Hold about 3.7 s with the mark static and the sky alive (MEASURED).
- A small star glint at the top edge of the shield in the final frames (OBSERVED; also in the published still).

## 12. Original soundtrack structure and synchronisation
**NOT ESTABLISHED.** The Director's recording has no audio track, and none of the three pages documents the music.
No claim is made about the score, its structure or sync points.

## REA-Video's own verdict, and where I disagree
- REA-Video (offline, merged with my visual review) reads shots 1 and 3 as **3D render**, which agrees with me and with
  the makers' documentation.
- It keeps **shot 2 (the reflective passage, 3.71–4.54 s) as "AI-generated video, 74 %"**. That rests on a
  duplicate-frame pattern.
  - I disagree. The duplicates come from frames the screen recording missed (17 of 338), not from the film.
  - The passage is continuous frame by frame.
  - The makers document it as a CG reflection.
- Its lighting summary ("soft frontal light") describes the in-focus region of a mostly-sky picture. I did not use it.
- Its OCR found lettering inside the 3D emblem. I re-labelled all of it as part of the picture, except the flat tagline
  ("title").

## What could not be established
- Lens focal lengths, camera paths in 3D, exact animation curves (the τ above describes the screen-size change, not a
  keyframe curve).
- The render engine for the CG beyond Terragen for clouds.
- Anything about sound.
- The 2020 film's motion.
- The bottom 9 % of the picture: it was outside the measurement crop.
