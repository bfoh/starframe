# Connected-cut QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/handoff_naive/cutlist.json`  
Created: 2026-11-20T18:31:10  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SHOT-SUBJ-IN-FRAME:A_truck | 0 item(s) | empty None | PASS | Monolith centre must stay in frame through shot A_truck (its own camera) |
| SHOT-SUBJ-IN-FRAME:B_orbit | 0 item(s) | empty None | PASS | Monolith centre must stay in frame through shot B_orbit (its own camera) |
| CUT-POS-JUMP@73 | 0.005556 | <= 0.1 | PASS | match cut: the eye lands where the subject was (practice threshold, frame widths) |
| CUT-LINE-SIDE@73 | 1 | == 1 | PASS | 180-degree rule against the declared line: camera sides -1 / -1 (0 = on the line) |
| CUT-CAM-VEL@73 | 0.3245 | <= 0.1 | FAIL | connected cut: camera 1.196 -> 0.915 m/s at the cut instant (each side extrapolated from its own frames) must continue: no velocity kick |
| CUT-CAM-ROT@73 | 7.314 | <= 1.0 | FAIL | connected cut: view rotation 0.00 -> 7.31 deg/s (vectors) must continue |

## Notes

- cut @73: subject still on one side (speed 0.000 / 0.000 m/s): screen direction not checked
- matching thresholds are practice notes (unsourced); a passing cut is not an approved cut
