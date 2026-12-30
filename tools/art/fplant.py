"""The potted plant of the furniture set: a slim-leaved peace lily in a glazed pot, 4 colours, 8 turns. 120 units = 1 metre, like the rest of the set."""
from paint import *
import decor as DC,re
from concurrent.futures import ThreadPoolExecutor as T
P='/Users/ishani/Desktop/Projects/potted/'; COL=dict(cream='#f3e6cb',red='#c9544a',green='#8fae7d',purple='#a690c4'); IK=(58,34,20)
import threading; loc=threading.local()
def pot(L,x,y,rx,h,*a,**k):
    c=C(loc.c); ry=rx*.27; L.shape(ell(x,y,rx,ry),'#5a3a28',line=1.6,ink=IK,bev=0,ga=0)
    b=[(x+rx*math.cos(t),y+ry*math.sin(t)) for t in np.linspace(math.pi,0,24)]+list(smooth([(x+rx,y),(x+rx*1.02,y+h*.35),(x+rx*.74,y+h)],False,8))+[(x+rx*.74*math.cos(t),y+h+ry*.75*math.sin(t)) for t in np.linspace(0,math.pi,20)]+list(smooth([(x-rx*.74,y+h),(x-rx*1.02,y+h*.35),(x-rx,y)],False,8))
    L.shape(b,c,line=0,bev=0,ga=0); m=L.clipmask(b); L.shape(smooth([(x+rx*.40,y),(x+rx*.52,y+h*.5),(x+rx*.22,y+h*1.4),(x+rx*1.5,y+h*1.4),(x+rx*1.5,y)],True,6),c*.82,line=0,bev=0,ga=0,clip=m)
    L.stroke([(x+rx*1.0*math.cos(t),y+h*.40+ry*math.sin(t)) for t in np.linspace(math.pi,0,24)],2.4,'#fff6e2' if loc.c!=COL['cream'] else '#e79a94',clip=m); L.stroke([(x-rx*.80,y+h*.55),(x-rx*.70,y+h*.82)],2.6,'#ffffff',clip=m,al=.6)
    L.stroke(b,1.8,IK,True); r=[(x+rx*math.cos(t),y+ry*math.sin(t)) for t in np.linspace(math.pi,0,30)]; L.stroke(r,5.2,IK); L.stroke(r,2.8,np.minimum(c*.7+255*.3,255))
DC.weave=pot
def one(a):
    n,r=a; loc.c=COL[n]; L=Layer(260,220); x,y=120,190; DC.floor_plant(L,x,y,134,r*5+1,sh=False)
    q=L.a[...,3].clip(0,1); ys,xs=np.where(q>.04); sx0,sx1,sy0,sy1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; B=Layer(260,220); B.shadow([(x-14,y+4),(x+16,y+7),(x+62,y-2),(x+48,y-13),(x-10,y-8)],0,0,5,.34,(40,20,10)); B.a=B.a*(1-L.a[...,3:].clip(0,1))+L.a
    q=B.a[...,3].clip(0,1); ys,xs=np.where(q>.02); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; im=np.dstack([(B.a[...,:3]/np.maximum(B.a[...,3:],1e-3)).clip(0,255)[...,::-1],q*255]).round().astype(np.uint8)[y0:y1,x0:x1]
    cv2.imwrite(P+f'assets/furn/{n}_plant_r{r}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,94]); 
    if (n,r)==('red',0): cv2.imwrite('../fu/red_plant_new.png',im)
    return n,r,[im.shape[1]/2,im.shape[0]/2,round(x-x0/2),round(y-y0/2),(sx0-x0)/2,(sy0-y0)/2,(sx1-sx0)/2,(sy1-sy0)/2]
if __name__=='__main__':
    R={(n,r):m for n,r,m in map(one,[(n,r) for n in COL for r in range(8)])}; f=P+'src/engine/furniture.js'; s=open(f).read()
    for n in COL:
        new='    plant: ['+', '.join(f"[require('../../assets/furn/{n}_plant_r{r}.webp'), "+', '.join(f'{v:g}' for v in R[n,r])+']' for r in range(8))+'],'
        s,k=re.subn(rf"    plant: \[\[require\('../../assets/furn/{n}_plant_r0.*",lambda _:new,s); assert k==1
    open(f,'w').write(s); print(R['red',0])
