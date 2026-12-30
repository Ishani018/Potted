"""The front screen: the town's street at dusk. The nursery's lit window on the left, the flats on the right, market stalls down the street, the castle at the end."""
import space,house_out; from house_out import *
W,H=1366,768; space.W=house_out.W=W; space.H=house_out.H=H
s=Space(eye=1.72,hor=352,f=900,cx=690); p,P=s.p,s.P; IK=(44,26,20); SH=(38,24,40); IR=C('#40363a'); T='../fu/qh_green/'; PA='/Users/ishani/Desktop/Projects/potted/assets/'
L=Layer(W,H); outside(L,hor=318,castle=(735,1.0),seed=5,trees=1.,top='#5b86c4',mood=1.); m_=lambda M,q:[M(*a) for a in q]; box=lambda a,b,c,d:[(a,d),(b,d),(b,c),(a,c)]
GLOW='#ffd68a'; STN=('#b3a596','#a89a8c','#bdae9c','#9f9288'); TM=C('#7d4a2c'); PLA=C('#e2cda6')
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,lay=None,**k): (lay or L).shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=k.pop('ga',.10),tex=grain(ang,.8,sd),**k)
hz=lambda c,z:mix(c,'#8d7a93',min(.55,max(0,(z-9)/38)))                             # the evening haze takes the far things
r0=np.random.default_rng(12)
# ── far end of the street: hedge line and small houses ──
L.shape(P([(-40,0,34),(40,0,34),(40,0,46),(-40,0,46)]),'#8a7480',line=0,bev=0)
for x,y,w,h,wa,ro,t,sd in((600,398,60,72,'#e6cfa6','#8a4632',.30,2),(812,398,64,78,'#ecd6ae','#9c5038',.28,5),(668,396,46,52,'#e0c69c','#6f5a78',.34,3),(752,396,46,54,'#e8d2aa','#7a5b74',.34,8)): house(L,x,y,w,h,wa,ro,t,sd,HZ='#c98a8a')
for i in range(26): x=470+i*22+r0.uniform(-6,6); crown(L,x,397-r0.uniform(0,4),17,13,[C('#4d5560'),C('#6b7560'),C('#a89a68')],r0)
# ── the cobbles ──
gr=P([(-60,0,34),(60,0,34),(60,0,1.5),(-60,0,1.5)]); L.shape(gr,'#4e4650',line=0,bev=0); GM=L.clipmask(gr); r=np.random.default_rng(3); z=1.95; row=0
while z<30:
    d=.17+.016*max(0,z-3)**1.25; hw=min(7.5,690/900*z+.4); w_=.30+.018*max(0,z-3)**1.15; x=-hw-r.uniform(0,w_); mz=z+d/2
    while x<hw:
        n_=x+w_*r.uniform(.8,1.2); u=(x+n_)/2; lw=math.exp(-((u+1.6)/1.5)**2)*math.exp(-((mz-7.)/4.2)**2)+.75*math.exp(-((u-2.4)/1.2)**2)*math.exp(-((mz-8.4)/3.)**2)+.6*math.exp(-((mz-15)/6)**2)*math.exp(-((u-1)/2)**2); c=mix(mix('#857b86','#9b8d8c',r.uniform()),'#e0a868',min(.62,.62*lw))*r.uniform(.93,1.06); g=min(.016,.0035*z**.6+.006)
        a=[(x+g,0,z+d-g),(n_-g,0,z+d-g),(n_-g,0,z+g),(x+g,0,z+g)]; q=P(a); k_=s.k(mz); q=rnd(q,min(7,k_*.026)) if z<17 else q
        L.shape(q,hz(c,z),line=1.15 if z<9 else .8 if z<16 else 0,ink=(62,52,60),bev=min(4.,k_*.011) if z<16 else 0,bk=.55,ga=.10,tex=cloth(.35,int(row)) if z<8 else None,clip=GM); x=n_
    z+=d; row+=1
