# Camera continuity across cuts and transitions

A cut or transition must keep (or deliberately break) three things: screen geography (subject position, size, direction), motion (camera velocity through the join) and brightness/colour.
STARBOY's and HOME MADE's worst defects cluster at joins: jump cuts, a crossed line, a "hidden" join inside a white-out, and a night arriving in four frames.
Measure each join from both sides with the plan (`camera_qc` metrics) and the pixels (`video_motion.py`). Whether a join *works* is the Director's call at normal speed.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - Join demos (suite, 20 Nov 2026; details in [handoff-and-connected-cuts.md](handoff-and-connected-cuts.md)):
>   - `handoff`: a truck handing off to an orbit at f73. cut_qc CUT-CAM-VEL 0.0018 and CUT-CAM-ROT 0.009 deg/s at the join.
>   - `handoff --opt variant=naive`: the same moves keyed back to back. CAM-STEP-JUMP and CAM-ANG-KICK at f72–73; CUT-CAM-VEL 0.32.
>   - `cut_match`: side truck to a 3/4 tracking angle on the same side. CUT-POS-JUMP 1.7e-7 W.
> - The camera numbers that bound a join are in `camera-moves.md`: dolly 7.475 s, orbit 7.592 s and ascent 9.52 s crossing, all PASS, with eased ends ≤ 2 % of peak.
> - `scripts/cut_qc.py` now measures screen position, screen direction, the 180° side and camera-motion continuity across a cut list. Its matching thresholds are practice notes.
> - Pixel-check defaults in `film-quality-production/scripts/video_motion.py`:
>   - VID-CUT-LUMA: ≤ 0.15 mean-luma jump across a cut, on a 0..1 scale (≈ 38/255, derived). WARN.
>   - VID-PAN-SPEED: ≤ 14.3 %W/s (WARN). VID-JITTER: ≤ 0.05 (WARN).
>   - VID-POPS: one-frame change spikes that are not cuts. WARN.
>   - All of these are WARN severity: they flag, they never gate.
>   - Cut detection (`media.cut_candidates`, revised 20 Nov): a global jump (> median + 8·MAD, min 0.06), OR a local jump (≥ 3× the median of ±6 neighbouring frames, min 0.03), OR a collapse of the phase-correlation peak. The global rule alone missed all four STARBOY sea/ascent cuts (frame differences 15–31 levels against a threshold of 43); the combined rule finds them. Cuts whose background continues can still be missed: pass the edit list with `video_motion.py --cuts`.
> - Audit measurements (not from this library) are cited per section below.

## Tools common to all sections

```python
import sys; sys.path.insert(0, "lib")                    # STARFRAME root
from starframe import motion as M
a, b = M.load_track("A/track.json"), M.load_track("B/track.json")   # one export per shot
ca, cb = M.camera_metrics(a), M.camera_metrics(b)
sa, sb = M.screen_metrics(a, "Hero"), M.screen_metrics(b, "Hero")
print(ca["summary"]["end_speed"], cb["summary"]["start_speed"])       # motion through the join
print(sa["summary"]["end_xy"], sb["summary"]["start_xy"])             # screen position (0..1)
print(sa["screen_speed_pctW_s"][-1], sb["screen_speed_pctW_s"][0])    # screen speed, % width / s
```
- Each `camera_qc.py … --subject Hero` run also writes these values into `OUT/qc_camera_metrics.json`, under `camera` and `subject`.
- Pixels: `python3 ${CLAUDE_SKILL_DIR}/../film-quality-production/scripts/video_motion.py CUT.mp4 --out OUT/qc_video`. It also reads image sequences: `'frames/f%04d.png' --seq-fps 24`, the names `bl.render_frames` writes.
- `cut_qc.py CUTLIST --out OUT/qc_cuts` checks a whole cut list (CUT-POS-JUMP, CUT-SCREEN-DIR, CUT-LINE-SIDE, CUT-CAM-VEL / CUT-CAM-ROT for connected cuts). Its thresholds (0.10 W, 10 %, 1 deg/s) are practice notes until the Director has judged them.

