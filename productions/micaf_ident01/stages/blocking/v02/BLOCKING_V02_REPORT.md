# MICAF ident 01: Direction A "Light in the cut", blocking v02

**Status (30 Nov 2026): nothing is approved.**
- The Director said "Yes, build v02" to the proposals in `../v01/BLOCKING_V01_REPORT.md` §7. That is a go-ahead to
  revise, not an approval of any stage.
- This is a 320×180 blocking proof with flat brand colours and no bevels.
- `gates.json` holds QC and critic notes only.
- All 16 plan checks pass and the v01 problems they target measure better. But both v02 critics independently found
  that the entry into the cut (f139–148) blocks and that the join still reads as a flash (§5). I verified the light
  drop at f140 (−26 code values).

## Watch first
| File | What |
|---|---|
| `review/compare.mp4` | v01 \| v02 side by side at 24 fps. It has 359 frames, one fewer than the sources; that is the review tool's output |
| `review/review_x3_view.mp4` | v02 alone, scaled ×3 for viewing (still 320×180 pixels) |
| `review/review.mp4`, `blocking_v02.mp4` | v02 at its true size, with and without the caption band |
| `review/strips/`, `sheets/join_174_189.png` | every frame; the join frame by frame with the change per frame |

## 1. What changed from v01, and what each change measured
| # | v01 problem (from the critics and checks) | v02 change | Proving check | v01 → v02 |
|---|---|---|---|---|
| 1 | the join was one flat colour for 10 frames (f176–185) | the BridgeWipe crosses the lens at constant speed (0.052 m/f, 0.15 m in front of the lens) and keeps moving across camera B's lens | PLAN-JOIN-FLAT ≤ 2 | **10 → 2** (f180, f181) |
| 2 | the corridor streaks were parallel, with no depth | the blades are sheets running along the push. They converge on its focus of expansion | VID-JITTER; the critics | radial convergence visible in f148–177 (OBSERVED); VID-JITTER 0.0333 → 0.0056 |
| 3 | the light was drawn over the faces | every blade is behind the mark. A black matte with a hole the size of the mark's rectangle means the light is seen only through the cut, the gaps and the open keystone slot. The cut cards are additive | PLAN-BLADES-BEHIND > 0 | nearest blade 0.110 m behind the back face (v01: the out-blades were mirrored in front) |
| 4 | the tear switched on in one frame | the cut cards open from the hairline over f25–28 (shape key, ease-out). Lower cut: f49–52 | PLAN-TEAR-MAXSTEP ≤ 0.6 (PROPOSAL) | **0.805 → 0.489** (largest one-frame step of the bright area) |
| 5 | keystone last could not be seen (the Bridge's travel was 91 % depth) | the Bridge waits 0.30 m down the bisector of the two slashes, then slides up into the slot on a minimum-jerk curve (f222–246). The slot widens downward, so it never touches a pillar | MOT-DEPTH-SHARE; PLAN-KEYSTONE-GAP ≥ 8 f; PLAN-KEYSTONE-SCREEN ≥ 0.02 W | depth share 0.912 → **0.0**; gap 16 → 25 f; screen travel **0.0004 → 0.117 W** |
| 6 | a large glare sat above the mark f25–120 | the strike peaks drop from 14 to 8; the hold drops from 6–9 to 4–5 | share of luma > 200 in the top third, f25–120 | mean 0.0022 → 0.0019 (−14 %); max 0.0196 → 0.0193. **Only a small change**: the glare is still visible (see §4) |
| 7 | the crossing read as flat red planes (f144–147) | the faces dim from 0.8 to 0.3 of the lock-up level over f126–142, so they frame the window of light | the critics | OBSERVED: dark faces frame the cut, and blades radiate inside it (f140–147) |

The v01 frames re-run through the new checks (`../v01/qc/plan_qc_v02checks.md`) fail PLAN-JOIN-FLAT (10),
PLAN-TEAR-MAXSTEP (0.805) and PLAN-KEYSTONE-SCREEN (0.0004). That shows the three checks separate the two versions.

**One check was changed before it was used.** The first tear check counted the frames until the bright area reached
90 % of its f32 value. It passed v01 as well, because the glare keeps growing after the switch, so I replaced it with
PLAN-TEAR-MAXSTEP before reporting any result. The 0.6 limit is a proposal.

## 2. QC (MEASURED; recorded in `gates.json` beside v01's reports)
| Report | Result | Values |
|---|---|---|
| camera_A, camera_B, cut | PASS | unchanged cameras: no kicks, roll 0.0°, ease-ends start 0.0011 and end 0.0 |
| motion_B (`qc/motion_B.md`) | PASS, 1 warn | final pos/rot 0.0. Settled at Red f215, Orange f218, **Bridge f244**. MOT-ORDER true. Clearance until f230 is 6.8 mm. Depth share: Red 0.30, Orange 0.474, Bridge 0.0. WARN LAYOUT-CLEARANCE 0.00 mm (shared seams at rest, designed) |
| motion_B_contact (`qc/motion_B_contact.md`) | PASS | clearance until f245, min 0.0: smallest 1.53 mm, so the keystone never penetrates a pillar |
| video_motion (`qc/video_motion.md`) | PASS, 2 warns | WARN VID-PAN-SPEED 528.1 %W/s (v01 867.7). **WARN VID-POPS f179, f183**: the swish enters and leaves the frame in about 2 frames each. Mean change per frame is 40.6 at f179 and 35.2 at f183, against about 7 in the corridor. v01 had no pops. VID-JITTER 0.0056; no cut-luma jump |
| media_beatwindows | PASS | 360 f, 24 fps, 320×180, yuv420p |
| media_planwindows | FAIL | the same designed windows as v01 (black 0–0.667 s and 14.54–14.96 s; freezes at the void, the landing and the still hold) |
| plan_qc (`qc/plan_qc.md`) | PASS, all 16 | below |

| Plan check | v02 | Limit | v01 |
|---|---|---|---|
| PLAN-WHITE-SHARE | 0.064 (f201) | ≤ 0.60 | 0.567 (f141) |
| PLAN-BLACK-FIRST / -LAST | 0 / 0 | 0 | 0 / 0 |
| PLAN-JOIN-LUMA | 5.24 | ≤ 15 | 1.78 |
| PLAN-JOIN-COVER f180 / f181 | 1.000 / 1.000 | ≥ 0.95 | 1.000 / 1.000 |
| PLAN-JOIN-FLAT | 2 | ≤ 2 | 10 |
| PLAN-TEAR-MAXSTEP | 0.489 | ≤ 0.6 | 0.805 |
| PLAN-KEYSTONE-GAP | 25 f | ≥ 8 | 16 |
| PLAN-KEYSTONE-SCREEN | 0.117 W | ≥ 0.02 | 0.0004 |
| PLAN-BLADES-BEHIND | 0.110 m | > 0 | (blades in front) |
| PLAN-READABLE | 63 f (2.62 s) | ≥ 31 | 63 |
| PLAN-NEARCLIP | 0.0215 m | > 0.005 | 0.0215 |
| PLAN-PIVOT-DRIFT-A / -B | 0 / 0 | ≤ 0.002 W | 0 / 0 |
| PLAN-HOLD | 2.43 s | ≥ 2.2 | 2.43 |

**Other measurements.**
- **Photosensitivity proxy.** Frame-mean and quarter-frame relative luminance, transitions ≥ 0.1:
  - at most 3 transitions in any 1 s, in the top-right quarter at the join, which is 1 flash pair;
  - the peak frame-mean luminance is 0.168 (v01: 0.752).
  This is not a certified test.
- **Render:** Cycles CPU, 4 spp, under `nice -n 19`. A median of 0.67 s per frame in shot A and 0.69 s in shot B;
  360 frames in 4 min 25 s.

## 3. Trade-off for the Director (D-17)
The join can be short-flat or pop-free, not both, at this design:
- at 0.036 m per frame (sparse proof), the wipe covered 4 frames (f179–182);
- at 0.052 m per frame (this render), it covers 2 frames, but it enters and leaves in about 2 frames each, which
  VID-POPS flags.

Motion blur in the motion stage will soften the edges, but that is not yet measured. The alternative is a blade wipe,
or a continuous move with no join.

## 4. What I saw in every frame (OBSERVED)
- The tear now widens from the hairline (f25 line, f26 wedge, f27–28 full). The second strike does the same
  (f49–52).
- A large glare still sits above the mark during the readable phase (f40–126). The change in §1 #6 is small.
- From f127 the cut becomes a warm window while the faces darken around it. From f140 blades radiate inside the cut,
  and the corridor (f148–177) converges on one point, shifting from red to gold.
- The swish crosses the lens in f178–183.
- Shot B opens with a very bright white cut glare (CUT_B 6 at f181) that dominates f183–216. It was the same in v01.
- The keystone reads as a band sticking out below the mark, with the empty slot dark and streaked with light. It
  rises and seats f222–244, after the pillars.
- Type, glint and exit are unchanged from v01.

## 5. Critic notes, checked against measurements
Two new zero-context critics read only the v02 critic brief (strips, onion, motion and contact sheets). Their notes
are in `review/critic_1.md` and `review/critic_2.md` and are recorded in `gates.json` as evidence, not as a gate.

**Where both critics agree.**
- **The entry blocks.** At f139–148, the light the camera pushes toward goes out at the moment of entry. The frame
  then seems to stall before the corridor pops in. Both named this the most important single problem.
- **The join weakens.** It reads as an orange flash plus a cut, rather than one piece crossing the lens.
- **The keystone is not its own beat.** It lands while the camera is still settling. The glow fades out with no
  "seal" moment.
- Both also flag:
  - the corridor reads as a warp around a dark centre;
  - the tear still snaps;
  - the lower slash arrives as a second spark;
  - white bloom and cropping at the start of shot B;
  - no visible glint.

**Verification.** VERIFIED = a measurement on the v02 frames or tracks confirms it. CONTRADICTED = a measurement
disagrees. OBSERVED = seen in the frames and not measured.

| # | Critic note | Check | Result |
|---|---|---|---|
| 1 | the light vanishes at f139→140 (both) | mean luma of f139 and f140 | **VERIFIED.** 56.5 → 30.5, a step of −26.1 code values (v01: −5.1). **Cause INFERRED, not yet reproduced:** `CUT_HIDDEN_A = (140, 180)` hides the cut cards from exactly f140. v01 used this hide against near-clip glare. With the faces dimmed to 0.3 in v02, the cards are most of the light in the frame. Since the cards are now additive, the hard hide is probably no longer needed |
| 2 | the camera nearly stops f140–146 (both) | camera A speed from `track_A` | **CONTRADICTED for the camera.** The speed is continuous at 3.37–3.38 m/s over f139–150. The frames still read as a stall: the change per frame is 3–5 code values there, against 11–13 before. INFERRED: dark, textureless faces fill the frame, so there is little to see move |
| 3 | the camera aims below the notch, so the light leaves the top of the frame (critic 1) | camera A's aim | **VERIFIED.** The push aims at PT, the throat of the cut, which is the lowest point of the notch. The wide part of the notch lies above the aim point |
| 4 | the join has about 3 flat frames, no visible trailing edge, and reads as a flash and a cut (both) | lens coverage per frame; PLAN-JOIN-FLAT | **Partly VERIFIED.** Coverage is 0.799 at f179, 1.0 at f180–181, 0.912 at f182 and 0.433 at f183. 2 frames are flat by the check. The trailing edge exists (f182–183) but leaves in about 2 frames, which VID-POPS flags at f183. The flat wipe against the shaded Bridge is OBSERVED (critic 1), not measured |
| 5 | the tear snaps (both) | PLAN-TEAR-MAXSTEP | **VERIFIED that it is fast.** It now opens over 3 frames instead of 1: the largest step is 0.489 of the rise (v01: 0.805). That matches the ident study's hairline norm ("×8 wider in 0.12 s", about 3 frames). Whether you want a slower widening is a choice (D-20) |
| 6 | the hairline grows from its middle (critic 2) | position of the lower-left end, f14–24 | **CONTRADICTED.** The lower-left end stays at x 141, y 103 from f14 to f24, so the line grows from that end |
| 7 | the lower slash reads as a second spark (both) | the logo; the plan | **Not a geometry defect.** The logo has two separate white cuts. INFERRED: the problem is timing. The lower strike lands at f49, 24 f after the upper one, after the faces have started to fade up |
| 8 | the corridor is a warp with a dark centre (both) | v02 change #2; scene contents | **Consistent with the build.** The blades converge on the focus of expansion, and nothing lights the vanishing point. The plan's "light source at the focal point" (T-LIGHT-08) is not built |
| 9 | white bloom f183–216; the notch is cut by the top edge; the Bridge is cropped at the bottom (both) | the `CUT_B` curve; frame review | **The bloom is VERIFIED from the curve:** CUT_B is 6.0 at f181 and falls to 3.0 at f215, unchanged from v01. The cropping is OBSERVED by both critics and by me, and not measured |
| 10 | the keystone lands with the camera settle (both) | camera B's progress at the keystone frames | **VERIFIED.** Of camera B's pull-back, 33 % remains at f222 (the keystone starts), 9 % at f234 and 2 % at f240. The Bridge seats at f244–245 |
| 11 | no "seal" (both) | the light gain curves | **VERIFIED.** BLADE_OUT_GAIN and CORRIDOR_GAIN fade gradually to 0 at f247, and CUT_B falls 3.0 → 1.0 over f215–246. No light event marks the seat |
| 12 | no visible glint (both) | v01's pixel measurement; the plan | **VERIFIED as too small.** The glint is built: strength 10 over f292–312 and f318–332. In v01 it changed only 2–49 pixels per frame at 320×180. It is unchanged in v02 |
| 13 | the light's colour jumps: white → peach → streaks → orange → white (critic 1) | OBSERVED | INFERRED: four sources carry the light in turn: the cut cards (white), the blades (red to gold), the wipe (flat orange) and shot B's cut (white). The hue has not been tracked |
| 14 | the type overlap and size; MICAF is smaller and darker (both) | the plan; identity QC | **As designed** (PLAN beat 9): STUDIOS starts with MICAF's third letter (f256.8). MICAF's last letter starts at f262.5 and is full by f272. Size and colour come from the traced logo (SIL-IOU 0.9926). Unchanged from v01 |
| 15 | the cut leaves by fading, not by closing (critic 2) | the plan | **As designed:** CUT_B 1.0 → 0 over f347–358. Closing along the hairline would mirror the tear (proposal P9) |
| 16 | a warm glow above the mark's top edge, f128–132 (critic 2) | — | Not yet checked |
| 17 | spikes on black frames in motion.png (both) | — | INFERRED: the pan estimator fails on featureless frames, as in v01. Not a picture defect |

**So the main v02 changes landed as measured, but they exposed new problems:**
- **Landed:** the join has 2 flat frames, the blades are behind the mark, the keystone travels on screen, and the
  tear opens over 3 frames.
- **Exposed:** dimming the faces turned v01's small f140 hide into the biggest single light drop in the film, and the
  keystone timing overlaps the camera settle.

## 6. Proposals for v03 (not built; each waits for your words)
| # | Proposal | Proving check |
|---|---|---|
| P1 | **Entry:** fade the cut cards out over about 6–8 frames, or keep the additive cards lit through the crossing, instead of hiding them at f140 | mean-luma step at f139→140 ≤ 8 code values (a proposed limit); PLAN-NEARCLIP still > 0.005; PLAN-WHITE-SHARE ≤ 0.60 |
| P2 | **Aim:** aim the push at the notch's centroid instead of its throat, so the light stays in frame up to entry | notch inside the frame f120–139; NEARCLIP and blade clearance re-measured |
| P3 | **Corridor:** put a light at the vanishing point (T-LIGHT-08), so that the move ends at a bright place | the brightest region of f150–177 sits at the focus of expansion |
| P4 | **Join:** whichever you choose in D-17 | PLAN-JOIN-FLAT, VID-POPS |
| P5 | **Keystone:** start the slide once the camera has mostly landed. Light the empty slot more brightly, and cut that light off on the seat frame, so the seat is an event | camera progress ≥ 97 % at the slide's start; a new check that the slot's light falls by more than half within 2 f of the seat. **Trade-off:** the type starts at f251, and the hold has only 0.23 s of margin over 2.2 s. A later keystone needs a faster pull-back or a type start up to about 5 f later |
| P6 | **Shot B light and framing:** start CUT_B lower and warm (about 2.5 instead of 6), and frame camera B so that the notch and the Bridge stay inside the frame | share of luma > 200 in f183–216; a safe-frame check on the mark's bounding box f183–216 |
| P7 | **Tear:** bring the lower strike to 6–8 f after the upper one, so that it reads as the same cut. Set the widening speed by D-20 | PLAN-TEAR-MAXSTEP; frame gap between the two strikes |
| P8 | **Glint:** judge it at the motion stage (480×270), where it is larger, before changing it | changed pixels per frame inside the cut, f290–334 |
| P9 | **Exit (optional):** close the cut along its hairline instead of fading it, to mirror the opening | visual (critics) |

## 7. Decisions needed
- **D-19, blocking v02:** approve, revise (with which of P1–P9) or reject, in your own words. Both critics found that
  the entry blocks, so I do not recommend moving v02 to the motion stage as it stands.
- **D-17, the join:** choose one of:
  - the fast swish (2 flat frames, 2 pops);
  - a slower swish (about 4 flat frames in the sparse proof; pops not measured at that speed);
  - a blade wipe;
  - no join.
- **D-20 (new), the tear speed:** keep the reference norm (open over about 3 frames, as now), or a slower widening
  over about 6–8 frames?
- **D-16, exemptions:** VID-PAN-SPEED 528.1 %W/s in the corridor, VID-POPS at the swish, and the media windows.
- **Still open:**
  - D-1: vector, fonts, colour tolerance;
  - D-4/D-5: lengths, scope;
  - D-6/D-8: lock-up treatment, material;
  - D-11: sound;
  - the type overlap (PLAN beat 9), if you want MICAF and STUDIOS strictly one after the other.
- No paid generation was used (D-15).
