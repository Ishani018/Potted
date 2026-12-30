from paint import *; import json,sys
W,H=1672,941; P='/Users/ishani/Desktop/Projects/potted/assets/'; L=Layer(W,H); VX,VY=836,430
WD='#a8653a'; WL='#bd7a48'; BK='#6e3c28'; WALL='#f4dfb6'
# ── 1. room shell ──
L.shape(rect(-20,-20,W+20,H+20),WALL,line=0,bev=0,ga=.05,tex=lambda X,Y:noise(*X.shape,120*S,90*S,3)*.03)
lw=lambda x,y:(x,VY+(y-VY)*(VX-x)/(VX-206)); rw=lambda x,y:(x,VY+(y-VY)*(x-VX)/(1466-VX))
# ceiling boards run towards us, then the three beams
L.shape([(206,62),(1466,62),(1466+206*1.6,-40),(-120,-40)],'#c8905c',line=0,bev=0,ga=-.25)
for i in range(-4,34): x=206+i*42; k=(x-VX)*.24; L.stroke([(x,62),(x+k,-30)],1.6,'#8a5632',al=.8)
# outside, seen through both side windows
def outside(clip,x0,x1,sd):
    L.shape(rect(x0-10,-10,x1+10,800),'#bfe6f4',line=0,bev=0,ga=-.10,hi=.75,g=(0,1),clip=clip); r=np.random.default_rng(sd)
    for cx,cy,s in((x0+.35*(x1-x0),120,1),(x0+.8*(x1-x0),215,.8),(x0+.1*(x1-x0),255,.7)):
        for j in range(9): L.shape(ell(cx+(j-4)*15*s,cy-abs(4-j)*-4*s+r.uniform(-5,5),24*s,(17-abs(4-j)*2)*s,0,24),'#fffaf0',line=0,bev=7,bk=.25,ga=.1,clip=clip)
    for j in range(5): blob(L,x0+(j+.3)*(x1-x0)/4.4,415+(j%2)*12,40,30,'#a8cfa0',sd+j,16,clip)
    for j,(u,w,h,c) in enumerate(((.12,60,74,'#d98866'),(.52,52,92,'#c9785e'),(.9,64,70,'#dd946c'))):
        x=x0+u*(x1-x0); y=470; L.shape(rect(x-w/2,y-h*.55,x+w/2,y+60),'#f3e3c6',line=1.2,bev=0,ga=.12,g=(1,.2),ink=(150,110,90),clip=clip); L.shape([(x-w/2-6,y-h*.5),(x-w*.12,y-h),(x+w*.12,y-h),(x+w/2+6,y-h*.5)],c,line=1.3,bev=3,ga=.15,ink=(130,72,58),clip=clip)
        for z in(-.24,.2): L.shape(rect(x+z*w-5,y-h*.36,x+z*w+5,y-h*.36+15),'#8db7c4',line=1.1,bev=0,ga=-.3,ink=(130,90,70),clip=clip)
    for j in range(5): blob(L,x0+(j+.1)*(x1-x0)/4,515+(j%2)*14,48,42,'#6fae5c',sd+20+j,24,clip)
    for j in range(5): blob(L,x0+(j+.4)*(x1-x0)/4,600+(j%2)*10,50,46,'#4f9647',sd+40+j,28,clip)
    for j in range(26): x,y=r.uniform(x0,x1),r.uniform(520,640); c=('#fff6ea','#f6b2a6','#ffd36e')[j%3]; [L.shape(ell(x+math.cos(a)*3.4,y+math.sin(a)*3.2,3.1,2.7,0,10),c,line=0,bev=0,ga=.1,clip=clip) for a in(0,1.57,3.14,4.71)]; L.shape(ell(x,y,1.8,1.7,0,8),'#e8a030',line=0,bev=0,clip=clip)
