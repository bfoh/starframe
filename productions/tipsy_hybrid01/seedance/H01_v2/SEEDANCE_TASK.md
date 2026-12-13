# Seedance task plan: OFFICIAL TIPSY TV Hybrid Pilot 01, shot H01 (5 s sculptural lock-up)

**Not submitted. No paid generation is authorised.** Each mode below is the exact argument set a later `seedance_create_video` call would receive, checked against our connection (`seedance_caps.py`).

- Kit: `/Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/kit/H01_v2` (DRAFT: not approved by the Director; not for submission)
- Model: `dreamina-seedance-2-5-260628` (our connection's default)
- Recommended mode: **B1**

## Shot
- Purpose: A monumental reveal of the word TIPSY: five white sculptural letters on a dark polished plaza at blue hour; the camera discovers them from the foot of the T and settles on the frontal lock-up.
- Duration: 5 s at 24 fps (720p, 16:9)
- Start composition: Low, close, looking up at the T: its white front, gold edge and red-lit side fill the right of frame; the next letters recede in steep perspective.
- End composition: Frontal, level view of the whole word TIPSY centred, about 60 percent of the frame width, its reflection on the plaza below, navy sky above.
- Lighting and atmosphere: Blue hour. A soft warm key from the front left lights the letter fronts; a red rim from behind left and a gold rim from behind right touch the letter sides; navy sky; restrained contrast; no bloom, no lens flares, no smoke.
- Physical movement: Only the camera moves: it starts low and close at the base of the T, arcs to the right and rises in one smooth continuous move, slows to a stop on the frontal view of the whole word and holds still for the last second. The letters never move.

## Which reference does what
- `04_camera_guide.mp4` (@Video 1, B1/B2): camera path, framing, timing, object positions.
- `03_hero.png` (@Image 1, B1/B2): intended light and material appearance.
- `01_opening.png` / `02_ending.png` (B3): exact first and last frames.
- `07_identity_reference.png`: NOT sent. Brand geometry is never given to the model to redraw; it is restored afterwards by compositing the exact Blender render (Phase 7).

## Must remain unchanged
- the five letters T I P S Y: their shapes, proportions, spacing, positions and count
- the warm-white letter fronts, graphite sides and gold bevel edges
- the camera path, framing and timing of the guide video, frame for frame
- the final frontal framing of the word, centred

## Seedance may enhance
- the sky: a richer blue-hour sky with soft, slow high cloud and a faint warm glow low on the horizon behind the word
- the plaza: real polished dark stone with subtle veining and wet-looking reflections
- gentle low ground haze far behind the letters
- fine film-like light quality and soft atmospheric depth

## Forbidden distortions
- redesigning, re-lettering, adding or removing letters
- changing letter proportions, spacing or colours
- adding any text, logo, sign or symbol
- warping, melting, bending or morphing the letters
- people, vehicles or animals
- cuts or scene changes
- changing the camera path or speed
- bloom, lens flares, smoke or particles

## Modes, validation and cost

| Mode | Input shape | Errors | Warnings | Tokens | USD (estimate) |
|---|---|---|---|---|---|
| B1 | edit guide video + hero image | 1 | 0 | 217,800 | 1.39 |
| B2 | reference video + hero image | 1 | 0 | 217,800 | 1.39 |
| B3 | first + last frame | 0 | 0 | 108,900 | 1.17 |

Cost basis: tokens = W x H x (24 x seconds + 1) / 1024 (MEASURED on this account's own task records); USD rates are UNVERIFIED third-party figures (see docs/SEEDANCE_CAPABILITY_REPORT.md). Confirm on the BytePlus bill.

### B1: edit guide video + hero image

Prompt:

> Edit @Video 1. Replace its plain preview surfaces and empty sky with a finished cinematic look: the sky: a richer blue-hour sky with soft, slow high cloud and a faint warm glow low on the horizon behind the word; the plaza: real polished dark stone with subtle veining and wet-looking reflections; gentle low ground haze far behind the letters; fine film-like light quality and soft atmospheric depth. Use @Image 1 only as the look reference for light and material. Keep exactly as in @Video 1: the five letters T I P S Y: their shapes, proportions, spacing, positions and count; the warm-white letter fronts, graphite sides and gold bevel edges; the camera path, framing and timing of the guide video, frame for frame; the final frontal framing of the word, centred. Keep the camera path, framing, timing and every object's position identical to @Video 1, frame for frame. Lighting and atmosphere: Blue hour. A soft warm key from the front left lights the letter fronts; a red rim from behind left and a gold rim from behind right touch the letter sides; navy sky; restrained contrast; no bloom, no lens flares, no smoke.. Motion: Only the camera moves: it starts low and close at the base of the T, arcs to the right and rises in one smooth continuous move, slows to a stop on the frontal view of the whole word and holds still for the last second. The letters never move.. Do not: redesigning, re-lettering, adding or removing letters; changing letter proportions, spacing or colours; adding any text, logo, sign or symbol; warping, melting, bending or morphing the letters; people, vehicles or animals; cuts or scene changes; changing the camera path or speed; bloom, lens flares, smoke or particles.

- ERROR: reference video /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/kit/H01_v2/04_camera_guide.mp4 is a local file: our connection takes only a public https URL or asset:// ID (hosting it = sending client material outside: Director decision)

### B2: reference video + hero image

Prompt:

> A monumental reveal of the word TIPSY: five white sculptural letters on a dark polished plaza at blue hour; the camera discovers them from the foot of the T and settles on the frontal lock-up. Follow the camera movement of @Video 1 exactly: same path, speed, framing and timing. @Image 1 shows the intended appearance. 5 seconds, one continuous shot, no cuts. Start: Low, close, looking up at the T: its white front, gold edge and red-lit side fill the right of frame; the next letters recede in steep perspective. End: Frontal, level view of the whole word TIPSY centred, about 60 percent of the frame width, its reflection on the plaza below, navy sky above. Keep unchanged: the five letters T I P S Y: their shapes, proportions, spacing, positions and count; the warm-white letter fronts, graphite sides and gold bevel edges; the camera path, framing and timing of the guide video, frame for frame; the final frontal framing of the word, centred. You may enhance: the sky: a richer blue-hour sky with soft, slow high cloud and a faint warm glow low on the horizon behind the word; the plaza: real polished dark stone with subtle veining and wet-looking reflections; gentle low ground haze far behind the letters; fine film-like light quality and soft atmospheric depth. Lighting and atmosphere: Blue hour. A soft warm key from the front left lights the letter fronts; a red rim from behind left and a gold rim from behind right touch the letter sides; navy sky; restrained contrast; no bloom, no lens flares, no smoke.. Motion: Only the camera moves: it starts low and close at the base of the T, arcs to the right and rises in one smooth continuous move, slows to a stop on the frontal view of the whole word and holds still for the last second. The letters never move.. Do not: redesigning, re-lettering, adding or removing letters; changing letter proportions, spacing or colours; adding any text, logo, sign or symbol; warping, melting, bending or morphing the letters; people, vehicles or animals; cuts or scene changes; changing the camera path or speed; bloom, lens flares, smoke or particles.

- ERROR: reference video /Users/ebenezerbarning/Desktop/STARFRAME/productions/tipsy_hybrid01/kit/H01_v2/04_camera_guide.mp4 is a local file: our connection takes only a public https URL or asset:// ID (hosting it = sending client material outside: Director decision)

### B3: first + last frame

Prompt:

> A monumental reveal of the word TIPSY: five white sculptural letters on a dark polished plaza at blue hour; the camera discovers them from the foot of the T and settles on the frontal lock-up. 5 seconds, one continuous shot, no cuts. The video starts exactly on the first frame image and ends exactly on the last frame image. Camera: Only the camera moves: it starts low and close at the base of the T, arcs to the right and rises in one smooth continuous move, slows to a stop on the frontal view of the whole word and holds still for the last second. The letters never move. Start: Low, close, looking up at the T: its white front, gold edge and red-lit side fill the right of frame; the next letters recede in steep perspective. End: Frontal, level view of the whole word TIPSY centred, about 60 percent of the frame width, its reflection on the plaza below, navy sky above. Keep unchanged: the five letters T I P S Y: their shapes, proportions, spacing, positions and count; the warm-white letter fronts, graphite sides and gold bevel edges; the camera path, framing and timing of the guide video, frame for frame; the final frontal framing of the word, centred. You may enhance: the sky: a richer blue-hour sky with soft, slow high cloud and a faint warm glow low on the horizon behind the word; the plaza: real polished dark stone with subtle veining and wet-looking reflections; gentle low ground haze far behind the letters; fine film-like light quality and soft atmospheric depth. Lighting and atmosphere: Blue hour. A soft warm key from the front left lights the letter fronts; a red rim from behind left and a gold rim from behind right touch the letter sides; navy sky; restrained contrast; no bloom, no lens flares, no smoke.. Do not: redesigning, re-lettering, adding or removing letters; changing letter proportions, spacing or colours; adding any text, logo, sign or symbol; warping, melting, bending or morphing the letters; people, vehicles or animals; cuts or scene changes; changing the camera path or speed; bloom, lens flares, smoke or particles.


## Director approval checkpoint

Submission needs, in the Director's own words: the mode, the maximum spend, how (and whether) the guide video may be hosted for B1/B2, and approval of the kit. Then: `python3 tools/authorize_paid.py add --tool mcp__byteplus-seedance__seedance_create_video --quote "..." --source "..."`.
One task at a time; no automatic retries or batches.
