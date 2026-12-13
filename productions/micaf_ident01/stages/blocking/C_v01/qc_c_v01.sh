set -u
# Direction C blocking motion test v01: encode, measure, review pack (system python + ffmpeg; Blender only for the masks).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/C_v01
SK=../../../../../.claude/skills
FF=~/.local/bin/ffmpeg
CUTS=53,82,115,142,166,183
mkdir -p qc review
$FF -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_C_v01.mp4 && echo mp4 ok
# plan checks (re-run so the report reflects the rendered version of the script)
for s in S1 S2 S3 S4 S5 S6 S7; do echo -n "camera $s: "; python3 $SK/cinematography/scripts/camera_qc.py tracks/cam_$s.json --out qc/camera_$s --subject Bridge | tail -1; done
python3 $SK/cinematography/scripts/cut_qc.py cutlist.json --out qc/cut | tail -1
ZB=$(python3 -c "import json;T=json.load(open('tracks/pieces.json'));print(min(T['objects']['RedPillar']['min_z']))")
python3 $SK/animation-motion/scripts/motion_qc.py tracks/pieces.json --out qc/motion_pillars --objects RedPillar,OrangePillar --support-z $ZB | tail -1
python3 $SK/animation-motion/scripts/motion_qc.py tracks/pieces.json --out qc/motion_bridge --objects Bridge | tail -1
# picture checks
python3 $SK/film-quality-production/scripts/video_motion.py blocking_C_v01.mp4 --out qc/video_motion --fps 24 --cuts $CUTS | tail -1 || true
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_C_v01.mp4 --out qc/media --fps 24 --frames 360 --width 432 --height 180 --audio none --allow-black 0-0.6,14.85-15.0 --allow-freeze 10.40-10.65,12.10-14.20 | tail -1 || true
# review pack (normal speed, every frame, critic brief)
python3 $SK/film-quality-production/scripts/review_pack.py blocking_C_v01.mp4 --out review --fps 24 \
  --title "MICAF ident 01 - Direction C 'The Bridge slides home' - blocking motion test v01" \
  --intent "Three dark monoliths in a dark world; the Bridge rises out of the floor and up its own diagonal between the two pillars like a keystone while the pillars close in, light blazing through the narrowing gaps until the last light is squeezed to a hairline and the Bridge seats (f180). Then one continuous arc into the frontal lock-up, the world falls away, the faces glow to the brand gradient, MICAF STUDIOS fades in and holds, and the exit takes the faces and type first and the light in the cuts last. It should feel heavy, monumental and inevitable, not floaty." \
  --qc qc/media.json qc/video_motion.json | tail -2
