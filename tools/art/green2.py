"""The greenhouse, early golden morning. Every part has a real place in metres."""
from space import *
L=Layer(W,H); s=Space(); p,P,k=s.p,s.P,s.k; r=np.random.default_rng(4)
ZB,XW,SPR,RY=6.2,2.7,1.72,1.16; HZ=C('#ffdf9e')
Y=np.linspace(0,1,H*S)[:,None,None]; t=(Y/.42).clip(0,1); sky=C('#6fa8b4')*(1-t)**1.2+C('#ffe3a2')*(1-(1-t)**1.2); L.put(sky.repeat(W*S,1).astype(np.float32),np.ones((H*S,W*S),np.float32),0,0)
for x,y,sx,sy,c,a in((260,64,150,17,'#f7e2b6',.55),(420,96,190,12,'#f9e8c4',.5),(900,60,210,18,'#fbeccb',.6),(1120,106,170,12,'#f9e4b8',.55),(640,130,240,10,'#fbeccb',.45),(90,130,150,12,'#f3dcae',.5),(1300,50,120,16,'#fdf0d2',.6)):
    for _ in range(7): L.shape(ell(x+r.normal(0,sx*.5),y+r.normal(0,sy*.45),sx*r.uniform(.3,.6),sy*r.uniform(.4,.75),0,24),c,line=0,bev=0,ga=0,al=a*.6,soft=4)
# far hills, the town on the slope, trees between the houses
def ridge(y0,amp,c,sd): q=np.random.default_rng(sd); xs=np.linspace(-20,W+20,18); L.shape(list(smooth([(x,y0+q.normal(0,amp)) for x in xs],False,6))+[(W+20,H),(-20,H)],c,line=0,bev=0,ga=.1,soft=1)
ridge(196,8,mix('#6f8f86',HZ,.52),1); ridge(214,7,mix('#66805c',HZ,.42),2)
def house(x,y,w,h,wall,roof,t,sd):
    q=np.random.default_rng(sd); K=mix('#4a2f1f',HZ,t); wl,rf=mix(wall,HZ,t),mix(roof,HZ,t); d=w*.42*(1 if x<688 else -1); a=y-h-w*.60; lo,hi=x-w/2,x+w/2; f=hi if d>0 else lo                 # gable and one long side, turned to the middle
    L.shape([(f,y),(f+d,y-3),(f+d,y-h-2),(f,y-h)],wl*.80,line=1.1,ink=K,bev=0,ga=.15); L.shape([(f+(3 if d>0 else -3),y-h+4),(f+d,y-h+1),(x+d,a+1),(x,a)],rf*.92,line=1.1,ink=K,bev=0,ga=.18,tex=cloth(1.4,sd))
    for i in(1,2,3): L.stroke([(f+(x-f)*i/4,y-h+(a-y+h)*i/4),(f+d+(x-f)*i/4,y-h+(a-y+h)*i/4)],.8,rf*.7,al=.6)
    L.shape([(lo,y),(lo,y-h),(x,a),(hi,y-h),(hi,y)],wl,line=1.1,ink=K,bev=0,ga=.16,tex=cloth(1.,sd+1))
    for z in(-1,1): L.stroke([(x+z*(w/2+5),y-h+6),(x,a-3)],4.2,K); L.stroke([(x+z*(w/2+4),y-h+5),(x,a-3)],2.2,rf*.85)
    for u in(-.46,-.16,.16,.46): L.stroke([(x+u*w,y-h),(x+u*w,y)],1.7,K,al=.85)
    for v in(0,.5): L.stroke([(lo,y-h+h*v),(hi,y-h+h*v)],2.,K,al=.85)
    L.stroke([(lo+w*.04,y-h*.5),(x-w*.16,y-h)],1.4,K,al=.7); L.stroke([(hi-w*.04,y-h*.5),(x+w*.16,y-h)],1.4,K,al=.7)
    for u,v in((-.31,.75),(.31,.75),(0,.75),(-.31,.27),(.31,.27),(0,1.28)): L.shape(rect(x+u*w-w*.075,y-h*v-w*.10,x+u*w+w*.075,y-h*v+w*.10),mix('#ffcf73' if q.random()<.6 else '#6d8c8c',HZ,t*.5),line=1.1,ink=K,bev=0,ga=.2)
