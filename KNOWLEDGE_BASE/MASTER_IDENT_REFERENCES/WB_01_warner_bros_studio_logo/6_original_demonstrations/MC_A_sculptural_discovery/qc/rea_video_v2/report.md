# How this video was made: motion_eevee_v2.mp4

**In one line**: The object is discovered through light before it is seen whole
**How it was made**: Mixed production: 3D render 100%

- 0:06 · horizontal 16:9 · 1 shots, 6.0s each on average
- Confidence 92%, based on: tool measurements + AI assistant reviewed 1 shots

<!--mix-->

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: A bronze stepped medallion in a black void: thin warm glints on its terrace edges light one by one from the outside in as a strip light turns

## At a glance: picture, packaging, sound

Any short video splits into three layers: the picture, what is laid on top of it (subtitles, styled text, stickers), and the sound. Remake it one layer at a time.

| Layer | In this video | How to make it | Detail |
|---|---|---|---|
| **Picture** (base) | 3D render 1 shot | AI in 1 generation | “Remake it yourself” |
| **Packaging** (on top) | text | add in the editor: subtitles, styled text and stickers by the timeline | “Packaging layer” |
| **Sound** | silent | — | “Sound” |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–6.0s | #1 | — | The object is discovered through light before it is seen whole |

## Shot list

| # | Frame | Time | What it says | Picture | Camera |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 6.0s | The object is discovered through light before it is seen who… | A bronze stepped medallion in a black void: thin warm glints… | smooth move |

## Cast, scenes and props

- No cast extracted this time (needs AI image reading)

## Camera and lighting

- Framing: shot size medium close-up 100%; subject is the in-focus region (no face; shot size is an estimate)
- Camera: moving camera (gimbal / handheld pan) 100%; typical move pull-out
- Lighting: CG lighting (not a shooting plan); see the masterclass README for the light design (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); high saturation, low contrast, normal blacks, overall neutral

<details class="ref"><summary>Per-item measurements and image readings (6)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | medium close-up | measured |
| Camera | camera support | moving camera (gimbal / handheld pan) | measured |
| Lighting | soft / hard | medium-soft | measured |
| Lighting | colour temperature | neutral (about 5000K) | measured |
| Lighting | overall lighting | CG lighting (not a shooting plan); see the masterclass README for the light design | agent review |
| Grade | colour grade | natural (close to the original colours) | measured |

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
2. **Generate**: 1 call (6 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
3. **Adapt the prompts to your model**: the prompts in this report are generic, and every model reads them differently (how shots are split, how references are addressed, how dialogue is written). Before generating, rewrite them following the official prompt guide of the model you actually use, or have the agent refine them with that model's prompting skill; notes for MiniMax H3 / H3 Max at the top of “AI generation”
4. **Edit**: follow the order and lengths in the shot list; the original is a single 6 s take
5. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

### AI generation

**1 generation, 6 s in total**

> ⚠️ G1: the prompts are still generic drafts. Rewrite them in MiniMax H3 / H3 Max's official format (or have the agent write them with that model's prompting skill) into `remake/prompts.json`, numbering images in the unit's reference order; `rea-video plan` then checks the format.

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1 | 0.0–6.0s | 6.0s | reference images |

<details class="ref"><summary>Why it is split this way</summary>

- Grouping: consecutive shots share a call where they fit, ≤15s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model takes no reference video: one source frame per shot (subtitles erased) fixes composition, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture

</details>

<details><summary>G1 · shots #1 · 6.0s</summary>

- reference images: source frames of shots #1 (subtitles erased)

Draft prompt (generic; rewrite it in MiniMax H3 / H3 Max's format into remake/prompts.json before generating):

```text
Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, neutral (about 5000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
A bronze stepped medallion in a black void: thin warm glints on its terrace edges light one by one from the outside in as a strip light turns; the camera drifts back from 1.8 m to a three-quarter view of the whole turned form on a stone cradle. (composition: @图片1)
```

</details>

### Edit

- Cut in the order and lengths of the shot list
- Approach: One continuous shot, no cuts
- Rhythm: 0.0 cuts per minute, 6.0s average shot; no live-action shots

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:06.000 · 3D render + code / editor overlays (text labels)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: A bronze stepped medallion in a black void: thin warm glints on its terrace edges light one by one from the outside in as a strip light turns; the camera drifts back from 1.8 m to a three-quarter view of the whole turned form on a stone cradle.
- Camera / lighting: medium close-up; moving camera (gimbal / handheld pan); night / low-light ambient, no dedicated fill; key light frame left, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); medium-soft
- Text track (text/middle): O
- Text track (text/middle): (C
- [Claude (STARFRAME) review] Known provenance: rendered by STARFRAME in Blender 3.6 EEVEE from scripts/academy_mc.py (scene .blend and per-frame camera track saved beside the proof)
- [Claude (STARFRAME) review] Rigid geometry and stable specular glints that slide along bevels consistently with one moving light
- [Claude (STARFRAME) review] Lathe-ring bump detail stays locked to the surface during the camera move

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: 3D render 78%, code / template render 10%, 2D animation 3% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - On a dark ground the lit part is almost all fine dots / thin lines (only 20% of lit pixels shade gently, 9 bright peaks per 100 lit pixels): particle / point-cloud / wireframe graphics, not a shaded photo, 3D surface or AI picture
  - Rendered texture: 63% flat colour blocks, 95% of pixels use only 9 colours, 19% axis-aligned edges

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
