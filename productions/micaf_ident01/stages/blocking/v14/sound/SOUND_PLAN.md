# MICAF ident 01, blocking v14: sound plan via the Higgsfield MCP (3 Dec 2026)

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`, "sound brief")
> "work on the sound now. use the higgsfield mcp"

The picture is blocking v14 as built (468 frames, 24 fps, 19.5 s). It does not move, so the sound is aligned to the
picture.

## Status
- Nothing has been generated.
- No credits have been spent: only read-only calls and cost quotes.
- Nothing is authorised yet.

Higgsfield balance at 3 Dec 2026: **19.89 credits** (plan "plus"). There is no free-trial unlimited allowance for audio
(`models_explore`: unlim not available).

## Cue sheet (`cue_sheet.json`; `cues.json` holds the cues the sync check tests)
Each event is MEASURED on the v14 frames (`diag/picture_events.py` → `diag/picture_events.txt`,
`diag/events_sheet.png`). Time t = (frame − 1) / 24.

| Frame | t (s) | Event | Sound |
|---|---|---|---|
| f14 | 0.54 | first spark | S1 spark |
| f26 | 1.04 | the light tears open (upper cut f25–28, lower cut f31–35) | S2 tear, one gesture |
| f49 | 2.00 | colour reaches the faces | music: pad enters |
| f104 | 4.29 | the M shreds into strands | music: pulse begins |
| f212 | 8.79 | burst out of V (ring f209–229) | S3 bloom + music climax |
| f299 | 12.42 | the gold line alone (f299–306) | break: music almost silent |
| f307 | 12.75 | hard cut to shot B, the line draws, beams f318–343 | S4 line ignites + music downbeat |
| f356 | 14.79 | resolve: the cut lights white | S5 shimmer + resolve chord |
| f359–385 | 14.92–16.0 | letters MICAF / STUDIOS | music holds |
| f393, f415 | 16.33, 17.29 | glint down the upper cut, then the lower | S6 glint, twice (the second quieter) |
| f439–451 | 18.25–18.75 | exit | music fades |
| f458 | 19.04 | last spark, then black to f468 | S1 again, quieter |

**A 120 BPM grid fits the picture (MEASURED from the cue times).**
- With a downbeat at the resolve (14.79 s), these land on beats within ±42 ms:
  - downbeats: the burst (8.79 s), the cut (12.75 s, −42 ms), the resolve (14.79 s);
  - beats: the shred, the packets, upright, the glint, the exit.
- That is inside the sync check's ±100 ms.
- So the music is asked for at 120 BPM. Its real tempo and phase are then measured, and it is offset (and stretched by
  no more than ±3 % if needed) so that its downbeats meet these three.

## The rules this follows
`soundtrack` skill:
- mark the cut with harmony, not volume: +3–5 dB, never more than +6 dB except a stinger we can name (the bloom);
- a break before the payoff (the gold line alone, f299–306);
- stagger the layers.

Research §6 and R-14:
- the opening tear (two cuts 0.25 s apart) is ONE rising sound, never two strikes;
- so it cannot echo a famous two-note sting;
- no other studio's rhythm or timbre is asked for;
- no brand names, personal details or reference media go into any prompt.

## Costed plan (quotes from `estimate_audio_cost`, 3 Dec 2026)

| # | Item | Model | Length | Credits | Quote |
|---|---|---|---|---|---|
| M1 | Music bed, instrumental, 120 BPM, prompted to the cue sheet | elevenlabs_music_v2_5 | 24 s | 3.49 | quote:UKPwCKynLDTTD1_JenCN6g |
| S1 | Spark (f14; reused, quieter, at f458) | mirelo_text_to_audio | 2 s | 0.50 | quote:9pF2Bffl2JQTr6NpEjbR_w |
| S2 | Light tears open, one gesture (f26) | mirelo_text_to_audio | 2 s | 0.50 | quote:1FhrYGUnnqjXgyUuOhoQ_w |
| S3 | Bloom of light (burst f209–229) | mirelo_text_to_audio | 4 s | 1.00 | quote:q2ZApFPIKWD7cuTTN3-C8g |
| S4 | Line ignites and draws, sparks (cut f307 → beams) | mirelo_text_to_audio | 3 s | 0.75 | quote:TGEdj86iczfiUqyIH7lAwg |
| S5 | Resolve shimmer (f356) | mirelo_text_to_audio | 3 s | 0.75 | quote:3fySN2lV0x3uq7YPrbc1Hg |
| S6 | Glint along the cut (f393; quieter repeat at f415) | mirelo_text_to_audio | 2 s | 0.50 | quote:-TH5h6wei4kcNnrp4mKNFQ |
| | **Total** | | | **7.49** | leaves 12.40 |

Option: two music takes instead of one (batch of 2), +3.49, for a total of 10.98.

**Prompts.** Each quote_ref holds the exact prompt that will be sent.
- The music prompt describes the arc in seconds:
  - near silence;
  - drone and pad from 1.5 s;
  - arpeggiated pulse building from 4.3 s;
  - climax bloom at 8.8 s, then flowing back down;
  - a break at 12.4 s;
  - a clean downbeat at 12.75 s;
  - a warm major resolve at 14.8 s, sustaining;
  - a fade from 18.3 s.
- Each SFX prompt names one sound and ends "no music".

## After generation (no further cost)
1. Download, measure the music's tempo and downbeats, and align it to the 120 BPM grid above.
2. Place S1–S6 at their frames.
3. Mix to EBU R128 −23 LUFS integrated, true peak ≤ −1 dBTP. This is the BRIEF's default; the spec is still open (D-11).
4. Mux into `blocking_v14_sound.mp4`. The picture stream is copied, not re-encoded.
5. Checks:
   - `sync-check.mjs --cues-file cues.json`: OFF-BEAT > ±100 ms, STARTLE > +6 dB;
   - `media_inspect` loudness and true peak;
   - a review pack at normal speed.
6. If a sound misses badly: report it. Any retake is a new costed request to the Director.

## Not decided by this plan (open)
- D-11: the sonic logo, the loudness spec, the final route. A composer can replace any of this later.
- The motion stage and the final render.

---

## Round 1 result (3 Dec 2026)
- **Spent and MEASURED.** The seven jobs completed; the balance went from 19.89 to 12.40, exactly the quoted 7.49.
  Files are in `raw/` and `wav/`; the measurements are in `diag/music_analysis.txt` and `diag/sfx_analysis.txt`.
- **M1 kept the tempo** (MEASURED): exactly 120 BPM, beats at 0.173 s + k · 0.5 s.
- **M1 ignored the timeline in its prompt** (MEASURED):
  - no climax at 8.8 s and no break at 12.4 s;
  - a steady build from −50 dB RMS at 2 s to a peak of −23 dB at 15 s, then a fade from 17.5 s.
  - INFERRED: this model follows tempo and instruments, not times in seconds, so sync has to be made in the edit.
- **The Director's verdict:** "none of the music is approved. i need a sound full of African deep drum and trumpet".
  M1 is not used.
- **Effects MEASURED:**
  - S2 (tear) holds two hits 0.4 s apart; only its first would be used.
  - S4 and S5 are quiet (RMS peaks −38 and −39 dB).

## Round 2 quotes: deep African drums and trumpet (3 Dec 2026, nothing generated)
| # | Item | Model | Length | Credits | Quote |
|---|---|---|---|---|---|
| M2 | Score: deep West African bass drums (dunun), djembe, talking drum, bold solo trumpet; 120 BPM; drum hit near 9 s, break before 12.75 s, trumpet call on the cut, held trumpet note over a massive drum hit at 14.8 s; **two takes** | elevenlabs_music_v2_5 | 24 s ×2 | 6.98 | quote:VrYkdwNmSEaLdnfTHDo42w |
| M2' | the same, one take | elevenlabs_music_v2_5 | 24 s | 3.49 | quote:MLOEhhr61HYYM5G9Yi9EWg |
| D1 | One deep African bass-drum hit, to place on the exact frames: burst f212, cut f307, resolve f356 | mirelo_text_to_audio | 2 s | 0.50 | quote:ik8uf6CjMltPNfQzxLemcA |

Two takes plus D1 cost 7.48 and leave 4.92. One take plus D1 costs 3.99 and leaves 8.41.

D1 exists because round 1 measured that the music model does not place events in time. The drum hits on the
picture's frames come from D1, placed in the edit. The score carries the groove and the trumpet and is aligned on its
beat grid.