for a in((262,262,52,40,'#e8cfa4','#8a4632',.42,1),(338,252,44,66,'#dfc096','#a4533a',.36,2),(420,268,72,44,'#ecd8b0','#b0603c',.30,3),(502,256,46,58,'#e2c79c','#8a4632',.38,4),(574,268,52,40,'#efdcb8','#a4533a',.40,9),(838,266,66,46,'#e8cfa4','#a4533a',.32,5),(912,250,44,70,'#dfc096','#8a4632',.38,6),(986,268,58,42,'#ecd8b0','#b0603c',.30,7),(1068,258,48,60,'#e2c79c','#8a4632',.36,8),(1140,266,50,42,'#efdcb8','#a4533a',.42,10)): house(*a)
tw=mix('#e2c79c',HZ,.55); K=mix('#4a2f1f',HZ,.5); L.shape(rect(736,150,762,268),tw,line=1.1,ink=K,bev=0,ga=.15); L.shape([(730,152),(749,108),(768,152)],mix('#4f6b64',HZ,.45),line=1.1,ink=K,bev=0,ga=.2); L.shape(ell(749,172,8,8,0,20),mix('#fff3d2',HZ,.2),line=1.1,ink=K,bev=0,ga=0)
GR=('#2f4a28','#547a34','#a3b84c')
for i,(x,y,rx,ry,h) in enumerate([(346,262,34,34,.20),(462,272,28,20,.16),(540,266,26,28,.22),(626,264,32,30,.24),(700,270,30,20,.26),(792,268,28,24,.22),(874,272,26,18,.16),(950,266,24,26,.20),(1030,270,26,22,.18),(1120,262,34,34,.20),(238,262,36,34,.20),(110,236,130,100,.06),(1270,232,136,108,.06)]): leaves(L,x,y,rx,ry,GR,260,6 if rx<100 else 10,i,haze=(HZ,h))
# the garden: lawn, a gravel path to the gate, deep flower beds
gy=lambda z:p(0,-.05,z)[1]
L.shape([(-10,gy(26)),(W+10,gy(26)),(W+10,H),(-10,H)],mix('#7d8f48',HZ,.26),line=0,bev=0,ga=.10,tex=cloth(1.6,3)); L.shape([p(x,-.05,z) for x,z in((-.55,6.2),(.55,6.2),(.55,24),(-.55,24))],mix('#c9a878',HZ,.22),line=0,bev=0,ga=.12,tex=cloth(1.8,5))
for z,h in((15,.22),(10.5,.12),(8.2,.04)):
    for sg in(-1,1):
        for i in range(int(3.6/(4/z))+1):
            x=sg*(1.05+i*.62*(8/z)**.2); X,Y0=p(x,.18,z); q=k(z); leaves(L,X,Y0,.44*q,.34*q,GR,150,.055*q,int(z*10+i*3+sg),haze=(HZ,h),flowers=('#d9707a','#f3e2c0','#d9963c','#8f78b4'),nf=12)
# ── the glass: a faint warm film and long soft reflections ──
L.shape(rect(-5,-5,W+5,H+5),'#f6e6bc',line=0,bev=0,ga=0,al=.03)
for x,w,a in((330,46,.13),(396,14,.10),(842,52,.14),(912,14,.10),(1090,34,.12),(60,50,.10)): L.shape([(x+150,-10),(x+150+w,-10),(x-60+w,560),(x-60,560)],'#fff6dc',line=0,bev=0,ga=0,al=a,soft=3)
# ── iron: bottle green ──
IR=C('#47603f'); DK=(30,30,20)
def bar(q,w,c=IR,ln=1.3):
    q=np.array(q,float); L.stroke(q,w+2*ln,DK); L.stroke(q,w,C(c)*.72); L.stroke(q+[w*.16,-w*.10],w*.62,c); L.stroke(q+[w*.30,-w*.20],max(.8,w*.16),mix(c,'#ffe9ae',.55),al=.85)
