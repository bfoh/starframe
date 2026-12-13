# After Effects automation: dependency, security and licence audit, and an optional future plan

Audit of two After Effects (AE) MCP repositories for STARFRAME. Read only. Nothing was cloned, installed, configured, registered as an MCP server, downloaded from a release, or run. No paid service was used. Adobe After Effects is **not installed** on this Mac (re-checked below), so nothing here was tested against AE.

Evidence labels used below:
- **VERIFIED**: read in the file at the cited `path:line` at the commit given in section 1. When a point is a reading of code logic that was never executed, it says "by reading".
- **MEASURED**: output of a read-only command run on this Mac on 20 Nov 2026.
- **INFERRED**: my inference from the code or from general AE/CEP behaviour that I did not read or test in this audit.
- **UNVERIFIED**: stated by a source I could not open directly, or not checked at all.

---

## 1. Sources read

| | Repo A | Repo B |
|---|---|---|
| URL | https://github.com/solomondivyananth/aftereffects-mcp | https://github.com/epol1/cc-mcp-public |
| Default branch | `main` | `main` |
| Commit read | `2ed42650a435f7401bce25e69df6880894d68bcb` (committed 2026-10-05T12:40:10Z) | `cc7ec2b0fdda98524d7d236ee3c814f4a7b5e2a0` (committed 2026-11-06T01:26:43Z) |
| Metadata (GitHub API) | created 2026-09-06, last push 2026-10-05, 91 stars, licence MIT | created 2026-11-06, last push 2026-11-06, 0 stars, licence **none** |
| Audit date | 20 Nov 2026 | 20 Nov 2026 |
| Tree (MEASURED) | 80 blobs | 544 blobs |

**Method.** `gh api repos/OWNER/REPO/contents/PATH?ref=SHA` (raw) into a scratch directory outside the project. Every fetched file's byte size matched its git-tree size at the SHA (MEASURED: 35 of 35 files for A, 69 of 69 for B, 0 mismatches). Fetched files were only read, never executed. The only interpreter run on them was `python3 -I` reading two JSON templates.

### Files opened, repo A

| File | Extent read |
|---|---|
| `README.md`, `LICENSE`, `SECURITY.md`, `package.json`, `.mcp.json`, `server.json`, `glama.json`, `Dockerfile`, `install.sh`, `install.cmd`, `sync.sh`, `.gitignore`, `.github/workflows/check.yml`, `panel/.debug`, `panel/CSXS/manifest.xml` | full |
| `bin/install-panel.js` (101 lines), `mcp/ae-mcp.js` (1384), `panel/js/main.js` (742), `scripts/live/common.js` (90) | full |
| `panel/jsx/bridge.jsx` (3137 lines) | **partial**: lines 1–30, 70–260, 1255–1330, 1725–1760, 2160–2215, 2955–2990, plus greps for eval / file / shell / network / keyframe-ease APIs |
| `mcp/jev.js` | lines 1–40, 220–270, plus a grep |
| `mcp/proof.js` | check list only (lines 18–63) |
| `panel/js/library.js` | lines 1–25, plus a grep |
| `panel/jsx/library-ops.jsx` | lines 1–20 |
| `scripts/live/guard.test.js` | lines 1–30 |
| `skills/ae-motion-proof/SKILL.md` | lines 1–12, plus a grep |
| `panel/index.html`, `panel/js/library-core.js`, `skills/ae-mcp-bridge/SKILL.md` | grep only |
| `templates/logo-sting.json`, `templates/kinetic-title.json` | parsed: title, description, slots, tools used |
| Fetched but **not opened** | `AGENTS.md` (grep only), `CONTRIBUTING.md`, `skills/ae-typography/SKILL.md`, `scripts/link-skills.js` |

Not fetched at all: the GitHub Pages site (`docs/`), the other 19 skills, `scripts/check.js`, `scripts/live/tools.test.js`, the other 5 templates.

### Files opened, repo B

| File | Extent read |
|---|---|
| `README.md`, `package.json`, `.npmrc`, `.mcp.json`, `CLAUDE.md`, `VERSION`, `pnpm-workspace.yaml`, `.gitignore`, `packages/core/package.json`, `packages/pr-cut/package.json`, `bin/aec-mcp.mjs`, `bin/aec.mjs`, `docs/ENVIRONMENT.md` | full |
| `packages/bridge-cep/extension/`: `server.js`, `loader.js`, `host.jsx`, `CSXS/manifest.xml`, `debug.example.xml`, `bridge.html`, `package.json` | full |
| `src/mcp/server.ts` (436 lines), `src/scene/load.ts`, `src/bridge/index.ts`, `src/bridge/afterfx.ts`, `src/bridge/cep.ts`, `src/bridge/locate.ts`, `packages/core/src/bridge/http.ts`, `src/api/doctor.ts`, `scripts/install-cep.mjs`, `scripts/setup.mjs`, `build/runtime.mjs`, `src/visual/preview.ts`, `src/runtime/safety.ts`, `packages/core/src/assets/config.ts`, `tests/integration/roundtrip.ts`, `tests/integration/ease-verify.ts`, `examples/02-logo-reveal/scene.tsx` | full |
| `packages/core/src/bridge/dialogs.ts` | lines 1–86 |
| `packages/bridge-cep/extension/panel.html` | lines 1–46 |
| `docs/ARCHITECTURE.md` | lines 1–30, plus a grep |
| `src/api/render.ts` | lines 1–60, plus a grep |
| `src/inspect/aep.ts` | lines 1–40, plus a grep |
| `src/api/index.ts` | lines 130–142, plus a grep |
| `examples/01-kinetic-type/scene.tsx` | lines 1–40 |
| `pnpm-lock.yaml` | header, plus package counts by `awk` |
| `src/api/recover.ts`, `packages/bridge-cep/extension/designer.js`, `packages/core/src/assets/http.ts`, `src/runtime/index.ts`, `docs/RESEARCH.md`, `docs/AGENT_GUIDE.md` | grep only |
| Fetched but **not opened** | `docs/TOOLKIT.md`, `docs/ASSETS.md`, `src/runtime/{props,render,tools,inspect,edit,keys,json,snapshot}.ts`, `src/edit/ops.ts`, `src/compile/keys.ts`, `src/api/build.ts`, `packages/core/src/bridge/types.ts`, `packages/core/src/bridge/appwin.ps1`, `packages/core/src/transcribe/index.ts`, `scripts/release.mjs`, `src/recipes/tool.ts` |

