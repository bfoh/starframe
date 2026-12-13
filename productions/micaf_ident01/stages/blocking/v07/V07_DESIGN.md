# MICAF ident 01, blocking v07: the pass-through keeps moving (V23 first), then V24–V27

**Status (2 Dec 2026): a design for a blocking revision. Nothing is approved.**

## The Director's words
After the v06 report, I asked "Build v07 with V23 (fix the stop at the pass-through) first?". The Director answered
**"Yes, build v07"**. This is a go-ahead to revise; it approves no stage.

**How I read it (INTERPRETATION, stated so the Director can correct it).** As with v06, I take it as the v06 report's
§7 with V23 first: **V23, V24, V25, V26, V27**. V23 includes both of its parts: (a) the turn starts earlier, and (b) the
travelling pulses.

## Not decided, so unchanged in v07
- **D-27 (more time for the strands).** Not answered. The 15 s runtime and the strand act's frames (f104–198) stay.
- **D-16 (QC exemptions).** Not answered, so no check changes its rule:
  - CUT-LEAD (f144–145) and WINDOW-TEXTURE are expected to fail as in v06, by V16's and V20's design.
  - MEDIA-BLACK on the thin lone strand is expected to stay. V25 leaves it alone for 3 frames instead of 4.
- **Shot A's face level** (0.8 against the lock-up's 1.0). This is a look decision for the Director, so it is unchanged.
- **Also unchanged:** D-28, D-25, D-23, D-17, D-20 and D-22, and the beams' look.
- **No paid generation.** Toggleops is still not connected (D-12).

## What changes (v06 → v07), and the check that proves each
Each new check was run on v06 first (`v06/qc/plan_qc_v07checks.md`, MEASURED). Each fails there, on the problem it was
written for.

| | Problem in v06 (v06 report §5) | v07 | Proving check (`scripts/plan_qc.py` `v07_checks`) | v06 |
|---|---|---|---|---|
| **V23 (first)** | The motion stops at the pass-through: mean \|dY\| is 1.4 at f146 (both critics; CONFIRMED). The cause was MEASURED: camera A travels along the strands' axis without rotating, and the bundle's turn was held until f146 | (a) The turn starts at f143, overlapping the dissolve. It follows one monotone path: a centripetal Catmull-Rom through the knots, with progress by PCHIP of arc length (`strand_turn`). It holds exactly before f143 and after f173. (b) A faint pulse along every strand, fixed in the world (cosine, λ 0.8 m, amplitude 0.35, mean 1, f130–168), so forward travel shows inside the bundle | **PLAN-FLOW**: mean \|dY\| ≥ 5 on every frame f138–165 | **1.4** at f146 ✘ |
| **V24** | The turn and the roll stop at horizontal: 0.8°/f between peaks of 6.5 and 5.2 (CONFIRMED) | The roll starts at f166 (was f171; proof 1 tried f167) while the turn eases out. Both turn the strands the same way (MEASURED on v06: the angle rises through 180°). NF_01's curve shape is kept | **PLAN-ROLL-CONT**: smallest angular speed between the turn's peak and the next, over the smaller peak, ≥ 0.5 | **0.15** ✘ |
| **V25** | The gather drops to one strand in one frame (3448 → 680 lit px), and the lone strand is still (0.25 px/f) | The wall goes out f186–192. The 8 strands nearest the gold strand then go out one a frame, dark at f189 … f196. The lone strand slides 6 px into its join position over f189–198, accelerating (0.4u + 0.6u²) | **PLAN-GATHER-STEP**: largest one-frame drop of lit px ≤ 50 %. **PLAN-LONE-MOVE**: mean \|dY\| ≥ 1 on f195–198 | **0.80** ✘ / **0.5** ✘ |
| **V26** | The exit hairline grows (31 → 35 → 46 px, f344–346) and glows green-cyan | The hairline is a segment that appears inside what is left of the closing V and runs down into T1 (`HAIR_EXIT_SEG`). The pieces' specular goes to 0 from f340: the green is the denoiser's (VERIFIED, `diag/tint_test/RESULT.md`) | **PLAN-EXIT-LEN**: the longest bright shape never grows by more than 2 px a frame, f338–352. **PLAN-EXIT-HUE**: median G − R of the glow ≤ 2 | **+11** ✘ / **+7** ✘ |
| **V27** | The seal flashes a halo, up to 877 px outside the mark (f248–251) | The rim lights at 1.2 (was 2.5) and goes out over f248–250 as the interior fills (`diag/seal_test/RESULT.md`) | **PLAN-SEAL-HALO**: lit px outside the lock-up f246–254 ≤ 100 | **877** ✘ |