def kerb(x0,x1,z0,z1,sd,sg):                                                          # raised pavement of flagstones with a kerb
    h=.13; r=np.random.default_rng(sd); xe=x1 if sg>0 else x0; L.shadow(P([(xe,0,z1),(xe+sg*.16,0,z1),(xe+sg*.16,0,z0),(xe,0,z0)]),0,0,5,.40,SH); shp(P([(xe,h,z1),(xe,h,z0),(xe,0,z0),(xe,0,z1)]),'#77707c',1.5,0); L.shape(P([(x0,h,z1),(x1,h,z1),(x1,h,z0),(x0,h,z0)]),'#5b525c',line=1.4,ink=IK,bev=0); M=L.clipmask(P([(x0,h,z1),(x1,h,z1),(x1,h,z0),(x0,h,z0)])); z=z0
    while z<z1:
        d=.42+.03*max(0,z-4); n=3
        for i in range(n):
            a=x0+(x1-x0)*i/n; b=x0+(x1-x0)*(i+1)/n; lw=math.exp(-((z-7.5)/3.6)**2); c=mix('#a0969c','#e6b173',.52*lw)*r.uniform(.94,1.06); k_=s.k(z+d/2); of=.5*d if i%2 else 0; q=P([(a+.012,h,z+d+of-.012),(b-.012,h,z+d+of-.012),(b-.012,h,z+of+.012),(a+.012,h,z+of+.012)]); L.shape(rnd(q,3) if z<12 else q,hz(c,z),line=1.1 if z<14 else .6,ink=(70,58,64),bev=min(3,k_*.008),bk=.5,ga=.08,clip=M)
        z+=d
kerb(-2.35,-1.42,1.6,24,4,1); kerb(2.55,3.62,1.6,11.4,5,-1)
# ── trees over the roofs behind ──
for x,y,rx,ry in((560,235,58,60),(592,300,40,52),(934,250,54,72),(905,330,44,56),(962,180,40,50)): 
    for u,v,k_ in((-.5,.25,.62),(.5,.22,.60),(0,.45,.8),(-.22,-.28,.62),(.26,-.36,.60)): crown(L,x+u*rx,y+v*ry,rx*k_*.8,ry*k_*.85,[C('#2f4a44'),C('#4a6a4c'),C('#9a9a56')],r)
# ── the market stalls down the right side ──
def bulb(x,y,k): L.glow(ell(x,y,.30*k,.30*k),.16*k,.5,(255,196,110)); L.shape(ell(x,y,.055*k,.075*k),'#ffe6a4',line=max(.8,.006*k),ink=IK,bev=0)
def stall(x0,x1,z,cols,sd,kinds):
    '''a stall facing us: posts, a sloping striped awning with scallops, stepped crates heaped with fruit and flowers'''
    q=np.random.default_rng(sd); k=s.k(z); zb=z+1.5; hc=lambda c:hz(c,z); ln=max(.9,.012*k); F=lambda u,v:p(u,v,z)
    L.shadow(P([(x0-.2,0,zb),(x1+.2,0,zb),(x1+.2,0,z-.25),(x0-.25,0,z-.25)]),0,0,.10*k,.50,SH); L.shape(P([(x0,0,zb),(x1,0,zb),(x1,2.6,zb),(x0,2.6,zb)]),hc('#5b3a2c'),line=ln,ink=IK,bev=0); L.glow(ell(*F((x0+x1)/2,1.5),.9*k,.6*k),.3*k,.30,(255,190,100))
    for x in(x0,x1): shp(P([(x-.05,2.6,zb),(x+.05,2.6,zb),(x+.05,0,zb),(x-.05,0,zb)]),hc('#6d4028'),ln,1.5,sd,90)
    n=3; w=(x1-x0)/n
    for lv,(zz,y) in enumerate(((z+1.0,1.12),(z+.55,.82),(z+.10,.52))):
        for i in range(n):
            a,b=x0+i*w+.02,x0+(i+1)*w-.02; kd=kinds[(i+lv*2+sd)%len(kinds)]; L.shape(P([(a,y,zz+.42),(b,y,zz+.42),(b,y,zz),(a,y,zz)]),hc('#5a3826'),line=ln,ink=IK,bev=0)
            if kd[0]=='#':
                for zq in(zz+.32,zz+.20,zz+.08):
                    m_n=4
                    for t in np.linspace(a+.08,b-.08,m_n): X_,Y_=p(t+q.uniform(-.02,.02),y+.05+q.uniform(0,.05),zq); R=.088*k; L.shape(ell(X_,Y_,R,R*.92),hc(C(kd)*q.uniform(.92,1.1)),line=ln*.8,ink=IK,bev=R*.45,bk=.6); L.stroke([(X_,Y_-R*.8),(X_+R*.2,Y_-R*1.15)],ln*.8,'#5b6b3a')
            else:
                for t in(a+w*.25,b-w*.25): X_,Y_=p(t,y+.02,zz+.2); sprite(L,PA+f'plants/{kd}.webp',X_,Y_+.05*k,.52*k)
            shp(P([(a,y+.05,zz),(b,y+.05,zz),(b,y-.24,zz),(a,y-.24,zz)]),hc('#a9713f')*q.uniform(.92,1.06),ln,min(2.5,.02*k),sd+i); L.stroke([p(a+.02,y-.09,zz),p(b-.02,y-.09,zz)],ln*.7,hc('#6b4228'))
    shp(P([(x0,.30,z),(x1,.30,z),(x1,.0,z),(x0,.0,z)]),hc('#7a4a30'),ln,2,sd)
    for x in(x0,x1): shp(P([(x-.045,2.12,z-.05),(x+.045,2.12,z-.05),(x+.045,0,z-.05),(x-.045,0,z-.05)]),hc('#8a5434'),ln,2,sd,90)
    ya,yb,za=2.78,2.12,z-.45; m=9; e0,e1=x0-.18,x1+.18
    for i in range(m):
        a,b=e0+(e1-e0)*i/m,e0+(e1-e0)*(i+1)/m; c=hc(cols[i%2]); L.shape(P([(a,ya,zb),(b,ya,zb),(b,yb,za),(a,yb,za)]),c,line=ln,ink=IK,bev=1.5,ga=-.10,tex=cloth(.4,i)); A,Bq=p(a,yb,za),p(b,yb,za); dp=.17*k; t=np.linspace(0,math.pi,12); L.shape([A,Bq]+[((A[0]+Bq[0])/2+(Bq[0]-A[0])/2*math.cos(v),A[1]+dp*(.42+.58*math.sin(v))) for v in t],c*.93,line=ln,ink=IK,bev=1.5)
    for x in(x0+.35,x1-.35): bulb(*F(x,1.88),k)
