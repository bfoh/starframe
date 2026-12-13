# Media inspection

Subject: `blocking_v12.mp4`  
Created: 2026-12-03T20:07:49  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 436 | == 436 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 320x180 | == 320x180 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 4 item(s): [{'start': 0.0, 'end': 0.666667, 'dur': 0.666667}, {'start': 11.083333, 'end': 11.291667, 'dur': 0.208333}, {'start': 11.541667, 'end': 11.75, 'dur': 0.208333}, {'start': 17.208333, 'end': 18.125, 'dur': 0.916667}] | empty None | FAIL | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 3 item(s): [{'start': 0.0, 'end': 0.583333}, {'start': 14.541667, 'end': 15.083333}, {'start': 16.375, 'end': 16.958333}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |

## Notes

- probe: {"path": "blocking_v12.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 18.17, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 320, "height": 180, "fps": 24.0, "has_audio": false, "decoded_frames": 436}
