# DIRECTOR NOTES: MICAF STUDIOS ident 01

The Director's words, verbatim, with date and channel. These are decisions on questions, not stage approvals: no
`gate.py approve` has been recorded.

## 30 Nov 2026, Claude Code session
The question in the next-step box was "Which direction should go to blocking?". The two buttons were "A: Light in the
cut" and "C: Bridge slides home".

> "A: Light in the cut"

Recorded as:
- **D-3 = A, "Light in the cut".**
- A goes to identity and blocking.
- B and C stay on file as storyboards only.

Still open: every other D-question in PLAN.md §8.
- Blocking uses the plan's proposals for them, labelled as proposals:
  - 15.0 s theatrical;
  - 16:9 frames composed for a centred 2.39:1 extraction;
  - Bridge wipe at the join (D-17);
  - the M split into three pieces for the join and the assembly (D-9).
- No paid generation is authorised.

## 3 Dec 2026, Claude Code session (after v10 render 5)
The next-step box asked "How do you want to proceed on v10 after watching review.mp4?". The Director chose:

> "Answer D-39 to D-45"

They then answered two sets of questions. Buttons chosen are quoted as labelled; the Director's own typed answer is
quoted verbatim.

**D-39, diagonal or vertical.** The Director typed:

> "from diagonal, transition to vertical, roll back to diagonal before continuing to the golden strand and the rest follow"

The follow-up question was "Where should the time for the two rolls come from?". The Director chose:

> "Add about 2 s (Recommended)"

That option read: "Shot A grows by about 48 frames: about 1 s to roll to vertical, a short slow hold, and about 1 s
back. Shot B is unchanged but starts later, so the film becomes about 17 s."

**The other decisions:**
- **D-40.** "Keep the gold thread (Recommended)": the gold strand runs from f104 through the cut into shot B.
- **D-41.** "Spread the gradient (Recommended)": widen the vermilion so the wall's hue changes evenly from the left edge
  to the right.
- **D-42.** "Keep for blocking (Recommended)": the denoiser switch at f104 stays.
- **D-43.** "Keep (Recommended)": the striped M's dimming stays.
- **D-44.** "Keep the drift (Recommended)": the gold strand's 13.8 px drift stays.
- **D-45.** "Keep the round iris (Recommended)": f1–103 stay as v09's.

**What these answers are and are not.**
- They are decisions on questions. They are not stage approvals, and no `gate.py approve` was recorded.
- The theatrical length proposed under D-4 (15.0 s) becomes about 17 s by this choice. The sting and bumper are untouched.
- Sound, the motion stage and a final render still wait for the Director's own words.

## 3 Dec 2026, Claude Code session (after v11 render 2)
The next-step box asked "How do you want to proceed after watching v11's review_x3_view.mp4?". The Director chose:

> "Answer D-46, D-47"

They then answered two questions. The buttons they chose are quoted as labelled.

- **D-46, where the colours sit across the wall.** "B, as delivered (Recommended)". The option read: "Render 2: spaced
  by perceived hue (OKLCH). Measured: hue rises about 2.6° in every tenth of the frame, right half included. The 'flat
  orange' a critic saw is probably strand-to-strand flicker at 320 px, which C would not change either. No new render."
- **D-47, the roll's timing.** "Keep as built (Recommended)". The option read: "Leave the roll as delivered. Film stays
  17.0 s. It passes through vertical without a dead stop, which matches the 'never half-still' rule from the ident
  study."

**What these answers are and are not.**
- They are decisions on questions. They are not stage approvals, and no `gate.py approve` was recorded.
- Nothing is rebuilt: v11 render 2 stays the current blocking. Option C's stills stay in `stages/blocking/v11/diag/c_deltaE`
  for reference only.
- Still open: D-17 (the f247→f248 join), the beam build, D-25 (the exit), D-16 (extended), and the earlier open items.
- Sound, the motion stage and a final render still wait for the Director's own words.

## 3 Dec 2026, Claude Code session (v12 brief)
The next-step box asked "What should come next on MICAF v11?". The Director chose:

> "Fix the f248 join"

While that was being measured, the Director wrote, with an image attached (saved as
`notes/refs/2026-12-03_director_ref_tunnel.webp`):

> "after the burst forth of the light bars, it turns vertical and goes diagonal again. i would like you to add some more animations to the light bars similar to what we had before , so let me from diagonal to vertical to the attached image back to diagonal then continue"

and then:

> "make sure the diagonal to vertical light bars are not abandoned"

**What the image is (MEASURED).** It matches blocking v09's frame f159 (normalised cross-correlation 0.947 at one row's
offset; v07 and v08 f159 read 0.942): the strand tunnel mid-turn, strands converging on a vanishing point at the lower
right, red to the left and top, orange to the lower right, the gold strand running to the lower left. It is our own
earlier render, not reference media.

