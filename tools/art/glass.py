"""The greenhouse, a fresh morning: an arched glasshouse. Built back to front: sky, town, garden, glass, iron, low wall, tiles, light, stands, corner plants."""
from paint import *
W,H=1376,768; V=np.array([688.,330.]); L=Layer(W,H); r=np.random.default_rng(4)
P=lambda x,y,k=1.:tuple(V+(np.array([x,y],float)-V)*k)
CX,SY,RX,RY=688,300,470,268; FY,KY=548,456                   # arch centre, spring line, radii; floor line and top of the low wall
arch=lambda k=1.,a0=180,a1=360,rx=RX,ry=RY,cy=SY,n=60:[P(x,y,k) for x,y in ell(CX,cy,rx,ry,0,n,a0,a1)]+([P(*ell(CX,cy,rx,ry,0,2,a1,a1+1)[0],k)] if 0 else [])
SKY0,SKY1=C('#7cc4ee'),C('#e6f6f4'); haze=lambda c,t:mix(c,'#cfeaf0',t)
# ── outside ──
Y=np.linspace(0,1,H*S)[:,None,None]; L.put((SKY0*(1-(Y/.62).clip(0,1))+SKY1*(Y/.62).clip(0,1)).repeat(W*S,1).astype(np.float32),np.ones((H*S,W*S),np.float32),0,0)
def cloud(x,y,s):
    B=[(-1.5,.12,.55,.34),(-.85,-.22,.72,.52),(0,-.42,.86,.70),(.85,-.18,.70,.52),(1.5,.14,.52,.32)]
    for c,oy,k in(('#c9e3f2',.13,1),('#ffffff',0,.97)):
        for bx,by,rx,ry in B: L.shape(ell(x+bx*s,y+(by+oy)*s,rx*s*k,ry*s*k),c,line=0,bev=0,ga=0)
    L.shape(rnd(rect(x-1.95*s,y+.02*s,x+1.95*s,y+.44*s),.2*s),'#eef8fb',line=0,bev=0,ga=0)
for x,y,s in((330,118,38),(560,70,30),(905,104,46),(1090,196,28),(110,190,40),(1290,120,44)): cloud(x,y,s)
def hill(pts,c): L.shape(list(smooth(pts,False,10))+[(W+40,H),(-40,H)],c,line=0,bev=0,ga=.12)
hill([(-40,330),(180,300),(420,322),(640,296),(860,318),(1100,292),(1420,326)],haze('#8fc4a0',.45))
def house(x,y,w,h,wall,roof,t=.34,seed=0):
    q=np.random.default_rng(seed); w2=w/2; K=haze('#6b4a34',t*.8); L.shape(rect(x-w2,y-h,x+w2,y),haze(wall,t),line=1.3,ink=K,bev=0,ga=.1); a=h+w*.62
    L.shape([(x-w2,y-h),(x,y-a),(x+w2,y-h)],haze(wall,t),line=1.3,ink=K,bev=0,ga=0)
    for s in(-1,1): L.shape([(x+s*(w2+8),y-h+7),(x,y-a-9),(x,y-a+3),(x+s*(w2-1),y-h+9)],haze(roof,t),line=1.3,ink=K,bev=0,ga=.1)
    for u in(-.5,0,.5): L.stroke([(x+u*w,y-h),(x+u*w,y)],2.2,K,al=.75)
    L.stroke([(x-w2,y-h),(x+w2,y-h)],2.4,K,al=.8); L.stroke([(x-w2,y-h*.48),(x+w2,y-h*.48)],2.0,K,al=.7)
    for u in(-.25,.25): L.shape(rnd(rect(x+u*w-w*.09,y-h*.90,x+u*w+w*.09,y-h*.58),1.5),haze('#ffe3a0' if q.random()<.35 else '#7fb4cc',t*.7),line=1.1,ink=K,bev=0,ga=.1)
    L.shape(ell(x,y-h-w*.22,w*.075,w*.075,0,16),haze('#7fb4cc',t*.7),line=1.1,ink=K,bev=0,ga=0)
