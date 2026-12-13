# Media inspection

Subject: `sound/blocking_v14_sound_B.mp4`  
Created: 2026-12-03T22:48:13  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 468 | == 468 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 320x180 | == 320x180 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 3 item(s): [{'start': 12.416667, 'end': 12.625, 'dur': 0.208333}, {'start': 12.875, 'end': 13.083333, 'dur': 0.208333}, {'start': 18.541667, 'end': 19.458333, 'dur': 0.916667}] | empty None | FAIL | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 1 item(s): [{'start': 15.875, 'end': 16.416667}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |
| AUDIO-PRESENT | True | == True | PASS | the cut must carry its sound |
| AUDIO-LOUDNESS | -23 | in [-23.5, -22.5] | PASS | EBU R128 integrated loudness target -23.0 LUFS |
| AUDIO-TRUEPEAK | -2.5 | <= -1.0 | PASS | true-peak ceiling (dBTP) |
| AUDIO-SILENCE | 2 item(s): [{'start': 0.0, 'end': 0.504687}, {'start': 18.117979, 'end': 18.973479}] | empty None | WARN | unplanned silence |

## Notes

- probe: {"path": "sound/blocking_v14_sound_B.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 19.5, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 320, "height": 180, "fps": 24.0, "has_audio": true, "audio_codec": "aac", "sample_rate": 48000, "channels": "stereo", "decoded_frames": 468}
- loudness: {"integrated_lufs": -23.0, "lra_lu": 12.0, "true_peak_dbfs": -2.5}
