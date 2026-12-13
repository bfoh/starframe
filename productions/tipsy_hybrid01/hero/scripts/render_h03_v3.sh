#!/bin/zsh
# H03 keyframes v3: the v2 cameras in world v3 (world_v3_opts_v3.sh: soft outer atmosphere, Glow 0.03, warmer champagne). ONE Blender job at a time, each
# started only when free disk > 3.5 GB (swap shares the disk). H02 and H03 v2 renders/scenes are left untouched.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_v3_opts_v3.sh
A_CAM=(--opt cam=18,-2,23 --opt tgt=6,0.5,15 --opt fstop=1.8 --opt exposure=-1.3)
B_CAM=(--opt cam=44,-4.5,0.5 --opt tgt=-40,16,13 --opt exposure=-1.3)
C_CAM=(--opt cam_z=5 --opt exposure=-0.6)
G=(--opt geom=smooth --opt smooth_set=C2_smooth_v2)
run(){
  for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
  echo "start $(date +%H:%M) $*" | cut -c1-90
  nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- "$@" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
}
# ID passes rendered 22 Nov 16:17 (geometry and cameras unchanged since):
# run --comp C --look id --out renders/H03_C_v3_id --samples 16 $W $C_CAM
# run --comp B --look id --out renders/H03_B_v3_id --samples 16 $W $B_CAM
# run --comp A --look id --out renders/H03_A_v3_id --samples 16 $W $A_CAM
# run --comp A --look id --out renders/H03_A_v3_geomS2_id --samples 16 $W $A_CAM $G
# run --comp C --look id --out renders/H03_C_v3_geomS2_id --samples 16 $W $C_CAM $G
run --comp C --out renders/H03_C_v3 --samples 128 --blend scenes/H03_C_v3.blend $W $C_CAM
run --comp B --out renders/H03_B_v3 --samples 128 --blend scenes/H03_B_v3.blend $W $B_CAM
run --comp A --out renders/H03_A_v3 --samples 128 --blend scenes/H03_A_v3.blend $W $A_CAM
run --comp A --out renders/H03_A_v3_geomS2 --samples 128 --blend scenes/H03_A_v3_geomS2.blend $W $A_CAM $G
echo H03_V3_DONE