for a in((262,372,74,66,'#fbe9cb','#cf6f4a'),(352,364,62,84,'#f6d9b4','#b95c46'),(436,374,72,58,'#fdf0da','#d9834f'),(520,366,58,76,'#f3cfae','#c4634a'),(856,366,60,80,'#fdf0da','#c4634a'),(938,374,74,60,'#f6d9b4','#d9834f'),(1030,364,64,86,'#fbe9cb','#b95c46'),(1118,374,72,62,'#fdf0da','#cf6f4a')): house(*a,seed=int(a[0]))
# clock tower, the same one as in the town
house(776,350,34,104,'#fdf0da','#5d8fa8',.42,3); L.shape(ell(776,262,10,10,0,24),haze('#fffaf0',.2),line=1.4,ink=haze('#6b4a34',.3),bev=0,ga=0)
for i,(x,y,rx,ry,c,t) in enumerate([(210,372,70,58,'#5fae62',.30),(300,392,64,40,'#76bd5c',.24),(400,396,66,38,'#5fae62',.22),(486,398,56,36,'#82c462',.2),(590,392,58,44,'#5fae62',.24),(800,394,60,40,'#76bd5c',.22),(900,398,60,38,'#5fae62',.2),(985,396,60,38,'#82c462',.2),(1080,394,64,42,'#5fae62',.22),(1172,372,76,62,'#76bd5c',.26),(60,350,120,120,'#5fae62',.2),(1320,350,120,124,'#5fae62',.2)]): blob(L,x,y,rx,ry,haze(c,t),i)
L.shape(rect(-10,404,W+10,H),haze('#8fcf6a',.1),line=0,bev=0,ga=.08,g=(0,-1))
L.shape(smooth([(676,404),(700,404),(712,430),(735,480),(800,560),(560,560),(640,480),(668,430)],True,6),'#f3dfb6',line=0,bev=0,ga=.08)
for i,x in enumerate(list(range(200,650,38))+list(range(752,1190,38))):                                                   # flower beds along the path
    blob(L,x,440+r.uniform(-5,5),32,25,haze(('#4f9f4e','#67b150')[i%2],.08),i+40,20)
    for _ in range(9): u,v=x+r.normal(0,14),428+r.normal(0,8); L.shape(ell(u,v,4.4,3.8,0,12),haze(('#f07f8f','#fff3dc','#f7b23f','#b48ae0')[int(r.integers(4))],.1),line=0,bev=0,ga=0)
# ── glass: a few long quiet reflections ──
for x,w,a in((300,34,.20),(352,12,.16),(860,40,.18),(918,12,.14),(1090,26,.16),(40,40,.16),(1290,36,.15)): L.shape([(x+130,0),(x+130+w,0),(x-90+w,560),(x-90,560)],'#ffffff',line=0,bev=0,ga=0,al=a,soft=1.2)
IR=C('#86b08a'); DK=mix('#2c4a38',INK,.25)
def bar(p,w,c=IR,ln=2.0,hl=True):
    p=np.array(p,float); L.stroke(p,w+2*ln,DK); L.stroke(p,w,mix(c,'#3f6b57',.30)); L.stroke(p+[w*.13,-w*.13],w*.68,c)
    if hl: L.stroke(p+[w*.24,-w*.24],max(1.,w*.17),mix(c,'#fffbe0',.62))
