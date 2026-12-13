# MASTER IDENT REFERENCES: the STARFRAME reference academy

The Director's mandate (22 Nov 2026): "First, study outstanding professional work. Second, identify the precise
filmmaking principles that make it exceptional. Third, reproduce those principles through original, technically
controlled demonstrations. Fourth, obtain Director approval of the actual visual results. Only then apply those
proven techniques to our own movie-channel and production-company idents."

"The objective is not to imitate Warner Bros. It is to acquire the filmmaking craftsmanship necessary to create
something equally impressive and unmistakably our own."

## Rules for every study here
1. **Labels on every finding.**
   - MEASURED: a number taken from the frames by a tool, with the tool named.
   - OBSERVED: visible in the frames or stills, without interpretation.
   - INFERRED: a reading or reconstruction, not verified.
   - DOCUMENTED: stated by the makers or the rights holder, quoted, with the URL.
   No invented focal lengths, node settings, camera coordinates or geometry specifications.
2. **No claim of video analysis without the video.** If only pages or stills were available, the study says so.
3. **Reference media stay private.**
   - Films come only from the Director: through the rights holder's own download option, or, where none is offered,
     as a screen recording the Director makes of the official player for private study (WB_01, 22 Nov 2026). Each
     file's origin and hash are recorded in `_private_study_media/README.md`.
   - They are kept in `_private_study_media/` and used only for measurement.
   - They are never copied into deliverables, demos, skills, artifacts or model inputs.
   - Never bypass a download protection or bot check.
4. **Principles, not brand elements.** Each study separates transferable filmmaking principles from the reference
   studio's protected, distinctive elements (its emblem, characteristic shot sequence, music, locations, symbols). The
   distinctive elements are listed in each study under "Do not reproduce".
5. **No automatic house style.** The library serves every future STARFRAME client, but no client's ident should
   automatically reproduce the visual style of a reference studio. A technique is taken because it serves the client's
   own brief.
6. **Demonstrations are original.** Masterclass exercises use generic geometry and are judged on their actual visual
   results by the Director. They are never judged successful because a script ran.

## Layout of each study
| Folder | Contents |
|---|---|
| `1_source_metadata/` | URLs, fetch dates, page hashes, platform metadata, credits, rights notes; documented text quoted verbatim |
| `2_authorized_reference_materials/` | what reference media are held, where, under which authorisation (the media themselves live in `_private_study_media/`) |
| `3_rea_video_output/` | REA-Video decompositions and STARFRAME measurements of the authorised media |
| `4_verified_filmmaking_principles/` | the analysis and the technique cards: each principle with its evidence and label |
| `5_implementation_recipes/` | how to build an original equivalent in Blender (and EffectCraft where 2D compositing fits) |
| `6_original_demonstrations/` | the masterclass exercises: plan, editable .blend, normal-speed proof, camera-path evidence, lighting analysis, critique, limitations |

## Studies
| ID | Reference | Status |
|---|---|---|
| WB_01 | Warner Bros. studio logo (Devastudios, 2020 and 2023 versions) | 2023 film analysed from the Director's screen recording (no audio); 2020 film from pages and stills only; analysis + 12 technique cards written; masterclasses A/B/C built at motion-proof stage, **awaiting the Director's review: nothing approved** |
| (later) | Universal Pictures; Columbia Pictures | research plans only after WB_01's masterclasses are reviewed (Director, 22 Nov 2026) |

## Tools
- **REA-Video 0.1.0**, plugin `rea-video@rea-video` (https://github.com/JuneYaooo/rea-video, Apache-2.0).
  - Installed 22 Nov 2026 in its own Python 3.10.22 venv (`~/.local/share/rea-video/venv`).
  - Run it through `~/.local/bin/rea-video`.
  - `ffprobe` is a PyAV-based shim in that venv, covering exactly REA-Video's three calls. Self-test MEASURED: 96 packets
    = 96 decoded frames, 4.000 s, 24/1 fps on a synthetic clip; a synthetic cut at 3.00 s was found at 3.00 s.
  - Run without a cloud VLM: no frames are sent to any external service. Claude does the visual review with
    `rea-video review` / `apply-review`.
- **cinematic-ident study scripts** (`~/.claude/skills/cinematic-ident/scripts/study/`): camtrack, rect_track,
  mask_track and window_stats, for measurements REA-Video does not make.
