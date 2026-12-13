"""MC-C opening-pose search (system python: numpy + Pillow). For a candidate camera start pose, rasterise at 480x270:
the four fragments (front faces, homothety about H) and their shadow on the back wall (y = 30) from the view light L.
Reports: shadow fully in frame, share of the shadow hidden by fragments, fragments in frame, and the bbox-normalised
shape IoU of the fragments against the final mark (lower = more abstract at the start)."""
import math, itertools, sys
import numpy as np
from PIL import Image, ImageDraw
H = np.array([0, -40, 6.]); M = np.array([0, 0, 6.]); LE = 0.5; L = H + np.array([0, -LE, 0]); WALL_Y = 30.0
W, Ht = 480, 270
def arc(r_out, r_in, a0, a1, n=64):
    a0, a1 = math.radians(a0), math.radians(a1)
    return [(r_out*math.cos(a0+(a1-a0)*i/n), r_out*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)] + \
           [(r_in*math.cos(a1-(a1-a0)*i/n), r_in*math.sin(a1-(a1-a0)*i/n)) for i in range(n+1)]
def disc(r, cx=0, cy=0, n=64): return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
c45 = 3.45*math.cos(math.pi/4)
FR = [(arc(4, 2.9, 75, 205), 0.0), (arc(4, 2.9, 235, 375), 9.0), (disc(1.5), -14.0), (disc(0.55, c45, c45), 18.0)]
def world(poly, dy):
    k = (40+dy)/40
    return [H + k*(M + np.array([x, 0, z]) - H) for x, z in poly]
def cam_basis(cam, tgt):
    f = tgt-cam; f /= np.linalg.norm(f); r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); return f, r, u
def proj(cam, basis, P, lens=50, sensor=36):
    f, r, u = basis; d = P-cam; x, y, z = d@r, d@u, d@f; k = lens/sensor*W
    return (W/2 + k*x/z, Ht/2 - k*y/z)
def raster(polys):
    im = Image.new("L", (W, Ht), 0); dr = ImageDraw.Draw(im)
    for p in polys: dr.polygon(p, fill=255)
    return np.asarray(im) > 0
def big_raster(polys, pad=400):
    im = Image.new("L", (W+2*pad, Ht+2*pad), 0); dr = ImageDraw.Draw(im)
    for p in polys: dr.polygon([(x+pad, y+pad) for x, y in p], fill=255)
    a = np.asarray(im) > 0; return a, a[pad:pad+Ht, pad:pad+W]
def norm(mask, s=128):
    ys, xs = np.nonzero(mask)
    if len(xs) == 0: return np.zeros((s, s), bool)
    c = Image.fromarray((mask[ys.min():ys.max()+1, xs.min():xs.max()+1]*255).astype(np.uint8)).resize((s, s)); return np.asarray(c) > 127
def iou(a, b): u = (a | b).sum(); return (a & b).sum()/u if u else 0
final = raster([[proj(H, cam_basis(H, M), p) for p in world(poly, dy)] for poly, dy in FR]); fn = norm(final)
def evaluate(cam, tgt):
    b = cam_basis(cam, tgt)
    frag = [[proj(cam, b, p) for p in world(poly, dy)] for poly, dy in FR]
    sh = []
    for poly, dy in FR:
        pts = []
        for p in world(poly, dy):
            t = (WALL_Y - L[1])/(p[1]-L[1]); pts.append(proj(cam, b, L + t*(p-L)))
        sh.append(pts)
    fb, fin = big_raster(frag); sb, sin_ = big_raster(sh)
    return dict(shadow_in_frame=sin_.sum()/max(sb.sum(), 1), frag_in_frame=fin.sum()/max(fb.sum(), 1),
                shadow_hidden=(sin_ & fin).sum()/max(sin_.sum(), 1), iou_shape=iou(norm(fin), fn))
if __name__ == "__main__":
    rows = []
    for az, z, d, ax, az_ in itertools.product((22, 30, 38, -22, -30), (4, 12, 20), (30, 34), (-1, 0, 2, 4), (0, 3)):
        a = math.radians(az); cam = np.array([d*math.sin(a), -d*math.cos(a), z]); tgt = M + np.array([ax, 0, az_])
        e = evaluate(cam, tgt); rows.append((az, z, d, ax, az_, e))
    ok = [r for r in rows if r[5]["shadow_in_frame"] > 0.99 and r[5]["frag_in_frame"] > 0.99]
    ok.sort(key=lambda r: (r[5]["shadow_hidden"], r[5]["iou_shape"]))
    print("v2 opening (az 22, z 4, d 30, aim x-1 y-3):", {k: round(v, 3) for k, v in evaluate(np.array([30*math.sin(math.radians(22)), -30*math.cos(math.radians(22)), 4.]), M + np.array([-1, -3, 0])).items()})
    for r in ok[:12]: print(r[:5], {k: round(v, 3) for k, v in r[5].items()})