K_=('#d98a4a','daisy_3','#c9553f','#e2b95a','poppy_3','#8ea457','rose_3','#e8cf9a')
for a in((-.95,.75,27,('#f0e0c2','#c4685a'),3),(-.35,1.4,22.5,('#d9dedb','#6f8fae'),4),(.25,2.05,18,('#f0e0c2','#7fa070'),1),(1.0,2.95,13.6,('#f2e3c6','#c9604e'),2)): stall(*a,K_)
# ── left: a second timber house behind, then the nursery ──
XL=-2.35; ZF=3.95; ZE=13.4; WL=lambda u,v:p(XL,v,u); 
def tim(M,a,b,c,d,k=1.,sd=0,ang=90,hzv=0): L.shape(m_(M,box(a,b,c,d)),mix(TM*k,'#8d7a93',hzv),line=1.7,ink=IK,bev=2.5,bk=.55,ga=.1,tex=grain(ang,1.,sd))
def far_house(z0,z1,h):
    M=lambda u,v:p(XL-.15,v,u); L.shape(m_(M,box(z0,z1,0,h)),mix(PLA*.92,'#c9a08c',.25),line=1.4,ink=IK,bev=0,ga=.1,tex=cloth(.8,3)); L.shape([p(XL+.2,h-.15,z0-.3),p(XL+.2,h-.15,z1),p(XL-.9,h+2.3,z1),p(XL-.9,h+2.3,z0-.3)],mix('#94493c','#8d7a93',.25),line=1.5,ink=IK,bev=0,ga=.15,tex=cloth(1.2,4)); L.shape([p(XL+.2,h-.15,z0-.3),p(XL-.9,h+2.3,z0-.3),p(XL-3,h+2.3,z0-.3),p(XL-3,0,z0-.3),p(XL-.15,0,z0-.3),p(XL-.15,h-.3,z0-.3)],mix(PLA*.75,'#8d7a93',.3),line=1.4,ink=IK,bev=0)
    for yy in(3.3,4.75): L.shape([p(XL-3,yy,z0-.3),p(XL-.15 if yy<4.8 else XL-.4,yy,z0-.3),p(XL-.15,yy-.2,z0-.3),p(XL-3,yy-.2,z0-.3)],mix(TM,'#8d7a93',.25),line=1.4,ink=IK,bev=1.5)
    for u in(z0+.12,z1-.12,z0+2.6): tim(M,u-.12,u+.12,0,h,1.,3,90,.25)
    for v in(0.1,2.4,h-.2): tim(M,z0,z1,v-.08,v+.10,1.,4,0,.25)
    for u in(z0+1.1,z0+3.2):
        for v in(1.0,3.1): L.glow(m_(M,box(u,u+.9,v,v+1.)),6,.35,(255,200,120)); L.shape(m_(M,box(u,u+.9,v,v+1.)),GLOW,line=1.4,ink=IK,bev=0); L.stroke([M(u+.45,v),M(u+.45,v+1.)],1.6,IK); L.stroke([M(u,v+.5),M(u+.9,v+.5)],1.3,IK)
