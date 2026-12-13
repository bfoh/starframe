# Media and delivery checks: file, picture and sound, measured before anyone watches

**Summary.** Every proof, cut and delivery file is inspected by script first. The checks cover:
- decode, frame count, fps, size and pixel format;
- black and freeze;
- audio presence, loudness, true peak and silence.

`video_motion.py` adds pixel-based motion analysis that works on any film, even one whose scene data is lost: pan speed, kicks, jitter, brightness jumps at cuts, and pops. Planned events (fades, holds, silences) are declared as allowed windows, and anything outside them is reported.

> **Measured in this library** (measured, STARFRAME demo, 20 Nov 2026; `examples/demo_qc_catches_defects.py`)
> - Defects injected into a 6 s, 24 fps, 640x360 clip, **all found**:
>   - a black flash at **2.0 s** (`MEDIA-BLACK`);
>   - a **0.9 s freeze at 4.46 s** (`MEDIA-FREEZE`);
>   - a **0.8 s audio dropout at 1.0 s** (`AUDIO-SILENCE`);
>   - a **3x pan-speed kick at frame 72** (`VID-PAN-KICK`).
> - The same clip with those events whitelisted **passes**.
> - Pan speed measured **14.1 %W/s**. The RED rule (one image width per 7 s) is **14.3 %W/s**. **9 of 9 expectations pass.**
> - v1 of the test panned over ffmpeg `testsrc2`, whose own moving elements produced false readings of **38-78 %W/s**. Lesson: pan tests need a static texture.

---

## 1. Container and stream checks (`media_inspect.py`)

**Principle.** "Measure, do not assume" (COOK `references/ship.md:25`).
- ffprobe is **not installed** on the studio Mac. `media.probe` parses `ffmpeg -i` instead, then fully decodes the video stream to count frames exactly and collect decode errors (`lib/starframe/media.py:1-5, 23-55`).
- Every report is MEASURED.

**When to use.** For every encode: proofs, review cuts and the delivery master.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/media_inspect.py productions/NAME/deliver/IDENT.mp4 --out productions/NAME/qc/media \
    --fps 24 --frames 1008 --width 1920 --height 1080 --audio required \
    --lufs -23 --lufs-tol 0.5 --max-true-peak -1.0 \
    --allow-black 0-0.5,41.5-42 --allow-freeze 38-42 --allow-silence 0-0.4
