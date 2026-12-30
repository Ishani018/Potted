"""The pet food pantry: a green and honey dresser with empty shelves (the food stands on them as separate objects), the arch back to the pet shop, terracotta tiles. One eye, one horizon."""
from house_out import *
import json
import decor as DC
def beam(L,q,col,ang=0,sd=0,line=1.7,bev=3,bk=.5): wood(L,q,col,ang,.38,sd,line,bev,bk,(0,1),.10,3)
L=Layer(W,H); s=Space(eye=1.42,hor=314,f=1030,sun=(-.35,-.62,-.5)); p,P,k=s.p,s.P,s.k; ZB=3.9; ZF=3.45; GR=C('#4f7d4c'); HN='#b87a43'; IK=(46,26,16); SH=(44,24,18); WL='#f1d9ac'
B=lambda x0,x1,y0,y1,z=ZB:[p(x0,y1,z),p(x1,y1,z),p(x1,y0,z),p(x0,y0,z)]
# wall: warm cream with a green panelled foot
L.shape(rect(-10,-10,W+10,H),WL,line=0,bev=0,ga=.08,g=(-1,.6),tex=cloth(.10,3))
beam(L,B(-3,3,2.44,2.62,ZB-.02),GR,0,9); L.shadow(B(-3,3,2.40,2.44),0,3,6,.3,SH)
beam(L,B(-3,3,.0,.16,ZB-.02),GR*.9,0,10)
# floor: honey-terracotta tiles
f0=p(0,0,ZB)[1]; fl=[(-20,f0),(W+20,f0),(W+20,H+20),(-20,H+20)]; L.shape(fl,'#7a4a2a',line=0,bev=0,ga=0); FL=L.clipmask(fl); r=np.random.default_rng(5); T=.42
for j in range(9):
    z1=ZB-j*T; z0=z1-T
    if z0<1.6: break
    for i in range(-9,9): x=i*T+(j%2)*T/2; q=P([(x+.006,0,z1),(x+T-.006,0,z1),(x+T-.006,0,z0+.012),(x+.006,0,z0+.012)]); L.shape(q,C('#b0713f')*r.uniform(.92,1.06),line=1.5,ink=(104,56,32),bev=2.5,bk=.4,ga=.05,tex=cloth(.5,int(r.integers(999))),clip=FL)