far_house(15.5,21,4.9)
WH=3.0; q=m_(WL,box(ZF,ZE,.13,WH)); L.shape(q,'#8d8078',line=2,ink=IK,bev=0); WM=L.clipmask(q); stones(L,lambda u,v:WL(ZF+u,.13+v),ZE-ZF,WH-.13,9,tuple(mix(c,'#e9c08c',.16) for c in STN),4,1.3,(84,70,66),1.,WM)
# the big lit window: a room behind it with shelves of plants
z0,z1,y0,y1=4.75,9.7,.82,2.52; hole=m_(WL,box(z0,z1,y0,y1)); G=Layer(W,H); L0=L; G.shape(hole,'#ffdf9c',line=0,bev=0); XB=-3.35; B_=lambda u,v:p(XB,v,u)
G.shape(m_(B_,box(3.6,14,0,4)),'#fbd592',line=0,bev=0,ga=-.10,tex=cloth(.8,2)); 
for u in np.arange(4.2,14,.42): G.stroke([B_(u,0),B_(u,4)],1.2,'#dba560',al=.6)
G.shape(P([(XB,.70,14),(XB,.70,4),(XL,.70,4),(XL,.70,14)]),'#b8753f',line=1.4,ink=IK,bev=0)
def pot_(lay,x,y,z,w,pl,col): 
    k=s.k(z); a,b=p(x,y,z); hh=.20*w/.24*k; lay.shadow(ell(a,b,w*.55*k,w*.13*k),2,1,3,.35,SH); lay.shape([(a-w*.40*k,b),(a+w*.40*k,b),(a+w*.52*k,b-hh),(a-w*.52*k,b-hh)],col,line=1.4,ink=IK,bev=3,bk=.6,ga=.2,g=(1,0)); lay.shape(rnd(rect(a-w*.60*k,b-hh-.045*w/.24*k,a+w*.60*k,b-hh+.03*w/.24*k),2),C(col)*1.08,line=1.4,ink=IK,bev=2); sprite(lay,PA+f'plants/{pl}.webp',a,b-hh*.92,w*2.3*k)
PLS=[f'{n}_{t}' for n,t in(('daisy',3),('rose',3),('peony',3),('hydrenga',3),('poppy',3),('marigold',3),('petunia',3),('snapdragon',3),('daisy',2),('rose',2))]; import os; PLS=[a for a in PLS if os.path.exists(PA+f'plants/{a}.webp')]; POT=('#b8623e','#e9dcc0','#a85a3c','#8ba274'); j=0
for y in(2.16,1.62):
    G.shape(P([(XB,y,14),(XB,y,4),(XB+.3,y,4),(XB+.3,y,14)]),'#c98a50',line=1.2,ink=IK,bev=0); G.shape(P([(XB+.3,y,14),(XB+.3,y,4),(XB+.3,y-.06,4),(XB+.3,y-.06,14)]),'#a0643a',line=1.2,ink=IK,bev=0)
    for z in np.arange(13,4.6,-.62): pot_(G,XB+.16,y,z,.20,PLS[j%len(PLS)],POT[(j*7)%4]); j+=1
