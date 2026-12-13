set -u
# Direction B blocking motion test v03: encode, measure, review pack (system python + ffmpeg; Blender only for the masks).
cd /Users/ebenezerbarning/Desktop/STARFRAME/productions/micaf_ident01/stages/blocking/B_v03
SK=../../../../../.claude/skills
FF=~/.local/bin/ffmpeg
mkdir -p qc review
$FF -nostdin -y -loglevel error -framerate 24 -i frames/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 -movflags +faststart blocking_B_v03.mp4 && echo mp4 ok
# plan checks: the camera never rotates (always looks +Y). Push: subject = the opening M's Bridge; tunnel: no subject
# (the far M is the target, 6.7-12 % of the width; v03 tunnel = f113-167); landing (f168 on): subject = the
# landing M's Bridge
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_readable+push.json" --out qc/camera_push --subject Open_Bridge | tail -1
python3 $SK/cinematography/scripts/camera_qc.py tracks/cam_tunnel.json --out qc/camera_tunnel | tail -1
python3 $SK/cinematography/scripts/camera_qc.py "tracks/cam_landing+lockup.json" --out qc/camera_landing --subject Bridge | tail -1
# picture checks: v02 has no cut (no hidden join), so none is declared
python3 $SK/film-quality-production/scripts/video_motion.py blocking_B_v03.mp4 --out qc/video_motion --fps 24 | tail -1 || true
# declared beats (from scripts/blocking_b3.py, not fitted to the result): black head until the red pillar
# lights (0.06 s); black tail after the faces leave (14.75 s); still while the flat M is readable: the last piece is
# home at 1.02 s and the push stays under 0.3 px per frame on the mark edge until 1.90 s (computed from the v03 speed profile: first > 0.3 px at f46, 1.917 s);
# the hold (type full at 11.20 s, exit from 14.20 s)
python3 $SK/film-quality-production/scripts/media_inspect.py blocking_B_v03.mp4 --out qc/media --fps 24 --frames 360 --width 432 --height 180 --audio none --allow-black 0-0.10,14.70-15.0 --allow-freeze 1.02-1.90,11.20-14.20 | tail -1 || true
# review pack (normal speed, every frame, critic brief)
python3 $SK/film-quality-production/scripts/review_pack.py blocking_B_v03.mp4 --out review --fps 24 \
  --compare ../B_v02/blocking_B_v02.mp4 \
  --title "MICAF ident 01 - Direction B 'The gradient opens' - blocking motion test v03" \
  --intent "A flat, graphic M on black is built piece by piece: the red pillar slides in from the left, the diagonal bridge up into place, the orange pillar from the right, each already lit as it travels. It holds readable for a moment, then one continuous frontal push starts slowly and accelerates towards the place on the mark where red turns orange. Before the colour can fill the frame, while the M's edges are still visible, the M turns into a window: through it, a tunnel of broad translucent panes at the M's own 45 degrees, in the mark's red-to-orange colours, and far down it, small, the M again. The camera goes straight through the window without slowing and on down the tunnel, the panes streaming past and fading before they reach the lens, the walls turning from red to orange, the far M growing. It leaves the tunnel and lands softly on that M, flat and frontal on black; the cuts in the mark stay dark. MICAF STUDIOS fades in under it and holds, then everything leaves to black. It should feel like one unbroken forward dive through the brand's colour to the brand, graphic and confident: no stops, no reversal, no pops, never a slideshow." \
  --qc qc/media.json qc/video_motion.json | tail -2
