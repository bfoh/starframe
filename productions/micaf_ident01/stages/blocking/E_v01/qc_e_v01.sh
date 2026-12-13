set -u
# Direction E 'FIRST LIGHT' blocking proof E_v01: post, encode, measure, review pack (system python + ffmpeg).
# Frames come from scripts/blocking_e.py (Blender, run separately, one job at a time).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/E_v01
SK=../../../../../.claude/skills
SC=../../../scripts
FF=~/.local/bin/ffmpeg
CUTS=97,169,193
mkdir -p qc review
nice -n 19 python3 $SC/blocking_e_post.py . > post.log 2>&1; echo "post: $(grep -c SF_POST post.log) frames"
$FF -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_E_v01.mp4 && echo mp4 ok
for s in S1a S1b S2 S3; do echo -n "camera $s: "; python3 $SK/cinematography/scripts/camera_qc.py tracks/cam_$s.json --out qc/camera_$s | tail -1; done
python3 $SK/cinematography/scripts/cut_qc.py cutlist.json --out qc/cut | tail -1
python3 $SK/film-quality-production/scripts/video_motion.py blocking_E_v01.mp4 --out qc/video_motion --fps 24 --cuts $CUTS | tail -1 || true
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_E_v01.mp4 --out qc/media --fps 24 --frames 432 --width 384 --height 160 --audio none --allow-black 0-0.6,17.5-18.0 --allow-freeze 7.0-8.0,12.9-16.75,17.8-18.0 | tail -1 || true
python3 $SC/blocking_e_measure.py . > qc/measure.log 2>&1; echo "measure: $?"
python3 $SK/film-quality-production/scripts/review_pack.py blocking_E_v01.mp4 --out review --fps 24 \
  --title "MICAF ident 01 - Direction E 'First Light' - blocking proof E_v01" \
  --intent "At first light a field of sleeping mirrors (face-down, bronze backs up) wakes: low in the outer rows the camera pushes toward the sunrise; the outermost mirror turns over first and, as it settles, throws the sun straight into the lens (white). Out of the white we look the other way, along the light: the mirrors turn over in one wave running away from us toward a black stone stele, and every mirror's beam swings up and over onto a dark metal M at the stele's crown; the camera rises and swings aside to see the beams converge. Cut to the M's own point of view: the field blazes with suns. Cut to the M, close, face on: it kindles at its right edge, the heat spreads into the brand's red-to-orange gradient as the camera pulls straight back; the last mirrors strike its two cuts white; the camera lands on the lock-up, the world stops down to black, MICAF STUDIOS fades in beneath, holds, leaves, and the M cools to black left to right. It should feel like a sunrise ritual: inevitable, elegant, mythic, not a solar-energy advert." \
  --qc qc/media.json qc/video_motion.json | tail -2
