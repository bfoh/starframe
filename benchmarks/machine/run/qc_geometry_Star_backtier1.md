# Geometry integrity: Star_backtier1

Subject: `Star_backtier1`  
Created: 2026-11-20T19:20:26  
Result: **PASS** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| GEO-MANIFOLD | 0 | == 0 | PASS | closed solids must be watertight (bevels, booleans, 3D print) |
| GEO-LOOSE | 0 | == 0 | PASS | stray vertices break bounds, origins and exports |
| GEO-DEGENERATE | 0 | == 0 | PASS | zero-area faces shade black and break bevels |
| GEO-DOUBLES | 0 | == 0 | PASS | doubled vertices = seams that catch light as cracks |
| GEO-WINDING | 0 | == 0 | PASS | inconsistent normals flip shading across an edge |
| GEO-SELF-INTERSECT | 0 | == 0 | PASS | interpenetrating faces flicker and bevel badly |
| GEO-VOLUME-SIGN | 0.003971 | > 0 | PASS | negative volume = normals point inward |
| GEO-SCALE | False | == False | PASS | apply scale before bevels / measurements |
| GEO-BEVEL-HIGHLIGHT | 0 | <= 0.05 | PASS | share of edge length with dihedral > 60 deg; polished metal needs bevels to carry highlights |

## Notes

- verts 240, faces 256 (tris 36, ngons 0), dims [0.619953, 0.58961, 0.03], flat_face_frac 0.491 on Y
