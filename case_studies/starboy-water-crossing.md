# Case study: STARBOY, the three-symbol water crossing (B09 skim, B10 strike, B11 glide)

Production: STARBOY MOVIES ident "The Five Legacies", Procession r02, round 12d (20 Nov 2026).
Written 20 Nov 2026 from `audit/STARBOY_AUDIT.md` §6(a), with every cited code line and evidence image re-opened, plus new read-only measurements. Nothing in the client project was written, moved or rendered.

**Labels.** **VERIFIED** means a measurement or a code/data reading proves it, and the source is cited. **SUSPECTED** means plausible but untested. **CRITICISM** is a judgement and is always attributed.

**Frames** are 1-based frames of `R02/02_ANIMATIC/PROCESSION_ANIMATIC_r02_t42_r12d_review.mp4` (640×360, 24 fps, 1008 frames): B08 505–528, B09 529–564, B10 565–600, B11 601–636.

**Paths**

| Short | Full path |
|---|---|
| `S/` | `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/scripts/` |
| `PV2/` | `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/06_FILM_PRODUCTION/PROCESSION_V2/` |
| `R02/` | `PV2/R02/` (critics in `R02/06_COOK/critics/`) |
| `DIR/` | `~/Desktop/starboy/STARBOY_THE_FIVE_LEGACIES/06_FILM_PRODUCTION/00_DIRECTOR/` |
| `PACK/` | `~/Desktop/starboy/STARBOY_FIVE_LEGACIES_PROCESSION_V2/` |
| `E/` | `audit/evidence/starboy/` under the STARFRAME root (links below are relative to this file) |
| `SCR/` | `/private/tmp/claude-501/-Users-ebenezerbarning-Desktop-STARFRAME/89dff3f8-eaf7-47d1-b32e-0a08cd450a06/scratchpad/cases/` (measurement outputs; scratch, may be cleared) |

---

## 1. Summary

- All three contacts happen in the planned order and really touch the water. The sea, however, reads as tan wet sand, the splash as glass beads and the wakes as flat white paint.
- Code reading verifies the mechanisms: a height-field sea, a closed-form wake and crown, clear-glass droplets, flat diffuse foam, no wetness on the metal, no motion blur, and a **tan haze emission over the sea** that the audit did not mention.
- Two things are not established: whether the sky reflection or the haze makes the sea tan, and what produces the brown blobs.

## 2. Observed evidence

### 2.1 The Director's own words

- 15 Nov: "Three separate, physically convincing water-skimming interactions." (`DIR/DIRECTOR_R02_GEOMETRY_QC_ADDENDUM_2026-11-15.md:16`)
- The same addendum records the chosen staging. This is a recorded choice, not a typed sentence (`:124`): "Sankofa skims (sleek wake), Dwennimmen strikes harder (spray), Akoma glides level (sweeping wake). Adinkrahene and Gye Nyame stay above the water."
- The Director's pack: "a short coherent V-shaped splash, droplets, wake and sound follow contact and dissipate" (`PACK/01_DIRECTOR/CONCEPT_AND_SCREENPLAY.md:22`). At that stage it asked for one designated sculpture, not three.
- The look bible: "water: steel-navy, restrained deep cyan edges, gold glints only at light-facing waves" (`PACK/05_LOOK/CINEMATOGRAPHY_VISUAL_BIBLE.md:7`)
- 19 Nov: "the friction of the 3 symbols, let it be natural, let the hovering over the water start from a lower level, the symbols touch the surface of the water before to increase their height and ascend into the sky." (`DIR/DIRECTOR_R02_HOLLYWOOD_POLISH_2026-11-19.md:7-9`)
- No Director verdict on the r12d water is on record (`audit/STARBOY_AUDIT.md` §2, last paragraph).

### 2.2 On screen (auditor observations; I re-viewed every sheet)

