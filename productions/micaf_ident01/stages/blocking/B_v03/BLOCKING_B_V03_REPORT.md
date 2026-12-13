# MICAF ident 01, Direction B "The gradient opens": blocking motion test v03

4 Dec 2026. After v02, to "Build a B v03 that opens the window at mid size with a darker tunnel mouth?" the Director
said: **"Yes, build v03"**.

This is a blocking proof, not look-dev. Nothing here is approved. Critic notes are evidence, not approval.

v03 keeps v02's build, panes, palette and forward landing (D-B6 is still open). It implements the four v02 proposals.
Five proof rounds before the full render changed two of them, and added one new element, the window frame (below).

## What was delivered
- **Video:** `blocking_B_v03.mp4`.
  - 15.0 s, 360 frames at 24 fps, 432×180 (2.40:1), H.264 yuv420p, silent, 368 KB.
  - sha256 `b8af8605…1aeb971e`.
  - Rendered with Cycles CPU (blocking stage: 4 samples + OIDN), Standard view, under `nice -n 19`.
  - The full render took 256 s (median 0.55 s per frame).
- **Side by side with v02:** `review/compare.mp4` (sha256 `93bc949d…44f7c077`).
- **Script:** `../../../scripts/blocking_b3.py`. It is a new file, so v02 (`blocking_b2.py`) stays reproducible.
  `--profile` prints the camera profile, the window frames and the rim check without building the scene.
- **Scene:** `blocking_b3.blend`.
- **Measurements:** `qc/`.
  - `qc_b_v03.sh` re-runs the encode, camera, picture, media and review-pack checks.
  - `qc_frame_change.py` compares v01, v02 and v03 for change, black share and colour.
  - `qc_v03_aims.py` measures the four aims on the frames (window, inside, far M, hand-over), into `qc/v03_aims.json`.
  - `qc/identity/` holds the lock-up masks and silhouette compares.
  - `qc/occlusion/` holds the test renders of the far M behind the window frame.
- **Review pack:** `review/` (review.mp4, every-frame strips, CRITIC_BRIEF.md, DIRECTOR_REVIEW.md) and the critic's
  notes in `review/critic_1.md`.
- **Proofs:** `proof1/` to `proof5/` (key frames of each round, each with its log). `proof5_bad/` holds frames rendered
  with the faulty first rim (see the lessons); they were never judged.