def arcm(rx,ry,cy,a0,a1,n=56): return [(rx*math.cos(math.radians(a)),cy+ry*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
at=lambda q,z:[p(x,y,z) for x,y in q]
KW,TY,DR=.62,2.02,.52; m=k(ZB)
def ray(a):
    c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); T=np.linspace(DR,4,700); ins=(c*T/XW)**2+((TY+q*T-SPR)/RY)**2<1; e=T[ins].max(); return (c*DR,TY+q*DR),(c*e,TY+q*e)
A=list(range(0,181,20)); mid=[]
for a in np.linspace(2,178,40): u,v=ray(a); mid.append((u[0]*.45+v[0]*.55,u[1]*.45+v[1]*.55))
bar(at(mid,ZB),.020*m)
for a in A[1:-1]: bar(at(ray(a),ZB),.026*m)
for x in(-2.16,-1.62,-1.08,1.08,1.62,2.16): bar(at([(x,TY),(x,KW)],ZB),.026*m)
for sg in(-1,1): bar(at([(sg*.56,1.32),(sg*XW,1.32)],ZB),.020*m)
bar(at([(-XW*.965,TY),(XW*.965,TY)],ZB),.045*m)
bar(at(arcm(DR,DR,TY,0,180),ZB),.045*m)
for a in A[1:-1]: c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); bar(at([(c*.16,TY+q*.16),(c*DR,TY+q*DR)],ZB),.018*m)
L.shape(at(arcm(.16,.16,TY,0,180,20),ZB),IR,line=1.6,ink=DK,bev=2,bk=.5)
# doors: old green-painted wood like the shop's own door
GD='#4c6340'
for x0,x1 in((-.50,-.006),(.006,.50)):
    F=lambda u,v,x0=x0,x1=x1:p(x0+(x1-x0)*u,v,ZB)
    for q,sd in(([(0,0),(.16,0),(.16,TY-.02),(0,TY-.02)],1),([(.84,0),(1,0),(1,TY-.02),(.84,TY-.02)],2)): wood(L,[F(*a) for a in q],GD,90,.8,sd,1.5,2,.5)
    for v0,v1,sd in((0,.14,3),(.60,.72,4),(TY-.12,TY-.02,5)): wood(L,[F(.16,v0),F(.84,v0),F(.84,v1),F(.16,v1)],GD,0,.8,sd,1.5,2,.5)
    wood(L,[F(.16,.14),F(.84,.14),F(.84,.60),F(.16,.60)],C(GD)*.80,90,.8,6,1.5,3,-.5); wood(L,[F(.28,.21),F(.72,.21),F(.72,.53),F(.28,.53)],C(GD)*.98,90,.8,7,1.2,2.5,.6)
    bar([F(.5,.72),F(.5,TY-.12)],.018*m,GD); bar([F(.16,1.17),F(.84,1.17)],.018*m,GD); bar([F(.16,1.56),F(.84,1.56)],.018*m,GD)
for sg in(-1,1): X,Y0=p(sg*.045,.98,ZB); L.shape(rnd(rect(X-3,Y0-10,X+3,Y0+10),2),'#b98a3e',line=1.4,ink=DK,bev=1.5); L.shape(ell(X,Y0-1,4.4,4.4,0,16),'#e0b257',line=1.3,ink=DK,bev=1.5)
for sg in(-1,1): bar(at([(sg*.545,0),(sg*.545,TY)],ZB),.062*m)
# roof bars and the side walls run to the vanishing point because they are parallel to our line of sight
for a in A[1:-1]: q=arcm(XW,RY,SPR,a,a+1,2)[0]; bar([p(*q,ZB),p(*q,2.6)],5)
ST=('#8d7f6c','#a08f76','#776a5b','#9a8362','#85786a')
for sg in(-1,1):
    bar([p(sg*XW,SPR,ZB),p(sg*XW,SPR,3)],7); bar([p(sg*XW,1.2,ZB),p(sg*XW,1.2,3)],4)
    for z in(5.78,4.92,4.5): bar([p(sg*XW,SPR,z),p(sg*XW,KW,z)],.030*k(z))
    stones(L,lambda u,v,sg=sg:p(sg*XW,KW-v,ZB-u),3.0,KW,4,ST,20+sg,1.6); wood(L,P([(sg*XW,KW,ZB),(sg*XW,KW,3.2),(sg*(XW-.13),KW,3.2),(sg*(XW-.13),KW,ZB)]),'#a87a4c',0,1,3,1.6,2,.4); wood(L,P([(sg*(XW-.13),KW,ZB),(sg*(XW-.13),KW,3.2),(sg*(XW-.13),KW-.07,3.2),(sg*(XW-.13),KW-.07,ZB)]),'#7a4d2c',0,1,4,1.6,2,.4)
    a,b=(-XW,-.57) if sg<0 else(.57,XW); stones(L,lambda u,v,a=a:p(a+u,KW-v,ZB),b-a,KW,4,ST,30+sg,1.6); s.box(L,a,b,KW-.07,KW,ZB-.14,ZB,'#94643a',40+sg)
    L.shadow(P([(a,KW-.07,ZB),(b,KW-.07,ZB),(b,KW-.17,ZB),(a,KW-.17,ZB)]),0,0,4,.45)
