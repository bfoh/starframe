# Private study media (not for redistribution)

Reference media obtained by the Director (the rights holder's own download option where offered; otherwise a screen
recording of the official player that the Director made and supplied for private study), kept here only so STARFRAME
tools (REA-Video, the study scripts) can measure them.

- Never copy these files into a deliverable, a client folder, a skill, a demo, an artifact or anything published.
- Never use them as image/video-model inputs, textures, plates or reference uploads.
- Each file is listed below with its source page, Vimeo id, who downloaded it, when, and its sha256.

| File | Source page | Vimeo id | Obtained by | Date | sha256 |
|---|---|---|---|---|---|
| WB_screenrec_2026-11-22_0954.mov | Devastudios / Vimeo player, 2023 WB ident (player timer reads 00:14; consistent with Vimeo 896663143) | 896663143 (inferred from content and timer) | the Director: macOS screen recording "Screen Recording 2026-11-22 at 09.54.49.mov" (download not offered) | 22 Nov 2026 09:54 | ca605e12dee9bbc8aff712290afe5eb4500f18bf84239cf3631294442ff539a8 |
| NF_whatsapp_2026-12-01_1844.mp4 | YouTube upload titled "Netflix ID 2026" (channel watermark "SLN!"), played full-screen on a phone | none | the Director: phone screen recording sent as "WhatsApp Video 2026-12-01 at 6.44.15 PM.mp4" | 1 Dec 2026 18:44 | a421eb40f6c300f02c6d2af5ed5c676c481eacaaa3ff39796ef092bc30557cc3 |

Recording facts (MEASURED with the PyAV ffprobe shim): H.264, 2850x1176, 1237 frames, 21.117 s, avg 74220/1271 = 58.39 fps (nominal 60), NO audio stream. The player's controls and mouse pointer are visible in some frames.

NF_whatsapp_2026-12-01_1844.mp4 (MEASURED with ffmpeg 7.1): H.264, 384x832 portrait, 990 frames, 21.66 s, variable frame rate (avg 45.67 fps), 489 unique frames in the ident window (about 30/s), AAC audio. The phone is turned: the ident plays sideways from 3.04 s to 19.0 s and is measured after a 90-degree turn (picture 683x384 at x 78-760). Whether this upload is Netflix's own file or a re-edit is NOT established.