## What changed from v02, and why (all PROPOSALS)
| v02 problem (CONFIRMED) | v03 change |
|---|---|
| **The M does not turn into a window.** MEASURED in v02: the whole outline was in frame only to f76, with the face still 0.66 opaque; the inside showed the face's own colours. | **1. Open at mid size, slowly.** The push eases to 0.7 m/s by 2.3 s and holds it. The face dissolves while the camera goes from 2.8 m to 2.15 m (f56–78), with the M at 43 → 56 % of the picture height. The camera then accelerates to 2.2 m/s by 4.5 s.<br>**2. A dark mouth.** The tube's wall is unlit for its first 3 m and lights up between 3 and 5 m in. Panes start 2.0 m in, their density rising over the next 2.5 m.<br>**New element, the window frame:** a band of the face 14 px of the traced logo wide (2.5 cm, 2.8 % of the M's width) along the M's outline stays lit while the rest dissolves. Without it, proof 4 lost the outline: a dark inside on the black matte has no edge. |
| **The far M is a speck** (2.9–3.5 % of the width until f124). It was landing on the 135 mm lock-up camera 13 m away. | **3. A nearer target, one lens.** The camera keeps one 30 mm lens and lands on the lock-up camera's 30 mm equivalent: 2.89 m from the mark instead of 13.01 m at 135 mm, the same picture of the front plane. The far M is then only 11.3 m away when the window opens.<br>The landing M and the type are made thin (9 mm and 3 mm deep; v02 60 mm and 12 mm), so their sides cannot show from the nearer camera. Their front faces are unchanged.<br>No pane may enter the corridor from the camera to the far M's outline (a separating-axis test, with a 5 cm margin). |
| **The move stops when the last panes go** (f176–185). | **4. Panes past the tube's end.** 29 of the 120 panes now lie beyond the tube's end, thinning towards 0.5 m short of the landing camera, so they pass while the camera decelerates. The wall's end is nearly hard (0.1 m; v02 3 m), since the soft end read as a fog-ellipse. |

The proof rounds that changed the design (frames in `proof1/` to `proof5/`):
- **Proof 1** (panes from 1.2 m in, wall lit from 2.5 m): the open M was filled edge to edge with panes. Only 5 panes
  lay past the tube's end, all out of frame by f188.
- **Proofs 2 and 3** (panes from 2.0 m; the wall lit by 2.5 m, then by 4 m): the open M still showed lit wall.
  MEASURED geometry: through the open M at f86 the wall shows only from 1.5 m in at the top and bottom, and 3.4 m in
  at the sides.
- **Proof 4** (wall dark to 3 m, lit by 5 m): the inside went dark, but the M's outline vanished from f80. Only a
  cloud of panes floated in black.
- **Proof 5** (the window frame added): the outline returns on every window frame (f72–98). This is what was rendered.

## The timeline (from `blocking_log.json`)
| Time | Frames | Beat |
|---|---|---|
| 0.06–1.02 s | f2–25 | The M is built, as in v02 (each piece slides 0.55 m and is fully lit at 8 % of its slide). |
| 1.02–1.9 s | f25–46 | Readable flat M on black, 38 % of the picture height. The push starts at 1.3 s but stays under 0.3 px per frame on the mark until 1.9 s. |
| 1.3–2.3 s | f32–55 | Minimum-jerk ramp to 0.7 m/s. |
| 2.3–3.3 s | f56–79 | 0.7 m/s held. The face dissolves (f56–78, 2.8 → 2.15 m); the window frame stays. The far M appears in a black pocket, 5.4–5.7 % of the width. |
| 2.8–4.0 s | f68–97 | **The whole outline is in frame with the face at alpha ≤ 0.5** (30 frames; the M at 49 → 88 % of the picture height). |
| 3.3–4.5 s | f80–108 | The camera accelerates to 2.2 m/s. |
| 4.1–4.6 s | f98–111 | The window frame and the cuts sweep out of the picture. |
| 4.67 s | f112/113 | The camera passes the face plane at 2.2 m/s. |
| 4.67–7.0 s | f113–167 | The tunnel. The first metres are dark (a cloud of panes in black), then the wall lights up orange. The far M grows from 6.7 % to 12.2 % of the width. |
| 7.0 s | f168 | No frame ray meets the wall: the tube is hidden. The camera starts a 3 s minimum-jerk deceleration. |
| 7.0–7.96 s | f168–191 | The tail panes pass (41 in frame at f168, 17 at f180, 4 at f188, the last at f191). |
| 7.96–10.0 s | f192–240 | The M alone on black grows from 17 % to 26 % of the width while the camera comes to rest on the lock-up's 30 mm equivalent. |
| 9.7–11.2 s | f233–269 | MICAF STUDIOS fades in. |
| 11.2–14.2 s | f269–341 | Hold, 3.0 s. |
| 14.2–14.75 s | f341–354 | Exit to black. |

## Measured (scripts, not opinions)
| Check | v03 | v02 (render 2) | Note |
|---|---|---|---|
| camera_qc, push (f1–112) | **FAIL**, SUBJ-IN-FRAME and SUBJ-IN-SAFE at f112 only | PASS (f1–91) | At f112, the track's last frame, the camera is 1.07 cm from the face it passes through, so the subject's centre (the opening Bridge) is off-frame. v02's push track ended 0.17 m from the face. No kick, step, jerk or roll. |
| camera_qc, tunnel (f113–168) and landing + lock-up (f169–360) | PASS, PASS | PASS, PASS | Maximum speed 2.2 m/s (v02 2.6). |
| video_motion | PASS; WARN VID-PAN-SPEED 44.6 %W/s, VID-PAN-KICK at f3 only | PASS; kicks at f3, f73, f80 | f3 is the red pillar arriving, as before. **v02's two kicks inside the dissolve are gone.** No pops, no cut-luma. |
| **The window:** whole outline in frame (non-black extent off the border) with face alpha ≤ 0.5 | **f68–97, 30 consecutive frames** | none | Aim 1 met on the frames. |
| **The inside:** near-black share inside the non-black bounding box | 38 % (f80), 40 % (f86), 45 % (f92), 55 % (f98) | 10 % (f80), 8 % (f86), 0.2 % (f92) | Aim 2 met: the open M is dark inside, with lit panes and the far M. |
| **The far M:** width measured on the frames (the isolated shape at the centre) / planned | 28 / 26.4 px (f100, 6.5 %), 33 / 30.9 (f120), 43 / 41.7 (f150), 55 / 52.9 (f168, 12.7 %) | 3.0–3.5 % to f124 (log) | Aim 3 met from f100: the measured widths are within 2 px of the plan (the extra is anti-aliasing). Before f100 the far M touches the window frame (next row). |
| **The far M behind the window frame** (test renders of f80 and f90: as rendered, without the frame, without the face plane, the far M alone) | **6.6 % of the far M's pixels covered at f80, 2.4 % at f90**; 0 % with the frame hidden | — | **VERIFIED:** the frame's band along the Bridge's upper edge covers the far M's upper-left corner until about f95. The matte and the face hide none of it. INFERRED from the geometry: the far M's footprint across the Bridge band is wider than the free band until the camera is within about 1.8 m of the face. A thinner band only shortens this. |
| Colour: mean hue of the non-black pixels | 11.2° (f60) → 16.7° (f80) → 14.9° (f100) → 18.6° (f113) → 21.6° (f130) → 23.4° (f160) | 11.2° → 15.4° (f92) → 13.5° (f104) → 24.1° (f172) | One dip of about 2° (f80–100), while the face's colours leave; after the crossing the hue rises without a dip. |
| Frame change through the crossing | 2.9 (f88), 16.1 (f100), **28.1 (f109)**, 12.1 (f111), **4.5 (f112)**, 6.4 (f116), 9.4 (f125) | 14.8 (f88) → 3.9 (f92) | **Still a drop**, about 84 % in three frames, once the window frame has swept out. The camera does not brake (2.2 m/s from f108). Whether the speed reads as dropping needs normal speed. |
| Frame change: runs of 4 or more frames under 1.5/255 while the camera moves | **f33–75**, f79–82, **f188–239** | f30–63, f183–240 | **The slow window is a low-change run** (f56–79 at 0.7 m/s, mostly black around the M). It is designed slow, but a critic may read it as a pause. The landing run is 52 frames (v02 58). |
| **The hand-over to the landing:** frame change; panes in frame | 4.4 (f168), 8.3 (f180), 5.8 (f184), 1.3 (f188), then 0.1–0.3; panes 41 → 17 → 4 → 0 (f192) | 9.8 (f168), 3.1 (f180), 0.15 (f184) | **Partly met.** The panes now last 6 frames longer and thin out over 24 frames. The last leaves at f191, when the camera still moves at 1.9 m/s. The M then grows alone from 17 % to 26 % (v02: 10 % → 26 %), so there is still about 2 s of the M alone on black. |
| The exit: frame near-black share | 15 % (f152), 26 % (f160), 48 % (f172), 72 % (f180), 95 % (f188) | 28 → 88 % in 12 frames | The middle half takes 20 frames (v02 12). There is no fog-ellipse (no wall dim); the tunnel's lit end leaves the frame with a crisp edge. |
| Tunnel colours, non-black pixels, f113–167 | 5th percentile (149, 60, 31), median (247, 130, 58), 95th (255, 143, 64); hue 9.8° to 25.2°; value 2nd percentile 78 | (217, 61, 40), (254, 143, 64); hue 4.4° to 25.1°; value 109 | Hues stay inside the ramp (−1° to 25°). The darker values are the wall's light rising between 3 and 5 m (designed). The wall's red end (ramp 0.50) is now never lit: the tunnel's red comes from the panes only. |
| Near-black in the outer 15 % border band at the crossing | 92 % (f113) | under 6 % | The dark mouth (designed). |
| media_inspect, declared windows | **FAIL** | FAIL | MEDIA-BLACK 14.58–14.96 s (declared from 14.70). MEDIA-FREEZE 0.96–1.71 s (declared 1.02–1.90) and 10.96–14.25 s (declared 11.20–14.20). The curves are slow at their ends, as in v01 and v02. |
| Piece gaps while arriving (f1–26) | No overlap on any frame | No overlap | The build is unchanged. |
| **Lock-up identity** (f300, 1600×667): v03 masks against v02's | Mark: 21 px differ of 98,741 (IoU 0.9998). Mark + type: 31 px of 115,591 (IoU 0.9997) | — | **The thin M and type on the 30 mm-equivalent camera reproduce v02's lock-up.** |
| Lock-up identity against the logo (`--align bbox`) | Mark: IoU 0.9924, **BOUNDARY-P95 0.511 %, FAIL** (limit 0.5). Mark + type: IoU 0.9803, PASS, P95 0.243 % | identical | Unchanged from v01 and v02 (same traced pieces). |
| Window frame geometry (`--profile`) | A simple 23-point polygon, every point inside the M's box | — | The first, mitred version was not: see the lessons. |

Not measured:
- sound (the test is silent);
- the brand colour at the lock-up against the master (blocking stage: Standard view, 4 samples).

## The critic, checked (`review/critic_1.md`)
The critic read only the brief and the every-frame strips (about 160 px wide per frame). Each claim was checked
against the 432 px frames, the log and, where needed, test renders with one object hidden (`qc/critic_checks/`).

**What it saw unprompted:** in its shot map, f73–99 is "the window": the M as an outline, with the panes and a tiny far
M inside. Under "against the intent", both the window and the far M are listed as shown. Both v02 critics said the
M did not turn into a window, and v02's critic 2 could not read the far M until f137.

| Critic claim (severity) | Check | Verdict |
|---|---|---|
| 1. f110–111: the dive loses its energy right after the window (blocks if confirmed) | MEASURED frame change: 28.1 (f109), 12.1 (f111), 4.5 (f112), rising to 9.4 by f125. The camera holds 2.2 m/s from f108 to f168 (log). The near layer that carried the speed (the window frame and the cuts) leaves at f98–111, and the tunnel's near panes start 2.0 m in. | Picture: **CONFIRMED** (as v02). Camera braking: NOT SUPPORTED. Felt speed needs normal speed |
| 2. f111–185: an orange wash with a hole irising, not panes streaming (blocks) | MEASURED: the lit pixels' value spread falls from 54–60 (f116–124) to 16–17 (f140–148), with 88–92 % of the frame lit; edge pixels 2.2 % of the lit area (v02's tunnel 2.1–2.8 %). VERIFIED with the tube hidden at f150: the panes then stand on black, so **the lit wall is most of the wash**. The "eye" at f111–127 is the wall's light rising between 3 and 5 m, a soft ellipse. | **CONFIRMED** |
| 3. Red to orange squeezed into about 1 s (weakens) | MEASURED mean hue: 18.6° (f113) → 21.6° (f130) → 23.4° (f160–168). The dark mouth leaves the wall's red end unlit (its lit part starts at ramp ~0.67), so only the panes carry red. | **CONFIRMED** |
| 4. f139–168: a thin dark curved arc (weakens) | VERIFIED: hiding the tube removes it. It is the wall's nearly hard end (0.1 m) seen at a grazing angle. v02's 3 m dim read as a fog-ellipse instead. | **CONFIRMED**; a consequence of the hard wall end |
| 5. f107–109: a rounded orange blob on the bottom edge (weakens) | VERIFIED: hiding the window frame removes it. It is the frame's rounded inner tip at the lower cut. | **CONFIRMED**; part of D-B7 |
| 6. f2, f10: pieces appear mid-frame (weakens) | Unchanged from v02 (design, D-B1). | As v02 |
| 7. f6–7: the Bridge enters as a long smear (weakens/polish) | The render has no motion blur. f6 is the whole Bridge piece, dim (level 0.63) at its start position, and identical to v02's f6. | NOT SUPPORTED as a smear |
| 8. f62–73: the solid M suddenly becomes an outline (polish/weakens) | MEASURED change inside the M's box: 3.6, 3.7, 3.9, 4.1, 4.6, 4.9, 5.2, 5.7, 6.0, 6.8, 7.0, 7.8, 7.8, 9.1, 9.3 over f63–77, with alpha 0.79 → 0.01. | NOT SUPPORTED (a smooth ramp) |
| 9. f73–99: is the tunnel clipped to the M, with the cuts dark? (polish) | By construction yes: a black matte with an M-shaped hole sits just behind the face. OBSERVED in the proof frames f80–98: the cuts stay black. | Answered |
| 10. f72–84: the push may not accelerate there (polish) | MEASURED M height share: +0.032, +0.036, +0.042, +0.052, +0.086 per 6 frames (f60–90). The speed is held at 0.7 m/s until f79 by design. | NOT SUPPORTED |
| 11. f98–110: uneven frame spacing (weakens if real) | camera_qc: no step, kick or jerk. The picture's change zigzags (17.3, 20.8, 19.2, 18.3, 24.8, 28.1) as separate parts of the frame leave the picture. | Camera: NOT SUPPORTED. Needs normal speed |
| 12. f169–188: panes leave at full opacity (weakens) | By design: panes fade only by distance to the lens (0.6 → 0.12 m), and these leave sideways first. v02's critic noted the same. | CONFIRMED as described |
| 13. Ragged hole edges (polish) | Whole panes are excluded from the corridor to the far M, so the pocket's edge is made of pane corners. | CONFIRMED |
| 14. The landing M rises about 7 % (polish) | The camera moves from P's axis (z 0.171) to the lock-up's (z 0.023) during the deceleration, so the M rises in the frame (designed, as v02). | CONFIRMED as described |
| 15–17. The static hold, MICAF weaker than STUDIOS, black ends | Designed hold of 3.0 s; MICAF is the lock-up artwork's (identity PASS); the black ends are designed. | As v02 |

