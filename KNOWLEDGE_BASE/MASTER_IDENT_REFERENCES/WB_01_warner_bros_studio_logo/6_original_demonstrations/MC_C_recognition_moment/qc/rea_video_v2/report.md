# How this video was made: motion_eevee_v2.mp4

**In one line**: An abstract arrangement becomes a mark at one exact viewpoint
**How it was made**: 3D render 100%

- 0:07 · horizontal 16:9 · 1 shots, 7.0s each on average
- Confidence 91%, based on: tool measurements + AI assistant reviewed 1 shots

<!--mix-->

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: Pale stone fragments float in a dark room

## At a glance: picture, packaging, sound

Any short video splits into three layers: the picture, what is laid on top of it (subtitles, styled text, stickers), and the sound. Remake it one layer at a time.

| Layer | In this video | How to make it | Detail |
|---|---|---|---|
| **Picture** (base) | 3D render 1 shot | AI in 1 generation | “Remake it yourself” |
| **Packaging** (on top) | none | — | “Packaging layer” |
| **Sound** | silent | — | “Sound” |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–7.0s | #1 | deliver the conclusion | An abstract arrangement becomes a mark at one exact viewpoint |

## Shot list

| # | Frame | Time | What it says | Picture | Camera |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 7.0s | deliver the conclusion: An abstract arrangement becomes a ma… | Pale stone fragments float in a dark room; a light at the vi… | smooth move |

## Cast, scenes and props

- No cast extracted this time (needs AI image reading)

## Camera and lighting

- Framing: shot size medium close-up 100%; subject is the in-focus region (no face; shot size is an estimate)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move pull-out
- Lighting: CG lighting (not a shooting plan); see the masterclass README for the light design (image reading; pixel measurements in the fold below)
- Grade: dark and desaturated (cinematic); low saturation, normal contrast, normal blacks, overall cool

<details class="ref"><summary>Per-item measurements and image readings (6)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | medium close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured |
| Lighting | colour temperature | cool (daylight / cool-white LED) | measured |
| Lighting | overall lighting | CG lighting (not a shooting plan); see the masterclass README for the light design | agent review |
| Grade | colour grade | dark and desaturated (cinematic) | measured |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- No overlaid text or stickers detected

- Remake: import `packaging/subtitles.srt` into your editor and put in your own words; the styled version is `packaging/overlays.ass`

## Sound

- No audio track

## Open questions

- Nothing needs a second look

# Part two · Remake plan

Planned for **MiniMax H3 / H3 Max**: ≤15 s per call, several shots per call, no reference video, first / last frame, native sound. Name another model and the split, lengths and prompts are redone for it.

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 1 steps as the original (narrative line under “Content and structure”)
2. **Generate**: 1 call (7 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
3. **Adapt the prompts to your model**: the prompts in this report are generic, and every model reads them differently (how shots are split, how references are addressed, how dialogue is written). Before generating, rewrite them following the official prompt guide of the model you actually use, or have the agent refine them with that model's prompting skill; notes for MiniMax H3 / H3 Max at the top of “AI generation”
4. **Edit**: follow the order and lengths in the shot list; the original is a single 7 s take
5. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### AI generation

**1 generation, 7 s in total**

> ⚠️ G1: the prompts are still generic drafts. Rewrite them in MiniMax H3 / H3 Max's official format (or have the agent write them with that model's prompting skill) into `remake/prompts.json`, numbering images in the unit's reference order; `rea-video plan` then checks the format.

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–7.0s | 7.0s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤15s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model takes no reference video: one source frame per shot (subtitles erased) fixes composition, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture

</details>

<details><summary>G1 · shots #1 · 7.0s</summary>

- reference images: source frames of shots #1 (subtitles erased)

Draft prompt (generic; rewrite it in MiniMax H3 / H3 Max's format into remake/prompts.json before generating):

```text
Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light (wide lit-to-shadow ramp), cool (daylight / cool-white LED), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Pale stone fragments float in a dark room; a light at the viewpoint throws a complete ring-and-disc mark onto the back wall as a shadow; the camera glides to the one viewpoint where the fragments line up into that mark and holds. (composition: @图片1)
```

</details>

### Edit

- Cut in the order and lengths of the shot list
- Approach: One continuous shot, no cuts
- Rhythm: 0.0 cuts per minute, 7.0s average shot; no live-action shots

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:07.000 · 3D render</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Pale stone fragments float in a dark room; a light at the viewpoint throws a complete ring-and-disc mark onto the back wall as a shadow; the camera glides to the one viewpoint where the fragments line up into that mark and holds.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frontal (from the camera side; both sides of the subject about equally bright); lighting ratio about 1.3:1 (0.4 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/middle): C
- Motion beats within the shot: 0.88s
- [Claude (STARFRAME) review] Known provenance: rendered by STARFRAME in Blender 3.6 EEVEE from scripts/academy_mc.py (scene .blend and per-frame camera track saved beside the proof)
- [Claude (STARFRAME) review] Fragments keep exact shape while their relative positions change with parallax (anamorphic alignment)
- [Claude (STARFRAME) review] The wall shadow matches the fragment silhouettes; no warping or flicker

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 86%, code / template render 3%, AI-generated video 3% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 33% flat colour blocks, 95% of pixels use only 20 colours, 24% axis-aligned edges
  - Per-frame sharpness oscillates periodically (period 4 frames, correlation 0.58) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: 3D render: a video model gives an approximation (see the generation units); for precise multiple angles, model in 3D and render in Blender

</details>

### Metadata clues

- Encoder: `Lavf61.7.100`

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video
