---
videomd: 1
part: remake
tokens: 1009
---

## Remake plan

### Step by step

This is a 3D / animation. Do the steps in this order; the detail for each is in the matching subsection below.

1. **Write the content**: write yours in the same 3 steps as the original (narrative line under “Content and structure”)
2. **Generate**: 1 call (14 s), several shots each. Each shot gets one source frame for composition (subtitles erased, in `remake/refs/`), the swapped-in people, animals and products get reference images, and the prompt lists the shots in order
3. **Adapt the prompts to your model**: the prompts in this report are generic, and every model reads them differently (how shots are split, how references are addressed, how dialogue is written). Before generating, rewrite them following the official prompt guide of the model you actually use, or have the agent refine them with that model's prompting skill; notes for MiniMax H3 / H3 Max at the top of “AI generation”
4. **Edit**: follow the order and lengths in the shot list; the original has 3 shots at 4.7s each; 1 transitions under “Edit”
5. **Subtitles and styled text**: timing and style under “Packaging layer”
6. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**2 3D render shots + 1 AI video shot → 1 generation unit, 1 MiniMax H3 / H3 Max call**

### Generation units

| Part | Shots | Time | Length | Prepare |
|---|---|---|---|---|
| G1 | #1–#3 | 0.0–14.1s | 14.1s | reference images |

**Why it is split this way**

- Grouping: consecutive shots share a call where they fit, ≤15s per call, ≤4 shots; a long stretch is cut at a scene change first
- Inputs: the model takes no reference video: one source frame per shot (subtitles erased) fixes composition, swapped-in things get their own images
- Audio: the model can generate action sound effects and ambience along with the picture
- Packaging: the title on the generated shots is post-production packaging: keep it out of the prompts (erased from source references) and lay it back on from the packaging timeline after generation

**G1 · shots #1–#3 · 14.1s**

- reference images: source frames of shots #1、#2、#3 (subtitles erased)

Draft prompt (generic; rewrite it in MiniMax H3 / H3 Max's format into remake/prompts.json before generating):

```text
Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. 1600:602; soft frontal light (flat light), soft light (wide lit-to-shadow ramp), neutral (about 5000K), background clearly blurred (shallow depth of field / portrait mode). No subtitles, captions or watermarks in the picture.
Shot 1 (from 0.0s): Fade up from black (first frame dark) into a magic-hour aerial over a studio backlot below hills; low sun in the frame, upper right. The camera flies laterally past a large foreground water tower that enters from frame left (about 1.0 s), crosses to centre (about 2.5 s) and passes right; the tower carries the studio emblem. From about 3.5 s a dark gold surface enters from frame left in the near foreground. (composition: @图片1)
Shot 2 (from 3.7s): The foreground gold surface (the emblem's side) fills the frame and carries a warm reflection of the sunlit lot and hills; a prismatic (rainbow) lens flare blooms over it around 4.3-4.5 s. Acts as a wipe from the place to the mark. (composition: @图片2)
Shot 3 (from 4.5s): Macro passes over gold extrusions and deep bevels against a blue sky with white clouds (about 4.75-5.75 s); the camera pulls back and swings round from a low three-quarter angle; partial sash lettering becomes readable (about 5.5-7 s); the whole emblem reads from about 7.5 s, slightly cropped; it settles centred and frontal, small in frame, with a flat tagline below (first OCR detection 9.5 s); slow settling motion continues to the end (14.08 s). (composition: @图片3)
```
