# V26 tint test (v06 scene, camera B, 320×180, f346–347)

The question: what turns the glow beside the exit hairline green-cyan in v06? At f346 the glow px (luma 20–100) average
RGB (31, 39, 28), and px next to the white line read like (195, 253, 248). Both critics saw it, in v05 and in v06.

Three diagnostic renders of `v06/blocking_a.blend` (`tint_test.py`, `tint_test2.py`, `tint_test3.py`). Px "G>R+5" are
px with luma > 10 whose green exceeds red by more than 5 levels. All MEASURED.

| Render | Glow px (luma 20–100) | Glow RGB | G>R+5 px |
|---|---|---|---|
| f346 as delivered | 1193 | (31, 39, 28) | 921 |
| f346, compositor Glare muted | 31 | (48, 49, 43) | 39 |
| f346, glare muted, only HairU visible | — | edges (116, 110, 98) | 12 |
| f346, glare muted, pieces hidden | — | edges (116, 110, 98) | 12 |
| f346, glare muted, HairU hidden | nothing lit | — | 0 |
| f346, **denoiser off** | 312 | **(33, 29, 22)** | **0** |
| f347, **denoiser off** | 288 | (33, 29, 22) | 0 |
| f346, denoiser on, **pieces' specular 0** | 224 | (40, 35, 27) | **11** |
| f347, denoiser on, pieces' specular 0 | 163 | (42, 35, 29) | 12 |

**Cause, VERIFIED (it was reproduced and removed).** The green is made by the denoiser, not by the glare or the
hairline's colour.
- The blocking stage renders 4 samples with OpenImageDenoise (RGB + albedo + normal).
- Next to the hairline (warm white #FFF4E2 at strength 3) are the dark, glossy pieces: black base colour and specular
  0.35, because their exit wipe has ended.
- **With the denoiser off**, the glow is warm and no px is greener than red.
- **With the pieces' specular at 0**, 11–12 px remain, against 921.
- **The glare** then spreads the denoised colour: 31 glow px without it, 1193 with it.

Part 1's `nohair` and `nocut` variants are not valid tests: `hide_render` is keyed, so setting it by hand was undone
at render time. Part 2 removes the keyed visibility first.

**v07 fix (V26):** the pieces' specular goes to 0 from f340, once their exit wipe is done (`PIECE_SPEC_OFF`). The
denoiser stays on, because it is part of the blocking stage preset. At look-dev, with more samples, this should be
measured again.
