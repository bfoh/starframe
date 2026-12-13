#!/bin/zsh
# H03 keyframes v2: one shared world (world_v3.py + world_v3_opts_v2.sh), three cameras, 1280x720 look-dev stills,
# Cycles CPU, nice 19, ONE job at a time, each started only when free disk > 3.5 GB (macOS swap shares the disk).
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_v3_opts_v2.sh
A_CAM=(--opt cam=18,-2,23 --opt tgt=6,0.5,15 --opt fstop=1.8 --opt exposure=-1.3)
B_CAM=(--opt cam=44,-4.5,0.5 --opt tgt=-40,16,13 --opt exposure=-1.3)
C_CAM=(--opt cam_z=5 --opt exposure=-0.6)
run(){
  for i in {1..720}; do [ $(df -k ~ | tail -1 | awk '{print $4}') -gt 3500000 ] && break; sleep 10; done
  echo "start $(date +%H:%M) $*" | cut -c1-80
  nice -n 19 ~/.local/bin/blender36 -b --factory-startup --python-exit-code 1 --python scripts/world_v3.py -- "$@" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3
}
run --comp C --out renders/H03_C_v2 --samples 128 --blend scenes/H03_C_v2.blend $W $C_CAM
run --comp B --out renders/H03_B_v2 --samples 128 --blend scenes/H03_B_v2.blend $W $B_CAM
run --comp A --out renders/H03_A_v2 --samples 128 --blend scenes/H03_A_v2.blend $W $A_CAM
run --comp A --out renders/H03_A_smooth_v2 --samples 128 --blend scenes/H03_A_smooth_v2.blend $W $A_CAM --opt geom=smooth
run --comp A --look id --out renders/H03_A_v2_id --samples 16 $W $A_CAM
run --comp B --look id --out renders/H03_B_v2_id --samples 16 $W $B_CAM
run --comp C --look id --out renders/H03_C_v2_id --samples 16 $W $C_CAM
run --comp A --look id --out renders/H03_A_smooth_v2_id --samples 16 $W $A_CAM --opt geom=smooth
run --comp C --look id --out renders/H03_C_smooth_v2_id --samples 16 $W $C_CAM --opt geom=smooth
echo H03_V2_DONE
