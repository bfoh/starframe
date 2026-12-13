# H04 lighting studies at the H03 B and C cameras (Director's H04 order, Part 2)

**Scope:** two studies only, on the **unchanged** H03 B and C cameras, the C2 master letters and the H03 v3 world.

**Settings:** the same as H03 v3, so the numbers compare directly:
- 1280x720, 128 spp, Cycles CPU, `nice 19`;
- one Blender job at a time;
- 17–23 min per frame.

**Look first:** `review/H04_lighting_sheet.png`, with columns H03 | L1 | L2, rows B and C, and the measured values under each frame.

| | Frames | Scenes |
|---|---|---|
| L1 Sculptural raking key | `renders/H04_L1_B/B_0001.png`, `renders/H04_L1_C/C_0001.png` | `scenes/H04_L1_{B,C}.blend` |
| L2 Premium reflected environment | `renders/H04_L2_B/B_0001.png`, `renders/H04_L2_C/C_0001.png` | `scenes/H04_L2_{B,C}.blend` |
| H03 reference (untouched) | `renders/H03_{B,C}_v3/` | `scenes/H03_{B,C}_v3.blend` |

**Option sets:** `scripts/world_h04_opts.sh`. Everything new in `world_v3.py` defaults to off, so H03 v3 still reproduces.

**Shared by both studies** (the `H04` set):
- **glow** 0.015;
- **sky** 0.6, which gives a darker backdrop: C backdrop 0.149 → 0.106–0.122;
- **floor_size** 1700, so the floor ends inside the haze. This goes with the B horizon step falling from 0.054 to 0.027–0.031. That the floor's edge beyond the haze was causing the hard horizon is **suspected**, not tested on its own.

**What each study adds:**
- **L1:** a large raking area light from the right (rake=7, invisible to glossy rays, so it never mirrors in the floor or the gold), with the key cut to 0.15 and the sidewalls changed to semi-metallic satin.
- **L2:** two large emissive reflection cards with vertical gradients, placed by a reflection-direction pass (`scripts/refl_dirs_h04.py`) where the visible sidewalls mirror. Sidewalls fully metallic, base 0.16, roughness 0.22–0.30.

## MEASURED (`qc/H04_light_final.json`; luma, display-referred, masks from the H03 v3 ID passes)
| | H03 | L1 | L2 |
|---|---|---|---|
| **B** dark sidewall median | 0.012 | 0.079 | **0.084** |
| **B** sidewall detail (p90 − p10) | 0.016 | 0.040 | **0.158** |
| **B** sidewall / environment | 0.09 | 0.41 | **0.68** |
| **B** black level (frame p1) | 0.0042 | **0.0356** (lifted 8×) | 0.0042 (kept) |
| **B** horizon step | 0.054 | 0.027 | 0.031 |
| **B** front median | 0.730 | 0.879 | 0.727 |
| **B** bevel clipping | 0.02 % | 0.00 % | 0.02 % |
| **C** front median | 0.800 | 0.887 | 0.797 |
| **C** front top-to-bottom falloff | 0.149 | **0.049** (flattened) | 0.150 (kept) |
| **C** backdrop | 0.149 | 0.122 | **0.106** |
| **C** front / environment (contrast) | 6.32 | 5.93 | **7.15** |
| **C** floor reflection / front | 0.198 | 0.261 | 0.219 |
| **C** black level (frame p1) | 0.043 | 0.079 | 0.048 |
| **C** gold saturation (bevel) | 0.54 | 0.52 | 0.55 |
| **C** bevel clipping | 0.04 % | 0.00 % | 0.05 % |

## What the frames show (OBSERVED, `review/H04_lighting_sheet.png`)
- **L1:**
  - It brightens the fronts and lifts everything else: floor, backdrop and sidewalls go grey together.
  - In B, the Y's wall becomes a flat dark grey, not graded metal.
  - In C, the fronts lose their top-to-bottom modelling and the floor washes grey.
  - It reveals thickness by lifting the shadows, which is the "concealment by exposure" problem in reverse.
- **L2:**
  - In B, the Y's wall becomes a smooth graphite gradient while the deep blacks and the floor stay where H03 had them. This is the change the order asked for: "controlled grazing light and a broad reflection source… preserve black levels and material depth".
  - In C, the backdrop is darker and less "generic blue", and the word separates more from it.
  - **Defect, MEASURED:** the C floor's bottom-right corner is lifted from 0.044 to **0.196**, a warm grey wash. This is reflection card rc1 seen in the floor; by the mirror geometry its left end lies about 16° inside C's frame edge.

## Recommendation: L2, with the corrected card (option set `L2R`)
L2 is the only study that improves the primary weakness (B) **without** lifting black levels or flattening C.

**The correction (one change):** rc1 narrowed from 200 to 120 m and moved right, so its floor reflection leaves frame C.

**Verified at probe size** (480x270, 32 spp, `probes/h04_p4_L2` vs `h04_p4_L2n`, `qc/H04_light_p4.json`):

| | L2 | L2R |
|---|---|---|
| C floor bottom-right corner | 0.195 | **0.074** (H03 0.044) |
| B sidewall median | 0.084 | 0.078 |
| B sidewall detail | 0.160 | 0.149 |
| C front / environment | 7.12 | 7.80 |

Everything else is unchanged.

**Not yet rendered at 1280x720 / 128 spp:** about 40 min for B and C. I have not started it, because the order says to prove the reveal in motion first.

## Still not right (for your decision, not fixed)
- **C front lighting is not yet sculptural** in either study. L2 keeps H03's falloff (0.150) but adds no modelling across the faces (across-word spread 0.031). The order's "improve the sculptural front lighting" is still open.
- **The C floor stays somewhat lifted:** with L2R the bottom-right corner is 0.074, against 0.044 in H03.
- **Probe vs full-size bias:** the 32 spp probes read 0.8 % bevel clipping in C where full renders read 0.05 %, and their gold saturation reads 0.39 where full renders read 0.55. Only full-size numbers are compared with H03 here.
- **A** was not studied. The order's Part 2 named B and C only.
