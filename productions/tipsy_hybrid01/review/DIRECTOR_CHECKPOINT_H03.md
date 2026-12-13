# Director checkpoint H03: revised keyframes A, B, C (22 Nov 2026)

**Status: REVISION DELIVERED FOR REVIEW. Nothing is approved.**
- Stills only (1280x720, Cycles CPU, nice 19).
- No animation, no Seedance or other credits, no EffectCraft finishing.
- No change to the master geometry (the smoothed geometry is a separate proposal).
- The H02 renders and scenes are untouched.
- I stop here and do not start the next stage.

## Look first
| §9 deliverable | File (under `hero/`) |
|---|---|
| 1–3 Revised A, B, C | `renders/H03_A_v3/A_0001.png`, `renders/H03_B_v3/B_0001.png`, `renders/H03_C_v3/C_0001.png`; side by side: `review/H03_keyframes_sheet.png`; scenes `scenes/H03_{A,B,C}_v3.blend` |
| 4 Before/after sheets | `review/H03_before_after_A.png`, `_B.png`, `_C.png` (H02 vs H03, measured rows, 2x detail crops of the regions you named); A3: `review/H03_A3_geometry_proposal.png` |
| 5 Top-down scene diagram | `review/H03_scene_topdown.png` |
| 6 Lighting diagram | `review/H03_lighting.png` |
| 7 Camera-continuity report | `review/H03_CONTINUITY_REPORT.md` |
| 8 QC report, original vs revised | `review/H03_QC_REPORT.md` |
| 9 Independent critique, claims verified | `review/CRITIC_NOTES_H03.md` (brief: `review/CRITIC_BRIEF_H03.md`) |

## What changed, in one paragraph
**One world.** A, B and C are now three cameras in one scene, one script with one set of options; lights and world
settings are identical across the three files (MEASURED). The world is:
- navy air that thickens smoothly behind and around the word;
- one dark satin floor;
- a high champagne-white key;
- a glossy-only top card for the bevel glints;
- one red edge card on the T side;
- **no rim lights**, which were the red streak's source.

All three frames use **one 28 mm lens**.

**MEASURED, H02 → H03:**
- gold bevel clipping: A 7.14 % → 0, B 2.0 % → 0, C 6.95 % → 0, with the gold check passing (GOLD-SAT A 0.59,
  B 0.36, C 0.41);
- C red excess under the T: 0.709 → 0.000;
- C base seam step: 0.043 → 0.008;
- C front falloff top to bottom: 4–5 % → 13–17 %;
- C silhouette IoU 0.989 (threshold 0.98).

**Continuity (route model):** the H02 set needed an unmotivated zoom (50 → 20 → 28 mm) and a reversing whip pan
(+134°, then −73°) with a 62 % letter wipe. The H03 set gives a crane down, then an orbit and pull-out: the pan
never reverses and the largest wipe is 40 %.

## What is still not right (MEASURED or VERIFIED, so you don't have to find it)
- **B's horizon is hard:** a 0.091 row step at y 505, worse than H02's 0.023.
  - Cause INFERRED: at 0.5 m camera height the floor near the horizon lies in clear air in front of the haze.
  - Fixable without changing the frame: ground mist near the camera, or a floor that brightens at grazing angles.
    Untested.
- **B's word is still guessable:** a first-time viewer reads "TPS"/"TIPS" plus a pillar. Fewer fronts are visible
  than in H02 (T 753, I 781, P 3799 px against 1084 / 1099 / 4509), but **B4 is not resolved**.
- **B's empty space is not reduced in effect:** letters cover 47 % of the frame (H02 35 %), but most of the gain is
  the Y's near-black sidewall.
- **The dark sidewalls read as void, not metal:** median luma A 0.029, B 0.012, C 0.091.
- **C's fronts have a top-to-bottom falloff but none across the word,** and the critic still sees them as flat.
  C's composition is H02's, raised 3.5 m.
