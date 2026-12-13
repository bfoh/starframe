#!/bin/zsh
# After run_testA.sh: measure Test A, build the DRAFT reference kit, prepare (not submit) the Seedance task,
# and exercise the Test C tooling on a SIMULATED plate. 22 Nov 2026.
set -e
cd "${0:A:h}/.."
export PATH=$HOME/.local/bin:$PATH
SK=../../.claude/skills
PIPE=$SK/blender-seedance-cinematic-pipeline/scripts
FQ=$SK/film-quality-production/scripts
WORD=../tipsy_proof02/brand/candidates/C2_PRESTIGE_WIDE_REFINED
echo "== camera_qc"
python3 $SK/cinematography/scripts/camera_qc.py stages/track_v1.json --out qc/camera_qc_v1 --ease-ends --subject T --static T I P S Y 2>&1 | tail -3
python3 $SK/cinematography/scripts/camera_plot.py stages/track_v1.json --out qc/camera_path_v1 --subject T --every 12 --title "H01 Test A v1" 2>&1 | tail -1
echo "== lock-up silhouette vs C2 wordmark"
python3 - <<'PY'
import numpy as np; from PIL import Image
a = np.asarray(Image.open("stages/testA_id_v1/f0120.png").convert("RGB"))
m = (a[..., 0] > 20).astype(np.uint8) * 255
rgba = np.zeros(a.shape[:2] + (4,), np.uint8); rgba[..., :3] = 255; rgba[..., 3] = m
Image.fromarray(rgba, "RGBA").save("qc/lockup_identity_rgba_f0120.png")
PY
python3 $SK/studio-identity-typography/scripts/silhouette_compare.py $WORD/word_mask.png qc/lockup_identity_rgba_f0120.png --out qc/silhouette_v1 --align bbox 2>&1 | tail -4
echo "== video motion + review pack (normal speed)"
ffmpeg -nostdin -v error -y -framerate 24 -start_number 1 -i stages/testA_beauty_v1/f%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p qc/testA_v1.mp4
python3 $FQ/video_motion.py qc/testA_v1.mp4 --out qc/video_motion_v1 --fps 24 2>&1 | tail -3
python3 $FQ/review_pack.py stages/testA_beauty_v1 --out review/testA_v1 --fps 24 --title "TIPSY Hybrid Pilot H01, Test A v1 (Blender only)" \
  --intent "Only the camera moves: from low and close at the foot of the T it arcs right and rises in one continuous move, slows to a stop on the frontal view of the whole word TIPSY and holds for the last second. The letters never move." 2>&1 | tail -2
echo "== reference kit (DRAFT)"
python3 $PIPE/build_kit.py --plan stages/testA_beauty_v1/plan.json --beauty stages/testA_beauty_v1 --id stages/testA_id_v1 \
  --depth stages/testA_id_v1/depth --keyframes stages/keyframes_v1 --opening 1 --ending 120 --hero 40 \
  --identity-asset $WORD/word_3d.json --rights seedance/rights.json --ref-fg F7F6F2 --ref-bg 080E27 --out kit/H01_v1 || true
echo "== Seedance task plan (NOT submitted)"
python3 $PIPE/seedance_task.py --spec seedance/shot_spec_H01.json --kit kit/H01_v1 --out seedance/H01_v1
echo "== Test C tooling on a SIMULATED plate (not Seedance)"
python3 scripts/simulate_plate.py stages/testA_beauty_v1 stages/sim_plate_v1
python3 $PIPE/hybrid_qc.py --blender stages/testA_beauty_v1 --generated stages/sim_plate_v1 --identity-masks kit/H01_v1/06_masks/identity --out qc/hybrid_sim_plate_v1 || true
python3 $PIPE/composite_identity.py --plate stages/sim_plate_v1 --blender stages/testA_beauty_v1 --identity-masks kit/H01_v1/06_masks/identity \
  --letters-masks kit/H01_v1/06_masks/letters --layer letters --match-creative --out stages/sim_composite_v1 --mp4
python3 $PIPE/hybrid_qc.py --blender stages/testA_beauty_v1 --generated stages/sim_composite_v1 --identity-masks kit/H01_v1/06_masks/identity --out qc/hybrid_sim_composite_v1 --sbs || true
echo MAKE_KIT_DONE