def cap(x,y,q,c=IR): L.shape(ell(x,y,q,q,0,24),c,line=2,ink=DK,bev=2,bk=.5)
# ── end wall ──
sun=[a for a in range(180,361,20)]; TY=236; ir=100
def ray(a):                                                                                                     # from the fanlight to the great arch
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); t=np.linspace(ir,900,900); X=CX+c*t; Y_=TY+s*t; ins=((X-CX)/RX)**2+((Y_-SY)/RY)**2<1; k=t[ins].max(); return [(CX+c*ir,TY+s*ir),(CX+c*k,TY+s*k)]
mid=[]
for a in np.linspace(180,360,41): (x0,y0),(x1,y1)=ray(a); mid.append((x0*.46+x1*.54,y0*.46+y1*.54))
bar(smooth(mid,False,3),4)
for a in sun[1:-1]: bar(ray(a),5)
for x in(318,408,498,878,968,1058): bar([(x,TY),(x,KY)],5)
bar([(228,346),(588,346)],4); bar([(788,346),(1148,346)],4); bar([(225,TY),(1151,TY)],8)
# ── the doors ──
for x0,x1 in((590,686),(690,786)):
    bar([(x0+9,TY+6),(x0+9,FY-6)],9); bar([(x1-9,TY+6),(x1-9,FY-6)],9); bar([((x0+x1)/2,TY+8),((x0+x1)/2,462)],3.4,hl=False); bar([(x0+9,350),(x1-9,350)],3.4,hl=False)
    L.shape(rnd(rect(x0+4,462,x1-4,FY-2),3),IR,line=2.2,ink=DK,bev=4,bk=.35,ga=.1); L.shape(rnd(rect(x0+18,476,x1-18,FY-16),3),mix(IR,'#5f9070',.35),line=1.6,ink=DK,bev=3,bk=-.35,ga=.08)
for x in(674,702): L.shape(ell(x,416,4.4,8.5),'#efb94a',line=1.8,ink=(92,52,18),bev=2)
bar(ell(CX,TY,ir,ir,0,40,180,361),8)
for a in sun[1:-1]: c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); bar([(CX+c*30,TY+s*30),(CX+c*(ir-3),TY+s*(ir-3))],3.2,hl=False)
L.shape(ell(CX,TY,30,30,0,30,180,361),IR,line=2,ink=DK,bev=3,bk=.4)
bar([(585,TY-2),(585,FY)],11); bar([(791,TY-2),(791,FY)],11)
# ── roof and side walls run towards us ──
def side(y0,y1,k0,k1,s): x=218 if s<0 else 1158; return [P(x,y0,k0),P(x,y0,k1),P(x,y1,k1),P(x,y1,k0)]
for a in(200,220,240,260,280,300,320,340): p=ell(CX,SY,RX,RY,0,2,a,a+1)[0]; bar([P(*p,1),P(*p,2.6)],5)
for s in(-1,1):
    x=218 if s<0 else 1158; bar([P(x,SY,1),P(x,SY,2.2)],7); bar([P(x,376,1),P(x,376,2.2)],4)
    for k in(1.14,1.42): bar([P(x,SY,k),P(x,KY,k)],5)
# ── low brick wall ──
def bricks(f,cols,rows,seed):
    q=np.random.default_rng(seed); L.shape([f(0,0),f(1,0),f(1,1),f(0,1)],'#e9c9a4',line=2.2,bev=0,ga=.08)
    for j in range(rows):
        for i in range(-1,cols+1):
            u0,u1=(i+(.5 if j%2 else 0))/cols,(i+1+(.5 if j%2 else 0))/cols; u0,u1=max(0,u0)+.09/cols,min(1,u1)-.09/cols; v0,v1=(j+.10)/rows,(j+.90)/rows
            if u1-u0<.12/cols: continue
            L.shape(rnd([f(u0,v0),f(u1,v0),f(u1,v1),f(u0,v1)],2.5),mix(('#d98a62','#cf7a55','#e09a70')[int(q.integers(3))],'#f0c49a',.12),line=1.1,ink=(150,84,60),bev=2.2,bk=.45,ga=.1,tex=cloth(.5,seed+j*31+i))
for x0,x1,sd in((218,580,1),(796,1158,2)): bricks(lambda u,v,x0=x0,x1=x1:(x0+(x1-x0)*u,KY+12+(FY-KY-12)*v),8,4,sd); L.shape(rnd(rect(x0-3,KY-4,x1+3,KY+13),3),'#f2dfc0',line=2.2,bev=3,bk=.5,ga=.12,tex=cloth(.6,3))
for s in(-1,1):
    x=218 if s<0 else 1158; bricks(lambda u,v,x=x:P(x,KY+12+(FY-KY-12)*v,1/(1-(1-1/1.75)*u)),5,4,7+s); L.shape(side(KY-4,KY+13,1,1.8,s),'#ecd6b4',line=2.2,bev=3,bk=.4,ga=.1)