- **C's background is brighter than H02's:** environment median luma 0.127 against 0.034. It was 0.203 before the
  last correction.
- **A's pale blurred shapes are defocused floor reflections** (VERIFIED by probe: they vanish with the floor's gloss
  off). A first-time viewer may read them as smoke.

## Decisions only you can make
**D-H3-1: A3, the smoothed P/S geometry (brand geometry; your approval needed).**
Proposal `C2_smooth_v2`:
- largest outline shift 19 mm on 20 m letters (p95 10 mm);
- S curvature noise 2.69° → 0.94° rms;
- rendered identity in C: IoU 0.9991 against the master (98 px differ, all one pixel wide along P and S);
- OBSERVED (mine): in A, the bevel highlight along the S runs without the kink the master shows (sheet: `H03_A3_geometry_proposal.png`).

(The first proposal was invalid; I caught it and replaced it.)

Options:
- (a) adopt as the master for the film;
- (b) keep the traced master;
- (c) use it only for close-ups (not recommended: two geometries in one film).

**D-H3-2: A's direction.**
H03 A looks down along the tops, so receding letters are visible. The critic: "reads as a row of 3D letters, close up";
H02 A was "more abstract and mysterious". The H02-side view (probe a3) breaks the route: a +128° pan and a 74 % wipe.

Options:
- (a) keep H03 A;
- (b) a tighter H03-side framing that hides the receding letters (untested; route-compatible);
- (c) the abstract H02-side A, accepting a cut between A and B.

**D-H3-3: B's composition.** B4 (word not readable) and B1 (empty space) are not met. Options to test:
- (a) move closer and lower beside the Y so its stem and arm occlude more of T/I/P, and the receding letters fill the
  frame;
- (b) keep this framing and conceal by darkness (letting T/I/P fall into shadow);
- (c) your own framing note.

Each is one still probe. The horizon fix above goes with whichever you choose.

**D-H3-4: How shaped the light should be.** The critic's main point: the fronts read as flat fields and the sidewalls
as black. Options:
- (a) a stronger raking key from one side, with visible falloff along the word, plus a low sheen on the dark sidewalls
  so they read as metal;
- (b) keep the present restraint.

(a) changes all three frames together, since it is one world.

**D-H3-5: C's camera and composition.**
- I raised C's camera from 1.5 m to 5 m. That moved the horizon behind the letters' lower quarter and removed the
  seam, and the silhouette still passes (IoU 0.989). Approve the height?
- The framing is still H02's (centred, frontal, 28 mm, 82 m), and the critic says authority is unchanged. Keep it,
  or explore a lower and closer hero angle?

**D-H3-6: Palette levels.**
- **Background:** H03 C is navy (environment luma 0.127); H02 C was near-black (0.034). Go darker?
- **Gold:** A's close-up gold reads richer, toward brass (GOLD-SAT 0.59), than the thinner champagne edges in B and C
  (0.36 / 0.41). Same material, different scale. Is the champagne you want nearer A or C?
- **Exposure:** C is +0.7 EV brighter than A and B. In the move this is an iris pull over B → C. Keep, or match?

**D-H3-7: The red accent.** Red is now one glint on the T's left edge (the critic: "could read as a colour fringe");
A and B show none.

Options:
- (a) keep it this restrained;
- (b) strengthen it;
- (c) move it where A or B can see it.

## Evidence notes
- Everything above labelled MEASURED comes from `hero/qc/H03_qc.json` via `review/H03_QC_REPORT.md`.
- The critic's observations and my verification of each are in `review/CRITIC_NOTES_H03.md`: 4 claims contradicted (in part or whole),
  2 not confirmed.
- QC and critic notes are recorded in `gates.json` (lookdev): A passes; B fails LIGHT-SEPARATION; C fails letter
  LIGHT-HIGHLIGHTS (white fronts count as highlights; H02 failed it too).
- **No gate is approved.**
