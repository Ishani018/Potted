"""The sunroom upstairs, a bright afternoon: a bay window you can sit in, a cushioned seat all the way round it, boarded floor, a woven rug, and a plant ladder on each side."""
from house_out import *
import space,os; FG=os.environ.get('FG')
TB='#a7663a'
L=Layer(W,H); s=Space(eye=1.75,hor=270,f=900,sun=(-.40,-.62,-.66)); p,P,k=s.p,s.P,s.k; r=np.random.default_rng(12); IK=(46,26,16)
outside(L,270,((420,.95) if FG else (1010,.95)),11,1.0,'#6fb0cc',.12); L.shape(rect(-5,-5,W+5,H),'#fff0c6',line=0,bev=0,ga=0,al=.07)
A,B_,C_,D=np.array([-2.3,4.3]),np.array([-1.35,5.7]),np.array([1.35,5.7]),np.array([2.3,4.3]); TB2='#e6d0a0' if FG else '#b06d3e'; SILL=.98; TOP=2.78
def facet(a,b): n=np.hypot(*(b-a)); d=(b-a)/n; return (lambda u,v:p(a[0]+d[0]*u,v,a[1]+d[1]*u)),n
F1,n1=facet(A,B_); F2,n2=facet(B_,C_); F3,n3=facet(C_,D); PL='#bcd3d6' if FG else '#f6e4bb'
for F,n,wins,sd,sh in((F1,n1,((n1/2,.66),),1,.84),(F2,n2,((.70,.60),(2.0,.60)),2,.95),(F3,n3,((n3/2,.66),),3,.72)):
    m=len(wins); 
    for i,(c,w) in enumerate(wins): window(L,F,c,w,SILL,1.86,185,sd*20+i,C(TB2)*(sh+.08),lights=2,hs=(1.42,),wall=(n*i/m,n*(i+1)/m,TOP))
    q=[F(0,SILL),F(n,SILL),F(n,0),F(0,0)]; beam(L,q,C(TB2)*sh*.86,90,sd*20+9); beam(L,[F(0,TOP),F(n,TOP),F(n,TOP-.13),F(0,TOP-.13)],C(TB2)*sh,0,sd*20+8)
for q,sh in((A,.9),(B_,1.),(C_,.9),(D,.8)): x,z=q; s.box(L,x-.055,x+.055,0,TOP,z-.05,z+.02,C(TB2)*sh,200+int(z*9+x),90,1.7)
sl=lambda y,ins:[p(*(q)) for q in((A[0]+ins*.86,y,A[1]),(B_[0]+ins*.62,y,B_[1]-ins*.86),(C_[0]-ins*.62,y,C_[1]-ins*.86),(D[0]-ins*.86,y,D[1]))]
top=sl(SILL,0)+sl(SILL,.24)[::-1]; edge=sl(SILL,.24)+sl(SILL-.06,.24)[::-1]; beam(L,top,C(TB2)*1.55,0,210,1.6,2,.3); beam(L,edge,C(TB2)*.95,0,211,1.8); L.shadow(sl(SILL-.06,.22)+sl(SILL-.16,.05)[::-1],0,0,5,.40,(36,18,12))
# ── ceiling of pale boards, the wall round the bay, side walls of cream stone ──
c0=[p(-3.4,2.9,2.2)]+[p(A[0],2.9,A[1]),p(B_[0],2.9,B_[1]),p(C_[0],2.9,C_[1]),p(D[0],2.9,D[1])]+[p(3.4,2.9,2.2)]; c0=[p(A[0],TOP,A[1]),p(B_[0],TOP,B_[1]),p(C_[0],TOP,C_[1]),p(D[0],TOP,D[1]),(W+60,-60),(-60,-60)]; L.shape(c0,'#b98a58',line=1.6,ink=IK,bev=0,ga=.2,g=(0,-1)); cm=L.clipmask(c0)
for x in np.arange(-3,3.1,.24): L.stroke([p(x,2.82,6.2),p(x,2.82,2.6)],1.2,(98,60,34),clip=cm,al=.8)
for a,b in((-2.6,-1.0),(-1.3,-.5),(1.3,.5),(2.6,1.0),(0,0)): beam(L,P([(a-.05,2.80,3.4),(a+.05,2.80,3.4),(b+.05,TOP,5.70),(b-.05,TOP,5.70)]),C(TB2)*.86,90,220+int(a*10))
ST=('#e6d4ac','#decaa0','#ecdcb6','#d8c298','#e4d0a6'); WX=2.95
for sg in(-1,1):
    a,b=(-WX,A[0]) if sg<0 else(D[0],WX); L.shape([p(a,3,4.3),p(b,3,4.3),p(b,0,4.3),p(a,0,4.3)],PL,line=1.6,ink=IK,bev=0,ga=.12,tex=cloth(1.4,230+sg)); stones(L,lambda u,v,sg=sg:p(sg*WX,3.0-v,4.3-u),2.2,3.0,13,ST,240+sg,1.0,(120,92,68)); s.box(L,*sorted((sg*2.3,sg*2.43)),0,3,4.22,4.32,TB2,250+sg,90,1.9)
    L.shadow([p(sg*WX,3,4.3),p(sg*(WX-.12),3,4.3),p(sg*(WX-.12),0,4.3),p(sg*WX,0,4.3)],0,0,7,.40)
