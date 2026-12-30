"""The round footstool of the furniture set, drawn: a drum cushion with a clear top, piping, pleats, a button and four turned feet. Round, so all 8 turns are one picture (and the light stays put)."""
from paint import *
import re
P='/Users/ishani/Desktop/Projects/potted/'; COL=dict(cream='#f1dfc0',red='#c9544a',green='#8fae7d',purple='#a690c4'); IK=(58,34,20); R={}
for n,c in COL.items():
    c=C(c); L=Layer(160,130); x,y=70,96; rx,ry=45,15; T_=y-42
    for dx,dy in((-24,4),(24,4)): L.shape(smooth([(x+dx-5,y-4+dy),(x+dx+5,y-4+dy),(x+dx+6,y+3+dy),(x+dx+3,y+11+dy),(x+dx-3,y+11+dy),(x+dx-6,y+3+dy)],True,5),'#8a5230',line=1.7,ink=IK,bev=2,ga=0)
    lo=[(x+rx*.93*math.cos(t),y-2+ry*.85*math.sin(t)) for t in np.linspace(0,math.pi,40)]; b=[(x-rx,T_)]+[(x-rx*math.cos(t),T_-ry*math.sin(t)) for t in np.linspace(0,math.pi,40)]+list(smooth([(x+rx,T_),(x+rx*1.05,T_+22),(x+rx*.93,y-2)],False,8))+lo+list(smooth([(x-rx*.93,y-2),(x-rx*1.05,T_+22),(x-rx,T_)],False,8))
    L.shape(b,c*.93,line=0,bev=0,ga=0); m=L.clipmask(b); L.shape(smooth([(x+rx*.38,T_),(x+rx*.50,T_+26),(x+rx*.30,y+20),(x+rx*1.4,y+20),(x+rx*1.4,T_)],True,6),c*.78,line=0,bev=0,ga=0,clip=m)
    for t in np.linspace(.12,math.pi-.12,9): a=(x+rx*math.cos(t),T_+4+ry*math.sin(t)); L.stroke(smooth([a,(x+rx*1.04*math.cos(t),a[1]+17),(x+rx*.93*math.cos(t),y-4+ry*.85*math.sin(t))],False,6),1.3,c*.62,clip=m,al=.75)
    L.stroke([(x+rx*.95*math.cos(t),y-7+ry*.85*math.sin(t)) for t in np.linspace(0,math.pi,40)],3.,'#f7e6c4' if n!='cream' else '#e79a94',clip=m); L.stroke(b,1.9,IK,True)
    e=ell(x,T_,rx,ry); L.shape(e,np.minimum(c*1.10+8,255),line=0,bev=0,ga=0); tm=L.clipmask(e); L.shape(ell(x+7,T_+4,rx*.98,ry*.92),c*1.0,line=0,bev=0,ga=0,clip=tm); L.shape(ell(x-4,T_-2,rx*.80,ry*.72),np.minimum(c*1.10+8,255),line=0,bev=0,ga=0,clip=tm); L.stroke(e,4.6,IK,True); L.stroke(e,2.4,'#f7e6c4' if n!='cream' else '#e79a94',True)
    for t in np.arange(.4,6.6,math.pi/4): L.stroke([(x+5*math.cos(t),T_-1+2*math.sin(t)),(x+15*math.cos(t),T_-1+5*math.sin(t))],1.2,c*.66)
    L.shape(ell(x,T_-1,4,2.6),'#e3b35c',line=1.4,ink=IK,bev=1,ga=0)
    q=L.a[...,3].clip(0,1); ys,xs=np.where(q>.04); sb=[xs.min(),ys.min(),xs.max()+1,ys.max()+1]; B=Layer(160,130); B.shadow([(x-44,y+7),(x,y+17),(x+50,y+12),(x+68,y+2),(x+40,y-6)],0,0,4,.34,(40,20,10)); B.a=B.a*(1-q[...,None])+L.a; q=B.a[...,3].clip(0,1); ys,xs=np.where(q>.02); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    im=np.dstack([(B.a[...,:3]/np.maximum(B.a[...,3:],1e-3)).clip(0,255)[...,::-1],q*255]).round().astype(np.uint8)[y0:y1,x0:x1]
    for r in range(8): cv2.imwrite(P+f'assets/furn/{n}_ottoman_r{r}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,94])
    R[n]=[im.shape[1]/2,im.shape[0]/2,round(x-x0/2),round(y+2-y0/2),(sb[0]-x0)/2,(sb[1]-y0)/2,(sb[2]-sb[0])/2,(sb[3]-sb[1])/2]
f=P+'src/engine/furniture.js'; s=open(f).read()
for n in COL:
    s,k=re.subn(rf"    ottoman: \[\[require\('../../assets/furn/{n}_ottoman_r0.*",lambda _:'    ottoman: ['+', '.join(f"[require('../../assets/furn/{n}_ottoman_r{r}.webp'), "+', '.join(f'{float(v):g}' for v in R[n])+']' for r in range(8))+'],',s); assert k==1
open(f,'w').write(s); print(R['red'])
