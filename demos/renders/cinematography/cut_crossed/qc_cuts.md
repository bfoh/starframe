# Connected-cut QC

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematography/cut_crossed/cutlist.json`  
Created: 2026-11-20T18:32:23  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| SHOT-SUBJ-IN-FRAME:A_truck | 0 item(s) | empty None | PASS | Runner centre must stay in frame through shot A_truck (its own camera) |
| SHOT-SUBJ-IN-FRAME:B_three_quarter | 0 item(s) | empty None | PASS | Runner centre must stay in frame through shot B_three_quarter (its own camera) |
| CUT-POS-JUMP@73 | 1.172e-07 | <= 0.1 | PASS | match cut: the eye lands where the subject was (practice threshold, frame widths) |
| CUT-SCREEN-DIR@73 | 0 | == 1 | FAIL | subject travels right on screen before the cut and left after (a reversal reads as crossing the line) |
| CUT-LINE-SIDE@73 | 0 | == 1 | FAIL | 180-degree rule against the subject travel direction: camera sides -1 / +1 (0 = on the line) |

## Notes

- matching thresholds are practice notes (unsourced); a passing cut is not an approved cut
