# Media inspection

Subject: `blocking_B_v02.mp4`  
Created: 2026-12-04T03:20:32  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 360 | == 360 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 432x180 | == 432x180 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 2 item(s): [{'start': 7.125, 'end': 7.666667, 'dur': 0.541667}, {'start': 14.583333, 'end': 14.958333, 'dur': 0.375}] | empty None | FAIL | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 2 item(s): [{'start': 0.791667, 'end': 1.708333}, {'start': 11.166667, 'end': 14.125}] | empty None | FAIL | frozen picture outside planned holds = repeated / missing frames |

## Notes

- probe: {"path": "blocking_B_v02.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 15.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 432, "height": 180, "fps": 24.0, "has_audio": false, "decoded_frames": 360}
