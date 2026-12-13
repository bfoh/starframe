# Repo audit: kevinbadi/blender-skills

Audit for STARFRAME's cinematography and animation-motion libraries. Read only: nothing from the repo was cloned, installed, imported or run, and no MCP server was installed.

Evidence labels:
- **VERIFIED**: read in the file at the cited `path:line`, or computed by hand from values in that file. Arithmetic I did is marked "(arith.)".
- **INTERPRETATION**: my inference. This includes Blender or three.js behaviour I did not test here.

No render or test was run, so no claim below is MEASURED.

---

## 1. Sources read

| Field | Value |
|---|---|
| URL | https://github.com/kevinbadi/blender-skills |
| Default branch | `main` |
| Commit read | `b2f0f816d320b56ae86d52597a35284e0e6cc929` (committed 2026-04-04T20:50:49Z; 3 commits in history) |
| Repo metadata | 355 stars, 45 forks, created 2026-04-04, last push 2026-04-04 |
| Audit date | 20 Nov 2026 |
| Method | `gh api` contents endpoint at the SHA above, base64-decoded into a scratch directory. Each file's byte size matched the git tree. |

Files opened: all 24 files in the tree. None were skipped.

| File | Bytes |
|---|---|
| `README.md` | 1881 |
| `blender-toolkit/SKILL.md` | 18312 |
| `crane-shot/SKILL.md` | 2309 |
| `dolly-rotate/SKILL.md` | 2837 |
| `dynamic-full-loop/SKILL.md` | 3986 |
| `image-to-3d/SKILL.md` | 3561 |
| `multi-image-to-3d/SKILL.md` | 4892 |
| `perfect-loop/SKILL.md` | 3193 |
| `polyhaven-hdri-showcase/SKILL.md` | 1407 |
| `polyhaven-hdri-showcase/scripts/polyhaven-hdri-showcase.js` | 4627 |
| `polyhaven-material-swap/SKILL.md` | 1772 |
| `polyhaven-material-swap/scripts/polyhaven-material-swap.js` | 5372 |
| `polyhaven-scene-builder/SKILL.md` | 1762 |
| `polyhaven-scene-builder/scripts/polyhaven-scene-builder.js` | 6068 |
| `polyhaven-studio-setup/SKILL.md` | 1745 |
| `polyhaven-studio-setup/scripts/polyhaven-studio-setup.js` | 4595 |
| `polyhaven-texture-apply/SKILL.md` | 1525 |
| `polyhaven-texture-apply/scripts/polyhaven-texture-apply.js` | 3822 |
| `product-polish/SKILL.md` | 2448 |
| `product-polish/scripts/blender-product-polish.js` | 8386 |
| `slow-zoom/SKILL.md` | 3310 |
| `threejs-export/SKILL.md` | 1982 |
| `threejs-export/scripts/blender-threejs-export.js` | 7914 |
| `turntable/SKILL.md` | 6987 |

**Not in this repo, so not read:**
- `blender-toolkit/SKILL.md` refers to `references/*.md`, an addon `__init__.py`, TypeScript sources and a SessionStart hook. Its front matter says they come from another repository, `Dev-GOM/claude-code-marketplace` (`blender-toolkit/SKILL.md:4`, `:536-560`, `:569-595`).
- Code from that marketplace was not fetched and is not assessed.

The six camera-move skills (`turntable`, `slow-zoom`, `dolly-rotate`, `crane-shot`, `dynamic-full-loop`, `perfect-loop`) contain **no script files**. Their technique lives only as Python snippets inside each SKILL.md, meant to be pasted into Blender through blender-mcp. **VERIFIED** from the tree listing.

## 2. License and usage restrictions

- **SPDX:** none.
  - The GitHub licence API returns `404 Not Found` for `repos/kevinbadi/blender-skills/license`.
  - The repo metadata licence field is null.
  - The tree has no LICENSE file.
  - **VERIFIED.**
- **No license: all rights reserved by default — ideas may be re-implemented, code may not be copied.**
- `blender-toolkit/SKILL.md` also declares a third-party source (`blender-toolkit/SKILL.md:4`). Its licence is unknown here. **VERIFIED** (the source line); the licence is unchecked.

