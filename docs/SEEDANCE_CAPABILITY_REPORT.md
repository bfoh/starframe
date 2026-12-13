# Seedance capability report: what OUR connection can actually do (22 Nov 2026)

Phase 1 of the Director's "Hybrid Cinematic Production Pipeline" directive
(`productions/tipsy_hybrid01/notes/DIRECTOR_HYBRID_PIPELINE_2026-11-22_verbatim.md`).
**No paid generation was run.** The only call to BytePlus was the free `seedance_list_tasks` read.

## Evidence labels
- **MEASURED**: this account's own task records (`seedance_list_tasks`, 22 Nov 2026).
- **CONNECTION**: enforced by our local MCP server `~/mcp-servers/byteplus-seedance-mcp`. Read in place: `.env`
  (secrets not printed), `src/seedance_mcp/capabilities.py`, `README.md`, and the tool schemas.
- **DOCUMENTED**: the official page https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md, read on 22 Nov 2026
  through a fetch agent.
  - About 60 k of the page's characters (the edit/extend and first-frame examples) were seen only as a summary.
  - The API reference (…/ModelArk/1520757) and the pricing page (…/modelark/model-pricing) returned navigation only.
- **UNVERIFIED**: third-party pages only, not BytePlus.

## Provider and access
| Item | Finding | Label |
|---|---|---|
| Provider | BytePlus ModelArk, region ap-southeast (endpoint `https://ark.ap-southeast.bytepluses.com/api/v3`) | CONNECTION |
| Programmatic access | **Yes.** MCP server `byteplus-seedance` (local stdio, run by `uv`), 6 tools: create, get, wait, list, download, cancel | CONNECTION |
| Default model | `dreamina-seedance-2-5-260628` (Seedance 2.5) | CONNECTION |
| Model activated on this account | **Yes.** 12 tasks on 19–20 Nov 2026 all `succeeded` on `dreamina-seedance-2-5-260628` | MEASURED |
| Newer model | `dreamina-seedance-2-5-flash-261115` (2.5 flash: 480p/720p, 10 image and 5 video references) | DOCUMENTED |
| Flash on our side | Unknown to our server's table, so it would run unchecked ("unknown model" profile). Whether it is activated is **not verified**; only a paid call or the console would show it | CONNECTION |
| Other models | 2.0, 2.0 fast and 2.0 mini are accepted by the server; their activation is not verified | CONNECTION |
| Guard | The STARFRAME hook denies `seedance_create_video` without a recorded authorisation in `authorizations/paid_generation.json`, and asks again before each call. The folder does not exist yet: **nothing is authorised** | VERIFIED (hook source) |

## Capability matrix

| Capability | The model (DOCUMENTED) | Through OUR connection | Use in STARFRAME |
|---|---|---|---|
| Text-to-video | yes | yes | not used for brand shots (text alone invents everything) |
| First frame | yes; `ratio` must be `adaptive` and the output ratio follows the image | yes; local images are sent inline (Base64) | B3: exact opening, no hosting needed |
| Last frame | yes, with a first frame | yes | B3: exact ending |
| Image references | up to 30 (flash 10); < 30 MB; 300–6000 px per side; aspect 0.4–2.5; jpeg/png/webp/bmp/tiff/gif/heic/heif | yes; local files sent inline; 64 MB request ceiling | hero image as the look reference |
| Video references | up to 10 (flash 5); 2–30 s each, ≤ 30 s in total; 24–60 fps; pixel count 407,696–8,847,360; ≤ 200 MB; mp4/mov in H.264/H.265 | **URL or `asset://` ID only. Local video cannot be sent** (server and docs agree). How an asset ID is created is not stated on the pages read | Blender motion guide: **blocked until the Director decides whether and how client material may be hosted** |
| Video editing | `omni_reference_task_type=edit`; duration `-1`; ratio `adaptive`; input 4–30 s; the prompt must name an edit (add / remove / replace); output keeps the input's ratio and length (within 0.4 s). Whether every frame is preserved: **NOT STATED** | yes; same hosting block | B1, the preferred mode ("controlled video editing") |
| Video extension | `extend`; ratio `adaptive`; 4–30 s or `-1` | yes | not needed for the pilot |
| First/last frame combined with references | **no** (one input shape per task) | rejected locally | a task is either frame-locked or reference-guided, never both |
| Draft mode (480p preview, then final from the draft) | yes, 2.5 only | **not exposed** by our MCP server | unavailable unless the server is extended |
| Duration | 4–30 s, or `-1` (the model chooses, up to 30 s; the default) | same; the README warns that the `-1` default is a cost trap | always state seconds (edit must use `-1` = input length) |
| Resolution | 480p, 720p, 1080p, 4K (flash: 480p, 720p) | 480p, 720p, 1080p (4K rejected) | 720p (1280x720). 1080p is 1920 px wide and needs the Director's recorded approval (rule 3) |
| Output sizes (16:9) | 854x480, 1280x720, 1920x1080, 3840x2160 (table for every ratio in `seedance_caps.py`) | same | Blender kits render at exactly 1280x720 |
| Aspect ratios | 16:9, 4:3, 1:1, 3:4, 9:16, 21:9, adaptive | same | 16:9 |
| Output frame rate | not stated | **24 fps** on all 12 records | matches STARFRAME's 24 fps |
| Bit depth / codec | 1080p and 4K output: 10-bit HEVC | n/a at 720p | — |
| Seed / fixed camera | not on 2.5 | rejected locally; the server README notes 2.5 generations are **not reproducible** | every generation is unique: budget for review, not for retries |
| Audio | `generate_audio` (default on); audio references up to 10 clips of 2–30 s (30 s total), wav/mp3; audio-only input allowed | yes | `generate_audio=false` for picture tests |
| Watermark | optional "AI generated", off by default | yes | off |
| Output storage | URL valid 24 h with at most 100 downloads; task IDs valid 7 days | `seedance_download_video` saves the file | download at once into the production |
| Content rules | reference media with real human faces are rejected unless authorised; **logos and brand text: not stated** | — | brand geometry is never sent for redrawing; it is composited back from Blender |
| Credit balance | not on the pages read | **not available**: the server has no balance or billing tool | the Director checks the BytePlus console |

