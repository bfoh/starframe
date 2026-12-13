# Normal-speed review: review packs, every-frame strips and the Director's sheet

**Summary.** Motion is judged at its true frame rate, at normal speed, by the Director. Stills cannot show timing, spacing or strobing.
`review_pack.py` turns any proof or cut into a review pack:
- `review.mp4` at the true fps, with a caption band outside the picture;
- every-frame strips;
- an onion trail and motion curves;
- a contact sheet;
- a critic brief and a Director review sheet.

Critics read the strips (every frame). The Director watches `review.mp4` and decides in their own words.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026)
> - The review pack built on the 6 s, 24 fps defect clip is one of the **9 passing expectations** of `demo_qc_catches_defects.py`. It was built with `media.json` and `motion.json` attached as `--qc`.
> - Pack geometry, from the script defaults (`review_pack.py`):
>   - strips: 12 frames per row = 0.5 s at 24 fps; 8 rows per image = 96 frames = 4 s; thumbnails 160 px wide;
>   - onion: 10 samples at 480 px;
>   - contact sheet: 12 frames at 320 px;
>   - motion curves: 192 px analysis width.

---

## 1. Why normal speed

**Principle.** Timing, weight, strobing, pops and continuity exist only in time. A still shows a pose. Three stills per shot show three poses.
- The RED panning rule (SOURCES C1) assumes "traditional theatrical viewing at 24 fps with a 180° shutter angle". That judgement is only valid at the true rate.

**Audit evidence**
- "The movie has not been watched at normal speed by anyone; I can only read frames." (`audit/STARBOY_AUDIT.md:316`)
- "I saw stills, not playback." (`:317`)
- The Director had asked for exactly this: "Conduct a proper normal-speed motion review" (`:115`, `:319`).
- HOME MADE critics got "three frames rendered from the film for the same shot" and scored motion "inferred" (`audit/HOMEMADE_AUDIT.md:126-128`). Movement problems that show only at speed "are therefore outside the feedback signal" (`:128`).
- The CEO change was checked on a "low-res sequence ... (every 4th frame)" and two stills (`:314`). Within seven minutes the Director asked "are the letters still 3D?" (`:315`).
- Strobing at about 10°/frame was left as "needs playback" (`audit/STARBOY_AUDIT.md:700`).

**When to use.** For every motion, lookdev-sequence and cut approval.

**Steps.** Build a pack (section 2), then send its path and `review.mp4` to the Director.

**Scripts.** `${CLAUDE_SKILL_DIR}/scripts/review_pack.py`.

**References.** SOURCES **C1**, RED panning speed: https://www.reddigitalcinema.com/red-101/camera-panning-speed (24 fps / 180°). SOURCES **C2**, RED shutter angles: https://www.reddigitalcinema.com/red-101/shutter-angle-tutorial

**Common mistakes.** Approving motion from proof stills (`demo.py --every` is meant for blocking only, `lib/starframe/demo.py:28`) or from contact sheets.

**How to test.** The approval quote's `--source` names `review.mp4` and the viewing conditions.

**Needs Director approval.** All motion judgements.

---

## 2. Building the pack

**Principle.** One command makes everything a reviewer needs, at the true frame rate, without covering any of the picture.

**When to use.**
- After measured QC, for every proof, version and cut.
- With `--compare` whenever a previous version exists.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/review_pack.py productions/NAME/renders/motion_v3/frames/f%04d.png \
    --out productions/NAME/review/motion_v3 --fps 24 --title "B03 water contact v4" \
    --compare productions/NAME/renders/motion_v2.mp4 \
    --intent "<what the shot must make the audience feel, in the Director's words>" \
    --qc productions/NAME/qc/media.json productions/NAME/qc/motion.json [--thumb 160]
