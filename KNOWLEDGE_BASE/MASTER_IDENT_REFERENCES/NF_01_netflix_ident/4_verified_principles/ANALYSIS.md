# NF_01: how the colour strands are born, move and change (frame-by-frame study, 1 Dec 2026)

**Source.** The Director's phone recording of a YouTube upload titled "Netflix ID 2026" (registered in
`_private_study_media/README.md`, sha256 a421eb40…). Private study only. These frames never go into a deliverable, a
model input or anything published. Whether the upload is Netflix's own file or a re-edit is **not established**.

**Method.** Every frame was extracted with its timestamp (990 frames; 489 unique in the ident window, about 30 per
second). The ident plays sideways, so the frames were turned 90° upright and cropped to the 683×370 picture, which
drops the phone's home bar. Measurements were then taken on unique frames only.
- Tool: `3_measurements/nf_strands.py`, giving per-frame luma, lit share, a structure-tensor strand angle and
  coherence, the least-squares vanishing point of the strand lines, column-profile bar peaks, widths and drift, and
  hue by fifths of the width.
- Data and fits: `strands.json`, `fits.json`.
- Curves: `nf01_strand_curves.png`. The straight lines across gaps in that chart are plotting joins, not data.
- Sheets: `s1_birth.png` … `s4_hold.png`.

Times are seconds in the recording. τ is the time since the hairline appeared (3.07 s).

## The life of the strands in seven beats

| # | t (s) | τ (s) | What happens | Evidence |
|---|---|---|---|---|
| 1 | 3.07–4.20 | 0–1.13 | **One hairline.** A single thin red vertical line on black, at the centre (x 0.50 W), full height. It brightens from luma 100 to 150. | MEASURED: 1 peak in both test rows; width 0.32–0.36 % W (FWHM); hue 0–7°, saturation 0.6. OBSERVED: a faint dark-teal starfield behind it. |
| 2 | 3.45–5.80 | 0.4–2.7 | **The hairline splits into a fan.** Faint strands appear first near the top (τ 0.4–0.9), then spread out of the hairline as lines converging on a vanishing point above the frame. They are long, thin and saturated, and the bottom of the frame brightens. | MEASURED, row 0.85 H: span 0.3 % W → 34–73 % W (4.2–4.6 s) → 16–96 % W (5.6 s). Peaks 1 → 26 → 45. Near-white share ≈ 0. Hairline luma 150 → 74 as the fan takes over (4.2–5.0 s). |
| 3 | 5.87–7.0 | 2.8–3.9 | **The vanishing point crosses the frame.** It enters at the top (x 0.45 W), passes the centre (6.2 s: the radial "tunnel" frame), arcs down to the lower right (x 0.85, y 0.52 W, 6.8 s) and leaves through the right edge at 7.0 s. | MEASURED: VP inside the frame 5.87–6.99 s (1.12 s). Coherence 0.12–0.4 while radial. Lit share 0.42 → 0.70. |
| 4 | 7.37–9.63 | 4.3–6.6 | **Parallel strands turn to upright.** The lines are parallel and horizontal at 7.37 s, then turn to vertical with a strong ease-out. | MEASURED fit: angle = 90°·(1 − (1 − u)^2.25), u = (t − 7.37)/2.26 s (rms 1.1°). Peak rate ≈ 90°/s at the start; 5°/s in the last 0.5 s. Coherence 0.96–1.0. |
| 5 | 9.7–11.4 | 6.6–8.3 | **The wall.** Wall-to-wall upright bars. Their colours are sorted across the frame: red on the left, then pink/magenta, then violet/blue. Over the last 0.6 s the bars widen and soften (push-in or defocus). | MEASURED: peaks 27 → 56 (at 683 px); median width 0.5–0.85 % W, then 1.2–1.3 % W at 11.0–11.24 s with 19–22 peaks. Hue vs x Spearman −0.67 to −0.84. Lit columns lit along 86–99 % of their height. Near-white ≤ 0.8 % (6 % at 11.3 s only). Lateral drift ≈ 0. Brightest frame 11.24 s (luma 85). |
| 6 | 11.4–12.5 | 8.3–9.4 | **The wall gathers into the logo.** The outer bars cut to black within about 0.15 s. Two bundles are left at the letter's uprights (red group left, blue/white group right). The diagonal ribbon sweeps down between them (11.7–12.0 s). The bundles fade (12.0–12.3 s), the letter turns solid red (≈ 12.45 s), and dim background bars fade up (12.37–12.5 s). | MEASURED: lit share 0.70 (11.39) → 0.35 (11.54) → 0.18 (11.92) → 0.05 (12.21). OBSERVED: the sheets. |
| 7 | 12.5–≥19.0 | 9.4–≥15.9 | **The strands live on behind the logo.** 5–7 wide, soft upright bars (2–4 % W) in red, violet and blue, at background mean luma ≈ 9.6. They drift sideways and brighten and fade one at a time. The recording ends at 19.0 s, still in the hold, so the exit is not seen. | MEASURED: drift ≈ 1.6 % W/s (12.9–14.3 s), then ≈ 4–5 % W/s (15.7–18.2 s). Brightness changes of single bars over about 0.5–1 s (OBSERVED: the red bar at x 0.87, 15.7–16.5 s). |

## What makes the strands work (INFERRED from the measurements)
1. **One line becomes many.** The strands do not appear: they split out of a single line. The hairline is alone for
   about 1.1 s, and the bundle then opens over about 1.7 s. In 3D this reads as a bundle of parallel lines, collapsed
   into one and then spreading apart, seen in perspective.
2. **They are long.** Each strand runs edge to edge (86–99 % continuity), and they are thin (0.3–0.85 % W). They read
   as fibres of light, not as dashes or rain.
3. **The colour is sorted across the bundle.** Hue changes steadily from one side to the other (|ρ| 0.67–0.84), with
   a few accents of another colour. The cores stay saturated: they do not clip to white.
4. **The movement is the camera.** Nothing moves sideways in the wall (drift ≈ 0). Everything is the view turning:
   - down the bundle (the vanishing point crosses the frame in 1.1 s);
   - then off it, so the lines become parallel;
   - then a roll, which turns them 90° with an ease-out (p 2.25, 2.26 s).
5. **The wall is held, then pushed.** It holds for about 1.1 s at its finest, then pushes in (widths ×2 in about
   0.4 s) at its brightest just before the change.
6. **The strands become the logo's strokes.** The wall narrows to the strokes. The groups of colour are the strokes'
   material until they turn solid.
7. **The strands stay alive after the logo lands.** They stay behind it, dim and defocused, drifting slowly. The hold
   is alive, not black.

## Not established
- The 3D set-up: whether the camera turns or the strands move. The image is consistent with a camera turning over a
  static bundle.
- The sound. The recording has audio, but it was not analysed.
- The exit after 19.0 s.
- Whether this upload is the official file. The YouTube player may have rescaled and re-timed it, since the
  recording runs at about 30 unique frames per second.
