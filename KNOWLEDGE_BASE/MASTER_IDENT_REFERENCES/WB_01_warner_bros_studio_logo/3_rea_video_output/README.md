# WB_01: REA-Video output and STARFRAME measurements (private study)

| Path | What | How it was made |
|---|---|---|
| `recon24/recon.mp4` | the 2023 ident rebuilt at its source rate: 338 frames, 24 fps, 14.083 s, 1600x602 | `../../tools/recon_source_frames.py` on the Director's 58.4 fps screen recording: 229 picture changes fitted to a 24 fps grid (88 % within 17.5 ms, median residual 8.3 ms); 17 frames repeat their predecessor (missed captures), so every time is ±1 frame |
| `recon24/recon.json`, `changes.csv`, `sheet_every6.png` | fit report, per-change residuals, timecoded contact sheet (every 6th frame) | same |
| `rv_wb2023/` | REA-Video 0.1.0 pack (VIDEO.md, video/, report.html/md, breakdown.json, shots/, packaging/) | `rea-video survey` + `decompose` (no VLM: no frames left this Mac), then `review` + `apply-review` with Claude's frame-by-frame review |
| `measure/measure.csv`, `curves.png` | per frame: luma, warm ratio R/B, saturation, frame difference, gold-pixel bounding box (from 6.25 s), tagline-box luma | `../../tools/measure_clip.py --mark-from 150 --tagline-box 600,545,1000,582` |
| `measure/tagline_contrast.json`, `tagline_check.png` | tagline glyph contrast per frame (glyph mask from the last frame) | inline numpy script, 22 Nov 2026 (recorded in the session) |
| `measure/recon_stats.csv` | per-frame stats for camtrack | cinematic-ident `framestats.py` |

REA-Video verdicts (after merging the review): shots 1 and 3 = 3D render (agree); shot 2 (3.71–4.54 s) = "AI video
74 %". **Disagreement recorded**: the duplicate-frame evidence comes from the screen capture, the passage is continuous
frame by frame, and the makers document it as a CG reflection. See `../4_verified_filmmaking_principles/ANALYSIS.md`.

Limitations: no audio in the recording; the measurement crop excludes about the bottom 9 % of the picture; the
recording is a display capture of a streamed file, so colour and fine detail are not master quality.
