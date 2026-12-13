"""Median R, G and hue of the burst's single-colour sides on one frame: left (theta 150..180, -180..-140) and right
(theta -40..10), outside the M's bounding box. python3 side_rgb.py FRAME.png"""
import sys
import numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
Y = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
mx, mn = a.max(2), a.min(2)
sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
vp = (158.7, 71.1)
o = (Y > 40) & (sat > 0.3) & ~((xx >= 80) & (xx <= 240) & (yy >= 50) & (yy <= 160))
ang = np.degrees(np.arctan2(vp[1] - yy, xx - vp[0]))
for nm, m in (("left", o & ((ang >= 150) | (ang <= -140))), ("right", o & (ang >= -40) & (ang <= 10))):
    r, g = a[..., 0][m], a[..., 1][m]
    print(sys.argv[1].split('/')[-3], nm, "n", int(m.sum()), "R med %.0f p90 %.0f" % (np.median(r), np.percentile(r, 90)),
          "G med %.0f p90 %.0f" % (np.median(g), np.percentile(g, 90)), "clipped R share %.2f" % (r >= 254).mean())