# the great ribs
def rib(k,w):
    p=[P(218,FY,k)]+[P(218,y,k) for y in(440,SY)]+arch(k,181,359)+[P(1158,y,k) for y in(SY,440)]+[P(1158,FY,k)]; bar(p,w,ln=2.4)
    for a in(200,220,240,260,280,300,320,340): q=P(*ell(CX,SY,RX,RY,0,2,a,a+1)[0],k); cap(*q,w*.46)
    for x in(218,1158):
        x0,y0=P(x,FY,k); L.shape(rnd([(x0-w*.9,y0-30*k),(x0+w*.9,y0-30*k),(x0+w*1.15,y0+4),(x0-w*1.15,y0+4)],3),IR,line=2.3,ink=DK,bev=3,bk=.5); q=P(x,SY,k); L.shape(rnd(rect(q[0]-w*.95,q[1]-7,q[0]+w*.95,q[1]+7),3),IR,line=2.2,ink=DK,bev=2.5,bk=.5)
rib(1.0,13)
# ── tiles ──
floor=[P(218,FY,1),P(1158,FY,1),P(1158,FY,2.6),P(218,FY,2.6)]; L.shape(floor,'#d9a273',line=0,bev=0,ga=0); F=L.clipmask(floor); n=12; zs=[1/(1-i*.0555) for i in range(0,14)]
for j in range(len(zs)-1):
    for i in range(n):
        a,b=218+940*i/n,218+940*(i+1)/n; c=('#f6e2bf','#ecb084')[(i+j)%2]; t=.10*(1-j/9); g=.05/ n*940*.35
        L.shape(rnd([P(a+g*.22,FY,zs[j]*1.004),P(b-g*.22,FY,zs[j]*1.004),P(b-g*.22,FY,zs[j+1]*.996),P(a+g*.22,FY,zs[j+1]*.996)],3),mix(C(c)*r.uniform(.965,1.02),'#cfe0d0',t),line=1.0,ink=(168,108,76),bev=2.0,bk=.35,ga=.05,tex=cloth(.55,int(r.integers(999))),clip=F)
# morning light through the panes, falling to the left
for i in range(5):
    for j in range(2):
        a=560+i*118; z0,z1=(1.10,1.34) if j==0 else (1.40,1.86); sh=-130*(z0-1),-130*(z1-1); g=8
        L.shape([P(a+g+sh[0],FY,z0),P(a+110-g+sh[0],FY,z0),P(a+110-g+sh[1],FY,z1),P(a+g+sh[1],FY,z1)],'#fff6cf',line=0,bev=0,ga=0,al=.42,soft=2.2,clip=F)
for x0,x1 in((218,580),(796,1158)): L.shadow([(x0,FY-2),(x1,FY-2),(x1,FY+18),(x0,FY+18)],0,4,8,.32,clip=F)
rib(1.25,17)
# a climbing rose has found its way up the near arch
for (a0,a1,sd) in((184,250,5),(296,357,8)):
    p=[P(x,y,1.25) for x,y in ell(CX,SY,RX,RY,0,8,a0,a1)]; vine(L,p,.085,21,15,sd,.10)
