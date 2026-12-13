# H03 camera-continuity feasibility report (Director's H02 revision order §6, §9.7)

**Question:** can A → B → C be one continuous camera movement through one physical scene, without abrupt geometry
changes, an environment swap, an unmotivated zoom or a hidden cut? **This is a feasibility analysis of three still
cameras, not an animation**: nothing was animated or rendered in motion.

Source of every number: `scripts/diagrams_h03.py` → `qc/H03_route.json` (route model below), the cameras recorded in
each frame's `plan.json`, and the top-down diagram `review/H03_scene_topdown.png`.

## 1. Conflicts found in the H02 set (MEASURED)

| Check | H02 (A_v2 → B_v1 → C_v3) | Why it matters |
|---|---|---|
| Lens | 50 mm → 20 mm → 28 mm | a 2.5x widening then a narrowing: an unmotivated zoom in and out |
| Heading A → B | +134° (A looks up at the S's right side, B looks back along the word) | a pan of 134° in 42 m, then |
| Heading B → C | −73° | the pan **reverses** at B: the camera whips one way, then the other |
| Front wipe A → B | the Y's front fills 62 % of the frame at mid-route (u = 0.43) | a letter front passing across the lens reads as a **hidden cut** (a wipe) |
| Pitch A → B | +41° → +11° (A looks up from 5 m) | — |
| Exposure | not recorded as a camera setting | — |

So the H02 frames could only be joined by cutting or by an unmotivated zoom and a reversing whip pan, which the
order rules out ("Do not solve camera problems by ... performing an unmotivated zoom or creating a hidden cut").

## 2. The H03 cameras (one world, one lens)

| Frame | Camera position (m) | Aim | Lens | Notes |
|---|---|---|---|---|
| A | (18, −2, 23): 23 m up, just in front of the P/S join | heading 168°, pitch −33° (looking down and left along the tops of P and S) | 28 mm, f/1.8 | extreme close-up of the S's top bowl |
| B | (44, −4.5, 0.5): at the Y's feet, 0.5 m above the floor | heading 166°, pitch +8° (looking back along the word) | 28 mm | the Y dominates; T, I, P recede |
| C | (−0.1, −82.2, 5): centred, 82 m in front | heading 90°, pitch 0 (vertical shift 0.0136 frames the word) | 28 mm | the hero; fronts stay parallel to the sensor |

The lens is the same **28 mm** in all three: the change in scale comes only from the camera's distance, so there is
no zoom anywhere. Exposure differs (A −1.3 EV, B −1.3 EV, C −0.6 EV). It is a camera setting, an iris pull of
+0.7 EV over the B → C move, not a change to the light.

## 3. The route model and what it proves (MEASURED on the model)

The route is a smooth curve (Hermite position, with the tangent at B along an orbit around the word's centre). It is
slowed through B (`b_speed` 0.15). Heading and pitch are interpolated between the keys, and every point is tested
against the letter blocks (clearance) and against the y = 0 front plane. The front-plane test is a 13 x 7 ray grid
with a point-in-glyph check: values near 1 mean a letter front fills the frame, i.e. a wipe.

| Segment | Path | Pan | Pitch | Height | Min clearance | Max front fill | Glyphs mostly in frame |
|---|---|---|---|---|---|---|---|
| A → B | 35.3 m | −1.6° (essentially none) | −33° → +8° | 23 → 0.5 m | **1.86 m** (u ≈ 0.4–0.6: 1.9 m in front of the Y's face) | 0.40 (Y, u = 0.56) | 0 → 3 |
| B → C | 91.3 m | −76.3°, same direction | +8° → 0° | 0.5 → 5 m | 4.78 m | 0.18 (Y) | 3 → 5 |

- **Pan direction kept through B:** yes. The A → B yaw is −1.9° (key to key) and the B → C yaw is −76.3°, so the pan
  never reverses. In H02 it reversed (+134°, then −73°).
- **Movement in words:** a **crane down** from above the S's shoulder to the Y's feet, which uncovers the word's depth
  (A → B). Then a **slow orbit and pull-out** in front of the word that rises to 5 m and settles square to the
  fronts (B → C).
- **No hidden cut:** the largest letter-front fill on the route is 0.40 (the crane descends 1.9 m in front of the Y's face, so the face
  passes across part of the frame), against 0.62 in H02. 0.40 is a partial foreground pass, not a full wipe. It is
  INFERRED that it would read as a motivated foreground pass, not a cut; only a motion proof can show it.
- **No geometry or environment change:** the three frames are rendered from one scene build (`world_v3.py` with
  the same shared options). The lighting diagram checks from the three `plan.json` files that every light, card,
  haze and floor value is identical.

## 4. Remaining conflicts and the smallest corrections

| # | Conflict | Smallest correction | Status |
|---|---|---|---|
| R1 | A → B descends at y ≈ −2 m, **1.86 m** in front of the Y's face at u ≈ 0.4–0.6. Against 20 m letters that is a close pass. | Bow the middle of the route about 2 m further out (y ≈ −4 m). This changes no key frame: A, B and C stay as they are. | model only; untested in motion |
| R2 | The B → C exposure ramp of +0.7 EV. | Ramp it over the B → C move (an iris pull), or match C to −1.3 EV and accept darker fronts in C. | a Director decision; see the checkpoint |
| R3 | A's direction. A looks down at the S's top bowl (heading 168°). An A seen from the original H02 side (heading ≈ 45°, probe a3) makes a +128° pan to B again, and its route has a 0.74 front fill (the Y), i.e. a wipe. | Keep the H03 A direction. The more abstract a3 view would need a cut, or a different B. | rejected on route grounds (MEASURED on the model) |
| R4 | The route is a model. Camera kicks, the actual on-screen speed and the feeling of the move are not measured. | A blocking motion proof (320x180, clay), only if the Director asks for the next stage. | not started (order §9: no animations) |

## 5. Verdict on feasibility (evidence-labelled)

- MEASURED on the route model: one lens; a pan that never reverses; no full-frame wipe; clearance never below 1.86 m;
  one scene, with lights and environment identical across the frames.
- INFERRED: A → B → C can be filmed as one continuous move (crane down, then orbit and pull-out) without a cut,
  zoom or geometry change. Whether the move *feels* right is not known until a motion proof exists.
- Not done: any animation, motion proof or camera_qc on a moving camera (the order asked for stills only).