Not fetched: the DSL sources (`src/dsl/**`), the compiler (`src/compile/**` except `keys.ts`), pr-cut sources, most tests, `docs/DSL.md`, `docs/DECISIONS.md`, `docs/REPORT.md`, examples 03–19.

### External pages

| URL | Status |
|---|---|
| https://helpx.adobe.com/after-effects/system-requirements.html, https://helpx.adobe.com/after-effects/desktop/get-started/technical-requirements/2026.html, https://helpx.adobe.com/download-install/apps/system-requirements/apps-compatible-macos.html | **HTTP 403** on direct fetch. Content known only through search-engine summaries (UNVERIFIED). |
| https://community.adobe.com/announcements-504/important-notice-end-of-support-for-intel-based-macs-in-upcoming-v27-releases-1634129 | fetched and read (Adobe announcement, 27 Jul 2026) |

---

## 2. Licences

### Repo A: MIT (SPDX `MIT`)

VERIFIED, `LICENSE:1-9`:

> MIT License
>
> Copyright (c) 2026 Solomon Divyananth
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, ...

Also `package.json` `"license": "MIT"` and `README.md:22`. Code may be used, forked and modified if the notice is kept. `README.md:24` says the project is "Not affiliated with or endorsed by Adobe or Anthropic."

### Repo B: no licence. All rights reserved, ideas only.

VERIFIED: the GitHub API returns no licence, the tree has no `LICENSE`/`COPYING` file, `package.json:4` is `"private": true` with no `license` field, and the README's only use of the word is about asset licences (`README.md:224`). Its code, docs and examples must not be copied into STARFRAME. Only the ideas can be re-implemented independently (section 9).

---

## 3. Dependencies

| Item | Repo A | Repo B |
|---|---|---|
| AE version | AE 2022 (22.0)+ (`README.md:71`; manifest `Host Name="AEFT" Version="[22.0,99.9]"`, `panel/CSXS/manifest.xml:15`). Developed against AE 2026: `README.md:372`, `main.js:348-349`. | AE **2026 (26.x)** (`README.md:67`). Developed and verified on 26.5 (`docs/ENVIRONMENT.md:8`; `docs/ARCHITECTURE.md:3`). The manifest would load in 18.0+ (`manifest.xml:14`), but the docs target 26.x only. |
| OS | macOS and Windows (`README.md:22,71`; `package.json` `"os": ["darwin","win32"]`). Live tests were run on macOS only (`README.md:367-369`). | **Windows 10/11 only** (`README.md:66`). `scripts/install-cep.mjs:23-26` exits on non-Windows. AE discovery looks only in `C:\Program Files\Adobe` (`src/bridge/locate.ts:11`). The dialog watchdog returns nothing on non-win32 (`dialogs.ts:39`). `doctor` uses the Windows `reg` tool (`doctor.ts:13-19,30`). |
| Intel Mac | Nothing in the Node code is architecture-specific (zero dependencies), so A runs wherever AE and Node run (INFERRED). | n/a (Windows only) |
| Node | `>=18` (`package.json` `engines`) | `>=22` (`package.json:32-34`; checked in `doctor.ts:24`) |
| Python | none | none for ae-compose. pr-cut (Premiere) uses faster-whisper (`README.md:102`; `packages/core/src/transcribe/whisper_worker.py` was not opened). |
| npm runtime deps | **none**: `"dependencies": {}` | `@cc-mcp/core` workspace:\*, `@cc-mcp/pr-cut` workspace:\*, `@modelcontextprotocol/sdk ^1.32.2`, `acorn 8.19.0`, `chokidar ^6.0.0`, `esbuild ^0.28.2`, `sharp ^0.35.5`, `tsx ^4.23.15`, `zod ^4.6.7` (`package.json:54-64`) |
| npm dev deps | none | `@babel/core 8.1.0`, `@babel/preset-env 8.0.7`, `@babel/preset-typescript 8.0.7`, `@remotion/bundler 4.0.540`, `@remotion/renderer 4.0.540`, `@rollup/plugin-babel 7.1.0`, `@rollup/plugin-node-resolve 16.0.3`, `@types/node ^26.6.6`, `acorn-walk 8.3.5`, `magic-string 1.4.4`, `react ^19.3.1`, `react-dom ^19.3.1`, `remotion 4.0.540`, `rollup 4.67.5`, `types-for-adobe 7.2.6`, `typescript 6.0.3`, `vitest ^5.1.0` (`package.json:35-53`) |
| Lockfile / transitive | none needed | `pnpm-lock.yaml` (lockfile v9) pins transitive versions. It has about **569 package entries** (MEASURED with `awk`, approximate). |
| Install scripts | `postinstall` only prints a hint (`package.json`, `scripts.postinstall`) | `postinstall: node build/runtime.mjs` runs Rollup + Babel at install (`package.json:27`; `build/runtime.mjs`). `pnpm-workspace.yaml:4-5` allows esbuild's build script. sharp ships native binaries. `.npmrc` sets `auto-install-peers=true` and `strict-peer-dependencies=false`. |
| CEP / UXP | CEP panel, CSXS runtime 9.0+ (`manifest.xml:21`), unsigned. The installer sets `PlayerDebugMode=1` for CSXS 9–12 via `defaults write com.adobe.CSXS.N` and then runs `killall cfprefsd` (`bin/install-panel.js:20,36-50`). The README explains why it is not UXP: "there's no public AE DOM API through it yet" (`README.md:371-374`). | CEP, CSXS 9.0+ (`manifest.xml:20`), unsigned. `PlayerDebugMode=1` is set by the user with `reg add HKCU\Software\Adobe\CSXS.12` (`README.md:86-90`). Installed as a directory junction to the repo (`install-cep.mjs:49`). Fallback: `AfterFX.com -r` (`src/bridge/afterfx.ts:32`). |
| CEF flags | `--enable-nodejs --mixed-context --allow-file-access --allow-file-access-from-files` (`manifest.xml:30-33`) | `--enable-nodejs --mixed-context` (`manifest.xml:31-32,61-62`) |
| "Allow Scripts to Write Files and Access Network" | **Not mentioned anywhere in A** (grep: no hits). INFERRED to be required, because `bridge.jsx` writes files from ExtendScript: the spill file (`bridge.jsx:172-176`), `saveFrameToPng` (`:1294-1295`) and render-queue outputs (`:2916,2939`). UNVERIFIED. | **Required.** `doctor` checks "Scripts can write files / access network" (`doctor.ts:47`). The developer machine has `Pref_SCRIPTING_FILE_NETWORK_SECURITY = "1"` (`docs/ENVIRONMENT.md:14`). |
| Other tools | ffmpeg optional, used for contact sheets and the review MP4 (`README.md:72-74`). It is found at `/opt/homebrew/bin`, `/usr/local/bin`, `/usr/bin`, `$FFMPEG` or `which` (`ae-mcp.js:183-203`). macOS `sips` is used for scaling (`ae-mcp.js:148-151`). `aerender` is found next to the running AE or by scanning `/Applications` and `/Volumes/*/Applications` (`main.js:258-292`). | ffmpeg optional (`README.md:70`). sharp (contact sheets). PowerShell `appwin.ps1` with `-ExecutionPolicy Bypass` for dialogs (`dialogs.ts:26`). Inter font for the examples (`README.md:117`). |
| Adobe account / subscription | AE itself (a Creative Cloud subscription; Adobe licensing and pricing were not checked in this audit). Nothing else from Adobe. The panel is unsigned, and distributing it would need ZXP signing (`README.md:376-378`). | AE 2026 (and Premiere Pro 2026 for pr-cut). Same caveat. |
| Other paid or external services | **TypeSafe "Jev" API, optional**: with `TYPESAFE_API_KEY` set, `ae_review_motion` with a `note` POSTs the note, layer names and move descriptions to `https://api.typesafe.ai/v1/systemone` (`README.md:122-132,180-183`; `jev.js:20,227-241`). Whether it is paid is UNVERIFIED. Under STARFRAME rule 2 it would need the Director's authorization. | **Asset APIs, optional**: Iconify, Poly Haven, ambientCG, Pixabay, Pexels, Unsplash, Openverse, Fontsource. Free-account API keys go in `~/.ae-compose/keys.json` or env vars (`README.md:216-229`; `config.ts:25-42`). Fonts can be installed system-wide for the user (`server.ts:358`). |
| On this Mac (MEASURED) | Node v24.21.0 at `/usr/local/bin/node` (meets ≥18). No `~/.ae-mcp-bridge.json`. | Node v24.21.0 (meets ≥22). pnpm present. No `~/.ae-compose`. |