G.shape(P([(XL-.62,1.0,14),(XL-.62,1.0,4),(XL-.02,1.0,4),(XL-.02,1.0,14)]),'#c98a50',line=1.3,ink=IK,bev=0)
for z in np.arange(12.2,4.7,-.80): pot_(G,XL-.30,1.0,z,.27,PLS[(j*3)%len(PLS)],POT[(j*5)%4]); j+=1
for z in(6.1,8.6): a,b=p(XL-.55,2.40,z); G.glow(ell(a,b,50,50),26,.6,(255,238,180)); G.shape(ell(a,b,7,9),'#fff3c8',line=1.3,ink=IK,bev=0)
hm=L.clipmask(hole); G.a*=hm[...,None]; L.over(G); L.shape(hole,'#ffcf80',line=0,bev=0,ga=0,al=.10)
def fr(a,b,c,d,k=1.,sd=0,ang=90): tim(WL,a,b,c,d,k,sd,ang)
for u in(z0,6.05,7.45,8.6,z1): fr(u-.055-(.05 if u==z0 else 0),u+.055+(.05 if u==z1 else 0),y0,y1,1.12,int(u*9))
fr(z0-.1,z1+.1,2.02,2.10,1.12,31,0); fr(z0-.18,z1+.18,y1,y1+.17,1.12,33,0)
L.shape(P([(XL,y0,z1+.2),(XL,y0,z0-.2),(XL+.18,y0,z0-.2),(XL+.18,y0,z1+.2)]),TM*1.4,line=1.6,ink=IK,bev=0); L.shape(P([(XL+.18,y0,z1+.2),(XL+.18,y0,z0-.2),(XL+.18,y0-.12,z0-.2),(XL+.18,y0-.12,z1+.2)]),TM*1.15,line=1.7,ink=IK,bev=2,tex=grain(0,.8,3)); L.shadow(P([(XL,y0-.12,z1),(XL,y0-.12,z0),(XL,y0-.3,z0),(XL,y0-.3,z1)]),0,0,5,.35,SH)
# its green door further along
q=m_(WL,box(10.75,12.0,.13,2.45)); tim(WL,10.6,12.15,.13,2.58,1.1,5); shp(q,'#54744c',1.6,2,5,90); L.shape(m_(WL,box(10.98,11.77,1.25,2.25)),GLOW,line=1.4,ink=IK,bev=0); L.stroke([WL(11.37,1.25),WL(11.37,2.25)],1.8,IK)
for u in(9.98,ZE-.1): fr(u-.12,u+.12,.13,WH,1.,int(u))
# the roof over it, tiles in rows, and the timber floor above
ex,ey,tx_,ty_=XL+.42,2.88,XL-.72,4.55; Rf=lambda u,t:p(ex+(tx_-ex)*t,ey+(ty_-ey)*t,u); UP=lambda u,v:p(tx_,v,u)
L.shape(m_(UP,box(5.5,ZE,ty_-.3,9)),PLA*.86,line=1.6,ink=IK,bev=0,ga=.1,tex=cloth(.8,7))
for u in(6.6,8.0,9.4,10.8,12.1,ZE-.12): tim(UP,u-.10,u+.10,ty_-.3,9,1.,int(u*3))
tim(UP,5.5,ZE,6.4,6.65,1.,9,0)
for u in(8.45,11.2): L.glow(m_(UP,box(u,u+.55,4.95,6.1)),7,.4,(255,200,120)); L.shape(m_(UP,box(u,u+.55,4.95,6.1)),GLOW,line=1.6,ink=IK,bev=0); L.stroke([UP(u+.27,4.95),UP(u+.27,6.1)],2,IK); L.stroke([UP(u,5.5),UP(u+.55,5.5)],1.7,IK)
L.shadow(m_(WL,box(ZF,ZE,WH-.55,WH)),0,4,9,.45,SH,clip=WM)
q=m_(Rf,[(ZF-.25,0),(ZE+.2,0),(ZE+.2,1),(ZF-.25,1)]); L.shape(q,'#7d3a30',line=1.8,ink=IK,bev=0); RM=L.clipmask(q); rr=np.random.default_rng(8); NR=9
for i in range(NR)[::-1]:
    t0,t1=i/NR,(i+1.18)/NR; u=ZE+.2+(.2 if i%2 else 0)
    while u>ZF-.4:
        w_=.36; a=u-w_; L.shape([Rf(u,t1),Rf(a,t1),Rf(a,t0+.03),Rf(a+w_*.2,t0-.004),Rf(u-w_*.2,t0-.004),Rf(u,t0+.03)],hz(mix('#a4513c','#c06a48',rr.uniform(0,1)),u)*rr.uniform(.92,1.04),line=1.1,ink=(74,32,30),bev=min(3,s.k(u)*.010),bk=.6,ga=.16,clip=RM); u=a
