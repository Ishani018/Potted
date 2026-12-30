"""The grand lobby of the apartment building, after the owner's own picture: double front doors with a round window, letter boxes, hanging globe lamps, the butler's desk back by the wall, and a sweeping carpeted stair up to a tall window. Same kit as the flats."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read().replace('CE=2.72','CE=3.42').replace('1:3.42,2:6.55','1:3.42,2:6.55,"L":3.85'); a_=src.index('# ── floor and ceiling'); b_=src.index('# ── side walls')
exec(src[:a_]); X=3.85; XL=-2.45; PAL=dict(wall='#f3dcae',leaf='#a9a868',fl='#fffaf0',ht='#d98a5c',foot='#8f5534',door='#7d4229',tim='#7c4729',floor=('#c98a52','#b67440')); PALS['1b']=PAL; exec(src[a_:b_])
TM=C(PAL['tim']); FT=C(PAL['foot']); BRS='#e2a840'; GRN=C('#9c3f3c'); GOLD='#e3bd6c'; B=Bk(ZB); LW=lambda u,v:p(XL,v,u); RW=lambda u,v:p(X,v,u)
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
import lamps as LP
def globe(x,y,r,top): LP.globe(L,x,y,r/32*1.18,top)
# ── the back wall and its big opening for the stair ──
ox0,ot=1.78,CE-.26; BW=L.clipmask(m_(B,box(XL,ox0,0,CE))); paper(B,XL,ox0,.92,CE,BW,1.,11); foot(B,XL,ox0,BW,1.,50,.94,.60)
# ── the stair hall behind: tall window, landing, papered wall ──
hall=L.clipmask(m_(B,box(ox0,X,0,ot))); zt=7.95; b2=Bk(zt); LY=1.70; n=10; rs=LY/n; z0=4.30; rn=(6.85-z0)/n; zl=z0+n*rn
wallR=L.clipmask(m_(RW,box(3.0,zt,0,CE+.6)))
L.shape(m_(B,box(ox0,X,0,ot)),C(PAL['wall'])*.93,line=0,bev=0,ga=0,clip=hall); paper(b2,ox0,X,LY,CE+.9,hall,.97,60)
win(b2,3.02,.56,LY+.34,3.02,113,70,4,(2.52,)); shp(m_(b2,box(ox0,X,LY,LY+.16)),FT*1.0,1.5,2,41,clip=hall)
paper(RW,3.0,zt,.4,CE+.9,wallR,.90,62); L.stroke(m_(RW,[(zt,LY),(zt,CE+.6)]),2,IK,clip=hall)
f_=lambda z:np.clip((z-z0)/rn,0,n)*rs                                                    # height of the flight at depth z
zz=np.linspace(3.6,zt,60); band=lambda h:[(z,f_(z)+h) for z in zz]
L.shape(m_(RW,band(-.6)+band(1.02)[::-1]),FT*.92,line=1.8,ink=IK,bev=2,ga=.08,tex=grain(60,.8,33),clip=wallR)
for i in range(9):
    a=z0+.02+i*.30; b=a+.24; g=lambda z,h:(z,f_(z)+h); L.shape(m_(RW,[g(a,.86),g(b,.86),g(b,.24),g(a,.24)]),FT*.76,line=1.4,ink=FT*.4,bev=0,clip=wallR); L.shape(m_(RW,[g(a+.04,.80),g(b-.04,.80),g(b-.04,.30),g(a+.04,.30)]),FT*1.0,line=1.1,ink=FT*.5,bev=2,clip=wallR)
L.shape(m_(RW,band(.96)+band(1.10)[::-1]),TM*1.45,line=1.8,ink=IK,bev=2.5,bk=.7,clip=wallR)
hs=1-cv2.GaussianBlur(hall,(0,0),14*S); L.a[...,:3]=L.a[...,:3]*(1-.34*(hs*hall)[...,None])+C(SH)*.34*(hs*hall)[...,None]
# ── left wall: the double front doors under an arched light ──
cl=L.clipmask(m_(LW,box(2.4,ZB,0,CE))); paper(LW,2.4,ZB,.92,CE,cl,.95,4); foot(LW,2.4,ZB,cl,.94,19,.94,.5); L.shadow(m_(LW,box(ZB-.4,ZB+.2,0,CE)),0,0,20,.30,SH,clip=cl)
L.shape(m_(LW,box(2.4,ZB,CE-.24,CE)),TM*1.0,line=1.8,ink=IK,bev=3,ga=.1,tex=grain(0,1,3))
dc,dw,dt=4.52,.74,1.98; ar=lambda w,h,y=dt:[(dc-w*math.cos(a),y+h*math.sin(a)) for a in np.linspace(0,math.pi,40)]
fr=[(dc-dw-.20,0)]+ar(dw+.20,.86)+[(dc+dw+.20,0)]; L.shadow(m_(LW,fr),5,4,9,.42,SH); shp(m_(LW,fr),TM*1.12,2.2,5,4,90); shp(m_(LW,[(dc-dw-.10,0)]+ar(dw+.10,.75)+[(dc+dw+.10,0)]),TM*.92,1.6,3,5,90)
hole=[(dc-dw,0)]+ar(dw,.64)+[(dc+dw,0)]; shp(m_(LW,hole),TM*.8,2,0); tr=ar(dw-.05,.55,dt+.05); see(LW,tr); L.stroke(m_(LW,tr),2,IK,True); TC=L.clipmask(m_(LW,tr))
for t in np.linspace(0,math.pi,7)[1:-1]: L.stroke(m_(LW,[(dc-.20*math.cos(t),dt+.05+.17*math.sin(t)),(dc-dw*math.cos(t),dt+.05+.60*math.sin(t))]),5,IK,clip=TC); L.stroke(m_(LW,[(dc-.20*math.cos(t),dt+.05+.17*math.sin(t)),(dc-dw*math.cos(t),dt+.05+.60*math.sin(t))]),2.8,TM*1.4,clip=TC)
shp(m_(LW,ar(.21,.18,dt+.05)),TM*1.3,1.6,2)
DR=C(PAL['door']); R_=.50; cy=1.40
for sg in(-1,1):
    a,b=sorted((dc,dc+sg*dw)); shp(m_(LW,box(a,b,0,dt-.03)),DR*(1.10 if sg>0 else 1.02),2,4,6+sg,90); shp(m_(LW,box(a+.10,b-.10,.16,.72)),DR*.80,1.5,0,9); shp(m_(LW,box(a+.15,b-.15,.22,.66)),DR*1.18,1.3,3,10+sg,90)
    hq=lambda r,sg=sg,e=.035:[(dc+sg*max(r*math.cos(t),e),cy+r*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,40)]
    shp(m_(LW,hq(R_+.055,e=.012)),BRS if 0 else TM*1.45,1.8,3); see(LW,hq(R_)); GM=L.clipmask(m_(LW,hq(R_))); L.shape(m_(LW,hq(R_)),'#fff0c0',line=0,bev=0,ga=0,al=.10)
    for q in([(dc+sg*.26,cy-R_),(dc+sg*.26,cy+R_)],[(dc,cy+.13),(dc+sg*R_,cy+.13)],[(dc,cy-.18),(dc+sg*R_,cy-.18)]): L.stroke(m_(LW,q),4.6,IK,clip=GM); L.stroke(m_(LW,q),2.4,TM*1.5,clip=GM)
    L.stroke(m_(LW,hq(R_)),2,IK,True)
    shp(m_(LW,box(*sorted((dc+sg*.045,dc+sg*.115)),.80,1.10)) if 0 else rnd(m_(LW,box(*sorted((dc+sg*.045,dc+sg*.125)),.74,1.06)),3),BRS,1.6,2.5); x,y=LW(dc+sg*.085,.90); x2,y2=LW(dc+sg*.23,.90); L.stroke([(x,y),(x2,y2)],6.4,IK); L.stroke([(x,y),(x2,y2)],3.8,'#f0c260')
L.stroke(m_(LW,[(dc,0),(dc,dt-.03)]),2.4,IK)
for sg in(-1,1): u=dc+sg*(dw+.10); shp(m_(LW,box(u-.13,u+.13,0,.24)),TM*1.0,1.8,3); shp(m_(LW,box(u-.13,u+.13,dt-.05,dt+.05)),TM*1.35,1.8,2.5)
# ── frame: posts, beam, brackets, rafters ──
tim(B,XL,X,CE-.26,CE,1.,0,80); L.shadow(m_(B,box(XL,ox0,CE-.35,CE-.26)),0,2,7,.38,SH,clip=BW)
rafters((-1.05,ox0-.09)); 
for a,b in((XL,XL+.18),(ox0-.20,ox0+.02)): L.shadow(m_(B,box(a-.05,b+.08,0,CE-.26)),4,0,8,.30,SH,clip=BW); tim(B,a,b,0,CE-.24,1.08,90,83); shp(m_(B,box(a-.03,b+.03,0,.20)),TM*1.0,1.8,3); shp(m_(B,box(a-.03,b+.03,CE-.40,CE-.24)),TM*1.3,1.8,2.5)
L.shape(m_(RW,box(3.0,ZB,CE-.26,CE)),TM*.98,line=1.8,ink=IK,bev=3,ga=.1,tex=grain(0,1,13))
# ── letter boxes ──
bx0,bx1,by0,by1=-2.02,-.56,1.10,1.80; q=m_(B,box(bx0-.06,bx1+.06,by0-.06,by1+.06)); L.shadow(q,4,6,8,.42,SH,clip=BW); shp(q,TM*1.02,2,4,3); shp(m_(B,box(bx0-.11,bx1+.11,by1+.04,by1+.12)),TM*1.3,1.8,2.5,4)
cw,ch=(bx1-bx0)/6,(by1-by0)/3
for i in range(6):
    for j in range(3):
        a,b=bx0+i*cw,by0+j*ch; r=np.random.default_rng(i*7+j); q=m_(B,box(a+.022,a+cw-.022,b+.022,b+ch-.022)); shp(rnd(q,2.5),mix('#9a6340','#865233',r.uniform()),1.5,3,i+j*6,0); 
        x,y=B(a+cw/2,b+ch*.66); L.shape(rnd(rect(x-10,y-4.5,x+10,y+4.5),2),'#f1e2bd',line=1.3,ink=IK,bev=1); x,y=B(a+cw/2,b+ch*.30); L.shape(ell(x,y,3.2,3.2),BRS,line=1.3,ink=IK,bev=1.5)
        if (i,j) in((1,1),(4,2)): x,y=B(a+cw/2,b+ch*.66); L.shape([(x-11,y-3),(x+8,y-6),(x+10,y+5),(x-9,y+8)],'#fbf3de',line=1.3,ink=IK,bev=0); L.shape(ell(x+1,y+1,2.2,2.2),'#c0523f',line=0,bev=0)
# ── light and shade on the floor ──
L.shadow(P([(XL,0,ZB),(X,0,ZB),(X,0,ZB-.18),(XL,0,ZB-.18)]),0,0,8,.42,SH,clip=FL); L.shadow(P([(XL,0,ZB),(XL+.22,0,ZB),(XL+.22,0,2.4),(XL,0,2.4)]),0,0,9,.42,SH,clip=FL)
[sunpatch([(XL,a,z),(XL,a+.9,z),(XL,a+.9,z+.5),(XL,a,z+.5)],.30) for a,z in((.95,3.95),(.95,4.55))]
def rug(x0,x1,z0,z1,col,edge='#ecd9b0',sd=1):
    q=P([(x0,0,z1),(x1,0,z1),(x1,0,z0),(x0,0,z0)]); L.shadow(q,0,3,4,.42,SH); L.shape(q,col,line=2,ink=IK,bev=0,ga=.10,tex=cloth(.45,sd)); g=lambda e,e2=None:P([(x0+e,0,z1-e),(x1-e,0,z1-e),(x1-e,0,z0+e),(x0+e,0,z0+e)])
    L.stroke(g(.07),3,edge,True); L.stroke(g(.24),1.6,edge,True); cm=L.clipmask(q); cx,cz=(x0+x1)/2,(z0+z1)/2; w=x1-x0-.6; nn=int(w/.52)
    fl=lambda x,z,r_,c,h:[L.shape(P([(x+r_*.62*math.cos(a)+r_*.52*math.cos(b),0,z+r_*.62*math.sin(a)+r_*.52*math.sin(b)) for b in np.linspace(0,6.28,14)]),c,line=1,ink=C(col)*.55,bev=0,ga=0,clip=cm) for a in np.linspace(0,6.28,6)[:5]]+[L.shape(P([(x+r_*.30*math.cos(b),0,z+r_*.30*math.sin(b)) for b in np.linspace(0,6.28,12)]),h,line=0,bev=0,ga=0,clip=cm)]
    ln=[(x0+.42+i*(x1-x0-.84)/60,0,cz+.10*math.sin(i*.63)) for i in range(61)]; L.stroke(P(ln),2.2,mix(col,'#f0c9a8',.55),clip=cm)
    for i in range(0,60,3):
        x,_,z=ln[i]; sg=1 if (i//3)%2 else -1; L.shape(smooth(P([(x,0,z),(x+.05,0,z+sg*.07),(x+.15,0,z+sg*.10),(x+.09,0,z+sg*.02)]),True,4),mix(col,'#f0c9a8',.6),line=0,bev=0,ga=0,clip=cm)
    for i in range(nn): x=x0+.30+(i+.5)*w/nn; z=cz+.10*math.sin((x-x0-.42)/(x1-x0-.84)*60*.63); fl(x,z,.085,('#e8b9a4','#f3e6c8')[i%2],'#c98a4a')
    for sg,xx in((-1,x0),(1,x1)):
        for z in np.arange(z0+.03,z1,.055): L.stroke(P([(xx,0,z),(xx+sg*.07,0,z-.01)]),1.7,edge)
mat=P([(XL+.10,0,5.24),(XL+.86,0,5.24),(XL+.86,0,4.10),(XL+.10,0,4.10)]); L.shadow(mat,0,2,4,.4,SH,clip=FL); L.shape(mat,GRN,line=1.9,ink=IK,bev=0,ga=.1,tex=cloth(.45,7)); L.stroke(P([(XL+.17,0,5.15),(XL+.79,0,5.15),(XL+.79,0,4.19),(XL+.17,0,4.19)]),2.4,GOLD,True)
rug(-1.95,1.75,3.12,3.86,'#9c3f3c',GOLD)
space.setback(L,.42,.05)
globe(*B(-1.55,2.52),21,B(0,CE-.24)[1]); globe(*B(.98,2.52),21,B(0,CE-.24)[1]); globe(*b2(3.02,3.42),17,b2(0,CE+.5)[1])
# ── the stair ──
shp(m_(B,box(ox0,2.3,0,.6)),FT*.9,1.4,0)
xl=lambda z:1.98-.42*np.clip((5.5-z)/1.2,0,1)**2; CW=.30                                  # the left side sweeps outward toward the foot
L.shadow(P([(xl(z)-.10,0,z) for z in np.linspace(z0-.08,ZB,12)]+[(X,0,ZB),(X,0,z0-.08)]),-3,3,9,.5,SH,clip=FL)
if 1: L.shape(P([(1.98,LY,zt),(X,LY,zt),(X,LY,zl),(1.98,LY,zl)]),TM*1.4,line=0,bev=0,ga=0,clip=hall)
def step(i,clip=None):
    z=z0+i*rn; y=(i+1)*rs; a=xl(z); b=X; a2=xl(z+rn); k=1.02-.010*i
    if y<s.e: L.shape(P([(a2,y,z+rn+.02),(b,y,z+rn+.02),(b,y,z-.03),(a-.03,y,z-.03)]),TM*1.72,line=1.4,ink=IK,bev=0,ga=.05,tex=grain(0,.8,i),clip=clip); L.shape(P([(a2+CW,y,z+rn+.02),(b-CW,y,z+rn+.02),(b-CW,y,z-.03),(a+CW,y,z-.03)]),GRN*1.20,line=1.2,ink=GRN*.4,bev=0,ga=0,tex=cloth(.4,i),clip=clip); [L.stroke(P([(a2+sg_,y,z+rn),(a+sg_,y,z-.03)]),2,GOLD,clip=clip) for sg_ in(CW+.07,)]; L.stroke(P([(b-CW-.07,y,z+rn),(b-CW-.07,y,z-.03)]),2,GOLD,clip=clip)
    L.shape(P([(a,y-rs,z),(b,y-rs,z),(b,y-.02,z),(a,y-.02,z)]),TM*1.22*k,line=1.4,ink=IK,bev=1.5,ga=.10,tex=grain(0,.8,i+20),clip=clip); L.shape(P([(a-.03,y-.045,z-.03),(b,y-.045,z-.03),(b,y,z-.03),(a-.03,y,z-.03)]),TM*1.55*k,line=1.3,ink=IK,bev=1.5,ga=0,clip=clip)
    L.shape(P([(a+CW,y-rs,z-.03),(b-CW,y-rs,z-.03),(b-CW,y,z-.035),(a+CW,y,z-.035)]),GRN*.96*k,line=1.3,ink=GRN*.4,bev=0,ga=.25,tex=cloth(.4,i+9),clip=clip)
    for x in(a+CW+.07,b-CW-.07): L.stroke(P([(x,y-rs,z-.035),(x,y,z-.035)]),2,GOLD,clip=clip)
    L.stroke(P([(a+CW-.04,y-rs+.012,z-.04),(b-CW+.04,y-rs+.012,z-.04)]),2.6,BRS,clip=clip)
for i in range(n-1,-1,-1): step(i)
L.shape(P([(1.98,LY,zl-.03),(X,LY,zl-.03),(X,LY+.0,zl-.03),(1.98,LY-.05,zl-.03)]),TM*1.5,line=0,bev=0,ga=0)
# its near side: a panelled skirt under a curving string
zs=np.linspace(z0-.02,zl,40); side=[(xl(z),0,z) for z in zs]+[(xl(z),f_(z)+rs*.35,z) for z in zs[::-1]]; L.shape(P(side),FT*1.02,line=2,ink=IK,bev=3,bk=.4,ga=.12,g=(-1,0),tex=grain(90,.8,71))
zp=np.linspace(4.72,6.6,5)
for a,b in zip(zp[:-1],zp[1:]):
    z_=np.linspace(a+.05,b-.05,8); up=lambda z,d:max(f_(z)-d,.24); L.shape(P([(xl(z)-.004,.18,z) for z in z_]+[(xl(z)-.004,up(z,.17),z) for z in z_[::-1]]),FT*.80,line=1.5,ink=FT*.4,bev=0,ga=0); z_=np.linspace(a+.09,b-.09,8); f_(b)>.55 and L.shape(P([(xl(z)-.006,.23,z) for z in z_]+[(xl(z)-.006,max(up(z,.23),.27),z) for z in z_[::-1]]),FT*1.12,line=1.2,ink=FT*.5,bev=2.5)
L.shape(P([(xl(z)-.02,f_(z)-.05,z) for z in zs]+[(xl(z)-.02,f_(z)+rs*.75,z) for z in zs[::-1]]),TM*1.32,line=1.9,ink=IK,bev=3,bk=.6,ga=.06,tex=grain(30,.8,72)); L.shape(P([(xl(z)-.012,0,z) for z in zs]+[(xl(z)-.012,.12,z) for z in zs[::-1]]),TM*.95,line=1.6,ink=IK,bev=2)
for i,z in enumerate(np.arange(zl-.10,z0+.12,-.150)): x=xl(z); k=s.k(z); baluster(L,p(x,0,z)[0],p(x,f_(z)+.90,z)[1],p(x,f_(z)+rs*.7,z)[1],.036*k,TM*1.5)
zr=np.linspace(z0+.02,zl+.1,40); r_=P([(xl(z),f_(z)+.94+.05*math.exp(-((z-z0)/.2)**2),z) for z in zr])
L.shape(P([(xl(z)-.055,f_(z)+.90,z) for z in zr]+[(xl(z)-.055,f_(z)+1.0,z) for z in zr[::-1]]),TM*1.35,line=2,ink=IK,bev=4,bk=.8); L.stroke(P([(xl(z)-.05,f_(z)+.985,z) for z in zr]),2.6,TM*2.0)
def newel(x,z,h):
    w=.105; s.box(L,x-w-.05,x+w+.05,0,.22,z-w-.05,z+w+.05,TM*1.05,3,0); s.box(L,x-w,x+w,.22,h,z-w,z+w,TM*1.28,9,90); F=lambda u,v:p(x+u,v,z-w-.001); shp(m_(F,box(-.065,.065,.34,h-.16)),TM*.95,1.5,0); shp(m_(F,box(-.042,.042,.38,h-.20)),TM*1.45,1.2,2,4,90); s.box(L,x-w-.04,x+w+.04,h,h+.07,z-w-.04,z+w+.04,TM*1.5,5,0)
    a,b=p(x,h+.19,z); r=.085*s.k(z); b+=r*.45; L.shape(ell(a,b+r*.95,r*.55,r*.25),TM*1.2,line=1.6,ink=IK,bev=1.5); L.shape(ell(a,b,r,r),TM*1.65,line=2,ink=IK,bev=6,bk=.9)
_x=xl(zl); s.box(L,_x-.07,_x+.07,f_(zl)-.02,f_(zl)+1.10,zl-.02,zl+.12,TM*1.28,9,90); s.box(L,_x-.10,_x+.10,f_(zl)+1.10,f_(zl)+1.16,zl-.05,zl+.15,TM*1.5,5,0); _a,_b=p(_x,f_(zl)+1.16,zl+.05); L.shape(ell(_a,_b-7,7,7),TM*1.65,line=1.7,ink=IK,bev=4,bk=.9)
newel(xl(z0)-.03,z0-.04,1.04)
# ── the butler's desk, back by the wall, with angled corners ──
dx0,dx1,dz0,dz1,dh=-.32,1.30,5.22,5.72,1.02; ch=.17; FP=[(dx0,dz1),(dx0,dz0+ch),(dx0+ch,dz0),(dx1-ch,dz0),(dx1,dz0+ch),(dx1,dz1)]
L.shadow(P([(a-.08,0,b-.10) for a,b in FP]),2,2,9,.52,SH,clip=FL)
def face(a,b,k,np_):
    F=lambda t,v:p(a[0]+(b[0]-a[0])*t,v,a[1]+(b[1]-a[1])*t); w=math.hypot(b[0]-a[0],b[1]-a[1]); c=FT*1.22*k; shp(m_(F,box(0,1,0,dh-.05)),c,1.9,3,40,0)
    for i in range(np_): u0,u1=(i+.0)/np_+.045/w*1.0,(i+1.)/np_-.045/w; shp(m_(F,box(u0,u1,.22,dh-.18)),c*.78,1.5,0,i,90); d=.045/w; shp(m_(F,box(u0+d,u1-d,.27,dh-.23)),c*1.12,1.2,3,i+8,90)
    shp(m_(F,box(-.01,1.01,0,.14)),TM*1.02*k,1.7,2.5,9); shp(m_(F,box(0,1,dh-.13,dh-.05)),TM*1.25*k,1.5,2,9)
face(FP[1],FP[2],.84,1); face(FP[3],FP[4],.92,1); face(FP[2],FP[3],1.,4)
top=lambda y,e:P([(a+(e if a>.5 else -e),y,b-e*(b<5.6)) for a,b in FP]); L.shape(top(dh-.05,.06),TM*1.0,line=1.9,ink=IK,bev=0); L.shape(top(dh,.06),C('#a8653a')*1.12,line=1.9,ink=IK,bev=2.5,bk=.6,tex=grain(0,.8,60))
D=lambda u,z:p(u,dh,z); ds=lambda u,z,w_,al=.4:L.shadow(ell(D(u,z)[0]+3,D(u,z)[1]+1,w_,w_*.22),0,1,3,al,SH)
# ledger, bell, brass lamp
x,y=D(-.02,5.40); ds(-.02,5.40,36); L.shape(rnd(rect(x-32,y-11,x+32,y+1),2),'#8a4a3c',line=1.6,ink=IK,bev=2); L.shape(rect(x-30,y-8,x+33,y-2),'#fbf1da',line=1.1,ink=IK,bev=0); L.shape(rnd(rect(x-25,y-19,x+26,y-10),2),'#4f7078',line=1.6,ink=IK,bev=2); L.shape(rect(x-23,y-16.5,x+27,y-12.5),'#fbf1da',line=1.1,ink=IK,bev=0)          # the guest book and the post book
x,y=D(.76,5.40); k=s.k(5.40); ds(.80,5.40,16); L.shape(ell(x,y,14,4.4),'#7a4a2d',line=1.6,ink=IK,bev=1.5); L.shape([(x-11.5,y-2)]+[(x+11.5*math.cos(t),y-3-12*math.sin(t)) for t in np.linspace(math.pi,0,24)]+[(x+11.5,y-2)],BRS,line=1.7,ink=IK,bev=4,bk=.9,g=(-1,.2),ga=.3); L.shape(ell(x,y-16.5,2.6,2.4),'#f3cf73',line=1.3,ink=IK,bev=1); BELL=(x,y-8)
x,y=D(1.08,5.50); LP.table(L,x,y,.92); LAMP=(x,y-56)
finish(L,(W*.22,120),warm=.13,bloom=.20,vig=.17,sat=1.06)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/lobby.png',A_)
if S==2: cv2.imwrite('/Users/ishani/Desktop/Projects/potted/assets/homes/lobby.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,88])
print(A_.shape,'deskback',D(0,dz1),'front',D(0,dz0),'bell',BELL,'lamp',LAMP,'door',LW(dc-dw,0),LW(dc+dw,0),LW(dc,2.6),'stair foot',p(xl(z0),0,z0),'landing',p(2.6,LY,7.2),'boxes',B(bx0,by1),B(bx1,by0))
