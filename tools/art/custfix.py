"""Mends three customer pictures: a stray mark over Ben's hair, and the sliced-off crowns of Ben and Marisol holding their bouquets. Reads the untouched copies."""
import cv2,numpy as np
B='/private/tmp/claude-501/s/121676348360/scratchpad/bk/cust/poses/'; P='/Users/ishani/Desktop/Projects/potted/assets/customers/poses/'
a=cv2.imread(B+'ben_box.png',-1); a[60:104,145:190]=0; a[104:110,145:178]=0; cv2.imwrite(P+'ben_box.png',a)
def crown(n,xa,xb,y0,H,bumps):
    a=cv2.imread(B+n+'.png',-1); a[:y0+7,xb+14:290]=0 if n=='ben_hold' else a[:y0+7,xb+14:290]; Z=4; xs=np.linspace(xa-4,xb+4,120); u=(xs-(xa+xb)/2)/((xb-xa)/2+4); top=y0+4-(H+4)*np.sqrt(np.clip(1-u**2,0,1))-bumps*np.abs(np.sin(u*7.2+.5))*(1-u**2)
    q=np.concatenate([np.stack([xs,top],1),[[xb+4,y0+5],[xa-4,y0+5]]]); m=np.zeros((a.shape[0]*Z,a.shape[1]*Z),np.uint8); cv2.fillPoly(m,[np.round(q*Z).astype(np.int32)],255); ln=np.zeros_like(m); cv2.polylines(ln,[np.round(np.stack([xs,top],1)*Z).astype(np.int32)],False,255,int(3*Z),cv2.LINE_AA)
    m,ln=[cv2.resize(v,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA)/255. for v in(m,ln)]
    o=a.astype(float); hair=o.copy()
    for y in range(y0-H-10,y0+3): hair[y]=o[2*(y0+3)-y]
    hair[...,3]=255; w=m[...,None].copy(); w[y0+3:]=0; o=o*(1-w)+hair*w; k=ln[...,None]; k[y0+5:]=0; ink=np.array([12,14,24,255.]); o=o*(1-k)+ink*k; cv2.imwrite(P+n+'.png',o.round().clip(0,255).astype(np.uint8))
crown('ben_hold',122,207,115,9,4)
def arch(n,xa,xb,y0,H,R=45):   # the cut edge bows up into a curve, carrying the hair under it along
    a=cv2.imread(B+n+'.png',-1).astype(np.float32); h,w=a.shape[:2]; pm=a.copy(); pm[...,:3]*=a[...,3:]/255; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); d=H*np.clip(1-((X-(xa+xb)/2)/((xb-xa)/2))**2,0,1); t=(Y-(y0-d))/(R+d); src=np.where(t<0,Y+d-4*(d>0),np.where(t<1,y0+1+t*(R-1),Y)).astype(np.float32)
    o=cv2.remap(pm,X,src,cv2.INTER_LINEAR); o[(t<0)&(d>0)]=0; xs=np.linspace(xa,xb,90); q=np.stack([xs,y0-H*(1-((xs-(xa+xb)/2)/((xb-xa)/2))**2)+.5],1); ln=np.zeros((h*4,w*4),np.uint8); cv2.polylines(ln,[np.round(q*4).astype(np.int32)],False,255,10,cv2.LINE_AA); k=cv2.resize(ln,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
    o=o*(1-k)+np.array([12,14,24,255.])*k; o[...,:3]=o[...,:3]/np.maximum(o[...,3:]/255,1e-3); cv2.imwrite(P+n+'.png',o.round().clip(0,255).astype(np.uint8))
arch('marisol_hold',130,205,123,7)
o=[]
for n in('ben_box','ben_hold','marisol_hold'):
    a=cv2.imread(P+n+'.png',-1); al=a[...,3:]/255.; b=(a[...,:3]*al+np.array([190,220,240])*(1-al)).astype(np.uint8); o.append(cv2.resize(b[60:250,60:360],(840,532)))
cv2.imwrite('../cr.png',np.hstack(o))
