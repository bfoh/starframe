# Render-5 critics' claims: gold band width f104-118, face band narrowing, gather by lit area per side.
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
H,W=180,320; yy,xx=np.mgrid[0:H,0:W]
D="frames"
a=L(D,130); g=(a[...,0]>=230)&(a[...,1]>=175)&(lum(a)>120); gy,gx=np.nonzero(g); P=np.stack([gx,gy],1).astype(float); c0=P.mean(0)
w,v=np.linalg.eigh((P-c0).T@(P-c0)); d=v[:,1]; nrm=np.array([-d[1],d[0]]); nrm=nrm if nrm[0]>0 else -nrm
m=lum(L("render4/frames",102))>20; lab,n=ndi.label(m); mark=ndi.binary_fill_holes(lab==(1+np.argmax(ndi.sum(m,lab,range(1,n+1)))))
cut=mark&(lum(L("render4/frames",112))<12); face=mark&~cut
def frame_line(f):
    a=L(D,f); gg=(a[...,0]>=230)&(a[...,1]>=175)&(lum(a)>120)
    ys,xs=np.nonzero(gg)
    if len(xs)<30: return None
    c=np.stack([xs,ys],1).mean(0); return c
print("1. gold band inside the face: width (px, perpendicular) of the pale band (R>=200, G>=130, luma>140, inside the face, within 8 px of the line)")
for f in range(104,119):
    a=L(D,f); y=lum(a)
    c=frame_line(116)  # the line's position barely moves f104-118 (0.2 px a frame)
    dist=(xx-c[0])*nrm[0]+(yy-c[1])*nrm[1]
    pale=face&(a[...,0]>=200)&(a[...,1]>=130)&(y>140)&(np.abs(dist)<8)
    if pale.sum()==0: print(f,"none"); continue
    # width: for each position along the line, the perpendicular extent; report median over positions with any px
    along=np.round((xx-c[0])*(-nrm[1])+(yy-c[1])*nrm[0]).astype(int)
    ws=[]
    for t in np.unique(along[pale]):
        dd=dist[pale&(along==t)]; ws.append(dd.max()-dd.min()+1)
    print(f, f"pale px {int(pale.sum()):4d} median width {np.median(ws):4.1f} px  max {max(ws):4.1f}")
print("2. one face band 20-27 px left of the gold line: its lit width (luma>40) across the band, per frame (a band narrowing shows falling widths)")
c=frame_line(130)
for side,lo,hi in (("left",-27,-20),("right",20,27)):
    row=[]
    for f in range(114,140,2):
        y=lum(L(D,f)); dist=(xx-c[0])*nrm[0]+(yy-c[1])*nrm[1]
        sel=face&(dist>=lo)&(dist<hi)
        row.append((f, round(float((y[sel]>40).mean()),2)))
    print(" ", side, "share of the band's px lit:", row)
print("3. gather: lit px (luma>40) left / right of the gold line as a share of each side's lit px at f180")
base=None
for f in range(180,193):
    a=L(D,f); y=lum(a); cc=frame_line(f); cc=c if cc is None else cc
    dist=(xx-cc[0])*nrm[0]+(yy-cc[1])*nrm[1]
    l=int(((y>40)&(dist<-3)).sum()); r=int(((y>40)&(dist>3)).sum())
    if base is None: base=(l,r)
    print(f, f"left {l:6d} ({l/base[0]:.2f})  right {r:6d} ({r/base[1]:.2f})")

print("4. hue across the wall at f164 along the frame's middle row (y 90): hue (deg) of each strand peak, by signed px from the gold line")
import colorsys
a=L(D,164); y=lum(a); cc=frame_line(164)
row=[]
for x in range(1,319):
    if y[90,x]>60 and y[90,x]>=y[90,x-1] and y[90,x]>y[90,x+1]:
        R,G,B=a[90,x]; h=colorsys.rgb_to_hsv(R/255,G/255,B/255)[0]*360; h=h-360 if h>300 else h
        row.append((int(round((x-cc[0])*nrm[0]+(90-cc[1])*nrm[1])), round(h,1), int(R), int(G)))
print(row)
