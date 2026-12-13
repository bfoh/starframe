# MICAF ident 01: Direction C "The Bridge slides home", blocking motion test v01 (4 Dec 2026)

## The Director's words (verbatim)
- "Yes, fuller board" (the 12-beat C storyboard, `storyboard/STORYBOARD_C_FULL_*.png`)
- "make a motion test of direction C"
- "show me the video when it's done"

Nothing here is approved. Direction A ("Light in the cut", v14) is still the chosen direction (D-3). This is the first
moving picture of C, made so the Director can judge the idea in motion.

## Files
| File | What |
|---|---|
| `blocking_C_v01.mp4` | 15.0 s, 360 frames @ 24, 432×180 (2.40:1), H.264 CRF 16, silent |
| `review/review.mp4` | the same at normal speed with a caption band above the picture |
| `review/strips/`, `onion.png`, `motion.png`, `contact.png` | every frame, motion trail, per-frame change / pan / luma |
| `review/critic_1.md` | one zero-context critic (evidence, not approval) |
| `frames/f0001–f0360.png` | the frames (f183–260 are pass 2, see "Fixed during the run") |
| `blocking_c.blend` | the animated scene (keyed on every frame; scrubs) |
| `blocking_log.json` | every frame's state: shot, piece travel, seam gaps, lights, card, faces, type, floor |
| `tracks/`, `cutlist.json`, `qc/` | plan files and every check below |
| scripts | `../../../scripts/blocking_c.py` (scene + render), `blocking_c_idcheck.py` (lock-up masks), `qc_c_v01.sh` |

## What was built
- **Scene:** the C storyboard's own scene (`storyboard/scripts/sb_build.py`): the traced logo (TRACE-IOU 0.9988) cut into
  Red pillar, Bridge and Orange pillar, 0.24 m deep, on a dark glossy floor, with a rim, a key and a glowing card
  behind the pieces (the light seen through the gaps).
- **Stage:** blocking (Cycles CPU, 4 samples + OIDN, no motion blur), every job under `nice -n 19`.
  - 432×180 instead of 320×180, so the board's 2.40:1 framing holds at the blocking height.
  - The clay override is off: C is about the light in the closing gaps (v14 kept its light the same way).