## Cost
- **Token formula (MEASURED):** `tokens = W x H x (24 x seconds + 1) / 1024`.
  - It reproduces every distinct record exactly: 1920x1080 at 4 s = 196,425, 5 s = 245,025, 6 s = 293,625 and
    8 s = 390,825; 1112x834 at 4 s = 87,850.
  - It also reproduces the server README's 854x480 4 s baseline of 38,830.
  - Unit tests: `test_token_formula_reproduces_account_records`.
- **Price per token (UNVERIFIED):** USD 10.70 per million tokens without video input and USD 6.40 per million with
  video input. With video input, the input video's seconds are said to be added to the billed tokens.
  - Source: third-party pages (cometapi.com/seedance-2-5-api-pricing, seedance2.so).
  - BytePlus's own pricing page could not be read; its footer says "Last updated: November 19, 2026".
  - **Confirm on the BytePlus bill before relying on any USD figure.**
- **Usage already on this account (MEASURED):** 12 tasks on 19–20 Nov 2026, 2,591,825 tokens in total. That is about
  USD 27.7 if all were billed at the unverified no-video rate. This session did not create them.

### Pilot estimates (1280x720, 16:9, silent; one task each)
| Mode | What it sends | Tokens | USD (UNVERIFIED rate) |
|---|---|---|---|
| B1 edit (preferred) | 5.0 s guide video + hero image; output ≈ 5.0 s | 217,800 | ≈ 1.39 |
| B2 reference-to-video | 5.0 s guide video + hero image; output 5 s | 217,800 | ≈ 1.39 |
| B3 first + last frame | opening + ending images; output 5 s | 108,900 | ≈ 1.17 |
| Any mode at 480p (854x480) | for comparison | 48,437–96,874 | ≈ 0.52–0.62 |

## What this means for the pipeline
1. **Video-guided generation and editing exist on the model, but our connection cannot send a local file.** B1/B2
   need the Blender guide video at a public https URL or an `asset://` ID.
   - Hosting a TIPSY render means putting client material on an outside server.
   - That is the Director's decision: where, for how long, and who can read the URL.
   - Until then only B3 (first + last frame) can be submitted.
   - B3 still sends TIPSY imagery (the opening and ending frames, Base64) to BytePlus. That is also client material
     leaving the studio, so it is also the Director's decision.
   - In B3 the camera between the two frames is the model's own. A precision composite needs the plate's camera to
     match the Blender path (HQ-CAMERA), so a B3 plate is unlikely to register (INFERRED, not measured). B3 can answer
     Test B ("what does Seedance do with our frames?"), but only B1 is likely to give a Test C plate.
2. **Frame-locked and reference-guided cannot be combined in one task.** Exact start and end frames and the camera
   guide must be obtained in separate tasks, or the start and end restored by compositing (Phase 7).
3. **Generations are not reproducible** (no seed on 2.5). Each paid call is a one-off sample, so plan for one call and
   a decision, not a search.
4. **Nothing guarantees letterform fidelity.**
   - Our QC (`hybrid_qc.py` HQ-IDENTITY, outline drift in px) measures it.
   - The composite (`composite_identity.py`) restores the exact Blender pixels inside the letters. It does **not**
     remove the plate's own letter edges where they drift outside the Blender outline: on a simulated plate the best
     composite still measured 1.86 px drift, concentrated in fast motion (MEASURED, 22 Nov 2026).
   - Correction: this point earlier said a "clean ring" fixed the fringe (VERIFIED). That test was circular; with a
     real refill the ring measured worse (3.54 px). See `productions/tipsy_hybrid01/review/SIM_COMPOSITE_VALIDATION.md`.
5. **Credit balance is invisible to us.** Each approval should state a spending cap in USD.

## Sources
- https://docs.byteplus.com/docs/en/modelark/seedance-2-5.md (official; read 22 Nov 2026)
- https://docs.byteplus.com/en/docs/ModelArk/2607688, https://docs.byteplus.com/en/docs/ModelArk/1520757,
  https://docs.byteplus.com/docs/modelark/model-pricing (official; body not extractable)
- https://www.cometapi.com/seedance-2-5-api-pricing/, https://seedance2.so/de/blog/seedance-2-5-pricing (third-party; rates UNVERIFIED)
- `~/mcp-servers/byteplus-seedance-mcp/` (local MCP server; its capability table was transcribed 17 Aug 2026)
- `seedance_list_tasks` output, 22 Nov 2026 (this account)
