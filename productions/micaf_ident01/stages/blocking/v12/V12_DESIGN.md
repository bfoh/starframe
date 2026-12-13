# MICAF ident 01, blocking v12: design (V38 the tunnel, V39 the join)

**Status.** Blocking, 320×180, Cycles CPU. Nothing is approved. No sound, no motion stage, no final render, nothing paid.

## The Director's words (3 Dec 2026, `notes/DIRECTOR_NOTES.md`)
- "Fix the f248 join" (the v11 next-step box).
- With v09's f159 attached:

  > "after the burst forth of the light bars, it turns vertical and goes diagonal again. i would like you to add some
  > more animations to the light bars similar to what we had before , so let me from diagonal to vertical to the
  > attached image back to diagonal then continue"

- "make sure the diagonal to vertical light bars are not abandoned"

**The image (MEASURED).** It is blocking v09's frame f159: normalised cross-correlation 0.947 (v07 and v08 f159 read
0.942). It shows the strand tunnel mid-turn. The strands converge on a vanishing point low in the frame, with red to the
left and top and orange to the lower right.

## V38 the tunnel
**What stays as v11 render 2.**
- f1–188: the M, the burst forth of the strands, the wall and the roll from the diagonal to vertical (f150–188).
- The roll back to the diagonal is the same 38-frame leg, now f216–254.
- The gather, the gold strand alone, the cut and shot B, all 28 frames later.

**What is new: the tunnel, f190–250.**
- Every strand of the wall becomes a line through one vanishing point V on the gold strand. V rises from far below the
  frame to 50 px below the pivot, about y 150 of 180.
- The strand index as a function of the angle θ about V is `k = (1 − w) (L / s) tan θ + w θ / Δθ`. Every strand
  is a straight line through V at every frame. With 1/L = 0 the index is exactly v11's `k = across / spacing`, so frames
  outside the tunnel render as v11.
- Δθ is 3° in the full burst: 60 lines, 120 rays.
- w blends the even spacing in while V is still under the frame, at 500 to 100 px below the pivot.

**Timing.**
| Frames | What happens |
|---|---|
| f188–192 | Upright and parallel: the strands at the frame's edges lean 0.6° or less (computed). |
| f190–218 | The tunnel opens: V comes up from infinity on a minimum-jerk curve of 1/L, to 1.12 at f218 (V about 45 px below the pivot, y about 144 of 180). |
| f216–254 | The tunnel unfolds (f218–250) while the wall rolls back to 54.97° (f216–254). |

**Colour.**
- In the tunnel each strand keeps the colour it had when upright: the wall ramp at its crossing x.
- This blends in over f184–190, near vertical, where the two colourings agree.
- It blends back to v11's colour by screen x over f234–254, so the diagonal wall lands as delivered (D-46: B).

**Light.**
- A strand is at most 0.45 of its local spacing wide, so the lines do not pile up into white near V.
- The strands fade into V over 2–10 px, which gives the dark point seen in v09 f159.
- The pulses run along the distance from V, like v09's pass-through.

**Time.** 28 frames are added, so the film is 436 frames (18.17 s). Camera A keeps v11's path to f194, then eases over
24 f from its 2.09 mm/frame creep to 1.23 mm/frame. It reaches the same distance at the new cut, with an arrival error of
0 m (build log).

**Line motion (computed, `diag/sim_tunnel.py`; PLAN-TUNNEL-MOTION).**
- A pencil of lines forming from a parallel wall moves its strands fast near V: the lines pack in toward it.
- Four timings were compared: peak median shift 1.05–1.23 spacings per frame, about 17 frames above v11's 0.4 roll
  limit. They are the opening (f193–200) and the unfolding (f230–240); the hold is calm (median 0.1–0.2).
- I chose C: f186–212–218–250, with the roll back f216–254.
- **Changed after proof p1 (MEASURED).** C's interpolated keys lifted V out of infinity within two frames: v12's f188
  differed from v11's f188 in 27,491 px (largest 236). Its edge strands already leaned about 3°, so the upright wall
  barely read.
  - The tunnel now opens on a minimum-jerk curve from f190, and unfolds over f218–250.
  - Peak median shift is 1.44 spacings per frame (C: 1.08), over the same 18 frames.
