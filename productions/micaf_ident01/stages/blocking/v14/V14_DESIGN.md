# MICAF ident 01, blocking v14: V42 packets at their own speeds (3 Dec 2026)

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`, "v14 brief")
Asked "After watching v13, how should the light in the strands go?", the Director chose: "Packets at own speeds".

This is a go-ahead to revise, not an approval. Sound, the motion stage and a final render still wait for the
Director's own words.

## What it answers
Critic 13 ranked first that v13's packets moved up the wall as one block.
- **MEASURED on v13.** Each strand's packets started at a random point: neighbours' correlation along the strand at zero
  offset was −0.21. But every strand ran at one speed. On the upright wall the 90th-percentile strand speed was only
  1.03–1.09 × the 10th (`diag/p1_speeds.txt`, v13 columns).
  - So the whole pattern scrolled up together.
  - Phase correlation read that as a pan (v13 report §2.2, §3.1).

## V42
- Strand k's packets travel at m_k × the act's speed curve, with m_k = 1 + 0.25 · (2 n_k − 1).
- n_k is a second white noise of k (uniform 0..1), independent of the phase noise.
- Every strand keeps the curve's shape at its own pace: faster into the fold (up to 16.9 px a frame at f200 for an
  average strand), calmer after. Neighbours overtake one another.
- The phase is uu / λ − m_k · comb_pulse_phase(f) + noise(k): `micaf_plan.COMB_PACKET_SPREAD`,
  `blocking_a.comb_material` "packet_spread".
- Nothing else changes: the mirror, the dim depth, the burst, the timing, the gold strand (never dimmed, so its speed
  does not show).
- The packets are off before f140 and after f290, so v14 renders f138–292 and reuses v13's other frames
  (`assemble_v14.sh`, checked on the overlap).

## Proof p1 (`diag/p1`, `diag/check_speeds.py` → `diag/p1_speeds.txt`, `diag/p1_sheet.png`)
Each strand's packet speed is MEASURED from consecutive frames (the shift along the strand that best matches the next
frame):

| | v13 | v14 p1 |
|---|---|---|
| upright f184–192, median speed (px a frame) | 7.7–10.6 | 7.5–10.4 (the plan: 7.7–11.0) |
| the same, 90th / 10th percentile strand | ×1.03–1.17 | **×1.51–1.62** |
| upright again f244–251 | ×1.04–1.08 | **×1.46–1.54** |
| slant f276–279 | ×1.19–1.44 | ×1.52–1.97 |

±25 % gives 0.8–1.2 between the 10th and 90th percentile strands, a ratio of 1.5, as measured.
- **The pan estimate still reads the packets.** On many upright pairs it is still 55–63 %W/s (f184–187, f244–251),
  because every packet still travels upward and phase correlation locks onto the median. Where it does not lock, it
  falls to about 0 (f187–188, f189–192).
- INFERRED: a pan estimate will keep reading a field that all flows one way at similar speeds. Spreading the speeds
  breaks the lock-step between neighbours, not the shared direction.