**Two limits are PROPOSALS:** FLOW's 5 and SEAL-HALO's 100. EXIT-HUE's 2 allows the ±1 rounding of a neutral white's
edges.

### V23 in numbers (`micaf_plan.strand_turn`; the scene's own log, `blocking_log.json` v13.v07)
- **f143:** the turn starts. Angular speed 0.04°/f at f144, then 0.18 at f146, 0.46 at f152 and 2.9 at f162.
  - The vanishing point moves about 2 px a frame through f146–151.
  - It passes the frame's centre at f152 (v06: f155) and leaves at about f163 (v06: f164).
- **v06 for comparison:** the vanishing point was held until f146, moved 19 px over f146–155 and 140 px over f155–162
  ("hovers, then darts").
- **After f173 the yaw holds at exactly 90°.** v06's per-angle Catmull-Rom overshot to 94.4° at about f182.
- **The pulse's speed:** the camera's step over the wavelength is at most 0.14 m / 0.8 m a frame, at any depth, so it
  should not strobe.

## What the key-frame proofs found before the full render (`_proof1`, `_proof2`; `diag/proof_measure.py`)
| Proof | Found (MEASURED) | Change |
|---|---|---|
| 1 (f135–179, 184–203, 246–254, 325, 336–352) | **FLOW 14.3** (smallest, at f138; **f146 25.2** against v06's 1.4). GATHER-STEP 0.46. LONE-MOVE 2.22: the line moves 1.2–2.8 px/f. EXIT-HUE +1: the glow is warm, −5 to −9 at f345–352. SEAL-HALO 2 px. ENTRY-STEP 7.2 at f143 (v06's proofs: 7.2 at the same frame). Near-white share f146–198 0.017 | — |
| 1 | **ROLL-CONT 0.46**: 7.1°/f at f166, then 2.5 at f167 and 5.5 at f168. The roll's first step shows only at f168, because the roll's value at its start frame is 0 | The roll starts at f166 |
| 1 | **EXIT-LEN +5**: 29 px at f345, then 34 at f346 (segment 0.25–0.85 at strength 3; the f345 segment at 1.5 reads shorter) | The f345–349 segments are shorter: (0.35, 0.92), (0.25, 0.76), (0.12, 0.54), (0.04, 0.30), (0, 0.10) |
| 2 (f158–179, 184–198, 325, 336–352) | **ROLL-CONT 1.0**: 7.1°/f at f166, then 6.3, 5.3, 5.1, 4.7 … (no dip). **EXIT-LEN +1**: 31, 29, 24, 16, 14, 6 px (f344–349; the +1 is the spark at f350). EXIT-HUE +1. GATHER-STEP 0.46 and LONE-MOVE 2.22, unchanged. OBSERVED (`_proof2/gather_exit_sheet.png`): the last strands go out one at a time (f192–195), and the gold strand drifts outward. The hairline appears inside the V's remnant and runs down into T1 with no green glow. The wall thins about 4 f earlier than in v06 (f187–190) | Kept for the full render |
| pulse test (`diag/pulse_test/RESULT.md`) | With the pulse off, f146 is 24.8: the turn alone removes the stop. This VERIFIES v06's suspected cause. The pulse adds about 4 levels a frame (faint) | Kept, as approved in V23, and reported as faint |

## The intent given to the critics
The v06 intent, plus:
- the camera's travel never stops at the pass-through;
- the turn hands over to the roll without stopping;
- the strands go out one by one;
- the last strand is still moving when the cut lands;
- the exit hairline runs back into the point without growing;
- the cut's light returns, edge first, without a halo.
