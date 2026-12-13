# Media inspection

Subject: `productions/tipsy_proof02/review/v6c_clay_sound/review_with_sound_timing.mp4`  
Created: 2026-11-22T03:04:51  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 0 item(s) | empty None | PASS | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 0 item(s) | empty None | PASS | frozen picture outside planned holds = repeated / missing frames |
| AUDIO-PRESENT | True | == True | PASS | the cut must carry its sound |
| AUDIO-LOUDNESS | -23 | in [-23.5, -22.5] | PASS | EBU R128 integrated loudness target -23.0 LUFS |
| AUDIO-TRUEPEAK | -10.5 | <= -1.0 | PASS | true-peak ceiling (dBTP) |
| AUDIO-SILENCE | 0 item(s) | empty None | PASS | unplanned silence |

## Notes

- probe: {"path": "productions/tipsy_proof02/review/v6c_clay_sound/review_with_sound_timing.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 7.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 960, "height": 604, "fps": 24.0, "has_audio": true, "audio_codec": "aac", "sample_rate": 48000, "channels": "stereo", "decoded_frames": 168}
- loudness: {"integrated_lufs": -23.0, "lra_lu": 9.9, "true_peak_dbfs": -10.5}
