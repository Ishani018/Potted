"""The florist shop seen from behind the counter. Same place as before (green door, street outside, timber and plaster), calmer: empty tables and shelves,
because the plants, the till and the counter things are separate, living objects. Camera worked out from where the customers walk: at the door 279 px tall, at the counter 590."""
from house_out import *
import json
L=Layer(W,H); s=Space(eye=1.707,hor=103,f=1015,sun=(-.30,-.62,-.62)); p,P,k=s.p,s.P,s.k; r=np.random.default_rng(4); IK=(46,26,16); ZB=6.0; XW=3.55; TM='#8a4e2a'; GR=C('#4a7a58'); CM=C('#e9d3a6'); PN=C('#c98a78'); PL='#ecdcba'; SH=(44,24,18)
B=lambda x0,x1,y0,y1,z=ZB:[p(x0,y1,z),p(x1,y1,z),p(x1,y0,z),p(x0,y0,z)]
# ── the street outside ──
q=np.linspace(0,1,H*S)[:,None,None]; sky=(C('#a9d3dc')*(1-(q*3).clip(0,1))+C('#fbe9c4')*(q*3).clip(0,1)); L.put(sky.repeat(W*S,1).astype(np.float32),np.ones((H*S,W*S),np.float32),0,0)
for i,(x,w,h,wa,ro) in enumerate(((240,150,190,'#f1dcb4','#c06a44'),(395,130,215,'#e6c79c','#a9573c'),(520,150,180,'#f3e2c2','#b9654a'),(690,150,200,'#efd6ae','#bd6444'),(835,140,185,'#e9cda4','#a55a40'),(960,150,215,'#f3e0bd','#c06a44'),(1110,150,190,'#e7caa0','#ae5c40'))): house(L,x,236,w*.80,h*.66,wa,ro,.18,30+i,C('#f6dcae'))
L.shape(rect(-10,234,W+10,460),'#d9bf94',line=0,bev=0,ga=.15); 
for i,(x,c) in enumerate(((330,'#c9624e'),(560,'#5f9468'),(770,'#d99a4e'),(1040,'#5d8fa8'))):                          # shop awnings across the street
    for j in range(6): a,b=x-60+j*20,x-40+j*20; L.shape([(a,172),(b,172),(b+4*(j-2.5)/2.5+2,200),(a+4*(j-2.5)/2.5-2,200)],c if j%2==0 else '#fbf0d8',line=0,bev=0,ga=.1)
    L.shape(rect(x-52,200,x+52,236),mix(c,'#6b4630',.72),line=0,bev=0,ga=0); [L.shape(ell(x-40+j*16,226,9,7,0,14),('#d9748c','#f0c25c','#fff2dc')[j%3],line=0,bev=0,ga=0) for j in range(6)]
a=L.a.copy(); L.a=cv2.GaussianBlur(a,(0,0),1.5*S); L.shape(rect(-10,-10,W+10,H),'#fff0cc',line=0,bev=0,ga=0,al=.24)
# ── back wall with openings ──
OP=[(-2.62,-.72,.98,2.06),(-.10,1.08,0,2.14)]; wall=Layer(W,H); wall.shape(B(-XW,XW,0,3.2),PL,line=0,bev=0,ga=.10,g=(0,1),tex=cloth(1.2,3)); hole=np.ones(wall.a.shape[:2],np.float32)
for x0,x1,y0,y1 in OP: c=np.array(B(x0,x1,y0,y1))*S; cv2.fillPoly(hole,[c.round().astype(int)],0)
wall.a*=hole[...,None]; L.over(wall)
L.shadow(B(-XW,XW,0,.1),0,0,8,.4); 
for x in(-XW+.02,-2.92,-.42,1.30,2.60,XW-.14): beam(L,B(x,x+.13,0,3.2,ZB-.02),TM,90,int(x*50+400))
for y0,y1 in((2.26,2.42),(.78,.88)):
    for a,b in((-XW+.15,-2.92),(-2.79,-.42),(1.43,2.60),(2.73,XW-.14)) if y0<1 else((-XW,XW),): beam(L,B(a,b,y0,y1,ZB-.03),C(TM)*(1. if y0>1 else .95),0,int(y0*100+a*7))