## 1. Screen geography across a cut (position, size, direction)

- **Principle:** at a cut the eye lands where the subject was. Either match the subject's screen position and direction of travel (a match cut), or change size and angle decisively so the cut reads as intended.
  - A small change of the same framing reads as a jump.
  - Reversing the direction of travel reads as crossing the line.
- **When to use:** every cut between camera setups on the same subject or event.
- **Steps:**
  1. Export `track.json` for both shots with the subject in `track`.
  2. Compare the outgoing shot's `end_xy` and screen velocity with the incoming shot's `start_xy` and screen velocity.
     - A match cut has positions close and velocity signs equal.
     - A deliberate change gets a clearly different size, and a different angle (the "30° rule" is a practice note, unsourced).
  3. Keep the direction of travel on screen through a sequence. If the move must reverse, show the camera crossing the line *within* a shot.
  4. Check that the subject stays inside the frame on the first and last frames of each shot (SUBJ-IN-FRAME and SUBJ-IN-SAFE).
- **Scripts:** `camera_qc.py --subject`; `motion.screen_metrics`.
- **References:** SOURCES C4 (shot vocabulary), https://en.wikipedia.org/wiki/Tracking_shot. *Grammar of the Shot* (Bowen, 4th ed., 2017) is listed in SOURCES §1 as "not fetched; details from memory". Do not quote rules from it.
- **Common mistakes** (STARBOY cut table, `audit/STARBOY_AUDIT.md:210-218`; frames in `audit/evidence/starboy/q3_cut_pairs.jpg`):

  | Cut | Problem |
  |---|---|
  | 372→373 | near jump cut, "same screen x positions" |
  | 564→565 | scale jump; Dwennimmen cut by the top edge |
  | 624→625 | "the line is crossed" |
  | 780→781 | "the camera flips from below to above" |
  | 840→841 | "axial jump cut" |

  STARBOY also staged the five symbols in "a single straight row, parallel to the image plane" (`:201`). With no depth change, cuts between such setups only reorder the same screen positions.
- **How to test:**
  - SUBJ-IN-FRAME and SUBJ-IN-SAFE (90 % box) on both shots.
  - Compare `end_xy`/`start_xy` and screen speed as above (no threshold).
  - Use `video_motion.py` on the assembled cut to confirm the cut lands where planned: its cut list must match the edit.
- **Needs Director approval:** whether each cut reads as intended (match, emphasis or break). That is judged in sequence at normal speed, never from paired stills.

## 2. Motion through a cut: match moves

- **Principle:** if a move continues across a cut (a match move, or a cut inside a continuous move), camera velocity and direction must be continuous through the join.
  - The outgoing shot must not ease to rest at the cut, and the incoming shot must not start from rest.
- **When to use:**
  - cutting inside one long move;
  - passing behind an occluder to change setups;
  - a whip or pass-through transition.
- **Steps:**
  1. Simplest and exact: plan **one** move across both shots, then cut inside it.
     - Call the rig once over the whole range, e.g. `R.dolly_track(cam, pts, range(1, 241), …)`.
     - Render each shot's frame range. Continuity then holds by construction.
  2. If the two shots need separate setups, solve shot B's first frames from shot A's last velocity (`ca["position"][-2:]` gives the velocity vector). Ease only the outer ends.
  3. Run camera_qc on each shot **without** `--ease-ends` for the end that carries through, and with it for the outer ends.
  4. Motion blur needs cut-aware keys.
     - STARBOY could not switch blur on, because "`--blur 1` would centre a 180° shutter on keys baked linear across every cut … Blur needs cut-aware keys" (`audit/STARBOY_AUDIT.md:220`, citing `ROUND12_POLISH_DESIGN.md:130-132`).
     - Cycles samples the shutter around each frame (C12: Start/Center/End on Frame; Shutter in frames).
     - Practice note, unsourced: give each setup its own camera object and keys, so that a cut frame's shutter samples only its own shot.