---

## 4. Architecture

### Repo A: stdio MCP → HTTP on 127.0.0.1:7788 → CEP panel (Node) → `evalScript` → ExtendScript `bridge.jsx` → AE DOM

`README.md:15`: `MCP client ──stdio──► mcp/ae-mcp.js ──HTTP :7788──► CEP panel in AE ──evalScript──► AE DOM`

1. **MCP server** (`mcp/ae-mcp.js`): zero-dependency, newline-delimited JSON-RPC on stdio (`:1276-1281,1358-1380`). It defines 50 tools (`:223-776`; MEASURED: 50 `name: 'ae_` entries), 22 skills as MCP prompts (`:1232-1263`) and 2 resources (`:1265-1270`). `tools/call` → `runTool` (`:1207-1223`). Generic tools forward the **raw `args` object without schema validation** as `bridge(tool.fn, args)` (`:1221`). Image and review tools post-process locally with ffmpeg/sips (`:146-203,787-1023`).
2. **Transport**: `http.request` to `127.0.0.1:7788` `POST /call` with body `{fn, args}`, headers `Content-Type: application/json` and `X-AE-Bridge-Token`, and a 5-minute timeout (`:38,49-91`). The token comes from `$AE_BRIDGE_TOKEN` or `~/.ae-mcp-bridge.json` (`:26-36`).
3. **CEP panel** (`panel/js/main.js`, Node-enabled Chromium): an HTTP server bound to `127.0.0.1` (`:572`). It enforces auth (`:456-472`), the raw-script switch (`:515-520`) and the sandbox guard (`:150-182`). It runs `render_start` / `render_status` / `render_cancel` itself in Node by spawning `aerender` (`:339-447`). Everything else goes to `cep.evalScript('__aeBridge("fn", "<json>")')` (`:94-136`, script built at `:117-118`).
4. **ExtendScript** (`panel/jsx/bridge.jsx`, ES3): `__aeBridge` parses the args, suppresses dialogs, wraps write functions in one undo group and dispatches (`:97-130,182-233`). Responses over 100 KB spill to a temp file whose path is returned (`:169-180`). The panel reads that file and deletes it (`main.js:128-132`).
5. **Rendering**: single frames via `CompItem.saveFrameToPng` into `~/.ae-mcp-bridge/frames` (`bridge.jsx:1265-1308`; `main.js:507-511`). Video via a detached `aerender` child with a log in `~/.ae-mcp-bridge/renders` (`main.js:358-404`). There is also the in-app Render Queue and AME (`ae_render_queue`).

No osascript in the runtime path. The live tests use osascript `DoScript` to reload the panel (`scripts/live/common.js:41-45`).

### Repo B: stdio MCP (TypeScript via tsx) → TSX compiled and run in Node → IR → `AEC.*` ES3 call → HTTP on 127.0.0.1:47811 → CEP background extension → `evalScript(eval(...))`. Fallback: `AfterFX.com -r` with a temp `.jsx`.

`docs/ARCHITECTURE.md:6-11`: `TSX scene ──► DSL runtime (Node) ──► IR (zod, JSON) ──► codegen ──► ES3 call: AEC.build(payload)` over the `CEP bridge (HTTP, token)`.

1. **MCP server**: `bin/aec-mcp.mjs` registers `tsx` and imports `src/mcp/server.ts` (`bin/aec-mcp.mjs:3-5`). That uses `@modelcontextprotocol/sdk` with 32 tools (`server.ts:24-434`; MEASURED: 32 `registerTool`) and zod input schemas.
2. **Scene compile, inside the MCP process**: `build_scene` takes `source` (TSX text) or `file` (`server.ts:58-60`). `loadScene` bundles it with esbuild (`platform: 'node'`, `packages: 'external'`), writes it to `os.tmpdir()/ae-compose-scenes/<sha1>.mjs` and then **`import()`s it** (`src/scene/load.ts:15,22-49`). The scene's code runs as Node with the user's privileges.
3. **Request codegen**: `callRuntime` builds `AEC.<fn>(<ES3 literals>)`, parses it as ES3 with acorn and prepends a preamble that `$.evalFile`s the bundled runtime `dist/runtime/aec-runtime.jsx` when stale (`src/bridge/index.ts:14-17,44-48,92-95`).
4. **Transport**: `node:http` POST `/eval` to `127.0.0.1:<port>` with `x-aec-token`. Port and token come from `~/.ae-compose/bridge.json` (`packages/core/src/bridge/http.ts:39-75`; `src/bridge/cep.ts:7`).
5. **CEP extension**: an **invisible background extension that starts with AE** (`manifest.xml:24-41`), plus a visible panel. `loader.js` polls `server.js` every second and hot-swaps it (`loader.js:46-86`). `server.js` serves `GET /health`, `POST /eval`, `POST /reload` and `GET /log` on `127.0.0.1:47811` (`server.js:9-12,15,231`). `/eval` wraps the script string in `eval(...)` inside try/catch and passes it to `cep.evalScript`, serialised one at a time (`:77-80,90-119,173-184`).
6. **Fallback**: `AfterFX.com -r <tmp>/run.jsx`. The wrapper `eval`s the payload and writes `result.json` into an `mkdtemp` directory (`src/bridge/afterfx.ts:22-44`). Windows only.
7. **Dialog handling** (Windows): PowerShell UI Automation lists, captures and presses dialog buttons (`dialogs.ts:24-86`). Known dialogs are auto-answered (`:71-75`).

