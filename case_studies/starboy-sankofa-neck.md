# Case study: STARBOY, Sankofa's neck transformation (B03, the turn at frames 112–146)

Production: STARBOY MOVIES ident "The Five Legacies", Procession r02. The act (frames 1–372) was **approved by the Director on 18 Nov** and is frozen by fingerprint (`S/r02_freeze_r11.py`).
Written 20 Nov 2026 from `audit/STARBOY_AUDIT.md` §6(c), with the neck code re-read and the in-between poses derived from it. Nothing in the client project was written, moved or rendered.

**Labels.** **VERIFIED** means a measurement or a code reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is attributed.

**Frames** are 1-based frames of the r12d review MP4 (640×360, 24 fps). B03 rests from 111 and the turn runs 112–146.
**Paths:** `S/`, `PV2/`, `R02/`, `DIR/`, `E/` and `SCR/` as in [`starboy-water-crossing.md`](starboy-water-crossing.md).

---

## 1. Summary

- The neck turn the Director asked for (17 Nov) was built as a planar blend between two poses, and he approved the act on 18 Nov ("i like the neckbending though"). This case is therefore about craft headroom, not a rejected shot.
- Code reading shows why the turn passes through a raised, near-straight "stalk" with the head almost at the frame top. The head angle is blended linearly from 90° forward to 120° back, so it necessarily passes through "straight along the neck" on the way.
- The neck is a constant-thickness flat extrusion that bends only in the picture plane. The edge ripple at 121–127 is unexplained.

## 2. Observed evidence

### 2.1 The Director's own words

These quotes are from the audit's transcript extraction (session `b5829649…`). I did not re-read the STARBOY transcript. The two 17 Nov quotes are, however, reproduced verbatim in code comments (`S/r02_plan.py:167-168` and `:178-180`).

- 16 Nov: "Only Sankofa receives a sufficiently recognizable transformation." (`DIR/DIRECTOR_R02_FORMATION_ADDENDUM_2026-11-16.md:10`)
- 17 Nov 00:36 (queued): "let the sankofa neck turning look natural. let it appear as a bird which turns it's neckwards. let it just extend the neck backwards instead of the current mechanical shift we see."
- 17 Nov 17:51, with Image #22 ([`E/c0_director_image22.jpg`](../audit/evidence/starboy/c0_director_image22.jpg), an earlier iteration with the neck upright and the head up): "for the sankofa, the bird must emerge like a normal bird whose head points forwards before bending the neck backwards. i like the neckbending though. maintain every other parts"
- 18 Nov 20:01: "approved" (the act).

### 2.2 On screen (auditor observations; I re-viewed both sheets)

| Frames | What is visible | Evidence |
|---|---|---|
| 104–110 | The neck is an S with the head pointing forward: the "normal bird". | [`E/c1_B03_neck_104-146.jpg`](../audit/evidence/starboy/c1_B03_neck_104-146.jpg) |
| 116–128 | The neck straightens into a tall, near-vertical column, and the head reaches the top of the frame. | same |
| 134–146 | The neck curls back into the verified C pose. | same |
| 121–128 (crop) | The neck is a flat band of constant width with a uniform gold side wall. Its silhouette edges ripple slightly at 121–127. | [`E/c2_B03_neck_crop_121-128.jpg`](../audit/evidence/starboy/c2_B03_neck_crop_121-128.jpg) |

### 2.3 Measured (project ledger, re-read)

- "the head turns 210° (was 120°) in the same 34 frames, at most 10.0° a frame … headroom 12.3 px half way through the turn (under 19 px for 123–127) … B03's camera not changed" (`R02/06_COOK/ROUNDS_R02.md:760-764`).
- "no frames with both B03 and the bird still and the head forward (B03 rests from 111, the turn starts at 112)" (`ROUNDS_R02.md:787-788`).
- `video_motion.py` on B03 (104–146) gives a global pan median of 0.2 %W/s: the camera barely translates. **A pixel tool cannot measure the head's angular speed.** That needs plan data (T1).

### 2.4 In code (read-only)

- **The old swivel is kept for the record.** `S/r02_plan.py:164-165`, `neck_deform_swivel`, used from r01 round 2 to r02 round 9.
- **Round 10.** "the neck bends in the picture plane: it is an arc about the centre of the verified pose's C, and only its curvature changes (its length is kept); the head rides rigidly on its end" (`:167-173`).
- **`NECK_BEND`** (`:175-190`):
  - `psi_head` = 120°.
  - `lam0` = 0.0.
  - `g0` = (1.0, −1.75): the iteration-6 start pose, an S with the head forward, "90 degrees forward of the straight neck".
  - `lead` = 0.15.
- **`neck_bend`** (`:193-227`) writes only `out[..., :2]`. The depth coordinate is never changed.
- **`neck_deform`** (`:230-237`) maps the turn angle to λ = 1 + angle/180 (from 0 to 1), with lead = 0.15·sin(πλ).
- **`THICK`** (`:239`) is one constant depth for the whole sculpture.

**Derived from those lines (my arithmetic, not rendered).**
- The head's angle relative to the neck's base direction is ψ_head·(1.75λ − 0.75 + lead·sin πλ).
  - It sweeps from −90° (forward) to +120° (the verified C), 210° in all, which matches `ROUNDS_R02.md:760`.
  - It passes through **0°, pointing straight along the neck's base direction (up), at λ ≈ 0.35**.
- At that moment the neck's centre line bows by at most about 48° and comes back to 0° at the head: a nearly straight raised stalk.
- So the column at 116–128, and the low headroom, are the designed in-between of the blend, not a glitch.
- Note on the audit: its quote "stretched up from the chest, the head raised" (`:172-173`) describes iterations 1–5. Since iteration 6, curvature 0 is the head-forward start pose. The column now comes from the *blend*, not from the start pose.

