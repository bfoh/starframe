---
videomd: 1
part: timeline
shots: 1
tokens: 224
---

# Timeline

One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
`story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).

```videomd-timeline
#01 0.0-8.0 | story set the scene, Physical scale is felt through a … | seen Eye-height view of a 38 m stone monolith on a stepped podium… | camera smooth move | made~ 3D render 94% · runner-up code / template render 4% | material~ rendered by the creator | remake AI generation / 3D render · G1
```
