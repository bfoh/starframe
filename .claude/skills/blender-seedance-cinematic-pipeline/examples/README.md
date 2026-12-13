# Examples

1. **Synthetic, self-contained:** `python3 -m unittest discover -s ../tests -p "test_*.py" -v`.
   - Builds a kit from generated frames.
   - Validates task shapes.
   - Plants a warped identity, flicker and a 2x camera error, and checks that each is caught.
   - Composites the exact identity back.
2. **TIPSY Hybrid Pilot 01** (`productions/tipsy_hybrid01/`; client material stays in the production, never here):
   - `scripts/h01_scene.py`: the Blender scene (C2 letters read in place), beauty and ID/depth looks.
   - `scripts/run_testA.sh`: Test A renders at 1280x720 (beauty, ID + depth, 3 keyframes).
   - `scripts/make_kit.sh`: camera_qc, silhouette, review pack, DRAFT kit, Seedance task plan, simulated-plate rehearsal.
   - `seedance/shot_spec_H01.json` and `seedance/rights.json`: filled examples of the two templates.