## 3. Actual dependencies

**Blender version assumed.** **VERIFIED:**

| Source | States |
|---|---|
| `README.md:24` | Blender **5.x** with the blender-mcp addon |
| `turntable/SKILL.md:220-226` | "Blender 5.1" notes |
| `product-polish/SKILL.md:12` | Blender 5.x+ |
| `polyhaven-studio-setup/SKILL.md:12` | 4.x+ |
| `blender-toolkit/SKILL.md:24`, `:592` | 4.0+ |

**Blender 3.6 compatibility.** **INTERPRETATION, not executed.** The snippets would fail on 3.6 for these reasons:
- The camera skills set interpolation through the layered-Action API `action.layers[0].strips[0].channelbags` (`turntable/SKILL.md:132-138`, `perfect-loop/SKILL.md:77-82`, `dynamic-full-loop/SKILL.md:109-115`). That API does not exist in 3.6.
- `product-polish` writes Principled BSDF inputs named `"Specular IOR Level"`, `"Coat Weight"` and `"Transmission Weight"` (`blender-product-polish.js:137-142`). These are Blender 4.0+ socket names.
- It also sets `eevee.use_raytracing`, a 4.2+ property (`:221`; wrapped in `try`).

**Runtime tools:**
- **blender-mcp** (https://github.com/ahujasid/blender-mcp), run as `uvx blender-mcp`.
  - Its addon must be running inside an interactive Blender on port 9876 (`README.md:24-25`, `turntable/SKILL.md:18`).
  - Every skill here talks to Blender through it, so none runs headless. **VERIFIED.**
- **Node.js:** the `.js` scripts use only built-ins `net`, `fs` and `path`. No `package.json`. **VERIFIED.**
- **ffmpeg:** ProRes 4444 with alpha, `-c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le` (`turntable/SKILL.md:212-217`). **VERIFIED.**

**External services:**

| Service | Paid? | What happens | Where |
|---|---|---|---|
| **Meshy AI** (`api.meshy.ai`) | **Yes: credits; HTTP 402 means "insufficient credits"** | Uploads the user's images as base64; needs `MESHY_API_KEY` | `image-to-3d/SKILL.md:19`, `:36-50`, `:104`, `:116`; `multi-image-to-3d/SKILL.md:20`, `:64-70`, `:153` |
| **PolyHaven** | No key; assets are CC0 (INTERPRETATION) | HDRIs, textures and models downloaded at runtime by the blender-mcp addon's `download_polyhaven_asset` command; `search_polyhaven_assets` queries | the five `polyhaven-*.js` scripts |
| **jsDelivr CDN** | No | The generated three.js viewer loads `three@0.170.0` and the Draco decoder from the CDN each time it is opened | `blender-threejs-export.js:84-91`, `:153` |
| **Mixamo** | No | Manual FBX download | `blender-toolkit/SKILL.md:117`, `:452-467` |
| **Dev-GOM blender-toolkit** | — | A SessionStart hook "installs and builds scripts" (npm `node_modules`) and a WebSocket server runs on ports 9400–9500 | `blender-toolkit/SKILL.md:569-595` |

**Flag:** Meshy is paid, needs an API key, and uploads source images to a third party. Under STARFRAME rules 2 and 6 it must never be used on a client logo. **VERIFIED** (the facts); the policy reading is mine.

## 4. Security assessment

**Rating: HIGH if installed or run as-is. NONE for reading and re-implementing ideas.**

**Why high.** **VERIFIED** unless marked:

1. **Arbitrary code execution path.**
   - Every `.js` script opens a TCP socket to `localhost:9876` and sends `{"type":"execute_code","params":{"code": <Python>}}` (for example `blender-product-polish.js:39-46`, `polyhaven-hdri-showcase.js:35-41`).
   - The blender-mcp addon executes that Python inside Blender. Any local process that can reach the port can do the same. **INTERPRETATION** (blender-mcp design).
2. **Unescaped string interpolation into executed Python.**
   - CLI arguments and server replies are pasted into Python string literals with no quote escaping:
     - `objectName` (`polyhaven-material-swap.js:96`, `:121`, `:145`; `polyhaven-texture-apply.js:88`)
     - `matName` from the server reply (`polyhaven-material-swap.js:122`; `polyhaven-scene-builder.js:91`; `polyhaven-studio-setup.js:122`)
     - `hdriId` and `renderPath` (`polyhaven-hdri-showcase.js:113-118`)
     - `pyPath`, where only backslashes are escaped (`blender-product-polish.js:83`, `:98`; `blender-threejs-export.js:217`, `:228`, `:239`)
   - An argument containing `"` becomes Python code injection.
3. **Runtime downloads into the live scene.**
   - PolyHaven assets, including glTF *models* (`polyhaven-scene-builder.js:162-163`).
   - A GLB from a URL returned by Meshy (`image-to-3d/SKILL.md:70-71`, `:86`).
4. **Credential handling.**
   - The Meshy key comes from an environment variable (`image-to-3d/SKILL.md:19`).
   - Or it is "Retrieved from memory (reference_meshy_api.md)" (`multi-image-to-3d/SKILL.md:20`). That keeps an API key in an agent memory file.
5. **External hook and black-box execution.**
   - `blender-toolkit` relies on a SessionStart hook that installs and builds code (`:593`).
   - It tells the agent: "DO NOT read the source until you try running the script first" (`blender-toolkit/SKILL.md:16`). That is an unsafe instruction to run code it has not read.
6. **Destructive scene edits:**
   - deletes every object (`image-to-3d/SKILL.md:81-83`; `multi-image-to-3d/SKILL.md:100-102`; `blender-product-polish.js:91-95` by default)
   - removes every light (`:156-158`)
   - unlinks Normal, Roughness and Metallic inputs on **every** material in the file (`:112-124`)
7. **File writes outside the project:**
   - `~/Desktop/Blender Videos/…` (`README.md:38`; `turntable/SKILL.md:201-203`)
   - user `--output` folders (all `.js` scripts use `fs.mkdirSync(..., {recursive:true})`)
   - `output/request.json` (`multi-image-to-3d/SKILL.md:58`)
   - A hard-coded personal path, `/Users/kevinbahrabadi/Blender Test/output/` (`image-to-3d/SKILL.md:71`, `:86`)
8. **Conflicts with STARFRAME rules:**
   - Forces GPU: `scene.cycles.device = 'GPU'` (`turntable/SKILL.md:189`); `compute_device_type = 'METAL'` with every device enabled (`polyhaven-hdri-showcase.js:69-74`; `polyhaven-material-swap.js:69-74`). Breaks rule 4.
   - Renders 1920×1080 by default (`turntable/SKILL.md:183-184`; `polyhaven-hdri-showcase.js:12-13`). Breaks rule 3.
   - Depends on an interactive Blender window. Breaks rule 4.

**No telemetry was seen in the files read.** The blender-mcp server and the Dev-GOM code were not read and are not assessed.

## 5. Architecture summary

**VERIFIED:**
- There are 15 independent skills, each a folder with a `SKILL.md` of front matter and a flow.
- **Camera skills** (turntable, slow-zoom, dolly-rotate, crane-shot, dynamic-full-loop, perfect-loop) are recipes for the agent: paste the Python snippets into Blender via the MCP tool `execute_blender_code`, render a PNG sequence, then encode with ffmpeg.
  - The pattern is: an Empty target, a camera with a TRACK_TO constraint (−Z, up Y), usually parented to the target, and 2 to 12 keyframes using Blender's default Bézier, or LINEAR for loops.
- **PolyHaven, product-polish and three.js skills** are Node CLI scripts. They push Python strings over the blender-mcp socket.
- **image-to-3d skills** are curl recipes against the Meshy REST API.
- **`blender-toolkit`** documents an external WebSocket/TypeScript system that is not in this repo.
- No QC, measurement or tests exist anywhere. The only check is "play the video on repeat" (`perfect-loop/SKILL.md:99`).

---

## 6. Techniques

Format per entry: **id**, then source, purpose, use, camera, geometry, timing and easing, lighting and material, implementation, limitations and bugs.

### B-01 CAM-TURNTABLE: 360° camera orbit, front detected first
- **Source:** `turntable/SKILL.md:23-139`.
- **Accomplishes:** the camera is parented to a target Empty at the origin, and the Empty spins 360° about Z. **VERIFIED** (`:82-111`, `:115-129`).
- **Timing.** **VERIFIED:**
  - 5 s at 24 fps → 120 frames.
  - 0° at frame 1, 360° at frame 121; renders 1–120.
  - All keys set to LINEAR (`:118-138`).
  - That is 72°/s (arith.).
- **Camera.** **VERIFIED:**
  - 50 mm; distance 4.5; height 2.0 (absolute world Z).
  - TRACK_TO −Z, up Y (`:25-33`, `:92-101`).
  - Elevation angle 24° (arith., atan(2/4.5)).
- **Front detection:** render 4 low-resolution stills (front, right, back, left at radius 4.5) and ask the user which one is the front (`:37-78`). **VERIFIED.**
- **Lighting.** Five warm area lights. **VERIFIED** (`:143-175`):

  | Light | Location | Energy (W) | Size | Colour |
  |---|---|---|---|---|
  | Key | (3, −3, 4) | 2000 | 3 | (1, 0.78, 0.45) |
  | Fill | (−3, −2, 3) | 1000 | 5 | (1, 0.75, 0.4) |
  | Overhead | (0, 0, 5) | 800 | 8 | (1, 0.92, 0.75) |
  | Rim | (0, 4, 2) | 800 | 3 | (1, 0.65, 0.3) |
  | Side | (4, 0, 0.5) | 600 | 2 | (1, 0.8, 0.5) |

  World is grey 0.95 at strength 0.3. Render: Cycles, 64 samples, denoise, GPU, transparent film (`:182-199`).
- **Bugs:**
  1. **Two of the five lights miss the product.** Assumes an area light emits along local −Z with XYZ Euler order. **VERIFIED** arithmetic from the file's values; the effect on a render is **INTERPRETATION**.
     - The angle between each light's emission axis and the direction to the origin:
       - Key 14.4°, Fill 21.1°, Overhead 0°: these hit.
       - "WarmRim" at rotation (−40°, 0, 180°): **103°**, pointing away from the product.
       - "SideGlow" at (5°, 0, 90°): **78°**, pointing almost straight down at the floor.
  2. Step 1 computes the bounding-box centre (`:46-47`), but Step 2 puts the target at (0, 0, 0) and the camera height at absolute 2.0 (`:86`, `:92`). An off-origin product is not centred. **VERIFIED.**
  3. With the camera orbiting at 72°/s and 50 mm (HFOV 39.6°), crossing time is 0.55 s against STARFRAME's 7 s rule (arith.). It is acceptable only on a transparent or empty background. **INTERPRETATION.**
  4. The lights are static while the camera orbits, so no light stays a rim light through the turn. **INTERPRETATION.**

### B-02 CAM-PERFECT-LOOP: N+1 seam rule
- **Source:** `perfect-loop/SKILL.md:56-100`.
- **Accomplishes:** a seamless loop. Key 360° at frame N+1 (one past the render range) and set every key to LINEAR. Distance, height and lens must not be keyed. **VERIFIED.**
- **Timing:** 5 s, 24 fps, frames 1–120 rendered, 360° keyed at frame 121 (`:61-74`). **VERIFIED.**
- **Camera:** 50 mm; distance 4.0; height 2.0 (`:18-24`). **VERIFIED.**
- **Limitations.** **INTERPRETATION:**
  - Covers only constant-rate rotation.
  - No general recipe for a loop with eased or periodic motion, such as an idle bob: sample a function with period N on frames 1..N.
  - No automatic check that frame N+1 equals frame 1.
- **Same rule as** claude-animation-skill A-09 (`anim_lib.py:693-710`, MIT licensed).

### B-03 CAM-SLOW-ZOOM: push-in plus lens lengthening
- **Source:** `slow-zoom/SKILL.md:23-109`.
- **Accomplishes:** the camera moves from wide and high to close and low while the lens lengthens. **VERIFIED:**
  - Location (1.5, −4.0, 3.0) → (0.3, −1.8, 1.2) (`:80-87`).
  - Lens 35 → 65 mm (`:82-89`).
  - TRACK_TO aims at a focus Empty, default (0, 0, 0.1) (`:35`, `:50-63`).
  - 5 s, keys at frames 1 and 120, Blender's default Bézier ("don't use LINEAR", `:91`, `:108`).
- **Accomplishes in practice:**
  - The camera-to-target distance goes 5.16 → 2.13 (×2.42) and the lens ×1.86, so the subject grows about **4.5×** in 5 s (arith.).
  - Both effects push the subject larger. **This is a compounded push-zoom, not the "subtle dolly zoom / Hitchcock effect" claimed in `slow-zoom/SKILL.md:8` and `:107`.** A dolly zoom needs the lens to *shorten* as the camera approaches. **VERIFIED** from the parameter directions.
- **Bugs:**
  1. Step 2 uses `START_X`, which is never defined (`:55`); Step 3 then hard-codes x = 1.5 (`:80`). **VERIFIED.**
  2. Location and lens are eased independently with two-key Bézier, so the on-screen scale rate (f/D) is not designed. Most growth comes late, as D shrinks. **INTERPRETATION.**
  3. Elevation drops from 34.2° to 31.1° (arith.) while yaw changes. Three things change at once with one shared ease.
- **Useful idea:** the 1.5 → 0.3 lateral offset gives a diagonal approach rather than a straight push (`:109`). **VERIFIED** as advice.

### B-04 CAM-DOLLY-ROTATE: orbit plus approach plus lens change
- **Source:** `dolly-rotate/SKILL.md:16-86`.
- **Numbers.** **VERIFIED:**
  - The target rotates 0 → 90° about Z over 5 s (`:70-79`).
  - The camera, parented with `keep_transform`, moves in local space from (2.5, −4.0, 2.0) to (1.5, −2.5, 1.5).
  - Lens 40 → 50 mm (`:72-83`).
  - Bézier defaults.
- **Accomplishes:**
  - Distance 5.10 → 3.26; subject growth ×1.96 including the lens; mean 18°/s (arith.).
  - At 40 mm (HFOV 48.5°), a two-key Bézier peak of about 27°/s gives a 1.8 s crossing time. **INTERPRETATION**: assumes a smoothstep-like peak of 1.5 × mean.
- **Limitations:** parenting uses `bpy.ops.object.parent_set` with selection state (`:50-54`), so it is UI-context dependent and not headless-safe. **VERIFIED** code; context dependence is **INTERPRETATION**.

### B-05 CAM-CRANE-SHOT: low-to-high rise with pull-back and lens widening
- **Source:** `crane-shot/SKILL.md:16-74`.
- **Numbers.** **VERIFIED:**
  - Camera (1.0, −3.0, −0.2) → (1.5, −4.0, 3.5) over 5 s; lens 45 → 35 mm.
  - Target fixed at (0, 0, 0.05).
  - Two-key Bézier.
- **Accomplishes** (arith.):
  - Elevation goes from −4.5° (looking up) to +38.9° (looking down): about 43° of tilt in 5 s.
  - Distance 3.17 → 5.49 plus the wider lens, so the subject shrinks to 0.45× its size. A "reveal into wide".
- **Bugs and limitations:**
  1. The start height of −0.2 is below a ground plane at z = 0. The camera starts under the floor if `polyhaven-studio-setup` or `scene-builder` added a ground at z = −0.01. **VERIFIED**: values in `crane-shot/SKILL.md:22` and `polyhaven-studio-setup.js:117`. Visibility of the floor is **INTERPRETATION**.
  2. The target never moves, so the product stays pinned at screen centre. claude-animation-skill's own rule says a crane with 100 % aim follow "reads as a zoom" (its `camera-moves.md:165-166`). **INTERPRETATION** applied here.

### B-06 CAM-SPEED-RAMP-ORBIT ("dynamic full loop")
- **Source:** `dynamic-full-loop/SKILL.md:56-131`.
- **Numbers.** **VERIFIED:**
  - 10 s, 240 frames, 45 mm.
  - Target Z keys as (frame, degrees): (1, 0), (30, 10), (45, 90), (75, 100), (90, 180), (120, 190), (135, 270), (165, 280), (180, 330), (210, 340), (225, 355), (240, 360).
  - Target X keys as (frame, degrees): (1, 0), (30, 0), (75, 15), (120, 0), (135, −20), (165, −45), (180, −60), (210, −30), (240, 0).
  - Bézier with `easing='AUTO'` (`:72-115`).
  - The "speed ramp comes from BEZIER curves with uneven keyframe spacing" (`:131`).
- **Accomplishes:** dwell segments of about 10° in 30 frames, then whips of 80° in 15 frames (128°/s mean) (arith.).
- **Bugs:**
  1. **The "under/bottom view" comment is wrong.**
     - X = −60° with the camera at local (0, −4, 1.8) puts the camera at (0, −0.44, 4.36): 84° above the product. That is a *top* view, not a bottom one (`:95`) (arith., XYZ Euler).
     - Track To near the vertical makes the image spin with azimuth. **INTERPRETATION.**
  2. **The loop seam is not seamless.**
     - Frame 1 = 0° and frame 240 = 360°, with `frame_end = 240` (`:67`, `:73`, `:84`). Two identical frames meet at the seam.
     - AUTO_CLAMPED end keys also go to zero velocity there.
     - This contradicts the N+1 rule in `perfect-loop`. **VERIFIED.**
  3. "Slow" segments are not slow. Auto-clamped handles on keys between a dwell and a whip take the neighbouring slope, so speed is a continuous wave, not dwell-and-whip. **INTERPRETATION.**
- **STARFRAME relevance:** whips far exceed the RED rule, and STARFRAME treats a swish pan as a Director-approved exception.

### B-07 LGT-GOLDEN-AREA-RIG and B-08 LGT-4POINT-POLISH
- **Golden rig:** `turntable/SKILL.md:143-175` (table in B-01).
- **Product-polish rig:** `blender-product-polish.js:75-79`, `:160-198`. **VERIFIED:**
  - Presets (Key / Fill / Rim / Bounce, in W):
    - studio 350 / 250 / 250 / 100
    - dramatic 500 / 80 / 400 / 50
    - soft 200 / 200 / 150 / 150
  - Positions: Key (2, −2, 3) size 3; Fill (−2.5, −1, 2) size 4; Rim (0, 2, 2.5) size 2; Bounce (0, 0, −1) size 5 facing up.
  - World (0.15, 0.15, 0.18) at strength 0.3.
- **Material override** ("glass-like"): roughness 0.02, coat 1.0 (coat roughness 0), metallic 0.1, IOR 1.8, Specular IOR Level 1.0, transmission 0.05 (`:133-142`). **VERIFIED.**
- **Bug: the product-polish rim light points away from the subject.** Rim at (0, 2, 2.5) with rotation X = 130° emits 169° away from the direction to the product (arith.). An X rotation of about −39° would aim it. **VERIFIED** arithmetic; effect **INTERPRETATION**.
- **Lesson:** aim lights by computing `(target − light).to_track_quat('-Z','Y')`, never with hand-typed Euler angles. The repo does this for its camera (`polyhaven-hdri-showcase.js:89-90`) but not for its lights. **INTERPRETATION.**

### B-09 LGT-HDRI-SWEEP: same product under N environments
- **Source:** `polyhaven-hdri-showcase.js:17-27`, `:99-121`.
- **Accomplishes:** downloads each HDRI, renders one still per HDRI, and lets you choose by comparison. **VERIFIED.**
- **Preset lists.** **VERIFIED:**
  - studios: `studio_small_09`, `studio_small_08`, `studio_small_03`, `photo_studio_loft_hall`
  - outdoor: `kloppenheim_06_puresky`, `meadow_2`, `snowy_park_01`, `venice_sunset`
  - dramatic: `industrial_sunset_02_puresky`, `royal_esplanade`, `abandoned_tiled_room`, `moonless_golf`
- **Limitations:**
  - Despite the SKILL.md description, it makes no grid; only separate PNGs.
  - Fallback camera at (2.5, −2.5, 1.5) aimed at the origin with `to_track_quat`.
  - 1920×1080, 64 samples, Metal GPU.
  - **VERIFIED.**

### B-10 MAT-VARIANT-SWEEP: material swap with restore
- **Source:** `polyhaven-material-swap.js:93-152`.
- **Accomplishes:** stores the original slot-0 material name in a scene custom property, renders each variant, then restores the original. **VERIFIED.**
- **Limitations:** only slot 0 is handled; there is no try/finally, so a failed render leaves the variant applied. **VERIFIED.**

### B-11 SCN-PEDESTAL
- **Source:** `polyhaven-scene-builder.js:108-151`.
- **Numbers.** **VERIFIED:**
  - Cylinder radius = 0.7 × max(product width, depth); thickness 0.08.
  - Top placed at product.location.z − dims.z/2.
  - Fallback material: base 0.02, roughness 0.1, metallic 0.3.
- **Bugs.** **VERIFIED:**
  - The product is "the first mesh not named Ground/Pedestal" (`:113-117`).
  - Placement assumes the origin is at the product's centre; an origin at the base sinks the product into the pedestal.

### B-12 GEN-IMAGE-TO-3D (Meshy, paid)
- **Source:** `image-to-3d/SKILL.md`; `multi-image-to-3d/SKILL.md`.
- **Parameters.** **VERIFIED:**
  - `ai_model` meshy-6
  - `target_polycount` 30000 (allowed 100–300000)
  - `topology` quad
  - `enable_pbr`, `should_texture` ("costs extra credits")
  - `remove_lighting`
  - polling every 10 s or 15 s
- **Not applicable:** paid; uploads images; generated geometry. Brand geometry must be traced and scripted (STARFRAME rule 6).

### B-13 EXP-THREEJS-VIEWER, B-14 MAT-GLOSS-POLISH, B-15 TOOLKIT-MIXAMO
- **Three.js viewer** (`blender-threejs-export.js`):
  - FOV 40, ACES tone mapping at exposure 1.2.
  - OrbitControls with damping 0.06 and `autoRotateSpeed` 1.5. About 40 s per orbit at 60 fps by three.js's documented default of 2.0 = 30 s (**INTERPRETATION**).
  - Camera placed at (1.2, 0.8, 1.2) × the bounding-box diagonal.
  - **VERIFIED** (`:105`, `:117-124`, `:182`).
- **Gloss polish:** strips Normal, Roughness and Metallic links from every material (`blender-product-polish.js:112-131`). **VERIFIED.**
- **Mixamo retargeting:** fuzzy bone-name matching with bonuses (+0.15 substring, +0.1 prefix/suffix/number, +0.05 anatomy keyword) and a threshold of 0.6 (`blender-toolkit/SKILL.md:352-365`, `:490`). **VERIFIED.**
- **Not relevant** to idents.

---

## 7. Comparison with what STARFRAME already has

STARFRAME files checked:
- `.claude/skills/cinematography/scripts/camera_rigs.py`
- `.claude/skills/cinematography/scripts/camera_qc.py`
- `.claude/skills/cinematography/references/camera-moves.md`
- `.claude/skills/animation-motion/scripts/motion_plan.py`
- `.claude/skills/animation-motion/scripts/motion_qc.py`
- `lib/starframe/bl.py`, `lib/starframe/motion.py`, `lib/starframe/easing.py`
- headers of `lettering.py`, `logo_to_3d.py` and `emblem_builder.py`

| Technique | Verdict | Reason |
|---|---|---|
| B-01 turntable (camera orbit 360°) | **Not useful as written; minor gap** | STARFRAME has `orbit()` with min-jerk/cruise timing, height ramp and radius change, but no seamless 360° loop. 72°/s fails CAM-CROSSING badly. A turntable is useful only as an internal inspection tool, and claude-animation-skill (MIT) covers it better (its A-09). |
| B-02 N+1 loop seam | **Gap (minor): adopt the rule** | STARFRAME's per-frame LINEAR bake makes the seam trivial: sample a period-N function on frames 1..N. Add an assertion that frame N+1 equals frame 1. Re-implement from the general principle; no code copied. |
| B-03 slow zoom | **Not useful as written** | Compounded push plus zoom with no designed scale rate, mislabelled as a dolly zoom. The real gaps (log lens ramp, designed scale rate, dolly zoom) are covered from claude-animation-skill A-02, A-03 and A-15. |
| B-04 dolly-rotate | **Already have** | `camera_rigs.orbit(…, radius_end=…, height=(h0, h1))` covers orbit plus approach plus drop. Only the lens ramp is missing (claude-animation-skill A-02). |
| B-05 crane shot | **Already have** | `crane_ascent` has separately timed rise and tilt, an optional `via` arc and level roll. The repo's fixed-target crane is the failure mode its sibling repo warns about. |
| B-06 speed-ramp orbit | **Not useful** | Duplicate seam frame, wrong top/bottom comment, and whips outside the RED rule. STARFRAME's swish pans need the Director's approval. |
| B-07/08 area-light rigs | **Not useful** | Misaimed lights (rim 103° and 169° off). STARFRAME has its own gold and metal lighting recipes and `light_qc`. Record the aiming lesson. |
| B-09 HDRI sweep | **Gap (minor, idea only)** | A look-dev variant sweep at the lookdev stage (960×540) on Cycles CPU, using HDRIs fetched once with the Director's permission (CC0, recorded in `references/SOURCES.md`), never downloaded at runtime. Output a labelled contact sheet via `review_pack`. |
| B-10 material variant sweep | **Gap (minor, idea only)** | The same sweep with try/finally restore, for gold-finish options. |
| B-11 pedestal | **Not useful** | Trivial and buggy. Emblem plinths are built by `emblem_builder` and checked by `mesh_integrity`. |
| B-12 Meshy image-to-3D | **Not useful (prohibited)** | Paid, uploads assets, generates geometry: conflicts with rules 2 and 6. |
| B-13/14/15 three.js, gloss polish, Mixamo | **Not useful** | Outside the ident pipeline. |

The repo has nothing comparable to:
- `camera_qc` (kicks, roll, crossing time, eased ends, safe frame)
- `motion_plan` (min-jerk, spring arrivals, accelerando stagger)
- `lettering.py` (backward-solved assembly)
- `logo_to_3d.py` (ray-aligned lock-up)
- `emblem_builder.py`

**VERIFIED** by absence across all 24 files.

## 8. Verdict

**Ignore the code: it has no licence, depends on Blender 5.x and an MCP socket that executes code, and includes a paid service. Adopt two small ideas; re-implement nothing directly from this repo.**

- **Adopt the idea, using STARFRAME's per-frame bake:**
  - **Loop seam rule.** Render frames 1..N of a function with period N, and assert pose(N+1) ≡ pose(1) and velocity(N) ≈ velocity(1).
  - Use it for an internal inspection turntable or a looping end-card idle, never for the ident lock-up.
  - It is the same rule as claude-animation-skill A-09 (MIT), which is the better reference.
- **Adopt the idea:** a look-dev variant sweep, either HDRI or gold finish.
  - Local assets only, Cycles CPU, lookdev stage, `nice -n 19`.
  - One labelled contact sheet for the Director.
  - Restore the scene state in `finally`.
- **Record as a lesson** (`lessons.py add`, for the caller to decide):
  - "Aim lights and cameras with `to_track_quat` toward the target; hand-typed Euler rotations misaimed 2 of 5 lights in kevinbadi/blender-skills turntable (rim 103° off, side 78° off) and the product-polish rim (169° off)."
  - Cause VERIFIED by arithmetic only, not by render.
- **Ignore:**
  - all `.js` scripts (code injection into executed Python, GPU and 1920 px defaults)
  - Meshy (paid)
  - `blender-toolkit` (external auto-installing hook)
  - dynamic-full-loop, slow-zoom and the golden-hour rig as written