# ── floor boards and the afternoon sun ──
q=P([(-WX,0,5.7),(WX,0,5.7),(WX,0,2.0),(-WX,0,2.0)]); fl=[p(A[0],0,A[1]),p(B_[0],0,B_[1]),p(C_[0],0,C_[1]),p(D[0],0,D[1]),p(WX,0,4.3),p(WX,0,1.7),p(-WX,0,1.7),p(-WX,0,4.3)]; L.shape(fl,'#6d4327',line=0,bev=0,ga=0); FL=L.clipmask(fl); bw=.19
for i in range(int(2*WX/bw)+1):
    x=-WX+i*bw; z=5.8-r.uniform(0,.9)
    while z>1.7:
        z1=z-r.uniform(1.1,1.9); zz=max(z1,1.7); wood(L,P([(x+.003,0,z),(x+bw-.003,0,z),(x+bw-.003,0,zz),(x+.003,0,zz)]),C('#cf9860')*r.uniform(.86,1.10),90,1.2,int(r.integers(9999)),1.0,1.6,.4,(0,1),.05,3,FL); z=z1
SH=(48,24,18)
def lit(q,al): L.shape(P([s.floor(a) for a in q]),'#ffdf9e',line=0,bev=0,ga=0,al=al,soft=1.6,clip=FL)
def rug(cx,cz,R):
    n=int(R/.05); D_=lambda rr:P([(cx+rr*math.cos(t),0.01,cz+rr*.62*math.sin(t)) for t in np.linspace(0,2*math.pi,72,endpoint=False)]); L.shadow(D_(R*1.02),0,3,4,.45,SH,clip=FL); L.shape(D_(R),'#e4d2ac',line=1.8,ink=(96,66,44),bev=3,bk=.5,ga=.05); 
    cols=['#ecd08e','#9dbab0','#f6e8c8','#f6e8c8','#e29a76','#f6e8c8','#ecd08e','#9dbab0','#f6e8c8','#f0dca8']
    for i in range(n)[::-1]:
        rr=R*(i+1)/n; c=C(cols[(n-1-i)%len(cols)]); L.shape(D_(rr),c,line=0,bev=0,ga=.04); m=int(14+rr*110)
        for j in range(m): t=2*math.pi*(j+.5*(i%2))/m; x0,y0=p(cx+rr*math.cos(t),.01,cz+rr*.62*math.sin(t)); x1,y1=p(cx+(rr-R/n)*math.cos(t+.05),.01,cz+(rr-R/n)*.62*math.sin(t+.05)); L.stroke([(x0,y0),(x1,y1)],1.0,c*.80,al=.32)
