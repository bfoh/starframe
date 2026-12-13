import numpy as np, colorsys
from PIL import Image
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
def sat(a):
    mx=a.max(2); mn=a.min(2); return np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
H,W=180,320; yy,xx=np.mgrid[0:H,0:W]
def goldline(a):
    y=lum(a); s=sat(a); g=(a[...,0]>=230)&(a[...,1]>=175)&(y>120)&(s>=0.3)
    ys,xs=np.nonzero(g); P=np.stack([xs,ys],1).astype(float); c=P.mean(0); Q=P-c
    w,v=np.linalg.eigh(Q.T@Q); d=v[:,1]
    if d[1]>0: d=-d
    n=np.array([-d[1],d[0]]);  # normal
    if n[0]<0: n=-n          # n points right
    # x where line meets bottom row (y=179) and top row (y=0)
    xb=c[0]+(179-c[1])*d[0]/d[1]; xt=c[0]+(0-c[1])*d[0]/d[1]
    return c,d,n,xb,xt,len(xs)
print("D. gold line where it meets the bottom / top rows (x at 320), f110-199")
for f in (110,120,132,140,150,164,176,184,190,192,194,196,198,199):
    a=L("v10/frames",f); c,d,n,xb,xt,k=goldline(a)
    print(f, f"bottom {xb:6.1f} top {xt:6.1f} gold px {k}")
print("E. gather: lit px (luma>40) left / right of the gold line, and the farthest lit px from it (px, perpendicular), f172-194")
for f in range(172,195,2):
    a=L("v10/frames",f); c,d,n,xb,xt,k=goldline(a); y=lum(a)
    dist=(xx-c[0])*n[0]+(yy-c[1])*n[1]; lit=y>40
    l=lit&(dist<-2.5); r=lit&(dist>2.5)
    fl=-dist[l].min() if l.any() else 0; fr=dist[r].max() if r.any() else 0
    # frame extent each side
    print(f, f"left px {int(l.sum()):5d} right px {int(r.sum()):5d} | farthest lit left {fl:6.1f} right {fr:6.1f} | frame reaches left {-dist.min():6.1f} right {dist.max():6.1f}")
print("F. hue across the wall at f150 along the perpendicular through the frame centre: (signed px from gold line, hue deg, R,G,B) per strand peak")
a=L("v10/frames",150); c,d,n,xb,xt,k=goldline(a); y=lum(a)
pts=[]
for t in np.arange(-200,200,0.25):
    p=np.array([160,90])+t*n
    i,j=int(round(p[1])),int(round(p[0]))
    if 0<=i<H and 0<=j<W: pts.append((t,i,j,y[i,j]))
pk=[]
for q in range(1,len(pts)-1):
    if pts[q][3]>60 and pts[q][3]>=pts[q-1][3] and pts[q][3]>pts[q+1][3]:
        t,i,j,_=pts[q]; R,G,B=a[i,j]; h=colorsys.rgb_to_hsv(R/255,G/255,B/255)[0]*360
        dd=(j-c[0])*n[0]+(i-c[1])*n[1]
        if not pk or abs(dd-pk[-1][0])>3: pk.append((round(dd,1),round(h,1),int(R),int(G),int(B)))
print(pk)
print("G. the lone line f186-199: peak luma, px with luma>200, px with luma 40-200 within 6 px of the line (glow)")
for f in range(186,200):
    a=L("v10/frames" if f<199 else "v10/frames",f); c,d,n,xb,xt,k=goldline(a); y=lum(a)
    dist=np.abs((xx-c[0])*n[0]+(yy-c[1])*n[1])
    near=dist<6
    print(f, f"peak {y[near].max():5.1f} core>200 {int((near&(y>200)).sum()):4d} glow 40-200 {int((near&(y>40)&(y<=200)).sum()):4d} mean luma near {y[near].mean():5.1f}")