- **Also found in proof p1 (OBSERVED, cause VERIFIED by the plan values).** Black wedges beside V. The gather's
  threshold (30 strands, × 0.83 on the right) hid the burst's near-horizontal rays, which carry |k| up to 30. The gather
  is held off while the tunnel is open (`comb_gather_key`). It starts at f250, when the tunnel is closed.
- **Found in proof p3 (OBSERVED; cause VERIFIED by proof p4).** With the gather held off, black bands with a vertical
  edge still sat beside V (f206–236). The strand growth mask (`vis`) lights strand k once the clock, held at 2.35 m,
  passes |k|·s + 0.46 m + 0.35·du. That covers the upright wall's |k| ≤ 26, but the tunnel's rays with |k| = 29–30 lit
  only within about 0.25 m of the M's box. The mask is held at 1 while the tunnel is open. In p4 the bands are gone
  (f206, f216, f232, f236), and f188, f192 and f250 are identical to p3.
- At blocking (no motion blur) this may read as shimmer near V.
- D-48 asks whether to accept it, to slow the tunnel (about 2× longer halves it), or to judge it at the motion stage,
  where motion blur applies.

## V39 the join (D-17)
**v11 (MEASURED, `diag/join_v11.json`).**
- Widening:
  - The strand went from 4.9 px to 19.9 px wide in the one frame f247→f248. That is 0.29 of its 51.7 px widest.
  - It widened on (1 − u)² over 6 frames, with mean luma 4.9 → 14.7.
- Tail:
  - The strand's ends drew in on the same curve from 1.2 m away, so the line hung 32–36 px below the keystone's base over
    f248–250 (20 px at f251).
  - It drew in to the Bridge's lowest corner S1, 0.094 m further down its axis than where the axis meets the base. It
    still stood below the base at f252–253 (crops, OBSERVED).

**v12.**
- **Draw-in.** The strand draws in over f275–280, on a minimum-jerk curve, to where its own axis meets the keystone's
  base and top. It starts 6 px past the frame's edge, so f275 is still the edge-to-edge line.
- **Widening.** The keystone widens from the line over f276–288 on a minimum-jerk curve of its width.
  - Its first frame is 0.5 % of the way: v11's was 32 %.
  - The largest step is about 13 % of the width in a frame: v11's was 29 %.
- **Rim.** It comes up over f282–288 (v11: f249–253).
- **Strand fade.** The strand fades as the widening ends (f286–289).

**New checks (plan_qc `v12_checks`).**
- PLAN-JOIN-WIDEN ≤ 0.15, PROPOSAL (v11: 0.29).
- PLAN-JOIN-TAIL == 0 (v11: f248–251).
- PLAN-TUNNEL-MOTION, reported as a note for D-48.

## Render 2 (3 Dec 2026, after critics 10 and 11)
Render 1 is kept whole in `render1/` (frames, QC, review, sheets, and the plan and shader as `render1/*_v12r1.py`).
Render 2 re-rendered f189–254 and f274–299 only (`assemble_r2.sh`). VERIFIED: it differs from render 1 only in f205–236
and f276–294.

**The colour by ray.** Each strand used to be one whole line through V with one colour, so below V the sides swapped
(MEASURED at f217: lower left (160, 88, 37), lower right (155, 18, 24)). Render 2 takes each ray's colour from where its
strand stood upright on the ray's own side of V:

    Xc = x_pivot + k · sign(D) · s · x_sign    (blended in with the tunnel's weight)

MEASURED at f217: lower left (155, 18, 24), lower right (163, 89, 37), the same as above V.

**The join in order.** A first try widened over f278–290 while the line was still drawing in (f275–285). The keystone
grew a second prong beside the line at f280–282 (`diag/r2a_join_fork.png`). Render 2:
- BRIDGE_DRAW_IN = (CUT, CUT + 8) = f275–283, minimum jerk from 6 px past the frame's edge;
- BRIDGE_THIN = (CUT + 5, CUT + 18) = f280–293, minimum jerk of the width;
- BRIDGE_RIM up over f287–293; the strand's fade and visibility follow BRIDGE_THIN's end.

MEASURED: PLAN-JOIN-WIDEN 0.139 at f286. The lower end retreats at most 14.6 px a frame (render 1: 22.4). The strand adds
0 px outside the keystone from f284 (`diag/check_strand_outside_r2.txt`). PLAN-JOIN-TAIL still counts the keystone's
own corner (`diag/check_tail_r2.txt`).

Not changed: the fold's timing (D-48, D-50) and its look against v09 f159 (D-49). Those wait for the Director.