rug(0,3.72,1.18)
for F,n,wins in((F1,n1,((n1/2,.66),)),(F2,n2,((.70,.60),(2.0,.60))),(F3,n3,((n3/2,.66),))):
    a,b=(A,B_) if F is F1 else (B_,C_) if F is F2 else (C_,D); d=(b-a)/n
    for c,w in wins:
        for u0,u1 in((c-w+.05,c-.03),(c+.03,c+w-.05)):
            for v0,v1 in((1.05,1.39),(1.45,1.82),(1.90,2.24)): lit([(a[0]+d[0]*u,v,a[1]+d[1]*u) for u,v in((u0,v0),(u1,v0),(u1,v1),(u0,v1))],.42)
space.setback(L,.50,.05)
# ── the window seat: panelled front, a soft cushion all the way round ──
IN=[(-1.72,4.3),(-1.06,5.17),(1.06,5.17),(1.72,4.3)]; O=Layer(W,H); L.shadow([p(x,0,z) for x,z in IN]+[p(x*.90,0,z-.20) for x,z in IN[::-1]],0,0,8,.50,SH,clip=FL)
for (a,b),sh,sd in zip(zip(IN[:-1],IN[1:]),(1.0,.92,.74),(1,2,3)):
    a,b=np.array(a),np.array(b); n=np.hypot(*(b-a)); d=(b-a)/n; F=lambda u,v:p(a[0]+d[0]*u,v,a[1]+d[1]*u); beam(O,[F(0,.40),F(n,.40),F(n,0),F(0,0)],C(TB2)*sh*.92,90,260+sd); m=3 if sd!=2 else 5
    for i in range(m): u0,u1=n*(i+.10)/m,n*(i+.90)/m; beam(O,[F(u0,.34),F(u1,.34),F(u1,.09),F(u0,.09)],C(TB2)*sh*.78,90,270+sd*9+i,1.3,3,-.5); g=n*.022; beam(O,[F(u0+.05,.30),F(u1-.05,.30),F(u1-.05,.13),F(u0+.05,.13)],C(TB2)*sh*1.02,90,300+sd*9+i,1.2,2.5,.6)
for sg in(-1,1):
    x0,x1=(-2.26,-1.72) if sg<0 else(1.72,2.26); F=lambda u,v:p(x0+u,v,4.3); n=x1-x0; beam(O,[F(0,.40),F(n,.40),F(n,0),F(0,0)],C(TB2)*.98,90,350+sg); beam(O,[F(.09,.33),F(n-.09,.33),F(n-.09,.09),F(.09,.09)],C(TB2)*.80,90,352+sg,1.3,3,-.5); beam(O,[F(.13,.29),F(n-.13,.29),F(n-.13,.13),F(.13,.13)],C(TB2)*1.04,90,354+sg,1.2,2.5,.6); beam(O,[F(-.0,.05),F(n,.05),F(n,0),F(0,0)],C(TB2)*.8,0,356+sg)
OUT=[(-2.26,4.3),(-1.30,5.5),(1.30,5.5),(2.26,4.3)]; CU='#6f9bb0' if FG else '#d9907a'
tp=[p(x,.52,z) for x,z in OUT]+[p(x,.52,z) for x,z in IN[::-1]]; O.shape(tp,C(CU)*1.16,line=1.8,ink=(70,34,26),bev=6,bk=.5,ga=.06,tex=cloth(1.8,5)); O.shape([p(x,.52,z) for x,z in IN]+[p(x,.40,z) for x,z in IN[::-1]],C(CU)*.86,line=1.8,ink=(70,34,26),bev=4,bk=.8,ga=.18,tex=cloth(1.8,6))
for sg in(-1,1):
    e=[p(sg*2.26,.52,4.3),p(sg*1.72,.52,4.3),p(sg*1.72,.40,4.3),p(sg*2.26,.40,4.3)]; O.shape(e,C(CU)*.98,line=1.8,ink=(70,34,26),bev=4,bk=.8,ga=.18,tex=cloth(1.8,7+sg)); [O.stroke([e[a_],e[b_]],2.2,C(CU)*.62) or O.stroke([(e[a_][0],e[a_][1]-1),(e[b_][0],e[b_][1]-1)],1.2,'#fbe0c8') for a_,b_ in((0,1),(3,2))]
