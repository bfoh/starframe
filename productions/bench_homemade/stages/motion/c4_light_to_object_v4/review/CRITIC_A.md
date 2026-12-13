# CRITIC A: C4 light-to-object v4 (HOME MADE reel, studio lights the gold as it forms, beam unchanged, motion 480x270)

Saved by the orchestrating session from the zero-context critic's hand-back. The critic read the brief,
strips (every frame), onion, motion and contact sheets, and about 50 frames at 480x270. It could not play
the video. Critic notes are evidence, not approval.

## Most important single problem (critic's words)
"After the beam fades out in place by about f108, while the reel is only half gold, the light only falls:
the studio never comes up, and the finished reel holds f150–f208 dimmer than it was mid-shot with its
lower third sunk into black."

## Issues (summary, critic's severity)
1. Weakens/possibly blocks: f31–33, a 2-frame negative-to-positive flip of the reel (also seen in v3).
2. Weakens: the beam fades in place by about f108 while about 45 % of the reel is still white.
3. Blocks against the intent: "the studio comes up" is not shown; mean luma falls f95–150, then stays flat.
4. Blocks (critic): the lower third sinks into black at the lock-up; linked to the SIL-BOUNDARY-P95 FAIL.
5. Weakens: about 2 s of flat cream-white reel (f33–84) with a plateau f50–82.
6. Weakens: a soft colour wipe rather than a forming edge; slow tail; the play triangle lags (f108–117).
7. Weakens: the beam has no origin and its tip rests past the reel.
8. Polish: unexplained frame-change spikes about f104 and f113.

## Orchestrator's measurements against these notes (MEASURED, not critic)
- #4: f208 reel mask by thirds: mean luma top 0.584, middle 0.550, bottom 0.437. 0 % of bottom-third
  reel pixels are below 0.08. So it is a 25 % top-to-bottom falloff, the same as v2 (0.445), not black.
  SIL-BOUNDARY-P95 compares the alpha coverage of a transparent-film clay render
  (lighting_rigs.render_mask), so lighting cannot cause it. It is geometry, unchanged since v2.
- #3: by design v4 lights the gold as it forms (studio = 0.15 + 0.85 × solid share), so no separate rise
  follows. This conflicts with the intent sentence "then the studio comes up". Which beat is wanted is the
  Director's decision. The reel's mean luma at the lock-up is 0.525 (white light-form peak 0.82): gold is
  darker than the white emission.
- v3 → v4: reel mean luma minimum after f100 0.320 → 0.524; halo peak after f100 0.068 → 0.062.