**How it is read for v12 (V38).**
- The roll from the diagonal to vertical stays as built (v11, f150–188).
- At vertical, the wall folds into a tunnel like v09 f159.
- It then unfolds back to the diagonal, and the film continues as before: the gather, the cut and shot B.
- The join fix (D-17) goes into the same version.
- These are directions, not stage approvals. Sound, the motion stage and a final render still wait for the Director's
  own words.

## 3 Dec 2026, Claude Code session (v13 brief: D-50)
After v12 render 2 was delivered, the next-step box asked "D-50: rebuild the unfold as the mirror of the fold (about
+1.25 s)?". The Director chose:

> "Build the mirror"

**How it is read for v13 (V40).**
- The way back repeats the way in, reversed: the fan unfolds while the wall is still upright (V goes straight down, as
  it came up), the wall holds upright for the same short beat as before the fold, and then it rolls back to the
  diagonal on the same 38-frame leg as the roll out. In v12 the unfold and the roll back overlapped.
- Everything before the fan's peak (f1–218) stays as v12 render 2; everything after the roll back moves later.
- The other D-50 options (a longer hold at the fan, a longer upright beat) were not chosen and stay open. D-48, D-49,
  D-4 (length) and D-16 stay open.
- This is a go-ahead to revise, not a stage approval. Sound, the motion stage and a final render still wait for the
  Director's own words.

While v13 was being set up, the Director wrote:

> "the animations of the color strands look flat and lame. make it exciting and more cinematic. add this what you are currently doing"

**How it is read for v13 (V41, disclosed as an interpretation in `stages/blocking/v13/V13_DESIGN.md`).** It goes into
v13 together with the mirror. The strands' geometry, spacing, colours and the roll stay as the Director answered
(D-39, D-41, D-46, D-47); what changes is the life in them. This is a go-ahead to revise, not an approval.

## 3 Dec 2026, Claude Code session (v14 brief: D-51)
After blocking v13 was delivered, the next-step box asked "After watching v13, how should the light in the strands
go?", with the options "Packets at own speeds" and "Keep as built". The Director chose:

> "Packets at own speeds"

**How it is read for v14 (V42).** The report's option: each strand's packets travel at their own speed (about ±20–30 %
about the act's speed curve), so the field of packets stops moving up the wall as one block (critic 13's first point;
`stages/blocking/v13/BLOCKING_V13_REPORT.md` §3.1). Everything else in v13 stays: the mirror, the dim depth, the burst,
the gold strand, the timing. The other D-51 options (contrast, burst along the rays, brightness) were not chosen and
stay open. A short proof comes first. This is a go-ahead to revise, not a stage approval. Sound, the motion stage and a
final render still wait for the Director's own words.

## 3 Dec 2026, Claude Code session (after v14: D-51)
After blocking v14 was delivered, the next-step box asked "Next step for the light in the strands?", with the options
"Deeper dim from f150" and "Keep v14 as built". The Director chose:

> "Keep v14 as built"

**How it is read.** D-51 (the light in the strands) is answered: v14's light stays as built. That covers packets at
their own speeds (±25 %), the dim depth as built (weaker at the start of the turn), and the burst as built. The other
D-51 options are not taken. Nothing else is decided by this answer:
- open: D-50's holds, D-48, D-49, D-4 (19.5 s), D-16, D-17 and the earlier items;
- this is not a stage approval and was not recorded with `gate.py approve`;
- sound, the motion stage and a final render still wait for the Director's own words.

## 3 Dec 2026, Claude Code session (sound brief)
After "Keep v14 as built", the Director wrote:

> "work on the sound now. use the higgsfield mcp"

**How it is read.** Sound work starts on the blocking v14 picture (468 frames, 19.5 s), which stays as built. The audio
is generated through the Higgsfield MCP and aligned to the picture's measured events. Higgsfield generation spends
credits, so it is paid generation (CLAUDE.md rule 2): the costed plan (`stages/blocking/v14/sound/SOUND_PLAN.md`) goes
to the Director first, and nothing is generated before their explicit yes, recorded with `tools/authorize_paid.py`.
D-11 (the sound route, the sonic logo, the loudness spec) is answered only in part: the route is Higgsfield. The
sonic logo and the loudness spec stay open (default EBU R128 −23 LUFS, true peak ≤ −1 dBTP). This is not a stage
approval; the motion stage and a final render still wait for the Director's own words.

## 3 Dec 2026, Claude Code session (sound: verdict on the first music)
After the seven authorised Higgsfield jobs had been generated (music M1 + effects S1–S6) and while they were being
measured, before any mix was shown, the Director wrote:

