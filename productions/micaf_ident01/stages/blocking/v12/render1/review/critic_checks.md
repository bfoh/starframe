# v12 render 1: critics 10 and 11, their claims measured

**Sources.** Critic 10: `critic_1.md`. Critic 11: `critic_2.md`. Both are saved verbatim and recorded with
`gate.py record-critic` (not a gate). Both read only `CRITIC_BRIEF.md` and its strips, onion, motion and contact
images.

**Scripts.**
- `../diag/check_critics_v12.py` → `../diag/check_critics_v12.txt`
- `../diag/check_tail.py`, `../diag/no_strand/` and `../diag/check_strand_outside.txt` (the join's tail)
- `../diag/check_cover_tunnel.py` → `../diag/check_cover_tunnel.txt`

**Labels.** MEASURED: read from the pixels or the plan. VERIFIED: a test reproduced the cause. INFERRED: a reading, not
tested.

**Their shared first problem: the fan, f198–240.** Both ranked it first. Critic 10: "a bright sunburst over a ground
rather than the same wall folding into a tunnel". Critic 11: "a different picture, not the same wall bent".

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Brightness roughly doubles in the fan (luma 0.10 → 0.19). | **CONFIRMED (MEASURED); it matches your image (INFERRED)** | Mean luma 25.0 (f185) → 44.5 (f217); lit share 0.257 → 0.463. Within 80 px of V the lit share is 0.73–0.81 (0.25–0.28 upright); beyond it, 0.357. Your v09 f159 reads mean luma 38.1, lit share 0.433. |
| 2 | A horizon seam through V; dark red below on the left, orange on the right: a "two-colour ground"; the lower left does not stay red. | **CONFIRMED; cause VERIFIED by the plan** | f217, 3–15 px from V's horizontal: left above (156, 18, 24), left below (160, 88, 37); right above (161, 88, 37), right below (155, 18, 24). Each strand is a whole line through V and kept one colour, so below V the sides swapped. Your image has the lower left red (185, 51, 36) and the lower right orange (117, 64, 25). **Changed in render 2.** |
| 3 | V rises in from below (f199–212) and leaves through the lower left in about 3 frames (f235–238). | **CONFIRMED (MEASURED, plan)** | V enters the frame at f205–206 (9.3 px/frame), reaches y 145 by f216 (0.4 px/frame), holds to f220, then goes down-left: 5.7 px/frame at f232, out through the bottom edge at x ≈ 150 at f233–234, 23 px/frame at f238. A point brought from infinity on any smooth curve of 1/distance speeds up at the far end. D-48/D-50. |
| 4 | A solid dark-red wedge in the lower-left corner, f236–240. | **CONFIRMED (MEASURED); not solid** | Corner x < 80, y > 130: mean colour (81, 29, 15) at f234 → (117, 19, 17) at f236 → (111, 12, 15) f238; lit share 0.36. The rays crowd toward V just outside the frame. |
| 5 | The fan's still hold is short: about f214–220 (critic 11), f212–221 (critic 10). | **CONFIRMED (MEASURED)** | Mean frame change ≤ 6.8 only over f216–219 (2.7 at f217). The opening and unfolding are two minimum-jerk curves with no plateau between. D-50. |
| 6 | The upright beat before the fold is short (≈ 0.3–0.5 s). | **CONFIRMED (MEASURED)** | Frame change ≤ 2.2 over f186–191 (6 frames, 0.25 s); 4.8 at f192, 11.0 at f193. |
| 7 | Swirls / moiré near V (f204–208, f230–236); possible flicker of the horizon line f206–208. | **Plausible; not measured** | Rays closer than 1–2 px apart near V (`check_cover_tunnel.txt`: unlit centre px at a median spacing of 1.1 px). For your eye at normal speed and at the motion stage (D-48). |
| 8 | Line to keystone: the lower end snaps up in 2–3 frames. | **CONFIRMED (MEASURED)** | Lower end along the axis: 110.2 (f276) → 94.4 (f277) → 72.0 (f278), then 71.2 → 65.2 as the keystone settles. 38 px in two frames. **Changed in render 2.** |
| 9 | The widening takes about 6–7 frames, not the half second the brief says. | **CONFIRMED (MEASURED)** | Lit px 824 (f278) → 6173 (f286); 10–90 % within f279–284. The minimum-jerk curve ran 12 frames, but its visible bulk is about half that. **Changed in render 2.** |
| 10 | A tapered tail at the lower end f279–281. | **The keystone's own corner (VERIFIED)** | Without the strand the same thin run measures 24, 12, 12, 8 px (f280–283); the strand adds 0 px outside the keystone from f281. |
| 11 | The keystone's top is pinned to the frame's top edge until about f289–297. | **CONFIRMED; unchanged since v09 (MEASURED)** | Upper end at −109 to −120 px (the frame edge) f275–289. v11's f247–261 do the same; the top sits 24 px above the frame at the cut (build log). Shot B's framing. |
| 12 | A pan kick of about 145 %W/s right at the cut. | **The estimator (INFERRED, as the v11 lesson)** | video_motion reads 144.4 at f276 (v11: 267.1 at g248). The picture at the cut is one moving line on black. camera_B's ease-start fail (0.30) is shot B's move starting already moving, unchanged since v04. |
| 13 | The gather empties the upper left first, and the last survivors sit left of the gold strand (f265–266). | **Upper left first: by design (v10 rule). Survivors on the left: REFUTED** | Lit px left / right: f264 1689/1775, f265 1099/1147, f266 537/555, f267 0/0. This is v11 render 2's gather to within 7 px (f236–239: 1696/1774 … 544/553). |
| 14 | Unchanged frames: the f25→26 wedge, the f19 tint, the f46–48 bar, the f104–106 dark hole, the grey V at f325, confetti beams, the exit overlap, the spark height. | **Frames v12 does not change** | f1–188 within 2 code values of v11 render 2; shot B f290–436 within 1. Open items D-25, the beam build and the earlier ones. |

**Render 2 (changes from this check).**
- Colour by ray below V (claim 2).
- The draw-in and the widening in order (claims 8 and 9). **Corrected 3 Dec 2026:** this line first read "the draw-in
  over 10 frames and the widening over 15", written before the first render-2 try forked (f280–282). As rendered, the
  draw-in runs f275–283 and the widening f280–293 (`micaf_plan.py` BRIDGE_DRAW_IN, BRIDGE_THIN).
- Claims 3, 5 and 6 change the fold's timing and the film's length, so they go to you (D-50), with D-48.