---

## 5. Security assessment

### Repo A: **HIGH** as shipped, **MEDIUM** with the mitigations below

What it gets right (VERIFIED):
- Binds `127.0.0.1` only (`main.js:572`). Requires a 256-bit token (`main.js:58-61`, `crypto.randomBytes(32)`) compared with `timingSafeEqual` (`:449-453`). Refuses any `Origin` or `Referer` header and any non-`application/json` POST (`:456-466`). Caps the body at 8 MB (`:194`). The state file is written with mode `0600` (`:83-88`). `GET /alive` is the only unauthenticated route and returns version only (`:474-478`). SECURITY.md explains the CORS "simple request" threat (`SECURITY.md:49-56`).
- A sandbox guard is on by default and starts with no sandbox set, so every write is refused until a human picks a project in the panel (`main.js:25,150-182`). Project open/new is always refused while the guard is on (`:156-161`). It fails closed until the write-function list loads (`:146`).
- Zero npm dependencies. Subprocesses are spawned with argv arrays (`execFile`/`spawn`), never a shell (`ae-mcp.js:137-144`; `main.js:372`). Every write is one undo group (`bridge.jsx:107,116,127`).

Concrete risks:
1. **Arbitrary ExtendScript from the model, on by default.** `ae_run_jsx` runs `eval(a.code)` or `$.evalFile(a.file)` for any path (`bridge.jsx:1737-1749`; schema `ae-mcp.js:742-749`). `ae_menu_command` runs any menu item (`bridge.jsx:2962-2982`). The panel's "Allow raw scripts" switch defaults to **on** (`main.js:25-26`). The project itself says to "Treat the bridge as equivalent to a local shell" because ExtendScript "can read and write files and launch processes" (`SECURITY.md:5-7`). (VERIFIED)
2. **The raw-script switch can be bypassed through `ae_batch`** (VERIFIED by reading, not executed). The switch is checked only on the top-level `fn` (`main.js:515`). `ae_batch` is not a raw function. Its banned list is `batch, undo, new_project, open_project, render_frame, catalog, write_fns, project_fns` (`bridge.jsx:2168`) and does not include `run_jsx` or `menu_command`. Each step goes straight to `__aeDispatch` (`:2180`), which routes `run_jsx` to `aeRunJsx` (`:212`). So `ae_batch {steps:[{tool:"ae_run_jsx",args:{code:…}}]}` would run with raw scripting switched off. The "did the raw call switch projects" check is skipped too, because it only runs for top-level raw functions (`main.js:528`).
3. **An unauthenticated Chromium debug port ships active.** `panel/.debug` declares `Port="8088"` for the panel (`panel/.debug:1-8`). The installer copies or links the whole `panel/` folder, `.debug` included (`bin/install-panel.js:79-85`). `package.json` `files` lists `panel/`; whether npm's packer keeps that dotfile was not checked. With `--enable-nodejs --mixed-context` (`manifest.xml:30-31`), a DevTools session on that port can call Node `require('child_process')`. That bypasses the token and the guard entirely. (The file is VERIFIED. That CEP opens an unauthenticated remote-debugging port from `.debug` is INFERRED from CEP behaviour. The bind address and DNS-rebinding exposure are UNVERIFIED.)
4. **Guard state lives in a file the agent can edit.** `guardEnabled`, `sandboxPath`, `allowRaw` and the token all live in `~/.ae-mcp-bridge.json` and are loaded at panel boot (`main.js:43-62`). The repo's own live test switches the guard by rewriting that file and reloading the panel through `osascript … DoScript` (`scripts/live/guard.test.js:12-17`; `common.js:41-45`). SECURITY.md concedes that an agent with shell access "can turn the guard off" (`SECURITY.md:40-44`). Claude Code has shell access here. ExtendScript reached through risk 1 or 2 can also write that file.
5. **Unvalidated pass-through arguments → arbitrary write paths.** `ae_render_frame` forwards every argument (`ae-mcp.js:1219,990-991`). The panel only defaults `outDir` when it is missing (`main.js:507-511`), and `bridge.jsx` writes PNGs to `a.outDir` (`:1271,1294-1295`). `render_frame` is not a write function (`bridge.jsx:75-81`), so the guard does not see it. Explicit path arguments in the tool schemas: `ae_save_project`, `ae_render_video.output` (creates any directory: `main.js:359`), `ae_render_queue.output`, `ae_essential_graphics.file`, `ae_import_file.path` (read), `ae_run_jsx.file` (execute). No path allowlist exists. (VERIFIED)
6. **Render processes conflict with STARFRAME rule 5.** `aerender` is spawned detached at normal priority (no `nice`) (`main.js:372`). `ae_render_cancel` sends SIGTERM to a PID read back from `~/.ae-mcp-bridge/renders/jobs.json`, which is written without `0600` (`main.js:298-310,430-438`). "Alive" is judged by `process.kill(pid, 0)` (`:319-322`). If the panel was reloaded and the PID was reused, an unrelated process could be signalled. That process could be a client Blender render. (Code VERIFIED; PID-reuse scenario INFERRED.)
7. **Opt-in outbound call.** With `TYPESAFE_API_KEY` set, `ae_review_motion` notes and layer descriptions go to `api.typesafe.ai` (`jev.js:20,227-241`). No other outbound network was found: greps of `mcp/`, `panel/js/` and `bridge.jsx` for http/socket found only `jev.js:20` and the panel's own localhost clients. No telemetry found in the files read.
8. **Minor.** The ExtendScript `JSON.parse` polyfill is `eval('(' + text + ')')` (`bridge.jsx:20-22`). Its input is always produced by `JSON.stringify` in `main.js:117-118`, so INFERRED low risk. Template expressions are evaluated with `Function(...)` in the MCP server, restricted to a small grammar over template-author strings (`ae-mcp.js:1054-1070`). Frame and spill filenames are timestamp-based in per-user directories (`bridge.jsx:172,1294`): predictable, but INFERRED low risk. The installer turns on `PlayerDebugMode` for **every** CSXS 9–12 runtime, which lets any unsigned CEP extension load, and it kills `cfprefsd` (`install-panel.js:36-50`). `npx -y aftereffects-mcp` would run whatever npm currently serves; the npm tarball was not compared with the commit here (UNVERIFIED). `README.md:386` says "No tests or CI yet", but `.github/workflows/check.yml` runs `npm test` on macOS and Windows.