> "none of the music is approved. i need a sound full of African deep drum and trumpet"

**How it is read.** M1 (`stages/blocking/v14/sound/raw/M1_music.mp3`) is not approved and is not used. The score is
redone with deep African drums and trumpet at its heart. A new music generation is new paid generation: it is quoted
and goes to the Director for an explicit yes before anything is generated (the 3 Dec authorisation covered only the
seven quoted jobs, with no retakes). The effects S1–S6 are not music; whether they stay under the new score is asked.
Nothing here is a stage approval.

## 3 Dec 2026, Claude Code session (sound round 2: authorisation)
Asked to spend on the drum-and-trumpet score, the Director chose:

> "Two takes, 7.48 credits (Recommended)"

Asked whether the six light effects stay under the new score, the Director chose:

> "Keep them, quietly (Recommended)"

Recorded with `tools/authorize_paid.py` (M2 two takes + D1 drum hit, 7.48 credits, no retakes). Not a stage approval.

## 3 Dec 2026, Claude Code session (sound: keep for reuse)
After the two drum-and-trumpet takes were delivered, the Director wrote:

> "i want you to keep the sound track. we may reuse it in the future"

and, while it was being archived:

> "name them as micaf_sound"

**How it is read.** Both takes are kept in `library/sound/micaf_sound/` (with README and sha256 manifest):
- the mixes, the stems (music, drum hits, light effects) and every generated source;
- M1 is kept only as a paid source and stays not approved.

This keeps the sound; it does not choose a take (D-S1 stays open) and is not an approval of the sound for this or any
film. The production copies in `stages/blocking/v14/sound/` stay as the evidence.

## 3 Dec 2026, Claude Code session (1080p render request)
The Director wrote:

> "when you are done, render the second ident  in 1080 p in the cloud"

Asked which ident, the Director answered:

> "v14_sound_A_x3.mp4 this"

**How it is read.**
- The ident to render is MICAF blocking v14 with sound take A (`stages/blocking/v14/sound/review/v14_sound_A_x3.mp4`).
- D-S1 is read as take A for this render.

**Not done, and why.** Two things block it.
- **The gates.** 1080p (≥ 1920 px wide / ≥ 1080 px high) needs the `final` approval in `gates.json`. `gate.py`
  refuses `final` until look-dev is approved, which needs motion, which needs blocking. None is recorded:
  - blocking v14 was never approved;
  - motion and look-dev have not been made.
- **The cloud.** No route is open without the Director's action:
  - the repository has no commits and no GitHub remote, so a Claude cloud session cannot start from it;
  - Higgsfield GPU rental starts at 71 credits an hour (L40S) against a balance of 4.92.

The Director's request is not entered as a stage approval. Approval is recorded only when their own words approve the
stages, or say to skip them knowingly.

## 3 Dec 2026, Claude Code session (skip to final)
Asked "Record your words as approval to go straight to a final 1080p of v14?", with the options "Yes, skip to final" and
"720p preview first", the Director chose:

> "Yes, skip to final"

**Recorded** with `gate.py approve` for blocking (`--despite-qc`: v14's recorded QC fails were listed in
DIRECTOR_REVIEW.md), motion, look-dev and final, each with this quote.
- Motion and look-dev are skipped knowingly: no work exists for them.

**Read as:** a 1920×1080 render of v14 exactly as it looks now, with sound take A.
- v14's blocking settings stay: 4 samples + denoiser, and 64 samples without the denoiser in the strand act f104–306;
  no motion blur.
- Only the size changes: `SF_RES` in `scripts/blocking_a.py`.
- It runs on this Mac (Cycles CPU, `nice -n 19`). No cloud route was open: the repo has no remote, and Higgsfield GPU
  costs 71 credits an hour against 4.92.

**Test frames** (`stages/final/v14_1080/test/`), MEASURED:
- Render time: 18.6–20.0 s a frame for most frames, and 194–265 s in the strand act. About 14 h for 468 frames.
- Against v14 (linear-light downscale): mean difference 0.4–0.7 on calm frames; 1.7–3.5 in the strand act, which is
  4.6–5.5 % lower in mean luma.

## 3 Dec 2026, 23:2x: move the 1080p render to Higgsfield
> "do the rendering on higgsfield with the mcp instead of on my mac so it's faster"

**Checked (read-only, nothing rented or spent):**
- Balance: 4.92 credits.
- Cheapest GPU box: L40S at 71 credits/GPU-hour, billed by the second. Then RTX PRO 6000 at 98, H100 at 120.
- The Mac is an i7-4770HQ (4 cores). Almost all of each frame's time is Cycles sampling (17.4 of 18.6 s at f73;
  193 of 194 s at f188), so a GPU helps directly.