L.shape(P([(ex,ey,ZE+.2),(ex,ey,ZF-.25),(ex,ey-.13,ZF-.25),(ex,ey-.13,ZE+.2)]),TM*1.15,line=1.8,ink=IK,bev=2.5,tex=grain(0,.8,6)); L.shape(P([(ex,ey-.13,ZE),(ex,ey-.13,ZF-.25),(XL,ey-.13,ZF-.25),(XL,ey-.13,ZE)]),TM*.62,line=1.5,ink=IK,bev=0)
# front face of the nursery
FF=lambda u,v:p(u,v,ZF); q=m_(FF,box(-6,XL,0,2.62)); L.shape(q,'#7f736e',line=2,ink=IK,bev=0); FM=L.clipmask(q); stones(L,lambda u,v:FF(-4.2+u,v),4.2+XL,2.62,8,tuple(mix(c,'#7d7788',.22) for c in STN),9,1.4,(74,62,64),.98,FM)
q=m_(FF,box(-6,XL,2.62,6)); L.shape(q,PLA*.84,line=1.8,ink=IK,bev=0,tex=cloth(.8,3)); tim(FF,-6,XL,2.55,2.78,1.05,3,0)
for u in(-3.62,-3.0): tim(FF,u-.09,u+.09,2.78,5,1.,int(-u*9))
shp(m_(FF,[(-3.0,2.78),(-2.86,2.78),(XL,3.55),(XL,3.8)]),TM*1.05,1.7,2,5,45); tim(FF,XL-.24,XL,0,4,1.12,14); shp(m_(FF,box(XL-.29,XL+.03,0,.34)),'#8f8480',1.7,3,3)
L.shape([p(ex,ey-.05,ZF-.24),Rf(ZF-.24,1.2),p(tx_-.6,ty_+.4,ZF-.24),p(XL-.6,2.70,ZF-.24),p(XL,2.70,ZF-.24),p(XL,ey-.13,ZF-.24)],PLA*.70,line=1.6,ink=IK,bev=0); 
shp(m_(FF,box(-6,XL,2.55,2.78)),TM*1.05,1.7,2.5,3)
for u in(-3.62,-3.0): tim(FF,u-.09,u+.09,2.78,5,1.,int(-u*9))
shp(m_(FF,[(-3.0,2.78),(-2.86,2.78),(XL,3.55),(XL,3.8)]),TM*1.05,1.7,2,5,45); tim(FF,XL-.24,XL,0,3.6,1.12,14); shp(m_(FF,box(XL-.29,XL+.03,0,.34)),'#8f8480',1.7,3,3)
fl=[Rf(ZF-.25,0),Rf(ZF-.25,1.2)]; n_=np.array([-.10*s.k(3.7),-.16*s.k(3.7)]); shp([fl[0],fl[1],tuple(np.array(fl[1])+[-34,0]),tuple(np.array(fl[0])+[-40,6])],TM*1.1,1.9,3,8,60)
lantern(L,*p(XL+.30,2.08,4.32),.92)
vine(L,[FF(-2.98,.02),FF(-2.90,.3),FF(-2.95,.55),FF(-3.02,1.1),FF(-2.86,1.6),FF(-2.95,2.15),FF(-2.84,2.5)],size=20,seed=3,flowers=1); vine(L,[p(XL+.02,2.84,5.1),p(XL+.30,2.84,4.95),p(XL+.34,2.55,4.75),p(XL+.30,2.2,4.72),p(XL+.32,1.85,4.68)],size=18,seed=5,flowers=1)
# ── right: the flats ──
XR=3.62; Z0R,Z1R=3.2,11.2; WR=lambda u,v:p(XR,v,u); SB=C('#ecd2a4'); q=m_(WR,box(Z0R,Z1R,.13,9)); L.shape(q,SB*.80,line=2,ink=IK,bev=0); M=L.clipmask(q); stones(L,lambda u,v:WR(Z0R+u,.13+v),Z1R-Z0R,8.9,17,tuple(mix(c,'#d9a878',.10) for c in('#dfc69c','#e8d1a6','#d6bd92','#e3cba2')),14,1.05,(168,140,112),1.,M)
q=P([(XR,.13,Z1R),(XR+4,.13,Z1R),(XR+4,9,Z1R),(XR,9,Z1R)])
def ledge(y,h,out,c=1.1,z0=Z0R,z1=Z1R): L.shadow(m_(WR,box(z0,z1,y-.35,y)),0,3,6,.32,SH,clip=M); L.shape(P([(XR,y,z1),(XR,y,z0),(XR-out,y,z0),(XR-out,y,z1)]),SB*.66,line=1.3,ink=IK,bev=0); L.shape(P([(XR-out,y+h,z1),(XR-out,y+h,z0),(XR-out,y,z0),(XR-out,y,z1)]),SB*c,line=1.6,ink=IK,bev=2.5,tex=cloth(.5,3))
def awin(c,w,y,sp,door=False,box_=True):
    A=lambda r:[(c+r*math.cos(t),sp+r*1.0*math.sin(t)) for t in np.linspace(0,math.pi,34)]; k=s.k(c); fw=.15
    L.shadow(m_(WR,A(w+fw)+[(c-w-fw,y),(c+w+fw,y)]),-3,4,6,.3,SH,clip=M); L.shape(m_(WR,A(w+fw)+[(c-w-fw,y),(c+w+fw,y)]),SB*1.13,line=1.7,ink=IK,bev=3,tex=cloth(.5,2)); hole=m_(WR,A(w)+[(c-w,y),(c+w,y)]); L.glow(hole,10,.45,(255,204,124)); L.shape(hole,'#ffdb92',line=1.6,ink=IK,bev=0,ga=-.14)
    if door:
        shp(m_(WR,box(c-w,c+w,y,sp-.02)),'#8a5230',1.6,2,6,90)
        for sg in(-1,1): a,b=sorted((c+sg*.06,c+sg*(w-.10))); L.shape(m_(WR,[(a,y+.95),(b,y+.95),(b,sp-.22),((a+b)/2,sp-.10),(a,sp-.22)]),'#ffdf9c',line=1.6,ink=IK,bev=0); shp(m_(WR,box(a,b,y+.15,y+.75)),'#9c6038',1.3,2.5,3)
        L.stroke([WR(c,y),WR(c,sp)],2,IK); tim(WR,c-w,c+w,sp-.05,sp+.06,1.2,4,0); [L.stroke([WR(c+w*.3*math.cos(a),sp+w*.3*math.sin(a)),WR(c+w*math.cos(a),sp+w*math.sin(a))],2.2,IK) for a in(.63,1.26,1.88,2.51)]; L.stroke(m_(WR,A(w*.3)),2.2,IK)
        L.shape(ell(*WR(c-.05,y+1.05),2.6,2.6),'#efc56a',line=1.1,ink=IK,bev=1)
    else: window(L,WR,c,w,y,sp,k*.72,3,'#8a5230',2,(y+(sp-y)*.5,))
    a,b=WR(c,sp+w+fw); shp(m_(WR,[(c-.10,sp+w-.03),(c+.10,sp+w-.03),(c+.14,sp+w+.27),(c-.14,sp+w+.27)]),SB*1.18,1.6,3,4)