for a,b in((-XW+.15,-2.92),(-2.79,-.42),(1.43,2.60),(2.73,XW-.14)):                                                  # painted green panelling under the rail
    n=max(1,round((b-a)/.32))
    for i in range(n): u=a+(b-a)*i/n; v=a+(b-a)*(i+1)/n; L.shape(B(u,v,.10,.78,ZB-.01),PN*(1.0+.05*(i%2)),line=1.3,ink=(92,52,40),bev=2,bk=.4,ga=.10,tex=grain(90,1,6))
    L.shape(B(a,b,0,.11,ZB-.02),PN*.82,line=1.4,ink=(92,52,40),bev=2,bk=.4,ga=0)
def frame(x0,x1,y0,y1,nx,ny,g=.075,m=.035):
    z=ZB-.05
    for q_ in(B(x0-g,x1+g,y1,y1+g,z),B(x0-g,x0,y0,y1,z),B(x1,x1+g,y0,y1,z)): L.shape(q_,CM*1.02,line=1.7,ink=(96,62,36),bev=3,bk=.5,ga=.08,tex=grain(0,1,4))
    for i in range(1,nx): u=x0+(x1-x0)*i/nx; L.shape(B(u-m/2,u+m/2,y0,y1,z),CM*1.05,line=1.3,ink=(96,62,36),bev=1.5,bk=.4,ga=0)
    for j in range(1,ny): v=y0+(y1-y0)*j/ny; L.shape(B(x0,x1,v-m/2,v+m/2,z),CM*1.05,line=1.3,ink=(96,62,36),bev=1.5,bk=.4,ga=0)
for x0,x1,y0,y1 in(OP[0],):
    frame(x0,x1,y0,y1,4 if x1-x0>1 else 2,3); s.box(L,x0-.10,x1+.10,y0-.06,y0,ZB-.15,ZB-.02,CM*.95,50+int(x0*9),0,1.7); 
    for i in range(2): u=x0+(x1-x0)*(.2+.45*i); L.shape([p(u,y1,ZB),p(u+.13,y1,ZB),p(u-.22,y0,ZB),p(u-.35,y0,ZB)],'#ffffff',line=0,bev=0,ga=0,al=.13,soft=1.5)
# ── the door: glass above, one panel below, a brass handle ──
x0,x1,y0,y1=OP[1]; z=ZB-.03; frame(x0,x1,0,y1,1,1,.10); g=.13; D=lambda a,b,c,d,col=GR,bv=2.5:L.shape(B(a,b,c,d,z),col,line=1.6,ink=(24,42,26),bev=bv,bk=.5,ga=.08,tex=grain(90,1,8))
D(x0,x0+g,0,y1); D(x1-g,x1,0,y1); D(x0+g,x1-g,y1-g,y1); D(x0+g,x1-g,0,.86); D(x0+g+.07,x1-g-.07,.14,.72,GR*.84,1.5); D(x0+g+.13,x1-g-.13,.20,.66,GR*1.05,2)
for i in range(1,3): u=x0+g+(x1-x0-2*g)*i/3; D(u-.016,u+.016,.86,y1-g,GR*1.05,1); 
for j in range(1,3): v=.86+(y1-g-.86)*j/3; D(x0+g,x1-g,v-.016,v+.016,GR*1.05,1)
X,Y=p(x0+.065,.98,z-.03); L.shape(rnd(rect(X-4.5,Y-15,X+4.5,Y+15),4),'#d3a04a',line=1.4,ink=(80,48,16),bev=2); L.shape(ell(X,Y+3,6.5,6.5),'#eabf62',line=1.5,ink=(80,48,16),bev=2.5)
# ── side walls and floor ──
for sg in(-1,1):
    w=[p(sg*XW,3.4,ZB),p(sg*XW,3.4,2.2),p(sg*XW,0,2.2),p(sg*XW,0,ZB)]; L.shape(w,C(PL)*(.90 if sg>0 else .97),line=1.4,ink=IK,bev=0,ga=.12,tex=cloth(1.2,8+sg)); L.shadow([p(sg*XW,3.4,ZB),p(sg*XW,3.4,ZB-.35),p(sg*XW,0,ZB-.35),p(sg*XW,0,ZB)],0,0,8,.32)
    for z0 in(4.7,3.4): beam(L,[p(sg*XW,3.4,z0),p(sg*XW,3.4,z0-.16),p(sg*XW,0,z0-.16),p(sg*XW,0,z0)],C(TM)*.92,90,60+int(z0*9)+sg)
    beam(L,[p(sg*XW,2.42,ZB),p(sg*XW,2.42,2.2),p(sg*XW,2.26,2.2),p(sg*XW,2.26,ZB)],C(TM)*.95,0,70+sg)
