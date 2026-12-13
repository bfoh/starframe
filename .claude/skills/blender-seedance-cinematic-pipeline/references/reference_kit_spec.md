# Standard per-shot reference kit (v1, 22 Nov 2026)

One folder per shot and version: `productions/X/kit/<shot>_v<N>/`. It is never overwritten; `build_kit.py` refuses
a non-empty folder.

| File | Phase 5 item | Content | Class |
|---|---|---|---|
| `01_opening.png` | 1 opening image | first frame; a look-dev still if one exists, else the beauty frame | composite |
| `02_ending.png` | 2 ending image | last frame (the lock-up) | composite |
| `03_hero.png` | 3 cinematic hero image | the chosen hero frame, look-dev quality | composite |
| `04_camera_guide.mp4` | 4 camera-motion guide | beauty sequence, H.264 yuv420p, CRF 16, BT.709 tagged, plan fps | composite |
| `05_beauty_pass.mp4` | 5 basic beauty pass | same frames, CRF 8 (near-lossless review copy; the PNG source is recorded) | composite |
| `06_masks/identity/` | 6 masks | identity-critical pixels (letter/emblem fronts incl. front rim bevel), one PNG per frame | identity-critical |
| `06_masks/letters/` | 6 masks | whole brand objects (fronts + sides + bevels) | creative |
| `06_masks/set/` | 6 masks | floor / set surfaces | environmental |
| depth (by path) | 6 depth | 16-bit linear depth PNGs; near/far in `manifest.json` | — |
| `07_identity_reference.png` | 7 authoritative logo reference | the exact identity mask at the ending frame in the brand colours; plus the source asset's path and sha256 | identity-critical |
| `manifest.json` | — | every file's sha256, size, frames and fps; colour management; rights; source folders; status | — |
| `KIT_CHECK.md`, `kit_check.json` | — | measured consistency checks | — |

## Consistency rules (checked by `build_kit.py`)
| Check | Rule |
|---|---|
| KIT-SIZE-CONSISTENT | every image, video and mask the same W x H |
| KIT-ASPECT | 16:9 |
| KIT-FPS / KIT-FRAMES | plan fps; every pass covers the plan's frame range |
| KIT-COLOR | view transform recorded from the scene; videos tagged BT.709 |
| KIT-SEEDANCE-VIDEO | the guide is usable as a Seedance reference or edit video: ≥ 407,696 px, 24–60 fps, 4–30 s, ≤ 200 MB |
| KIT-SEEDANCE-IMAGE | 300–6000 px per side, ≤ 30 MB |
| KIT-IDENTITY-MASK / -SOURCE | identity present at the lock-up; the authoritative asset recorded by sha256 |
| KIT-RIGHTS | owner, source and usage for all three classes |
| KIT-STATUS | DRAFT until the Director's approval is recorded |

## ID render convention (Blender side)
- Flat emission, no motion blur, Standard view transform:
  - letter/emblem fronts R = 40·(i+1);
  - other faces of the same objects G = 40·(i+1);
  - floor/set B = 128;
  - sky black.
- The depth pass goes from the same render through a Map Range to a 16-bit PNG.
- The reference implementation is `productions/tipsy_hybrid01/scripts/h01_scene.py --look id`.

## Size
- Render the kit at the generation size: 1280x720 for 720p 16:9 (854x480 for 480p).
- 854x480 is only just above Seedance's minimum for a reference video.
- 480x270 motion proofs are too small to send.