# ── floor: worn clay tiles, all the same size in the room ──
T=.36; L.shape(P([(-XW,0,ZB),(XW,0,ZB),(XW,0,2.4),(-XW,0,2.4)]),'#5b3c2a',line=0,bev=0,ga=0); FL=L.clipmask(P([(-XW,0,ZB),(XW,0,ZB),(XW,0,2.4),(-XW,0,2.4)]))
for j in range(11):
    for i in range(-8,8):
        z0,z1=ZB-j*T,ZB-(j+1)*T; x0,x1=i*T,(i+1)*T; g=.010
        if z1<2.5: continue
        c=mix(('#a8683f','#9a5c38','#b27448','#8f5638','#a9714c')[int(r.integers(5))],'#8a7a58',r.uniform(0,.16)); L.shape(rnd(P([(x0+g,0,z0-g),(x1-g,0,z0-g),(x1-g,0,z1+g),(x0+g,0,z1+g)]),4),C(c)*r.uniform(.92,1.06),line=1.1,ink=(62,36,24),bev=2.4,bk=.45,ga=.06,tex=cloth(1.7,int(r.integers(9999))),clip=FL)
# the sun through the panes: each pane is thrown on the floor along the sun's own direction
def lit(q,al): L.shape(P([s.floor(a) for a in q]),'#ffd890',line=0,bev=0,ga=0,al=al*1.45,soft=1.3,clip=FL)
xs=[.60,1.08,1.62,2.16,2.66]
for a,b in[(a,b) for a,b in zip(xs[:-1],xs[1:])]+[(-b,-a) for a,b in zip(xs[:-1],xs[1:])]+[(-.42,-.05),(.05,.42)]:
    for v0,v1 in((.68,1.28),(1.36,1.98),(2.08,2.5)): lit([(a+.03,v0,ZB),(b-.03,v0,ZB),(b-.03,v1,ZB),(a+.03,v1,ZB)],.34)
for z0,z1 in((6.16,5.82),(5.74,5.4),(5.3,4.96),(4.88,4.54),(4.46,4.1),(4.0,3.6)):
    for v0,v1 in((.68,1.16),(1.26,1.68)): lit([(XW,v0,z0),(XW,v0,z1),(XW,v1,z1),(XW,v1,z0)],.30)
for sg in(-1,1): a,b=(-XW,-.57) if sg<0 else(.57,XW); L.shadow(P([(a,0,ZB),(b,0,ZB),(b,0,ZB-.30),(a,0,ZB-.30)]),0,0,6,.40,clip=FL); L.shadow(P([(sg*XW,0,ZB),(sg*XW,0,2.6),(sg*(XW-.22),0,2.6),(sg*(XW-.22),0,ZB)]),0,0,7,.45,clip=FL)
# ── the great ribs, with their own thickness ──
def rib(z,w=.085,d=.13):
    o=[(XW,0)]+[(XW,y) for y in(.8,SPR)]+arcm(XW,RY,SPR,3,177)+[(-XW,y) for y in(SPR,.8)]+[(-XW,0)]; n=[(x*(1-w/XW),y if y<=SPR else SPR+(y-SPR)*(1-w/RY)) for x,y in o]
    L.shape(at(n,z)+at(n,z+d)[::-1],IR*.50,line=1.6,ink=DK,bev=0,ga=0); L.shape(at(o,z)+at(n,z)[::-1],IR,line=1.9,ink=DK,bev=3,bk=.6,ga=0,tex=cloth(1.,3)); L.stroke(at(n,z),1.1,mix(IR,'#ffe2a0',.55),al=.8)
    for a in A[1:-1]: q=arcm(XW-w/2,RY-w/2,SPR,a,a+1,2)[0]; L.shape(ell(*p(*q,z),.026*k(z),.026*k(z),0,16),IR*1.1,line=1.3,ink=DK,bev=1.5)
    for sg in(-1,1): x0,x1=sorted((sg*(XW+.03),sg*(XW-w-.05))); L.shape(P([(x0,SPR-.05,z),(x1,SPR-.05,z),(x1,SPR+.05,z),(x0,SPR+.05,z)]),IR*1.08,line=1.6,ink=DK,bev=2)
