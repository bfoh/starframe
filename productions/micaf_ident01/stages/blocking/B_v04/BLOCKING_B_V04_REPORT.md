# MICAF ident 01, Direction B "The gradient opens": blocking motion test v04

4 Dec 2026. After v03, to "Build a B v04 with panes on black (no lit wall) to fix the tunnel wash?" the Director said:
**"Yes, employ the recently installed skills to build v04"**, then: **"make it more animatic. introduce the wow factor.
make it captivating. make it elegant and extraordinarily amazing"**.

This is a blocking proof, not look-dev. Nothing here is approved. Critic notes are evidence, not approval. "More
animatic" was read as *more animated: more life and motion on screen* (D-B9 below).

**v04 was rendered twice.**
- **Render 1:** a zero-context critic and two checks showed that its corridor was a dense field (VERIFIED) and that its
  reveal was squeezed into the acceleration (CONFIRMED from the log).
- **Render 2:** fixes both and is the one delivered. It removes the scattered blades and holds the slow push 0.7 s longer.
- **Render 1's files** (frames, video, QC, review pack, critic notes, the split test) are kept in `render1/` as evidence.

v04 keeps v03's build, the opening M, the window frame (D-B7), the one 30 mm lens and the lock-up (D-B8).
- **The camera** is v03's path. Render 2 holds the slow push longer; nothing else about the camera changed.
- **The corridor** is new.

## What was delivered
- **Video:** `blocking_B_v04.mp4` (render 2).
  - 15.0 s, 360 frames at 24 fps, 432×180 (2.40:1), H.264 yuv420p, silent, 0.71 MB.
  - sha256 `fbeb45c3…dd3344c3`.
  - Rendered with Cycles CPU (blocking stage: 4 samples + OIDN), Standard view, under `nice -n 19`.
  - The full render took 283 s (median 0.69 s per frame).
- **Side by side with v03:** `review/compare.mp4` (sha256 `aaa9a0be…9fbacabb`).
- **The brief:** `V04_BRIEF.md`. It records the Director's words, what each installed skill gave the shot, a five-line
  breakdown of v03 and the eight-part brief.
