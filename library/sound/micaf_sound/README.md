# micaf_sound

The MICAF ident's soundtrack: deep African drums and trumpet, kept for reuse.

- The Director, 3 Dec 2026: "i want you to keep the sound track. we may reuse it in the future", then "name them as
  micaf_sound".
- **Status: kept, not approved.** No stage or film has approved this sound. Reusing it in a film needs the Director's
  own words for that film.
- **Usage rights are NOT VERIFIED.** It was generated through Higgsfield on the account's "plus" plan (ElevenLabs Music
  v2.5, and Mirelo via FAL). Check the current Higgsfield and model terms for commercial use before any release.

## What is here
| Folder | Contents |
|---|---|
| `mixes/` | `micaf_sound_take_A_mix.wav`, `micaf_sound_take_B_mix.wav`: the full mixes of MICAF blocking v14 (19.5 s, 48 kHz, 24-bit, EBU R128 −23 LUFS) |
| `stems/` | per take: `_music` (the edited score), `_drum_hits` (D1 on burst / cut / resolve), `_light_effects` (S1–S6, quiet). Same gain as the mix; the three sum to the mix (VERIFIED, max difference 5×10⁻⁸ before 24-bit) |
| `source/` | every generated file as delivered (MP3), `micaf_sound_src_*`: the two unedited drum-and-trumpet takes (M2a = take A, M2b = take B), the D1 drum hit, the light effects S1–S6, and M1 |
| `picture_sync/` | each take muxed on the v14 picture (320×180), to hear the sync |
| `edit/` | the mix script (`mix_v14.py`, a snapshot that runs from the production folder), placements (`mix_*.json`), cue sheet, sync checks, the plan and the report |
| `micaf_sound_vs_picture.png` | each mix's loudness against the picture's cue frames |
| `manifest.json` | every file with sha256 and size; each source with model, Higgsfield job id, prompt and credits |

**M1 is not approved.** The Director: "none of the music is approved". It is in no mix and is kept only because it was
paid for.

## The music (MEASURED)
- Both takes: exactly **120 BPM**, 4/4.
- Bar downbeats in the unedited takes: 0.513 s (A) and 0.518 s (B), + 2k s.
- **Take A:**
  - 4-second phrases;
  - its last phrase hit is at raw 16.52 s;
  - fades out from raw 17.5 s.
- **Take B:**
  - accents every bar and grows throughout;
  - its final hit, the strongest onset, is at raw 18.52 s;
  - silent by about raw 21 s.
- **Fitted to v14:**
  - each take is delayed 0.27–0.28 s;
  - whole bars are removed (A: raw 4.52–6.52; B: raw 4.52–8.52) so the big hit lands on the resolve at 14.79 s;
  - the drums are silent to 0.98 s and bloom in over 1.2 s.
- **Sync check:** B 4/5, A 2/5 (`edit/sync_check_*.txt`, `edit/SOUND_REPORT.md`).
- **NOT VERIFIED** (no listening): whether the trumpet is present and good; whether the drums read as West African
  drums; whether the bar edits are seamless.

## To reuse on a new picture
1. Start from `source/micaf_sound_src_M2a_drums_trumpet.mp3` or `..._M2b_...` (unedited) and the D1 hit.
2. Find the new picture's key events. A 120 BPM bar grid fits if they are about 2 s apart. If not, move the picture
   or choose another tempo.
3. Edit as `edit/mix_v14.py` does: delay the take to the grid, remove or repeat whole bars on downbeats, put D1 on the
   exact frames, add effects, normalise.
4. Run `sync-check.mjs --cues-file`, and `media_inspect --audio required --lufs -23`.

Lesson: `lessons/entries/2026-12-03-ai-music-follows-tempo-and-instruments-not-times-in-seconds-.md`.