def window(f,xa,xb,sd):
    """a tall window in a side wall. f maps far-wall heights into the wall"""
    s=1 if xa<VX else -1; top,bot=120,592; G=[f(xa,top),f(xb,top),f(xb,bot),f(xa,bot)]; clip=L.clipmask(G); outside(clip,min(xa,xb),max(xa,xb),sd)
    # glass: pale at the top, a soft slanted shine
    for k in(.18,.62): x=xa+(xb-xa)*k; L.shape([(x,0),(x+26,0),(x-44,800),(x-78,800)],'#ffffff',line=0,bev=0,ga=0,clip=clip,al=.13)
    ang=lambda p,q:math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))
    def bar(p,q,w,vert,sd): 
        n=np.array([1,0]) if vert else np.array([0,1]); P_=[np.array(p)-n*w/2,np.array(q)-n*w/2,np.array(q)+n*w/2,np.array(p)+n*w/2]; wood(L,P_,WD,ang(p,q),seed=sd,g=(1,0) if vert else (0,1),ga=.2,lines=2,bev=3); rimlight(L,[P_[0]+n*2.2,P_[1]+n*2.2],1.5,.6)
    for k in(1,2): x=xa+(xb-xa)*k/3; bar(f(x,top),f(x,bot),11,True,sd+k)
    for y in(238,356,474): bar(f(xa,y),f(xb,y),11,False,sd+y)
    for x in(xa,xb): bar(f(x,top-16),f(x,bot+10),24,True,sd+int(x))
    bar(f(xa,top-8),f(xb,top-8),22,False,sd+7)
    # sill, then the stone below
    A,B=f(xa,612),f(xb,612); 
    for r_ in range(3):
        y0,y1=612+r_*30,640+r_*30
        for c in range(-1,5): 
            u0=xa+(xb-xa)*(c+(r_%2)*.5)/4; u1=u0+(xb-xa)/4; L.shape(rnd([f(u0,y0),f(u1,y0),f(u1,y1),f(u0,y1)],5),mix('#cbb291','#b79a7a',((c*7+r_*5)%5)/5),line=1.8,bev=4,bk=.6,tex=cloth(.5,c+r_*9),clip=L.clipmask([f(xa-s*20,600),f(xb,600),f(xb,720),f(xa-s*20,720)]))
    n=s*16; wood(L,[A,B,(B[0]+n,B[1]+4),(B[0]+n,B[1]+18),(A[0]+n,A[1]+20),(A[0],A[1]+16)],WL,ang(A,B),seed=sd+9,bev=4); rimlight(L,[(A[0],A[1]+2),(B[0],B[1]+2)],2.2,.7)
window(lw,-30,172,10); window(rw,1702,1500,60)
# ── 2. posts, beams ──
for x,sd in((190,3),(1452,4)): wood(L,rect(x-18,60,x+18,712),WD,90,seed=sd,g=(1,0),ga=.24,bev=6); rimlight(L,[(x-14,60),(x-14,705)],2,.55)
for i,x in enumerate((420,836,1252)):
    k=.26*(x-VX); wood(L,[(x-20,64),(x+20,64),(x+26+k,-30),(x-26+k,-30)],WD,90-math.degrees(math.atan2(k,94)),seed=20+i,g=(1,0),ga=.22,bev=5)
L.shadow(rect(200,60,1470,112),0,8,9,.40); wood(L,rect(196,52,1476,98),WD,0,1.1,seed=8,lines=26,bev=7,ga=.18); rimlight(L,[(200,56),(1472,56)],2.4,.6)
# ── 3. floor: warm flagstones ──
fl=[lw(-60,692),lw(206,692),rw(1466,692),rw(1760,692),(1760,800),(-60,800)]; L.shape(fl,'#bb9a78',line=0,bev=0); cf=L.clipmask(fl)
rows=[692,706,726,752,790]; r=np.random.default_rng(5)
for j in range(4):
    y0,y1=rows[j],rows[j+1]; pr=lambda u,y:(VX+u*(y-VY)/(692-VY),y); u=-900+j*47
    while u<900: w=r.uniform(105,150); L.shape(rnd([pr(u+2,y0+1.4),pr(u+w-2,y0+1.4),pr(u+w-2,y1-1.4),pr(u+2,y1-1.4)],5),mix(('#e6cda6','#dbbf98','#efdab4')[int(r.integers(3))]  ,'#cfa983',r.uniform(0,.5)),line=1.2,ink='#94704f',bev=3,bk=.5,tex=cloth(.7,int(r.integers(999))),clip=cf); u+=w