def flowerbox(c,w,y,sd):
    o=.24; r=np.random.default_rng(sd); L.shape(P([(XR-o,y,c+w),(XR-o,y,c-w),(XR-o,y-.22,c-w),(XR-o,y-.22,c+w)]),'#8a5230',line=1.5,ink=IK,bev=2,tex=grain(0,.8,3)); L.shape(P([(XR,y,c-w),(XR-o,y,c-w),(XR-o,y-.22,c-w),(XR,y-.22,c-w)]),'#6b3e26',line=1.5,ink=IK,bev=1)
    bush(P([(XR-.12,y,z) for z in np.linspace(c+w,c-w,7)]),.20*s.k(c),sd,('#f6e6d8','#e79aa0'))
def bush(pts,R,sd,fl=(),nf=9):                                                         # a clipped bush: overlapping round masses with drawn leaf clumps and small flowers
    r=np.random.default_rng(sd)
    for x,y in pts: crown(L,x,y-R*.55,R*1.05,R*.95,[C('#33553a'),C('#4f7a46'),C('#93ab5c')],r)
    for i in range(nf if fl else 0): x,y=pts[int(r.integers(len(pts)))]; flower(L,x+r.normal(0,R*.45),y-R*.6+r.normal(0,R*.38),max(3.2,R*.17),i,fl[i%len(fl)])
awin(9.95,.36,1.35,2.35); flowerbox(9.95,.42,1.30,2); awin(5.35,.50,1.30,2.45); flowerbox(5.35,.60,1.22,3)
ledge(3.42,.22,.22); 
for c in(5.0,7.0,8.6,10.2): awin(c,.40,3.95,5.05)
# balconies in wrought iron
def balcony(a,b,y,sd):
    o=.62; h=.80
    for z in(a+.15,b-.15): s.box(L,XR-o*.72,XR,y-.34,y-.16,z-.09,z+.09,SB*.95,3,0)
    L.shape(P([(XR,y-.16,b),(XR,y-.16,a),(XR-o,y-.16,a),(XR-o,y-.16,b)]),SB*.60,line=1.4,ink=IK,bev=0); L.shape(P([(XR-o,y,b),(XR-o,y,a),(XR-o,y-.16,a),(XR-o,y-.16,b)]),SB*1.05,line=1.6,ink=IK,bev=2); L.shape(P([(XR,y,a),(XR-o,y,a),(XR-o,y-.16,a),(XR,y-.16,a)]),SB*.85,line=1.5,ink=IK,bev=1)
    F=lambda z,v:p(XR-o,y+v,z); S_=lambda x,v:p(x,y+v,a); bush([F(z,.02) for z in np.linspace(b-.2,a+.2,6)],.17*s.k((a+b)/2),sd,('#f6e6d8','#e79aa0'),8)
    for z in np.linspace(b,a,int((b-a)/.15)): L.stroke([F(z,0),F(z,h)],2.6,IR*.8); 
    for i,z in enumerate(np.linspace(b,a,int((b-a)/.15))[:-1]): L.stroke(ell(*F(z-.075,h*.72),.055*s.k(z)*.6,.055*s.k(z)),1.7,IR*.9,True) if i%2==0 else None
    for x in np.linspace(XR,XR-o,5): L.stroke([S_(x,0),S_(x,h)],2.4,IR*.8)
    for v in(.06,h*.88,h): L.stroke([S_(XR,v),F(a,v),F(b,v)],3.2 if v==h else 2.4,IR*.8)
