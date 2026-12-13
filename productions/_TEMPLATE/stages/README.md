# Stages

Each stage folder holds that stage's renders (frames are deleted after encoding), QC reports
(`qc_*.json/.md`), render logs, and the review pack. A stage starts only when
`python3 .claude/skills/film-quality-production/scripts/gate.py can-start . STAGE` exits 0.

The first two stages have their own folders: `../storyboard/` and `../scene/`.

| Stage | Preset | What it answers |
|---|---|---|
| storyboard | stills up to 960 px wide, 48 spp, rough scene | which direction, and is every beat clear? |
| scene | the same, from the built assets and sets | does the real scene hold the board? |
| blocking | 320x180, 4 spp, clay | staging, timing, camera path |
| motion | 480x270, 12 spp, motion blur | weight, contact, how the move reads at speed |
| lookdev | stills up to 960x540, 96 spp | materials, light, atmosphere |
| final | 1920x1080, 256 spp | only after the Director's recorded approval |
