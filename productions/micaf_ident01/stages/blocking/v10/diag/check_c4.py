# Beat durations f100-136, stripe onset vs distance from the gold line, f104 dark shape, f196-210 keystone, push scale.
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
def sat(a):
    mx=a.max(2); mn=a.min(2); return np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
H,W=180,320; yy,xx=np.mgrid[0:H,0:W]
D=sys.argv[1]; D9=sys.argv[2]
def gold(a):
    y=lum(a); s=sat(a); return (a[...,0]>=230)&(a[...,1]>=175)&(y>120)&(s>=0.3)
# mark outline at f102 (solid, lit): luma>20, filled, largest component
a102=L(D,102); m=lum(a102)>20; lab,n=ndi.label(m); big=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1)))); mark=ndi.binary_fill_holes(big)
ys,xs=np.nonzero(mark); print(f"mark outline f102: x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()} area {mark.sum()}")
# cut interior: inside the outline and dark at f112 (cut cleared, rims gone, stripes not yet)
a112=L(D,112); cut=mark&(lum(a112)<12); face=mark&~cut
print(f"cut px {cut.sum()} face px {face.sum()}")
print("1. f100-136: white in the cut (luma>200), gold px, face px dark (luma<12: gaps), lit px OUTSIDE the outline (luma>25), mark-box mean |d|")
prev=None
for f in range(100,137):
    a=L(D,f); y=lum(a)
    wcut=int((cut&(y>200)).sum()); g=int(gold(a).sum()); gap=(face&(y<12)).sum()/face.sum()
    out=int(((~ndi.binary_dilation(mark,iterations=2))&(y>25)).sum())
    d="" if prev is None else f"{np.abs(a-prev)[55:155,95:230].mean():5.2f}"
    print(f, f"white-in-cut {wcut:4d} gold {g:4d} face-gaps {gap:5.3f} outside-lit {out:5d} mbox-d {d}")
    prev=a
# 2. stripe onset vs perpendicular distance from the gold line (signed, + = screen right)
a=L(D,130); g=gold(a); gy,gx=np.nonzero(g); P=np.stack([gx,gy],1).astype(float); c=P.mean(0); w,v=np.linalg.eigh((P-c).T@(P-c)); dd=v[:,1]
nrm=np.array([-dd[1],dd[0]]); nrm=nrm if nrm[0]>0 else -nrm
# use f112 line (scale nearly same) for the distance
a=L(D,112); g=gold(a); gy,gx=np.nonzero(g); c=np.stack([gx,gy],1).mean(0)
dist=(xx-c[0])*nrm[0]+(yy-c[1])*nrm[1]
onset=np.full((H,W),999)
for f in range(108,131):
    y=lum(L(D,f)); hit=face&(y<12)&(onset==999); onset[hit]=f
print("2. first frame a face pixel goes dark (a gap opens), by perpendicular distance band from the gold line (px; + = right of it)")
for lo in range(-90,60,10):
    sel=face&(dist>=lo)&(dist<lo+10)&(onset<999)
    if sel.sum()>20: print(f"  {lo:+4d}..{lo+10:+4d}: n {sel.sum():4d} median onset f{np.median(onset[sel]):.0f}  10-90% f{np.percentile(onset[sel],10):.0f}-f{np.percentile(onset[sel],90):.0f}")
print(f"  face px never dark by f130: {int((face&(onset==999)).sum())}; gold line perpendicular reach of face: left {-dist[face].min():.1f} right {dist[face].max():.1f}")
# 3. f104 dark area vs the cut
for f in (103,104,105):
    y=lum(L(D,f)); dk=mark&(y<12)
    print(f"3. f{f}: dark px inside outline {int(dk.sum())}, of which outside the cut (on the face) {int((dk&face).sum())}; v09 same: ", end="")
    y9=lum(L(D9,f)); dk9=mark&(y9<12); print(int(dk9.sum()), int((dk9&face).sum()))
# 4. keystone f196-210: mean luma, gold/pale px, width across the line
print("4. f196-210: mean luma, bright px (luma>150), v10 | v09")
for f in range(196,211):
    a=L(D,f); a9=L(D9,f); print(f, f"{lum(a).mean():6.2f} {int((lum(a)>150).sum()):6d} | {lum(a9).mean():6.2f} {int((lum(a9)>150).sum()):6d}")
