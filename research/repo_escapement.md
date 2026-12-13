# Repository audit: ESCAPEMENT (Leonxlnx/escapement)

Research only. No code from this repository was cloned, installed, imported, sourced or run.
Individual text files were fetched as plain text at the pinned commit into a session scratchpad
and read there. Nothing was copied into STARFRAME.

Marking convention used throughout:
- **[V file:line]** = VERIFIED: I read those lines at the commit below.
- **[I]** = INTERPRETATION: my inference. It is not a statement in the repository and was not tested by running anything.

---

## 1. Sources read

| Item | Value |
|---|---|
| URL | https://github.com/Leonxlnx/escapement |
| Commit SHA | `02cf7a489e10975f6e18ab3af68d103758220b36` |
| Date read | 20 Nov 2026 |
| Method | Each file fetched as raw text at the SHA (no git clone, no release archives, no media) |

**Opened in full**
- Root and briefs: README.md, BRIEF.md, shotlist.json, .gitignore, LICENSE (first 8 lines).
- tools/: make_shotlist.py, gpu_guard.py, rb.py, render_queue.py, stay_awake.ps1, latest_grid.py, make_edl.py, edit.py, assemble.py, make_cues.py, mix.py, exposure_check.py.
- edit/: edl.json, trims.json.
- notes/: act1.md.

**Opened in part (line ranges)**

| File | Lines or parts opened |
|---|---|
| lib/common.py | 1-160, 262-360, 380-640, 920-1029 |
| shots/act1_gears.py | 1-232, 532-914 |
| lib/act1_kit.py | 770-1042, plus function index |
| shots/act2_car.py | 1-380, 636-891 |
| lib/act2lib.py | 776-865, 1643-1806, plus function index |
| shots/act3_canyon.py | 1-160, 231-315, 745-784 |
| lib/canyon.py | 1427-1472, plus function index |
| shots/act4_temple.py | 1-60, 460-759 |
| shots/act5_desk.py | 1-40, 120-192, 636-695, 831-900 |
| lib/car.py | 96-137, 1140-1183, plus function index |
| lib/tgeo.py | 239-311, plus header and function index |
| lib/tbillow.py | 1-10, 64-80, 304-318, plus grep hits |
| edit/cues.json | head and tail |
| audio/music_analysis.json | structure, recommendation block and per-track summaries |
| audio/manifest.json | top-level keys, `counts`, `license_counts`, `attribution_required`, `sources_note` only (170 `items` not read one by one) |
| notes/act2.md | 20-40, 108-135, 168-185, plus grep hits |
| notes/act3.md | 142-160, plus grep hits |
| notes/act4.md | 19, 94, 115-140, 225-242, plus grep hits |
| notes/act5.md | 1-14, 68-80, 140, 225-244, plus grep hits |

**Header and function index only (bodies not read):** lib/tclouds.py, lib/tmat.py, lib/temple.py, lib/canyon_slot.py, lib/desk.py, lib/desk_more.py, lib/desk_tex.py.

**Seen only through grep:** shots/act5_carlines.py.

