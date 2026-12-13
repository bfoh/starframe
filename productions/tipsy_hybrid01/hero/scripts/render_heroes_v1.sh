#!/bin/zsh
# Hero compositions v1 (22 Nov 2026): three 1280x720 stills + C ID pass. Lookdev stage, Cycles CPU, nice 19.
cd "${0:A:h}/.."
export SF_GATES=$PWD/../gates.json
B=~/.local/bin/blender36
S=scripts/hero_scene.py
C_OPTS=(--opt lens=28 --opt cam_z=1.5 --opt mid=0.56 --opt cam_dx=0 --opt key_loc=40,-45,60 --opt key_size=30 --opt key_size_y=15
        --opt key=0.1 --opt top=0.5 --opt fill=0.2 --opt rim=1 --opt exposure=-0.4 --opt floor_col=0.0015,0.0017,0.0028
        --opt refl=0.12 --opt floor_rough=0.12 --opt pool=1.5)
A_OPTS=(--opt cam=8.5,-2.5,5 --opt tgt=14,0.5,10.5 --opt lens=50 --opt fstop=2.8 --opt key_loc=52,-4,24 --opt key=0.22
        --opt strip=0.8 --opt rim=2.0 --opt exposure=-0.55)
B_OPTS=(--opt cam=48,-14,1.2 --opt sun_az=-62 --opt sun_el=6 --opt sun=5 --opt haze=0.0025 --opt haze_h=25 --opt fill=0.12
        --opt sky=0.7 --opt horizon=0.42,0.13,0.05 --opt zenith=0.006,0.012,0.045)
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --comp C --out renders/C_v1 --samples 128 --blend scenes/hero_C_v1.blend $C_OPTS | grep -E "SF_DONE|SF_STOP|Error"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --comp C --look id --out renders/C_v1_id --samples 16 $C_OPTS | grep -E "SF_DONE|SF_STOP|Error"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --comp A --out renders/A_v1 --samples 160 --blend scenes/hero_A_v1.blend $A_OPTS | grep -E "SF_DONE|SF_STOP|Error"
nice -n 19 $B -b --factory-startup --python-exit-code 1 --python $S -- --comp B --out renders/B_v1 --samples 128 --blend scenes/hero_B_v1.blend $B_OPTS | grep -E "SF_DONE|SF_STOP|Error"
echo HEROES_DONE
