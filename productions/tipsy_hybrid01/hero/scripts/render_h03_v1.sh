#!/bin/zsh
# H03 keyframes v1 (Director's H02 revision order, 22 Nov 2026): one shared world (world_v3.py + world_v3_opts.sh),
# three cameras, 1280x720 look-dev stills, Cycles CPU, nice 19. Plus the A3 smoothed-geometry alternative and ID passes.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
source scripts/world_v3_opts.sh
B=~/.local/bin/blender36
S=scripts/world_v3.py
CARDS=(--opt card_top=8 --opt card_red=10 --opt card_champ=6)
A_CAM=(--opt cam=9,-3,16 --opt tgt=16,4,8 --opt fstop=1.8 --opt exposure=-1.3)
B_CAM=(--opt cam=44,-6,0.9 --opt tgt=-40,5,11 --opt exposure=-1.3)
C_CAM=(--opt exposure=-0.8)
run(){ nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- "$@" 2>&1 | grep -E "SF_STOP|Error|Traceback" | head -3; }
run --comp C --out renders/H03_C_v1 --samples 128 --blend scenes/H03_C_v1.blend $W $CARDS $C_CAM
run --comp B --out renders/H03_B_v1 --samples 128 --blend scenes/H03_B_v1.blend $W $CARDS $B_CAM
run --comp A --out renders/H03_A_v1 --samples 128 --blend scenes/H03_A_v1.blend $W $CARDS $A_CAM
run --comp A --out renders/H03_A_smooth_v1 --samples 128 --blend scenes/H03_A_smooth_v1.blend $W $CARDS $A_CAM --opt geom=smooth
run --comp A --look id --out renders/H03_A_v1_id --samples 16 $W $A_CAM
run --comp B --look id --out renders/H03_B_v1_id --samples 16 $W $B_CAM
run --comp C --look id --out renders/H03_C_v1_id --samples 16 $W $C_CAM
run --comp A --look id --out renders/H03_A_smooth_v1_id --samples 16 $W $A_CAM --opt geom=smooth
run --comp C --look id --out renders/H03_C_smooth_v1_id --samples 16 $W $C_CAM --opt geom=smooth
echo H03_DONE