| Frames | What is visible | Evidence |
|---|---|---|
| 537–551 (B09) | The sea is pale cream-beige and reads like wet sand. Sankofa runs on its feet over the surface and leaves a thin white trail. A dark brown blob sits in the water to the right of Sankofa at 545–547. | [`E/a1_B09_skim_537-551.jpg`](../audit/evidence/starboy/a1_B09_skim_537-551.jpg) |
| 574–588 (B10) | Gye Nyame hovers high at the left, as planned. Dwennimmen's lower spirals strike at about 580, and from 582 to 586 droplets cluster round them as clear beads. A dark brown bulge appears at the lower left at 586–588. | [`E/a2_B10_strike_574-588.jpg`](../audit/evidence/starboy/a2_B10_strike_574-588.jpg) |
| 603–624 (B11) | Akoma's trail is a flat white stroke. Brown patches lie across the sea. The other four symbols are small and high. | [`E/a3_B11_glide_603-624.jpg`](../audit/evidence/starboy/a3_B11_glide_603-624.jpg) |
| 564→565, 600→601 | At 565 Dwennimmen is cut by the top edge. At 601 the scale and height jump. | [`E/q3_cut_pairs.jpg`](../audit/evidence/starboy/q3_cut_pairs.jpg) (audit) |

### 2.3 Measured

- **Luma reproduced (VERIFIED).**
  - The audit's mean Y (signalstats YAVG) is 197.7 for B09, 195.5 for B10 and 179.7 for B11.
  - I ran `video_motion.py` on `R02/02_ANIMATIC/PROCESSION_ANIMATIC_r02_t42_r12d_clean.mp4` (output `SCR/sb_r12d*`). It gives 211.5, 208.9 and 190.5 on its full-range gray scale.
  - Converting the audit's limited-range values with (Y−16)×255/219 gives 211.6, 209.0 and 190.6, so the two measurements agree.
- **Sea colour (new; lower 45 % of each frame at 320×180, RGB).**

  | Shot | Mean RGB | Hue of the mean | HSV saturation |
  |---|---|---|---|
  | B09 | (207, 195, 174) | 40° | 42/255 |
  | B10 | (209, 199, 177) | 40° | 40/255 |
  | B11 | (175, 160, 137) | 36° | 57/255 |

  A hue of 36–40° is orange-tan. The look bible asks for steel-navy and deep cyan.
- **Cut detection (a tool lesson).** `video_motion.py` did **not** detect the cuts at 529, 565, 601 or 637. Their frame differences are 22.5, 15.2, 30.7 and 27.2 levels, below the tool's threshold of 43.2. Its pan statistics for the sea shots therefore include cut frames, and none of them are used here. Re-runs must pass the cut list explicitly.

### 2.4 In code (read-only; all lines re-opened)

- **Sea grid.** `S/proc_scene.py:571-572` sets `SEA_BOX = (-9, 9, -20.2, 1.5)` and `SEA_N = (361, 435)`. That is 0.050 units per cell and 157,035 vertices, rewritten every frame (`:859`).
- **Water shader.**
  - `:583`: base colour (0.004, 0.012, 0.020), roughness 0.045, IOR 1.333.
  - `:588-593`: foam is the `foam` attribute times noise, mixing to a diffuse (0.75, 0.78, 0.80).
  - `:594`: the whole shader is then wrapped in the **HAZE** group.
- **HAZE group** (`S/proc_scene.py:60-75`). It mixes an emission of colour `haze_col` into camera rays by a factor of 1 − exp(−`haze_den` × view distance).
  - The sea shots use `HZ['sea'] = ((0.50, 0.38, 0.26), 0.010)` (`S/proc_scene.py:790`, `S/r02_scene.py:1047`).
  - The selection is made in `S/r02_plan.py:953`: `haze = 'forest' if f < 392 else ('sea' if f < 600 else 'sky')   # warm air over the sea …`.
  - (0.50, 0.38, 0.26) is a tan with a hue of 30°. At 100 units the haze factor is 63 %; at 300 units it is 95 %.
- **Droplets** (`S/proc_scene.py:615`): transmission 1.0, roughness 0.03, IOR 1.33.
- **Wake and crown.**
  - `S/r02_plan.py:1011`: `WAKE` amp 0.16, crater 0.025.
  - `:1013`: `STRIKE_WATER`.
  - `:1017`: `CROWN` n = 110, droplet radius 0.0035–0.0085 units.
- **No wetness.** `metal()` at `S/proc_scene.py:121-133` has no wetness term. A `wet` attribute exists only on the terrain (`:304-313`).
- **No motion blur.** `PV2/01_DOCS/DECISIONS_AND_CONFLICTS.md:162` (I2) and `:188` (J11).
- **B10 spray bounces.** `S/r02_make_scene.py:548` raises them to (12, 14) because the strike's first droplets "rendered as a dark grey clump (579)".