wood(L,rect(206,668,1466,692),WD,0,seed=77,lines=14,bev=4); rimlight(L,[(206,671),(1466,671)],1.6,.5)
import space
space.setback(L,.50,.05)
# ── 4. shelf cases ──
def case(x0,x1,y0,y1,shelves,sd,rows):
    I=(x0+30,y0+44,x1-30,y1-46); L.shadow(rect(x0-4,y0+10,x1+16,y1+2),6,8,13,.46)
    # back boards
    n=round((I[2]-I[0])/58)
    for i in range(n): a=I[0]+(I[2]-I[0])*i/n; b=I[0]+(I[2]-I[0])*(i+1)/n; wood(L,rect(a,I[1]-6,b,I[3]+8),mix('#7da0a0','#8db0ab',((i*5+sd)%4)/4),90,1.1,seed=sd*50+i,line=1.5,bev=2.5,bk=.6,ga=.05,lines=6)
    clip=L.clipmask(rect(*I)); ys=[I[1]]+shelves
    for k,y in enumerate(ys):
        ny=(shelves+[I[3]])[k]; Y0,Y1,X0,X1=[int(v*S) for v in(y-4,ny+2,I[0],I[2])]; g=L.a[Y0:Y1,X0:X1,:3]; v,u=np.mgrid[0:Y1-Y0,0:X1-X0].astype(np.float32); t=v/(Y1-Y0); uu=u/(X1-X0); px=u/S; pr=(X1-X0)/S-px
        dark=.62*np.exp(-(t/.34)**1.6)+.42*np.exp(-(px/22)**1.4)+.26*np.exp(-(pr/16)**1.4); dark=np.clip(dark,0,.78); lit=np.clip(t-.25,0,1)*np.exp(-((uu-.55)/.42)**2)*.42
        g+=(np.array([228,140,80],np.float32)-g)*lit[...,None]*.8; g*=1-dark[...,None]*np.array([.80,.92,.90],np.float32)
    for k,y in enumerate(shelves):
        # board: top face catches the light, rounded front edge, bracket ends
        wood(L,[(I[0],y-9),(I[2],y-9),(I[2]+4,y+3),(I[0]-4,y+3)],'#d6955c',0,seed=sd*9+k,line=0,bev=0,lines=6); L.shape(rect(I[0],y-10,I[2],y-5),(60,26,20),line=0,bev=0,ga=0,al=.45,soft=2.5,clip=clip)
        wood(L,rnd(rect(I[0]-5,y+2,I[2]+5,y+17),3),WL,0,seed=sd*9+k+4,bev=3.4,bk=.75,lines=10); rimlight(L,[(I[0]-2,y+4.5),(I[2]+2,y+4.5)],2,.75)
    # frame: sides, plinth with panels, crown
    for a,b,q in((x0,x0+32,0),(x1-32,x1,1)): wood(L,rect(a,y0+30,b,y1),WD,90,seed=sd+q,g=(1,0),ga=.2,bev=5,lines=9); L.shape(rnd(rect(a+9,y0+62,b-9,y1-62),4),mix(WD,BK,.32),line=1.5,bev=3,bk=-.6,tex=grain(90,1,sd+q+5)); rimlight(L,[(a+4,y0+48),(a+4,y1-10)],1.8,.6)
    wood(L,rect(x0+28,y1-44,x1-28,y1),WD,0,seed=sd+31,bev=5,lines=8); n=4
    for i in range(n): a=x0+44+(x1-x0-88)*i/n; b=x0+44+(x1-x0-88)*(i+1)/n; L.shape(rnd(rect(a+7,y1-35,b-7,y1-10),4),mix(WD,BK,.35),line=1.6,bev=3,bk=-.7,tex=grain(0,1,sd+i))
    for a in(x0-6,x1-32): wood(L,rnd(rect(a,y1-18,a+38,y1+4),3),WD,0,seed=sd+a%7.,bev=4,lines=1) if 0 else wood(L,rnd(rect(a,y1-18,a+38,y1+4),3),WD,0,seed=int(sd+a),bev=4,lines=1)
    pass
    wood(L,rnd(rect(x0-6,y0+24,x1+6,y0+46),3),WD,0,seed=sd+12,bev=4,lines=12); wood(L,rnd(rect(x0-14,y0,x1+14,y0+27),6),WL,0,seed=sd+13,bev=6,bk=.7,lines=14); rimlight(L,[(x0-9,y0+4),(x1+9,y0+4)],2.4,.75)
    for q in(-1,1): X=x0+32 if q==1 else x1-32; L.shape(smooth([(X,y0+46),(X+q*46,y0+46),(X+q*30,y0+56),(X+q*17,y0+62),(X+q*10,y0+76),(X,y0+88)]),WL,line=2.2,bev=3.5,tex=grain(45,1,sd))
