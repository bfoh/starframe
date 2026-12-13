---
videomd: 1
name: recon
description: 'Establish a real, detailed, sunlit place before showing the mark; Carry the place into the mark through a reflection: the world becomes the logo''s surface; Abstract metal close-ups resolve into the complete mark, which settles into a calm centred hold Made with (inferred): 3D render 94%, AI-generated video 6%'
source:
  file: recon.mp4
  sha256: 7241af4c8ecf92126e1d21f2a08daa747c69503966ab1c186c1649f983be5e32
  duration: 14.083
  size: 1600x602
  fps: 24.0
  aspect: 1600:602
shots: 3
lang: en
made_mix:
  cg_3d: 0.9409
  ai_video: 0.0591
confidence: 0.671
readers:
- tools
- agent
open_questions: 0
generator:
  name: rea-video
  version: 0.1.0
---

# recon.mp4

**Verdict** (inferred): Mixed production: 3D render 94% + AI-generated video 6%; overlays: text labels, subtitles (composited in code / an editor); packaging: title ×1
**Narrative**: #01 set the scene → #02 turn → #03 deliver the conclusion
**Made with** (inferred, by duration): 3D render 94%, AI-generated video 6%
**Remake**: 2 3D render shots + 1 AI video shot → 1 generation unit, 1 MiniMax H3 / H3 Max call

## Next steps

- Remake: Capsule Cinema does the generation, assembly and checks. `rea-video remake <this dir>` hands over to it, does what can be done automatically and keeps the original elsewhere; `remake/status.md` says per shot what is left. Add incoming clips to `remake/mine.json` and run it again
- AI shots: prompts are in the generation units of `video/remake.md`; for automatic generation use Capsule Cinema: `scripts/remake_reference.py prepare <this dir>`, then `run <jobs.json> --dry-run` (paid: ask the user first)

## Open questions

- None

## Map

Read this page first; for detail, open only the file you need. Each line is `path | ~tokens | what is in it · when to read it`; paths are relative to this directory.

```videomd-map
video/timeline.md | 398 | Timeline: one line per shot · what a stretch says, which shots need review, how a shot was made
video/moments.md | 47 | Special moments · reveals, twists, climaxes, goofs: times, key frames, clips
video/content.md | 208 | Content and structure · what it says, the narrative line, structure, the script
video/cast.md | 157 | Cast, scenes and props · reference images for characters, first-frame prompts
video/sound.md | 18 | Sound · voice, music, sound effects, beats and sources
video/rhythm.md | 274 | Rhythm and key frames · when cuts and transitions happen, shot lengths, the change curve, key frames of each shot
video/look.md | 698 | Camera, lighting and editing · for filmed shots: framing, camera, lighting, kit
video/packaging.md | 130 | Packaging · subtitles, styled text, stickers, picture-in-picture: timing and style
video/remake.md | 1021 | Remake plan · generation units, shoots, code builds, real material to collect, acting and emotion
video/shots/*.md | 741 | Per-shot detail, tokens per file on average · checking one shot: what is seen, the inference and its basis, prompts, frames
breakdown.json | 17627 | Full raw data · for programs; a model rarely needs it
shots/ | - | contact sheet, first and last frame of each shot · checking by eye
storyboard.jpg | - | storyboard of the whole video · the whole video at a glance
packaging/ | - | subtitle files, packaging timeline, sticker frames · remaking subtitles and packaging
```

## How to read

- One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
- `story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
- Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).
- What is “seen” can be checked against the frames; what is “inferred” is the tools' and image readers' judgement, with the basis in each shot file. When they disagree, trust the frames.
