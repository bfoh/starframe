# Proof 03 blind recognition test (for people, not AI)

The Director: "test the actual normal-speed footage with viewers who have not been told what the word is. Do not
substitute an AI reviewer with access to the project name for a genuinely blind test."

**This test has not been run.** It needs people the production team recruits. No AI reading is a substitute.

## What to send
Send only the neutral video files below, without this folder's name. Each file has:
- one second of black;
- then the 7-second shot (168 frames, 24 fps, 640x360 grey clay blocking);
- a counter band under the picture reading `frame NNN  s.ss s`;
- no title, no word, no production name.

| File | Note |
|---|---|
| `P3_sequence_K.mp4` | one of the three studies |
| `P3_sequence_L.mp4` | one of the three studies |
| `P3_sequence_M.mp4` | one of the three studies |

- The mapping to candidates is in `KEY_DO_NOT_SEND.json`. Do not send it, and do not open it in front of viewers.
- Give each viewer **one** sequence only, rotating K, L, M between viewers. A viewer who has seen one study knows the
  word and cannot judge another.
- At least 5 viewers per sequence gives a usable median; 15 people in total covers all three.

## What to say (read it out exactly; add nothing)
"This is a 7-second shot from the opening of a film title. Play it once at normal speed, full screen. If at any
moment you can confidently read text, press pause straight away and write down the frame number shown under the
picture and what you read. Then continue playing. Answer the questions at the end."

## Questions (after the first viewing, before any replay)
1. At which frame did you first confidently read the **whole** text? What did it say?
2. Before that, did you read any part of it (letters or another word)? What, and at about which frame?
3. In the first seconds, before you could read anything, what did you think you were looking at?
4. Did any letter look like a number, a symbol or an unfinished shape? Which one?
5. Did any moment feel too fast, jerky or confusing? At about which frame?
6. How sure are you of answer 1: low, medium or high?

## Recording
- Write one row per viewer in `responses.csv`. Do not correct anyone's spelling.
- Do not tell anyone the answer until every viewer has finished.
- Local frame N in the files is global frame N + 143 in the review documents. Frame 118, for example, is global 261.
- The proxy recognition frames were MEASURED from projection: A 261, B 269, C 267 (local 118, 126, 124). The test
  checks them against people. The production team copies the result into the Director review as MEASURED (human),
  with the number of viewers.