# ── the stepped stands ──
WD='#d08a4a'
def stand(x0,x1,sd):
    O=Layer(W,H); steps=((352,25,14),(530,32,30)); w=x1-x0; back=(x0+16,x1-16); top0,top1=(x0+26,x1-26),(x0,x1); fy=628; by=590
    O.shape([(x0+6,by),(x1-6,by),(x1+4,fy+6),(x0-4,fy+6)],(60,30,22),line=0,bev=0,ga=0,al=.0)
    for x in(x0+38,x1-38): wood(O,rnd([(x-9,362),(x+9,362),(x+8,by),(x-8,by)],3),C(WD)*.80,90,1,int(x),2.4,3,.5)                    # back legs
    wood(O,rnd(rect(x0+34,452,x1-34,470),3),C(WD)*.78,0,1,sd+2,2.2,3,.5)
    y0,dp,_=steps[0]; wood(O,rnd([(x0+27,y0-dp),(x1-27,y0-dp),(x1-20,y0+2),(x0+20,y0+2)],3),C(WD)*1.16,0,1,sd,2.5,3,.4,ga=.05); wood(O,rnd(rect(x0+18,y0+1,x1-18,y0+19),4),WD,0,1,sd+1,2.5,4,.6)
    for sx,x in((1,x0+47),(-1,x1-47)): O.shape(smooth([(x,y0+19),(x+sx*34,y0+19),(x+sx*18,y0+28),(x+sx*7,y0+40),(x,y0+58)],True,5),C(WD)*.86,line=2.1,bev=3,bk=.5,tex=grain(0,1,sd))
    for x in np.linspace(x0+70,x1-70,5): O.shape(ell(x,y0+10,1.8,1.8,0,10),C(WD)*.6,line=0,bev=0,ga=0)
    # lower shelf behind the front legs, for the spare pots
    wood(O,rnd([(x0+26,586),(x1-26,586),(x1-12,606),(x0+12,606)],3),C(WD)*.92,0,1,sd+6,2.2,3,.4,ga=.05); 
    y1,dp,_=steps[1]; wood(O,rnd([(x0+7,y1-dp),(x1-7,y1-dp),(x1,y1+2),(x0,y1+2)],3),C(WD)*1.18,0,1,sd+3,2.6,3,.4,ga=.05)
    R=O.clipmask([(x0+7,y1-dp),(x1-7,y1-dp),(x1,y1+2),(x0,y1+2)]); O.shadow(rect(x0+20,y1-dp-6,x1-20,y1-dp+4),0,2,6,.35,clip=R)
    return O,(x0,x1,y1,fy,sd)
def front(O,a):
    x0,x1,y1,fy,sd=a; wood(O,rnd(rect(x0-3,y1+1,x1+3,y1+23),5),WD,0,1,sd+4,2.7,5,.6); wood(O,rnd(rect(x0+4,606,x1-4,620),4),C(WD)*.95,0,1,sd+7,2.4,3,.5)
    for x in(x0+14,x1-14):                                                                                         # turned front legs
        q=[(7,y1+23),(9,y1+32),(6,y1+40),(10,y1+58),(8,y1+76),(9,606),(9,622),(6,632),(9,644)]; O.shape(smooth([(x-w,y) for w,y in q]+[(x+w,y) for w,y in q[::-1]],True,5),WD,line=2.5,bev=4,bk=.8,g=(1,0),ga=.2,tex=grain(90,1,sd+int(x)))
def tpot(O,x,y,w,h,c='#d9774a'):
    O.shape(rnd([(x-w*.43,y-h*.72),(x+w*.43,y-h*.72),(x+w*.31,y),(x-w*.31,y)],3),c,line=2.2,bev=4,bk=.7,g=(1,.2),ga=.2,tex=cloth(.8,int(x))); O.shape(rnd(rect(x-w*.5,y-h,x+w*.5,y-h*.70),4),C(c)*1.06,line=2.2,bev=3.5,bk=.7,g=(1,.1),ga=.16)
def bulbs(O,x,y):
    pass
def bulbs2(O,x,y):
    for u,v,c in((-22,-6,'#c98246'),(20,-7,'#b86a48'),(0,-13,'#e0a860'),(-10,-3,'#b86a48'),(11,-2,'#d8954f')): O.shape(smooth([(x+u,y+v-15),(x+u+3,y+v-8),(x+u+11,y+v),(x+u+7,y+v+8),(x+u-7,y+v+8),(x+u-11,y+v),(x+u-3,y+v-8)],True,5),c,line=1.8,bev=3,bk=.7,g=(1,.3),ga=.2); O.stroke(smooth([(x+u+1,y+v-9),(x+u+5,y+v),(x+u+3,y+v+7)],False,5),1,C(c)*.62)