L.shadow(P([(-3,0,ZB),(3,0,ZB),(3,0,ZB-.2),(-3,0,ZB-.2)]),0,0,8,.4,SH,clip=FL)
# the arch back into the pet shop
ax0,ax1,ah=-2.32,-1.60,1.28; cx=(ax0+ax1)/2; hw=(ax1-ax0)/2
def arch(x0,x1,h,z,n=30): c=(x0+x1)/2; w=(x1-x0)/2; return [p(x0,0,z)]+[p(c-w*math.cos(t),h+w*math.sin(t),z) for t in np.linspace(0,math.pi,n)]+[p(x1,0,z)]
o=arch(ax0-.13,ax1+.13,ah,ZB-.03); L.shadow(o,-6,6,8,.34,SH); L.shape(o,GR*1.05,line=2.2,ink=(24,42,26),bev=6,bk=.7,ga=.14,tex=grain(90,.3,3)); i_=arch(ax0,ax1,ah,ZB-.03); DW=C('#9a6440'); DI=(66,36,20)
# the door itself: the same brown arched door as in the shop, with a glass top
L.shape(i_,DW,line=1.9,ink=(24,42,26),bev=0,ga=.08,g=(0,1),tex=grain(90,.3,7)); D=L.clipmask(i_); L.shape([p(ax0,ah+.4,ZB),p(ax0+.035,ah+.4,ZB),p(ax0+.035,0,ZB),p(ax0,0,ZB)],(50,26,14),line=0,bev=0,ga=0,al=.35,soft=4,clip=D)
def garch(m,y): c=(ax0+ax1)/2; w=hw-m; return [p(c-w,y,ZB-.03)]+[p(c-w*math.cos(t),ah+w*math.sin(t),ZB-.03) for t in np.linspace(0,math.pi,30)]+[p(c+w,y,ZB-.03)]
G0=.66; L.shape(garch(.095,G0-.035),DW*.80,line=1.7,ink=DI,bev=3,ga=.05); i_=garch(.13,G0); L.shape(i_,'#fbe3ae',line=0,bev=0,ga=0); A=L.clipmask(i_)
# through the arch: the pet shop itself
im=cv2.imread('../pets/s_petshop.png')[...,2::-1].astype(np.float32); sc=im.shape[1]/1677; q=np.array(i_); X0,Y0,X1,Y1=[int(round(v*S)) for v in(q[:,0].min(),q[:,1].min(),q[:,0].max(),q[:,1].max())]; y_0,y_1=150,520; ww=(y_1-y_0)*(X1-X0)/(Y1-Y0); im=cv2.resize(im[int(y_0*sc):int(y_1*sc),int((935-ww/2)*sc):int((935+ww/2)*sc)],(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); u=max(0,-X0); m=A[Y0:Y1,X0+u:X1,None]; d_=L.a[Y0:Y1,X0+u:X1]; im=im[:d_.shape[0],u:]; d_[...,:3]=d_[...,:3]*(1-m)+im*m; L.stroke(i_,1.9,(24,42,26),True)
L.shape(i_,(214,232,226),line=0,bev=0,ga=0,al=.07)
for u,w_ in((-.16,.075),(-.02,.028)): L.shape([p(cx+u+.34,ah+.5,ZB),p(cx+u+.34+w_,ah+.5,ZB),p(cx+u-.18+w_,G0,ZB),p(cx+u-.18,G0,ZB)],(255,252,240),line=0,bev=0,ga=0,al=.30,soft=1,clip=A)      # light on the glass
L.shadow([p(cx-hw+.13,ah+hw,ZB),p(cx-hw+.16,ah+hw,ZB),p(cx-hw+.16,G0,ZB),p(cx-hw+.13,G0,ZB)],0,0,4,.35,SH,clip=A)
for q in(B(cx-.016,cx+.016,G0,ah+hw-.13,ZB-.04),B(cx-hw+.13,cx+hw-.13,ah-.016,ah+.016,ZB-.04)): L.shape(q,DW*1.04,line=1.5,ink=DI,bev=1.5,ga=0,clip=A)
L.stroke(i_,1.9,DI,True)
for a_,b_ in((cx-hw+.095,cx-.03),(cx+.03,cx+hw-.095)): L.shape(B(a_,b_,.10,.53,ZB-.03),DW*.88,line=1.6,ink=DI,bev=3,ga=.06,g=(0,1)); L.shape(B(a_+.035,b_-.035,.14,.49,ZB-.03),DW*1.05,line=1.2,ink=DI,bev=2,ga=.05,g=(0,1))
X,Y=p(ax1-.05,.72,ZB-.05); L.shadow(ell(X-2,Y+5,8,10),0,0,3,.4,SH); L.shape(ell(X,Y,7.5,9),'#e0a63e',line=1.7,ink=DI,bev=3,ga=.1); L.shape(ell(X-2,Y-3,2,2.6),'#fff0bf',line=0,bev=0,ga=0)
# ── the dresser ──
x0,x1=-1.16,1.94; top=2.30; SV=[.44,.98,1.52]; UP=2.10; TK=.118                       # shelf tops
L.shadow([p(x0-.16,top,ZB),p(x0+.05,top,ZB),p(x0+.05,0,ZB),p(x0-.16,0,ZB)],0,4,9,.42,SH); L.shadow(P([(x0-.12,0,ZF-.02),(x1,0,ZF-.02),(x1,0,ZF+.1),(x0-.12,0,ZF+.1)]),0,6,8,.55,SH,clip=FL)
BK=C('#c48d55'); L.shape(B(x0,x1,.1,top,ZB-.02),BK,line=0,bev=0,ga=.05,g=(0,1)); M=L.clipmask(B(x0,x1,.1,top,ZB-.02))
nb=11
for i in range(nb): u=x0+i*(x1-x0)/nb; L.shape(B(u,u+(x1-x0)/nb,.1,top,ZB-.02),BK*(1.,1.05,.96,1.03)[i%4],line=1.4,ink=(120,74,40),bev=1.5,bk=.3,ga=.04,tex=grain(90,.30,200+i),clip=M)
for h in(.30,.84,1.38): # a warm light under every shelf
    for i in range(6): X,Y=p(x0+(i+.5)*(x1-x0)/6,h+.45,ZB-.02); L.glow(ell(X,Y,62,30),24,.16,(255,226,170),clip=M)
s.box(L,x0-.05,x0+.03,0,top,ZF,ZB,GR,30,90,2.0,side=.75); s.box(L,x1-.03,x1+.05,0,top,ZF,ZB,GR,31,90,2.0,side=.75)
for sx,xx in((1,x0+.03),(-1,x1-.03)): L.shape([p(xx,UP,ZB),p(xx+sx*.10,UP,ZB),p(xx+sx*.10,.44,ZB),p(xx,.44,ZB)],(40,20,8),line=0,bev=0,ga=0,al=.42 if sx<0 else .28,soft=8)
PT={}
for n,h in enumerate(SV):
    q=[p(x0+.03,h-TK,ZB-.02),p(x1-.03,h-TK,ZB-.02),p(x1-.03,h-TK-.16,ZB-.02),p(x0+.03,h-TK-.16,ZB-.02)]; n>0 and L.shadow(q,0,0,8,.36,SH)
    t=P([(x0+.03,h,ZB-.02),(x1-.03,h,ZB-.02),(x1-.03,h,ZF),(x0+.03,h,ZF)])
    if h<1.42: wood(L,t,C(HN)*1.16,0,1,40+n,1.7,2,.4,(0,1),.10,3)
    else: wood(L,P([(x0+.03,h-TK,ZB-.02),(x1-.03,h-TK,ZB-.02),(x1-.03,h-TK,ZF),(x0+.03,h-TK,ZF)]),C(HN)*.6,0,1,40+n,1.7,2,.4,(0,1),.10,3)
    beam(L,B(x0+.03,x1-.03,h-TK,h,ZF-.01),GR*.86,0,50+n,1.9); beam(L,B(x0+.03,x1-.03,h-.016,h,ZF-.012),C(HN)*1.02,0,70+n,1.6); PT[n]=[p(x0,h,ZF-.01),p(x1,h,ZF-.01),p(x0,h-TK,ZF-.01)]
# foot with three drawers
beam(L,B(x0-.05,x1+.05,0,SV[0]-TK,ZF-.02),GR*.95,0,60,2.0); w=(x1-x0-.16)/3
for i in range(3):
    a=x0+.05+i*(w+.03); q=B(a,a+w,.05,.31,ZF-.03); L.shape(rnd(q,4),GR*1.12,line=1.9,ink=(24,42,26),bev=4,bk=.6,ga=.10,tex=grain(0,.3,70+i)); X,Y=p(a+w/2,.18,ZF-.04); [L.shape(ell(X+dx,Y+dy,rr,rr),'#fbeecb',line=1.5,ink=(24,42,26),bev=2,ga=0) for dx,dy,rr in((0,5,9),(-10,-4,4.4),(-3.6,-10,4.6),(3.8,-10,4.6),(10.4,-4,4.4))]
# scalloped green crown board
z=ZF-.03; n=14; e=[p(x0-.08,top+.02,z),p(x1+.08,top+.02,z)]; yb=2.10; q=[p(x0-.08,top+.02,z),p(x1+.08,top+.02,z),p(x1+.08,yb,z)]
for i in range(n): a=x1+.08-(x1-x0+.16)*i/n; b=x1+.08-(x1-x0+.16)*(i+1)/n; q+=[p((a+b)/2+(a-b)/2*math.cos(t),yb-.055*math.sin(t),z) for t in np.linspace(0,math.pi,9)]
L.shadow(q,0,9,8,.42,SH,clip=L.clipmask(B(x0,x1,.5,2.2,ZB-.02))); L.shape(q,GR*1.05,line=2.1,ink=(24,42,26),bev=4,bk=.6,ga=.12,tex=grain(0,.3,81)); beam(L,B(x0-.13,x1+.13,top,top+.075,z-.04),C(HN),0,82,2.0)
for i in range(n): X,Y=p(x0-.08+(x1-x0+.16)*(i+.5)/n,yb+.015,z); L.shape(ell(X,Y,4.6,4.6),'#fbeecb',line=1.3,ink=(24,42,26),bev=1.5,ga=0)
# rug
q=[p(.35+1.0*math.cos(t),.008,2.95+.27*math.sin(t)) for t in np.linspace(0,2*math.pi,70,endpoint=False)]; L.shadow(q,-3,4,5,.35,SH,clip=FL); L.shape(q,'#e9cfa0',line=1.9,ink=(110,70,44),bev=3,ga=.08,tex=cloth(.4,6))
for kx,c in((.86,'#7f9c66'),(.62,'#cf8a6b')): L.stroke([p(.35+kx*math.cos(t),.008,2.95+.27*kx*math.sin(t)) for t in np.linspace(0,2*math.pi,70)],4,c)
def pic(f,cx,y,w,foot=True,flip=False,sh=True):
    o=cv2.imread(f,-1); o=o[:,::-1] if flip else o; k=w*S/o.shape[1]; o=cv2.resize(o,(int(w*S),int(o.shape[0]*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).astype(np.float32); hh=o.shape[0]; xx=int(cx*S-o.shape[1]/2); yy=int(y*S-hh) if foot else int(y*S); a=(o[...,3]/255).clip(0,1); L.put(o[...,2::-1]*1.0,a,xx,yy)
# the plants of the pet shop next door: a basket by the arch, one by the dresser, and big leaves close to us
DC.floor_plant(L,1338,722,205,0)
DC.hang_plant(L,238,112,.80,5,top=40,trails=((-.95,70),(-.3,36),(.4,44),(.95,86)))
finish(L,(1100,30),warm=.05,bloom=.08,vig=.10)
cv2.imwrite('rooms/pantry.png',L.image()[...,:3]); print({a:[[round(float(c),1) for c in q] for q in b] for a,b in PT.items()},'arch',p(ax0,ah+hw,ZB),p(ax1,0,ZB))
