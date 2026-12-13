# MICAF ident 01: v14 at 1920×1080 with sound take A (rendered on Higgsfield, 3–4 Dec 2026)

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`)
1. "when you are done, render the second ident  in 1080 p in the cloud"
2. "v14_sound_A_x3.mp4 this"
3. "Yes, skip to final" (recorded in `gates.json` for all four stages)
4. "do the rendering on higgsfield with the mcp instead of on my mac so it's faster"
5. "i have added some credit on higgsfield. please check and continue rendering" (`authorizations/paid_generation.json`)
6. "install the latest blender on the rented gpu"

Nothing here is approved. This is v14 as built, rendered at 1920×1080 with take A, for the Director to judge.

## Files
| File | What |
|---|---|
| `MICAF_ident01_v14_1080p_soundA.mp4` | H.264 1920×1080, 24 fps, yuv420p BT.709, CRF 14 + AAC 320k, 19.5 s (8.5 MB) |
| `MICAF_ident01_v14_1080p_soundA_ProRes422HQ.mov` | master: ProRes 422 HQ 10-bit + 24-bit PCM (192 MB) |
| `frames/f0001–f0468.png` | the 468 rendered frames |
| `review/v14_vs_1080p.png` | v14 (320×180) beside the 1080p render, six moments |
| `review/contact_every12.png` | every 12th frame |
| `qc/` | media checks, sync check, every frame against v14 |
| `cloud/` | the CPU-vs-GPU checks |

## How it was rendered (MEASURED)
- **Box:** one Higgsfield L40S (46 GB), 4 CPU cores, Ubuntu 24.04, NVIDIA driver 620.70. Billed 22:34:46–22:51:45 UTC:
  **20.11 credits**. The cap was 100.
- **Blender:** 3.6.23 with Cycles OptiX on the L40S. The settings are v14's, unchanged (4 samples + OIDN; 64 samples and no
  denoiser in f104–306; no motion blur; Standard view + Fog Glow size 7). Only the size changed (`SF_RES=1920,1080`).
- **Render time:** 594 s for 468 frames. Strand act median 0.73 s a frame; other frames 1.7 s.
  - The Mac's time for the same frames (i7-4770HQ, CPU): 18.6–20 s, and 194–265 s in the strand act; about 14 h in all.
  - The Mac render was stopped after 72 frames; they are kept in `mac_partial/`.
- **Blender 5.3.0** (the latest, released 10 Nov 2026) was installed on the box as asked. It cannot run the v14 scripts:
  - it stops at `micaf_scene.py:245` because the material input `"Specular"` no longer exists;
  - 5.x also removed the compositor API that builds the Fog Glow, and mesh auto-smooth.
  - Porting would also change the look (the glow was reimplemented after 3.6), so v14 was rendered with 3.6.23.
- **Transfer:**
  - The bundle was 19 files: the scripts, `lib/starframe`, the traced logo `micaf_clean.json` and a gates copy holding
    only the approvals. Paths naming the Mac user were replaced.
  - It went up, and the frames came back, AES-256 encrypted with a key kept in this session, through the account's
    Higgsfield file storage. The md5 matched at both ends.
  - The box's `/workspace/sf_job/` still holds the frames.

## CPU vs GPU (VERIFIED: same script, same Blender, same size)
- **4 test frames** (73, 188, 212, 380), the Mac's 1080p CPU frames against the L40S:
  - mean |difference| 0.0000–0.0003 out of 255;
  - 0.010–0.071 % of pixels differ at all, and at most 6 pixels per frame by more than 8.
- **f1–72** (the Mac's stopped run) against the cloud frames:
  - mean |difference| 0.0004;
  - at most 0.69 % of a frame's pixels differ, and at most 21 pixels by more than 8.
- The device does not change the picture. Every difference from v14 below comes from the size.

## Media checks (`media_inspect`, `qc/media_*.md`)
- **Pass:**
  - decode, 468 frames, 24 fps, 1920×1080, even dimensions;
  - yuv420p (MP4);
  - no black outside v14's planned windows (the thin-line beats at 12.4–13.1 s and the exit at 18.5–19.5 s);
  - audio present, −23.0 LUFS, true peak −6.2 dBTP.
- **WARN:**
  - AUDIO-SILENCE at 0–0.50 s, as in v14 (black before the spark);
  - the ProRes is yuv422p10le, as a master should be.
- **FAIL MEDIA-FREEZE, 15.9–18.3 s.** v14 froze only at 15.9–16.4 s.
  - MEASURED, frame to frame: the glints are there at 1080p. They change the same share of pixels as in v14 (0.07 % at
    f393, 0.23 % at f400), but each changes 2–4× less brightness (mean 0.02–0.08 vs 0.05–0.28), so the detector reads the
    hold as still.
  - INFERRED: the glint's own glow is smaller at 1080p (see "The glow").

## Sync (`qc/sync_check.txt`)
2/5, identical to take A on the v14 picture (`../../blocking/v14/sound/mix/sync_check_A.txt`), because the audio is the same:
- the tear startles (+8.5 dB);
- the burst and the cut are ok;
- the resolve startles (+7.3 dB), which is the music's own phrase;
- the glint is off-beat (+257 ms).

## Against v14 (every frame; `qc/compare_v14_320.txt`)
The 1080p frames were downscaled in linear light to 320×180 and compared with v14:
- mean |difference| has a median of 0.99, and 2.6 at the 90th percentile;
- **36 frames are above 3, all in the tear (f20–40), worst at f31 (9.4).**
- At f31, mean luma is 15.8 in v14 and 5.9 at 1080p; the lit area (> 40) is 10.8 % vs 3.7 % of the frame.

## The glow (cause VERIFIED; `diag_glare/glow_test_f31.txt`, `review/glow_f31_v14_vs_1080_size7_size9.png`)
**Test:** f31 rendered on the Mac in Blender 3.6.23 with the glow off at 320 and at 1080, and with glow size 9 at 1080.
All values are measured in the 320×180 frame.

| f31 | mean luma | px > 10 | px > 40 | mean \|d\| vs v14 |
|---|---|---|---|---|
| v14, 320, glow size 7 (as built) | 15.75 | 27.7 % | 10.8 % | 0 |
| 320, glow off | 3.67 | 1.6 % | 1.5 % | 11.64 |
| **1080, glow size 7 (delivered)** | **5.93** | 6.0 % | 3.7 % | **9.40** |
| 1080, glow off | 3.22 | 1.4 % | 1.4 % | 12.08 |
| 1080, glow size 9 (test) | 12.89 | 17.2 % | 8.7 % | 4.12 |

- **With the glow off, 320 and 1080 match** (3.67 vs 3.22). The geometry and light scale with the size.
- **The Fog Glow does not scale.** It adds +12.1 luma at 320 but only +2.7 at 1080: in Blender 3.6 it spreads over a
  fixed number of pixels.
  - `micaf_scene.py`'s comment ("size is relative to the image") was never tested; it is wrong for this setup.
  - Lesson: `lessons/entries/2026-12-04-fog-glow-does-not-scale-…md`.
- **OBSERVED on the sheets:**
  - the wide warm halo round the tear (f27–31) and the soft bloom under the mark at the resolve (f356) are mostly
    gone at 1080p;
  - the strands, the burst and the type look the same, and cleaner: no stair-stepping, sharp letters.
- **Size 9 (the node's maximum)** closes about half the gap at f31, but its halo is still tighter and whiter than v14's.

**D-F1, answered 4 Dec 2026:** "Keep as delivered" (`notes/DIRECTOR_NOTES.md`). The options were:
- **(a) Glow at v14's scale.** In the compositor, scale the image down to 320×180, apply the same Fog Glow (size 7),
  scale it back up and add it to the full 1080p picture. That should give v14's halo with 1080p detail.
  - Prove it on frames 31, 212, 356 and 400 on the Mac first (free).
  - Then re-render on Higgsfield: about 20 credits, about 20 minutes.
- **(b) Size 9.** Simpler, but it does not match (f31: 4.1 off v14).
- **(c) Keep as delivered.** Crisper and tighter, which is a different look from v14 in the opening and the resolve.

## Not verified
- Whether the 1080p reads better or worse at normal speed: your eyes decide.
- The sound itself, as in `../../blocking/v14/sound/SOUND_REPORT.md` (trumpet, drum character, bar edits).
- Blender 5.3 was not used, so how it would render v14 is unknown.