rib(ZB-.02,.07,.02); rib(5.0)
# ── the plant stands ──
WD='#9c6236'
def thrown(L,x0,x1,y,z0,z1,al=.5): L.shadow(P([s.floor(q) for q in((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1))]),0,0,5,al,(38,18,12),clip=FL)
def planks(O,x0,x1,y,z0,z1,n,th,sd):
    d=(z1-z0)/n
    for i in range(n)[::-1]: s.box(O,x0,x1,y-th,y,z0+i*d+.004,z0+(i+1)*d-.004,C(WD)*(.94,1.05,.98)[i%3],sd+i*11,0,1.7,top=1.42)
def under(O,x0,x1,y,z,h,al=.45): O.shadow(P([(x0,y,z),(x1,y,z),(x1,y-h,z),(x0,y-h,z)]),0,0,4,al,(30,14,8),clip=O.alpha().clip(0,1))
def crate(O,x,y,z,w,sd):
    for i in range(3): s.box(O,x-w/2,x+w/2,y+.02+i*.075,y+.08+i*.075,z,z+.02,'#8a5a34',sd+i,0,1.4)
def stand(sg):
    x0,x1=(-2.50,-.80) if sg<0 else(.80,2.50); O=Layer(W,H); sd=100+sg*30; pw=.075
    thrown(L,x0,x1,1.16,5.1,5.46,.34); thrown(L,x0,x1,.46,4.7,5.06,.46); L.shadow(P([(x0,0,4.68),(x1,0,4.68),(x1,0,5.45),(x0,0,5.45)]),0,3,7,.42,(38,18,12),clip=FL)
    for x in(x0+.05,x1-.05-pw): s.box(O,x,x+pw,0,1.16,5.38,5.44,WD,sd+1,90,1.6,front=.62)
    s.box(O,x0+.06,x1-.06,.80,.87,5.40,5.43,WD,sd+2,0,1.6,front=.66)
    planks(O,x0+.02,x1-.02,.15,4.78,5.40,3,.035,sd+3)                                                                  # slatted shelf near the floor
    for i in range(4):                                                                                                  # clay pots and a crate wait on it
        x=(x0+.26+i*.20) if sg<0 else(x1-.26-i*.20); s.pot(O,x,.15,5.08,.17,.092,('#a85c38','#b86a42','#9c5232','#ad6440')[i],sd+i)
        if i<3: s.pot(O,x+(.10 if sg<0 else -.10),.15,4.93,.16,.088,('#b86a42','#a85c38','#b06238')[i],sd+9+i)
    cxr=(x1-.40) if sg<0 else(x0+.40); q=k(4.9); X,Y0=p(cxr,.15,4.86); basket(O,X,Y0-.235*q,.19*q,.045*q,.155*q,.235*q,'#96602f',5,12,sd)
    if sg<0:
        for u,v,c in((-.11,.02,'#b0743c'),(.01,.05,'#9c5a34'),(.11,.02,'#bf8a4c'),(-.05,-.005,'#a4663a'),(.06,-.01,'#b0743c')): O.shape(smooth([(X+u*q,Y0-.235*q-v*q-13),(X+u*q+3,Y0-.235*q-v*q-6),(X+u*q+9,Y0-.235*q-v*q+1),(X+u*q+5,Y0-.235*q-v*q+7),(X+u*q-5,Y0-.235*q-v*q+7),(X+u*q-9,Y0-.235*q-v*q+1),(X+u*q-3,Y0-.235*q-v*q-6)],True,5),c,line=1.4,bev=2.5,bk=.8,g=(-1,.3),ga=.25)
    else: leaves(O,X,Y0-.262*q,.165*q,.075*q,('#4a4a2a','#7a7440','#b0a45c'),150,6,sd,line=.8)                         # moss for lining baskets
    for x in(x0+.05,x1-.05-pw): s.box(O,x,x+pw,0,1.16,5.10,5.16,WD,sd+5,90,1.7,front=.86)
    planks(O,x0,x1,1.20,5.08,5.46,3,.04,sd+6); s.box(O,x0+.02,x1-.02,1.07,1.16,5.10,5.12,WD,sd+7,0,1.7,front=.90); under(O,x0+.03,x1-.03,1.16,5.10,.035); under(O,x0+.05,x1-.05,1.07,5.10,.10,.35)
    for x,g in((x0+.125,1),(x1-.125,-1)): O.shape(smooth(at([(x,1.07),(x+g*.17,1.07),(x+g*.09,1.02),(x+g*.03,.95),(x,.84)],5.10),True,5),C(WD)*.80,line=1.6,bev=2.5,bk=.5,tex=grain(0,1,sd))
    planks(O,x0-.02,x1+.02,.50,4.68,5.06,3,.04,sd+8); s.box(O,x0,x1,.37,.46,4.70,4.72,WD,sd+9,0,1.8,front=.96); under(O,x0+.02,x1-.02,.46,4.70,.035); under(O,x0+.05,x1-.05,.37,4.70,.10,.5)
    for x in(x0+.02,x1-.02-pw): s.box(O,x,x+pw,0,.46,4.69,4.75,WD,sd+10,90,1.8)
    O.shadow(P([(x0,.50,5.06),(x1,.50,5.06),(x1,.50,4.96),(x0,.50,4.96)]),0,0,4,.40,(30,14,8),clip=O.alpha().clip(0,1)); L.over(O)
