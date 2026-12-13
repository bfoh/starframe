# MICAF ident 01, Direction B "The gradient opens": blocking motion test v02

4 Dec 2026. After v01 and its critic, to "Build a B v02 that fixes the stalls and the sheet pops?" the Director said:
**"Yes, build B v02"**.

This is a blocking proof, not look-dev. Nothing here is approved. Critic notes are evidence, not approval.

v02 was built in two renders:
- **Render 1** fixed v01's confirmed problems. Its zero-context critic then found new ones, each checked by measurement.
- **Render 2** is what is delivered. It fixes render 1's confirmed problems.

Render 1 is kept in `render1/` (video, frames, QC, review pack, critic notes).

## What was delivered (render 2)
- **Video:** `blocking_B_v02.mp4`.
  - 15.0 s, 360 frames at 24 fps, 432×180 (2.40:1), H.264 yuv420p, silent, 360 KB.
  - sha256 `289242f4…eb6b09b`.
  - Rendered with Cycles CPU (blocking stage: 4 samples + OIDN), Standard view, under `nice -n 19`.
  - The full render took 376 s (median 0.95 s per frame).
- **Side by side with v01:** `review/compare.mp4`.
- **Script:** `../../../scripts/blocking_b2.py`. It is a new file, so v01 (`blocking_b.py`) stays reproducible. One
  timeline drives the frames, the tracks and `blocking_log.json`. `--profile` prints the camera profile without
  building the scene.
- **Scene:** `blocking_b2.blend`.
- **Measurements:** `qc/`.
  - `qc_b_v02.sh` re-runs the encode, camera, picture, media and review-pack checks.
  - `qc_frame_change.py` compares v01, render 1 and render 2 for change, black share and colour.
- **Review pack:** `review/` (review.mp4, every-frame strips, CRITIC_BRIEF.md, DIRECTOR_REVIEW.md) and the critic's
  notes in `review/critic_2.md`.
- **Proofs:** `proof_r2a/` (49 key frames) and `proof_r2b/` (the window after the dissolve change).
- No board was redrawn for v02.