- **Shots** (the board's cuts; t = f/24, as the board):

| Shot | Frames | Time | Board | Camera |
|---|---|---|---|---|
| S1 | f1–52 | 0.04–2.17 s | C01–C02 | wide, low three-quarter; slow creep in (ease in) |
| S2 | f53–81 | 2.21–3.38 s | C03 | floor level, 45 mm, on the Bridge as it starts to rise; drifts in and tilts up |
| S3 | f82–114 | 3.42–4.75 s | C04 | wide, low; slow 8° arc to the right |
| S4 | f115–141 | 4.79–5.88 s | C05 | reverse three-quarter, 35 mm, slow push |
| S5 | f142–165 | 5.92–6.88 s | C06 | back to the left three-quarter, pushing in |
| S6 | f166–182 | 6.92–7.58 s | C07 | 85 mm macro up the Bridge–Orange seam |
| S7 | f183–360 | 7.63–15.0 s | C08–C12 | one arc into the frontal lock-up (f183–250, min-jerk), then locked |

- **Pieces:**
  - The Bridge leads: it starts rising out of the floor at 1.7 s. The pillars start at 2.0 s.
  - The pillars reach home at 7.45 s (f179); the Bridge seats last at **7.50 s (f180)**.
  - Monotone splines through keys taken from the board, with a heavier start and a long brake.
  - The last 15 mm of the seam take f166–179, so the hairline closes inside the macro.
- **The Bridge rises up its seams' bisector (55.9°), not 45° as the board stills drew it** (DERIVED from the trace).
  - The seams run at 54.2° and 57.6° and open 2.5° downward (PLAN §9).
  - A 45° path cuts 0.225 × its remaining travel into the Red pillar once the pillars are home.
  - The bisector leaves 3.0 % of the remaining travel as clearance on both seams.
- **Light:**
  - The rim comes up 0.25–1.8 s and the key about 1 s later.
  - The back card is 0 through S2 and arrives on the S2→S3 cut, peaking at the seat (strength 12).
  - After the seat, only the true cuts keep the light.
  - In the arc, the faces rise to the brand gradient (emission 1.0, albedo 0) and the floor and the world fade to black
    by 10.0–10.4 s.
- **Type:**
  - MICAF STUDIOS fades in 10.6–12.1 s (display-linear), as the camera lands.
  - It holds still to 14.2 s.
- **Exit:** the faces and the type go first (14.2–14.9 s) and the light in the cuts last (to 14.95 s). The first and
  last frames are black.
- **Not built:**
  - the board's glint during the hold;
  - sound;
  - haze;
  - a slot in the floor for the Bridge (it passes through the floor);
  - bevels.

## MEASURED
| Check | Result | Value |
|---|---|---|
| Render (pass 1, 360 f) | — | 273 s; median 0.60 s, max 2.61 s a frame (i7-4770HQ CPU) |
| Render (pass 2, f183–260) | — | 98 s; median 1.25 s a frame |
| Piece clearance (2D, every frame before the seat, `blocking_log.json`) | PASS | no overlap; min seam gap 0.004 mm at f179 |
| MOT-* pillars (final pose, accel kicks, penetration, hover, depth share) | PASS | `qc/motion_pillars.md` |
| MOT-* Bridge (final pose, accel kicks, depth share) | PASS | the floor check is not applied: it rises through the floor by design |
| camera_qc S1–S5, S7 | PASS | S7 CAM-CROSSING **WARN** 1.86 s (rule of thumb ≥ 7 s; rotation-only estimate of the arc) |
| camera_qc S6 | FAIL, by design | SUBJ-IN-FRAME: the macro frames the seam; the Bridge's centre is outside the frame (as board C07) |
| cut_qc | FAIL, by design | the same S6 subject; all cuts are declared "break" (angle changes), so screen matching is not checked |
| video_motion | PASS | **WARN VID-CUT-LUMA at f53**: mean luma 0.134 → 0.367 into the floor-level close-up |
| media_inspect (declared windows: black 0–0.6 and 14.85–15.0 s, freeze 10.40–10.65 and 12.10–14.20 s) | **FAIL** | black at 14.75–14.96 s; frozen 10.38–10.96 and 11.88–14.25 s |
| media_inspect (beat windows: exit 14.2–15.0 s, lock-up 10.35–11.0 s, hold 11.85–14.3 s) | PASS | all the black and stillness is inside the designed exit and hold |
| Lock-up silhouette, mark only (f300 mask vs `identity/ref/mark_ref_1600.png`, bbox-aligned) | IoU **0.9924** PASS | BOUNDARY-P95 0.511 % FAIL (1.41 px; limit 0.5 %); precision 0.9956, recall 0.9968 |
| Lock-up silhouette, mark + type (vs `lockup_ref_1600.png`) | IoU **0.9798** FAIL | limit 0.98; precision 0.9868, recall 0.9929 |

Notes on the measurements:
- The media FAIL is a window I declared too tightly (the exit reaches black at 14.75 s, inside the designed
  14.2–15.0 s exit). It is shown as run, not re-labelled.
- The lock-up and the hold are dead still on purpose: the glint is not built. A still hold is a choice the Director
  should make (cinematic-ident: "nothing is half-still").
- **Identity, INFERRED:**
  - The mark matches as well as v14 did (0.9926). The C pieces are straight extrusions, 4× deep, but at the 135 mm
    lock-up only 0.44 % extra pixels show.
  - The type misses 0.98 by 0.0002 at 1600 px wide. v14's type also passed only at 3× zoom (lesson: the 1 px floor of
    SIL-BOUNDARY-P95). This is not a type-zoom test, so it is not settled.

## Fixed during the run
1. **The back card read as a grey slab** in S2 (proof f73) when it was just starting to glow.
   - It now stays at 0 through S2, and its light arrives on the S2→S3 cut (checked on f73, 81, 82, 85).
2. **The floor popped off at f240** (pass 1: mean luma 43.9 / 36.7 / 17.4 at f238–240).
   - Fading its Specular to 0 still left a grazing reflection.
   - Faded through a mix to black instead, the same frames read 19.6 / 17.9 / 17.4.
   - Cause VERIFIED; lesson 2026-12-04 "Fading a glossy floor…".
   - Pass-1 frames f183–260 are kept in `pass1_f183-260/`.
