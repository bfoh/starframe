"""Rasterise project_target.py output (4x supersampled, box-filtered) to a mask PNG. system python."""
import json, sys
from PIL import Image, ImageDraw
d = json.load(open(sys.argv[1])); W, H = d["size"]; SS = 4
im = Image.new("L", (W * SS, H * SS), 0); dr = ImageDraw.Draw(im)
for p in d["polys"]:
    dr.polygon([(x * SS, y * SS) for x, y in p["pts"]], fill=0 if p["hole"] else 255)
im.resize((W, H), Image.BOX).save(sys.argv[2])