A=dict(x0=292,x1=812,shelves=[288,402,516]); B=dict(x0=828,x1=1322,shelves=[366,462,557])
case(292,812,128,690,A['shelves'],2,4); case(828,1322,128,690,B['shelves'],6,3)
# cubby dividers for the seed bags: three rows of four
for k,(a,b) in enumerate(((383,453),(479,548),(574,640))):
    for i in range(1,4): x=858+434*i/4; L.shape(rect(x+5,a,x+16,b+6),(38,14,16),line=0,bev=0,ga=0,al=.35,soft=4); wood(L,rect(x-5,a,x+5,b+2),WD,90,seed=k*5+i,line=1.8,bev=2.5,lines=1,g=(1,0),ga=.2)
def clay(o,x,y,w,h,c='#cf7443'):
    o.shape([(x-w*.40,y-h*.72),(x+w*.40,y-h*.72),(x+w*.29,y),(x-w*.29,y)],c,g=(1,.3),ga=.42,bev=5,tex=cloth(.5,int(x))); o.shape(rnd(rect(x-w/2,y-h,x+w/2,y-h*.70),4),c,g=(1,.3),ga=.42,bev=4,bk=.75); rimlight(o,[(x-w*.42,y-h*.95),(x+w*.2,y-h*.95)],1.6,.6)
import decor as DC
def onshelf(o,x,w): L.shadow(ell(x+3,646,w*.56,5),0,0,3,.6); drop(L,o,9,4,6,.42)
# clay pots nested in a stack: only the rims of the inner ones show
def stack(x,n,w):
    o=Layer(W,H); h=w*.86; DC.clay(o,x,645,w,h,'#c4714a')
    for i in range(1,n): y=645-h-i*w*.27+w*.27; c=C(('#c4714a','#d08058','#ba6843')[i%3]); ry=w*.12; q=[(x-w*.5,y-w*.27)]+[(x-w*.5*math.cos(t),y-w*.03+ry*math.sin(t)) for t in np.linspace(0,math.pi,18)]+[(x+w*.5,y-w*.27)]; o.shape(q,c,line=2,bev=3,g=(1,.1),ga=.22); o.shape(ell(x,y-w*.27,w*.5,ry),c*1.08,line=1.8,bev=0); o.shape(ell(x,y-w*.27+1,w*.41,ry*.74),'#4a2f20',line=1.4,bev=0)
    onshelf(o,x,w)