for y in(.515,.408): O.stroke([p(x,y,z) for x,z in IN],2.6,C(CU)*.60); O.stroke([p(x,y+.004,z) for x,z in IN],1.4,'#fbe0c8')
for i in(1,2): O.stroke([p(*[OUT[i][0],.52,OUT[i][1]]),p(IN[i][0],.52,IN[i][1]),p(IN[i][0],.40,IN[i][1])],1.7,(60,64,38))
mid=lambda i,f:[(OUT[i][q]*(1-f)+IN[i][q]*f) for q in(0,1)]
for i,n in((0,2),(1,5),(2,2)):
    for m in range(n): f=(m+.5)/n; x,z=[mid(i,.5)[q]*(1-f)+mid(i+1,.5)[q]*f for q in(0,1)]; X,Y=p(x,.52,z); O.shape(ell(X,Y+1,6.5,2.8,0,16),C(CU)*.72,line=0,bev=0,ga=0,soft=1); O.shape(ell(X,Y,3.6,1.9,0,14),C(CU)*.86,line=1.1,ink=(60,64,38),bev=1)
def pillow(x,z,w,col,a,sd,pat=None):
    q=k(z)*w; X,Y=p(x,.50,z); c_,s_=math.cos(a),math.sin(a); T=lambda P_:np.array([(X+(u*c_-v*s_)*q,Y+(u*s_+v*c_)*q-q*.40) for u,v in P_]); out=T(smooth([(-.52,-.44),(-.25,-.38),(0,-.40),(.25,-.38),(.52,-.44),(.45,-.15),(.46,.12),(.53,.44),(.25,.40),(0,.42),(-.25,.40),(-.53,.44),(-.46,.12),(-.45,-.15)],True,5)); O.shadow(out,-3,4,4,.35,(30,24,14),clip=O.alpha().clip(0,1)); O.shape(out,col,line=1.7,ink=C(col)*.36,bev=9,bk=.7,g=(-1,.6),ga=.20,tex=cloth(1.8,sd)); m=O.clipmask(out)
    if pat=='stripe':
        for u in(-.32,-.16,0,.16,.32): O.stroke(T([(u,-.5),(u*.94,0),(u,.5)]),q*.035,C(col)*.70,clip=m,al=.8)
    if pat=='sprig':
        for u,v in((-.26,-.2),(.02,-.24),(.28,-.16),(-.14,.02),(.14,.05),(-.30,.22),(0,.26),(.30,.24)):
            f=T([(u,v)])[0]; [O.shape(ell(f[0]+math.cos(t)*q*.032,f[1]+math.sin(t)*q*.032,q*.026,q*.026,0,8),'#c9705a',line=0,bev=0,ga=0,clip=m) for t in np.arange(0,6.2,1.26)]; O.shape(ell(*f,q*.016,q*.016,0,8),'#f3d88a',line=0,bev=0,ga=0)