```
- The command prints `PASS|FAIL OUT.md`. Raw probe and detector data go to `OUT_raw.json`.

| Check | Rule | Severity |
|---|---|---|
| `MEDIA-DECODE` | no decode errors | fail |
| `MEDIA-FRAMES` | decoded frames == `--frames` | fail |
| `MEDIA-FPS` | container fps == `--fps` | fail |
| `MEDIA-SIZE` / `MEDIA-EVEN` | == `WxH`; even dimensions (4:2:0) | fail |
| `MEDIA-PIXFMT` | yuv420p | warn |
| `MEDIA-BLACK` / `MEDIA-FREEZE` | no event outside allowed windows | fail |
| `AUDIO-PRESENT` | stream exists (with `--audio required`) | fail |
| `AUDIO-LOUDNESS` | integrated LUFS within target ± tol | fail |
| `AUDIO-TRUEPEAK` | <= `--max-true-peak` | fail |
| `AUDIO-SILENCE` | no silence outside allowed windows | warn |

**Scripts.** `${CLAUDE_SKILL_DIR}/scripts/media_inspect.py`, `lib/starframe/media.py` (`probe`, `detect`).

**References**
- SOURCES **Q2**, ffprobe ("Not installed in this pipeline"): https://ffmpeg.org/ffprobe.html · FFmpeg 7.1.
- SOURCES **Q1**, filters: https://raw.githubusercontent.com/FFmpeg/FFmpeg/n7.1/doc/filters.texi · 7.1.

**Common mistakes**
- **Using COOK's ffprobe line** (`ship.md:27`). It does not run here.
- **Not checking the frame count after a resumed render.** STARBOY's disk filled at frame 806 and the run had to resume (`audit/STARBOY_AUDIT.md:272`).
- **Expecting media checks to see content errors.** HOME MADE frames 250-477 were rendered with the children absent (`audit/HOMEMADE_AUDIT.md:211`). Only review catches that.
- **Not checking joins between renders.** Joins between restarts are checked by PSNR against neighbouring pairs (`:219-222`).

**How to test.** The self-test (section 5) expects `MEDIA-FRAMES` to pass and the run as a whole to fail on the injected defects.

**Needs Director approval.** A delivery spec that differs from the brief.

---

## 2. Black, freeze and silence windows

**Principle.**
- STARFRAME runs the FFmpeg detectors with **short** minimum durations, so that one bad frame or a short hold is found (`media.py:58-72`):

  | Detector | Threshold | Minimum duration |
  |---|---|---|
  | `blackdetect` | `pix_th=0.10` | 0.1 s |
  | `freezedetect` | `n=0.001` | 0.5 s |
  | `silencedetect` | −50 dB | 0.5 s |

- FFmpeg's own defaults are much longer (SOURCES Q1):
  - `blackdetect` `d` 2.0 s, `pic_th` 0.98;
  - `freezedetect` `d` 2 s;
  - `silencedetect` −60 dB, `d` 2 s.
- With those defaults, the 3-frame flash and the 0.9 s freeze in the self-test would pass unseen.
- An event passes only if it lies **wholly inside** an allowed window, ±0.05 s (`media_inspect.py:47-53`).

**When to use.** Declare windows from the **plan** or edit decision list: the fade in from black, the fade out, the lock-up hold, and a silent pre-roll.

**Steps**
1. List the planned events in seconds, as comma-separated `start-end` pairs.
2. A held lock-up **is** a freeze, so whitelist exactly the planned hold (`--allow-freeze 38-42`).
3. A freeze that runs to the end of the file has no end time and is checked by its start alone (`:50`).

**Scripts.** `media_inspect.py`, `media.detect`.

**References.** SOURCES **Q1**: `blackdetect`, `freezedetect`, `silencedetect` (n7.1 defaults quoted above).

**Common mistakes**
- **Windows wider than the plan**, such as `--allow-freeze 0-42`. They hide repeated or missing frames.
- **Expecting black detection to catch a white-out.** It does not.
  - HOME MADE's white-out peaked at mean luma 224/255 at f261 (`audit/HOMEMADE_AUDIT.md:521`), against a brief that says "Avoid white-out" (`:110`).
  - The audit's test is "no frame has > 60 % of pixels above 240" (`:562`). It is not implemented in `media_inspect.py`. Measure it with `signalstats` (SOURCES Q1; `ffmpeg -i IN -vf "signalstats,metadata=mode=print:file=stats.txt" -f null -`) and check `YHIGH`/`YMAX`.

**How to test.** The injected 2.0 s black flash, the 4.46 s freeze and the 1.0 s dropout are found, and the whitelisted variant passes (self-test).

**Needs Director approval.** Any allowed window that is not in the approved plan. Every hold and fade is a creative decision.

---

## 3. Loudness and true peak

**Principle.**
- The only sourced targets here are **EBU R 128** (v5.0, Nov 2023):
  - integrated **−23.0 LUFS**, tolerance **±0.5 LU**;
  - ±1.0 LU only where the target "is not achievable practically (for example, live programmes)";
  - maximum true peak **−1 dBTP**, measured with a BS.1770 / Tech 3341 meter.
- FFmpeg's `ebur128` filter with `peak=true` reports I, LRA and true peak; its `target` defaults to −23 LUFS (SOURCES Q1). `media.detect` parses its summary (`media.py:86-99`).

**When to use.** On every cut that has sound, and always on the delivery.

**Steps**
1. An ident is file-based and not live, so pass `--lufs -23 --lufs-tol 0.5 --max-true-peak -1.0`. The script's default is now `--lufs-tol 0.5` (it was 1.0, looser than R 128 for non-live programmes).
2. For any other delivery target (a cinema, platform or broadcaster spec), get the written spec from the Director. **No other loudness target is sourced in this library**; do not guess one.
3. Say plainly whether the sound was reviewed by ear (COOK `references/rules.md:16`).

**Scripts.** `media_inspect.py` (`AUDIO-LOUDNESS`, `AUDIO-TRUEPEAK`, `AUDIO-SILENCE`).

**References.** SOURCES **Q3**, EBU R 128: https://tech.ebu.ch/publications/r128 · v5.0 (2023). SOURCES **Q1** `ebur128` · FFmpeg 7.1.

**Common mistakes**
- **Reporting a loudness number without a target.** HOME MADE's v1 gate listed "−16.0 LUFS" among checks that "all pass" (`audit/HOMEMADE_AUDIT.md:287`). That is 7 LU above the R 128 target, and no target was stated.
- **Nobody listening.** "Nobody has listened to it" (`audit/STARBOY_AUDIT.md:316`).

**How to test.** `AUDIO-LOUDNESS` within [−23.5, −22.5] and `AUDIO-TRUEPEAK <= −1.0`.

**Needs Director approval.** Any loudness target other than R 128, and the sound itself, judged by ear at normal speed.

---

## 4. Pixel motion and continuity (`video_motion.py`)

**Principle.**
- Each frame is reduced to luma 192 px wide. The global translation between consecutive frames is estimated by phase correlation with sub-pixel refinement.
- Frames with a correlation peak below 0.05, and detected cuts, are excluded from the pan statistics (`video_motion.py:40-53`; `media.py:134-183`).
- Speed is `|shift| / width x 100 x fps`, in % of frame width per second, smoothed with a 3-frame median.
- **All checks are WARN.** The report's PASS never certifies the motion; read the values.

**When to use.**
- On every motion proof and cut.
- On finished films whose scene data is gone.
- On reference clips, to measure what you are matching.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/video_motion.py productions/NAME/review/motion_v3/review.mp4 --out productions/NAME/qc/motion \
    --fps 24 --width 192 --max-pan-pctw 14.3 --max-cut-luma-jump 0.15
python3 ${CLAUDE_SKILL_DIR}/scripts/video_motion.py 'frames/f%04d.png' --out qc/motion --fps 24 --seq-fps 24
```