stack(352,4,56); stack(412,2,50)
# a paper sack of potting soil: folded top, a picture of a seedling
o=Layer(W,H); q=[(448,645),(444,612),(449,574),(520,574),(526,612),(522,645)]; o.shape(rnd(q,7),'#e2c492',line=2.1,bev=6,ga=.12,tex=cloth(.8,8)); o.shape(rnd(rect(446,560,523,580),4),'#d3b17c',line=2,bev=3); [o.stroke([(x,564),(x,576)],1.6,'#a5804e') for x in range(454,520,9)]
o.shape(ell(485,614,25,21),'#fbf0d8',line=1.8,bev=1.5); DC.stalk(o,[(485,629),(484,616),(486,606)],2.4); DC.lf(o,485,613,-2.5,17,12,DC.MG,.3,0,line=1.3); DC.lf(o,486,609,-.7,18,12,DC.LG,-.3,0,line=1.3); o.stroke([(474,630),(496,630)],2.6,'#8a5a34'); onshelf(o,485,80)
# a ball of garden string
o=Layer(W,H); o.shape(ell(566,623,23,22),'#d9b274',line=2.1,bev=6,ga=.15); m=o.clipmask(ell(566,623,23,22))
for u,v,an in((-8,-6,.7),(-2,0,.7),(5,6,.7),(8,-8,-.8),(2,-2,-.8),(-6,8,-.8)): o.stroke(ell(566+u,623+v,25,13,an,30),1.5,'#a27a40',True,clip=m)
o.stroke(smooth([(584,636),(594,644),(606,643),(612,638)],False),3.4,INK); o.stroke(smooth([(584,636),(594,644),(606,643),(612,638)],False),1.8,'#d9b274'); onshelf(o,566,44)
# a hand trowel leaning in a clay pot
o=Layer(W,H); o.tube([(752,602),(757,580)],3.4,'#7d8d94'); o.shape(smooth([(750,584),(746,570),(751,553),(761,541),(769,556),(769,572),(762,585)],True,6),'#a9bac0',line=2.1,bev=4,bk=.7); o.stroke(smooth([(757,578),(758,564),(761,551)],False),1.6,'#dbe6e8'); y=DC.clay(o,748,645,46,42,'#7f9db0'); o.tube([(748,608),(752,592)],8,'#b87342'); o.shape([(725,y)]+[(748-23*math.cos(t),y+10+6*math.sin(t)) for t in np.linspace(0,math.pi,18)]+[(771,y)],C('#7f9db0')*1.02,line=2,bev=2); onshelf(o,748,44)
# iron rail for the hanging pots
for x in(872,1278): L.shape(rnd(rect(x-7,176,x+7,200),3),'#5a504c',line=1.8,bev=3)
L.shadow(rect(866,196,1284,204),3,12,5,.5); L.tube([(864,192),(1286,192)],6,'#5d5350')
# ── 5. counter: a thick polished walnut top with a rounded nose, a carved apron under it, and a linen runner hanging over the front ──
WN,WN2=C('#8f4f2b'),C('#a8623a'); L.shadow(rect(-10,752,W+10,800),0,-6,10,.40)
L.shape(rect(-10,764,W+10,898),WN,line=0,bev=0,ga=0)
for i,(y0,y1) in enumerate(((764,790),(790,820),(820,856),(856,898))):                           # four long boards, wider as they come toward us
    x=-40-137*i
    while x<W: w=640+90*((i*3+int(x))%4); L.shape(rect(x,y0,x+w,y1),mix(WN,WN2,((i*5+int(x/50))%6)/6),line=0,bev=0,ga=.05,tex=grain(0,1.5,i*17+int(x)%91)); L.stroke([(x,y0),(x,y1)],1.6,WN*.45); x+=w
    L.stroke([(-10,y0),(W+10,y0)],2.0 if i==0 else 1.5,WN*(.35 if i==0 else .5)); L.stroke([(-10,y0+2.2),(W+10,y0+2.2)],1.3,mix(WN2,'#ffdca0',.45),al=.55)
