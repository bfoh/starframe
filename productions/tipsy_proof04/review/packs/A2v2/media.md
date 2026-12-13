# Media inspection

Subject: `review/previews/P04_A2v2_clay_640x360.mp4`  
Created: 2026-11-22T07:33:50  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 168 | == 168 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 640x360 | == 640x360 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 0 item(s) | empty None | PASS | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 0 item(s) | empty None | PASS | frozen picture outside planned holds = repeated / missing frames |

## Notes

- probe: {"path": "review/previews/P04_A2v2_clay_640x360.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 7.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 640, "height": 360, "fps": 24.0, "has_audio": false, "decoded_frames": 168}