- **Scripts:** `camera_rigs.*`; `motion.camera_metrics` (`start_speed`, `end_speed`, `position`); `bl.bake`.
- **References:** SOURCES C12, https://docs.blender.org/manual/en/3.6/render/cycles/render_settings/motion_blur.html (Blender 3.6); SOURCES C2 (180° shutter), https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial.
- **Common mistakes:**
  - STARBOY cameras were "solved per shot, and some of them hunt or whip": B10 tilted 3.5–4° a frame, B13 whipped 4–6° a frame (`audit/STARBOY_AUDIT.md:222-224`).
  - HOME MADE v2 cut from generated clips with unrelated cameras (A a low push, C2 "locked-off") into a CG camera that starts with a 56.1°/s turn (`audit/HOMEMADE_AUDIT.md:198-201`).
- **How to test:**
  - Within each shot: CAM-ACCEL-KICK, CAM-JERK-KICK and CAM-ANG-KICK empty.
  - Across the join: `end_speed(A)` ≈ `start_speed(B)` with the same direction (there is no script threshold, so set one per shot and record it as a practice note).
  - On pixels: VID-PAN-KICK must not fire at the join frames (it already excludes ±2 frames around detected cuts, so a match move must read as *no* cut).
- **Needs Director approval:** whether the join is felt as one move.

## 3. Transitions: hidden joins, white-outs, pass-throughs

- **Principle:** the story hinge must be on screen as one continuous event.
  - A flash or white-out that hides a change of space or medium reads as a join, not a transformation.
  - Prefer a camera move that passes through something real in the scene (cloud, foreground, a doorway) and comes out in the new space with continuous light.
- **When to use:** changes of world or medium (sea → sky → night; light → film → reel).
- **Steps:**
  1. Write the hinge as one camera move with a real occluder.
     - For cloud passages, follow `horizon-cloud-ascension.md`: progressive layers or a volume, never one opaque card.
  2. Keep the occluder's brightness inside the scene's range. Do not let it clip to a flat white field (section 4).
  3. If two media must join (generated footage and CG), bring the first medium *into* the CG scene, as a matched plate or projection, so the camera move continues. HOME MADE test f-T8 proposes exactly this (`audit/HOMEMADE_AUDIT.md`, case f).
  4. Replace hard cuts into the lock-up with a continuous move. HOME MADE replaced its "hard cut at 23.6" with a continuous pull-back (`audit/HOMEMADE_AUDIT.md:217`).
- **Scripts:** `camera_rigs.*`; `video_motion.py` (luma curve, cuts, pops).
- **References:** SOURCES C5 (crane), https://en.wikipedia.org/wiki/Crane_shot. SOURCES T9 is a sourced studio-logo example: in Maleficent, MPC "hybridized lenses by dissolving between the original and new lens", then the camera pushes over the castle into the film world (https://www.fxguide.com/fxfeatured/maleficent/). Its timing is not stated.
- **Common mistakes:**
  - STARBOY 690→691: "the hidden join is not hidden", and "the night arrives in four frames" (`audit/STARBOY_AUDIT.md:215-216`).
  - STARBOY's cloud was "a fade, not a passage", with nothing passing the lens (`:516`).
  - HOME MADE v2's light-to-film hinge is a white-out between two unrelated spaces (`audit/HOMEMADE_AUDIT.md:144`). Its mean luma peaks at 224/255 at f261 (`:521`), against the master prompt's "Avoid white-out, excessive bloom or overexposure" (`:110`).
  - HOME MADE v1's hinge happened off screen while the camera looked at an empty compound (`:142`, `:215`).