**Asked for:** a costed authorisation (one L40S, capped at 100 credits) and a top-up.
- GPU (OptiX) instead of the 13 Nov rule "Cycles CPU", for this box only.
- Test frames 73/188/212/380 are checked against the Mac's CPU frames before the rest is rendered.

## 3–4 Dec 2026: Higgsfield render
- The Director, after topping up: "i have added some credit on higgsfield. please check and continue rendering".
  - Balance 204.92.
  - Recorded as the authorisation for one L40S, capped at 100 credits (`authorizations/paid_generation.json`,
    20261203-233228).
- The Director, while it was set up: "install the latest blender on the rented gpu".
  - Blender 5.3.0 was installed, but it stops on the v14 scripts (`"Specular"`).
  - Rendered with 3.6.23 so v14's look holds.
- **Rendered:**
  - 468 frames on one L40S (OptiX), 594 s, **20.11 credits**.
  - GPU = CPU, VERIFIED: mean |d| ≤ 0.0004.
  - The Mac render was stopped at 72 frames.
- **Delivered:** `stages/final/v14_1080/` (MP4 + ProRes, take A), with `REPORT.md`.
- **Finding, VERIFIED:** the Fog Glow does not scale with the size, so the tear's halo and the resolve bloom are much
  smaller at 1080p.
  - Open: **D-F1**, restore v14's glow ((a) glow at v14's scale, about 20 credits), size 9, or keep.
- Nothing approved.

## 4 Dec 2026: D-F1 (the glow at 1080p)
Asked "Restore v14's wider glow in the 1080p (proof on the Mac first, then ~20 credits)?", the Director answered:

> "Keep as delivered"

- **D-F1 is closed.** The 1080p stays as delivered: glow size 7, so the halo is tighter than v14's.
- Nothing is re-rendered and no credits are spent.
- This is an answer to D-F1, not an approval of the final: no `gate.py approve`.

## 4 Dec 2026: Direction C storyboard, fuller board
- The Director pasted concept C ("The Bridge slides home") and asked: "do you remember this concept of the ident for
  micaf studios. do you have the storyboard? can you generate it in a pictorial form".
  - Shown: the 30 Nov `storyboard/STORYBOARD_C.png` (C1–C6).
- Asked "Want a fuller C storyboard (more panels, larger), built the same way from the logo?", the Director answered:

  > "Yes, fuller board"

- **Delivered:**
  - `storyboard/STORYBOARD_C_FULL_1.png`, `_2.png` and `_OVERVIEW.png`: 12 beats over 15 s, panels at 960×400;
  - Blender 3.6.23 Cycles CPU from the traced logo, so no image model and no credits;
  - details in `storyboard/STORYBOARD.md` § "C, fuller board".
- Storyboard only: Direction C is not chosen, nothing is approved, and the times are proposals.

## 4 Dec 2026: Direction C blocking motion test v01
- The Director, after the fuller C board: "make a motion test of direction C", then "show me the video when it's done".
- **Delivered:**
  - `stages/blocking/C_v01/blocking_C_v01.mp4`: 15 s, 360 f, 432×180 (2.40:1), Cycles CPU blocking, silent.
  - The report: `stages/blocking/C_v01/BLOCKING_C_V01_REPORT.md`.
  - The board's six cuts, then one arc into the frontal lock-up. The Bridge seats last at f180 (7.50 s).
- **The Bridge rises up the bisector of its seams (55.9°), not 45° as in the board stills.**
  - DERIVED: a 45° path cuts into the Red pillar once the pillars are home.
  - MEASURED: no overlap on any frame; the minimum gap is 0.004 mm at f179.
- **Fixed in the run:**
  - the back card read as a grey slab in S2;
  - the floor popped off at f240 (cause VERIFIED; lesson).
- **Lock-up identity, MEASURED:**
  - mark IoU 0.9924;
  - mark + type 0.9798, which fails 0.98 by 0.0002.
- **Media:** FAIL with the declared windows; PASS with the designed exit and hold windows.
- Open: D-C1 to D-C5 (report). Nothing approved, and no gate recorded: these QC results are kept in `C_v01/qc` and not
  entered in `gates.json`, whose stages belong to Direction A's v14.

## 4 Dec 2026: Direction B fuller board and blocking motion test v01
- The Director, quoting B ("the flat M, then a push into the band where red turns orange…"): "do same for the B
  concept". This was read as the same work as for C: a fuller 12-beat board and a 15 s blocking motion test.