q=rect(-10,892,W+10,914); L.shape(q,mix(WN2,'#d08a52',.35),line=2.2,bev=0,ga=0,tex=grain(0,1.5,71)); L.shape(rect(-10,894,W+10,900),mix(WN2,'#ffdca0',.55),line=0,bev=0,ga=0,al=.75); L.shape(rect(-10,907,W+10,914),WN*.62,line=0,bev=0,ga=0,al=.8)     # the rounded nose: light on top, dark under
L.shape(rect(-10,914,W+10,H+10),WN*.74,line=2,bev=0,ga=.15,tex=grain(0,1.4,83)); L.shadow(rect(-10,910,W+10,918),0,4,4,.55)
# the runner: off-white linen, green woven band, a wreath-like garland in the middle of the cloth, scalloped lace where it falls over the edge
T0,T1,B0,B1=(306,786),(1184,786),(238,893),(1252,893); R=[T0,T1,B1,B0]; L.shadow(R,5,5,6,.45); drop_=[B0,B1,(1254,922)]+[(1254-1018*(i+.5+.5*math.cos(v))/26*1.0,922+10*math.sin(v)) for i in range(26) for v in np.linspace(0,math.pi,6)]+[(236,922)]
L.shadow(drop_,3,5,4,.5); L.shape(R,'#fbf1dc',line=2.2,bev=0,ga=0,tex=cloth(.25,4)); L.shape(drop_,'#ecdcbb',line=2.2,bev=2,ga=.05,tex=cloth(.25,6)); rc=L.clipmask(R); at=lambda s,t:tuple((np.array(T0)*(1-s)+np.array(T1)*s)*(1-t)+(np.array(B0)*(1-s)+np.array(B1)*s)*t)
L.stroke([B0,B1],2.2,'#fffaf0'); [L.shape(ell(236+1018*(i+.5)/26,921,3.6,3.6),'#b99b6c',line=0,bev=0,ga=0) for i in range(26)]; L.stroke([(238,905),(1252,905)],3,'#6f9a55'); L.stroke([(238,910),(1252,910)],1.2,'#d98a72')
fr=lambda e:[at(e*.62,e),at(1-e*.62,e),at(1-e*.62,1-e*.8),at(e*.62,1-e*.8)]; L.stroke(fr(.085),5.5,'#6f9a55',True); L.stroke(fr(.15),1.8,'#d98a72',True)
vy=lambda s:.54+.13*math.sin(s*math.pi*10); L.stroke([at(s,vy(s)) for s in np.linspace(.105,.895,220)],2.4,'#5f8f4c')                       # one flowing embroidered vine
for i in range(40):
    s_=.11+.78*i/39; x,y=at(s_,vy(s_)); sd=1 if i%2 else -1; small(L,x,y,(-.9 if sd<0 else .9)+.25*math.cos(s_*31),15,8.5,('#6fa350','#5b9145','#86b562')[i%3],0,1.1)
for i in range(10): s_=.135+.73*i/9; x,y=at(s_,vy(s_)+(.13 if i%2 else -.13)); flower(L,x,y,(10,8)[i%2],i,('#ef9a93','#fff8ea','#8fb0dc')[i%3],'#f3c65c')
# ── 6. things ──
import register as RG
def register(): o=Layer(W,H); RG.register(o,1462,874,.92,tabs=False); return o
drop(L,register(),10,7,7,.5)
o=Layer(W,H)
for x,c,t in((1617,'#d9705a',-7),(1630,'#5f8fbf',-1),(1643,'#e9b64c',8)): o.tube([(x,806),(x+t,752)],6.4,c); o.shape([(x+t-3.4,754),(x+t+3.4,754),(x+t+.8,742)],'#f0d2a0',line=1.2,bev=0); o.shape([(x+t-1,746),(x+t+1.6,746),(x+t+.8,741)],'#4a342c',line=0,bev=0,ga=0)
o.shape(smooth([(1602,790),(1600,826),(1606,850),(1630,856),(1654,850),(1660,826),(1658,790)],True,5),'#7f9fc0',line=2.2,bev=5,bk=.7,ga=.10); o.shape(ell(1630,790,29,6),'#a9c2da',line=2,bev=1.5); o.shape(ell(1630,791,23,3.6),'#3a4350',line=0,bev=0,ga=0); 
for x,c,t in((1617,'#d9705a',-7),(1630,'#5f8fbf',-1),(1643,'#e9b64c',8)): o.stroke([(x-.1*t,792),(x+t*.8,762)],6.2,c)
flower(o,1630,824,10,2,'#fff8ea','#f0b43c'); drop(L,o,6,5,5,.45)
o=Layer(W,H); o.shape(rnd(rect(1286,850,1334,860),4),'#7a4a2c',line=2,bev=2); o.shape([(1310+21*math.cos(t),850+22*math.sin(t)) for t in np.linspace(math.pi,2*math.pi,26)],'#dda63f',line=2,bev=5,bk=.8,ga=.1); o.stroke([(1297,842),(1300,836),(1305,832)],2.4,'#fff0b8'); o.shape(rnd(rect(1306.5,821,1313.5,829),2.4),'#b9802c',line=1.6,bev=1.5); drop(L,o,5,4,4,.45)
# pictures of pressed flowers
def print_(x,y,w,h,k):
    o=Layer(W,H); wood(o,rnd(rect(x,y,x+w,y+h),3),WL,90,seed=k,bev=4); o.shape(rect(x+9,y+9,x+w-9,y+h-9),'#fbf0d8',line=1.6,bev=2,bk=-.5,ga=.06); cx=x+w/2
    o.stroke([(cx,y+h-18),(cx-3,y+h*.55),(cx+2,y+28)],2.2,'#5b8a44')
    for i in range(5): small(o,cx,y+h-26-i*13,-1.2+(i%2)*-.75,19,10,G3[1+i%2],0,1); flower(o,cx+2,y+30,12,k,'#f3a493' if k%2 else '#fff8ea'); 
    flower(o,cx-9,y+48,8,k+1,'#f3a493' if k%2 else '#fff8ea'); drop(L,o,5,7,5,.36)
