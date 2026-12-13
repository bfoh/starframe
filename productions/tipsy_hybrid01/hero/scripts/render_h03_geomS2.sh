#!/bin/zsh
# A3: frame A (and C's ID pass) with the smoothing proposal C2_smooth_v2, same world/camera as H03 v2.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_v3_opts_v2.sh
A_CAM=(--opt cam=18,-2,23 --opt tgt=6,0.5,15 --opt fstop=1.8 --opt exposure=-1.3)
C_CAM=(--opt cam_z=5 --opt exposure=-0.6)
G=(--opt geom=smooth --opt smooth_set=C2_smooth_v2)
run(){
  for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
  nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- "$@" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
}
run --comp A --look id --out renders/H03_A_v2_geomS2_id --samples 16 $W $A_CAM $G
run --comp C --look id --out renders/H03_C_v2_geomS2_id --samples 16 $W $C_CAM $G
run --comp A --out renders/H03_A_v2_geomS2 --samples 128 --blend scenes/H03_A_v2_geomS2.blend $W $A_CAM $G
echo GEOMS2_DONE
