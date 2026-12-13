set -u
# v12 QC: v11's qc_v11.sh with 436 frames, the cut at f275 and every window after f188 moved +28 frames (+1.167 s).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/v12
SK=../../../../../.claude/skills
mkdir -p qc
~/.local/bin/ffmpeg -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_v12.mp4 && echo mp4 ok
python3 $SK/cinematography/scripts/camera_qc.py track_A.json --out qc/camera_A --subject Focus | tail -1
python3 $SK/cinematography/scripts/camera_qc.py track_B.json --out qc/camera_B --subject T1 --ease-ends | tail -1
python3 $SK/cinematography/scripts/cut_qc.py cutlist.json --out qc/cut | tail -1
N=$(python3 -c "import json;print(','.join(json.load(open('track_beams.json'))['objects'].keys()))")
python3 $SK/animation-motion/scripts/motion_qc.py track_beams.json --out qc/motion_beams --objects $N | tail -1
python3 $SK/film-quality-production/scripts/video_motion.py blocking_v12.mp4 --out qc/video_motion --fps 24 --cuts 275 | tail -1 || true
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_v12.mp4 --out qc/media --fps 24 --frames 436 --width 320 --height 180 --audio none --allow-black 0-0.5,17.92-18.17 | tail -1 || true
mv qc/media.md qc/media_planwindows.md; mv qc/media.json qc/media_planwindows.json; [ -f qc/media_raw.json ] && mv qc/media_raw.json qc/media_planwindows_raw.json
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_v12.mp4 --out qc/media_beatwindows --fps 24 --frames 436 --width 320 --height 180 --audio none --allow-black 0-1.0,17.77-18.17 --allow-freeze 0-1.0,14.67-16.97 | tail -1 || true
cd ../../.. && python3 scripts/plan_qc.py stages/blocking/v12 | head -1
python3 stages/blocking/v05/diag/pse_proxy.py stages/blocking/v12/frames | tail -3
