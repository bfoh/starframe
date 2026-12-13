---
videomd: 1
part: timeline
shots: 3
tokens: 384
---

# Timeline

One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
`story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).

```videomd-timeline
#01 0.0-3.7 | story set the scene, Establish a real, detailed, sunli… | seen Fade up from black (first frame dark) into a magic-hour aeri… | camera smooth move | overlay subtitle, text | made~ 3D render 67% · runner-up AI-generated video 12% | material~ rendered by the creator | remake AI generation / 3D render · G1
#02 3.7-4.5 | story turn, Carry the place into the mark through a re… | seen The foreground gold surface (the emblem's side) fills the fr… | camera static | transition wipe 0.4s | made~ AI-generated video 74% · runner-up 3D render 15% | material~ AI-generated | remake AI generation · G1
#03 4.5-14.1 | story deliver the conclusion, Abstract metal close-ups… | seen Macro passes over gold extrusions and deep bevels against a … | camera smooth move | overlay subtitle | made~ 3D render 66% · runner-up AI-generated video 16% | material~ rendered by the creator | remake AI generation / 3D render · G1
```