**Where v03 stands:**
- **Done (MEASURED, and seen unprompted by the critic):**
  - the window: the whole outline with an open, dark inside for 30 frames;
  - a far M readable from the window on, 5.4 % → 12.7 % of the width;
  - no picture kicks inside the dissolve;
  - the lock-up identity unchanged.
- **Partly done:**
  - the panes last 6 frames longer at the hand-over, but the M is still alone on black for about 2 s (f192–240);
  - the critic reads that landing as a soft, continuous deceleration.
- **Not done, CONFIRMED:**
  - **after the window the tunnel reads as an orange wash, not a tunnel** (the critic's most important problem);
  - the picture's change still drops by about 84 % once the window frame has passed;
  - the red-to-orange progression is front-loaded;
  - the tube's hard end and the frame's rounded tips read as stray shapes.

**What a v04 would test** (PROPOSALS, not built):
1. **No lit wall.** Panes on black for the whole tunnel. VERIFIED at f150 that the wall is the wash; this also removes
   the "eye" ellipse and the curved arc. Risk: slabs on black reading as a slideshow (D-B2).
2. **A near layer just after the window.** Panes closer to the axis in the first metres after the crossing, so motion
   parallax carries on from the window frame rather than dropping.
3. **Red to orange spread over the whole tunnel,** carried by the panes' colour by depth, since the wall no longer
   carries it.
4. **The window frame without rounded tips** (a thinner band, or ending it short of the cut tips), if D-B7 keeps the
   frame.

## Copy risk against the Netflix sting
- **Unchanged (D-B1 is open):** the first 2.3 s are the mark on black at 38 % of the picture height, assembled left
  to right, a readable hold, then a push.
- **Different from v02:** the push now slows to a steady approach, the face opens into an outlined M with a dark inside,
  and the move ends on the mark rather than in coloured bars. INFERRED: from about 2.3 s on, v03 is further from the
  sting than v02.

## Open questions for the Director
- **D-B6: the ending.** Still open: the forward dive that lands on the M at the end of the tunnel (v02, v03), or v01's
  pull-back.
- **D-B7 (new): the window frame.** It is derived from the outline, not part of the logo. Its inner side is rounded at
  the two cut tips, because an even band has to go round a sharp tip. It covers up to 6.6 % of the far M at f80–95.
  Keep it, thin it, or open the window without it (that needs a lit inside, as in v02)?
- **D-B8 (new): the landing camera.** The lock-up is now framed by a 30 mm camera at 2.89 m with a 9 mm-deep M and
  3 mm-deep type, instead of 135 mm at 13 m with 60 mm and 12 mm. MEASURED: its picture matches v02's to 21 and 31
  pixels at 1600×667. The proportions of the front faces are unchanged. Accept this for B, or keep the 135 mm lock-up
  (and with it the far M's small size)?
- **D-B1 (copy risk), D-B2 (panes), D-B4 (cuts dark) and D-B5 (timing)** are as in the v01 report.