balcony(9.55,10.85,3.72,4); balcony(6.35,9.15,3.72,5); balcony(4.2,5.75,3.72,6)
for z in(): shp(P([(XR,3.42,z),(XR-.17,3.42,z),(XR-.17,3.30,z),(XR,3.10,z)]),SB,1.2,1.5)
awin(7.75,.55,.52,2.35,True); lantern(L,*p(XR-.16,2.16,8.86),.56,sg=1); lantern(L,*p(XR-.16,2.16,6.62),.76,sg=1); lantern(L,*p(XR-.24,2.2,4.62),1.0) if 0 else None
# steps, posts, railings and the front hedge
for i in(0,1,2): a,b=XR-.75+.25*i,.13+.13*(i+1); L.shape(P([(a,b,8.42),(XR,b,8.42),(XR,b,7.08),(a,b,7.08)]),SB*1.02,line=1.5,ink=IK,bev=1); L.shape(P([(a,b,8.42),(a,b,7.08),(a,b-.13,7.08),(a,b-.13,8.42)]),SB*.80,line=1.5,ink=IK,bev=1); L.shape(P([(a,b,7.08),(XR,b,7.08),(XR,b-.13,7.08),(a,b-.13,7.08)]),SB*.92,line=1.5,ink=IK,bev=1)
bush(P([(XR-.32,.22,z) for z in np.linspace(6.6,3.5,8)]),.42*s.k(5.4),7,('#d77f7f','#f0c0a0','#f6e6d8'),26); bush(P([(XR-.30,.22,z) for z in np.linspace(11,9.2,5)]),.36*s.k(9.8),8,('#d77f7f','#f6e6d8'),9)
def rail(a,b,X_):
    for z in np.arange(b,a,-.145): x,y=p(X_,1.02,z); L.stroke([p(X_,.16,z),(x,y)],2.8 if z<8 else 1.9,IR*.8); L.shape([(x-3,y),(x,y-9*s.k(z)/170),(x+3,y)],IR,line=1,ink=IK,bev=0)
    for v in(.26,.90): L.stroke([p(X_,v,b),p(X_,v,a)],3.4,IR*.85)
def pier(z,X_,h,pl=True):
    s.box(L,X_-.21,X_+.21,.13,.30,z-.21,z+.21,SB*.95,int(z)+2,0); s.box(L,X_-.17,X_+.17,.30,h,z-.17,z+.17,SB*1.04,int(z),0); s.box(L,X_-.22,X_+.22,h,h+.09,z-.22,z+.22,SB*1.14,int(z)+1,0,top=1.15)
    if pl:
        a,b=p(X_,h+.09,z); k=s.k(z); L.shape([(a-.10*k,b),(a+.10*k,b),(a+.17*k,b-.16*k),(a-.17*k,b-.16*k)],SB*1.1,line=1.6,ink=IK,bev=3,bk=.6); bush([(a-.11*k,b-.20*k),(a+.12*k,b-.20*k),(a,b-.36*k)],.17*k,int(z*3),('#f8efe0',),7)
XP=2.98; rail(9.1,11.1,XP); pier(8.85,XP,1.10); rail(3.0,6.45,XP); pier(6.68,XP,1.10)
pier(4.62,XP,1.10)
for i,(x,z,w,c) in enumerate(((2.30,11.6,.36,'#8a95a0'),(1.86,12.2,.32,'#a85a3c'))): pot_(L,x,.13 if x>2.55 else 0,z,w,PLS[i+2],c)
# ── on the pavement by the window ──
def trough(z0,z1,x,sd): s.box(L,x-.17,x+.17,.13,.40,z0,z1,'#8f5a38',sd,0); bush(P([(x,.42,z) for z in np.linspace(z1-.1,z0+.1,6)]),.21*s.k((z0+z1)/2),sd,('#f8efe0','#c9a0d8'),12)
trough(8.6,9.6,-2.05,3); trough(5.6,6.7,-2.05,4)
for x,z,w,pl,c in((-2.08,7.6,.34,'peony_3','#e9dcc0'),): pot_(L,x,.13,z,w,pl if os.path.exists(PA+f'plants/{pl}.webp') else PLS[0],c)
# ── light on the ground ──
FLR=L.clipmask(P([(-2.35,0,16),(3.0,0,16),(3.0,0,1.6),(-2.35,0,1.6)])); L.glow(P([(-2.2,.1,9.8),(-.6,0,9.4),(-.4,0,4.4),(-2.2,.1,4.7)]),30,.30,(255,190,104),clip=FLR); L.glow(P([(1.2,0,9),(2.8,0,9),(2.8,0,6.6),(1.0,0,6.6)]),26,.26,(255,190,104),clip=FLR)
finish(L,(W*.52,300),warm=.12,bloom=.22,vig=.34)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/street.png',A_)
if S==2: cv2.imwrite(PA+'homes/street.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,88])