## 3. Creative criticism

- **AI CRITIC A, r02 r1** (the old swivel): 6, "Well staged, but a rigid yaw packed into 199–208, edge-on at 205" (`ROUNDS_R02.md:72`).
- **AI CRITIC D, round 10:** "It reads like a swan or goose curling its neck back, not like a hinge" in the proof camera, but in the act the head "flattens into a thin wedge or blade". Also "The turn starts while the B03 camera is still pushing in" (`ROUNDS_R02.md:728-729`).
- **AI CRITIC E, iteration 6:** "largely met, close to met"; missing: "The 'normal bird' is never held as a pose" (`ROUNDS_R02.md:787`).
- **AI CRITIC C2, r01:** "the sculpture is a plain extrusion with no relief" (`PV2/06_COOK/critics/CRITIC_2_G2_NECK.md:13`).
- **Auditor's criticism (from stills).**
  - The turn is a 2D morph of a flat cut-out.
  - A bird turning to look back leads with the head, rotating it out of the picture plane, while an S-curve travels down the neck.
  - Here the head instead swings up through vertical while the neck straightens. For about a dozen frames the silhouette is a stalk brushing the top of frame, which reads as stretching.
  - The final bend, which the Director likes, is the strong part. The in-between is the weak part.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The bend happens only in the picture plane. Neither the neck nor the head ever moves in depth or turns on its own axis. | **VERIFIED** | `S/r02_plan.py:167-173`; `neck_bend` writes x, y only (`:193-227`) |
| 2 | The linear blend of head angle from −90° to +120° forces a mid-turn pose with the head pointing up and the neck nearly straight: the column, and the 12.3 px headroom. | **VERIFIED** (code reading plus arithmetic, §2.4); headroom measured by the project (`ROUNDS_R02.md:762`) | |
| 3 | The neck has the same section from chest to head: a constant-depth extrusion with no anatomy. | **VERIFIED** | `THICK` at `S/r02_plan.py:239`; C2 (`CRITIC_2_G2_NECK.md:13`) |
| 4 | The head rotates up to 10.0° a frame with no motion blur. | **VERIFIED** | `ROUNDS_R02.md:760`; I2 (`PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md:162`) |
| 5 | The "normal bird" pose is never held: the rest begins at 111 and the turn at 112. | **VERIFIED** | `ROUNDS_R02.md:787-788` |
| 6 | A modeller-built curl rig was deferred as "a geometry decision". | **VERIFIED** | `ROUNDS_R02.md:314-315`; `DIRECTOR_R02_PRODUCTION_REPORT.md:325` |
| 7 | The edge ripple at 121–127 comes from bending a mesh whose vertex density along the neck is too low for the curvature, or from the `neck_weight` blend at the joint. | **SUSPECTED** | `E/c2`. Not tested; the mesh density was not inspected. |
| 8 | The push-in overlapping the turn splits attention. | **SUSPECTED** | Critic D. Phase correlation cannot see a dolly or zoom, so it is unmeasured. |

## 5. Proposed tests

The act is approved and frozen. Run these only if the Director reopens it. The ground rules are those of [`starboy-water-crossing.md`](starboy-water-crossing.md) §5.

| # | Decides | Test | Measurable pass |
|---|---|---|---|
| T1 | 2, 4 (baseline) | Without Blender: evaluate `r02_plan.plan(F)` for F 100–150 (read-only import, `python3 -B`). Project the head tip and the neck centre line through the B03 camera with the `proc_plan` projection helpers, export to STARFRAME `track.json`, and run `motion_qc.py` (MOT-ACCEL-KICK) plus a short angle and headroom script. | Reproduce 10.0° a frame and 12.3 px. For a polish: at most 6° a frame, or a blurred streak of at least 2 px; headroom at least 30 px at 640×360. |
| T2 | 1, 2 | A plan-only variant, then a 320×180 clay render of 100–150. The head never passes within ±20° of "up": either the curvature wave runs from head to chest (a larger `lead`, or a travelling bend), or the head yaws 15–25° out of the picture plane as a rigid part while the neck curls. | Minimum headroom at least 30 px. The end pose silhouette against the verified contour (`silhouette_compare.py`) is no worse than the frozen act (0.9934–0.9971 for the five, `ROUNDS_R02.md:648`). |
| T3 | 5 | On the plan: count frames with the head forward and the bird still before the turn. | At least 12 (now 0). |
| T4 | 7 | Build frame 124's deformed neck in a scratch .blend from the plan and run `mesh_integrity.py` (degenerate faces, self-intersections, `hard_edge_length_frac`). Render clay at 640×360 and 1280×720. | Ripple amplitude under 0.5 px at 640×360, and no self-intersections. |
| T5 | Overall | `review_pack.py --compare` (approved act against the variant) at speed with sound. | The Director's verbatim choice. Nothing changes without it. |

## 6. What would count as fixed (only if the Director reopens the act)

**Measurable**
- The head-forward pose is held for at least 12 frames.
- Headroom is at least 30 px.
- The head moves at most 6° a frame, or is blurred.
- The head never points within ±20° of straight up.
- The end pose IoU is unchanged against the verified contour.
- There is no edge ripple.

**What only the Director can judge, at normal speed**
- Whether it "appear[s] as a bird" and is "natural".
- Whether the bend he liked is preserved.

## 7. Reusable lesson

A planar blend between two poses passes through their average, and if the average is ugly (here a straight stalk) it will be on screen for frames. Check the in-betweens, not just the key poses, and turn heads in depth.
