# MICAF ident 01, blocking v13: V40 the mirror, V41 light in the strands (3 Dec 2026)

## The Director's words (verbatim; `notes/DIRECTOR_NOTES.md`, "v13 brief")
- Asked "D-50: rebuild the unfold as the mirror of the fold (about +1.25 s)?", the Director chose: "Build the mirror".
- Then, while v13 was being set up: "the animations of the color strands look flat and lame. make it exciting and more
  cinematic. add this what you are currently doing".

Both are go-aheads to revise, not approvals. Sound, the motion stage and a final render still wait for the Director's
own words.

## V40 the mirror
v12 unfolded the fan while the wall rolled back. V left down and to the left, and the left side's lines swung about 70°
while the right side's turned about 6° (critic 12's first problem; MEASURED, `v12/diag/check_critic12.txt`).

v13 makes the way back the way in, reversed:

| | way in | way back |
|---|---|---|
| the roll | out f150–188 (38 f) | back f248–286 (38 f, the same curve) |
| upright, parallel | f188–190 | f246–248 |
| the fan | folds f190–218 (28 f, minimum jerk of 1/distance) | unfolds f218–246 (the same curve reversed) |
| V | rises straight up into the frame | goes straight down out of the frame |

- `micaf_plan.py` v13 block: COMB_ROLL (150, 188, 248, 286), TUNNEL_Q (190, 218, 246, 1.12).
- Every key after f218 (v12 numbering) moves B_SHIFT3 = 32 frames later, shot B included. The cut is f306 | f307 and
  the film is 468 frames, 19.5 s. The box said "about +1.25 s": 32 frames is 1.33 s, because the 2-frame upright beat
  after the unfold mirrors the one before the fold.
- The colour switches back from "by strand" (the fan) to "by x" (the turning wall) over f246–252, mirroring f184–190.
  Upright the two agree.
- Camera A keeps v12's path to f218. From there a quintic ease over 24 frames takes it from v12's 1.23 mm a frame into
  a slower creep that reaches the same distance at the new cut, so the line across the cut still meets shot B's first
  line.
- Not chosen and still open (D-50): a longer hold at the fan, a longer upright beat.

## V41 light in the strands ("flat and lame ... exciting and more cinematic")
**Reading (an interpretation, for the Director to judge).** The strands' geometry, spacing, colours and the roll stay
as answered: D-39 the roll, D-41 the gradient, D-46 the stops, D-47 the roll as built.

What made them flat, MEASURED on v12 render 2:
- every strand was lit almost evenly along its length (max / min luma 1.26 along the upright strands at f188);
- the only motion of light was a gentle cosine dimming to 65 %, moving at one constant speed (0.030 m a frame);
- a camera move cannot add depth to a flat wall. Pushing in on a fan of rays through one point leaves the rays where
  they are (a pencil of lines is unchanged by scaling about any point; INFERRED from the geometry).

So v13 puts the life in the light:
- **Packets (comets).** Each strand carries packets of light: a bright head with a tail that fades behind it
  (exp(−3·(1 − phase)) over a wavelength of 0.5 m, about 84 px), each strand at its own random phase.
  - Between packets a strand sits at 15–20 % of its brand level in light energy. On screen that is about half its
    peak luma (MEASURED 50–56 against 105–112, `diag/check_critic13.txt` §2), because the display curve lifts dim
    light. A head reaches the brand level and never passes it (lesson: over-exposed strands clip red to R 255 and turn
    orange).
  - Shader: `blocking_a.comb_material`, `packet_k`.
- **Energy.** The packets speed up and the strands between them dim as the wall turns upright and folds. They calm down
  as it unfolds and turns back:

  | | f140 | 152 | 188 | 200 | 204 | 218 | 246 | 262 | 280 | 286 | 290 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | depth of the dim (pa) | 0 | 0.50 | 0.80 | | 0.85 | | 0.85 | 0.80 | 0.60 | | 0 |
  | speed, m a frame | 0.030 | | 0.050 | 0.100 | | 0.080 | 0.045 | | | 0.035 | |

  - In the fan, the packets run outward from V along each ray.
  - They fade out f280–290, before the gather, so the gather and the gold line are as before.
- **The burst.** As the fan arrives, light floods out of V. A front of full brand level races to the frame's edges, and
  behind it a wake fades toward V.
  - Front: radius 320·(1 − (1 − u)³) px over f209–229, a Gaussian edge of 16 px.
  - Wake: 70 px. Strength 1 at f210, 0.85 at f216, 0 at f229 (TUNNEL_RING).
  - It is the act's one light event, at its climax.
- **The gold strand is never dimmed.** It stays the brightest line through the act (D-40, the thread to the cut).

### Proofs (`diag/`)
| Proof | What | MEASURED / OBSERVED |
|---|---|---|
| p1 | first build, pa 0.30–0.55, k 3.5, a bare ring | mirror correct (V straight down, parallel by f238–246); packets barely read: along-strand max/min 1.28 at f188 |
| p2 | pa 0.40–0.70, k 5 | 1.47: still faint (the display lifts the dimmed parts) |
| p3 | pa 0.50–0.85, k 3 | 1.96 at f188, 2.50 at f252; frame mean 24.9 → 18.2; the ring alone +1–2 luma at f214 |
| p4 | the ring with a wake | f210 a flood about 70 px round V, f212 the whole fan lit, f216 settled into comets (`diag/p4_sheet.png`) |

### Not changed
- f1–135: v12 render 2's frames (no pulse before f140; the camera is the same).
- The M's transformation, the roll's motion, the gather, the cut, the join and shot B: shot B is v12's 32 frames later.