- **How to test:**
  - The transition frames must not show as a cut in `video_motion.py` unless intended.
  - VID-POPS must be empty.
  - HOME MADE f-T1 (proposed, not scripted): no frame may have more than 60 % of its pixels above 240.
- **Needs Director approval:** whether the transformation is *understood* ("The viewer must understand how the movement of the light becomes the reel", HOME MADE master prompt, `audit/HOMEMADE_AUDIT.md:530`).

## 4. Brightness and colour continuity

- **Principle:** exposure and colour change at the speed the story motivates.
  - Across a cut, a large luma or saturation jump reads as a continuity break, unless it is the point of the cut.
  - Within a transition, ramps need time. Several frames of steep change read as a flash.
- **When to use:** every join, and every light change inside a shot (day → cloud → night).
- **Steps:**
  1. Write a light and colour script for the whole film before rendering blocks. STARBOY had none (`audit/STARBOY_AUDIT.md:231`).
  2. Render the joins at the motion stage with both sides, then run `video_motion.py` on the assembled frames.
  3. Shape the ramp for in-shot light changes. STARBOY's proposed night-arrival test (`audit/STARBOY_AUDIT.md:538`, not scripted here): no adjacent-frame change of mean luma above 15 levels, and a ramp of at least 12 frames.
  4. Check render-restart joins: compare PSNR across the join with its neighbours. HOME MADE measured 17.10 dB at f285→286 against 16.92 and 17.49 dB around it, so the join was not an outlier (`audit/HOMEMADE_AUDIT.md:219`).
- **Scripts:** `video_motion.py` (VID-CUT-LUMA, VID-POPS, luma curve in `_curves.png`); `media.luma_stats`, `media.cut_candidates`; the lighting skill's `light_qc.py` for per-frame subject exposure.
- **References:**
  - SOURCES Q1, FFmpeg 7.1 `signalstats` (YAVG, SATAVG), https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/filters.texi. This is the audits' measuring tool.
  - SOURCES Q1 `scdet` (threshold default 10; good values 8–14).
- **Common mistakes:**
  - STARBOY 528→529: an exposure jump, L 150.8→203.7, saturation 124→34 (`audit/STARBOY_AUDIT.md:212`). If L is 8-bit luma (the audit does not state the scale), that is a 0.21 jump, so VID-CUT-LUMA (0.15) would flag it.
  - STARBOY mean Y by section (`audit/STARBOY_AUDIT.md:186-192`):

    | Section | Mean Y | Saturation |
    |---|---|---|
    | act | 99 | |
    | forest | 92–117 | |
    | sea | 180–198 | |
    | ascent | 205.2 | 7.4 |
    | night | 55–77 | |

    AI Critic G: "It plays like three different days" (`:195`).
  - STARBOY night luma ran "196→145→100→81→65 in four frames" (`:520`).
  - HOME MADE: a generated sky measured 33/59/96 against the opening's 71/68/96 before regrading (`audit/HOMEMADE_AUDIT.md:205`).
- **How to test:** VID-CUT-LUMA ≤ 0.15 (WARN severity: the mean of 3 frames before the cut against 3 after), with intended jumps documented; VID-POPS empty (WARN); the STARBOY ramp test above.
- **Needs Director approval:** the light script itself (mood per section) and every intended jump.

## 5. Joins are shots: production practice

- **Principle:** a film built in separately frozen blocks gets its defects at the block joins.
  - STARBOY froze the act by fingerprint and rebuilt the journey behind it (`audit/STARBOY_AUDIT.md:228`).
  - Its defects cluster at 372/373, 528/529 and 690/691 (HYPOTHESIS, `:230`).
- **Steps:**
  - List every join as its own review item with both sides.
  - Re-run both shots' camera_qc and the join's `video_motion.py` whenever either side changes.
  - Never review a join from stills alone.
- **Needs Director approval:** every join, watched in sequence at normal speed. The Director said: "technical QC is not equivalent to cinematic approval" (`audit/STARBOY_AUDIT.md:115`).
