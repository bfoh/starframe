# Measures the render-4 critics' claims (critic_1.md = critic 3, critic_2.md = critic 4).
import numpy as np, sys
from PIL import Image
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
def sat(a):
    mx=a.max(2); mn=a.min(2); return np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
H,W=180,320; yy,xx=np.mgrid[0:H,0:W]
def gold(a):
    y=lum(a); s=sat(a); return (a[...,0]>=230)&(a[...,1]>=175)&(y>120)&(s>=0.3)
def goldline(a):
    g=gold(a); ys,xs=np.nonzero(g)
    if len(xs)<8: return None
    P=np.stack([xs,ys],1).astype(float); c=P.mean(0); Q=P-c
    w,v=np.linalg.eigh(Q.T@Q); d=v[:,1]
    if d[1]>0: d=-d
    xb=c[0]+(179-c[1])*d[0]/d[1]; xt=c[0]+(0-c[1])*d[0]/d[1]
    ang=np.degrees(np.arctan2(-d[1],d[0]))
    return c,d,xb,xt,len(xs),ang
for tag,dd in (("v10",sys.argv[1]),("v09",sys.argv[2])):
    print(f"A. {tag}: gold line x at bottom row / top row, angle, gold px, perpendicular distance from frame centre")
    prev=None
    for f in list(range(104,200,1)):
        a=L(dd,f); r=goldline(a)
        if r is None: print(f, "no gold line"); continue
        c,d,xb,xt,k,ang=r
        n=np.array([-d[1],d[0]]); off=(160-c[0])*n[0]+(90-c[1])*n[1]
        dl="" if prev is None else f" d_bottom {xb-prev:+.2f}"
        if f in (104,105,106,107,108,110,112,116,120,130,140,150,160,164,170,175,180,184,188,190,192,194,196,198,199) or abs(xb-(prev or xb))>0.6:
            print(f, f"bottom {xb:6.1f} top {xt:6.1f} angle {ang:6.2f} px {k:4d} centre-offset {off:+6.1f}{dl}")
        prev=xb
