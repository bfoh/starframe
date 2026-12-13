# Media inspection

Subject: `sandbox/effectcraft/recipes/R04_brand_lockup/preview.mp4`  
Created: 2026-11-21T21:58:57  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| MEDIA-DECODE | 0 item(s) | empty None | PASS | the file must decode cleanly end to end |
| MEDIA-FRAMES | 72 | == 72 | PASS | every planned frame is in the file |
| MEDIA-FPS | 24 | == 24.0 | PASS | timing authority frame rate |
| MEDIA-SIZE | 960x540 | == 960x540 | PASS | delivery size |
| MEDIA-EVEN | True | == True | PASS | H.264 4:2:0 needs even dimensions |
| MEDIA-PIXFMT | yuv420p | == yuv420p | PASS | plays everywhere, matches review players |
| MEDIA-BLACK | 0 item(s) | empty None | PASS | black outside the planned fades = missing or failed frames |
| MEDIA-FREEZE | 0 item(s) | empty None | PASS | frozen picture outside planned holds = repeated / missing frames |

## Notes

- probe: {"path": "sandbox/effectcraft/recipes/R04_brand_lockup/preview.mp4", "via": "ffmpeg -i (ffprobe missing)", "duration_s": 3.0, "video_codec": "h264", "pix_fmt": "yuv420p", "width": 960, "height": 540, "fps": 24.0, "has_audio": false, "decoded_frames": 72}