| Check | Rule (warn) | Reads as |
|---|---|---|
| `VID-PAN-SPEED` | <= 14.3 %W/s | faster than one image width per 7 s |
| `VID-PAN-KICK` | no isolated acceleration spikes (k = 4), cuts excluded | bump or hitch |
| `VID-JITTER` | <= 0.05 sign flips of small motion per frame | shake or hunting |
| `VID-CUT-LUMA` | brightness jump across a detected cut <= 0.15 | continuity break |
| `VID-POPS` | no one-frame change spikes (k = 5) that are not cuts | pop, flicker, missing frame |

- `OUT_curves.png` plots pan speed, luma and change, with cut marks.

**Scripts.** `video_motion.py`, `media.py` (`read_gray`, `phase_shift`, `global_motion`, `cut_candidates`).

**References.** SOURCES **C1**, RED: "pan no faster than a full image width every seven seconds", at 24 fps / 180°. It is a starting point, not a hard limit, and swish pans are exempt. https://www.reddigitalcinema.com/red-101/camera-panning-speed

**Common mistakes (audit evidence)**
- **Camera moves far over the rule.**
  - HOME MADE's CG camera opened with a turn of 114 %W/s; v1's own target was "75-85 %W/s" (`audit/HOMEMADE_AUDIT.md:201`).
  - STARBOY's B06 camera panned 29.2° a frame (`audit/STARBOY_AUDIT.md:158`); B13 whipped 4-6° a frame (`:224`).
- **Exposure jumps at cuts and joins.**
  - 528→529 (`audit/STARBOY_AUDIT.md:212`).
  - Night arriving in four frames (`:520`). The audit proposes "no adjacent-frame change in mean luma should exceed 15 levels" and a ramp of at least 12 frames (`:538`).
- **Testing on a pattern that moves by itself** (the `testsrc2` lesson above).
- **Trusting the estimate on zooms, dissolves, or local motion only.** The correlation peak drops and those frames are excluded. Rotation and translation are mixed.

**How to test.** In the self-test, a kick within ±3 frames of 72 is found and the pan speed falls in 12.0-16.5 %W/s.

**Needs Director approval.** Every accepted WARN (a swish pan, an intended flash cut), judged at normal speed.

---

## 5. Self-test: the positive control

**Principle.** A QC tool is trusted only after it has caught defects injected on purpose.
- The clip is built with ffmpeg alone, using a static fractal still panned by cropping, and no client material.

**When to use.**
- After any change to `media.py`, `media_inspect.py`, `video_motion.py`, `review_pack.py` or the thresholds.
- After an ffmpeg upgrade.

**Steps**
```bash
python3 ${CLAUDE_SKILL_DIR}/examples/demo_qc_catches_defects.py --out "${TMPDIR:-/tmp}/sf_qc_selftest"
```
- Read `SELFTEST.md`. All 9 lines must say PASS, and the exit code is 0.

**Scripts.** `examples/demo_qc_catches_defects.py`.

**References.** SOURCES **Q1** (the `freezeframes`, `drawbox` and `volume` filters used to inject defects; the detectors).

**Common mistakes.** Changing a threshold without rerunning the self-test.

**How to test.** 9 of 9 PASS.

**Needs Director approval.** None.
