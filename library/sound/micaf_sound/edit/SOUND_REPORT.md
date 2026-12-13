# MICAF ident 01, blocking v14: sound, round 2 (deep African drums and trumpet), 3 Dec 2026

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`)
1. "work on the sound now. use the higgsfield mcp"
2. Round 1, asked about spending: "Yes, 7.49 credits (Recommended)".
3. Asked whether to guard Higgsfield: "Yes, guard Higgsfield (Recommended)".
4. After round 1 was generated: "none of the music is approved. i need a sound full of African deep drum and trumpet"
5. Round 2, asked about spending: "Two takes, 7.48 credits (Recommended)".
6. Asked about the light effects: "Keep them, quietly (Recommended)".

Nothing here is approved. The picture is blocking v14 as built and unchanged (its video stream is copied).

## Watch / listen
Use headphones or good speakers, at normal speed, at least twice each.

| File | What |
|---|---|
| `review/v14_sound_B_x3.mp4` | **take B** at 3× view (960×540), with sound |
| `review/v14_sound_A_x3.mp4` | **take A** at 3× view, with sound |
| `blocking_v14_sound_B.mp4`, `blocking_v14_sound_A.mp4` | the same at 320×180 |
| `review/sound_vs_picture.png` | each mix's loudness against the picture's cue frames and the 120 BPM bar grid |
| `mix/mix_A.wav`, `mix/mix_B.wav` | the mixes, 48 kHz |

## Spend (MEASURED from the account)
- **Round 1: 7.49 credits.** Music M1 plus effects S1–S6. M1 is not approved and not used.
- **Round 2: 7.48 credits.** Two drum-and-trumpet takes at 3.49 each, plus the D1 drum hit at 0.50.
  - The two takes came back as two separate jobs: 7b44dc68… (take A) and ee50aba0… (take B).
  - The transactions show exactly 2 × 3.49 + 0.50.
- **Balance: 19.89 → 4.92.** Both rounds were recorded in `authorizations/paid_generation.json` with your words.

## What was done
- **The edit.** Both takes came back at exactly 120 BPM (MEASURED: bar downbeats at raw 0.513 s and 0.518 s + 2k s).
  - The picture's own events sit on a 120 BPM grid: the burst at 8.79 s, the cut at 12.75 s and the resolve at
    14.79 s are bar downbeats (`SOUND_PLAN.md`).
  - So each take is delayed (0.279 s and 0.274 s) to put its downbeats on that grid.
  - Then whole bars are removed (20 ms crossfades ending on the downbeat) so its biggest late hit lands on the
    resolve:
    - **take A:** one bar out, so its last phrase hit (raw 16.52 s) lands on f356;
    - **take B:** two bars out, so its final hit (raw 18.52 s, its strongest onset) lands on f356.
- **The opening.** Both takes open with a hit at 0.79 s.
  - That is 0.25 s before the tear (f26), and two hits 0.25 s apart would sound like a two-note sting (PLAN R-14).
  - That hit also masked the tear in the sync check.
  - So the drums are silent until 0.98 s and bloom in over 1.2 s, out of the tear.
- **D1, the deep drum hit,** is placed on the burst (f212), on the cut's downbeat (12.79 s, 42 ms after the cut frame)
  and on the resolve (f356). Its level is set against the music's local level.
- **The light effects S1–S6 are kept quietly,** on their frames:
  - the spark;
  - the tear (only its first hit);
  - the bloom;
  - the line;
  - the resolve shimmer;
  - the glint, twice;
  - the last spark.
- **Loudness:** both mixes are normalised to EBU R128 −23 LUFS integrated (the BRIEF's default; D-11 is still open).
- Script: `mix_v14.py` (`python3 mix_v14.py A|B`); placements are in `mix/mix_A.json` and `mix/mix_B.json`.

## Measured
### Sync check (`soundtrack` sync-check.mjs, ±100 ms, STARTLE > +6 dB; `mix/sync_check_*.txt`)
| Cue | Take B | Take A |
|---|---|---|
| f26 tear, 1.04 s | −62 ms, **+6.2 dB STARTLE** | −62 ms, **+8.5 dB STARTLE** |
| f212 burst, 8.79 s | +8 ms, +5.0 dB ok | +8 ms, +4.5 dB ok |
| f307 cut, 12.75 s | +50 ms, +5.6 dB ok | +60 ms, −0.2 dB ok |
| f356 resolve, 14.79 s | +8 ms, +3.2 dB ok | +28 ms, **+7.3 dB STARTLE** |
| f393 glint, 16.33 s | +7 ms ok | **+257 ms OFF-BEAT** |
| **result** | **4/5** | **2/5** |

What the misses are:
- **The tear (both takes).** The check compares it with the film's first second, which is black with a 0.2 s spark.
  Any tear that matches the picture (black, then the light tearing open) reads as a jump.
  - Shortening the drums' entry made it worse: a 0.37 s entry read +10.7 / +16.9 dB.
  - Lowering the tear by 2 dB changed it by less than 0.5 dB.
  - INFERRED: here the check measures the picture's own contrast. The tear is named as the opening's deliberate
    event; your ears decide whether it startles.
- **Take A's resolve.** VERIFIED by a test without D1, which still measured +7.1 dB. The jump is the music's own
  phrase: a quiet bar, then its hit.
- **Take A's glint.** Take A is still playing in the hold, so the quiet glint is not heard as an event.

### Media (`media_inspect`, `mix/media_*.md`)
- **Audio passes in both mixes:**
  - present;
  - loudness −23.0 LUFS;
  - true peak −2.5 dBTP (B) and −6.2 dBTP (A).
- **AUDIO-SILENCE WARN:** 0–0.50 s in both. That is planned: black before the spark.
- **Take B is also silent 18.12–18.97 s** (WARN). The score has rung out, so the exit is silent and the last spark
  sounds alone.
- **MEDIA-BLACK and MEDIA-FREEZE FAIL** are v14's picture windows: the thin-line beats, the black from 18.54 s and
  the hold at 15.9–16.4 s. They are unchanged from v14's own QC.

### Shape (OBSERVED on `review/sound_vs_picture.png`)
- **Take B builds bar by bar.** It peaks on the cut and the resolve, rings out under the letters and the glint, and
  leaves the exit almost silent.
- **Take A is flatter.**
  - It has a phrase hit at 6.8 s, where nothing happens in the picture (mid-roll).
  - It plays on through the hold until a forced fade at 19.1–19.45 s.

## Not verified (needs your ears)
- **Whether the trumpet is there and reads as "full of trumpet".** I cannot hear. The measurements cover tempo,
  onsets, loudness and spectrum only. The prompt asked for a bold solo trumpet; nothing here proves it is present or
  good.
- **Whether the drums read as deep African drums.** The prompt named dunun, djembe and talking drum. The low band
  is strong (MEASURED: < 150 Hz energy at −11 to −20 dB at the hits), but the instruments are not identified by
  measurement.
- **Whether the bar edits are seamless.** They join on downbeats with 20 ms crossfades. A melody line across a removed
  bar could still be cut mid-phrase.

## Open
- **D-S1: which take?** Or neither.
- **D-11:** the sonic logo and the loudness spec. −23 LUFS is the default, not your choice.
- The motion stage and the final render: they still wait for your own words.
- **Credits:** 4.92 remain, enough for one more music take (3.49) and one effect.