pillow(-1.50,5.24,.38,'#efe0c0',-.10,1,'sprig'); pillow(-1.80,4.90,.34,'#e8c06a',.10,2,'stripe'); pillow(1.78,4.90,.34,'#efe0c0',-.10,4,'sprig')
L.over(O)
# ── the plant ladders ──
WD='#cf8468' if FG else '#8fb0ae'
def under(O,x0,x1,y,z,h,al=.45,b=4): O.shadow(P([(x0,y,z),(x1,y,z),(x1,y-h,z),(x0,y-h,z)]),0,0,b,al,(30,14,8),clip=O.alpha().clip(0,1))
HS=(.26,1.04); SL_=[]
for sg in(-1,1):
    x0,x1=(-2.86,-1.86) if sg<0 else(1.86,2.86); a,b=3.92,4.20; O=Layer(W,H); L.shadow(P([s.floor(q_) for q_ in((x0,1.2,a),(x1,1.2,a),(x1,0,a),(x0,0,a))]),0,0,8,.32,SH,clip=FL); L.shadow(P([(x0,0,a),(x1,0,a),(x1,0,b),(x0,0,b)]),0,3,6,.5,SH,clip=FL)
    fr=lambda x:sorted((x,x+.06)); PS_=(x0,x1-.06)
    for x in PS_: s.box(O,*fr(x),0,1.56,b-.05,b,WD,400+sg,90,1.6,front=.72)
    s.box(O,x0+.06,x1-.06,1.46,1.53,b-.045,b-.02,WD,402+sg,0,1.6,front=.82)
    for j_,h in enumerate(HS):
        for x in PS_: s.box(O,x+.008,x+.052,h-.09,h-.03,a+.04,b-.04,WD,470+j_+sg,0,1.4,front=.8)
        d=(b-a+.01)/3
        for i in range(3)[::-1]: s.box(O,x0+.062,x1-.062,h-.03,h,a-.005+i*d+.004,a-.005+(i+1)*d-.004,C(WD)*(1.04,.94,1.)[i],410+j_*9+i+sg,0,1.5,top=1.55)
        s.box(O,x0+.062,x1-.062,h-.085,h-.032,a+.005,a+.02,WD,440+j_+sg,0,1.5,front=.86); under(O,x0+.06,x1-.06,h-.032,a+.004,.03,.45,3)
    for x in PS_: s.box(O,*fr(x),0,1.36,a-.03,a+.03,WD,450+sg,90,1.7)
#    for x in(x0+.03,x1-.03): X,Y=p(x,1.385,a-.03); O.shape(ell(X,Y,7,7),C(WD)*1.05,line=1.6,ink=IK,bev=3,bk=.7)
    L.over(O)
# ── beams with hooks ──
s.box(L,-WX-.7,WX+.7,2.62,2.80,4.20,4.32,C(TB2)*1.02,500,0,1.9)
s.box(L,-3.4,3.4,2.74,2.92,3.48,3.60,C(TB2)*1.04,501,0,2.0); HK=[]
for i in range(4):
    z,h=4.20,2.62; x=430+i*172; y=p(0,h,z)[1]; L.shape(ell(x,y-1,5,3.4),'#3a3230',line=1.3,ink=(24,18,16),bev=1.5); L.stroke(smooth([(x,y+1),(x,y+7),(x+4,y+11),(x+1,y+15),(x-3,y+12)],False,5),2.2,(40,32,30)); HK.append((x,round(y)))
x,y=p(-WX+.10,2.06,3.86); lantern(L,x+18,y-6,.95)
print('hooks',HK); print('sill',[tuple(round(v) for v in p(x,SILL,z)) for x,z in((-1.98,4.62),(-1.52,5.30),(-.98,5.60),(-.33,5.60),(.33,5.60),(.98,5.60),(1.52,5.30),(1.98,4.62))]); print('ladder',[tuple(round(v) for v in p(sg*x,h,4.0)) for sg in(-1,1) for h in HS[::-1] for x in(2.62,2.10)])
import lamps as LP; print('can stands at',LP.stool(L,s,1.24,3.86,.34,.19,'#a7663a',FL))
finish(L,(1050,60),warm=.14,bloom=.26,vig=.14,sat=1.07); im=L.image()[...,:3]; cv2.imwrite('rooms/sun_flat.png' if FG else 'rooms/sun.png',im); g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); print('L %.0f a %.0f b %.0f'%(g[...,0].mean(),g[...,1].mean()-128,g[...,2].mean()-128))