## 3. Creative criticism

- **AI CRITIC C3, r01:** "The droplets look like glass marbles, and the wake bulge looks matte, like sand." Materials 5 as previs, 3 as final (`PV2/06_COOK/critics/CRITIC_3_G3_WATER.md:12`).
- **AI critics, r02 r1 → r2:** water 5 (skim 6 / strike 3 / glide 7), then 4 (5 / 3 / 4) (`R02/06_COOK/ROUNDS_R02.md:74` and `:283`; the audit cites `:75`/`:284`, see `audit/CITATION_CHECK.md`).
- **AI CRITIC F, r11:** 7, "Three distinct contacts in the right order" (`R02/06_COOK/critics/CRITIC_animatic_F_t42.md:20`).
- **AI CRITIC G, r12:** 6, "Sankofa running on its feet with a wake (f0538–0556) is the best moment of the journey … All three really touch the water and then lift." (`CRITIC_polish_G_r12.md:22`)
- **AI self-report:** "The sea reads cream and sand-coloured, not blue water under a low sun." and "The strike's crown is a proxy, not a simulated splash." (`R02/09_DIRECTOR_REVIEW/DIRECTOR_R02_PRODUCTION_REPORT.md:175, 177`)
- **Auditor's criticism (this case study, from stills; nobody on record has judged it at normal speed).**
  - The passage fails on material before it fails on motion: water has to read as water before a contact can feel physical.
  - A tan, low-contrast sea gives the gold symbols no figure-ground separation.
  - The strike has no mass: beads cling to the spirals, and there is no sheet, curtain or mist.
  - The wakes are paint on the surface, not displaced water.
  - Nothing on the symbols records the contact: no wet sheen and no drips.
  - The beat structure the Director chose (skim, strike, glide) is there. The physical vocabulary of each beat is not.

## 4. Likely causes

| # | Cause | Status | Evidence |
|---|---|---|---|
| 1 | The sea is a height field. It cannot fold, break or throw sheets, so a crown, V-splash or curl can exist only as particles. | **VERIFIED** | `S/proc_scene.py:571-577` |
| 2 | The reaction is a closed-form ring wave plus a particle crown, not a fluid simulation. | **VERIFIED** | `S/r02_plan.py:1011-1040`. `DIRECTOR_R02_PRODUCTION_REPORT.md:317` says "a proxy model, not a fluid simulation", and `:326` lists "a simulated splash and wake" as missing. |
| 3a | The droplets are clear, sharp dielectric spheres, and there is no motion blur. | **VERIFIED** | `S/proc_scene.py:615`; I2/J11 |
| 3b | That 3a is *why* they read as beads (rather than their size, count or lighting). | **SUSPECTED** | No blurred, aerated or whitewater variant has been rendered. In r1 the droplets were sub-pixel (`ROUNDS_R02.md:82-83`). Their on-screen size in r12d is not measured. |
| 4 | Foam is flat diffuse white driven by a vertex attribute, with no thickness or bubbles. | **VERIFIED** (code); the "flat stroke" look is observed in `E/a1` and `E/a3` | `S/proc_scene.py:588-593` |
| 5 | The symbols never look wet: the metal has no wetness term. | **VERIFIED** | `S/proc_scene.py:121-133`, `:304-313` |
| 6a | The sea material is a near-black mirror (base 0.004/0.012/0.020, roughness 0.045), so it shows whatever sky it faces. | **VERIFIED** (code) | `S/proc_scene.py:583` |
| 6b | **New:** a tan haze emission (0.50, 0.38, 0.26) is mixed into every camera ray over the sea, and it dominates far water (63 % at 100 units, 95 % at 300). | **VERIFIED** (code) | `S/proc_scene.py:60-75, 594, 790`; `S/r02_plan.py:953` |
| 6c | *Which* of 6a and 6b produces the measured tan sea (hue 36–40°). The haze hue (30°) fits, but so would a warm sky reflection. | **SUSPECTED** | Untested. The audit named only 6a, as a hypothesis. |
| 7 | The brown blobs and bulges (545–547, 586–588, B11 patches) are camera-facing wave or crater faces reflecting something dark (terrain, the symbol, the lower environment) or showing the near-black base colour. | **SUSPECTED** | Untested. A different dark artefact in B10 (the 579 "dark grey clump") had a bounce-limit cause (`S/r02_make_scene.py:548`). The 586–588 bulge is at another place and is not explained by that. |
| 8 | The contact model stopped at the iteration cap. | **VERIFIED** | `DIRECTOR_R02_PRODUCTION_REPORT.md:326`; the three-iteration rule (`ROUNDS_R02.md:162`) |