```
- `SRC` is a video or an image pattern. For a pattern, `--fps` becomes the input `-framerate`.
- **review.mp4** adds a 48 px band **above** the picture with the title, `frame n+1` and the timecode, drawn with ffmpeg `drawtext`. It is encoded H.264 yuv420p at CRF 18 (`review_pack.py:85-96`). If none of the listed fonts exists, the band stays blank (`:47-55`).
- **compare.mp4** shows BEFORE | AFTER side by side at 360 px height, at the same fps. Pass the previous version's **source**, not its `review.mp4`, so that neither side carries a caption band.
- The script also writes `strips/`, `onion.png`, `motion.png`, `contact.png`, `CRITIC_BRIEF.md`, `DIRECTOR_REVIEW.md` and `review_manifest.json`.
- `--qc` lists each report as PASS or FAIL, with its fails and warns, in both briefs.
- The `--title` is burnt into the band. Studio names follow `studio-identity-typography/references/brand-integrity.md`; for example, STARBOY MOVIES is written exactly so.

**Scripts.** `review_pack.py` (`review_video`, `compare_video`, `strips`, `onion`, `contact`). It uses `video_motion.analyse` for the curves.

**References.** SOURCES **Q1** `drawtext`: `fontfile`, `text`, `x`, `y`, `fontcolor`, and expansion with `n`/`pts`. https://ffmpeg.org/ffmpeg-filters.html#drawtext-1 · FFmpeg 7.1 texi.

**Common mistakes**
- Burnt-in captions over the image. They hide edges and the frame lines.
- Leaving `--intent` at its default. The brief then says "(not stated: ask the Director before critiquing)".

**How to test**
- The script prints `SF_REVIEW_OK`.
- `review_manifest.json` `frames` equals the source frame count.
- Run `media_inspect.py review.mp4 --fps 24 --frames N` and expect PASS on `MEDIA-FRAMES` and `MEDIA-FPS`. The picture height is the source height + 48.

**Needs Director approval.** None to build. The pack is evidence.

---

## 3. Every-frame strips

**Principle.** The strips are the only honest way to show motion to a reader of stills.
- Every frame appears, 12 per row (0.5 s at 24 fps), each labelled with its frame number and seconds.
- The first frame of each second is labelled in amber (`review_pack.py:110-130`).
- Read the **spacing between adjacent frames**:
  - even spacing means constant speed;
  - closing spacing means an ease into a stop;
  - a gap or a repeat means a pop, a missing frame or a freeze;
  - a large shape change between neighbours means a strobing risk.

**When to use.**
- By critics, always.
- By Claude, whenever it must reason about motion it cannot play.

**Steps.** Open `strips/strip_01.png` onwards in order. Cite issues as frame ranges, for example "f366-373".

**Scripts.** `review_pack.strips()`.

**References.** SOURCES **A6**, Twelve principles: spacing, slow in/out, arcs. https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation

**Common mistakes (things that strips show and sampled stills miss)**
- HOME MADE's strip went from edge-on to an arc, "with large shape changes between consecutive frames and no motion blur" (`audit/HOMEMADE_AUDIT.md:520`).
- Eight consecutive frames show "a thin unreadable thread" (`:150`, `:523`).
- STARBOY's night arrived in four frames: "luma goes 196→145→100→81→65" (`audit/STARBOY_AUDIT.md:520`).

**How to test.** The number of strip images is `ceil(frames / 96)`, and the frame labels run without a gap.

**Needs Director approval.** None. This is evidence.

---

## 4. Onion trail, motion curves and contact sheet

**Principle.**
- **onion.png** composites the moving pixels of 10 evenly spaced frames over a median background, with older frames fainter (alpha 0.30 to 1.0). It shows arcs, spacing and overshoot at a glance (`review_pack.py:133-144`).
  - Derived from the method: with a moving camera, every pixel differs from the median and the trail fills the frame. Use it on locked-off proofs.
- **motion.png** plots per-frame change, global pan speed (%W/s) and mean luma, with cut marks.
  - Spikes are pops or bumps.
  - A luma cliff is an exposure jump.
- **contact.png** shows 12 evenly spaced frames, for composition only.

**When to use.** As a first glance before the strips, and as attachments for the Director.

**Steps.** Compare the spikes in `motion.png` against the same frames in the strips. Do not report a spike without looking at it.

**Scripts.** `review_pack.onion`, `contact`; `video_motion.analyse` (see `media-delivery-checks.md`).

**References.** SOURCES **C1** (the %W/s rule).

**Common mistakes.** Reading `contact.png` as a motion review. It is 12 poses.

**How to test.** `review_manifest.json` lists `onion_frames` (10 indices) and `cuts`.

**Needs Director approval.** None.

---

## 5. Critic brief

**Principle.** `CRITIC_BRIEF.md` (`review_pack.py:161-191`) tells a zero-context critic:
- the order to look in: strips, onion, motion curves, contact sheet;
- to say which judgements need real-time viewing, and not to guess them;
- to report per issue: frame range, what happens, why it reads wrong, severity (blocks / weakens / polish), and the smallest confirming test;
- to separate OBSERVED from INFERRED;
- **not to score out of 10, not to approve or reject**, and not to suggest particles, flares or glow unless the intent asks for them.

**When to use.** For every pack that goes to critics.

**Steps.** Start a fresh subagent with only the pack path. Save its notes and record them with `gate.py record-critic` (`qc-methodology.md` §2).

**Scripts.** `review_pack.py`, `gate.py`.

**References.** COOK `references/loop-and-critics.md` § Critics. STARFRAME drops COOK's 1-10 video score (`:57-65`).

**Common mistakes**
- Adding builder narration or known limitations to the brief. Priming is evidenced at `audit/STARBOY_AUDIT.md:320-322` and `audit/HOMEMADE_AUDIT.md:301`.
- Critics asking for banned spectacle (`audit/HOMEMADE_AUDIT.md:305-309`).

**How to test.** No score and no verdict in the notes, and each issue has a frame range.

**Needs Director approval.** None.

---

## 6. Director review sheet

**Principle.** `DIRECTOR_REVIEW.md` (`review_pack.py:193-219`) asks the Director to:
- watch `review.mp4` **at normal speed, full screen, at least twice, before looking at anything else**, then `compare.mp4`;
- answer five questions: intent, flat motion graphics versus objects in a world, continuity, materials/light/contacts, and changes;
- choose approve, revise or reject.

Approval is recorded only from their words.

**When to use.** For every gate after blocking.

**Steps**
1. Send the pack path, or attach `review.mp4`, with one line on what changed.
2. When the Director answers, record their words exactly:
   ```bash
   python3 ${CLAUDE_SKILL_DIR}/scripts/gate.py approve productions/NAME motion --quote "<exact words>" \
       --source "chat <date time>; review.mp4, full screen, sound on|off"
   ```
3. Revision notes go into the ledger inbox verbatim, and each is closed only with a new pack that shows the fix.

**Scripts.** `review_pack.py`, `gate.py`.

**References.** COOK `SKILL.md` §7 Gate (user feedback beats critic priorities).

**Common mistakes**
- Not recording how the Director watched (`audit/STARBOY_AUDIT.md:696`).
- Treating silence as approval. HOME MADE had no comment threads at all (`audit/HOMEMADE_AUDIT.md:629`).

**How to test.** `gate.py status` shows the quote and the source for the stage.

**Needs Director approval.** Yes. This sheet is where it comes from.