Mitigations required before any use of A:
- Fork at `2ed4265` and do a full line-by-line review of `bridge.jsx` (3137 lines, only partly read here), `main.js` and `ae-mcp.js`. Install from the reviewed fork, never via `npx`.
- Delete `panel/.debug`. Confirm with `lsof -iTCP -sTCP:LISTEN` that only `127.0.0.1:7788` is open while AE runs.
- Remove `ae_run_jsx` and `ae_menu_command` from `TOOLS` and from `__aeDispatch`, or at minimum add `run_jsx,menu_command` to the `ae_batch` banned list. Default `allowRaw` to false.
- Validate every tool's arguments against its `inputSchema` in `ae-mcp.js` and reject unknown keys such as `outDir`. Add a path allowlist (one `productions/NAME/ae/` directory) for every output, save, export and import path.
- Keep the guard state outside the agent's reach: a separate macOS user that owns the panel and its state file, or a guard that a file edit cannot change.
- Wrap `aerender` in `nice -n 19`. Drop `ae_render_cancel`, or make it check the process name before signalling.
- Leave `TYPESAFE_API_KEY` unset. Do not use `install.sh --global`.
- Allowlist tools in Claude Code permissions, plus a STARFRAME hook (section 9). Start read-only.

### Repo B: **HIGH**. Not usable on this platform, and no licence.

What it gets right (VERIFIED): loopback bind (`server.js:231`), a token on every route except `/health` (`:158`), refusal of `Origin` headers (`:144`), ES3 validation of generated requests (`src/bridge/index.ts:14-17,94`), zod schemas on MCP inputs (`server.ts`), `mkdtemp` for the fallback (`afterfx.ts:25`), asset redirects limited to https (`packages/core/src/assets/http.ts:13`), API-key redaction (`config.ts:44-53`), a debug-port file shipped only as an inactive example (`debug.example.xml`), unlike A, a pinned lockfile, and pnpm `minimumReleaseAge` in use (`pnpm-workspace.yaml:6-33`, exclusions listed).

Concrete risks:
1. **Model-written code runs as Node in the MCP process.** `build_scene`, `create_variants` and `deliver` accept `source` TSX. It is bundled and `import()`ed with `platform: 'node'` and external packages (`src/scene/load.ts:22-49`), so a scene can import `node:fs` or `node:child_process`. There is no sandbox. This is inherent to the "code-first" design (`README.md:11`). (VERIFIED by reading)
2. **The bridge is a generic eval endpoint, and there is no project guard.** `POST /eval` runs any script string (`server.js:173-184`, `eval` at `:78`). `run_extendscript` exposes it directly to the model with no off-switch (`server.ts:427-434`). It is only logged to `~/.ae-compose/out/extendscript.log` (`src/api/index.ts:137-141`). Nothing equivalent to A's sandbox guard turned up in the files read and grepped. `apply_edits` and the ripple edits work on any open project, hand-built ones included (`server.ts:138-140`).
3. **Always-on, hot-reloaded listener.** The background extension starts with AE (`manifest.xml:24-41`), so the bridge listens whenever AE runs. `loader.js` re-`require`s `server.js` whenever its mtime changes (`loader.js:73-86`). The extension is a junction to the git checkout (`install-cep.mjs:49`), so a `git pull` or any edit changes code running with Node privileges inside AE immediately.
4. **Token handling is weaker than A's.** The token is 192-bit (`server.js:46`), compared with `!==` rather than in constant time (`:158`), and written to `bridge.json` with no explicit mode (`:62`). On macOS the default umask would make it world-readable (INFERRED). On Windows, profile ACLs apply. `GET /health` is unauthenticated and returns the pid, request stats and `lastError` text (`:150-155`). There is no `Content-Type` requirement. The body limit is 256 MB (`:16`).
5. **Host-control tools rely on description text, not code.** `recover_ae {force:true}` runs `taskkill /IM AfterFX.exe /F`, killing by image name (`src/api/recover.ts:65`; "only with the user's go-ahead" is only in the tool description, `server.ts:409-410`). `answer_dialog` clicks any button, including "Don't Save" (`server.ts:395-399`). Dialog automation runs PowerShell with `-ExecutionPolicy Bypass` (`dialogs.ts:26`). `fetch_asset {install:true}` installs fonts for the user (`server.ts:358`). `export_mogrt {save:true}` saves the user's project in place (`server.ts:184-189`). AE disk caches are purged automatically, which clears AE's undo history (`README.md:315`).
6. **Network egress and supply chain.** Nine external asset sources download into the project folder and a 5 GB cache (`README.md:214-229`). There are about 569 locked packages, a `postinstall` that runs Rollup/Babel, native esbuild and sharp binaries, and caret ranges on 10 direct dependencies (`package.json:35-64`). The committed `.mcp.json` points at `E:/Projects/ae-mcp/bin/aec-mcp.mjs` (`.mcp.json:6,12`).
7. **Scene-cache poisoning (INFERRED, low).** The bundle is written to `tmpdir/ae-compose-scenes/<sha1-of-code>.mjs` only if no file of that name exists, and is then imported without checking that its content matches the hash (`load.ts:44-49`). Any same-user process that pre-plants that name gets its code run.
8. **Prompt channel.** The panel's "Ask Claude" box queues free text into `~/.ae-compose/inbox.jsonl`, which the agent reads with `designer_inbox` (`designer.js:7`; `server.ts:282-289`). Text typed in AE becomes agent input.

Mitigations, only relevant if the Director ever wanted B's ideas re-implemented: none apply to using B itself. It is Windows-only and unlicensed (section 2).

---

## 6. Capabilities

### Repo A: 50 tools (`mcp/ae-mcp.js:223-776`, grouped as in `README.md:191-219`)

