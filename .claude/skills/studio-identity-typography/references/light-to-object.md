# Recipe: light-to-object transformation (supplement Skill 4)

Status: **proof_rendered** on the HOME MADE gold reel (c4 v1–v4; v4 is the current proof). Not approved,
not production-ready: the v4 normal-speed review by the Director is outstanding.

## Intent
Projected light becomes a solid metallic object, and the change is SEEN: no flash,
no white-out, no cut hidden in a bright frame (the HOME MADE audit criticism).

## Phases (`scripts/light_to_object.py`, all values per-frame tracks in `FX`)
1. **Beam**: a projector spot from outside the frame. Its haze cone's front grows to the
   object (frames 1–56, ease_out_cubic).
2. **Light form**: where the beam reaches the object, the object appears as translucent
   emission (light 30–60).
3. **Forming edge**: a bounded emissive band sweeps along the beam direction and leaves
   gold behind. The solid SHARE follows ease_in_out_sine over 62–146, mapped through
   the object's area CDF (`area_cdf`, `front_for_fraction`), so equal time gives equal
   area. Without it, 5→95 % happened in 1.375 s; with it, 2.5 s.
4. **Spend** (`timing=spent`, default since v3): the beam is spent INTO the gold. Spot =
   rise × (1 − share²), haze density = 1 − share. End 208, hold 150–208 (TX-HOLD 1.58 s).
5. **Light the gold as it forms** (v4, `--opt studio=follow --opt rig_volume=split`): the studio
   follows the solid share (0.15 + 0.85 × share). Each rig light is split in two: a haze-only copy on
   the old timing (it IS the visible beam; see Failures) and a surface-only original that never
   scatters in the haze.

## Look
Final gold (flat faces facing the lens mirror what is behind the camera): Skill 5
`title_light_rig` with ring 50 W, card 0.2, glint 2 W, no pool
(`--opt look=rig --opt card_strength=0.2 --opt pool=0 --opt ring=50 --opt glint=2`).
MEASURED on the last frame: CLIP 0, HIGHLIGHTS 0.277, FORM 0.608, HUE 46.9°, SAT 0.434.
v1's metal_studio + 60 W card failed HIGHLIGHTS 0.627 and FORM 0.29.
VERIFIED: glint power governs a flat face's highlight share (0 / 2 / 10 W → 0.0035 / 0.277 / 0.69).

## Prove it
```
python3 ../cinematic-lighting-vfx/scripts/sequence_light_qc.py OUT/frames --out OUT/qc_sequence_light --mask OUT/final_mask_stage.png
python3 scripts/transform_qc.py OUT/frames OUT/track.json --mask OUT/final_mask_stage.png --out OUT/qc_transform
python3 scripts/trace_ref.py LOGO.json --glyphs 9,8,14 --box BOX --res 1600x900 --out REF.png
python3 scripts/silhouette_compare.py REF.png OUT/final_mask.png --out OUT/qc_silhouette
python3 ../cinematic-lighting-vfx/scripts/light_qc.py OUT/frames/f0188.png --mask OUT/final_mask_stage.png --gold --out OUT/qc_light
```
MEASURED c4 v1: TX-DURATION 2.5 s, WHITEOUT 0.0003, FLASH-SUBJECT 0.034, HOLD 1.5 s, all PASS.
The negative control (`--opt variant=flash`: change inside a 2-frame flash) FAILS DURATION,
WHITEOUT, FLASH-SUBJECT (0.203) and HOLD. The frame-wide TX-FLASH alone missed it (0.026),
because the reel fills only 4.5 % of the frame.

MEASURED c4 v4 (motion 480x270, 208 frames): transform 7/7 PASS (FLASH-SUBJECT 0.052); gold f208
all PASS (CLIP 0, HIGHLIGHTS 0.268, FORM 0.616, SEP 0.508, HUE 47.1°, SAT 0.441); SEQ-CLIP 0.0007; halo
(ring 3–40 px round the reel) peak after f100 0.062 (v2 0.220); reel mean luma never below 0.524 after
f100 (v3 0.320). Cost 3.79 s/frame median, concurrent with other renders.

## Failures met and fixed (lessons library)
- **v2: the beam swelled while the gold formed** (critic). The studio rise lit the dense haze. A/B at
  f126 with the studio held: halo 0.085 instead of 0.215. Fix v3: spend the beam, studio after.
- **v3: "light draining off the reel"** (critic): the gold half lit at studio 0.15 beside a white light-form
  at emission 3.0. Look test F (rig invisible to volume) showed the cause: f30 halo 0.060 → 0.003. The
  visible beam had been the RIG scattering in the haze, so the rig could not rise without swelling it.
  Fix v4: split the rig (haze copies + surface originals) and let the studio follow the share.
- A day of halo numbers was measured on a 15-pixel mask (alpha read as RGB): corrected in place;
  `sequence_light_qc --mask` now reads the mask as light_qc does and checks its area.
- The face card's emission is a linked input: `fx.key_socket` on it is a no-op, so the card never followed
  the studio in v1–v4 (it stayed at full). `looks.keyable_input` fixes this for new scenes. It is not yet
  applied here, because that would change the v4 look.

## Open
- Silhouette boundary p95 0.513 px narrowly fails (IoU 0.990 passes). This is a geometry comparison,
  unchanged since v2, and not a lighting effect.
- v3 critic, still to be checked against v4: the reel reads tonally inverted inside the beam
  f22–32, then switches to cream in about 3 frames (f32–35); the beam head rests about 20 px past the reel.
- TX-FLASH-SUBJECT limit 0.08 is calibrated on one good/bad pair.
- The beam, edge colour and timing are the Director's call at normal speed.