fl=P([(-XW,0,ZB),(XW,0,ZB),(XW,0,1.5),(-XW,0,1.5)]); L.shape(fl,'#6d4327',line=0,bev=0,ga=0); FL=L.clipmask(fl); bw=.21
for i in range(int(2*XW/bw)+1):
    x=-XW+i*bw; z=ZB; f0=True
    while z>1.7: z1=z-(r.uniform(.3,1.7) if f0 else r.uniform(1.1,1.9)); f0=False; zz=max(z1,1.6); wood(L,P([(x+.003,0,z),(x+bw-.003,0,z),(x+bw-.003,0,zz),(x+.003,0,zz)]),C('#a86f42')*r.uniform(.88,1.08),90,1.2,int(r.integers(9999)),1.0,1.6,.4,(0,1),.05,3,FL); z=z1
L.shadow(P([(-XW,0,ZB),(XW,0,ZB),(XW,0,ZB-.25),(-XW,0,ZB-.25)]),0,0,7,.38,SH,clip=FL)
for x0,x1,y0,y1 in OP[:1]+[(.05,.93,.9,2.05)]:
    for i in range(2):
        a,b=x0+(x1-x0)*(i+.04)/2,x0+(x1-x0)*(i+.96)/2; L.shape(P([s.floor(c) for c in((a,y0,ZB),(b,y0,ZB),(b,y1,ZB),(a,y1,ZB))]),'#ffe0a2',line=0,bev=0,ga=0,al=.30,soft=1.6,clip=FL)
mt=P([(.0,.012,5.55),(1.0,.012,5.55),(1.0,.012,4.85),(.0,.012,4.85)]); L.shadow(mt,0,2,3,.4,SH,clip=FL); L.shape(mt,'#d9bf8c',line=1.7,ink=(96,66,40),bev=2,ga=.06,tex=cloth(2,9)); L.stroke(P([(.07,.012,5.49),(.93,.012,5.49),(.93,.012,4.91),(.07,.012,4.91)]),2.4,'#b5523c',True)
import space
space.setback(L,.45,.04)
# ── the plant tables (empty), the tall shelf (empty) ──
WD='#a4683a'; PT={}
def table(x0,x1,z0,z1,h,sd,low=None):
    O=Layer(W,H); L.shadow(P([s.floor(c) for c in((x0,h,z0),(x1,h,z0),(x1,h,z1),(x0,h,z1))]),0,0,7,.36,SH,clip=FL); L.shadow(P([(x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1)]),0,2,6,.42,SH,clip=FL)
    for x in(x0+.05,x1-.13): s.box(O,x,x+.08,0,h-.05,z1-.12,z1-.04,WD,sd+1,90,1.5,front=.72)
    if low: s.box(O,x0+.08,x1-.08,low-.04,low,z0+.08,z1-.06,WD,sd+2,0,1.6,top=1.35)
    for x in(x0+.05,x1-.13): s.box(O,x,x+.08,0,h-.05,z0+.03,z0+.11,WD,sd+3,90,1.7)
    s.box(O,x0+.04,x1-.04,h-.17,h-.05,z0+.02,z0+.05,WD,sd+4,0,1.6,front=.9); s.box(O,x0,x1,h-.05,h,z0,z1,WD,sd+5,0,1.8,top=1.42); O.shadow([p(x0+.03,h-.05,z0),p(x1-.03,h-.05,z0),p(x1-.03,h-.10,z0),p(x0+.03,h-.10,z0)],0,0,3,.45,(30,14,8),clip=O.alpha().clip(0,1)); L.over(O)