| Group | Tools (one line each) |
|---|---|
| Read | `ae_project_info`: project path, comps, active comp, playhead · `ae_comp_tree`: layer stack, timing, parenting, transforms, effects, `animatedProperties` · `ae_layer_detail`: property tree with values, every keyframe (time, value, interpolation, ease influence/speed), expressions with errors · `ae_find_animation`: everything keyed or expression-driven, broken expressions flagged · `ae_proof`: 41 mechanical checks (overlap, clipped, jitter, pop, off-grid keys, linear easing, read-time, strobe/motion blur, staging…) (`proof.js:18-63`) · `ae_selection`: the user's selection, playhead and selected keys · `ae_list_items`: Project panel items with `usedIn` · `ae_catalog`: effects, presets, fonts, render-settings and output-module templates |
| See | `ae_render_frame`: `saveFrameToPng` at given times or frames (`"75f"`), returned downscaled (≤1024 px) and as a contact sheet if more than 3 frames · `ae_review_motion`: N sampled frames (default 16, max 48) → MP4 at 12 fps + contact sheet, optional Jev tweak plan · `ae_goto`: open comp, park playhead, select layers |
| Animate / edit | `ae_set_property` (returns before/after) · `ae_add_keyframes` (ease `"easy"`, an influence, or `{in,out,inSpeed,outSpeed}`; spatial; roving) · `ae_edit_keyframes` (delete, shift, moveTo, scaleTime, values, interpolation, ease, copyTo) · `ae_set_expression` (AE validates; errors returned) · `ae_clear_expression` · `ae_apply_effect` · `ae_apply_preset` (.ffx) · `ae_text` (style, ranges, Source Text keys) · `ae_markers` · `ae_masks` · `ae_shape` (rect, ellipse, star, polygon, **path with vertices/tangents**, fill, stroke, trim, repeater) · `ae_add_property` (text animators, selectors, effects…) · `ae_remove_property` · `ae_property_meta` |
| Layers | `ae_create_layer` (solid, text, shape, null, adjustment, **camera, light**, precomp, footage; `threeD`) · `ae_delete_layer` · `ae_set_layer_props` (3D, motion blur, parent, matte, blend…) · `ae_layer_action` (duplicate, split, sequence, freeze, align, fit…) |
| Project | `ae_create_comp` (default 1920×1080, 30 fps) · `ae_set_comp_settings` (incl. `renderer`, `resolutionFactor`, `motionBlur`, `shutterAngle`) · `ae_duplicate_comp` (format variants) · `ae_precompose` · `ae_import_file` (incl. PSD/AI as comp) · `ae_item_action` · `ae_essential_graphics` (.mogrt export) · `ae_delete_item` · `ae_new_project` · `ae_open_project` · `ae_save_project` |
| Render | `ae_render_video` (background `aerender`, saves the project first; RS/OM templates; start/end frame) · `ae_render_status` · `ae_render_cancel` · `ae_render_queue` (list, add, set, remove, clear, queue in AME, render) |
| Templates | `ae_template` (7 JSON templates incl. `kinetic-title`, `word-reveal`, `logo-sting`; 16:9, 9:16, 1:1, 4:5; 1920×1080 base, `ae-mcp.js:1033`) · `ae_welcome` |
| Control | `ae_undo` · `ae_batch` (one undo step, atomic rollback) · `ae_menu_command` · `ae_run_jsx` |

### Repo B: 32 tools (`src/mcp/server.ts`)

`build_scene` (TSX → native comps + lint + motion report + contact sheet) · `create_variants` (A/B/C sibling comps + compare comp) · `inspect_project` · `list_project_items` · `preview_item` · `inspect_comp` (outline with inferred easing names, or `detail:"full"` raw JSON of every property) · `apply_edits` (batched ops in one undo group: `set`, `ease`, `easeKey {speed, influence}`, `interpolation`, `retime`, `addEffect`/`setEffect`, `text`, `path`, `layer`, `addLayer`, `comp`, `precompose`, `addControls`, `place`, `key` (chroma), `ripple`) · `render` (Render Queue: mp4, mov, mov-alpha, prores, prores4444, png/tiff sequences with alpha, avi) · `export_mogrt` · `lint_comp` · `snapshot` (≤12 exact times) · `contact_sheet` · `render_preview` (low-res MP4/GIF; capture or `aerender` on a copy) · `deliver` (every aspect ratio + ProRes master) · `designer_inbox` · `plan_scene` · `save_recipe` · `list_recipes` · `instantiate_recipe` · `analyze_beats` · `motion_preview` (frame strip + speed graph + style lint) · `find_assets` · `fetch_asset` · `list_effects` · `describe_effect` · `import_footage` · `list_dialogs` · `answer_dialog` · `undo` · `recover_ae` · `doctor` · `run_extendscript`.

### Specific capabilities

