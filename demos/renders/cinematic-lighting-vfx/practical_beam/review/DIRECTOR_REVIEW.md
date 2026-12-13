# Director review: practical beam v1 (blocking, generic mark)

Watch `review.mp4` at normal speed, full screen, at least twice, before
looking at anything else. 

| Question | Your answer |
|---|---|
| Does the movement do what you intended? Where does it not? | |
| Does anything look like flat motion graphics rather than objects in a world? | |
| Do camera and transitions feel continuous? | |
| Do materials, light and contacts (water, air, surfaces) convince? | |
| Anything to change before the next stage? | |

## Decision (your words are recorded verbatim)
- [ ] Approved for the next stage: ______________________
- [ ] Revise (notes above)
- [ ] Reject this direction

Approval is recorded only from your own words:
`python3 .claude/skills/film-quality-production/scripts/gate.py approve PRODUCTION STAGE --quote "<your exact words>"`
Automated QC results and critic notes are evidence for you, never a substitute
for this decision.

## Evidence in this pack
- review.mp4 (normal speed, 24 fps), strips/ (every frame), onion.png, motion.png, contact.png
- Lighting QC (measured): FAIL; fails ['LIGHT-HIGHLIGHTS', 'GLOW-HALO'] (`/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/practical_beam/qc_light.json`)
- Lighting QC (measured): PASS (`/Users/ebenezerbarning/Desktop/STARFRAME/demos/renders/cinematic-lighting-vfx/practical_beam_still/qc_light.json`)
