# Media inspection

Subject: `blocking_v03.mp4`  
Created: 2026-11-30T22:06:05  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 360 | == 360 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 320x180 | == 320x180 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 2 item(s): [{'start': 0.0, 'end': 0.666667, 'dur': 0.666667}, {'start': 14.5, 'end': 14.625, 'dur': 0.125}] | empty None | FAIL | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 4 item(s): [{'start': 0.0, 'end': 0.583333}, {'start': 10.208333, 'end': 10.75}, {'start': 11.5, 'end': 12.208333}, {'start': 12.208333, 'end': 14.25}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |

## Notes

- probe: {"path": "blocking_v03.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 15.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 320, "height": 180, "fps": 24.0, "has_audio": false, "decoded_frames": 360}