- **Delivered:**
  - `storyboard/STORYBOARD_B_FULL_1.png`, `_2.png` and `_OVERVIEW.png`. The 12 panels are stills of the test's own
    timeline.
  - `stages/blocking/B_v01/blocking_B_v01.mp4`: 15 s, 360 f, 432×180 (2.40:1), Cycles CPU blocking, silent.
  - The report: `stages/blocking/B_v01/BLOCKING_B_V01_REPORT.md`.
- **Design:**
  - The flat M assembles. A frontal exponential push runs into P, where red turns orange. The face dissolves into the
    45° sheets.
  - A window of the band fills the frame for a **hidden join at f159**: the same gradient on both sides, mean
    |difference| 2.6/255 (MEASURED).
  - The pull-back runs to the frontal lock-up. The cuts stay dark. Type at 10.0–11.5 s, hold 2.7 s, exit.
- **Fixed in the run**, each cause VERIFIED with a lesson:
  - about 2 s of flat colour at the join;
  - a hard landing (CAM-STEP-JUMP f249);
  - black slivers between the last sheets (f151–154);
  - 0.9 s of dead lock-up before the type.
- **Lock-up identity, MEASURED:**
  - mark IoU 0.9925 (BOUNDARY-P95 0.511 %, FAIL, as C);
  - mark + type 0.9803 (PASS).
- **Copy risk (INFERRED; the report has the table):** the first 4 s follow the Netflix sting beat for beat. The
  differences (45° sheets in the ramp's hues, the return to the lock-up) arrive after that.
- **Critic (zero-context), its claims checked against the frames:**
  - CONFIRMED (MEASURED): the dive stalls in two flat fields, f86–93 and f152–164. The picture changes under 1.1/255
    per frame there, while the camera moves 11–19 % per frame.
  - CONFIRMED (MEASURED): one-frame sheet pops at f138 and f151, black slivers in the tunnel up to 6.8 % of the frame
    (f126), and sheet colours outside the mark's ramp (the 30 Nov WARM palette).
  - So B's "one unbroken dive" is not shown in v01. The report lists the fixes a v02 would test.
- Open: D-B1 to D-B5 (report). Nothing approved, and no gate recorded: like C, these QC results are kept in `B_v01/qc`
  and not entered in `gates.json`.

## 4 Dec 2026: Direction B blocking motion test v02
- To "Build a B v02 that fixes the stalls and the sheet pops?" the Director said: "Yes, build B v02".
- **Delivered:** `stages/blocking/B_v02/blocking_B_v02.mp4` (render 2): 15 s, 360 f, 432×180, Cycles CPU blocking,
  silent. Also `review/compare.mp4` (v01 beside v02) and the report `BLOCKING_B_V02_REPORT.md`, built by
  `scripts/blocking_b2.py`. Render 1, its QC and its critic are kept in `B_v02/render1/`.
- **Design change, the Director's call (D-B6):** v02 never reverses. The tunnel leads to a second M at its far end, and
  the camera lands on it. v01's hidden join and pull-back are gone.
- **Render 1** fixed v01's confirmed problems, MEASURED:
  - both stalls gone (f80–96 never under 3.0/255 per frame; v01 0.3–1.1);
  - no one-frame spikes and VID-POPS 0;
  - tunnel hues inside the ramp;
  - border black only at the designed exit.
- **Render 1's critic**, each claim checked first. CONFIRMED:
  - the M never read as a window (the dissolve began after its edges had left);
  - a jump back to red at the crossing;
  - the far M barely grew;
  - a fast elliptical exit and a brake at f172;
  - short lit travel while arriving.
- **Render 2 changes:**
  - the face dissolves at 2.0 → 0.6 m, while its outline is in frame;
  - the wall starts at ramp 0.50;
  - a zoom starts in the tunnel;
  - the wall's last 3 m go dark;
  - landing at 10.0 s;
  - 0.55 m slides, lit at 8 %.
- **Render 2, MEASURED:**
  - the dissolve now starts while the whole M is in frame, but the face is half transparent only at f78, when its top
    and bottom already touch the frame (render 1: under 0.85 only at f86, after the outline had left);
  - the hue rises 11° → 15° through the crossing, with no jump back;
  - the exit's darkening takes 24 frames (render 1: about 13), and the stop after it about 9 frames (render 1: 2).
- **Not changed (MEASURED):**
  - the frame change still drops by about two-thirds just after the crossing;
  - from f185 the landing is practically render 1's.
- **Render 2's critic**, checked:
  - CONFIRMED (MEASURED): the M still does not read as a window. No frame has the whole outline with an open inside,
    and the tunnel shares the face's ramp.
  - CONFIRMED: the far M is 2.9–3.5 % of the width (13–15 px at 432) until f124, too small to be a target.
  - CONFIRMED: the move stops when the last panes leave (f176–185).
  - CONFIRMED as described, direction choices: the pieces appear inside the frame rather than entering from its
    edges, and the soft dark exit reads as a vignette.
  - NOT SUPPORTED: the camera braking after the window (1.88 → 2.14 m/s over f84–100). Whether it feels slower needs
    normal speed.
  - So **B's central beat, the window, is still not shown.** The report lists what a v03 would test (open the window
    at mid size, a darker tunnel mouth, a bigger target, no gap before the landing).