for x0,x1,sd in((76,560,11),(816,1300,31)):
    s=Layer(W,H); L.shadow([(x0,600),(x1,600),(x1-10,656),(x0-46,656)],0,0,11,.42,clip=F)
    O,a=stand(x0,x1,sd)
    if sd==11:
        for i,x in enumerate((200,268,336)): tpot(O,x,604,46,40,('#d9774a','#e08a5a','#cf6c42')[i])
        for x,y in((234,570),(302,570)): tpot(O,x,y,42,36,'#dd8252')
        bulbs(O,452,572); basket(O,452,574,38,8,31,31,'#c98a4c',5,10,3); bulbs2(O,452,574)
    else:
        bulbs(O,930,572); basket(O,930,574,40,8,32,31,'#c98a4c',5,10,5); bulbs2(O,930,574)
        for i,x in enumerate((1066,1134,1202)): tpot(O,x,604,46,40,('#e08a5a','#d9774a','#cf6c42')[i])
        tpot(O,1100,570,42,36,'#dd8252')
    O.shadow(rect(x0+10,553,x1-10,566),0,4,7,.34,clip=O.alpha().clip(0,1)); front(O,a); drop(L,O,-9,9,7,.30)
# ── the little round table in the middle ──
O=Layer(W,H); tx,ty=688,560
L.shadow(ell(tx-8,652,86,14),0,0,8,.42,clip=F)
for u in(-1,1): 
    O.tube(smooth([(tx+u*8,ty+12),(tx+u*16,ty+36),(tx+u*7,ty+58),(tx+u*26,ty+80),(tx+u*56,ty+90)],False,8),6,'#f4ead2')
    O.tube(smooth([(tx+u*56,ty+90),(tx+u*66,ty+86),(tx+u*62,ty+78)],False,6),4.5,'#f4ead2')
O.tube([(tx,ty+12),(tx,ty+94)],7,'#f4ead2'); O.shape(ell(tx,ty+58,13,6),'#f4ead2',line=2.2,bev=2)
O.shape(list(ell(tx,ty,92,19,0,30,0,181))+[(tx-92,ty)]+[(tx-92,ty+10)]+list(ell(tx,ty+10,92,19,0,30,180,-1))[0:0],'#e6d8b8',line=2.4,bev=0)
O.shape(list(ell(tx,ty+11,92,19,0,30,0,181))+[(tx-92,ty),(tx+92,ty)],'#e4d4b0',line=2.5,bev=3,bk=.5,g=(1,0),ga=.15); O.shape(ell(tx,ty,92,19),'#fdf5e2',line=2.5,bev=3,bk=.35,ga=.05); O.shape(ell(tx,ty,76,14.5),'#f6ead0',line=1.3,ink=(196,166,124),bev=0,ga=0)
drop(L,O,-7,8,6,.26)
# ── corner plants close to us ──
def corner(cx,cy,sd,flip=1):
    q=np.random.default_rng(sd); O=Layer(W,H)
    for i,(a,l,w) in enumerate([(-2.75,150,60),(-.45,150,60),(-2.35,190,72),(-.85,186,72),(-1.95,214,78),(-1.22,212,78),(-1.58,196,74),(-2.6,104,48),(-.6,104,48)]): leaf(O,cx,cy,a,l,w,('#4f9f45','#4f9f45','#58aa48','#58aa48','#66b84e','#66b84e','#74c456','#7ccb5a','#7ccb5a')[i],.10*(1 if math.cos(a)>0 else -1))
    basket(O,cx,cy+6,62,14,48,90,'#b8743c',6,11,sd); return O
drop(L,corner(1372,716,3),-10,8,8,.34)
# ── air: a breath of light from the upper right, nothing milky ──
Yg,Xg=np.mgrid[0:H*S,0:W*S].astype(np.float32); g=np.exp(-(((Xg/S-1180)/620)**2+((Yg/S+40)/420)**2))*.20; L.put(np.array([255,244,196],np.float32),g,0,0)
cv2.imwrite('rooms/green.png',L.image()[...,:3]); print('ok')