**Not downloaded:** docs/*.jpg (11 README stills). No audio, video or renders exist in the repo (README:45).

**Skipped inside opened files:** the remaining bodies of act2 to act5. Statements about those acts come from the lines listed above and from the agents' notes, not from a full read.

---

## 2. Licence and usage restrictions

- **SPDX:** `MIT`. LICENSE, first lines quoted:
  > MIT License
  >
  > Copyright (c) 2026 Leon Lin
  >
  > Permission is hereby granted, free of charge, to any person obtaining a copy
  > of this software and associated documentation files (the "Software"), to deal
  > in the Software without restriction, including without limitation the rights
  > to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
- **Code:** reuse is allowed if the copyright and permission notice are kept. The README says: "Code: MIT ... The music and sound effects keep their own licenses" [V README:62-64].
- **Audio is not covered by MIT and is not in the repo.** "the Mixkit license doesn't allow redistributing them as standalone files" [V README:45].
  - manifest `license_counts`: Mixkit SFX 103, CC0 48, "Original synthesis (numpy)" 13, Derived 3, Mixkit Music 3.
  - Music: "Epical Drums 02" by Grigoriy Nuzhny, under the Mixkit Stock Music Free License [V README:58].
  - STARFRAME should not take any audio through this repo. Any sound needs its own licence decision by the Director [I].
- **Restrictions that matter for STARFRAME:**
  - Copying code requires keeping the MIT notice in the copied file [V LICENSE].
  - The code targets Blender 5.2 and EEVEE on Windows, so verbatim reuse in STARFRAME (Blender 3.6, Cycles CPU, macOS) is mostly impossible without a rewrite [I].

---

## 3. Actual dependencies

| Dependency | Evidence |
|---|---|
| Blender 5.2.2 (Windows x64) and its bundled Python | [V BRIEF.md:95] (`blender-5.2.2-windows-x64`); README: "Windows, Blender 5.2" [V README:42] |
| numpy inside Blender's Python | "Everything runs with Blender's bundled Python (it has numpy)" [V README:42] |
| ffmpeg on PATH | [V README:42]; used by edit.py, assemble.py, latest_grid.py |
| ffprobe | frame-count check [V assemble.py:27-42] |
| Windows `tasklist` / `taskkill`, `BELOW_NORMAL_PRIORITY_CLASS` | [V rb.py:71-95], [V gpu_guard.py] |
| PowerShell (`SetThreadExecutionState`) | [V tools/stay_awake.ps1] |
| Font C:/Windows/Fonts/bahnschrift.ttf | [V act1_gears.py:749] |
| GPU: AMD Radeon 780M iGPU (shared RAM), Ryzen 7 260 | [V BRIEF.md:93] |
| Render engine EEVEE (Blender 5.x EEVEE "Next" API) | [V common.py:37,44-69] |
| Audio | 167 SFX + 3 music files, fetched by hand from the URLs in audio/manifest.json (Mixkit, Freesound CC0 previews) [V manifest `counts`, `sources_note`] |

- No pip/npm packages, no network APIs and no paid services appear in the code I read [V grep, see section 4].

**STARFRAME compatibility [I]:**
- The shot and lib code uses 5.x-only API, so it will not run on Blender 3.6.23 as written. Examples:
  - `eevee.use_raytracing`, `ray_tracing_method`, `shadow_ray_count`, `fast_gi_method` [V common.py:45-58];
  - layered-action F-curve access [V common.py:494-509];
  - `Coat Weight` / `Emission Color` sockets [V car.py:100-101];
  - `set_sharp_from_angle` [V tgeo.py:289-294];
  - `tree.interface.new_socket` [V common.py:127].
- The editorial tools (make_edl, edit, make_cues, mix, assemble) are plain numpy + ffmpeg and are the most portable part. I did not check them for Python 3.10+ syntax.

---

## 4. Security assessment: **LOW** (for reading and adapting ideas; nothing was run)

Evidence:
- **No network code:** grep of all .py files found no `urllib`, `requests`, `http.client`, `socket` module, `pickle`, `eval(`, `exec(`, `os.system` or `shell=True` (the "socket" hits are Blender node sockets).
- `__import__('time')` appears in canyon.py:797,871,1024 and is harmless.
- **subprocess** appears only in tools: assemble, rb, exposure_check, render_queue, edit, gpu_guard, mix and latest_grid. It always uses list arguments and launches only ffmpeg, ffprobe, Blender, `tasklist` and `taskkill /T /F` (the rb.py watchdog kills its own child tree) [V rb.py:71-95].
- **File deletion** is limited to:
  - lock, slot and want files [V gpu_guard.py, rb.py:30-52];
  - test JPEGs [V act2_car.py:875].
- **Persistent bpy handlers** are registered by gpu_guard.py inside Blender (render_init/pre/post/complete/cancel) [V gpu_guard.py:138-144].
- **Hard-coded absolute Windows paths:** `/e/experimentswithclaude/...` [V BRIEF.md:95] and `C:/Windows/Fonts/...` [V act1_gears.py:749].
- **Residual risk only if someone runs it [I]:**
  - `taskkill /T /F` on a stuck child;
  - a PowerShell P/Invoke to keep the machine awake;
  - Mixkit/Freesound downloads made by hand.

  None of these applies to an audit.
- **For STARFRAME specifically [I]:** the lock/watchdog design kills processes it started. STARFRAME rule 5 forbids killing Blender by name, so any adaptation must kill only the PID it launched, never by name.

---

## 5. Architecture (drawn only from files read)

### 5.1 Pipeline

```
BRIEF.md  (production bible: story, transition handoffs T1-T5, look rules, technical rules, client rules)
   |
tools/make_shotlist.py --> shotlist.json   (30 shots; cut length + 6-frame handles; edit_start_frame)
   |
shots/actN_*.py --shot ID    (one script per act; build scene via lib/*, camera, lights; common.finish():
   |                          --stills / --anim --from --to --step --pct --samples --jpg --overwrite)
   |   every Blender call goes through:
   +--> tools/rb.py  --> blender -b --factory-startup --python-exit-code 1 --python gpu_guard.py --python SCRIPT
   |        (1 slot, watchdog timeout, below-normal priority, render_log.jsonl)
   |        gpu_guard.py: O_EXCL lock file held per frame (render_pre..render_post)
   |
tools/exposure_check.py  on every judged still;  tools/latest_grid.py  contact sheet;  director agent scores
   |
tools/make_edl.py (+ edit/trims.json, SKIP, per-shot fx, transitions, grades, letterbox) --> edit/edl.json
   |
tools/render_queue.py   renders ONLY the EDL's frames (+6 handle frames beside soft transitions, +2 elsewhere),
   |                    resumable (skips existing PNG), T4 photo handoff 4F -> renders/photo_temple.png before 5A
   v
renders/<ID>/####.png  (16-bit PNG, frames LOCAL to the shot, starting at 1, handles included)
   |
tools/edit.py  conform + transitions + fx + grade + glow/halation + chroma + vignette + grain + letterbox
   |            -> FFV1 rgb48le lossless segments (or x264 CRF 14 preview)
tools/make_cues.py --> edit/cues.json   (SFX cues relative to shot starts; music offset + bar-locked splices)
tools/mix.py       --> 24-bit WAV       (numpy: FFT filters, convolution reverb, look-ahead limiter)
tools/assemble.py  --> segments -> frame-count check (ffprobe) -> concat -> mux -> master (CRF 14) + <30 MB share copy
```

Each step above is VERIFIED from the file named; the README states the same order [V README:44-48].

**Organisation (stated by the authors):**
- "One agent per act. Five builder agents worked on the five acts in parallel, then a director agent critiqued each act and a second pass applied the fixes" [V README:21].
- Each agent kept an iteration log in notes/act*.md.
- Director scores recorded in those logs:
  - act 2: 4/10 [V notes/act2.md:169]
  - act 3: 3.5/10 [V notes/act3.md:149]
  - act 4: 5/10 [V notes/act4.md:130]

### 5.2 Shot-definition format

shotlist.json (generated; excerpt, 11 lines) [V shotlist.json:6-16]:
```json
  {
   "id": "1A",
   "script": "act1_gears.py",
   "cut_frames": 48,
   "handles": 6,
   "render_frames": 60,
   "cut_in_local": 7,
   "cut_out_local": 54,
   "edit_start_frame": 1,
   "desc": "Reveal: light sweep across giant brass teeth from black, dust motes, slow push"
  },
```

- **Generator:** `H = 6` [V make_shotlist.py:2]. Each entry stores:
  - `render_frames: cut + 2*H`
  - `cut_in_local: H + 1`
  - `cut_out_local: H + cut`
  - `edit_start_frame: t + 1`

  [V make_shotlist.py:37-40]
- **Totals:** 30 shots, 1082 planned cut frames, 45.08 s [V shotlist.json:2-4].
- **The released EDL is 877 frames** (36.54 s) [V edl.json `total`]:
  - 3 shots were dropped (`SKIP = {'4A','4D','4E'}`) [V make_edl.py:48-49];
  - the rest were trimmed inside their handles.
- **Shot-script contract:** "frames are LOCAL to the shot, starting at 1, and include handles ... Output of `finish(shot_id)`: `film/renders/<ID>/####.png`" [V BRIEF.md:110-112].
- **Weakness:** shot scripts are not uniformly driven by shotlist.json.
  - act1 reads it (`SL['1A']['render_frames']`) [V act1_gears.py:149].
  - act4 hard-codes its frame counts (`SHOTS = {'4A':72, ... '4F':78}`) [V act4_temple.py:18]; grep finds no shotlist.json read in that file.

### 5.3 Scene builders

- **Shared toolkit** lib/common.py [V common.py:33-149, 389-509, 533-635, 925-1029]:
  - render setup and compositor;
  - gear profile/mesh and spin;
  - F-curve helpers with a 5.x shim;
  - NOISE-modifier shake, camera with DOF, timeline-marker camera binding, light helper;
  - volume material and CLI `finish()`.
- **Per-act libraries:**
  - act1_kit: volumes, sheen cards, gear walls, motes, easing, camera paths, DOF cap [V act1_kit.py:770-1042].
  - act2lib: Geometry Nodes debris, sparks, sun flip, impulse [V act2lib.py:776-865, 1643-1806].
  - canyon/canyon_slot, temple/tgeo/tmat/tclouds/tbillow, desk/desk_more/desk_tex: bodies largely unread; tgeo's numpy mesh builder `MB` was read [V tgeo.py:239-311].
- **Agent rules for shared files:** agents were told not to modify common.py or rb.py ("Put helpers in your own module") [V BRIEF.md:99-100].
- **Consequence:** a bug in common.py stayed unfixed. tgeo.py:289-290 notes that `set_sharpness_by_angle` "does not exist -> the old fallback smoothed EVERYTHING". tgeo fixed it locally, but `common.shade()` still calls `me.set_sharpness_by_angle(...)` [V common.py:277], and the act-4 notes say Blender 5.2 "has Mesh.set_sharp_from_angle, NOT set_sharpness_by_angle" [V notes/act4.md:94]. [I] The rule against editing shared files left the shared helper unfixed.
- **Geometry is built through bpy data (no bpy.ops)** for the heavy cases:
  - numpy arrays go to `foreach_set` [V tgeo.py:259-283];
  - linked duplicates of 6 prototype meshes make "60+ wheels" [V act1_kit.py:817-849].

### 5.4 Camera code

- `key_cam` writes per-frame keys with quaternion sign continuity [V act1_gears.py:108-121].
- `key_cam_path` writes per-frame LINEAR keys from a sampled path [V act1_kit.py:929-942].
  - [I] This is the same "bake every frame" principle as STARFRAME bl.bake / camera_rigs._bake.
- **Hero framing by formula** (distance from a target frame fraction):
  - 1E: `d_final = D_tip*LENS/(0.95*36*9/16)` [V act1_gears.py:587].
  - 2A: `D = 0.70*50/(0.95*20.25)`, so the tyre fills 95 % of frame height [V act2_car.py:255-317].
  - 6A: `d = W/(0.64*36/85)`, so the title fills 64 % of frame width on 85 mm [V act1_gears.py:811-812].
- **Operator-lag aim:** `spring_aim`, a second-order spring on yaw/pitch with ω in rad/frame, ζ and 8 substeps [V act3_canyon.py:119-151]. Used on 3E with ω 0.95, ζ 0.62 [V act3_canyon.py:282].
- **Acceleration-banked camera and integrated velocity profile** in 1E [V act1_gears.py:667-708].
- **Impulse shake tables** per slam [V act2_car.py:337-343].
- **NOISE F-modifier shake** [V common.py:533-557]. The brief records a bug in its first key ("DIRECTOR FIX 13:30: the shake() first-key bug") [V BRIEF.md:195-196].
- **Roll baked after evaluation** [V act4_temple.py:479-500].
- **Hold built from CONSTANT keys** (4F holds frames 55-78 for the T4 handoff) [V act4_temple.py:561-585].

### 5.5 Transitions

There are two kinds.

1. **In-camera handoffs** are specified in the bible and built into both adjoining shots [V BRIEF.md:59-71]:
   - **T1:** a match cut. Both shots look head-on down the rotation axis, at "~95% of frame height, exactly 6 spokes, rotating CLOCKWISE".
   - **T3:** "3E's last 12 frames are fully filled with warm tan dust ... 4A's first 12 frames are fully inside bright warm-white cloud. The edit cross-dissolves them."
   - **T4:** "4F's final frame is copied to `film/renders/photo_temple.png` and used as the photo texture. 5A's first frame shows ONLY the photo's image area filling the 16:9 frame exactly".
   - **T5:** a dive into the gears.
2. **Edit-time transitions** come from edit.py `mix_transition` [V edit.py:354-380]:
   - `dissolve` (linear mix);
   - `whiteout`;
   - `luma` ("bright areas of B appear first": `m = smoothstep(1-1.6t, 1-1.6t+0.35, blur(luma(B),6))`);
   - `diag` (a hairline diagonal wipe with a glow line).

   The outgoing clip borrows its tail handle and the incoming clip its head handle [V edit.py:279-351]. fx windows (flash, zoom, whip, leak, exposure, black, shake, cloudify, rgbsplit) are layered on top with tri/up/down/flat envelopes [V edit.py:279-351].

### 5.6 Render queue

- **rb.py** wraps every Blender run [V rb.py:18-114]:
  - `[BLENDER, -b, --factory-startup, --python-exit-code 1, --python GUARD, --python script] + rest` [V rb.py:65];
  - `MAX_SLOTS = 1` using O_EXCL slot files [V rb.py:18, 30-52];
  - timeout 6 h for `--anim`, 1 h otherwise, enforced by a watchdog thread running `taskkill /T /F` [V rb.py:19, 71-80, 95];
  - below-normal priority [V rb.py:83];
  - filters sample-progress lines;
  - appends `{tag, cmd, rc, sec}` to render_log.jsonl [V rb.py:108-110].
- **gpu_guard.py** runs inside Blender:
  - lock file `.blender.lock` (O_EXCL) and `.want.<pid>` fairness;
  - a lock is stale after 15 min or when its PID is dead;
  - acquired on render_init/pre and released on post/complete/cancel, so it is held per frame [V gpu_guard.py:138-144];
  - forces `shadow_pool_size` to 1024 and the compositor to GPU [V gpu_guard.py:111-130];
  - the reason is stated: "Bluescreen 0x119 ... when 3 EEVEE renders shared the 780M" [V gpu_guard.py:105].
- **The lock had bugs that the agents documented:**
  - a race when the holder dies, and an unconditional release [V notes/act2.md:24-31];
  - `release()` fails on Windows while another reader has the file open, which self-deadlocks [V notes/act5.md:71-76];
  - a hung act4 process held the lock 16 min, and 5 processes were alive with MAX_SLOTS=3 because slot files were stolen [V notes/act2.md:115-118];
  - "two heavy act-IV EEVEE renders at once deadlock this iGPU" [V notes/act4.md:237].
- **render_queue.py** [V render_queue.py:1-80]:
  - renders only the edit's frames: cut range ±6 beside `SOFT = ('dissolve','luma','diag','whiteout')`, ±2 elsewhere [V :13-26];
  - shots dropped from the EDL are skipped [V :40];
  - resumable: it lists missing PNGs and skips complete shots [V :63-69];
  - before 5A it copies 4F's `cut_out_local` frame to `renders/photo_temple.png`, and skips 5A if that frame is missing [V :42-60];
  - runs `rb.py ... --anim --from A --to B` with `RB_FINAL=1` [V :72-75];
  - counts the frames present after the run [V :77-78];
  - accepts `--samples`, `--pct`, `--overwrite` and `--dry`.

### 5.7 Edit assembly

- **edit.py:**
  - `ShotCache` decodes a whole shot's 16-bit PNGs with one ffmpeg `rgb48le` call and keeps an LRU of 3 shots [V edit.py:19-54];
  - `build_timeline` handles speed and remap [V :262-276];
  - `render_frame` [V :279-351];
  - `finish_frame`: grade → glow → chroma → vignette → grain(seed k) → interpolated letterbox [V :383-398];
  - per-act GRADES (lift/gamma/gain, split-tone, saturation, contrast) [V :216-247];
  - output is FFV1 rgb48le lossless segments, or x264 CRF 14 `tune grain` BT.709 [V :436-444].
- **EDL extras:**
  - the letterbox is keyed 2.39, opening to 1.7778 on the 4B reveal and closing for the title [V make_edl.py:75];
  - finish values: grain 0.028, glow 0.1, threshold 0.72, radius 28, chroma 0.0012, vignette 0.3 [V make_edl.py:77].
- **assemble.py:**
  - hard-coded segment plan split at hard cuts (`s1_0000 ... s7_0754`) [V assemble.py:17-24];
  - renders missing segments through `edit.py --range`;
  - **verifies the frame count with ffprobe and exits on mismatch** [V :39-42];
  - concat → mix.py → master (CRF 14, preset slow, tune grain, AAC 320k, BT.709 tags) [V :53-55];
  - two-pass share copy under 30 MB [V :58-65].
- [I] A segment comment says content is position-independent. Grain and shake seeds use the global frame index k, so re-rendering a segment after a trim shifts its grain pattern. This is harmless but means segments are not bit-stable across trims.

### 5.8 Audio-sync method

- **Cues are relative to shot starts:** "Cue times are written relative to shot starts so the sound follows any re-trim of the edit" [V make_cues.py:5].
  - `at(shot, i) = starts[shot] + i` [V :18-19];
  - `cue(name, frame, gain, **kw)` [V :26-27].
- **Metronome:** a tick every 12 frames on the 120 BPM grid (24 fps → 12 frames per beat) [V make_cues.py:34-35].
- **Slams:** each 2B slam is cued at `at('2B', f)` for f in (11, 23, 35, 47, 59) with `align='peak'` [V make_cues.py:51-54].
  - These are the 2B render frames `SLAMS = [18, 30, 42, 54, 66]` [V act2_car.py:125] minus the clip in-point 7 [V edl.json 2B in=7].
  - Picture and sound share one number.
- **Peak alignment in the mixer:** `align='peak'` shifts the file earlier by `argmax(|x|)` so the transient lands on the frame [V mix.py:171-175].
- **Music offset was chosen by a scan**, documented in music_analysis.json (the analysis script is not in the repo):
  - STFT, autocorrelation tempo, a DP beat tracker and downbeat phase;
  - every 10 ms offset was scored on 9 weighted criteria (reveal hit, contrast, energy correlation, slams on beat, cuts on beat, ...);
  - result: `epical_drums_02` at 32.64 s scored 5.69, against 4.29 and 3.42 for the alternatives;
  - "11 of 26" cuts land within 1 frame of a beat.
- **Bar-locked splices** keep later hits in sync after the picture changed:
  - `REP = at('4B') - 604`;
  - `assert REP % 48 == 0` (whole bars of 48 frames);
  - music is repeated or skipped at the 3F cut;
  - an outro splice starts at offset 107.597 s at 5A [V make_cues.py:123-144].
- **Mixer** [V mix.py:36-126, 201-207]:
  - FFT filters and a convolution reverb from exponential noise;
  - block look-ahead limiter (block 64, 4 look-ahead blocks, release 150 ms, tanh knee above 0.85 of the ceiling);
  - master +1.5 dB with a −1.6 dB ceiling [V make_cues.py:146];
  - prints peak and RMS. **No LUFS measurement.**
- **Inconsistency:** make_cues says "never self-synthesized sounds" [V make_cues.py:3], but the manifest counts 13 "Original synthesis (numpy)" items [V manifest `license_counts`].

### 5.9 Quality verification

- **exposure_check.py** [V exposure_check.py:27-60], on display-referred PNG/JPEG luma (Rec.709 weights):
  - clipped (any channel > 0.985) > 0.5 %;
  - near-white (luma > 0.92) > 2 %;
  - p50 > 0.45 (0.58 with `--day`);
  - murky: p50 < 0.04 and p95 < 0.25;
  - washed out: p5 > 0.08 (0.15 with `--day`);
  - p95 − p5 < 0.35;
  - colourfulness < 18;
  - mean saturation < 0.12.
  - Small bug: the message says "want > 0.45" but the threshold is 0.35 [V :51-52].
- **Contact sheets:** latest_grid.py (newest still per shot, in shotlist order), plus ffmpeg `tile` motion sheets [V BRIEF.md:101-103].
- **Measured handoff (T4):** notes record YLOW/YAVG/YHIGH 57/114.6/189 for 5A frame 1 against 55/114.1/191 for the 4F source [V notes/act5.md:225-244]. This match needed a per-frame switch to the Standard view transform and a compositor bypass on 5A frames ≤ 9 [V act5_desk.py:845, 861-883].
- **Director-agent critique** [V notes/act2.md:169, act3.md:149, act4.md:130]: scores, then a revision pass, all logged.
- **No automated camera or motion QC, and no loudness check.** I found no script measuring camera jerk/roll, cut continuity or LUFS [I, from the tools list; every tool was opened].

### 5.10 Render settings (file:line)

| Setting | Value | Source |
|---|---|---|
| Engine | `BLENDER_EEVEE` (5.x) | [V common.py:37] |
| Resolution / fps | 1920x1080 @ 24 | [V common.py:33, 38-40; shotlist.json:2] |
| TAA samples (default) | 48; act2 32; act4 24 (4F 20); act5 48; act3 48 | [V common.py:33,44; act2_car.py:17-24; act4_temple.py:45, 503-555; act5_desk.py:20; act3_canyon.py:15] |
| Ray tracing | SCREEN, resolution scale 2, denoise | [V common.py:45-49] |
| Shadows | ray count 2 / steps 8 (budget shots: 1 / 6) | [V common.py:53-54; act2_car.py:17-24; act4_temple.py:503-555] |
| Fast GI | on, GLOBAL_ILLUMINATION (off in act4 aerials) | [V common.py:55-57; act4_temple.py:503-555] |
| Volumetrics | tile '8' default (BRIEF requires ≥ '4'), 64 samples, end 200, shadows 16 | [V common.py:60-65; BRIEF.md:106] |
| Indirect clamp | 10.0 | [V common.py:66] |
| Motion blur | on, shutter 0.5, steps 1 (per-shot steps 3-8 via handler or dict) | [V common.py:67-69; act1_gears.py:532-546; act3_canyon.py:37-40] |
| Colour | AgX, look "Medium High Contrast" | [V common.py:70-71] |
| Output | PNG 16-bit, compression 15; tests are 8-bit JPEG q92 | [V common.py:74-76, 985-1029] |
| Bloom (compositor) | strength ≤ 0.12, threshold ≥ 1.0, plus highlight shoulder (knee 0.5, cap 1.6) | [V common.py:80-149; BRIEF.md:183-193] |
| DOF | bokeh_max_size 120 px | [V act1_kit.py:955-965] |
| Budget | "≤ 30 s per frame at 1920x1080" | [V BRIEF.md:104] |
| Test stills | `--pct 50 --samples 16` | [V BRIEF.md:101] |
| Motion check | `--anim --jpg --pct 40 --samples 8 --step 2` | [V BRIEF.md:102] |

---

## 6. Techniques

Each entry gives id, source, purpose, when to use, requirements, numbers, implementation and limits.

### ESC-01 Shot list with handles
- **Source:** tools/make_shotlist.py:2-41; shotlist.json [V].
- **Accomplishes:** one table defines every shot's script, cut length and render length. Each shot is rendered with 6 extra frames at both ends, so the editor can trim, retime or dissolve without re-rendering [V make_shotlist.py:37-40; render_queue.py:3-4].
- **When:** any multi-shot ident, or a single shot that may be retimed against music.
- **Numbers:** handles 6 frames (0.25 s @ 24 fps); `render_frames = cut + 12`; `cut_in_local = 7` [V].
- **Implementation:** a Python tuple list → JSON. Shot scripts read `render_frames` [V act1_gears.py:149].
- **Limits:**
  - not enforced, since act4 hard-codes frame counts [V act4_temple.py:18];
  - no beat, intent or check fields;
  - `desc` is free text [V shotlist.json].

### ESC-02 EDL with trims inside handles, drop list and per-clip effects
- **Source:** make_edl.py:11-80; edit/trims.json; edit/edl.json [V].
- **Accomplishes:** the cut is data. `in = cut_in_local + a`, `out = cut_out_local + b`, with (a, b) taken from trims.json "to land cuts on beats" [V make_edl.py:3, 64-65]. A SKIP set drops shots [V :49]. Per-clip `fx`, `tr_in`, grade and letterbox keys sit in the same file [V :11-45, 75-77].
- **When:** whenever a shot is shortened or a transition changes after render.
- **Numbers:**
  - trims such as `"3E": [16, 0]` and `"6A": [6, -6]` [V trims.json];
  - total 877 frames out of 1082 planned [V edl.json; shotlist.json:3].
- **Limits:**
  - trims can exceed the handles (3E head +16), which is legal only because it shortens the clip [I];
  - nothing checks that a soft transition's borrowed handle frames exist [I, render_queue clamps with max/min only, render_queue.py:23-24].

### ESC-03 EDL-driven, resumable render queue
- **Source:** render_queue.py:13-78 [V].
- **Accomplishes:** renders only the frames the edit uses, with handles only where a soft transition needs them (6) and 2 elsewhere. It resumes after a crash because finished PNGs are skipped [V :63-69]. A dependency (4F's last frame becoming 5A's texture) is enforced before 5A runs [V :42-60].
- **When:** final or long renders on a slow CPU, where every unused frame costs minutes.
- **Numbers:**
  - 1442 planned render frames (30 × 12 handles + 1082) [I computed from shotlist.json];
  - the queue renders roughly the 877 EDL frames plus 2 to 6 per side for each kept shot [I].
- **Limits:**
  - per-shot only;
  - no per-frame time estimate from a benchmark;
  - no gate check;
  - the photo handoff is hard-coded for 4F/5A [V :42-60].

### ESC-04 One-render lock, watchdog and log
- **Source:** rb.py:18-114; gpu_guard.py:105-144 [V].
- **Accomplishes:** stops two GPU renders from overlapping (which bluescreened the laptop), kills hung runs and logs every run's duration.
- **Limits:** see 5.6. The lock self-deadlocked, raced and was bypassed by stolen slots [V notes/act2.md:24-31, 115-118; act5.md:71-76].
- **STARFRAME relevance [I]:** STARFRAME runs CPU Cycles at `nice -n 19` next to possible client renders. What applies is "one STARFRAME render at a time + watchdog on our own PID + run log". The GPU lock does not.

### ESC-05 Transition handoff contracts
- **Source:** BRIEF.md:59-71 [V]; implemented at act2_car.py:255-317 (T1), canyon.py:1427-1472 + act3_canyon.py:290-292 (T3), render_queue.py:42-60 + act5_desk.py:129-189, 845, 861-883 (T4) [V].
- **Accomplishes:** two shots agree on a measurable shared state at the cut: subject size as a fraction of frame height, spoke count, rotation direction, fill colour or an identical image.
- **When:** match cuts between an ident's world and its lock-up, or one shot's last frame becoming the next shot's texture or screen.
- **Camera/geometry:**
  - T1: head-on along the rotation axis, subject ~95 % of frame height, 6 spokes, clockwise [V BRIEF.md:61-63];
  - T4: camera orthogonal to the print, and the image area fills 16:9 exactly [V BRIEF.md:68-70].
- **Lighting/material (T4):** the photo uses a pure-emission mix ("PhotoBoost") [V act5_desk.py:129-189]. On 5A frames ≤ 9 the view transform switches to Standard and the compositor is bypassed so the photo reproduces 4F 1:1 [V act5_desk.py:845, 861-883].
- **Measured result:** YLOW/YAVG/YHIGH 57/114.6/189 against 55/114.1/191 [V notes/act5.md:225-244].
- **Limits:**
  - T1, T3 and T5 have no automated check recorded [I];
  - T3's 12 frames of featureless dust/cloud were criticised: "T3 a flat beige fade, 33 of the first 120 cut frames textureless white" [V notes/act4.md:131-132].

### ESC-06 Luma-keyed transition (bright areas first)
- **Source:** edit.py:362-366 [V]; used on the 3E→4B transition with `tr_in` luma 12 frames + `cloudify` 0.85 [V make_edl.py PLAN].
- **Accomplishes:** the incoming shot appears through its own highlights first (dust → cloud), which reads as organic rather than as a flat crossfade.
- **Numbers:** `m = smoothstep(1-1.6t, 1-1.6t+0.35, blur(luma(B), 6))` [V].
- **Limits:**
  - done on display-referred 16-bit PNG after AgX, not in linear light [I];
  - t is linear unless eased by the caller [V edit.py:357; I for the caller].

### ESC-07 Lens-glued atmosphere sheets
- **Source:** canyon.py:1427-1472; keys at act3_canyon.py:290-292 [V].
- **Accomplishes:** camera-parented planes at 0.06 m and 0.11 m with 4D-noise alpha thresholds. An opacity key sweeps the threshold until the frame is "a featureless warm tan" [V], which hides the cut.
- **Timing:** keys (1,0), (60,0), (64,0.5), (67,1.0) [V act3_canyon.py:290-292]. The fill takes 7 frames.
- **Limits:**
  - a flat fill reads as a fade, not as atmosphere [V critique above];
  - EEVEE alpha-blend planes; in Cycles CPU, near-camera transparent planes with noise are cheap, but DOF must be off for them [I].

### ESC-08 Title light choreography (most relevant to idents)
- **Source:** act1_gears.py:834-897 [V].
- **Accomplishes:** a machined-brass word is revealed by light rather than by motion. A reflected strip crosses the faces, a raking spot grazes the bevels, a hold card fills the faces after the sweep, and everything then dies to black.
- **When:** the lock-up beat of an ident with metallic letters (STARBOY MOVIES gold lettering).
- **Camera/geometry:**
  - frontal 85 mm;
  - title fills 64 % of frame width (`d = W/(0.64*36/85)`) [V :811-812];
  - camera drifts p0 (−0.62, −d−0.35, 0.03) → p1 (0.2, −d, 0), "yaw drift (~7 deg -> ~2 deg) so the extruded sides and bevels catch the strip" [V :886-889];
  - focus racks from the gears behind (d+1.9) to the title by frame 18 [V :891];
  - f-stop 2.0 → 1.4 over frames 16-26 [V :894-896].
- **Lights and timing (render-local frames; 6A cut in = 13)** [V edl.json]:

  | Light | Placement and setting | Energy keys (frame, W) | Source |
  |---|---|---|---|
  | SweepStrip AREA 0.22 × 3.0 m | behind the camera; x travels ±0.62·W·k_ over frames 16→40 (BEZIER), with `k_ = (2d+1.2)/d` so the mirror reflection spans the word; diffuse_factor 0.25 | (12,0) (16,140) (40,140) (44,110) (56,110) (64,0) | [V :837-846] |
  | Sweep SPOT 26°, blend 0.7 | raking, travels ±0.65·W over 16→40 | (13,0) (18,120) (40,120) (46,30) (56,30) (64,0) | [V :850-855] |
  | HoldCard AREA 2.2 × 0.5 | diffuse_factor 0.2 | (36,0) (44,42) (56,42) (64,0) | [V :856-862] |
  | Key AREA | warm (1, 0.64, 0.32) | (10,0) (24,30) (40,60) (56,60) (64,0) | [V :864-865] |
  | Cool rim | (0.45, 0.75, 1.0) | (1,25) (56,50) (64,0) | [V :866-867] |

  - The gear world behind is lit from behind-left and grazing, "only tooth edges / rims glint, faces stay dark" [V :869-874].
  - A haze sheet separates the title from that world [V :876-878].
  - Exposure is keyed 0 → −8 EV over frames 56→66, "belt and braces: fully black by cut out 66" [V :880-884].
- **Material:** anisotropic brass, anisotropy 0.6 [V :804-809]. The rule beneath is rougher so "its glint stays < 0.75" [V :814].
- **Limits:**
  - the strip is a real light; in Cycles its reflection on mirror-like faces will also show in glossy bounces [I];
  - EEVEE-specific `diffuse_factor` [V :841];
  - the numbers are tuned for this title size [I].

### ESC-09 Reveal from black by a climbing spot band
- **Source:** act1_gears.py:185-213 [V].
- **Accomplishes:** an elongated spot (scaled 0.22 in Y to make a horizontal band) climbs the tooth stack and reveals detail one row at a time "with darkness on both sides" [V :186-187]. A cool back-haze is present from frame 1 so black is never empty [V :203-207].
- **Timing:**
  - target keys at frames 3, 30 and 60 (BEZIER);
  - sweep energy (2,0) (5,380) (34,380) (50,240) (60,200);
  - warm key only after the sweep has crossed: (20,0) (40,45) (60,55) [V :192-200].
- **Limits:** spot scaling to shape a beam is an EEVEE habit. In Cycles, use a spot with a gobo or a narrow area light [I].

### ESC-10 Font → mesh → Bevel modifier, per-letter islands
- **Source:** act1_gears.py:747-803 [V]; notes/act1.md:85, 91-92 [V].
- **Accomplishes:** removes the "light spike" a curve bevel creates on acute vertices. The note says "the CURVE bevel mitres the acute V. Title is now converted to a mesh (extrude only) and bevelled with a Bevel modifier, use_clamp_overlap=True".
- **Numbers:**
  - size 0.15, `space_character` 1.6, extrude 0.035, offset 0.0035;
  - the M uses offset 0.0012 to avoid the miter spike;
  - Bevel modifier 0.009 × 4 segments at 30°, clamp overlap [V :750-754, 761, 793-802].
- **Implementation:** the mesh is split into letter islands sorted by x [V :767-795].
- **Limits (brand integrity):** this gives one letter a different stroke weight from the others [V :761, 793-795]. Under STARFRAME rule 6 that is a proportion change and needs the Director [I].

### ESC-11 Framing distance from a target frame fraction
- **Source:** act1_gears.py:587, 811-812; act2_car.py:255-317 [V].
- **Accomplishes:** gives size continuity across a match cut and a lock-up size that does not depend on the lens.
- **Formula:** `d = size * focal / (fraction * sensor_dim)` [V].
- **Limits:** thin-lens, centred-subject approximation only. Off-axis and depth effects are ignored [I].

### ESC-12 Slam-on-beat assembly with overshoot, impulse shake and light dip
- **Source:** act2_car.py:125-207, 337-376 [V]; cues at make_cues.py:51-54 [V].
- **Accomplishes:** each part lands exactly on a music beat with weight.
- **Timing and easing:**
  - slams every 12 frames (1 beat at 120 BPM) [V :125];
  - explode fraction 1.0 → 0.94 at s−7 ("slow hover drift");
  - at the slam s, the part sits −0.025 m (2.5 cm past home);
  - +0.008 m at s+1, home at s+3;
  - EXPO EASE_IN into the slam, BEZIER after [V :175-197].
- **Camera:** shake table (1.0, −0.6, 0.35, −0.15, 0.05, 0) over 6 frames [V :337-343].
- **Light:** strips at s−1 e0, s 0.25·e0, s+1 1.25·e0, s+3 e0 [V :365-376].
- **Sound:** the cue uses `align='peak'` on the same frame [V make_cues.py:51-54].
- **Limits:** EXPO ease-in into a contact ends with very high velocity. That is intended for a slam, but not suitable for STARFRAME's critically damped letter seating [I].

### ESC-13 Spring-damped operator aim
- **Source:** act3_canyon.py:119-151, 282 [V].
- **Accomplishes:** "operator lag + slight overshoot on whip-pans" [V :119-151].
- **Numbers:** ω 0.95 rad/frame, ζ 0.62, 8 substeps [V :282]. That is about 3.6 Hz at 24 fps with roughly 8 % overshoot [I, computed: exp(−πζ/√(1−ζ²))].
- **Limits:** applies to yaw and pitch only.

### ESC-14 Per-frame switching of non-keyable settings
- **Source:** act1_gears.py:532-546; act5_desk.py:861-883 [V].
- **Accomplishes:** changes settings that cannot be keyframed (motion-blur steps, samples, view transform, volumetric range) per frame through a `frame_change_pre` handler.
  - Example: `MB_STEPS_1E = [(1,3),(46,8)]` [V :532].
  - On 5A whip frames 9-18: motion-blur steps 4 and samples 64 [V act5_desk.py:861-883].
- **Limits:**
  - handlers must be registered in the rendering process;
  - they are invisible in the .blend UI [I].

### ESC-15 Integrated velocity profile and acceleration-banked camera
- **Source:** act1_gears.py:596-604, 667-708 [V].
- **Accomplishes:** a camera that cruises, accelerates and brakes, rolling with lateral acceleration like a physical rig.
- **Numbers:**
  - speed = 0.4 + 1.0·ease((f−12)/32) up to frame 44, then 1.4·(1 − ease((f−44)/10)), integrated and rescaled to the path length;
  - roll = clamp(−acc.x · 2.2, ±0.45), blended to axial over the last 11 frames;
  - the hero spin ramps `0.4° + (26° − 0.4°)·t^2.2` over frames 46-60 and is kept below 30°/frame so a 6-spoke wheel never appears to reverse [V; I for the 30° = half the 60° spoke spacing].
- **Limits:** the roll units are not stated in the lines read.

### ESC-16 Highlight shoulder and exposure gate
- **Source:** common.py:80-149; exposure_check.py:27-60; BRIEF.md:139-193 [V].
- **Accomplishes:** highlights roll off before white, and every still is scored for clipping, lifted blacks and dull colour.
- **Numbers:**
  - `rolled = min(mx, knee) + (1 − exp(−excess/span))·span`, applied as an equal-RGB scale; knee 0.5, cap 1.6;
  - thresholds as in 5.9.
- **Limits:**
  - measured on whole frames, with no subject mask;
  - the "LOW CONTRAST" message does not match its threshold [V exposure_check.py:51-52].

### ESC-17 Cue sheet relative to shot starts, with peak alignment
- **Source:** make_cues.py:5-27, 34-54; mix.py:171-175 [V].
- **Accomplishes:** retiming the picture never desyncs the sound. Transients land on the impact frame, not at file start.

### ESC-18 Music placement by offset scan and bar-locked splices
- **Source:** audio/music_analysis.json; make_cues.py:123-144 [V].
- **Accomplishes:** a track offset that puts hits on the story beats, and edits that change only by whole bars (`REP % 48 == 0`).
- **Limits:**
  - the analysis script is absent ("kept in the session scratchpad");
  - 11 of 26 cuts land on a beat [V music_analysis.json].

### ESC-19 Numpy finishing and lossless segments with a frame-count check
- **Source:** edit.py:114-247, 383-444; assemble.py:17-65 [V].
- **Accomplishes:** grade, halation, chroma, grain (mid-tone weighted, seeded), vignette and letterbox all in code; 16-bit FFV1 intermediates; ffprobe frame-count check before mux.
- **Limits:** whip, shake and zoom are added in post [V edit.py:279-351]. Post camera motion is invisible to scene-level camera QC [I].

### ESC-20 Cheap crowds and DOF cost caps
- **Source:** act1_kit.py:817-849, 955-965; notes/act1.md:87-88, 94-95 [V].
- **Accomplishes:**
  - linked duplicates of 6 prototype meshes;
  - DOF `bokeh_max_size` 200 → 120 px;
  - removing a clear-coat on the hairspring took 1C "56-65 s -> 15-16 s/frame" [V notes/act1.md:94-95].
- **Limits:** these are EEVEE DOF-gather costs. Cycles DOF cost behaves differently [I].

### ESC-21 Gear-train kinematics
- **Source:** act1_gears.py:41-77; common.py:389-472 [V].
- **Numbers:** module `m = 2·rp/t`; rate `w = −w_prev·t_prev/t`; tooth-into-gap phase offset [V].
- **When:** any meshing mechanical element. Not a current STARFRAME need [I].

---

## 7. Performance and quality trade-offs

**Stated by the authors (quoted):**
- "Fast-motion shots were rendered at 83% resolution and 16 samples to fit the render time, then upscaled." [V README:53]
- "`shots/act4_temple.py` contains a later cloud rework that turned out too heavy to render on this laptop (it froze the GPU) ... the cloud-emergence shot (4A) and two temple close-ups (4D, 4E) were cut from the edit." [V README:52]
- "Paths and timings were tuned for one specific laptop. Expect to adjust samples and volumetric settings for yours." [V README:54]
- "Final-quality budget: <= 30 s per frame at 1920x1080" [V BRIEF.md:104]
- Measured act 1 timings: "1B 15.7 s, 1D 17.6 s, 1E 11.8 s, 6A 18.4 s, 1A 32.7 s, 1C 56.1 s per frame" at 32 spp. Then "1C cost was the CLEAR-COAT on the blued hairspring ... 1C 56-65 s -> 15-16 s/frame", and "Measurements are noisy (+-2x) because other acts render at the same time." [V notes/act1.md:87-97]
- "445 s for the first 4F still at 30 %/8 spp = mostly shader compilation (~25 materials)" [V notes/act4.md:19]. 4F went from 57 to 31 s at 20 spp; 4B from ~100-130 to 37 s at 24 spp [V notes/act4.md:115-123].
- "two heavy act-IV EEVEE renders at once deadlock this iGPU (780M, shared memory)" [V notes/act4.md:237-238].
- "4A dropped after the 0x119 crash cost the render time" [V make_edl.py:48].

**My inferences [I]:**
- **Scope versus budget:** 30 shots in 45 s, five parallel agents and a 14:30 deadline ("SCHEDULE: all revision passes end at 14:30 local time - final renders start then." [V BRIEF.md:193]) forced the cuts. The planned cut lost 205 frames (19 %).
  - The release is driven by render cost and machine stability, not by edit choice alone.
  - For STARFRAME's one-shot idents the lesson is to plan a smaller number of shots and protect the lock-up.
- **Upscaled frames** (83 %, 16 spp) on fast-motion shots were judged acceptable because motion blur hides resolution. This is the same reasoning as STARFRAME's motion stage at 480x270. It is never acceptable for the lock-up frame, where silhouette fidelity is measured.
- **Shader compile time dominates the first frame** in EEVEE (445 s; 58 s on 2G [V notes/act2.md:132]). Cycles CPU has a smaller fixed cost, but BVH and volume build costs play the same role.
  - render_bench and render_frames log `first_frame_s` separately, which STARFRAME already does [V STARFRAME lib/starframe/bl.py:541-578].
- **Parallel agents sharing one machine** made every timing noisy (±2×). STARFRAME's rule of one render at `nice -n 19` avoids this, but timings must still record load, which bl.render_frames does (`load_start`, `load_end`).
- **Agent scores were low (3.5-5/10) and drove large rework passes.** The process found problems late, at full resolution, rather than at a blocking stage. STARFRAME's staged gates address exactly this.

---

## 8. Comparison with STARFRAME

| ESCAPEMENT idea | STARFRAME status | Reason |
|---|---|---|
| Production bible with the client's words and rules (BRIEF.md) | **already have** | BRIEF.md + PLAN.md with verbatim Director words; gates.json approvals are stronger than an agent score |
| Staged quality (test stills 50 %/16 spp, motion check 40 %/8 spp step 2) | **already have** | blocking 320x180 → motion 480x270 → lookdev → final, enforced by bl.set_stage/guard_resolution |
| Shot list with handles and local frame numbering (ESC-01) | **gap: worth adapting** | No shotlist/EDL/cue file exists in STARFRAME (grep of .claude, lib, tools, _TEMPLATE, docs found none). Multi-shot idents and music retiming need handles |
| EDL with trims, drop list, transitions as data (ESC-02) | **gap: worth adapting** | editor-audio assembles with ffmpeg by hand; an EDL file would make cuts reproducible and give `video_motion --cuts` its cut list |
| EDL-driven resumable render queue with dependencies (ESC-03) | **gap: worth adapting** | bl.render_frames already has per-frame timing, a free-disk guard and render_log.json, but no skip-existing, no EDL ranges and no queue across shots |
| One-render lock + watchdog + run log (ESC-04) | **partly have; adapt the idea, not the code** | Rule 5 (nice -n 19, never kill Blender by name). A STARFRAME-only lock (one STARFRAME render at a time) plus a watchdog that kills only its own child PID fits; the GPU lock does not |
| Transition handoff contracts with measured match (ESC-05) | **gap: worth adapting** | camera_qc checks cut-aware continuity of moves; there is no written handoff spec (size fraction, direction, image identity) with a check at both sides of a cut |
| Luma-keyed transition (ESC-06) | **gap: worth adapting (option)** | Useful for cloud/beam → logo reveals; must be measured on the conformed output |
| Lens-glued atmosphere sheets (ESC-07) | **not useful as is** | lighting_rigs has a cloud slab a camera can rise through; ESCAPEMENT's own critique says the flat fill reads as a fade |
| Title light choreography: reflected strip, raking spot, hold card, die to black (ESC-08) | **gap: worth adapting** | lighting_rigs has metal_studio, projector_beam and cloud_slab but no moving glint/sweep (grep "sweep" found nothing in lighting_rigs.py) |
| Reveal from black by a climbing band (ESC-09) | **gap: worth adapting** | Same family as ESC-08; Cycles needs a gobo or a narrow area light rather than a scaled spot |
| Font → mesh → Bevel modifier to stop miter spikes (ESC-10) | **partly have** | logo_to_3d builds from traced outlines (rule 6); the miter-spike lesson applies to emblem_builder/logo_to_3d bevels. Per-letter offset changes are a rule-6 issue |
| Framing distance from a frame fraction (ESC-11) | **already have** | logo_to_3d.lockup_distance / ray_align / frame_brand |
| Slam-on-beat with overshoot, impulse shake, light dip (ESC-12) | **partly have** | motion_plan.arrival (spring, ζ 0.5) and stagger exist; beat-locked timing and an impulse-shake table do not. The EXPO slam look is not STARFRAME's default |
| Spring-damped operator aim (ESC-13) | **already have (mostly)** | camera_rigs.smooth_follow(lag_s) and aim_lag_s; ζ < 1 overshoot is an optional extension |
| frame_change_pre for non-keyable settings (ESC-14) | **gap: worth adapting** | Cycles motion steps and per-frame samples are not keyable; no handler pattern exists (grep found none) |
| Integrated velocity profile + banked roll (ESC-15) | **partly have** | camera_rigs has min-jerk/cruise timing and camera_qc measures roll; acceleration banking is new but rarely needed for idents |
| Highlight shoulder + exposure_check thresholds (ESC-16) | **partly have** | light_qc measures clip ≤ 2 %, form range p95−p5 ≥ 0.35 and separation, with subject masks. ESCAPEMENT's lifted-black (p5) and near-white-area checks are not in light_qc; consider adding them as checks, not the compositor shoulder |
| Cue sheet relative to shot starts, peak alignment (ESC-17) | **gap: worth adapting** | media_inspect checks LUFS and true peak but nothing places or verifies sound against picture events |
| Music offset scan, bar-locked splices (ESC-18) | **gap: worth adapting later** | Only when a production has music; the analysis script is not public, so it would be written from scratch |
| Numpy finishing, lossless intermediates, frame-count check (ESC-19) | **partly have** | media_inspect verifies frame count, fps and size; finishing in post (grain, letterbox, halation) is a look-dev decision for the Director. Post camera shake/whip is **not useful**, since it bypasses camera_qc |
| Per-frame render timer, render log | **already have** | bl.render_frames writes per-frame seconds, first_frame_s, median and load; render_bench |
| Director agent scoring | **not useful** | AI critic scores are never approval (CLAUDE.md rule 7); STARFRAME already has zero-context critics as evidence only |
| Lessons in per-act notes | **already have** | lessons library with INDEX and entries is more searchable |
| Gear kinematics, debris GN, sparks (ESC-21 etc.) | **not useful now** | not needed for current idents |

---

## 9. Verdict

**Adopt as ideas (MIT allows code reuse with the notice):**
- the shot list, EDL and cue-sheet data model;
- the EDL-driven resumable render queue;
- transition handoff contracts with a measured check at both sides;
- the title light-sweep choreography;
- the frame_change_pre pattern for non-keyable settings.

**Do not adopt:**
- the GPU lock;
- the EEVEE settings;
- post-production camera shake or whip;
- agent scores as a quality signal.

**Code reuse:** practically none, because Blender 5.2/EEVEE/Windows does not run on Blender 3.6/Cycles/macOS. If a pure-numpy function (for example `mix_transition` luma or the mixer limiter) is ever copied, keep the MIT notice in the copied file.

### Proposed STARFRAME design (for the Director to accept or reject; nothing was built)

**A. `productions/NAME/shotlist.json`** (written by the cinematic-director agent with PLAN.md; validated by a small schema test):
```json
{
 "production": "NAME", "fps": 24, "default_handles": 6,
 "shots": [{
   "id": "S1", "script": "stages/motion/s1.py",
   "cut_frames": 96, "handles": 6, "render_frames": 108, "cut_in_local": 7, "cut_out_local": 102,
   "intent": "<Director's words, verbatim>", "recipe": "<skill reference>",
   "beats": [{"name": "logo seats", "cut_frame": 72, "proving_check": "MOT-SETTLE"}],
   "handoff_out": {"to": "S2", "type": "match_cut",
                   "spec": {"subject_height_frac": 0.95, "tol": 0.03, "rotation": "cw"},
                   "check": "silhouette_compare on S1 cut_out vs S2 cut_in"},
   "lockup": false
 }]
}
```

Rules:
- frames are local, starting at 1, with handles;
- the lock-up shot carries `"lockup": true` and is never upscaled or rendered at reduced percentage;
- `handoff_out` must have a matching `handoff_in` on the next shot.

**B. `productions/NAME/edit/edl.json`:**
- `clips: [{shot, in, out, tr_in: {type: cut|dissolve|luma|match, frames}}]`;
- `starts` computed;
- trims must stay inside handles, and a test fails otherwise;
- editor-audio conforms from it;
- `video_motion --cuts` takes cuts from `starts`.

**C. `productions/NAME/edit/cues.json`:**
- `[{shot, offset, file, align: start|peak|end, gain_db}]` relative to shot starts;
- a proposed new check "SYNC-PEAK": the measured audio onset lies within ±1 frame of the intended frame;
- media_inspect keeps LUFS and true-peak.

**D. `tools/render_queue.py`:**
- reads shotlist + edl + gates.json;
- refuses the `final` stage unless `gate.py can-start PROD final`;
- calls `bl.guard_resolution` inside each job;
- computes ranges = cut ± handles only where `tr_in` is soft (otherwise ±2);
- **skips existing frames**, which needs a `skip_existing=True` option in `bl.render_frames`;
- respects declared dependencies (`"needs": ["S1:cut_out"]`), for example a last frame reused as a texture;
- runs one job at a time under `nice -n 19` with a STARFRAME-only lock file;
- has a watchdog that kills only its own child PID, never Blender by name;
- appends `render_log.jsonl` per job (frames, s/frame median, first_frame_s, load);
- `--dry` prints missing frames and an estimate from render_bench medians;
- after each job, verifies the expected frame count.

**E. Lighting recipe** "metal title sweep" for `cinematic-lighting-vfx/references/`:
- an analytic mirror-reflection strip whose x-travel is scaled by `(2d + offset)/d`;
- a raking spot;
- a hold card;
- a die-to-black over the last 10-16 frames;
- proving checks: light_qc LIGHT-CLIP at the sweep peak frame, and a new "glint travel" measurement (the peak luma column moves monotonically across the word).

It must first be proven at blocking/motion stage in Cycles CPU.

**F. Lesson candidate (cause from the source; not reproduced in STARFRAME, so record it as suspected):**
- curve-bevel miter spikes on acute letter vertices: use a mesh Bevel modifier with clamp overlap [V notes/act1.md:85, 91-92];
- one Blender process's GPU contention made timings ±2× noisy [V notes/act1.md:96-97].