- **Lock-up identity, MEASURED:** unchanged (mark IoU 0.9925, P95 0.511 FAIL as C and v01; mark + type 0.9803 PASS).
- Open: D-B6 (keep the forward landing or return to the pull-back), and D-B1, D-B2, D-B4, D-B5. Nothing approved, and
  no gate recorded: these QC results are kept in `B_v02/qc` and not entered in `gates.json`.

## 4 Dec 2026: Direction B blocking motion test v03
- To "Build a B v03 that opens the window at mid size with a darker tunnel mouth?" the Director said: "Yes, build v03".
- **Delivered:** `stages/blocking/B_v03/blocking_B_v03.mp4`: 15 s, 360 f, 432×180, Cycles CPU blocking, silent,
  sha256 `b8af8605…1aeb971e`. Also `review/compare.mp4` (v02 beside v03) and the report `BLOCKING_B_V03_REPORT.md`,
  built by `scripts/blocking_b3.py`. Proof rounds 1–5 are kept in `B_v03/proof1..5`.
- **Changes (PROPOSALS):**
  - the push eases to 0.7 m/s and holds it while the face dissolves at 2.8 → 2.15 m (the M 43 → 56 % of the picture
    height), then accelerates to 2.2 m/s;
  - a dark mouth: the wall is unlit for 3 m and lights up between 3 and 5 m; panes start 2.0 m in;
  - one 30 mm lens: the camera lands on the lock-up camera's 30 mm equivalent (2.89 m away), with the landing M and
    the type made thin (9 mm, 3 mm), so the far M is 5.4 % of the width when the window opens;
  - no pane in the corridor to the far M's outline;
  - 29 panes past the tube's end; the wall's end nearly hard (0.1 m).
- **New element (D-B7):** a window frame. A band of the face (2.5 cm) along the M's outline stays lit while the rest
  dissolves. Proof 4 showed that, with a dark inside, the outline otherwise vanishes on the black matte.
- **MEASURED:**
  - **the window:** the whole outline in frame with the face at alpha ≤ 0.5 for 30 frames (f68–97; v02 none);
  - **the inside:** 38–55 % black (v02: 10 → 0.2 %);
  - **the far M:** an isolated shape, 6.5 % (f100) → 12.7 % (f168) of the width, within 2 px of the plan;
  - VID-PAN-KICK only at f3 (v02 also f73 and f80);
  - **lock-up identity:** v03's masks differ from v02's by 21 and 31 pixels at 1600×667; silhouette results as
    before (mark P95 0.511 FAIL; mark + type PASS).
- **MEASURED limits:**
  - the frame covers up to 6.6 % of the far M at f80 (2.4 % at f90; VERIFIED by a render without it);
  - the picture's change still drops by about 84 % once the window frame has passed (f109 → f112) at a constant
    2.2 m/s;
  - the last pane leaves at f191, so the M is alone on black for about 2 s;
  - camera_qc's push track FAILs at f112 only, a boundary artefact: the camera is 1.07 cm from the face.
- **The critic (zero context)** named the window and the far M unprompted. CONFIRMED after checks:
  - after the window the tunnel reads as an orange wash with a hole opening, not panes streaming past (MEASURED value
    spread 16–17 at f140–148; VERIFIED that the lit wall makes most of it);
  - the energy drop after the window (picture only; the camera does not brake);
  - red to orange front-loaded;
  - the tube's end draws a stray arc, and the frame's rounded tip a stray blob.
  - NOT SUPPORTED: a smear at f6, a pop at f73, no acceleration at f72–84, uneven camera spacing.
- **v04 PROPOSALS (not built):** no lit wall (panes on black); a near layer just after the window; red to orange
  carried by the panes over the whole tunnel; the frame without rounded tips.
- Open: D-B6 (ending), **D-B7 (the window frame), D-B8 (the 30 mm-equivalent lock-up camera with a thin M and type)**,
  D-B1, D-B2, D-B4, D-B5. Nothing approved, and no gate recorded: these QC results are kept in `B_v03/qc` and not
  entered in `gates.json`.

