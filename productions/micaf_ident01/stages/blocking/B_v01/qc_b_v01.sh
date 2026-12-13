set -u
# Direction B blocking motion test v01: encode, measure, review pack (system python + ffmpeg; Blender only for the masks).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/B_v01
SK=../../../../../.claude/skills
FF=~/.local/bin/ffmpeg
JOIN=159            # the hidden join: the first pull-back frame (camera back in front of P, 10 cm from the face)
mkdir -p qc review
$FF -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_B_v01.mp4 && echo mp4 ok
# plan checks: the camera never rotates (always looks +Y), so CAM-CROSSING reports nothing; the subject is the Bridge
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_readable+push.json" --out qc/camera_push --subject Bridge | tail -1
python3 $SK/cinematography/scripts/camera_qc.py tracks/cam_sheets.json --out qc/camera_sheets | tail -1
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_pullback+lockup.json" --out qc/camera_pullback --subject Bridge | tail -1
# picture checks
python3 $SK/film-quality-production/scripts/video_motion.py blocking_B_v01.mp4 --out qc/video_motion --fps 24 --cuts $JOIN | tail -1 || true
# declared beats (from scripts/blocking_b.py, not fitted to the result): black head until the red pillar lights,
# black tail after the faces leave (14.75 s); still while the flat M is readable before the push shows (0.88-1.6 s)
# and the hold (type full at 11.50 s, exit from 14.20 s)
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_B_v01.mp4 --out qc/media --fps 24 --frames 360 --width 432 --height 180 --audio none --allow-black 0-0.15,14.70-15.0 --allow-freeze 0.88-1.60,11.50-14.20 | tail -1 || true
# the same beats, widened to where the picture measurably stops changing (the type's and the faces' curves are slow at
# their ends): checks that nothing else is black or frozen
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_B_v01.mp4 --out qc/media_beatwindows --fps 24 --frames 360 --width 432 --height 180 --audio none --allow-black 0-0.15,14.55-15.0 --allow-freeze 0.88-1.60,11.20-14.25 | tail -1 || true
# review pack (normal speed, every frame, critic brief)
python3 $SK/film-quality-production/scripts/review_pack.py blocking_B_v01.mp4 --out review --fps 24 \
  --title "MICAF ident 01 - Direction B 'The gradient opens' - blocking motion test v01" \
  --intent "A flat, graphic M on black assembles piece by piece (red pillar, the diagonal bridge, orange pillar). It holds readable for a moment, then one continuous frontal push starts slowly and accelerates into the exact place on the mark where red turns orange, until that colour band fills the frame. The surface then dissolves and the camera travels on through broad translucent sheets in the gradient's own warm hues, rushing towards a small window of the same band, which fills the frame. Out of that same colour, with no visible cut, the camera pulls back fast and lands softly on the flat frontal lock-up; the cuts in the mark stay dark. MICAF STUDIOS fades in under it and holds, then everything leaves to black. It should feel like one unbroken dive into the brand's colour and back out, graphic and confident, never a slideshow." \
  --qc qc/media.json qc/video_motion.json | tail -2