3. **Storyboard arrows** (earlier today): projected through a stale camera. That is fixed in `sb_c_full.py`; lesson 159.

## OBSERVED (my look at the frames; not a critic)
- **The squeeze reads.** The hairline narrows from f166 (15 mm) to f178 and is gone at f179. The Bridge seats at f180,
  and the cut to the wide shot comes at f183.
- **The hairline takes a green or cyan tint** at f176–177. INFERRED: the denoiser on a sub-pixel line at 4 samples.
- **The back card is a hard-edged white rectangle** above the pieces in S3–S5. It reads as a lightbox more than as
  light. This is a look-dev question.
- **The cut into S2 (f53) jumps brighter**, because the floor reflection fills the close-up (see VID-CUT-LUMA).
- **The arc (f183–250)** pulls back from a near full-frame mark to the lock-up while the lens lengthens 48 → 135 mm.
  The world falls away under it.

## Critic (zero context; evidence only; `review/critic_1.md`)
The critic read the every-frame strips, motion graph, onion and contact sheet; it did not play the video.

**Its most important problem:** the build and the seat are split across six hard cuts. So:
- the pieces are never seen converging in one framing;
- the light jumps back up at each cut instead of being squeezed steadily;
- the "continuous arc" begins with a cut (f182/183).

**Its other points:**
- the seat has no weight (blocks);
- nothing visibly moves in the opening (weakens);
- the brand colours show before the payoff (weakens);
- a hairline colour fringe, possible jitter in the arc, and a short exit (polish).

**Checked against the data by the main session:**
| Critic claim | Status | Evidence |
|---|---|---|
| A one-frame in-between at each cut (INFERRED by the critic) | **Not supported** | PNG frame-to-frame mean \|d\| at each cut: one spike (0.22–0.28); the frames either side are 0.001–0.010 |
| The seat arrives soft, with no impact | **Confirmed (MEASURED)** | Bridge speed 0.0091 → 0.0034 → 0 m/s at f178–180 against a 0.080 m/s peak (f107); the splines end at rest by design |
| Nothing moves in f25–52 | **Confirmed (MEASURED)** | by f52 the pillars have done 0.5 % of their travel and the Bridge 3.3 %; the board's C01/C02 states are the same |
| "By f82 the pieces are nearly together" | **Not supported** | at f82: pillars 21 %, Bridge 26 % of their travel; the wide S3 framing makes 0.33 m gaps look small |
| The light jumps up at the cuts | **Confirmed (MEASURED)** | `review/motion.png`; VID-CUT-LUMA WARN at f53 (0.134 → 0.367) |
| Jitter in the arc | **Not in the camera path** | camera_qc S7: no accel, jerk, step or angular kicks. INFERRED: the ripple is the image measure on the glare and the fading floor |
| Brand colours visible from the start | **Confirmed by design** | albedo 0.8 under the rim and key shows the brand ramp; the board panels did the same |

If a v02 is wanted, the evidence points to (INFERRED, not tested):
- fewer cuts, with one continuous framing for the build, perhaps one cut to the macro;
- a seat that arrives with speed and stops hard, with a short settle;
- darker pieces (low albedo) until the arc, so the brand glow is a beat;
- the motion starting inside S1.

## Open questions for the Director
- **D-C1. Does C move you?** Seeing it in motion, should C continue next to A, replace A's opening (the PLAN's
  "option worth considering"), or stop here?
- **D-C2. Cutting.** Should C keep six cuts in 7.6 s (the board's rhythm: shots of 52, 29, 33, 27, 24 and 17 frames,
  quickening to the seat), or become fewer, longer shots, closer to one continuous move?
- **D-C3. The Bridge's entry.** Should it rise through a solid floor (as now), out of a slot or trench in the floor,
  or from below the frame with no floor at the seam?
- **D-C4. The hold.** Keep it dead still (as now, 2.1 s), or add the board's slow glint along the cuts?
- **D-C5. Sound.** Should the seat (f180) be the drum hit? micaf_sound is kept in `library/`, not approved.

Next stage, only if asked: motion proof (480×270, blur on), or the fixes above.