## 4 Dec 2026: Direction B blocking motion test v04
- To "Build a B v04 with panes on black (no lit wall) to fix the tunnel wash?" the Director said: "Yes, employ the
  recently installed skills to build v04", then, mid-build: "make it more animatic. introduce the wow factor. make it
  captivating. make it elegant and extraordinarily amazing". "More animatic" was read as *more animated* (D-B9, open).
- **The installed skills** (`charlie947/motion-graphics-skills`, HTML/Three.js) shaped the brief, the design and the
  checks; the 3D stays in Blender. `V04_BRIEF.md` records what each gave.
- **Delivered:** `stages/blocking/B_v04/blocking_B_v04.mp4` (render 2): 15 s, 360 f, 432×180, Cycles CPU blocking,
  silent, sha256 `fbeb45c3…dd3344c3`. Also `review/compare.mp4` (v03 beside v04), the report
  `BLOCKING_B_V04_REPORT.md`, built by `scripts/blocking_b4.py`. Proofs 1–5 are kept, and render 1 with its critic and
  checks is in `B_v04/render1/`.
- **Changes (PROPOSALS):**
  - no lit wall: a black corridor of glass blades (faint face, lit outline) at the M's 45°, 6 rings of 12 every 1.1 m,
    each framing the far M; colour by depth (red at the doorway, orange at the far end); dimming with depth;
  - **the ignition (D-B10):** the doorway goes dark, then a wave of light runs from it to the far M (f72–92), drawing
    each blade's outline, then filling its face; **the far M answers**, outline first (f92–97), then its face (to f116);
  - the slow push held to 4.0 s so this plays while the doorway is on screen; crossing at f124 (v03 f113);
  - the window frame's tips square-capped (D-B7).
- **Render 1 → render 2:** render 1's critic saw a dense field with no readable rings and a black rectangle round the far
  M. A split render VERIFIED that the 60 scattered blades made both, so render 2 has rings only. The critic also said
  the reveal was squeezed into the acceleration, CONFIRMED from the log, so render 2 holds the slow push longer. Its f97
  pop and f145 colour step were NOT SUPPORTED by the measurements.
- **MEASURED (render 2):**
  - mid-corridor 30–45 % of the frame lit (render 1 58–63 %, v03 88–92 %);
  - 3.7 times v03's motion on screen in the corridor;
  - the drop after the window ratio 0.46 (v03 0.16);
  - red to orange across the corridor;
  - the whole doorway in frame to f106 (v03 f96);
  - the far M's answer complete 8 frames before the crossing;
  - lock-up pixel-identical to v03.
- **camera_qc:** the tunnel track's CAM-JERK-KICK at f126 is a track-boundary artefact. VERIFIED: one track over f100–167
  passes.
- **The critic on render 2:**
  - it named the rings unprompted: "the clearest picture of the corridor through the brand's colour" (f132–140);
  - **CONFIRMED (VERIFIED by geometry):** the blades leave the frame before their near fade begins (60 % of them), and
    the doorway's band balloons to 16–22 % of the frame height at the crossing; these are its most important problem;
  - **CONFIRMED:** one brightness beat per ring; the light-up seen through the M's shape (rings read only after the
    crossing); a densest moment at f125–131 (54 % lit);
  - **NOT SUPPORTED:** camera kicks in the corridor (VID-PAN-KICK at f2 only).
- **Render 3 PROPOSALS (not built):** fade each blade from its own frame-exit depth; fade the window band near the lens;
  optionally start the rings 0.3 m deeper.
- Open: D-B9 (animatic), D-B10 (the ignition and the answer), D-B11 (glass blades in rings), D-B6, D-B7, D-B8, D-B1,
  D-B2, D-B4, D-B5; sound. Nothing approved, and no gate recorded: these QC results are kept in `B_v04/qc` and not
  entered in `gates.json`.

## 4 Dec 2026: B on hold; a new concept (Direction D)
- After B v04 (render 2) and the question "Build render 3 with the near-fade fixes for the blades and the window band?",
  the Director wrote: "i need you to hold on with this for now. i want you to start a totally new concept. i want this
  new concept to be special. you have access to all the research. i want this new concept to be cinematic,
  professional,captivating, elegant, creative, highly animatic. don't just go for a simple logo animation, go for
  sophistication, go for elegance, there should be the wow factor, the camera movements, the choreography, the
  lighting. let the creativity shine through. dive deeper and come up with a storyboard. once that is done, create
  assets, scenes etc. for now come up with the concept and storyboard. i want to be able to scream wow. once i see the
  concept. i want to be able to say, i would not have been able to do this without you because it's extraordinary and
  is born out of deeper thinking and inner creativity".