## What changed from v01, and why (render 1; all PROPOSALS)
| v01 problem (critic, CONFIRMED by measurement) | v02 change |
|---|---|
| **Stall 1, f86–93:** a flat field of colour; the picture changed under 1.1/255 per frame. | **Cause** (read in v01's code and log): the push was an exponential on the distance to the face, so the camera's own speed peaked at 2.6 s and fell to about 0 at the face. Everything behind the face then barely moved.<br>**Change:** v02 still starts slowly and accelerates (still until 1.2 s, a minimum-jerk ramp to 1.8 m/s by 3.0 s), but then holds its speed. It passes through the face at 1.99 m/s and goes on into the tunnel without slowing.<br>The face dissolves behind a black matte with an M-shaped hole, so the M turns into a window onto the tunnel instead of into a flat field. |
| **Stall 2, f152–164:** a second flat field around the hidden join, where v01 dived in and then pulled back out. | **INFERRED** from v01 (not built and tested in v02): reversing direction on a smooth gradient needs either a featureless moment, which reads as a stall, or a visible reversal, which reads as a bounce.<br>**Change:** v02 never reverses. The tunnel leads to the M itself, a small M at its far end on the same axis. The camera leaves the tunnel and lands on that M; there is no hidden join and no pull-back.<br>**This changes B's ending, and it is the Director's call (D-B6).** |
| **One-frame sheet pops, f138 and f151.** | Every pane fades out by its distance to the lens, and none comes within 0.12 m of the travel axis. |
| **Black slivers at the edges, f103–141.** | The tunnel is lined by an elliptical tube with the frame's 2.4:1 shape. Its wall carries the mark's ramp along its length, red at the entrance and orange at the exit. |
| **Colours outside the ramp** (the 30 Nov WARM palette, #8E0F1A to #FFB35C, emission up to 2.1). | Panes and wall use only the ramp (#E62226 to #FE8F40) at emission 1.0 or less (wall 0.85). |
| **The panes read as streaks.** | Broader panes: 0.18–0.50 m by 0.5–1.4 m (v01 0.06–0.32 by 1.0–3.2), alpha 0.8, at the M's 45° ± 5°. |
| **The assembly reads as a fade:** 8 cm slides, lit after 94 % of the travel. | 0.30 m slides, each piece fully lit within 15 % of its slide time. Same left-to-right order, because D-B1 is still open. |

**Fixed during render 1's proofs** (each VERIFIED by re-rendering the frames):
1. **Proof 1, f88–90: a dark brown band inside the cut edge as the face dissolved.**
   - Cause: parallax. The matte sat 7 cm behind the face, and from 10–20 cm away the eye saw past the face's edge to the
     matte's black.
   - Fix: the opening M is 9 mm deep and the matte 1.1 cm behind its face. Proof 3 showed a clean edge.
2. **Proof 1, f144–170: panes in front of the black exit read brown.**
   - Cause: at alpha 0.5, a pane over black shows half its colour.
   - Fix: alpha 0.8.
3. **Proof 1, f176–184: about 8 frames of a 20 px M on black, growing under 1 px per frame.**
   - Cause: the landing started only when the tunnel walls had left the frame.
   - Fix: it started 0.8 s earlier.

**What render 1 measured** (details in `render1/qc/`):
- **Both v01 stalls were gone.** f80–96 never dropped below 3.0/255 per frame (v01: 0.3–1.1); f140–172 never below
  4.4 (v01: 0.6).
- **Sheet pops:** no one-frame spikes (v01: f151, 19.8), and VID-POPS 0.
- **Tunnel colours:** 5th to 95th percentile (228, 37, 39) to (253, 142, 64), hue −0.9° to 25.1°: inside the ramp
  (v01: (157, 20, 25) to (255, 164, 78), hue −3.1° to 34.6°).
- **Black slivers:** the outer 15 % band of f95–165 was near-black over 0.5 % in 2 frames, both at the designed exit
  (v01: 24 frames, up to 13.2 %).
- **camera_qc:** push, tunnel and landing all PASS (v01's push failed SUBJ-IN-FRAME).

## Render 1's critic, checked (`render1/review/critic_1.md`)
The critic read only the brief and the every-frame strips. Each claim was checked against the frames and the log
before anything was changed.

| Critic claim (severity) | Check | Verdict |
|---|---|---|
| f84–90: **the M never reads as a window** (blocks) | MEASURED: at f84 the frame's near-black share was already 7.5 %, so the outline was mostly gone, and the face's alpha first fell below 0.85 at f86.<br>Cause VERIFIED: the dissolve started at 0.75 m, after the M's right edge had left the frame (about 0.63 m from P) and the bottom edge long before. | **CONFIRMED** |
| f88–90: the colour jumps back from orange to red (weakens) | MEASURED: mean hue of the non-black pixels 14.2° at f87, 8.6° at f91.<br>Cause: the wall started at ramp 0.30 while the face around P is 0.58. | **CONFIRMED** |
| f88–100: it seems to slow just after the window (weakens) | MEASURED: frame change about 6–19 over f84–89, then 3.0–5.0 over f91–96, a drop of about two-thirds. | **CONFIRMED** |
| f97–120: the destination may stall (unconfirmed) | From the log: the far M grew from 2.94 % to 3.34 % of the width over f92–124. | **CONFIRMED** (barely grows) |
| f90–156: the panes do not visibly fade before the lens; depth unclear (weakens) | Geometry: most panes leave the frame sideways before they reach the 0.75 m fade. Red returning at f137–143 was by design (±0.22 colour spread). | Consistent; not a pop problem |
| f156–172: the exit is an ellipse, very fast (weakens) | MEASURED: black rose from about 15 % to about 100 % in about 13 frames.<br>The suspected one-frame jump at f156→157 is NOT SUPPORTED: change 5.07, then 4.97. | **CONFIRMED** (speed); jump not supported |
| f172–245: the landing reads as slow, not soft (weakens) | MEASURED: frame change 14.6, 3.2 and 0.1 over f171–173: every speed cue stops at once. Then the M grows on black. | **CONFIRMED** |
| f2–12: the pieces fade up and travel very little (weakens) | Computed: lit travel about 5 % of the width (0.30 m, ease-out cubic, lit at 15 % of the slide). | **CONFIRMED** |
| f12–19: the seam snaps shut (polish) | From the log: the gap narrows 1.6, 0.9 and 0.4 px over f18–20. | NOT SUPPORTED |

## What changed in render 2, and why (all PROPOSALS)
| Render 1 problem (confirmed above) | Render 2 change |
|---|---|
| **No window** | The face dissolves from 2.0 m to 0.6 m (render 1: 0.75 to 0.12 m). At 2.0 m the whole M is in frame.<br>A first try at 1.9 to 0.25 m (proof r2a) showed the tunnel through the face only from f83. The face and the tunnel share the ramp, so a half-dissolved face looks like the face (the 1 Dec lesson "a cut reads as a window only if what shows through it differs"). Finishing the dissolve sooner was meant to bring the panes' edges and the dark far end through while the outline is still whole. MEASURED afterwards: not enough (critic 2 check below). |
| **Colour jump** | The wall starts at ramp 0.50 (render 1: 0.30); the panes spread ±0.15 about it within 0.34–0.86 (render 1: ±0.22). |
| **Slows after the window; the far M barely grows** | The lens starts lengthening 0.4 s after the crossing, on a curve at rest at both ends with its fastest change about the exit (30 mm → 135 mm by the landing). The far M then grows by the dolly and the zoom together.<br>The panes fade over 0.60 → 0.12 m of view depth (render 1: 0.75 → 0.15 m), so the nearest ones carry more of the speed. |
| **Exit iris; everything stops at f172** | The wall's light falls to 0 over its last 3 m, so its end ring is dark when it leaves the frame. The panes run to the tube's end, thinning over their last half. |
| **Slow landing** | Landing at 10.0 s (render 1: 10.4 s); the M's growth continues out of the tunnel and eases to rest. Type 9.7 → 11.2 s, hold to 14.2 s. |
| **Short lit travel** | 0.55 m slides with ease-out quadratic, each piece fully lit at 8 % of its slide: about 12 % of the width travelled lit (computed). |

**Added in render 2:** the mark's faces are specular (0.35), so anything lit behind the camera shows in them. Render 2
hides the tube from the first frame after the exit at which no ray through the frame's border meets its wall, and the
panes from the frame after the last one leaves the frame. Both frames are computed per frame and logged
(`wall_in_frame_from_y`, `panes_in_frame`).

## The timeline, render 2 (from `blocking_log.json`)
| Time | Frames | Beat |
|---|---|---|
| 0.06–1.02 s | f2–25 | The M is built: red pillar from the left, the Bridge up its seams' bisector, orange pillar from the right. Each slides 0.55 m (ease-out quadratic) and is fully lit at 8 % of its slide. |
| 1.02–1.75 s | f25–42 | Readable flat M on black, 38 % of the picture height. The push starts at 1.2 s but stays under 0.3 px per frame on the mark until about 1.75 s. |
| 1.2–3.83 s | f29–92 | The push on P (ramp 0.58), slow, then accelerating to 1.8 m/s. |
| 2.75–3.52 s | f67–84 | The face dissolves (log-smoothstep on distance, 2.0 → 0.6 m). The whole outline is in frame until f76; from f78 its top and bottom touch the frame. Through the M: the tunnel and, far down it, the small M. The black matte keeps the outline until the crossing. |
| 3.83 s | f92 | The camera passes the face plane at 1.99 m/s. |
| 3.83–7.4 s | f92–177 | The tunnel: 170 panes, the wall from ramp 0.50 to 0.86. Speed rises to 2.6 m/s. From 4.23 s the lens lengthens (30 → 64.5 mm by f177); the far M grows from 3.0 % to 9.9 % of the picture width. The wall's last 3 m go dark. |
| 7.4 s | f178 | No frame ray meets the wall any more: the tube is hidden. The last pane leaves the frame at f185 (panes hidden from f186). |
| 7.4–10.0 s | f178–240 | The landing: the camera decelerates to rest and the lens reaches 135 mm (the brand lock-up camera). The M grows from 10 % to 26 % of the width. |
| 9.7–11.2 s | f233–269 | MICAF STUDIOS fades in. |
| 11.2–14.2 s | f269–341 | Hold, 3.0 s. |
| 14.2–14.75 s | f341–354 | Exit to black. |

## Measured, render 2 (scripts, not opinions)
| Check | Render 2 | Render 1 | v01 | Note |
|---|---|---|---|---|
| camera_qc, push (f1–91) | PASS | PASS | FAIL (SUBJ-IN-FRAME) | |
| camera_qc, tunnel (f92–177) | PASS | PASS | PASS | No subject. |
| camera_qc, landing + lock-up (f178–360) | PASS | PASS | PASS (pull-back) | No CAM-STEP-JUMP. |
| video_motion | **PASS**, two WARNs | PASS, three WARNs | PASS, WARNs | **VID-POPS: 0.**<br>VID-PAN-SPEED 44.6 %W/s (render 1 102.8).<br>VID-PAN-KICK at indices 2, 72 and 79, which are f3, f73 and f80. f3 is the red pillar appearing already moving, as in render 1. f73 and f80 fall inside the dissolve, where the face's flat colour gives way to the moving tunnel. The camera is smooth there (camera_qc PASS); whether it reads as a bump needs normal-speed viewing.<br>No VID-CUT-LUMA (render 1 read the exit ring at f167–170, and the dissolve, as cuts). |
| **The window:** face alpha against where the outline is (non-black extent in the frame) | The whole outline is in frame through f76 (rows 2–177 of 180), where alpha is still 0.66; the top and bottom reach the frame at f78 (alpha 0.50); alpha 0.13 at f82 | alpha first under 0.85 at f86, after the outline had left | | **Earlier, but not enough:** the dissolve starts while the whole M is in frame, but the face is half transparent only once its top and bottom have reached the frame edges. Critic 2 still sees no window (below). |
| **Colour at the crossing:** mean hue of the non-black pixels | rises 11.2° (f64) → 13.5° (f88) → 15.4° (f92), then 13.6–15.1° to f100 | 14.0° (f88) → 9.0° (f92) | | **No jump back to red.** |
| Frame change just after the crossing | f84–90: 9.0–14.8; f92–96: 3.3–3.9 | f84–90: 8.1–15.4; f92–96: 3.1–3.9 | | **Not changed: still a drop of about two-thirds.** The large values come from the black outline sweeping out of the frame. In the tunnel, red and orange panes move over red and orange, which changes fewer levels per pixel. This metric cannot say whether the speed reads as dropping; that needs normal-speed viewing. |
| Far M size in the tunnel (planned, from the log) | 3.0 % (f92), 3.5 % (f124), 5.2 % (f150), 9.9 % (f177) | 2.9 %, 3.3 %, 3.8 %, 8.5 % | | Most of the gain is after f124, when the zoom gathers. f92–124 grows only a little more than in render 1. |
| **The exit:** frame near-black share | 14 % (f158), 28 % (f164), 56 % (f170), 88 % (f176), 98 % (f182) | about 15 % → about 100 % in about 13 frames (f157–170) | | The dark end grows over 24 frames (render 1: about 13), but the middle half (28 → 88 %) still takes 12 frames. |
| **The brake after the exit:** frame change | f176 6.0, f179 3.3, f182 1.6, f185 0.15 | f171 14.6, f172 3.2, f173 0.1 | | The stop is spread over about 9 frames instead of 2. After f185 only the M changes. |
| Frame change: runs of 4 or more frames under 1.5/255 while the camera moves | **f30–63** (the push's slow start, as render 1) and **f183–240** (the M on black) | f31–63, f173–249 | f30–55, f86–94, f160–164, f207–250 | The landing run is 58 frames (render 1: 77). On black, the M is 1–7 % of the pixels, so the mean change stays small while it grows. |
| **The landing, measured on the frames:** the M's width | 56 px (f186), 75 (f198), 95 (f210), 109 (f222), 113 (f228), 116 (f246) | 52 px (f184), 74 (f196), 94 (f208), 107 (f220), 111 (f226), 115 (f244) | | **From f185 on, the landing is practically render 1's.** It grows 1–2 px per frame at first; changes of 1 px or less come from f228 (render 1: f226). The changes from render 1 are before it: the zoom in the tunnel, and the dark wall at the exit. |
| One-frame spikes (change over 12 and over 1.8× both neighbours) | none | none | f151 (19.8) | |
| Near-black in the outer 15 % border band, f95–165 | 3 frames over 0.5 %, max 5.4 % (f165) | 2 frames, max 7.0 % (f165) | 24 frames, max 13.2 % | All three are the tunnel's dark end reaching the border (designed). |
| Tunnel colours, non-black pixels, f92–177 | 5th percentile (217, 61, 40), 95th (254, 143, 64); hue 4.4° to 25.1°; value 2nd percentile 109 | (228, 37, 39), (253, 142, 64); hue −0.9° to 25.1° | (157, 20, 25), (255, 162, 78); hue −3.1° to 34.3° | The hues stay inside the ramp (−1° to 25°). The wall now starts at 0.50, so the reddest end (hue −1°) is gone. The darker values are the wall's last 3 m going dark (designed). |
| Lit travel while arriving (computed from the script) | 0.47 m, about 12 % of the picture width, per piece | 0.18 m, about 5 % | | |
| media_inspect, declared windows | **FAIL** | FAIL | FAIL | MEDIA-BLACK 14.58–14.96 s (declared from 14.70) and MEDIA-FREEZE 0.96–1.67 s (declared 1.02–1.75) and 11.04–14.25 s (declared 11.20–14.20): the curves are slow at their ends, as in v01 and render 1.<br>Render 1's MEDIA-BLACK at 7.13–7.67 s (the small M on black after the exit) is gone: the M is 10 % of the width there now. |
| Piece gaps while arriving (f1–26, `blocking_log.json`) | No overlap on any frame | No overlap | No overlap | The Bridge's gap to the orange pillar closes from 39.5 mm (f20) to 0 at f25. |
| Lock-up identity, mark only (f300, 1600×667, `--align bbox`) | IoU 0.9925; **BOUNDARY-P95 0.511 %, FAIL** (limit 0.5) | identical | identical | The same traced pieces and the same brand lock-up camera as v01 and C. |
| Lock-up identity, mark + type | IoU 0.9803, PASS; P95 0.243 % | identical | identical | |

Not measured:
- sound (the test is silent);
- the brand colour at the lock-up against the master (blocking stage: Standard view, 4 samples).

## Render 2's critic, checked (`review/critic_2.md`)
The critic read only the brief and the every-frame strips (162 px wide per frame). Each claim was checked against the
432 px frames and the log.

| Critic claim (severity) | Check | Verdict |
|---|---|---|
| f2–12: the pieces pop in inside the frame and never cross an edge (blocks) | From the log: each piece is drawn first at level 0.43 (red, f2), 0.63 (Bridge, f6) and 0.80 (orange, f10), and is full one frame later. Each starts 0.55 m from home, inside the frame. That is the design ("lit as it travels", D-B1 still open), not a fault. Whether the pieces should enter from outside the frame is a direction question. | **CONFIRMED as described**; a design choice for the Director |
| f2–24: one burst (weakens) | The starts are 0.16 s apart (by design). | Needs normal speed |
| f76–89: **the M does not clearly turn into a window** (blocks) | MEASURED: the whole outline is in frame only up to f76, where alpha is 0.66. Alpha reaches 0.50 at f78, when the top and bottom already touch the frame. The tunnel shares the face's ramp, so a face more than half opaque hides it (the 1 Dec lesson). No frame has the whole outline with the inside clearly open. | **CONFIRMED** |
| f76–136: the far M cannot be read until f137 (blocks) | From the log: it is 12.5–15.3 px wide at 432 px over f80–124 (2.9–3.5 % of the width), 5–6 px in the strips. OBSERVED at 432 px (f100–126): a small M inside a jagged black blot that the panes' edges cut into. | **CONFIRMED** (tiny; legible only at full size, and only just) |
| f82–92: it may brake after the window (blocks if confirmed) | From the log: the camera does not brake (1.88 m/s at f84, 1.99 at f92, 2.14 at f100). MEASURED: the frame change still drops by about two-thirds after f90 (table above). | Camera: NOT SUPPORTED. The felt speed needs normal speed |
| f85–168: the colour goes back and forth (weakens) | MEASURED: the mean hue rises from 11° (f76) to 24° (f172), with two dips of about 2°, at f100–104 and f126–128 (render 1: dips of about 5°). The pane spread of ±0.15 puts red panes near the entrance by design. | **PARTLY CONFIRMED** (small) |
| f90–144: flat collage, strobing risk; f118–124 one flat orange field (weakens) | OBSERVED at 432 px: at f120–124 one large orange pane covers most of the left half. There are no converging wall lines: the wall is a smooth ramp. | Partly confirmed; strobing needs normal speed |
| f121–182: the exit is a soft fog-ellipse, not graphic (weakens) | This is render 2's darkening wall (designed). Render 1's critic found the hard ring too fast; this critic finds the soft one not graphic. | **CONFIRMED as described**; a direction choice |
| f157–182: the last panes leave as solid slabs (polish) | By design: panes fade only by distance to the lens, and these leave sideways first. | Confirmed (polish) |
| f172–238: a stop when the panes go (weakens) | MEASURED: frame change 6.0 (f176), 3.3, 1.6, then 0.15 (f185); after that only the M changes. The upward growth is the move from P's axis to the lock-up framing. | **CONFIRMED** (shorter than render 1's, still there) |
| End card (polish) | "MICAF" is the dark red of the lock-up artwork, as in v01 and render 1. The hold is 3.0 s at full level (11.2–14.2 s); MEDIA-FREEZE is 11.04–14.25 s. | As before |

**Where render 2 stands:**
- **Done (MEASURED):** v01's two stalls and sheet pops; colours in the ramp; no black slivers; no jump back to red at
  the crossing; a slower exit and a shorter stop after it; longer lit travel.
- **Not done, CONFIRMED by both critics and by measurement:** **the central idea, the M turning into a window, does
  not read.**
- **Also not done:** the far M is too small to be a target for the first half of the tunnel, and the move still
  stops when the last panes leave.

**What a v03 would test** (PROPOSALS, not built):
1. **Open the window earlier, at mid size.** Dissolve while the M is 40–60 % of the picture height, for about 1 s,
   before the push accelerates. The whole outline would then frame an open inside for many frames.
2. **Make the inside differ from the face.** A darker tunnel mouth, so that the open M reads as a hole with depth and
   a lit M far inside, rather than as the same colours with texture.
3. **A bigger, nearer target.** A far M visible as an M from the window on (at least about 6 % of the width). This
   needs the tunnel shortened, or a destination other than the 13 m lock-up distance during the tunnel.
4. **No gap between the panes and the landing.** Something keeps moving past the camera until the M has taken over
   the speed.

## Copy risk against the Netflix sting
- **Unchanged in v02 (D-B1 is open):** the first 4 s are the mark on black at 38 % of the picture height, assembled
  left to right, a readable hold, then an accelerating push. The assembly now travels visibly, so it may read even
  closer to the sting's arrival than v01's fade did (INFERRED).
- **Different from v01:** the push no longer ends in a field of colour. The M becomes a window while its outline is
  in frame, and the move ends on the mark again rather than in coloured bars. INFERRED: from about 2.8 s on, v02 is
  further from the sting than v01 was.

## Open questions for the Director
- **D-B6 (new): the ending.** v02 replaces v01's hidden join and pull-back with a forward dive that lands on a second
  M at the end of the tunnel. Keep it, or go back to the pull-back? The pull-back would need its own fix for the
  reversal: its stall is INFERRED from v01, and no v02 version of it was built.
- **D-B1 (copy risk), D-B2 (panes), D-B4 (cuts dark) and D-B5 (timing)** are as in the v01 report.
- **D-B3 (the window of the band)** no longer applies to v02: there is no window of the band and no join.