- **Script:** `../../../scripts/blocking_b4.py` (new; v03's `blocking_b3.py` stays reproducible). `--profile` prints
  the timings, both frame bands' geometry checks, the wave and the gate check.
- **Scene:** `blocking_b4.blend`.
- **Measurements:** `qc/`.
  - `qc_b_v04.sh` re-runs the encode, camera, picture, media and review-pack checks.
  - `qc_frame_change.py` compares v02, v03, v04 render 1 and v04 for change, black share and colour.
  - `qc_v04_aims.py` measures the aims on the frames into `qc/v04_aims.json`. It places every window from each
    version's own first frame inside the window: f113 for v03 and render 1, f124 for render 2.
  - `stills_per_second.py` makes one still per second at 432 px and at phone size, 200 px (`qc/stills_*.png`).
  - `qc/checks/`: the camera check on one track across the push and the tunnel (see the camera row below).
- **Review pack:** `review/` (review.mp4, every-frame strips, CRITIC_BRIEF.md, DIRECTOR_REVIEW.md). Render 2's critic
  notes are in `review/critic_1.md`; render 1's in `render1/review/critic_1.md`.
- **Proofs:** `proof1/` to `proof5/`, each with a contact sheet (`sheet.png`) and its log.

## How the installed skills were used
The pack (`charlie947/motion-graphics-skills`) builds HTML/Three.js pieces. STARFRAME keeps all 3D in Blender, so its
methods went into the brief, the design and the checks, not the build route. Details in `V04_BRIEF.md`.

| Skill | Used for |
|---|---|
| `reference-to-motion` | A five-line breakdown of v03 (pace, change, type, colour and light, the one idea) as the moves reference. |
| `motion-prompt-writer` | The eight-part brief; and its "before you finish" step: a still every second, judged again at 200 px wide. |
| `motion-brief-writer` | States with timings, targets kept apart from measured results, the earlier version kept. |
| `motion-effects` | **Pulse and response:** "the line is drawn by the pulse, it does not switch on" and "the nodes respond on arrival" (Flowing paths) gave the ignition and the far M answering. **Stagger by a beat:** each blade lights a beat apart, each ring as a sweep. **Ghost of the start state:** the window frame kept. **One vanishing point** (Perspective shift): every blade at the M's 45°, every ring framing the far M. |
| `title-sequence-3d` | **Used:** "cards that move in depth, not lines" (the blades); "one slow, steady dolly, no shake, no spins" (the camera); "check it at phone size". **Still open:** its "sound is not optional"; the test is silent. |
| not used | `brand-intake` (it writes into CLAUDE.md; STARFRAME's brand rules already live in `BRIEF.md` and CLAUDE.md) and the eight skills for charts, covers, reels, newsletters, explainers and launch films. |

## What changed from v03, and why (all PROPOSALS)
| v03 problem (CONFIRMED) | v04 change |
|---|---|
| **After the window the tunnel reads as an orange wash** (VERIFIED: the lit wall is most of it). | **No lit wall: the corridor is black.** Its panes became **glass blades**: a faint face (alpha 0.12) with a lit outline (1.4 cm, alpha 1) in the same brand colour. There are far fewer and smaller (72; v03 had 120 large panes on a lit wall). They dim with distance (full to 5 m, 0.3 by 10 m), so the corridor emerges from the dark. |
| **The picture's change falls about 84 % once the window frame has passed.** | **Rings.** Every 1.1 m behind the doorway, 12 blades at exactly 45° sit on an ellipse round the corridor to the far M at that depth, so each ring frames the far M. There are 6 rings (72 blades). At 2.2 m/s the camera passes one every 0.5 s (12 frames). |
| **Red to orange is front-loaded** (only the panes carried red). | **Colour by depth.** Each blade's colour is set by its distance behind the doorway: red (#E62226) at the doorway, orange (#FE8F40) at the last blade, ±a little. |
| **Two stray shapes.** The wall's hard end (an arc) and the window frame's rounded tips (a blob). | The wall is gone. The frame's inner side is **square-capped** at the two cut tips: the band runs 2.5 cm past the tip and ends square. |
| (new, for the Director's "wow" and "captivating") | **The ignition.** While the face dissolves the doorway is dark. Then a wave of light leaves it (f72) and runs to the far M (f92). As it passes, each blade's outline is drawn along its length, then its face fills. **The far M answers:** dark until the wave arrives; its outline lights first (f92–97, a 7 cm band), then its face fills (f98–116). The camera holds its slow push through all of this and crosses the doorway 8 frames after the answer is complete. |

### Render 1 → render 2
Render 1 (all of the above with 60 scattered blades around the rings, rings every 1.3 m, and the acceleration from 3.3 s,
as v03) went to a zero-context critic. Its notes are in `render1/review/critic_1.md`. My checks:

| Render 1 critic | Check | Render 2 change |
|---|---|---|
| **"The corridor reads as a dense field, not rings around a clear path"** (f111–144) | **VERIFIED** by a split render (`render1/qc/critic_checks/`, f125 and f136 with the rings only and with the scattered blades only): the scattered blades made the density; the rings alone read. | **Rings only**: the 60 scattered blades removed. Rings every 1.1 m (was 1.3 m) to keep the rhythm. |
| **"A black rectangle around the far M"**, read as a backing card | **VERIFIED** by the same split render: there is no card. It is the scattered blades' rectangular clearance zone round the corridor to the far M. | Gone with the scattered blades. |
| **"The moment of wonder gets almost no time of its own"**: the wave, the answer and the push run at once | **CONFIRMED** from the log: the wave runs f72–92 and the answer f92–115. The camera starts to accelerate at f80 (3.3 s) and crosses at f113, so the answer finishes while the camera is passing through. | **The slow push holds 0.7 m/s until 4.0 s** (f96; was 3.3 s), then accelerates over 1.2 s as before. The ignition and the answer (unchanged in time) play while the doorway is still a frame on screen; the crossing moves from f113 to f124. |
| "A scale pop at f96 → f97" | **NOT SUPPORTED.** Render 1's lit extent grows 240 → 254 px at f96 → f97, in line with its neighbours (+10, +14, +14, +18, +21 px). | — |
| "A red-to-orange step at f145" | **NOT SUPPORTED.** The mean hue rises smoothly over f140–150 (16.0° → 19.5°, 0.2–0.6° per frame). | — |
| "The blades fade in place rather than stream past" (f170–192) | CONFIRMED as described. It is the designed fade before the lens (alpha falls from 0.6 m to 0.12 m from the camera) while the camera decelerates. | Unchanged; for the Director's eye. |
| The landing rise, the long static hold, MICAF arriving after STUDIOS | As v03 (designed: D-B6, D-B8). | Unchanged. |

The proof rounds that changed the design (contact sheets in `proof1/` to `proof5/`):
- **Proof 1** (172 blades from 0.3 m behind the doorway, faces at 0.30, a near layer of 22 small blades):
  - the open M was filled edge to edge with red blades at f78–90;
  - after the crossing the blades massed into two soft clouds either side of a 45° black channel, so it was still a wash;
  - what worked: the far M's outline lighting first (f94–98), and red to orange over the tunnel.
- **Planned M-shaped gates, never built:** frames of the window frame's band every 1.3 m, for the camera to dive through.
  - **MEASURED before rendering** (`--profile`, SF_GATE): each would cover **10–20 % of the lit far M** at some frame
    (f93–125).
  - The cause: the camera's axis runs through the M's narrow Bridge, so an M scaled about it crosses the far M's
    pillars.
  - The check stays in the script (`gate_cover`); see the lessons.
- **Proof 2** (rings of 10 blades at a fixed size, faces at 0.15, 90 scattered blades): only 32 of the 60 ring blades
  cleared the corridor test, so no ring read; the two masses stayed.
- **Proof 3** (rings sized to the corridor at their depth, pushed out until clear: 72 of 72 placed): the tunnel became
  rings round a black pocket with the far M at its centre. Distant blades still overlapped into an orange haze, and
  v03's large scattered blades massed near the camera.
- **Proof 4** (dimming with depth, smaller scattered blades): render 1.
- **Proof 5** (rings only, every 1.1 m, the slow push held to 4.0 s): render 2. The sheet showed a dark doorway, the
  outline drawn, the far M outlined (f76–100) and rings round the far M with black between them (f124–184).

## The timeline (render 2, from `blocking_log.json`)
| Time | Frames | Beat |
|---|---|---|
| 0.06–1.9 s | f2–46 | As v03: the M is built, then held readable (the push starts at 1.3 s, under 0.3 px per frame until 1.9 s). |
| 2.3–4.0 s | f56–96 | 0.7 m/s held. The face dissolves (alpha 0.48 at f68, 0 at f78); behind it, black. The window frame stays. |
| 3.0–3.85 s | f72–92 | **The ignition.** The wave leaves the doorway at f72 (face alpha 0.22) and reaches the far M at f92. |
| 3.85–4.83 s | f92–116 | **The answer.** The far M's outline lights (f92–97), then its face fills (f98–116). |
| 2.8–4.4 s | f68–106 | The whole outline in frame with the face at alpha ≤ 0.5 (render 1 and v03: to f96). |
| 4.0–5.2 s | f96–125 | The camera accelerates to 2.2 m/s and passes the doorway's face at f123/124. |
| 5.2–7.0 s | f124–167 | The corridor: 6 rings, one every 12 frames; 72 blades in frame at f124, 45 at f150, 24 at f168. |
| 7.0–8.0 s | f168–190 | Deceleration starts; the last blades leave (8 in frame at f184, the last at f190). |
| 8.0–10.0 s | f191–240 | As v03: the M alone on black, landing on the lock-up's 30 mm equivalent. |
| 9.7–15 s | f233–360 | As v03: the type, the hold, the exit. |

## Measured (scripts, not opinions)
Each version's windows are placed from its own first frame inside the window, c: f124 for render 2, f113 for render 1 and v03.

| Check | v04 render 2 | v04 render 1 | v03 | Note |
|---|---|---|---|---|
| **The wash** (c+27 to c+35): share of the frame lit; std of the lit pixels' value | **30–45 % lit; std 54–56** (f151–159; at f140–148: 33–45 %, 53–54) | 58–63 %; 51–53 | 88–92 %; 16–17 | **More than half of the frame is now black in mid-corridor**, and the lit part spans more than three times v03's value range. |
| **Motion on screen in the corridor:** mean frame change c+1 to f167 (minimum) | **17.6 (12.0)** | 22.7 (17.9) | 4.8 (3.3) | 3.7 times v03; below render 1 (60 fewer blades). |
| **The drop after the window:** min(c−2…c+3) / max(c−8…c−4) | **0.46**: 34.5 (f121) → 14.4 (f124), 20 again by f127 | 0.36: 35.2 → 12.5, 20 by f117 | 0.16: 28.1 → 4.5, 8 by f120 | Still a dip as the window frame leaves, a third as deep as v03's, recovering in 3 frames. |
| **Colour:** mean hue of the non-black pixels, c → c+17 → c+37 → c+55; share of the rise by c+17 | 4.6° → 12.5° → 20.9° → 22.1°; **0.45** | 6.2° → 11.8° → 19.5° → 23.0°; 0.32 | 18.6° → 21.6° → 22.9° → 23.4°; 0.59 | Red to orange runs across the corridor. The corridor is 11 frames shorter, so a little more of the rise comes early than in render 1. |
| Tunnel colours, non-black pixels, c to f167 | median (98, 40, 17); 95th (233, 102, 42); hue −1° to 26°; value median 98 | median (124, 46, 21); hue −1° to 26° | median (247, 130, 58); hue 9.8° to 25.2° | Hues stay inside the brand ramp. Most lit pixels are the faint faces (darker shades); full brand colour only on the outlines and the near blades. |
| **The window:** whole outline in frame with face alpha ≤ 0.5 (every 2nd frame) | **f68–106 (20 samples)** | f68–96 (15) | f68–96 (15; one more at f112) | **The doorway is a whole frame on screen for 0.4 s longer.** |
| **The ignition:** lit share inside the window's box | 85 % (f74, face) → **39 % (f78, the dark doorway)** → 46 % (f82–94, the corridor lit) → 33 % (f110) → 51 % (f118) | 85 → 41 → 55 → 43 % | 86 → 64 → 62 → 45 % | The doorway is dark for about 4 frames before the corridor lights. |
| **The far M:** mean value of a 9×5 px box at the frame centre; its width | **0.4 (dark) to f92**; 142 (f96, outline) → 204 (f108) → 240 (f116); 30 px at f108 → 55 px at f168 | the same values to f116; 28 px at f100 | 236–240 from f80 | **The answer is complete 8 frames before the crossing** (render 1: at f116, 3 frames after its crossing at f113). From f108 its width is v03's, so nothing in the corridor cuts into it. At f96–104 the centre component merges with the window's content. |
| camera_qc, push (f1–123) | FAIL, SUBJ-IN-SAFE at f123 only | FAIL at f112 only | the same as render 1 | The same boundary artefact as v03, now at the later crossing: the camera is about 1 cm from the face it passes through. |
| camera_qc, tunnel (f124–168) | FAIL, CAM-JERK-KICK at f126 | PASS | PASS | **A track-boundary artefact (VERIFIED):** the acceleration ramp ends at f125, two frames after the tunnel track starts. The same camera checked as one track over f100–167 passes CAM-JERK-KICK and CAM-ACCEL-KICK (`qc/checks/camera_f100_167_joined.md`). The ramp's end is the same smoothstep as v03's (jerk −5.8 → 0). |
| camera_qc, landing + lock-up | PASS | PASS | PASS | |
| video_motion | PASS; WARN VID-PAN-SPEED 44.5 %W/s, VID-PAN-KICK at f2 only | the same | PASS; kick at f3 | No pops, no cut-luma. |
| Frame change: runs of 4+ frames under 1.5/255 while the camera moves | f33–71, **f191–239** | f33–71, f192–239 | f33–75, f79–82, f188–239 | The landing alone on black is unchanged (D-B6). |
| Near-black share of the frame during the exit (f152, 160, 172, 180, 188) | 59, 62, 68, 82, 90 % | 49, 54, 58, 78, 85 % | 15, 26, 48, 72, 96 % | |
| media_inspect, declared windows | FAIL | FAIL | FAIL, identical windows | MEDIA-BLACK 14.58–14.96 s, MEDIA-FREEZE 0.96–1.71 s and 10.96–14.25 s: the slow ends of the curves, as in v01–v03. |
| **Lock-up:** f240, f260, f300, f340, f352 | **identical** to v03 and render 1 (largest pixel difference 0) | identical | — | So v03's identity results stand: against v02's lock-up 21 and 31 px differ at 1600×667; against the logo, mark BOUNDARY-P95 0.511 % FAIL (limit 0.5), mark + type PASS. |
| Both frame bands (`--profile`) | window frame: a simple 17-point polygon inside the M's box; the far M's outline band (40 px, 7.2 cm): the same | the same | 23 points (arcs) | Square caps instead of arcs. |
| Render cost | 283 s, median 0.69 s per frame | 259 s, 0.53 s | — | |

Not measured: sound (the test is silent); the brand colour at the lock-up against the master (blocking stage).

## My own stills check (`motion-prompt-writer`, "before you finish"), OBSERVED
From `qc/stills_432.png` and `qc/stills_200.png`, one still per second:
- **4 s is the strongest frame.** The outlined doorway frames the lit rings, which converge on the far M in its outline.
- **6–7 s:** rings of separate blades round the far M with black between them, red turning orange. 7 s is the cleanest.
- **5 s:** the window frame passes (thick red and orange bands at the edges) with the rings already round the far M.
- **3 s:** the dissolving face still reads mostly as the M dimming.
- **8–9 s are the weakest:** the M alone on black while it lands (D-B6), the "small object floating in empty space" the
  skill warns against.
- **At 200 px** the doorway, the rings and the far M read at 4, 6 and 7 s; 5 s is busy.

## The critic on render 2 (zero context), and my checks
The notes are in `review/critic_1.md`. The critic had only the strips, the onion skin, the motion plot and the contact
sheet; it had not seen render 1, this report or the script. It named the rings, the far M and the doorway unprompted.

| Critic issue (severity) | Check | Verdict |
|---|---|---|
| **3. The blades do not fade before they reach the lens** (f123–188; weakens). The critic's most important problem, together with 2. | `qc/checks/blade_exit_depth.py`: the depth at which each of the 72 blades leaves the 30 mm frame. **60 % leave while still beyond the fade's start (0.6 m)**; the median blade leaves at 0.71 m with its fade factor still 1.0; the most faded leaves at 0.30. | **CONFIRMED (VERIFIED by the scene's geometry, matching the frames).** The fade is set by distance to the lens, but blades off the axis leave by the frame's edges first, so it mostly happens off screen. A fix (not built): fade each blade over the last part of its own path to the frame edge. |
| **2. The doorway's outline turns into heavy slabs at the crossing** (f109–122; weakens). | The window frame is a 2.5 cm band. Projected at the 30 mm lens it is 3 % of the frame height at f99, 8 % at f116, **16–22 % at f120–121**, and more as it leaves. | **CONFIRMED.** The band has no near fade (the blades have one). v03 and render 1 had the same slabs; render 1's critic also saw them (its issue 6). A fix (not built): thin or fade the band in the last 0.5 m before the lens. This touches D-B7. |
| **4. A brightness beat once per ring; pan-kick markers** (f112–182; cannot be judged from strips). | Brightness peaks at f128, 139, 151, 162, 172 and 185, 10–13 frames apart. VID-PAN-KICK fires **at f2 only**. The far M's centre moves 1.7 px across and 1.1 px vertically over f130–184; camera_qc measures 0.00°/s of view rotation. | **The beat: CONFIRMED** (one ring every 12 frames, as designed). Whether it strobes needs normal speed. **The kicks: NOT SUPPORTED.** The markers the critic saw are the pan-speed warnings, not camera kicks. |
| **5. The corridor lights up seen only through a keyhole** (f77–122; weakens). | The light-up (f72–92) and the answer (f92–116) happen while the whole doorway is in frame (to f106). The rings first read after the crossing (f124), as in my stills check. | **CONFIRMED as described.** Render 2 gives the wonder beat time while the camera is slow, but it is seen through the M's shape: through the doorway the blades read as a diagonal band. Whether it reads as wonder is the Director's call at normal speed (D-B10). |
| **6. A risk of a wash at f123–144** (weakens or polish). | Lit share 54 % at f127, 34 % at f132, 32 % at f164 (render 1: 58–63 % at f140–148; v03: 88–92 %). | **CONFIRMED for f125–131:** a short densest moment right after the crossing, when the first ring and the doorway's band are on screen together. After it, about two-thirds of the frame is black. |
| **7. Leaving the corridor may feel like braking** (f182–200). | The camera decelerates from f168 (designed) and the last blade leaves at f190; then a low-change run f191–239. | **CONFIRMED as described.** It is the same as v03 and render 1 (D-B6). |
| **1. The pieces appear in place instead of sliding in** (f1–24). | f1–55 are v03's picture within 1 level (v03's build, unchanged). v03's critic raised it too. | As v03. It is open with D-B5 (timing); not changed in v04. |
| **8. The landing reframes upward; 10. the static end and short fade; 11. MICAF smaller than STUDIOS** | The lock-up is identical to v03's (the lock-up's own composition, D-B8). | As v03; designed. |
| **9. The opening M slightly off centre.** | The opening M's box centre at f34 is at 47.9 % of the width, the lock-up M's at 49.9 %. | **CONFIRMED, 2 % of the width.** The camera's axis runs through the Bridge (P) so the dive goes through the M's cut. Polish. |

**The critic's strongest images:**
- **f132–140:** concentric red rings of 45° blades round a small glowing M, "the clearest picture of the corridor
  through the brand's colour". Render 1's critic found no readable rings at all.
- **f164:** orange rings with more air.
- **f77–84:** the solid M becoming a thin-outlined dark door with red hatching behind it.
- **f99:** "the best promise frame".

**Where it loses elegance:** f116–122 (the slabs), f125–131 (the dark-red overlap) and f150–168 (bright slabs cut by
the frame edges). The first and last of these are issues 2 and 3, which have cheap fixes.

### What a render 3 would change (PROPOSALS, not built)
1. **Fade each blade on screen:** set its near fade from its own frame-exit depth (median 0.71 m, range 0.30–1.27 m)
   instead of a fixed 0.6 → 0.12 m. Every blade would then thin out before it leaves by an edge.
2. **Fade the window frame's band near the lens** (D-B7), so the crossing loses its slabs (f116–122).
3. Optionally, start the rings 0.3 m deeper, so the first ring and the doorway's band are not on screen together
   (f125–131).

## Copy risk against the Netflix sting
- **Unchanged (D-B1 is open):** the first 2.3 s, the mark on black assembled left to right, a readable hold, then a push.
- **Different from v03 and further from the sting** (INFERRED): no coloured wall or bars; outlined glass blades at the
  mark's 45° in rings; a wave of light ahead of the camera; the destination answering. The sting's ribbons and its
  coloured stripes have no counterpart here.

## Open questions for the Director
- **D-B9 (new): "more animatic".** I read it as *more animated*. MEASURED: about 3.7 times v03's motion on screen in the
  corridor. If you meant an animatic in the film sense (boards with timing and temp sound), say so.
- **D-B10 (new): the ignition and the answer.** It is v04's "wow" beat.
  - The corridor lights ahead of the camera.
  - The far M stays dark until the light reaches it, then lights outline first.
  - In render 2 the camera holds its slow push through both and crosses 8 frames after the answer.
  - Keep, change or drop?
- **D-B11 (new): the glass blades in rings.** They replace v01–v03's broad panes. Their faces are darker shades of the
  brand colours; the full colours are on the outlines. Keep this look for B?
- **D-B6 (the ending), D-B7 (the window frame, now square-capped), D-B8 (the 30 mm lock-up camera)**: still open.
- **D-B1 (copy risk), D-B2 (panes), D-B4 (cuts dark), D-B5 (timing)**: as in the v01 report.
- **Sound:** `title-sequence-3d` says a silent piece feels unfinished. The sync points are ready:
  - the ignition (f72);
  - the answer (f92, filled by f116);
  - the crossing (f124);
  - the rings (every 12 frames from f124 to the last blade at f190);
  - the landing (f240).
