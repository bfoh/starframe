# Geometry integrity: C_broken

Subject: `C_broken`  
Created: 2026-11-20T18:23:05  
Result: **FAIL** (measured checks only; this is not artistic approval)

| Check | Value | Rule | Result | Why |
|---|---|---|---|---|
| GEO-MANIFOLD | 6 | == 0 | FAIL | closed solids must be watertight (bevels, booleans, 3D print) |
| GEO-LOOSE | 0 | == 0 | PASS | stray vertices break bounds, origins and exports |
| GEO-DEGENERATE | 0 | == 0 | PASS | zero-area faces shade black and break bevels |
| GEO-DOUBLES | 3 | == 0 | FAIL | doubled vertices = seams that catch light as cracks |
| GEO-WINDING | 3 | == 0 | FAIL | inconsistent normals flip shading across an edge |
| GEO-SELF-INTERSECT | 20 | == 0 | FAIL | interpenetrating faces flicker and bevel badly |
| GEO-VOLUME-SIGN | 0.02139 | > 0 | PASS | negative volume = normals point inward |
| GEO-SCALE | False | == False | PASS | apply scale before bevels / measurements |
| GEO-BEVEL-HIGHLIGHT | 0.5665 | <= 0.05 | FAIL | share of edge length with dihedral > 60 deg; polished metal needs bevels to carry highlights |

## Notes

- verts 31, faces 32 (tris 16, ngons 0), dims [0.798887, 0.759787, 0.12], flat_face_frac 0.000 on Y