| Capability | Repo A | Repo B |
|---|---|---|
| Kinetic typography | Text animators and selectors via `ae_add_property` (`ae-mcp.js:488-498`). `kinetic-title` template: stomp words with overshoot, motion blur and decaying camera shake, using `ae_set_expression`. | DSL `perWord`/`perChar` with springs or easings, staggers, tracking reveals, exits anchored to beat ends (`examples/01-kinetic-type/scene.tsx:28-37`). Captions, typewriter, decode, split-flap (`README.md:35`). |
| Logo reveal | `logo-sting` template: rings draw on and a **text wordmark** settles in (slots `wordmark`, `tagline`, colours). It does not import a logo. A real logo would come via `ae_import_file` (AI/PSD) + `ae_menu_command "Create Shapes from Vector Layer"` (raw), or via `ae_shape` path vertices. | `<Svg src>` → native shape layers, trim-path draw-on, fill fade, spring settle, Glow, alpha-matted shine (`examples/02-logo-reveal/scene.tsx:19-31`). The example's logo path is gitignored (`.gitignore:15`), so it would not build from a clone. |
| Keyframe / easing control | Influence 0.1–100 and speed per key, read and write (`bridge.jsx:551-564,914-921,1373-1382`). | Named easings, cubic-bezier, spring/bounce/elastic baked to keys; `easeKey {side, speed, influence}` (`server.ts:140`). |
| Expressions | Set, clear, enable; AE validates on write; errors read back. | Expressions and expression-control rigs (sliders live in AE and Essential Graphics); errors reported per build (`server.ts:75`). |
| 3D layers / camera | Camera and light layers, `threeDLayer`, comp `renderer`, DOF via camera props; `ae-camera-3d` skill. | Classic and Advanced 3D, glTF models, HDRI, orbit and dolly cameras, DOF, motion blur (`README.md:253-254`). |
| Render queue control | Full Render Queue CRUD + AME + background `aerender` jobs. | `render` via the Render Queue (queue left untouched, `README.md:312`); `deliver`; `aerender` previews on a copy (`preview.ts:29-40`). Rendering clears AE's undo history (`README.md:235`). |
| Reading back values (round trip) | Write tools return **before/after** values (`README.md:276-277`; `ae-mcp.js:341`). `ae_layer_detail` re-reads keys, eases and expressions. No automated round-trip test was found in the files read. | **Documented and tested.** `tests/integration/roundtrip.ts` builds scenes, re-reads them with `inspect detail:"full"` and compares layer count, order, names and in/out (1e-3 s), static values (rel. tol 2e-3), key times (1e-3 s), key values (2e-3), ease influence (±0.6) and speed for 1D (±2 %) (`roundtrip.ts:52-77,92-120`). The README claims 652 properties (`README.md:312`). `ease-verify.ts` samples `valueAtTime` at every half frame and compares with the reference curve within 0.01–0.15 px (`ease-verify.ts:19-30,53-73`). |
| Frame export for review | PNG frames, but the originals are deleted after being sent to the model (`ae-mcp.js:172-175,1017`). Review MP4 kept in `~/.ae-mcp-bridge/review_<ts>/` and swept after one hour (`ae-mcp.js:809-818,926`). Full-rate files via `aerender`. | `snapshot` and contact sheets kept under `~/.ae-compose/out/<Scene>/` (`README.md:236`). `render` to PNG or TIFF sequences with alpha (PNG is rendered as "TIFF Sequence with Alpha" and transcoded, `render.ts:63,67`). |
| Works without AE? | No. | Only fragments: the TSX → IR compiler and unit tests run in Node (`README.md:282`), and a narrow offline RIFX `.aep` parser reads gradient stops (`src/inspect/aep.ts:1-6`). Building, inspecting and rendering all need AE. |

**Can either inspect or edit real comps?** With AE running: yes, both.
- A reads any open project. It writes only to the human-designated sandbox project, subject to the bypasses in section 5.
- B reads and edits any open project, hand-built comps included, with no guard.

On this Mac: neither can do anything, because there is no AE (section 8).

---

## 7. Motion-proof potential

**What each produces today (VERIFIED from code).**
- A's `ae_review_motion` gives 16 samples by default (max 48) spread over the whole range, encoded at 12 fps and downscaled 1/4 (`ae-mcp.js:877-881,914-916`).
- B's `render_preview` defaults to `fps = min(15, comp fps)` at half scale (`preview.ts:25`).

Both are **re-timed samples, not the shot at its true frame rate**. They fail STARFRAME's normal-speed review rule (`review_pack.py` writes "the shot at its TRUE frame rate") and must not be used as proofs.

**Frame-accurate paths that do exist.**
- A: `ae_render_video` → `aerender -s/-e` with an image-sequence output-module template. B uses one named "TIFF Sequence with Alpha" (`render.ts:63`). Its availability in a given AE install is UNVERIFIED; list it with `ae_catalog {kind:"output_templates"}`. `ae_render_frame` with explicit `"Nf"` times also gives exact frames, but at the comp's resolution factor (`ae-mcp.js:310`), and the full-size PNG is deleted.
- B: `render {format:"png"|"tiff", settings:"draft"}` gives a full-rate sequence with alpha at half resolution. `snapshot` gives up to 12 exact times.

**How it would enter STARFRAME's measurement tools.**
- `video_motion.py 'frames/f%04d.png' --seq-fps 24 --out …` and `review_pack.py 'frames/f%04d.png' --fps 24 --out …` take an image pattern directly. Only AE's sequence naming needs mapping to a printf pattern.
- `media_inspect.py` checks the review MP4.
- `silhouette_compare.py REFERENCE final_frame_RGBA.png` needs the last frame with alpha. Both repos can output alpha: B's png/tiff sequences, and in A an alpha template such as "Lossless with Alpha", which is UNVERIFIED.
- AE-side numbers can be recorded as extra QC JSON: A's `ae_proof` findings, or a round-trip delta in the style of B. Both are evidence only.

**What would be needed.**
1. A supported machine with AE (section 8).
2. Proof comps at STARFRAME stage sizes: 320×180 blocking and 480×270 motion. The alternative is a comp `resolutionFactor`, which needs a post-render size check. Both repos default to 1920×1080 comps (`ae-mcp.js:565-566,1033`; B examples), and rule 3 forbids ≥1920 px or ≥1080 px without final approval. STARFRAME's resolution guard (`bl.guard_resolution`) covers Blender only, so AE renders would bypass it unless a new gate is added.
3. 24 fps comps, matching STARFRAME's default.
4. `nice -n 19` on `aerender` (rule 5).
5. Render-cost logging.
6. Copying outputs out of the repos' temporary folders. A's review folder is swept after one hour.
7. For identity: brand geometry built as shape paths from STARFRAME's own traced logo, through `ae_shape` path vertices or an SVG import, never from A's text-wordmark template (rule 6). Whether `logo_reconstruct.py` can emit Bézier vertices in a form AE accepts was not checked.

---

## 8. Compatibility with this machine

**This Mac (MEASURED, 20 Nov 2026):**
- `sysctl`: CPU `Intel(R) Core(TM) i7-4770HQ CPU @ 2.20GHz` (Haswell, 4th generation), AVX2 present, RAM 17179869184 B (16 GB), `hw.model` = `MacBookPro11,4`.
- `sw_vers`: macOS 15.8 (24H23).
- `system_profiler`: GPU "Intel Iris Pro", 1536 MB dynamic VRAM, Metal 2, no discrete GPU.
- No Adobe app in `/Applications`, no `~/Library/Application Support/Adobe/CEP/extensions`, and `defaults read com.adobe.CSXS.12 PlayerDebugMode` reports "does not exist".

