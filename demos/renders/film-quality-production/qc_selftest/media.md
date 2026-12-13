# Media inspection

Subject: `/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/film-quality-production/qc_selftest/defects.mp4`  
Created: 2026-11-20T17:11:03  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 144 | == 144 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 640x360 | == 640x360 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 1 item(s): [{'start': 2.0, 'end': 2.125, 'dur': 0.125}] | empty None | FAIL | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 1 item(s): [{'start': 4.458333, 'end': 5.416667}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |
| AUDIO-TRUEPEAK | -14.6 | <= -1.0 | PASS | true-peak ceiling (dBTP) |
| AUDIO-SILENCE | 1 item(s): [{'start': 1.002667, 'end': 1.813333}] | empty None | WARN | unplanned silence |

## Notes

- probe: {"path": "/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/film-quality-production/qc_selftest/defects.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 6.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 640, "height": 360, "fps": 24.0, "has_audio": true, "audio_codec": "aac", "sample_rate": 48000, "channels": "mono", "decoded_frames": 144}
- loudness: {"integrated_lufs": -22.1, "lra_lu": 1.4, "true_peak_dbfs": -14.6}
