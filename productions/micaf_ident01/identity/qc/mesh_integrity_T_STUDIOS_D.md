# Geometry integrity: T_STUDIOS_D

Subject: `T_STUDIOS_D`  
Created: 2026-11-30T20:09:35  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| GEO-MANIFOLD | 0 | == 0 | PASS | closed solids must be watertight (bevels, booleans, 3D print) |
| GEO-LOOSE | 0 | == 0 | PASS | stray vertices break bounds, origins and exports |
| GEO-DEGENERATE | 0 | == 0 | PASS | zero-area faces shade black and break bevels |
| GEO-DOUBLES | 0 | == 0 | PASS | doubled vertices = seams that catch light as cracks |
| GEO-WINDING | 0 | == 0 | PASS | inconsistent normals flip shading across an edge |
| GEO-SELF-INTERSECT | 0 | == 0 | PASS | interpenetrating faces flicker and bevel badly |
| GEO-VOLUME-SIGN | 0.0005785 | > 0 | PASS | negative volume = normals point inward |
| GEO-SCALE | False | == False | PASS | apply scale before bevels / measurements |
| GEO-BEVEL-HIGHLIGHT | 0.0885 | <= 0.05 | FAIL | share of edge length with dihedral > 60 deg; polished metal needs bevels to carry highlights |

## Notes

- verts 164, faces 246 (tris 164, ngons 0), dims [0.14144, 0.103121, 0.06], flat_face_frac 0.273 on Z