**Adobe's published requirements:**
- **AE 27.0 and later: Apple silicon only.** VERIFIED by direct fetch of Adobe's announcement of 27 Jul 2026: "our video and audio applications on the Mac platform will require Apple silicon (M1 or later) processors" and "Intel-based Mac systems will no longer be supported for v27.0 and future updates". The notice names Premiere, After Effects, Media Encoder and Audition. Intel users "can continue installing and using version 26.x".
- **AE 26.x on macOS** (https://helpx.adobe.com/after-effects/desktop/get-started/technical-requirements/2026.html): minimum **Intel 6th Generation or newer CPU with AVX2**, **macOS Sonoma 14**, 16 GB RAM, and 4 GB GPU memory for Intel Macs with a discrete AMD GPU. **UNVERIFIED**: the page returned HTTP 403 to direct fetch, and these figures come from a search-engine summary.
- Adobe's macOS compatibility page reportedly lists AE 24.6.2+ for macOS 15 Sequoia (https://helpx.adobe.com/download-install/apps/system-requirements/apps-compatible-macos.html). UNVERIFIED for the same reason.

**Assessment:**
- **AE 27+**: cannot run on this Mac.
- **AE 26.x**: the macOS version (15) and RAM (16 GB) meet the reported minimums. The CPU (4th gen) is **below** the reported 6th-gen minimum. The integrated Iris Pro is not a configuration the reported GPU guidance covers. The OS is OpenCore-patched, and Adobe support for that is UNVERIFIED but unlikely. Whether 26.x would install or launch anyway is UNVERIFIED. Even if it did, it would be unsupported and would compete with client Blender renders on a 4-core CPU.
- AE's GPU-accelerated paths would also sit uneasily with rule 4 (no dependence on GPU acceleration). That is INFERRED; AE's CPU-only rendering options were not checked.
- **Repo B** could not run here even with AE: Windows-only (section 3).
- **Repo A** would need AE 2022+ on macOS. Running an older AE release on this hardware is UNVERIFIED and would still need a subscription.

**Conclusion:** neither repository is usable on this machine now. Any future use needs a different, supported machine, which is a Director decision.

---

## 9. Optional future integration plan (no action now)

Nothing below has been or should be started without the Director's own words.

**Director decisions required**
1. Whether After Effects should become part of STARFRAME at all. The alternative is to stay Blender-only, using these repos only as a source of QC ideas.
2. **Hardware**: a supported machine, either an Apple silicon Mac for AE 27+, or for 26.x a Mac meeting the published minimums. Buying or borrowing it is the Director's decision. We purchase nothing.
3. **AE licence** (Creative Cloud subscription): the Director's decision and purchase. We purchase nothing.
4. Which code may run.
   - Recommended: repo A only, as a reviewed and patched fork of `2ed4265`.
   - Repo B: ideas only, because it has no licence and is Windows-only.
5. Whether **client projects** (`~/Desktop/starboy`, `~/Desktop/homemade`) may ever be opened in AE, even as copies. AE writes auto-save folders (and possibly lock files) next to projects. INFERRED: both repos gitignore `Adobe After Effects Auto-Save/`, and B also ignores `*.aep.lock` (A `.gitignore:21`; B `.gitignore:22-23`). Opening a client `.aep` in place would therefore likely write into client folders (rule 1). Copying one out is itself a decision for the Director.
6. Allowing unsigned CEP extensions (`PlayerDebugMode`) on that machine, or requiring a signed ZXP.
7. AE's "Allow Scripts to Write Files and Access Network" preference.
8. External services: TypeSafe/Jev (A) and any stock-asset APIs. Treat them like paid services under rule 2: authorization recorded per job. They stay off by default.

**Security gates (all before first use)**
- G1: full code review of the fork (`bridge.jsx`, `main.js`, `ae-mcp.js`, `proof.js`) at a pinned SHA, recorded in `research/`.
- G2: apply the section 5 patches.
  - Delete `.debug`.
  - Remove or ban `run_jsx` and `menu_command`, inside `ae_batch` too.
  - Validate arguments against the schemas and allowlist paths.
  - Run `aerender` under `nice -n 19`; make render-cancel safe.
  - Disable Jev.
  - Test the patches on a dummy project.
- G3: a dedicated non-admin macOS user that owns AE, the panel and `~/.ae-mcp-bridge.json`. The agent's shell user must not be able to edit the guard state. No client files on that account.
- G4: Claude Code permission allowlist for `mcp__after-effects__*`. Read tools and `ae_render_frame` come first. Write tools come later and only against the sandbox project. Never allowed: `ae_run_jsx`, `ae_menu_command`, `ae_new_project`, `ae_open_project`.
- G5: extend `.claude/hooks/starframe_guard.py` to cover the AE tools.
  - Deny `ae_render_video` and `ae_render_queue {action:"render"}` unless `gate.py can-start PROD STAGE` passes.
  - Deny output sizes ≥1920 or ≥1080 unless `final` is approved.
  - Deny any output path outside `productions/NAME/ae/`.
- G6: network check while AE runs. Only `127.0.0.1:7788` should be listening. No outbound connections except the Creative Cloud client itself.

**How AE output would enter the STARFRAME flow**
1. `new_production.py`, as now. `PLAN.md` states which beats (if any) are AE work and why Blender is not used for them.
2. Identity first. The logo is traced by `logo_reconstruct.py` and built in AE as shape paths from those coordinates. `silhouette_compare.py` runs on the alpha'd last frame (IoU ≥ 0.98 default, STARBOY reference 0.993–0.997).
3. Blocking (320×180) and motion (480×270) proofs are rendered by `aerender` (niced) as image sequences at 24 fps into `productions/NAME/ae/`. Then `film-qc` runs `video_motion`, `media_inspect` and `light_qc` where it applies, and the results go in with `gate.py record-qc`.
4. AE-side evidence is recorded as additional QC JSON with new check IDs (proposed, not yet defined): `AE-PROOF-*` from `ae_proof`, and `AE-ROUNDTRIP-*` for a re-implemented write → read-back comparison (keys, eases, values). It is evidence only.
5. `review_pack.py` on the true-rate sequence, zero-context critics, then the Director decides. `gate.py approve` is used only with the Director's quoted words.
6. Final render only after `gate.py can-start PROD final`.
7. Lessons: any AE-specific failure goes to `lessons.py add`.

**Ideas from B worth re-implementing in our own code** (no code copied):
- The round-trip discipline: write the intended values, read back what the host actually holds, and compare with stated tolerances per field (times, values, ease influence/speed).
- Sampling the host's own evaluated curve (`valueAtTime` at half frames) against the reference easing.

Both transfer directly to Blender: read evaluated F-curves after building and compare them with `motion_plan.py`'s intent.

**Recommendation:** install nothing now. AE is absent, and current AE (27+) cannot run on this Intel Mac. If the Director later wants AE, repo A is the only candidate: MIT, macOS support, zero dependencies, a real token and guard design. It should be used only as a reviewed, patched fork on a separate supported machine, behind gates G1–G6. Repo B should be used as ideas only.