for sg in(-1,1): stand(sg)
# ── round table by the doors ──
tz=4.95; O=Layer(W,H); L.shadow(P([s.floor((a,.5,b)) for a,b in[(.40*math.cos(t),tz+.40*math.sin(t)) for t in np.linspace(0,6.28,30)]]),0,0,6,.46,(38,18,12),clip=FL)
for a in(2.6,.55,4.2,5.3): q=[(0,.12,tz),(.14*math.cos(a),.13,tz+.14*math.sin(a)),(.27*math.cos(a),.05,tz+.27*math.sin(a)),(.31*math.cos(a),.0,tz+.31*math.sin(a))]; O.tube(smooth(P(q),False,6),9,'#7c4c2a',1.5)
prof=[(.045,.46),(.07,.42),(.04,.36),(.062,.28),(.07,.22),(.04,.16),(.075,.11),(.05,.07)]; O.shape(smooth([p(-a,b,tz) for a,b in prof]+[p(a,b,tz) for a,b in prof[::-1]],True,5),'#8f5a32',line=1.7,bev=4,bk=.8,g=(-1,0),ga=.3,tex=grain(90,1,3))
top,bot=s.disc(0,.52,tz,.42),s.disc(0,.47,tz,.42); O.shape(cv2.convexHull(np.array(top+bot,np.float32))[:,0],'#7a4a28',line=1.9,bev=3,bk=.6,g=(-1,0),ga=.25,tex=grain(0,1,4)); O.shape(top,'#bd8450',line=1.6,bev=2.5,bk=.4,ga=.06,g=(-1,.2),tex=grain(0,1.4,5))
tm=O.clipmask(top)
for z in(4.68,4.80,4.92,5.04,5.16): O.stroke([p(-.5,.52,z),p(.5,.52,z)],1.1,(92,54,30),clip=tm,al=.75)
L.over(O)
# ── growing things that belong to the house: a climber on the near arch, a fern in the corner ──
for a0,a1,sd in((112,172,5),(8,70,8)): vine(L,at(arcm(XW-.04,RY-.04,SPR,a0,a1,9),4.98),.17,19,19,sd,.06)
F=Layer(W,H); s.pot(F,2.42,0,3.98,.36,.20,'#9c5232',77); X,Y0=p(2.42,.38,3.98); leaves(F,X,Y0-46,84,74,('#22371f','#46652f','#8b9c48'),620,17,71,line=1.0,flowers=('#f3e6cc','#f0d9b0'),nf=16); L.shadow(ell(X-24,p(0,0,3.98)[1]+6,86,20),0,0,8,.5,(38,18,12),clip=FL); L.over(F)
finish(L,warm=.30,bloom=.34,vig=.26); im=L.image()[...,:3]; cv2.imwrite('rooms/green2.png',im); g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); print('L %.0f a %.0f b %.0f'%(g[...,0].mean(),g[...,1].mean()-128,g[...,2].mean()-128))
