# Media inspection

Subject: `MICAF_ident01_v14_1080p_soundA.mp4`  
Created: 2026-12-03T23:54:59  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 468 | == 468 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 1920x1080 | == 1920x1080 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 0 item(s) | empty None | PASS | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 3 item(s): [{'start': 15.875, 'end': 16.958333}, {'start': 16.958333, 'end': 17.5}, {'start': 17.5, 'end': 18.291667}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |
| AUDIO-PRESENT | True | == True | PASS | the cut must carry its sound |
| AUDIO-LOUDNESS | -23 | in [-23.5, -22.5] | PASS | EBU R128 integrated loudness target -23.0 LUFS |
| AUDIO-TRUEPEAK | -6.2 | <= -1.0 | PASS | true-peak ceiling (dBTP) |
| AUDIO-SILENCE | 1 item(s): [{'start': 0.0, 'end': 0.504375}] | empty None | WARN | unplanned silence |

## Notes

- probe: {"path": "MICAF_ident01_v14_1080p_soundA.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 19.5, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 1920, "height": 1080, "fps": 24.0, "has_audio": true, "audio_codec": "aac", "sample_rate": 48000, "channels": "stereo", "decoded_frames": 468}
- loudness: {"integrated_lufs": -23.0, "lra_lu": 6.4, "true_peak_dbfs": -6.2}
