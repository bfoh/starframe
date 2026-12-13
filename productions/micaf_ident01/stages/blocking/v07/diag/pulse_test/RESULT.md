# V23 pulse test (v07 proof 1 scene, camera A, 320×180, f143–149)

`pulse_test.py` sets every strand material's `pulse_a` keys to 0, so the turn (V23 a) is on and the travelling
pulse (V23 b) is off. The frames are compared with proof 1, where both are on, and with v06, where both are off and the
turn is held until f146. Values are the mean |dY| (luma, whole frame) against the frame before. All MEASURED.

| | f144 | f145 | f146 | f147 | f148 | f149 |
|---|---|---|---|---|---|---|
| v06: turn held to f146, no pulse | 15.8 | 6.4 | **1.4** | 19.8 | 37.0 | 55.1 |
| v07 proof, turn from f143, pulse off | 18.1 | 18.9 | **24.8** | 32.7 | 44.6 | 48.9 |
| v07 proof 1: turn from f143, pulse on | 18.9 | 19.5 | **25.2** | 33.0 | 44.9 | 49.2 |

Pulse on minus pulse off, on the same frame: mean |dY| 3.6–4.5 (f143–149).

**What it shows:**
- **The turn alone removes the stop:** f146 goes from 1.4 to 24.8. Only the turn changes between v06 and this test in
  f143–149, so this VERIFIES v06's suspected cause: camera A's travel along the strands' axis is invisible, and the turn
  was held until f146 (lesson `2026-12-01-travel-along-long-lines-parallel-to-the-camera-s-path-is-inv.md`).
- **The pulse adds about 0.3–0.8 to the frame difference.** It changes each frame by about 4 levels: faint, as
  planned. Whether it makes the forward travel read is a question for normal-speed viewing, not for this measure.