print_(1356,300,60,112,1); 
# lanterns
def lantern(x,y,arm):
    o=Layer(W,H); IR='#4a403c'; o.tube(smooth([(x+arm*34,y-4),(x+arm*22,y-26),(x+arm*4,y-28),(x,y-12)],False),5,IR); gl=[(x-19,y+20),(x+19,y+20),(x+13,y+70),(x-13,y+70)]; o.shape(gl,'#ffe08a',line=0,bev=8,bk=-.35,ga=0,hi=.6); o.shape(ell(x,y+50,7,13),'#fff6d8',line=0,bev=0,soft=2)
    for q in((-19,-13),(0,0),(19,13)): o.tube([(x+q[0],y+20),(x+q[1],y+70)],2.6,IR,1.4)
    o.shape(rnd([(x-25,y+22),(x+25,y+22),(x+9,y-4),(x-9,y-4)],3),IR,bev=4,bk=.8); o.shape(rnd(rect(x-17,y+68,x+17,y+78),3),IR,bev=3); o.shape(ell(x,y-10,5,6),IR,bev=2)
    drop(L,o,6,8,6,.42); L.glow(ell(x,y+46,66,70),26,.42,(255,216,130))
lantern(250,176,-1); lantern(1484,150,1) if 0 else None
L.shape(rnd(rect(1377,94,1395,103),3),'#4a403c',line=1.6,bev=2); DC.hang_plant(L,1386,196,.80,4,top=108,trails=((-.95,62),(-.5,30),(.9,48)))
DC.ivy(L,[(196,520),(186,440),(198,350),(186,262),(196,176),(190,92)],1.0,2); DC.ivy(L,[(190,88),(290,100),(390,86),(490,98),(560,84)],1.0,5,trails=((300,102,56),(440,94,40))); DC.ivy(L,[(1040,86),(1130,99),(1230,86),(1335,92)],1.0,8,trails=((1120,100,44),(1290,92,52)))
DC.floor_plant(L,128,742,350,0); DC.snake(L,240,738,138,'#d9a184')
# ── 7. light: sun from the left window across wall, shelves and counter; quiet corners ──
im=L.a[...,:3]; h,w=im.shape[:2]; sun=np.zeros((h,w),np.float32)
for x0,x1,dx in((250,330,430),(368,452,430),(490,560,430)): cv2.fillPoly(sun,[np.array([(x0,100),(x1,100),(x1+dx,900),(x0+dx,900)],np.float32).__mul__(S).astype(np.int32)],1.)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); sun=cv2.GaussianBlur(sun,(0,0),13*S)*np.clip(1.1-xx/w*1.0,0,1)*np.clip((yy/h)*1.3,.25,1)
im+= (np.array([255,226,164],np.float32)-im)*(sun*.20)[...,None]
win=np.exp(-((xx/S-60)/330)**2)*.05+np.exp(-((xx/S-1640)/260)**2)*.03; im+=(np.array([255,244,214],np.float32)-im)*win[...,None]
v=np.clip((yy/h-.84)*1.0,0,.14)+np.clip((.10-yy/h)*1.6,0,.15); im*=1-v[...,None]*np.array([.75,.95,.9],np.float32)
# a touch of depth: blacks a little richer, colours clean
m=im.mean(2,keepdims=True); im[:]=((((m+(im-m)*1.13)/255).clip(0,1)**.93)*255)
out=L.image()[...,:3]; cv2.imwrite('nursery_bg.png',out)
big=(L.a[...,:3][...,::-1]).clip(0,255).round().astype(np.uint8); cv2.imwrite('nursery_bg2x.png',big)