- **Read as:**
  - **B is on hold.** v04 render 2 stays as delivered, and render 3 is not built.
  - **The deliverable is a new concept and storyboard (Direction D).** Assets and scenes come after it, "once that is
    done". Nothing past storyboard stills and proofs is built now.
- **Delivered for D (4 Dec 2026):**
  - the concept, `storyboard/D_WHEEL_OF_LIFE.md`;
  - the storyboard sheets `storyboard/STORYBOARD_D_1.png`, `_2.png`, `_PLAN.png` and `_OVERVIEW.png`;
  - the panels and the strobe strip in `storyboard/panels_d/`;
  - a short motion sketch of the strobe lock, `storyboard/sketch_d/strobe_lock_sketch.mp4`.
- **Board render 3 (4 Dec 2026):**
  - a zero-context critic read render 2 (`storyboard/review_d/critic_1.md`); render 3 answers it (see the concept's
    "Review" section);
  - proof P1 was measured (`storyboard/sketch_d/sketch_qc.json`). Its finding: at 24 fps the camera itself freezes the
    wheel at lock speed, and on screen the strobe's change is blur → sharp.
  - Critic 2 read render 3 (`storyboard/review_d/critic_2.md`). Proof P1b shows the held frame at normal speed
    (`storyboard/sketch_d/held_frame_sketch.mp4`). Proposals for the next board round are D-D9, not built.
- **Disclosed in the concept:**
  - the 3D strobe zoetrope has precedents (Ghibli Museum, Pixar, John Edmark), recorded in `references/SOURCES.md` from
    search results;
  - the strobe must never be seen flickering (photosensitivity).
- **Open:** D-D1–D-D8. Nothing approved, no gate recorded, no paid generation.

## 4 Dec 2026: D on hold; a totally new concept (Direction E)
- After D's board render 3, the box asked "Should Direction D go forward as the new direction?"; the Director answered
  "Revise concept first", then wrote "give a totally new concept all together".
- **Read as:** D is on hold as delivered (board render 3, proofs P1 and P1b). The deliverable is a new concept and
  storyboard (Direction E) under the same brief as D ("for now come up with the concept and storyboard"). Nothing past
  storyboard stills is built.
- **Delivered for E (4 Dec 2026):**
  - the concept, `storyboard/E_FIRST_LIGHT.md`;
  - the sheets `storyboard/STORYBOARD_E_1.png`, `_2.png`, `_PLAN.png` and `_OVERVIEW.png`;
  - the panels, beam data and measurements in `storyboard/panels_e/`;
  - two zero-context critics' reports, `storyboard/review_e/critic_1.md` (render 1) and `critic_2.md` (render 2),
    evidence, not approval; the delivered board is render 2b (E06–E07 re-rendered after critic 2, not re-reviewed).
- **Disclosed in the concept:** where the optics are stylised (face-down stow, a 2.0 s turn, beams drawn in 2D with a
  designed brightness, a designed heat curve); the solar-commercial reading risk; flash safety.
- **Disclosed after critic 2:** the board's E02 flash is posed (the mirror's real turn never sends the sun into that
  lens; P1 must place the lens on its sweep plane); shot 3's light arriving at the M is still unsolved on the board;
  E01/E03/E04 still risk reading as a solar plant.
- **Open:** D-E1–D-E8. Nothing approved, no gate recorded, no paid generation.

## 4 Dec 2026: D-E1, develop E
- After board render 2b the box asked "Should Direction E go forward as the new direction?"; the Director answered
  "Yes, develop E".
- **Read as:** D-E1 is answered: E is the direction in development. Development follows the studio workflow: a plan
  (`PLAN_E.md`), then a blocking proof (the cheapest animated stage), measurement, critics, and the Director's review.
  This is a choice of direction, **not** a gate approval: no `gate.py approve` is recorded, the motion stage
  (480x270, blur), look-dev and the final render still wait for the Director's own words. No paid generation.
- **Still open:** D-E2–D-E8 (carried into `PLAN_E.md`).
- **Delivered for E development (4 Dec 2026):** `PLAN_E.md`; blocking proof E_v01
  (`stages/blocking/E_v01/blocking_E_v01.mp4`, 18.0 s, 384×160, silent; report `BLOCKING_E_V01_REPORT.md`, review pack
  `review/`). The E02 flash is no longer posed: the lens ends on the first mirror's real reflected ray at 4.0 s
  (ψ = 0.010°, MEASURED), and the 180° turn is replaced by a hidden cut inside the white.
- **Gates:** the production `gates.json` still carries v14's "Yes, skip to final" (3 Dec) on all four stages. Those
  are v14's, not E's. E now has its own record, `direction_e/gates.json` (nothing approved; E's jobs run with
  `SF_GATES` pointing at it). The v14 record is left as it is.
