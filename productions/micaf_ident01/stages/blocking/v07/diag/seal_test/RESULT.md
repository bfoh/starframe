# V27 seal test (v06 scene, camera B, 320×180, f248–252)

`seal_test.py` scales shot B's rim keys (RimU_mat and RimL_mat, v06 `RIM_B` peak 2.5, held f248–250) to peaks 2.5,
1.6, 1.2 and 1.0. The cut's interior is unchanged: 0 at f248, 1.0 from f250.
- **Halo** = px with luma > 20 outside the lock-up, which is the lit area of v06 f325 dilated 2 px. This is the rule
  of the proposed PLAN-SEAL-HALO (≤ 100).
- **Lit edge** = px with luma > 200 inside that mask: how much the seal still lights.

All MEASURED.

| Rim peak | Halo f248 / 249 / 250 / 251 / 252 | Max | Lit edge f248 / 250 |
|---|---|---|---|
| 2.5 (v06) | 423 / 621 / 877 / 545 / 20 | 877 | 570 / 951 |
| 1.6 | 33 / 154 / 413 / 182 / 0 | 413 | 486 / 912 |
| 1.2 | **2** / 30 / 188 / 72 / 0 | 188 | 446 / 887 |
| 1.0 | 0 / 1 / 102 / 33 / 0 | 102 | 420 / 875 |

**What it shows:**
- **No held peak meets the 100 px rule.** Even at 1.0, f250 has 102 px outside, because the rim adds to the white
  interior (1.0 + 1.0 = 2.0, above the glare threshold of 1.02).
- **A rim alone at 1.2** (f248, before the interior fills) leaves only 2 px.

**v07 fix (V27):** the rim lights at 1.2 at f248 and goes out over f248–250 while the interior fills over the same
frames: `RIM_B` = (247, 0), (248, 1.2), (250, 0). Rim plus interior then stays near 1.1 at f249 and 1.0 at f250. The
order "rim first, then the interior" (V3) is kept.