table(-2.72,-.62,5.30,5.86,.74,100,.22)
PT['back']=[p(x,.74,5.55) for x in(-2.42,-1.93,-1.43,-.93)]; PT['backlow']=[p(x,.22,5.5) for x in(-2.2,-1.67,-1.14)]; PT['left']=[p(-3.0,0,5.2),p(-2.72,0,4.55)]; PT['right']=[p(1.95,0,5.3),p(2.52,0,4.75)]; PT['door']=[p(-.22,0,5.35),p(1.32,0,5.35)]
SB='#8fb0ae'; O=Layer(W,H); x0,x1,z0,z1=2.12,3.12,5.55,5.92; L.shadow(P([s.floor(c) for c in((x0,1.9,z0),(x1,1.9,z0),(x1,0,z0),(x0,0,z0))]),0,0,8,.34,SH,clip=FL); O.shape(B(x0+.05,x1-.05,0,2.0,z1),C(SB)*.52,line=1.4,ink=IK,bev=0,ga=.1,tex=grain(90,1,12)); SV=(.10,.72,1.34)
s.box(O,x1-.06,x1,0,2.04,z0,z1,SB,161,90,1.7)
for h in SV: s.box(O,x0+.06,x1-.06,h-.045,h,z0+.01,z1,SB,170+int(h*30),0,1.5,top=1.3); O.shadow([p(x0+.06,h-.05,z0),p(x1-.06,h-.05,z0),p(x1-.06,h-.17,z0),p(x0+.06,h-.17,z0)],0,0,5,.4,(24,12,6),clip=O.clipmask(B(x0+.06,x1-.06,0,2.0,z0)))
s.box(O,x0,x0+.06,0,2.04,z0,z1,SB,160,90,1.7)
s.box(O,x0-.05,x1+.05,2.0,2.07,z0-.04,z1,SB,190,0,1.8); L.over(O); PT['shelf']=[p(x,h,5.7) for h in SV[1:] for x in(2.40,2.82)]
import lamps as LP
# ── two red lamps over the counter side of the shop ──
for x,z in((-1.67,4.6),(1.42,4.6)):
    X,Y=p(x,1.80,z); LP.pendant(L,X,Y,.86,-6,'#c4574a')
# ── a line of dried bunches is hung by the game; here is only its rail ──
beam(L,[p(-2.62,2.36,5.2),p(-.9,2.36,5.2),p(-.9,2.31,5.2),p(-2.62,2.31,5.2)],C(TM)*.9,0,201)
finish(L,(1000,40),warm=.20,bloom=.28,vig=.22)
# ── our side: the counter ──
O=Layer(W,H); z0,z1,h=1.18,1.80,.95; O.shadow([p(-3,h,z1),p(3,h,z1),(W+50,p(0,h,z1)[1]-16),(-50,p(0,h,z1)[1]-16)],0,0,7,.42,SH); y1=p(0,h,z1)[1]; y0=p(0,h,1.30)[1]; print('counter',y1,y0)
for i in range(4): za,zb=z1-(z1-1.30)*i/4,z1-(z1-1.30)*(i+1)/4; beam(O,[(-20,p(0,h,za)[1]),(W+20,p(0,h,za)[1]),(W+20,p(0,h,zb)[1]),(-20,p(0,h,zb)[1])],C('#b8763f')*(1.02,.97,1.04,1.)[i],0,300+i,1.2,2,.3)
beam(O,[(-20,y1-5),(W+20,y1-5),(W+20,y1+4),(-20,y1+4)],C('#c98a50'),0,310,1.8); beam(O,[(-20,y0),(W+20,y0),(W+20,H+10),(-20,H+10)],C('#8f552d'),0,311,2.0,5,.8)
O.shape(ell(860,y1+70,560,70),'#ffd792',line=0,bev=0,ga=0,al=.16,soft=26,clip=O.alpha().clip(0,1)); L.over(O)
im=L.image()[...,:3]; cv2.imwrite('rooms/counter.png',im); json.dump({a:[[round(float(c),1) for c in q] for q in b] for a,b in PT.items()},open('counter_pts.json','w')); print(PT); g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); print('L %.0f a %.0f b %.0f'%(g[...,0].mean(),g[...,1].mean()-128,g[...,2].mean()-128))