## 5. Proposed tests

**Ground rules for every test.**
- Nothing is written in the client tree.
- Run from a STARFRAME scratch production that reads `S/` by path, with `python3 -B` or `PYTHONDONTWRITEBYTECODE=1`, so that importing the client modules does not create `__pycache__` inside `S/`.
- Blender tests need an explicit go-ahead and an idle CPU. `render_bench.py` marks a run CONTAMINATED when the load average exceeds the core count. Do not compete with the HOME MADE render.

| # | Decides | Test (cheap, low-res) | Measurable pass / attribution |
|---|---|---|---|
| T1 | 6c | Render frame 546 at 320×180, 16 spp, in four variants: (a) as is; (b) `haze_den` = 0; (c) the sky hidden from glossy rays on the sea; (d) both (b) and (c). Measure the lower 45 % as in §2.3 (hue of the mean, HSV saturation). | The variant that moves the hue from 36–40° toward 180–230° and roughly doubles the saturation names the dominant cause. Report all four numbers. |
| T2 | 7 | Render frames 546 and 587 at 320×180 with Glossy, Diffuse, Emission and Normal passes. Build a sea mask (`lighting_rigs.render_mask`) and run `light_qc.py FRAME --mask SEA`. | The brown pixels are traced to one pass and one reflected object. After the fix, sea-mask pixels with hue 15–35° and value < 0.35 number 0. |
| T3 | 3b | Frames 580–588. (a) Count droplet blobs at least 2 px across on a droplet-only pass. (b) Render 584 with an 8-sample sub-frame accumulation, or Cycles blur on cut-aware keys. | The fastest droplets streak at least 3 px. Two frames after contact, droplet pixels within 2 px of the gold mask number 0 (no beading). |
| T4 | 2 (is a simulation worth it) | One Mantaflow FLIP of the strike only, at resolution about 64, in a scratch .blend. Compare its crown with the analytic `CROWN`, and time it with `render_bench.py`. | Report the difference in peak height and in peak frame, and the cost in seconds per frame. The Director decides whether the cost buys the look. |
| T5 | Director's "touch … before" | Without Blender: evaluate `r02_plan.plan(F)` for F 505–640 (pure Python + numpy). Export each symbol's lowest point as **height above the local sea surface** (`proc_plan.waves` + `wake` at that x, y) into a STARFRAME `track.json`. Run `motion_qc.py --support-z 0`. | MOT-PENETRATION and MOT-HOVER report each contact symbol reaching the surface within its contact window. Adinkrahene and Gye Nyame never touch. Hover before contact starts "from a lower level" than in r11: report the height as a number. |
| T6 | Overall | `review_pack.py` on frames 505–640 of the r12d MP4, with `--compare` against the fixed version. | The Director watches at speed with sound. Record the verdict verbatim (`gate.py approve --quote`). |

## 6. What would count as fixed

**Measurable**
- **Sea colour.** In the lower 45 % of B09–B11 the hue of the mean is 180–230°, my reading of "steel-navy, deep cyan". LIGHT-SEPARATION between the gold and the surrounding sea is at least 0.12 (`light_qc.py`).
- **Blobs.** The brown-blob pixel count (T2 definition) is 0 in B09–B11.
- **Spray.** Peak droplet streaks are at least 3 px, and there is no beading two frames after contact (T3).
- **Contact.** The T5 plan check shows contact for Sankofa, Dwennimmen and Akoma, and no contact for the other two.
- **Framing.** No contact symbol is cut by the frame edge on the first frame of a shot. The 565 case fails this now.

**What only the Director can judge, at normal speed with sound**
- Whether each contact is "natural" and "physically convincing".
- Whether the strike has weight.
- Whether the sea reads as sea.
- Whether the hover "start[s] from a lower level" as asked on 19 Nov.

## 7. Reusable lesson

Water reads as water from its colour and depth cues before it reads from motion. Check the sea's hue on one still, including any haze or emission over it, before animating contacts. Clear, sharp spheres without motion blur read as beads, not spray.
