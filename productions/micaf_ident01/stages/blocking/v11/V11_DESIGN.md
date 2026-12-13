# MICAF ident 01, blocking v11: V37 "the roll" (the Director's answers to D-39 to D-45)

**Status (3 Dec 2026): nothing is approved.** This is a 320×180 blocking proof built from v10 render 5 and the
Director's answers. No sound, motion stage or final render was started, and nothing paid was used.

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`)
> "Answer D-39 to D-45"

- **D-39:** "from diagonal, transition to vertical, roll back to diagonal before continuing to the golden strand and the
  rest follow"
- **Time for the rolls:** "Add about 2 s (Recommended)", meaning shot A grows by about 48 frames and shot B is unchanged
  but starts later.
- **D-40:** "Keep the gold thread (Recommended)".
- **D-41:** "Spread the gradient (Recommended)".
- **D-42:** "Keep for blocking (Recommended)".
- **D-43:** "Keep (Recommended)".
- **D-44:** "Keep the drift (Recommended)".
- **D-45:** "Keep the round iris (Recommended)".

These are answers to questions, not stage approvals.

## What v11 changes, by decision
| | v10 render 5 | v11 |
|---|---|---|
| Length | 360 f, 15.0 s | 408 f, 17.0 s (48 f added to shot A) |
| f1–149 | | unchanged in shape. Colours from f142 follow D-41 |
| The wall | complete ≈ f153, holds diagonal to f176 | complete ≈ f153; **rolls to vertical f150–188 and back f188–226** (D-39) |
| The wall's colour | crimson on the left 60 %, vermilion within ≈ 50 px of the gold strand | **an even hue ramp across the frame**, crimson-red at the left edge to orange at the right (D-41) |
| Camera A | push to f198, 0.144 m/s at the cut | render 5's push to f160, then eases (f160–190) into a **constant creep** of 0.050 m/s to the cut |
| Gather | f176–194; one left strand alone at f191 | f222–242; below G 2 both sides share one threshold, so the last strands go together |
| Gold swell | f188–198 | f236–246 |
| Cut | f198 \| f199 | f246 \| f247 |
| Shot B | f199–360 | f247–408, the same frames (every key after f160 moved 48 f later) |
| D-40, D-42–D-45 | | kept as render 5 |

## The roll (D-39)
- **What turns.** The whole wall turns in its own plane: the strands, the gold strand and the pulses that travel along
  them. It does not slide.
  - The comb's shader turns every lookup by −α about a pivot, so the picture turns by +α (counter-clockwise on screen).
  - It is one rigid turn, as if the camera rolled about the gold strand.
- **The pivot.** The gold strand's point nearest camera A's frame centre at f188 (`COMB_ROLL_PIVOT_F`). The gold strand
  stays the axis of the move, and the frame's corners travel least.
- **The angle.** From the keystone's 54.97° to 90.00° on screen: 35.03°.
- **Timing and shape** (`COMB_ROLL` 150/188/188/226, `COMB_ROLL_RAMP` 0.3).
  - Out over f150–188 and back over f188–226. Each leg turns at an even rate between minimum-jerk velocity ramps over
    the first and last 30 % of the leg.
  - The wall is within 2° of vertical for 13 frames (0.54 s) and reaches exact vertical at f188. It does not hold dead
    still.
  - The roll starts as the last strands finish unfolding (f150–153) and lands 2 frames after the gather starts (f222).
    Each beat overlaps the next; lesson: a delay between beats reads as a stall.
- **Why this shape: the strobe limit (proof `diag/q1`, MEASURED).**
  - The first design rolled out over f164–188 (24 f, minimum jerk), held f188–200 and rolled back over f200–224. At its
    peak (f174–176), the strands at the frame's corners moved 0.69 of their spacing in one frame.
  - Above half a spacing, a grating of lines reads as running backwards at 24 fps without motion blur: the wagon-wheel
    effect.
  - Candidates were computed on q1's camera. The worst shift at the corners, in spacings, was:

    | Candidate | Pivot at the aim | Pivot at the centre |
    |---|---|---|
    | 24/12/24 minimum jerk | 0.692 | 0.660 |
    | 38/0/38 minimum jerk | 0.448 | 0.425 |
    | 38/0/38 even rate with 30 % ramps | 0.396 | **0.367** |
  - The last one is built. PLAN-ROLL-STROBE (new) measures it on the final track.
- **Colour while it turns.** The colour field is fixed in screen x (world x under camera A), and the strands turn through
  it.
  - A vertical strand is one colour, red at the left through orange at the right.
  - A slanted strand grades along its length, as in render 5.

## Camera A
- Render 5's push is kept exactly to f160: v09's path to f103, then the v10 quartic.
- After f160, v(t) = v1 + (v0 − v1)·h(t/30), where h is a quintic:
  - at the start, it matches render 5's speed, acceleration and speed curvature at f160;
  - at the end, it is flat to the second derivative at f190;
  - v1 is the constant creep, solved so the camera arrives at render 5's end distance (the gold strand on shot B's first
    line) at f246.
- The creep is 0.002085 m/frame (0.050 m/s, about 2 %/s of scale). Arrival error: 2e-11 m.
- No dip and rise. A quartic over the longer span would have dipped to about 0 near f205 and sped up again, failing
  PLAN-CAM-FLOW.

## The wall's colour (D-41)
- **The ramp.** `COMB_WALL_RAMP` uses brand colours placed by hue, so hue rises linearly from left to right:

  | Position | Colour | Hue |
  |---|---|---|
  | 0.000 | #C31A21: RED with 40 % crimson, the left edge | −2.5° |
  | 0.046 | #E62226 (RED) | −1.2° |
  | 0.419 | #EE4A2D | 9.0° |
  | 0.621 | #F25F30 | 14.5° |
  | 0.823 | #F77635 | 20.1° |
  | 1.000 | #FE8F40 (ORANGE) | 25.0° |
- **Where it lies.** It spans the frame's width on the comb's plane at f194 (`COMB_WALL_REF_F`).
- **When it takes over.** It takes over from the M's own gradient over render 5's window, f142–166 (`COMB_WIDE`).
  - The widening factor is now 1.0: the M's gradient is no longer stretched.
  - The ramp replaces it.
- **The gold strand** keeps its gold (#FFD08A).

## The gather (the f191 lone strand)
- **Kept from render 5.** Each side still empties from its own frame edge in step (`COMB_GATHER_SIDE`, 1.0 / 0.83).
- **New.** Below G = 2, both sides share G (`COMB_GATHER_EVEN_BELOW`), so the last strand on each side goes out in the
  same frames.
- **Window.** f222–242: 20 frames with the same front-loaded shape (render 5: f176–194, 18 frames).

## Not changed
- **Geometry and timing.** f1–149 are render 5's in geometry and timing. That holds to f160, except that the roll's
  first frames (f150–160) turn by less than 7°.
  - The D-41 colours begin at f142.
  - In proof q1, f103 is identical to render 5. At f150/f160 the lit area differs by 38/119 px (0.2–0.6 %), from colour
    alone.
- **Shot B** is the same frames.
  - Proof q1: f247/f260/f300 against render 5's f199/f212/f252, at most 1 code value.
  - The full render is checked in the report.
- **The gold thread, the denoiser switch at f104, the striped M's level, the drift and the round iris** are kept
  (D-40, D-42–D-45).

## Checks
- **New, written before the full render:**
  - PLAN-ROLL-COVER: every planned strand is lit along its centre during the roll (≥ 0.97).
  - PLAN-ROLL-STROBE: the corner shift per frame, in spacings (≤ 0.4).
- **Amended for v11, before the full render:**
  - PLAN-COMB-ANGLE compares against the plan's angle plus the roll, modulo 180. Its window runs to the gather's start,
    f222.
  - EVEN, ONLINE and GOLD-TRACE use planned lines turned by the roll.
  - ONLINE runs to f236 (the gather + 14, as render 5's f190).
  - GATHER-ORDER runs from f218.
  - Shot B's literal windows in `plan_qc.py` and `blocking_a.py` move by `B_SHIFT`.
- **Proofs.**
  - `diag/q1` was 18 frames of the first roll, which failed the strobe limit.
  - `diag/q2` was 47 frames across the roll as built (f146–230 every 2nd frame, plus key frames).

## The full render, measured (3 Dec 2026; `diag/check_v11.txt`, `diag/check_cover_gather.py`, `qc/`)
- **Kept frames.** f1–141 match render 5 within 2 code values (0 px above 2); f104 is identical. f142 is identical;
  f146/f150 differ in colour only (lit area xor 8 / 38 px). The roll shows from f154.
- **Shot B.** g247–408 match render 5's f199–360 within 1 code value, after one swap:
  - the full run's g283–284 had a dark dash on the red pillar (38 / 61 px above 2, at most 101 / 145);
  - g282–285 re-rendered alone match render 5 within 1; all 105 new frames f142–246 re-rendered match the full run
    exactly;
  - the re-rendered pair was swapped in; the originals are in `diag/fullrun_g283_284/`. Cause not established (the
    same kind of event as render 5's f13–37).
- **The roll.** The median strand angle follows the plan within 0.03° (54.96° → 90.00° at f186–190 → 54.96°). Peak turn
  rate 31.6°/s each way, even over f164–176 and f200–216.
- **The colour (D-41).** Each strand's hue along the middle row against a straight line across the frame: rms residual
  0.30° (f166), 0.26° (f188), 0.35° (f226); render 5's f164: 2.78°. At f188: 0.4° at the left edge to 24.2° at the right;
  thirds 0.4–7.0°, 7.8–15.2°, 15.9–24.2°.
- **The gather.** Lit px beside the gold strand, left / right: f236 1572 / 1175, f237 1018 / 591, f238 503 / 519 (the
  last strand on each side), f239 0 / 0. Render 5 left one strand alone at f191.
- **Camera A** (m/s): 0.445 (f150), 0.329 (f160), 0.214 (f170), 0.091 (f180), 0.050 from f190 to the cut.
- **Pace** (mean |dY| of luma per frame): transformation f104–152 2.42 (max 8.97 at f151); **the roll f153–226 14.73
  (max 20.89 at f161)**; gather f222–246 1.97. Largest frame-to-frame change of |dY| in f104–246: 3.43 at f222.
- **Render cost.** Shot A 403.9 s (median 2.14 s a frame), shot B 68.4 s.
- **Two checks amended after the full render** (both labelled in `plan_qc.py`; the results before are in
  `qc/plan_qc_before_amend.*`):
  - PLAN-ROLL-COVER read 0.9052 at f150. Over f150–152 the roll had turned 0.00–0.03° and the wall was still
    unfolding: the same measure on render 5 (no roll) reads 0.9056 / 0.9577 / 0.9901 against v11's 0.9052 / 0.9577 /
    0.9893. The window now opens at the first frame turned ≥ 0.1° (f153): 1.0 on every frame f153–226.
  - PLAN-GATHER-ORDER read 1.16 strands at f228 (limit 1). The frame's reach was rounded to whole strands, 18.59 → 19
    left and 15.31 → 15 right. Unrounded, the sides differ by at most 0.65 strand; the side shares (1.0 / 0.83) match
    the real reach ratio (0.82).

## Render 2 (3 Dec 2026): two changes after the render 1 critics; render 1 is kept in `render1/`
- **The ramp's stops by perceptual hue.** The same six stops, placed by OKLCH hue instead of HSV hue
  (`COMB_WALL_SPACE` "oklch"): 0 / 0.026 / 0.2295 / 0.423 / 0.6902 / 1 (render 1: 0 / 0.046 / 0.419 / 0.621 / 0.823 / 1).
  - Why: render 1 was even in HSV but not to the eye. In OKLCH its left third spanned 3.4° of hue, the right third
    12.3° (f188), and both critics read the left ~40 % as one red.
  - Render 2, OKLCH hue per third: 7.3–8.0°, rms 0.15–0.17° off a straight line (f166–226). End colours unchanged.
    In HSV it is now uneven by design (rms 1.3–1.5°).
- **The gather's last four strands in step by count.** The right side's share blends from 0.83 to 1 as G falls from 8
  to 4 (`COMB_GATHER_EVEN_BAND`).
  - Why: render 1 kept one strand more on the left than the right over f230–237, read by a critic as the left's red
    strands lingering.
  - Render 2: 5/5 (f234), 4/4, 3/3, 2/2, 1/1 (f238), 0 (f239). Only f233–237 differ from the colour run.
- **How it was rendered.** f142–246 with the new ramp (`diag/r2_f142_246`), then f222–246 with both changes
  (`diag/r2_gather`).
  - The two runs match exactly outside f233–237.
  - The colour proof's frames match the subset run's exactly.
  - f1–141 and g247–408 are render 1's frames (0 code values).
- **Unchanged:** geometry, the roll (angle within 0.03° of plan), camera, timing.
