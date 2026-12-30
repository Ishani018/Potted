"""the watering can, built part by part: handle, spout, body, bands, lid opening, painted daisies. can.py -> can/*.png"""
from paint import *; import os,sys,json
os.makedirs('can',exist_ok=True)
def can(cols,ang,pour,f):
    W,H=300,340; cx,cy=165,120; L=Layer(W,H); c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); T=lambda P:np.array([(cx+x*c-y*s,cy+x*s+y*c) for x,y in np.array(P,float)]); up=(-s,c); D,B,HI,BR=[C(q) for q in cols]; ink=(62,34,22); lt=(.62,-.78)
    def part(P,col,dark=None,clip=None,ln=2.6):       # body colour, a flat shadow side, a flat light side: three tones, one line
        p=T(P); L.shape(p,col,line=0,bev=0,ga=.08); m=L.clipmask(p); return p,m
    if pour is not None:
        tip=T([(-108,-30)])[0]; r=np.random.default_rng(3)
        for i in range(5):
            x0=tip[0]-8+i*5; y0=tip[1]+4; h=118; vx=-26+i*8; t=np.linspace(0,1,14); p=np.stack([x0+vx*t,y0+h*t**1.6],1)
            for j in range(3): u=((j+.5*(pour)+(i%3)*.31)/3)%1; k=int(u*12); q=p[k]; d=p[k+1]-p[k]; a=math.atan2(d[1],d[0]); R=4.6-1.0*u; L.shape(ell(q[0],q[1],R*2.0,R,a,18),'#bfe6f5',line=1.8,bev=0,ga=0,ink=(62,120,160))
    # handle
    hp=smooth([(38,-44),(74,-60),(92,-22),(78,22),(47,42)],False,10); L.stroke(T(hp),17,ink); L.stroke(T(hp),11.5,BR*.8); L.stroke(T(hp-[.8,1.6]),6,BR); L.stroke(T(hp[4:-6]-[2,2.6]),2.2,'#fbd98a')
    # spout and rose
    sp=[(-40,34),(-46,6),(-88,-46),(-101,-38),(-62,44)]; p,m=part(smooth([(-38,40),(-50,2),(-90,-50),(-101,-41),(-72,10),(-52,50)],True,6),B); L.shape(T([(-38,60),(-62,8),(-101,-41),(-120,-30),(-80,70)]),D,line=0,bev=0,ga=0,clip=m); L.stroke(p,3,ink,True)
    a=math.atan2(-9,-12); N=np.array([math.cos(math.radians(222)),math.sin(math.radians(222))]); base=np.array([-95,-46]); q=np.array([-N[1],N[0]]); R0=[base+q*8,base-q*8,base+N*20-q*21,base+N*20+q*21]; p,m=part(R0,BR*.86); L.stroke(p,3,ink,True); face=ell(*(base+N*21),6.5,23,math.radians(222),32); p,m=part(face,BR*1.06); L.stroke(p,3,ink,True)
    for v in(-13,-4.5,4.5,13): L.shape(T(ell(*(base+N*21.5+q*v),1.7,2.6,math.radians(222),12)),ink,line=0,bev=0,ga=0)
    # body: a tapered drum with a round foot
    side=lambda y:46+(y+50)*.10
    O=[(-side(-50),-50)]+[(-side(y),y) for y in(0,50)]+list(ell(0,54,side(54),12,0,18,180,0))+[(side(y),y) for y in(0,-50)]; p,m=part(O,B); 
    L.shape(T([(-70,-60),(-24,-60),(-28,10),(-22,80),(-70,80)]),D,line=0,bev=0,ga=0,clip=m); L.shape(T(smooth([(20,-52),(33,-52),(39,10),(37,54),(27,58),(26,0)],True,5)),HI,line=0,bev=0,ga=0,clip=m,al=.75)
    for y0,h in((40,13),(-46,10)):
        P=[(-side(y0),y0)]+list(ell(0,y0,side(y0),11,0,18,180,0))+[(side(y0),y0)]+[(side(y0+h),y0+h)]+list(ell(0,y0+h,side(y0+h),11,0,18,0,180))+[(-side(y0+h),y0+h)]; L.shape(T(P),BR,line=0,bev=0,ga=0,clip=m); L.shape(T([(-70,-80),(-26,-80),(-26,90),(-70,90)]),BR*.72,line=0,bev=0,ga=0,clip=m*L.clipmask(T(P)))
        L.stroke(T(list(ell(0,y0,side(y0),11,0,18,180,0))),1.8,ink,clip=m); L.stroke(T(list(ell(0,y0+h,side(y0+h),11,0,18,180,0))),1.8,ink,clip=m) if y0<0 else None
    L.stroke(p,3,ink,True)
    # daisies painted on the enamel
    for x,y,R in((4,10,17),(-28,26,8.5),(33,-10,7.5)):
        for i in range(8): t=i*math.pi/4+.2; L.shape(T(ell(x+math.cos(t)*R*.62,y+math.sin(t)*R*.6,R*.42,R*.22,t,16)),'#fff6e2',line=0,bev=0,ga=0,clip=m)
        L.shape(T(ell(x,y,R*.27,R*.26,0,16)),'#f2b53c',line=0,bev=0,ga=0,clip=m)
    for x,y,t in((-17,31,.5),(27,12,-.9),(-12,-14,2.6)): L.shape(T(smooth([(x,y),(x+math.cos(t-.5)*7,y+math.sin(t-.5)*7),(x+math.cos(t)*13,y+math.sin(t)*13),(x+math.cos(t+.5)*7,y+math.sin(t+.5)*7)],True,4)),'#8dbb58',line=0,bev=0,ga=0,clip=m)
    # the open top: rim, dark inside, water
    t=ell(0,-50,46,12.5,0,40); p,_=part(t,BR); L.stroke(p,3,ink,True); L.shape(T(ell(0,-49.5,38,8.4,0,36)),D*.45,line=0,bev=0,ga=0); mm=L.clipmask(T(ell(0,-49.5,38,8.4,0,36))); L.shape(T(ell(0,-45.5,36,7,0,36)),'#8fcbe4',line=0,bev=0,ga=0,clip=mm); L.stroke(T(ell(0,-49.5,38,8.4,0,36)),1.6,ink,True)
    # half cover over the front of the opening
    P=list(ell(0,-50,45,12.5,0,20,0,180))+list(smooth([(-45,-50),(-24,-62),(0,-66),(24,-62),(45,-50)],False,5))[::1]; 
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); im=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); ys,xs=np.where(im[...,3]>3); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]; k=2.55/2; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); cv2.imwrite(f'can/{f}.png',im); return im.shape[1],im.shape[0]
BL=('#33698f','#5596c0','#9ccde4','#e0a23c'); RD=('#a33540','#d8575a','#f39a90','#e0a23c'); M={}
for n,k in(('blue',BL),('red',RD)):
    for f,a,p in(('up',0,None),('mid',-22,None),('pour1',-38,0),('pour2',-38,1)): M[f'{n}_{f}']=can(k,a,p,f'{n}_{f}')
json.dump(M,open('can/meta.json','w')); print(M)
