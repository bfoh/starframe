# Render-5 proof timing against render 4, using render 4's mark / cut masks (camera A is identical).
# usage: check_c5.py NEW_FRAMES REF_FRAMES [last_frame]
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
def sat(a):
    mx=a.max(2); mn=a.min(2); return np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
H,W=180,320; yy,xx=np.mgrid[0:H,0:W]
N,R=sys.argv[1],sys.argv[2]; last=int(sys.argv[3]) if len(sys.argv)>3 else 166
def gold(a):
    y=lum(a); s=sat(a); return (a[...,0]>=230)&(a[...,1]>=175)&(y>120)&(s>=0.3)
m=lum(L(R,102))>20; lab,n=ndi.label(m); big=lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1)))); mark=ndi.binary_fill_holes(big)
cut=mark&(lum(L(R,112))<12); face=mark&~cut; outside=~ndi.binary_dilation(mark,iterations=2)
a=L(R,130); g=gold(a); gy,gx=np.nonzero(g); P=np.stack([gx,gy],1).astype(float); c=P.mean(0); w,v=np.linalg.eigh((P-c).T@(P-c)); dd=v[:,1]
nrm=np.array([-dd[1],dd[0]]); nrm=nrm if nrm[0]>0 else -nrm
g112=gold(L(R,112)); c=np.stack(np.nonzero(g112)[::-1],1).mean(0); dist=(xx-c[0])*nrm[0]+(yy-c[1])*nrm[1]
def row(d,f,prev):
    a=L(d,f); y=lum(a)
    out=dict(white=int((cut&(y>200)).sum()), gold=int(gold(a).sum()), gaps=(face&(y<12)).sum()/face.sum(),
             outside=int((outside&(y>25)).sum()), luma=y.mean(), halo=y[50:70,110:215].mean(),
             d=np.abs(a-prev)[55:155,95:230].mean() if prev is not None else float('nan'), dall=np.abs(a-prev).mean() if prev is not None else float('nan'))
    return out,a
print("frame | NEW: white gold gaps outside halo mbox-d all-d | REF (render 4) same")
pn=pr=None
for f in range(100,last+1):
    on,pn=row(N,f,pn); orr,pr=row(R,f,pr)
    fmt=lambda o: f"{o['white']:4d} {o['gold']:4d} {o['gaps']:5.3f} {o['outside']:5d} {o['halo']:5.1f} {o['d']:5.2f} {o['dall']:5.2f}"
    print(f, "|", fmt(on), "|", fmt(orr))
for tag,d in (("NEW",N),("REF",R)):
    onset=np.full((H,W),999)
    for f in range(104,last+1):
        y=lum(L(d,f)); hit=face&(y<12)&(onset==999); onset[hit]=f
    print(f"{tag}: first frame a face px goes dark, by perpendicular band from the gold strand (px, + = right): median (10-90 %)")
    print("   "+"  ".join(f"{lo:+d}:{np.median(onset[sel]):.0f}({np.percentile(onset[sel],10):.0f}-{np.percentile(onset[sel],90):.0f})"
          for lo in range(-60,50,10) for sel in [face&(dist>=lo)&(dist<lo+10)&(onset<999)] if sel.sum()>20))
