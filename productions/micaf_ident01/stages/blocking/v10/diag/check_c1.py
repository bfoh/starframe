import numpy as np, colorsys
from PIL import Image
def L(d,f): return np.asarray(Image.open(f"{d}/f{f:04d}.png").convert("RGB")).astype(float)
def lum(a): return 0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2]
def sat(a):
    mx=a.max(2); mn=a.min(2); return np.where(mx>0,(mx-mn)/np.maximum(mx,1e-6),0)
print("A. halo above the mark (rows 50-70, cols 110-215) mean luma | near-white px (sat<0.2, luma>200) in the mark box rows 70-140 cols 105-215")
for f in range(98,108):
    r=[]
    for d in ("v09/frames","v10/frames"):
        a=L(d,f); y=lum(a); s=sat(a)
        r.append(f"{y[50:70,110:215].mean():6.2f} {int(((s<0.2)&(y>200))[70:140,105:215].sum()):5d}")
    print(f, "v09", r[0], "| v10", r[1])
print("B. v10 near-white px (sat<0.25, luma>150) and bright non-gold px (luma>150, sat>=0.25, G<175) in the mark box, f104-116")
for f in range(104,117):
    a=L("v10/frames",f); y=lum(a); s=sat(a); box=(slice(60,150),slice(95,225))
    w=((s<0.25)&(y>150))[box].sum(); t=((s>=0.25)&(y>150)&(a[...,1]<175))[box].sum()
    print(f, int(w), int(t))
print("C. gold px principal-axis angle (deg) and where the line meets the top and bottom rows, f107-116")
for f in range(107,117):
    a=L("v10/frames",f); y=lum(a); s=sat(a)
    g=(a[...,0]>=230)&(a[...,1]>=175)&(y>120)&(s>=0.3)
    ys,xs=np.nonzero(g)
    if len(xs)<20: print(f,"few gold px",len(xs)); continue
    P=np.stack([xs,ys],1).astype(float); P-=P.mean(0); w,v=np.linalg.eigh(P.T@P); d=v[:,1]
    ang=np.degrees(np.arctan2(-d[1],d[0]))%180
    top=xs[ys==ys.min()].mean(); bot=xs[ys==ys.max()].mean()
    print(f, f"angle {ang:6.2f} px {len(xs)} top row {ys.min()} x {top:6.1f} bottom row {ys.max()} x {bot:6.1f}")
