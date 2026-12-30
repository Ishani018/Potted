"""The town from above: the same nursery, pet shop, florist, market, flats and home that you walk into. Everything stands on one ground plan: u runs up the street, v across it, h up."""
import space,house_out; from house_out import *
import os,json; import decor as DC
W,H=2048,1290; space.W=house_out.W=W; space.H=house_out.H=H; L=Layer(W,H); IK=(44,26,20); SH=(36,24,42); IR=C('#40363a'); PA='/Users/ishani/Desktop/Projects/potted/assets/'
K=21.; X0,Y0=592,836; I=lambda u,v,h=0:(X0+.9*K*(u+v),Y0+.45*K*(v-u)-.93*K*h); PP=lambda q:[I(*a) for a in q]; box=lambda a,b,c,d:[(a,d),(b,d),(b,c),(a,c)]
TM=C('#7d4a2c'); PLA=C('#ecd8b0'); GLOW='#ffd27a'; SB=C('#ecd2a4'); r=np.random.default_rng(4); T_=[]
def shp(q,c,ln=1.3,bev=1.5,sd=0,ang=0,ga=.10,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=ga,tex=grain(ang,.7,sd),**k)
def job(u,v,f): I(u,v)[1]>345 and T_.append((v-u,f))                                                  # things nearer to us are drawn later
# ── the ground: lawns, then streets of cobbles and flagged pavements ──
SKY=150; outside(L,hor=SKY,castle=(1120,.80),seed=5,top='#4f6fb0',mood=.95); LM=[]
gr=list(smooth([(x,318+14*math.sin(x*.011)+8*math.sin(x*.031)) for x in np.linspace(-20,W+20,40)],False,4))+[(W+20,H+5),(-20,H+5)]; L.shape(gr,'#7f9a5c',line=0,bev=0,tex=cloth(.45,3)); GM=L.clipmask(gr)
for _ in range(900):
    x,y=r.uniform(0,W),r.uniform(340,H); c=mix('#6d8a4e','#9db56c',r.uniform()); [L.stroke([(x+d,y),(x+d*1.7,y-r.uniform(4,7))],1.4,c) for d in(-2.5,0,2.5)]
def paved(u0,u1,v0,v1,su,sv,cols,base,sd,curb=None,lit=()):
    q=PP([(u0,v0),(u1,v0),(u1,v1),(u0,v1)]); L.shape(q,base,line=0,bev=0,tex=cloth(1.1,sd),clip=GM); M=L.clipmask(q)*GM; r=np.random.default_rng(sd); glow=lambda a,b:min(.55,.55*sum(math.exp(-((a-x)/rx)**2-((b-y)/(rx*.55))**2) for x,y,rx in lit))
    for x,y,rx in lit:
        for k in(1.25,1.,.75,.5): L.shape(ell(x,y,rx*k,rx*.55*k),'#e7ae6c',line=0,bev=0,al=.13,clip=M)
    along=su>sv; v=v0
    while v<v1-.02:
        u=u0-r.uniform(0,su); ve=min(v+sv*r.uniform(.92,1.08),v1)
        while u<u1:
            un=u+su*r.uniform(.72,1.3); a,b=I((u+un)/2,(v+ve)/2); keep=.5+.5*math.sin(u*.55+1.3*sd)*math.cos(v*.8+u*.21)
            if -40<a<W+40 and -30<b<H+30 and r.uniform()<.30+.55*keep:
                g=.09; c=mix(mix(*cols,r.uniform()),'#e7ae6c',glow(a,b))*r.uniform(.985,1.03); L.shape(rnd(PP([(u+g,v+g),(un-g,v+g),(un-g,ve-g),(u+g,ve-g)]),4.5),c,line=0,bev=.8,bk=.25,ga=.04,clip=M)
            u=un
        v=ve
LAMPS=[(-14.5,11.4),(-3,2.6),(9.5,2.6),(21,2.6),(31.5,2.6),(45,2.6),(13.8,11.4),(27.5,11.4),(40,11.4),(13.6,24),(-24,2.6),(-26,11.4),(56,2.6),(51,11.4),(13.6,36),(13.6,48),(22,40),(-3.5,33.5),(5.2,41.5)]
LIT=[(*I(u,v),62) for u,v in LAMPS]+[(*I(u,1.4),70) for u in(3,8,12,17,22,27)]+[(*I(u,7),64) for u in(3,8,13,18,23,28,33,38)]+[(*I(20,21),70)]
paved(-42,82,2.2,11,2.0,1.1,('#958b98','#a49aa3'),'#887e8b',1,lit=LIT); paved(14.6,21,11,66,1.1,2.0,('#958b98','#a49aa3'),'#887e8b',2,lit=LIT); paved(29.6,33,-58,2.2,1.1,2.0,('#958b98','#a49aa3'),'#887e8b',3,lit=LIT)
def pavement(u0,u1,v0,v1,sd):
    h=.18; q=PP([(u0,v0,h),(u1,v0,h),(u1,v1,h),(u0,v1,h)]); L.shape(PP([(u0,v1,h),(u1,v1,h),(u1,v1,0),(u0,v1,0)]),'#6f6570',line=1,ink=IK,bev=0,clip=GM); L.shape(PP([(u0,v0,h),(u0,v1,h),(u0,v1,0),(u0,v0,0)]),'#7a6f78',line=1,ink=IK,bev=0,clip=GM); L.shape(q,'#a89c9f',line=1.1,ink=IK,bev=0,clip=GM); M=L.clipmask(q)*GM; r=np.random.default_rng(sd); nv=max(1,round((v1-v0)/1.1)); nu=max(1,round((u1-u0)/1.7)) if u1-u0>3 else max(1,round((u1-u0)/1.1)); nv=nv if u1-u0>3 else max(2,round((v1-v0)/1.7))
    for j in range(nv):
        for i in range(nu+1):
            a,b=u0+(i-(.5 if j%2 else 0))*(u1-u0)/nu,v0+j*(v1-v0)/nv; x,y=I(a,b)
            if not(-40<x<W+40 and -30<y<H+30): continue
            lw=sum(math.exp(-((x-X)/R)**2-((y-Y)/(R*.55))**2) for X,Y,R in LIT); L.shape(PP([(a+.03,b+.03,h),(a+(u1-u0)/nu-.03,b+.03,h),(a+(u1-u0)/nu-.03,b+(v1-v0)/nv-.03,h),(a+.03,b+(v1-v0)/nv-.03,h)]),mix(mix('#b3a7a8','#c3b6b2',r.uniform()),'#ecbb7c',min(.6,.55*lw)),line=.7,ink=(142,128,132),bev=.8,ga=.04,clip=M)
pavement(-42,29.6,0,2.2,1); pavement(33,82,0,2.2,2); pavement(-42,14.6,11,12.6,3); pavement(21,82,11,12.6,4); pavement(13.2,14.6,12.6,66,5); pavement(21,22.4,12.6,66,6)
# ── parts ──
def tiles(R,nu,nt,c0,c1,sd,seam=.18):                                                 # a roof slope covered in rows of tiles; R(a,t) with a,t in 0..1
    q=[R(0,0),R(1,0),R(1,1),R(0,1)]; L.shape(q,C(c0)*.6,line=1.5,ink=IK,bev=0); M=L.clipmask(q); r=np.random.default_rng(sd)
    for j in range(nt)[::-1]:
        t0,t1=j/nt,(j+1.15)/nt
        for i in range(-1,nu+1): a=(i+(.5 if j%2 else 0))/nu; b=a+1/nu; d=1/nu*.2; L.shape([R(a,t1),R(b,t1),R(b,t0+.03),R(b-d,t0),R(a+d,t0),R(a,t0+.03)],mix(c0,c1,r.uniform())*r.uniform(.94,1.04),line=.75,ink=C(c0)*.42,bev=1.1,bk=.5,ga=.12,clip=M)
    L.stroke(q,1.6,IK,True); L.stroke([R(0,1),R(1,1)],3.6,IK); L.stroke([R(0,1),R(1,1)],2.2,C(c1)*1.12)
_fl=flower
def flower(L,x,y,r,seed=0,col='#fff8ea',heart='#f0b43c',n=5):
    if r>7: return _fl(L,x,y,r,seed,col,heart,n)
    c=C(col); L.shape(ell(x,y+.4,r*1.12,r*1.05,0,14),c*.55,line=0,bev=0,ga=0)                 # tiny blooms: clean petals, no ink inside
    for i in range(5): a=seed+i*1.2566; L.shape(ell(x+math.cos(a)*r*.5,y+math.sin(a)*r*.46,r*.46,r*.42,0,10),c,line=0,bev=0,ga=0)
    L.shape(ell(x,y,r*.28,r*.26,0,8),heart,line=0,bev=0,ga=0)
def bush(x,y,R,sd,fl=(),nf=5,c=('#35573a','#527d47','#98ae5e')):
    r=np.random.default_rng(sd); crown(L,x,y-R*.5,R*1.05,R*.95,[C(a) for a in c],r)
    for i in range(nf if fl else 0): flower(L,x+r.normal(0,R*.4),y-R*.6+r.normal(0,R*.35),max(2.4,R*.2),i,fl[i%len(fl)])
def win(M,c,y,w,h,sh=None,fb=True,sd=0,arch=False,k=1.):
    q=[M(c-w/2,y),M(c-w/2,y+h)]+([M(c+w/2*math.cos(t),y+h+w/2*math.sin(t)) for t in np.linspace(math.pi,0,12)] if arch else [])+[M(c+w/2,y+h),M(c+w/2,y)]; LM.append((*M(c,y+h/2),26*w,.75)); L.shape(q,GLOW,line=1.6,ink=IK,bev=0,ga=-.12); L.stroke([M(c,y),M(c,y+h+(w/2 if arch else 0))],1.4,TM*.8); L.stroke([M(c-w/2,y+h*.55),M(c+w/2,y+h*.55)],1.2,TM*.8); L.stroke(q,2.4,IK,True); L.stroke(q,1.3,TM*1.25 if not arch else SB*1.1,True)
    if sh:
        for sg in(-1,1): a,b=sorted((c+sg*(w/2+.06),c+sg*(w/2+.42))); q=[M(a,y-.05),M(a,y+h+.05),M(b,y+h+.05),M(b,y-.05)]; shp(q,sh,1.1,1,3); [L.stroke([M(a+.06,y+h*t),M(b-.06,y+h*t)],.8,C(sh)*.6) for t in(.2,.4,.6,.8)]
    if fb:
        a,b=M(c-w/2-.1,y-.05),M(c+w/2+.1,y-.05); shp([a,b,M(c+w/2+.1,y-.32),M(c-w/2-.1,y-.32)],TM*1.2,1.1,1); r=np.random.default_rng(sd)
        for i in range(4): t=(i+.5)/4; x,y_=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; bush(x,y_+1,4.6*k,sd+i); flower(L,x+r.uniform(-2,2),y_-3+r.uniform(-1,1),2.6*k,i,('#f8ecdc','#e58f92','#f8ecdc')[i%3])
def beamM(M,a,b,c,d,k=1.,sd=0,ang=90): shp([M(a,d),M(b,d),M(b,c),M(a,c)],TM*k,1.1,1.2,sd,ang)
def chimney(u,v,h0,h1,w=.55):
    f=lambda a,b,c,d,col:shp(PP(a and [a,b,c,d]),col,1.3,1,3); a,b=u-w,v+w; shp(PP([(a,v-w,h1),(a,b,h1),(a,b,h0),(a,v-w,h0+.3)]),'#94553f',1.4,1); shp(PP([(a,b,h1),(u+w,b,h1),(u+w,b,h0+.2),(a,b,h0)]),'#b06c50',1.4,1); w2=w+.12; a2,b2=u-w2,v+w2; shp(PP([(a2,v-w2,h1+.22),(a2,b2,h1+.22),(a2,b2,h1),(a2,v-w2,h1)]),'#a8978a',1.3,1); shp(PP([(a2,b2,h1+.22),(u+w2,b2,h1+.22),(u+w2,b2,h1),(a2,b2,h1)]),'#c3b09a',1.3,1); L.shape(PP([(a2,v-w2,h1+.22),(u+w2,v-w2,h1+.22),(u+w2,b2,h1+.22),(a2,b2,h1+.22)]),'#d8c7ae',line=1.3,ink=IK,bev=0); L.shape(PP([(u-w*.5,v-w*.5,h1+.22),(u+w*.5,v-w*.5,h1+.22),(u+w*.5,v+w*.5,h1+.22),(u-w*.5,v+w*.5,h1+.22)]),'#4a342c',line=1.1,ink=IK,bev=0)
def bldg(u0,u1,v0,v1,h,wall,roof,ridge='u',rise=None,timber=True,stone=False,gab=True,ov=.45):
    """walls, timbers and a tiled gable roof. Returns the two walls we see: F (long) and G (gable end), each mapping (metres along, height)"""
    ln,dp=(u1-u0,v1-v0) if ridge=='u' else (v1-v0,u1-u0); rise=rise or dp*.42; F=(lambda a,y:I(u0+a,v1,y)) if ridge=='u' else (lambda a,y:I(u0,v0+a,y)); G=(lambda b,y:I(u0,v0+b,y)) if ridge=='u' else (lambda b,y:I(u0+b,v1,y)); wl=C(wall)
    L.shadow(PP([(u0,v0,0),(u1,v0,0),(u1,v1+.5,0),(u0-.7,v1+.6,0),(u0-.7,v0,0)]),0,2,8,.48,SH); kf,kg=(1.,.84) if ridge=='u' else (.90,1.)
    g=[G(0,0),G(0,h),G(dp/2,h+rise),G(dp,h),G(dp,0)]; L.shape(g,wl*kg,line=1.7,ink=IK,bev=0,ga=.10,tex=cloth(.7,int(abs(u0)))); f=[F(0,0),F(0,h),F(ln,h),F(ln,0)]; L.shape(f,wl*kf,line=1.7,ink=IK,bev=0,ga=.10,tex=cloth(.7,int(abs(u0))+1))
    if stone:
        for M,wd,fm,kk in((F,ln,f,kf),(G,dp,g,kg)): m=L.clipmask(fm); stones(L,lambda a,b,M=M:M(a,b),wd,h if M is F else h+rise,int((h if M is F else h+rise)/.62),tuple(wl*q_ for q_ in(.97,1.02,.93)),int(abs(u0)*3)+2,.7,tuple(wl*.62),kk,m)
    return F,G,ln,dp,rise,ov,h
def roof_(b,u0,u1,v0,v1,roof,ridge,sd,trim=TM):
    F,G,ln,dp,rise,ov,h=b; dr=rise/(dp/2)*ov
    if ridge=='u': R=lambda a,t:I(u0-ov+a*(ln+2*ov),v1+ov-t*(dp/2+ov),h-dr+t*(rise+dr)); g0=[I(u0-ov,v1+ov,h-dr),I(u0-ov,(v0+v1)/2,h+rise),I(u0-ov,v0-ov,h-dr)]
    else: R=lambda a,t:I(u0-ov+t*(dp/2+ov),v0-ov+a*(ln+2*ov),h-dr+t*(rise+dr)); g0=[I(u0-ov,v1+ov,h-dr),I((u0+u1)/2,v1+ov,h+rise),I(u1+ov,v1+ov,h-dr)]
    L.shadow([F(0,h),F(ln,h),F(ln,h-.5),F(0,h-.5)],0,2,3,.42,SH); tiles(R,max(6,int(ln/.62)),max(5,int((dp/2+ov)*1.25/.62)),*roof,sd)
    for a,b_ in((g0[0],g0[1]),(g0[1],g0[2])): a,b_=np.array(a),np.array(b_); d=np.array([0,.34*K]); shp([a,b_,b_+d,a+d],C(trim)*1.05,1.5,1.5,4,30)
    return R
RED=('#a04a3a','#bb614a'); BLU=('#46587a','#5d7196'); BRN=('#8a5240','#a3674c')
def timbered(b,rows,cols_f,cols_g):
    F,G,ln,dp,rise,ov,h=b
    for M,wd,cs in((F,ln,cols_f),(G,dp,cols_g)):
        for y in rows: beamM(M,0,wd,y-.11,y+.11,.95,int(y*3),0)
        for c in cs: beamM(M,max(0,c-.11),min(wd,c+.11),0,h,1.,int(c*5))
    a,b_=G(dp/2-.11,h),G(dp/2+.11,h); beamM(G,dp/2-.11,dp/2+.11,h,h+rise-.3,1.); beamM(G,dp*.2,dp*.8,h+rise*.42-.1,h+rise*.42+.1,1.,3,0)
def tree(u,v,R,sd,c=('#33533c','#4c7446','#8fa559')):
    def f():
        q=np.random.default_rng(sd); x,y=I(u,v); L.shadow(ell(x+4,y,R*.95,R*.42),0,2,6,.42,SH); shp([(x-R*.10,y),(x+R*.10,y),(x+R*.07,y-R*.8),(x-R*.07,y-R*.8)],'#6b4530',1.3,1.5,sd,90)
        for a,b,k_ in((-.5,-.65,.66),(.5,-.68,.64),(0,-.5,.7),(-.25,-1.2,.66),(.28,-1.28,.62),(0,-1.6,.5)): crown(L,x+a*R,y+b*R,R*k_*.86,R*k_*.78,[C(z) for z in c],q)
    job(u,v,f)
def lamp(u,v):
    def f():
        x,y=I(u,v,.18); hh=3.2*K*.93; L.shadow(ell(x+3,y,9,4),0,1,3,.4,SH); shp([(x-4,y),(x+4,y),(x+2.6,y-9),(x-2.6,y-9)],IR,1.2,1); L.stroke([(x,y-8),(x,y-hh+16)],5,IK); L.stroke([(x-.4,y-8),(x-.4,y-hh+16)],2.6,IR*1.5); t=y-hh; LM.extend([(x,t+8,46,1.),(x,y,95,.95)]); L.shape([(x-6.5,t+2),(x+6.5,t+2),(x+4.6,t+16),(x-4.6,t+16)],'#ffe19a',line=1.4,ink=IK,bev=2); L.stroke([(x,t+2),(x,t+16)],1.1,IK); shp([(x-8.5,t+2),(x+8.5,t+2),(x,t-7)],IR,1.3,1)
    job(u,v,f)
def fence(pts,c='#8a5a3a',h=.95):
    pts=[q for a,b in zip(pts,pts[1:]) for q in [(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t) for t in np.linspace(0,1,max(2,round(math.hypot(b[0]-a[0],b[1]-a[1])/2.1)+1))]]
    for (u0,v0),(u1,v1) in zip(pts,pts[1:]):
        def f(u0=u0,v0=v0,u1=u1,v1=v1):
            n=int(math.hypot(u1-u0,v1-v0)/.42); 
            for t in(.35,.72): L.stroke([I(u0,v0,h*t),I(u1,v1,h*t)],2.6,IK); L.stroke([I(u0,v0,h*t),I(u1,v1,h*t)],1.5,C(c)*1.05)
            for i in range(n+1): x,y=I(u0+(u1-u0)*i/n,v0+(v1-v0)*i/n); L.shape([(x-2.6,y),(x-2.6,y-h*K*.8),(x,y-h*K),(x+2.6,y-h*K*.8),(x+2.6,y)],C(c)*(1.1 if i%2 else 1.),line=1,ink=IK,bev=1)
        job((u0+u1)/2,(v0+v1)/2,f)
def pot(u,v,w,pl,c='#b8623e',h=0):
    def f():
        x,y=I(u,v,h or .18); k=w*K; L.shadow(ell(x+2,y,k*.5,k*.2),0,1,2,.42,SH); L.shape([(x-k*.32,y),(x+k*.32,y),(x+k*.46,y-k*.62),(x-k*.46,y-k*.62)],c,line=1.2,ink=IK,bev=2,ga=.2,g=(1,0)); sprite(L,PA+f'plants/{pl}.webp',x,y-k*.50,k*2.0)
    job(u,v,f)
# ── a shop: a green front with a deep lit window, plants or animals inside ──
def shopfront(F,a0,a1,h,col,door,items,sd,awn=None):
    col=C(col); shp([F(a0,.0),F(a0,h),F(a1,h),F(a1,.0)],col,1.6,1.5,sd); da,db=(a1-1.25,a1-.25) if door=='r' else (a0+.25,a0+1.25); wa,wb=(a0+.2,da-.2) if door=='r' else (db+.2,a1-.2); y0,y1=.62,h-.42
    q=[F(wa,y0),F(wa,y1),F(wb,y1),F(wb,y0)]; [LM.append((*F(wa+(wb-wa)*t,(y0+y1)/2),62,.95)) for t in(.1,.37,.63,.9)]; [LM.append((F(wa+(wb-wa)*t,0)[0],F(wa+(wb-wa)*t,0)[1]+16,70,.75)) for t in(.1,.37,.63,.9)]; L.shape(q,'#ffdb92',line=1.6,ink=IK,bev=0,ga=-.10); m=L.clipmask(q); G_=Layer(W,H)
    for y in(y0+.02,(y0+y1)/2+.12):
        G_.stroke([F(wa,y),F(wb,y)],2.4,'#a8693c'); n=max(3,int((wb-wa)/.78))
        for i in range(n): x,yy=F(wa+(i+.5)*(wb-wa)/n,y); it=items[(i*3+int(y*5)+sd)%len(items)]; w_=K*.62; it.startswith('/') and sprite(G_,it,x,yy,w_*1.15) or (not it.startswith('/')) and (G_.shape([(x-w_*.17,yy),(x+w_*.17,yy),(x+w_*.24,yy-w_*.32),(x-w_*.24,yy-w_*.32)],('#b8623e','#efe2c4','#8ba274')[i%3],line=1,ink=IK,bev=1),sprite(G_,PA+f'plants/{it}.webp',x,yy-w_*.24,w_*1.05))
    G_.a*=m[...,None]; L.over(G_); n=max(2,int((wb-wa)/1.5))
    for i in range(n+1): x=wa+(wb-wa)*i/n; L.stroke([F(x,y0),F(x,y1)],3.6,IK); L.stroke([F(x,y0),F(x,y1)],2.2,col*1.15)
    L.stroke(q,3.6,IK,True); L.stroke(q,2.2,col*1.18,True); shp([F(da,0),F(da,h-.42),F(db,h-.42),F(db,0)],col*1.12,1.4,1.5,sd,90); q=[F(da+.18,.9),F(da+.18,h-.62),F(db-.18,h-.62),F(db-.18,.9)]; L.shape(q,GLOW,line=1.3,ink=IK,bev=0); shp([F(a0-.08,h),F(a0-.08,h+.22),F(a1+.08,h+.22),F(a1+.08,h)],col*.88,1.4,1.5,sd)
def sign(u,v,h,draw,col='#7f9a68'):
    def f():
        x,y=I(u,v,h); L.stroke([(x-20,y-19),(x+13,y-19)],4,IK); L.stroke([(x-20,y-19),(x+13,y-19)],2,IR*1.4); L.shadow(rect(x-13,y-13,x+13,y+17),2,3,3,.4,SH); shp(rnd(rect(x-13,y-14,x+13,y+16),4),'#f4e6ca',1.6,2); draw(x,y)
    job(u,v+.6,f)
PL=[a for a in('daisy_3','rose_3','peony_3','hydrenga_3','poppy_3','marigold_3','snapdragon_3','daisy_2','rose_2') if os.path.exists(PA+f'plants/{a}.webp')]
FLW=('#f8ecdc','#e58f92','#f2c56a')
STN=C('#c3b295')
def ivyup(M,pts,k=.42,sd=0): DC.ivy(L,[M(*p) for p in pts],k,sd,26)
def awning(F,a0,a1,h,d,cols,n=10):
    """a striped cloth over a shop window, sloping out over the pavement"""
    o=(F(0,0)[0]-F(0,0)[0],0); dx,dy=I(0,d)[0]-I(0,0)[0],I(0,d)[1]-I(0,0)[1]; T=lambda t,s_:(F(a0+(a1-a0)*t,h)[0]+dx*s_,F(a0+(a1-a0)*t,h)[1]+dy*s_+.18*K*s_); L.shadow([T(0,1),T(1,1),(T(1,1)[0],T(1,1)[1]+14),(T(0,1)[0],T(0,1)[1]+14)],0,3,5,.32,SH)
    for i in range(n):
        c=C(cols[i%2]); p,q=T(i/n,1),T((i+1)/n,1); L.shape([T(i/n,0),T((i+1)/n,0),q,p],c,line=1.1,ink=IK,bev=1,ga=-.06); L.shape([p,q]+[((p[0]+q[0])/2+(p[0]-q[0])/-2*math.cos(v),(p[1]+q[1])/2+(q[1]-p[1])/2*math.cos(v)+3+4*math.sin(v)) for v in np.linspace(0,math.pi,8)],c*.9,line=1.1,ink=IK,bev=1)
def nursery():
    # as on the front picture: grey-gold stone, dark timber round a wall of lit glass, red tiles, ivy, a glass roof light
    u0,u1,v0,v1=0,12.6,-7.6,0; b=bldg(u0,u1,v0,v1,5.6,STN,RED,stone=True); F,G,ln,dp,rise,ov,h=b; [beamM(M,0,w_,y-.13,y+.13,.8,3,0) for M,w_ in((F,ln),(G,dp)) for y in(3.05,5.45)]; [beamM(F,c-.14,c+.14,3.05,5.45,.85,int(c)) for c in(.14,4.2,8.4,12.46)]; [beamM(M,c-.16,c+.16,0,h,.8,int(c)) for M,c in((F,.16),(F,12.44),(G,.16),(G,7.44))]
    shopfront(F,.5,12.1,2.85,'#6b4128','r',PL,1)
    for c in(2.1,6.3,10.5): win(F,c,3.75,1.35,1.15,'#4f7a4a',True,int(c))
    for c in(1.9,5.7): win(G,c,3.7,1.1,1.1,None,True,int(c)+5); win(G,c,1.0,1.2,1.25,None,True,3)
    win(G,3.8,6.35,.8,.8,None,False,arch=True); R=roof_(b,u0,u1,v0,v1,RED,'u',1); chimney(1.9,-5.2,6.6,9.4)
    for i in range(3):                                                                    # a greenhouse light let into the roof
        a0,a1=.36+i*.13,.36+i*.13+.115; q=[R(a0,.22),R(a1,.22),R(a1,.74),R(a0,.74)]; L.shape(q,'#ffe2a0',line=2.4,ink=IK,bev=0,ga=-.1); L.stroke(q,2,'#4f7a4a',True); L.stroke([R((a0+a1)/2,.22),R((a0+a1)/2,.74)],1.4,'#4f7a4a'); L.stroke([R(a0,.48),R(a1,.48)],1.4,'#4f7a4a'); LM.append((*R((a0+a1)/2,.5),44,.85))
    ivyup(G,[(6.9,.1),(7.1,1.8),(6.6,3.4),(7.0,5.0)],.46,3); ivyup(G,[(.6,.1),(.4,1.6),(.8,3.0)],.42,4); ivyup(F,[(.3,5.3),(2.4,5.5),(4.6,5.2),(7.2,5.5)],.42,6)
YL=('#8f6a35','#b08a4a')
def petshop():
    # yellow plaster and deep green woodwork, like the room inside; a big paw over the door
    u0,u1,v0,v1=13.0,20.2,-7.2,0; b=bldg(u0,u1,v0,v1,5.2,'#f0cf7c',BRN,'v',3.6); F,G,ln,dp,rise,ov,h=b; GN=C('#3d6e45'); M=G
    for c in(.12,dp-.12): shp([M(c-.13,0),M(c-.13,h),M(c+.13,h),M(c+.13,0)],GN,1.2,1.2)
    for y in(3.1,h-.05): shp([M(0,y-.1),M(0,y+.1),M(dp,y+.1),M(dp,y-.1)],GN,1.2,1.2)
    pets=[PA+'pets2/'+n for n in PET]; shopfront(M,.4,6.8,2.85,'#3d6e45','l',pets,2); awning(M,1.7,6.8,3.0,1.0,('#f6ead0','#4d8254'),9)
    for c in(1.9,5.3): win(M,c,3.75,1.05,.95,'#3d6e45',True,int(c)+9)
    x,y=M(dp/2,6.6); L.shape(ell(x,y,17,17),'#fbeccb',line=1.8,ink=IK,bev=2); paw(L,x,y+1,11,'#6b4128')
    roof_(b,u0,u1,v0,v1,('#5a7a55','#739468'),'v',2,GN*1.1); chimney(14.6,-5.0,6.0,8.9,.45)
def florist():
    # rose plaster, a green front, a pink and cream awning, flower garlands and window boxes everywhere
    u0,u1,v0,v1=20.6,29.2,-8.6,0; PK=C('#eab5a4'); b=bldg(u0,u1,v0,v1,7.0,PK,BLU,'u',4.0); F,G,ln,dp,rise,ov,h=b; CRM=C('#fbeed6'); GN='#6d9a72'
    for y in(3.25,6.85): [shp([M(0,y-.11),M(0,y+.11),M(w_,y+.11),M(w_,y-.11)],CRM,1.2,1.2) for M,w_ in((F,ln),(G,dp))]
    for M,c in((F,.14),(F,ln-.14),(G,.14),(G,dp-.14)): shp([M(c-.14,0),M(c-.14,h),M(c+.14,h),M(c+.14,0)],CRM,1.2,1.2)
    shopfront(F,.45,8.15,2.95,GN,'l',PL[::-1],3); awning(F,1.75,8.1,3.15,1.1,('#fbeed6','#d9808a'),11)
    for c in(1.6,4.3,7.0): win(F,c,4.05,1.15,1.45,GN,True,int(c)+3,arch=True)
    for c in(2.2,6.4): win(G,c,4.1,1.1,1.4,None,True,int(c),arch=True); win(G,c,1.0,1.1,1.3,None,True,int(c)+2)
    win(G,4.3,7.6,1.0,.9,None,False,arch=True); roof_(b,u0,u1,v0,v1,('#5b6f9c','#7188b4'),'u',3,CRM*.95); chimney(27.4,-5.4,8.2,11.2,.5)
    r=np.random.default_rng(4)
    for i in range(24): x,y=F(.2+i*8.2/23,3.42+.13*math.sin(i*1.9)); bush(x,y+3,5.2,i,FLW,2)
import glob
PET=[f for f in sorted(os.listdir(PA+'pets2')) if '_sit' in f or '_still' in f][:7] or sorted(os.listdir(PA+'pets2'))[:7]
job(6,-3.5,nursery); job(16.5,-3.4,petshop); job(25,-3.8,florist)
sign(12.75,.35,2.85,lambda x,y:sprite(L,PA+'plants/daisy_1.webp',x,y+13,20)); sign(20.4,.35,2.75,lambda x,y:paw(L,x,y+1,8.5,'#b8623e')); sign(29.7,.35,2.9,lambda x,y:[flower(L,x,y-1,10,3,'#e58f92'),L.stroke([(x,y+7),(x,y+14)],1.8,'#5c8050')])
for u,w,pl,c in((-.6,.75,'hydrenga_3','#b8623e'),(1.0,.62,'rose_3','#efe2c4'),(2.4,.66,'daisy_3','#b8623e'),(9.2,.66,'marigold_3','#8ba274'),(13.4,.6,'peony_2','#efe2c4'),(19.6,.6,'daisy_2','#b8623e'),(22.9,.7,'rose_3','#8a95a0'),(24.1,.7,'peony_3','#8a95a0'),(25.4,.66,'marigold_3','#b8623e'),(26.7,.72,'hydrenga_3','#8a95a0'),(28.2,.64,'snapdragon_3','#efe2c4')): os.path.exists(PA+f'plants/{pl}.webp') and pot(u,.62,w,pl,c)
# ── the market down the middle of the street ──
def stall(u,cols,sd,n=3.3):
    def f():
        q=np.random.default_rng(sd); u0,u1,v0,v1=u,u+n,5.4,7.7; L.shadow(PP([(u0-.4,v0,0),(u1,v0,0),(u1,v1+.3,0),(u0-.4,v1+.4,0)]),0,2,6,.50,SH)
        for a,b in((u0,v0),(u1,v0)): shp(PP([(a-.09,b,2.7),(a+.09,b,2.7),(a+.09,b,0),(a-.09,b,0)]),TM,1.1,1)
        for lv,(va,vb,y) in enumerate(((v0+.2,v0+.95,1.05),(v0+.95,v0+1.7,.75),(v0+1.7,v0+2.4,.45))):
            shp(PP([(u0,va,y),(u0,vb,y),(u0,vb,0),(u0,va,0)]),'#8a5736',1.1,1); shp(PP([(u0,vb,y),(u1,vb,y),(u1,vb,0),(u0,vb,0)]),'#a9713f',1.1,1,sd+lv); L.shape(PP([(u0,va,y),(u1,va,y),(u1,vb,y),(u0,vb,y)]),'#5a3826',line=1.1,ink=IK,bev=0)
            for i in range(3):
                c=('#d98a4a','#c9553f','#e2b95a','#8ea457','#d77f7f','#e8cf9a')[int(q.integers(6))]; a,b=u0+(u1-u0)*i/3,u0+(u1-u0)*(i+1)/3
                for vv in(va+.18,vb-.20):
                    for uu in np.linspace(a+.2,b-.2,3): x,y_=I(uu,vv,y+.12); L.shape(ell(x,y_,4.3,4.),C(c)*q.uniform(.94,1.1),line=.9,ink=IK,bev=1.8,bk=.6)
                L.stroke([I(b,va,y),I(b,vb,y)],1.4,TM)
        x,y=I((u0+u1)/2,v1-.4,1.5); LM.append((x,y,70,1.)); LM.append((x,y+34,80,.7))
        for a in(u0,u1): shp(PP([(a-.09,v1,2.05),(a+.09,v1,2.05),(a+.09,v1,0),(a-.09,v1,0)]),TM*1.15,1.1,1)
        A=lambda s_,t:I(u0-.25+(n+.5)*s_,v0-.2+(v1-v0+.6)*t,3.0-1.0*t); m=8; L.shape([A(0,0),A(0,1),(A(0,1)[0],A(0,1)[1]+6),(A(0,0)[0],A(0,0)[1]+6)],C(cols[0])*.75,line=1.2,ink=IK,bev=0)
        for i in range(m): c=C(cols[i%2]); a,b=i/m,(i+1)/m; L.shape([A(a,0),A(b,0),A(b,1),A(a,1)],c,line=1.1,ink=IK,bev=1.2,ga=-.08); p0,p1=A(a,1),A(b,1); L.shape([p0,p1]+[((p0[0]+p1[0])/2+(p1[0]-p0[0])/2*math.cos(v),(p0[1]+p1[1])/2+(p1[1]-p0[1])/2*math.cos(v)+3.4+3.4*math.sin(v)) for v in np.linspace(0,math.pi,8)],c*.92,line=1.1,ink=IK,bev=1)
    job(u+n/2,6.8,f)
for i,(u,c) in enumerate(((2,('#f2e3c6','#c9604e')),(6.6,('#f0e0c2','#7fa070')),(11.2,('#f2e3c6','#d58a5a')),(15.8,('#dfe3de','#6f8fae')),(24.0,('#f2e3c6','#c9604e')),(28.6,('#f0e0c2','#7fa070')),(38,('#dfe3de','#6f8fae')),(42.6,('#f2e3c6','#c9604e')))): stall(u,c,i)
for u,v,w,pl,c in((1.0,7.4,.7,'daisy_3','#8a95a0'),(1.1,6.2,.66,'rose_3','#b8623e'),(19.9,7.2,.7,'peony_3','#8a95a0'),(22.9,7.3,.7,'marigold_3','#b8623e'),(32.8,7.0,.7,'rose_3','#8a95a0')): pot(u,v,w,pl,c,.02)
# ── the flats: pale stone, arched windows, iron balconies ──
def flats():
    """cut limestone in five bays: a heavy base, tall arched windows with stone surrounds, balustrades full of flowers, a cornice, a blue slate mansard and a tower over the door"""
    u0,u1,v0,v1=23.6,33.6,14.2,33; LS=C('#e6d2ac'); b=bldg(u0,u1,v0,v1,9.6,LS,BLU,'v',1.0,ov=.0); F,G,ln,dp,rise,ov,h=b; HI,LO=LS*1.10,LS*.86; SL=('#4b5f8c','#6379a6')
    def band(y,t,k=1.08,out=.0):
        for M,w_ in((F,ln),(G,dp)): shp([M(-out,y-t),M(-out,y+t),M(w_+out,y+t),M(w_+out,y-t)],LS*k*(1 if M is F else .95),1.2,1.6)
    for M,w_,k in((F,ln,1.),(G,dp,.86)):                                                      # rusticated ground floor, plain dressed stone above, corner stones
        for y in np.arange(.5,3.0,.5): L.stroke([M(0,y),M(w_,y)],1.1,LO*k*.8)
        for j,y in enumerate(np.arange(0,3.0,.5)): [L.stroke([M(c,y),M(c,y+.5)],1.0,LO*k*.8) for c in np.arange(.5+(j%2)*.55,w_,1.1)]
        for j,y in enumerate(np.arange(3.3,9.2,.55)):
            for e,sg in((0,1),(w_,-1)): wd=.75 if j%2 else .5; x0,x1=sorted((e,e+sg*wd)); shp([M(x0,y),M(x0,y+.5),M(x1,y+.5),M(x1,y)],HI*k,1.0,1.4)
    band(3.1,.16); band(6.2,.12); band(.18,.18,.96)
    def grand(M,c,y,w,hh,sd,box=True,k=1.):                                                    # arched window: moulded surround, keystone, sill
        for e,cl in((.30,HI*1.03*k),(.16,LO*k)): q=[M(c-w/2-e,y-.05),M(c-w/2-e,y+hh)]+[M(c+(w/2+e)*math.cos(t),y+hh+(w/2+e)*math.sin(t)) for t in np.linspace(math.pi,0,14)]+[M(c+w/2+e,y+hh),M(c+w/2+e,y-.05)]; shp(q,cl,1.2,1.2)
        win(M,c,y,w,hh,None,False,sd,arch=True); a_=y+hh+w/2; shp([M(c-.13,a_-.05),M(c-.2,a_+.42),M(c+.2,a_+.42),M(c+.13,a_-.05)],HI*k,1.1,1.2); shp([M(c-w/2-.42,y-.2),M(c-w/2-.42,y),M(c+w/2+.42,y),M(c+w/2+.42,y-.2)],HI*k,1.1,1.2)
        if box: balus(M,c,y-.2,w+1.0,sd,M is F)
    def balus(M,c,y,w,sd,left):                                                                # a small stone balcony: slab on brackets, turned balusters, a rail, flowers spilling over
        d=.6; ex=(I(-d,0)[0]-I(0,0)[0],I(-d,0)[1]-I(0,0)[1]) if left else (I(0,d)[0]-I(0,0)[0],I(0,d)[1]-I(0,0)[1]); O=lambda a,b_:(M(a,b_)[0]+ex[0],M(a,b_)[1]+ex[1]); a0,a1=c-w/2,c+w/2
        for q in(a0+.25,a1-.25): L.shape([M(q-.12,y-.15),M(q+.12,y-.15),M(q+.12,y-.75),M(q-.12,y-.75)],LO,line=1.1,ink=IK,bev=1)
        shp([M(a0,y),M(a1,y),O(a1,y),O(a0,y)],HI,1.1,0); shp([O(a0,y),O(a1,y),O(a1,y-.2),O(a0,y-.2)],LS,1.2,1.2); L.shadow([O(a0,y-.2),O(a1,y-.2),O(a1,y-.5),O(a0,y-.5)],0,3,4,.25,SH)
        n=max(4,int(w/.34)); L.shape([O(a0,y),O(a1,y),O(a1,y+.62),O(a0,y+.62)],LO*.62,line=0,bev=0,al=.55)
        for i in range(n): x,yy=O(a0+(i+.5)*w/n,y); q=O(a0+(i+.5)*w/n,y+.6); L.stroke([(x,yy),q],3.8,IK); L.stroke([(x,yy),q],2.4,HI)
        shp([O(a0-.06,y+.6),O(a0-.06,y+.8),O(a1+.06,y+.8),O(a1+.06,y+.6)],HI,1.2,1.4); r=np.random.default_rng(sd)
        for i in range(5): t=(i+.5)/5; x,yy=O(a0+w*t,y+.84); bush(x,yy+3,5.6,sd*9+i,('#e0705a','#f8ecdc','#e58f92'),4)
    BAY=[1.9,5.65,9.4,13.15,16.9]
    for i,c in enumerate(BAY):
        if i!=2: grand(F,c,.95,1.15,1.05,i,False); x=F(c,.75); [bush(F(c-.5+j*.33,.78)[0],F(c-.5+j*.33,.78)[1]+2,5.4,i*5+j,FLW,3) for j in range(4)]
        grand(F,c,4.0,1.3,1.15,i+5); 
        grand(F,c,7.05,1.15,1.0,i+9,False)
    for i,c in enumerate((2.0,5.0,8.0)): grand(G,c,.95,1.1,1.05,i+20,False,.9); grand(G,c,4.0,1.2,1.15,i+24,True,.9); grand(G,c,7.05,1.1,1.0,i+28,False,.9)
    # the great door: steps, columns, a fan of coloured glass, a small pediment
    c=BAY[2]; dx=lambda d:(I(-d,0)[0]-I(0,0)[0],I(-d,0)[1]-I(0,0)[1])
    for j,d in enumerate((1.5,1.0,.5)): q0,q1=F(c-2.0+j*.22,.0+j*.16),F(c+2.0-j*.22,.0+j*.16); e=dx(d); a_,b_=(q0[0]+e[0],q0[1]+e[1]),(q1[0]+e[0],q1[1]+e[1]); shp([a_,b_,(b_[0],b_[1]-4),(a_[0],a_[1]-4)],LS*.95,1.2,1); L.shape([(a_[0],a_[1]-4),(b_[0],b_[1]-4),(q1[0],q1[1]-4),(q0[0],q0[1]-4)],HI,line=1.2,ink=IK,bev=0)
    q=[F(c-1.0,.4),F(c-1.0,2.0)]+[F(c+1.0*math.cos(t),2.0+.95*math.sin(t)) for t in np.linspace(math.pi,0,16)]+[F(c+1.0,2.0),F(c+1.0,.4)]; shp([F(c-1.45,.35),F(c-1.45,3.0),F(c+1.45,3.0),F(c+1.45,.35)],HI,1.4,1.6); shp(q,'#6e3f26',1.6,1.6,3,90); LM.append((*F(c,1.8),70,1.)); LM.append((*F(c,0),80,.8))
    fan=[F(c+.82*math.cos(t),2.08+.76*math.sin(t)) for t in np.linspace(math.pi,0,16)]; L.shape(fan,GLOW,line=1.4,ink=IK,bev=0); [L.stroke([F(c,2.08),F(c+.82*math.cos(t),2.08+.76*math.sin(t))],1.4,'#6e3f26') for t in(.6,1.2,1.9,2.5)]
    for sg in(-1,1): a_,b_=sorted((c+sg*.12,c+sg*.80)); L.shape(ell(*F((a_+b_)/2,1.35),5.2,11),GLOW,line=1.3,ink=IK,bev=0); L.stroke([F((a_+b_)/2,.85),F((a_+b_)/2,1.85)],1.1,'#6e3f26'); L.shape(ell(*F(c+sg*.08,1.2),1.6,1.8),'#e0a63f',line=.8,ink=IK,bev=0)
    L.stroke([F(c,.4),F(c,2.06)],1.6,IK)
    for sg in(-1,1): shp([F(c+sg*1.25-.17,.35),F(c+sg*1.25-.17,3.0),F(c+sg*1.25+.17,3.0),F(c+sg*1.25+.17,.35)],HI*1.03,1.3,2,0,0); x,y=F(c+sg*1.75,2.1); LM.append((x,y,46,1.)); L.shape([(x-4,y-6),(x+4,y-6),(x+3,y+6),(x-3,y+6)],'#ffe19a',line=1.4,ink=IK,bev=1); shp([(x-5.5,y-6),(x+5.5,y-6),(x,y-13)],IR,1.2,1)
    shp([F(c-1.75,3.0),F(c-1.75,3.35),F(c+1.75,3.35),F(c+1.75,3.0)],HI*1.04,1.3,1.6)
    # cornice with little brackets, then the slate mansard
    for M,w_ in((F,ln),(G,dp)):
        for a_ in np.arange(.25,w_,.55): L.shape([M(a_-.1,h-.5),M(a_-.1,h-.15),M(a_+.1,h-.15),M(a_+.1,h-.5)],HI,line=1.,ink=IK,bev=1)
    e=.42; C0=[(u0-e,v0-e),(u1+e,v0-e),(u1+e,v1+e),(u0-e,v1+e)]; z=h-.1; f=lambda i,j,za,zb:[I(*C0[i],za),I(*C0[j],za),I(*C0[j],zb),I(*C0[i],zb)]; L.shadow(f(0,3,z-.6,z),0,5,5,.4,SH,clip=L.clipmask([F(0,0),F(0,h),F(ln,h),F(ln,0)])); shp(f(0,3,z,z+.42),HI*1.02,1.4,2); shp(f(3,2,z,z+.42),HI*.95,1.4,2)
    z0,z1=z+.42,z+3.9; e2=3.1; D=[(u0+e2,v0+e2),(u1-e2,v0+e2),(u1-e2,v1-e2),(u0+e2,v1-e2)]; ip=lambda A,B,a_,t:(lambda p,q,za:I(p[0]+(q[0]-p[0])*a_,p[1]+(q[1]-p[1])*a_,za))((A[0][0]+(B[0][0]-A[0][0])*t,A[0][1]+(B[0][1]-A[0][1])*t),(A[1][0]+(B[1][0]-A[1][0])*t,A[1][1]+(B[1][1]-A[1][1])*t),z0+(z1-z0)*t)
    L.shape([I(*q,z1) for q in D],C(SL[0])*.9,line=1.6,ink=IK,bev=0); RF=lambda a_,t:ip((C0[0],C0[3]),(D[0],D[3]),a_,t); RG=lambda a_,t:ip((C0[3],C0[2]),(D[3],D[2]),a_,t); tiles(RF,34,8,*SL,5); tiles(RG,18,8,SL[0],SL[1],6)
    for q in((D[0],D[3]),(D[3],D[2])): shp([I(*q[0],z1-.05),I(*q[1],z1-.05),I(*q[1],z1+.25),I(*q[0],z1+.25)],HI*.98,1.3,1.4)
    for i,c in enumerate(BAY):                                                                # round-topped dormers
        if i==2: continue
        a_=(c+e)/(ln+2*e); x,y=RF(a_,.12); m=lambda s_,y_,x=x,y=y:(x+s_*(I(0,1)[0]-I(0,0)[0]),y+s_*(I(0,1)[1]-I(0,0)[1])-y_*.93*K); q=[m(-.72,0),m(-.72,1.2)]+[m(.72*math.cos(t),1.2+.7*math.sin(t)) for t in np.linspace(math.pi,0,14)]+[m(.72,1.2),m(.72,0)]; bk=[(p_[0]+20,p_[1]-3) for p_ in q]; shp(cv2.convexHull(np.array(q+bk,np.float32))[:,0],C(SL[0])*.8,1.4,1.5); shp(q,HI,1.4,1.6); win(m,0,.28,.74,.72,None,False,i,arch=True)
    # the tower over the door: a round window, a pyramid of slate, a gold finial
    a_=(BAY[2]+e)/(ln+2*e); x,y=F(BAY[2],h-.1); m=lambda s_,y_:(x+s_*(I(0,1)[0]-I(0,0)[0]),y+s_*(I(0,1)[1]-I(0,0)[1])-y_*.93*K); g=lambda s_,y_:(m(1.9,y_)[0]+s_*(I(1,0)[0]-I(0,0)[0]),m(1.9,y_)[1]+s_*(I(1,0)[1]-I(0,0)[1]))
    tv=v0+BAY[2]; TH=6.6; m=lambda s_,y_:I(u0-.15,tv+s_,h-.1+y_); g=lambda d,y_:I(u0-.15+d,tv+1.9,h-.1+y_); shp([g(0,.1),g(0,TH),g(3.8,TH),g(3.8,3.9),g(3.2,3.9)],LS*.86,1.6,1.6); shp([m(-1.9,0),m(-1.9,TH),m(1.9,TH),m(1.9,0)],LS*1.04,1.6,1.6); win(m,0,.5,1.0,1.1,None,False,3,arch=True); shp([m(-1.9,2.55),m(-1.9,2.8),m(1.9,2.8),m(1.9,2.55)],HI,1.1,1.2)
    for sg in(-1,1): shp([m(sg*1.7-.2,0),m(sg*1.7-.2,TH),m(sg*1.7+.2,TH),m(sg*1.7+.2,0)],HI,1.1,1.4)
    X,Y=m(0,4.65); L.shape([m(1.15*math.cos(t),4.65+1.15*math.sin(t)) for t in np.linspace(0,6.283,40)],HI*1.03,line=1.5,ink=IK,bev=2); L.shape([m(.88*math.cos(t),4.65+.88*math.sin(t)) for t in np.linspace(0,6.283,40)],'#fff0cc',line=1.4,ink=IK,bev=0); [L.stroke([m(.70*math.cos(t),4.65+.70*math.sin(t)),m(.84*math.cos(t),4.65+.84*math.sin(t))],1.5,IK) for t in np.linspace(0,6.283,12,endpoint=False)]; L.stroke([m(0,4.65),m(-.32,5.05)],2.2,IK); L.stroke([m(0,4.65),m(.12,5.37)],1.8,IK); LM.append((X,Y,48,.8))
    n_=lambda a_,b_,y_:I(u0-.15+a_,tv+b_,h-.1+y_); shp([n_(-.3,-2.2,TH-.05),n_(-.3,-2.2,TH+.4),n_(-.3,2.2,TH+.4),n_(-.3,2.2,TH-.05)],HI*1.02,1.4,1.6); shp([n_(-.3,2.2,TH-.05),n_(-.3,2.2,TH+.4),n_(4.1,2.2,TH+.4),n_(4.1,2.2,TH-.05)],HI*.92,1.4,1.6)
    mA,mB,gB=n_(-.3,-2.2,TH+.4),n_(-.3,2.2,TH+.4),n_(4.1,2.2,TH+.4); ap=n_(1.9,0,TH+5.2)
    for q,k in(([mA,mB,ap],1.),([mB,gB,ap],.8)):
        L.shape(q,C(SL[1])*k,line=1.7,ink=IK,bev=1.5); mm=L.clipmask(q)
        for t in np.linspace(.12,.9,8): L.stroke([(q[0][0]+(ap[0]-q[0][0])*t,q[0][1]+(ap[1]-q[0][1])*t),(q[1][0]+(ap[0]-q[1][0])*t,q[1][1]+(ap[1]-q[1][1])*t)],1.1,C(SL[0])*.6,clip=mm)
    L.stroke([ap,(ap[0],ap[1]-20)],2.6,IK); L.shape(ell(ap[0],ap[1]-7,4.6,4.6),'#e8b34a',line=1.3,ink=IK,bev=1.5); L.shape(ell(ap[0],ap[1]-20,2.6,2.6),'#e8b34a',line=1.1,ink=IK,bev=1)
    ivyup(F,[(18.5,.2),(18.4,2.2),(18.6,4.2),(18.2,6.0)],.44,9)
def balc(M,c,y,w,sd):
    dx,dy=I(-.45,0)[0]-I(0,0)[0],I(-.45,0)[1]-I(0,0)[1]; O=lambda a,b:(M(a,b)[0]+dx,M(a,b)[1]+dy); shp([M(c-w/2,y),M(c+w/2,y),O(c+w/2,y),O(c-w/2,y)],SB*.8,1.2,0); r=np.random.default_rng(sd)
    for i in range(5): x,y_=O(c-w/2+.15+i*(w-.3)/4,y); bush(x,y_-1,5.,sd+i); flower(L,x+r.uniform(-2,2),y_-5,2.5,i,FLW[i%3])
    for t in np.linspace(0,1,9): a=c-w/2+w*t; L.stroke([O(a,y),O(a,y+.75)],1.5,IR*.8)
    for yy in(0,.75): L.stroke([O(c-w/2,y+yy),O(c+w/2,y+yy)],2.2,IR*.75); L.stroke([M(c-w/2,y+yy),O(c-w/2,y+yy)],2.,IR*.75)
job(24.2,22,flats); SB=C('#e6d2ac')
def ironrail(v0,v1,u):
    def f():
        for i in range(int((v1-v0)/.9)+1): x,y=I(u+.55,v0+i*.9); bush(x,y+2,10.5,int(v0*7)+i,('#d77f7f','#f8ecdc'),2)
        for v in np.arange(v0,v1+.01,.32): L.stroke([I(u,v,.18),I(u,v,1.15)],1.7,IR*.8)
        for h in(.35,1.0): L.stroke([I(u,v0,h),I(u,v1,h)],2.4,IR*.75)
        for v in(v0,v1): shp(PP([(u-.22,v+.22,1.5),(u-.22,v-.22,1.5),(u-.22,v-.22,0),(u-.22,v+.22,0)]),SB*.9,1.3,1); shp(PP([(u-.22,v+.22,1.5),(u+.22,v+.22,1.5),(u+.22,v+.22,0),(u-.22,v+.22,0)]),SB*1.02,1.3,1); L.shape(PP([(u-.3,v-.3,1.5),(u+.3,v-.3,1.5),(u+.3,v+.3,1.5),(u-.3,v+.3,1.5)]),SB*1.15,line=1.3,ink=IK,bev=0); bush(*I(u,v,1.55),8.5,int(v),('#f8ecdc',),3)
    job(u-.3,(v0+v1)/2,f)
ironrail(13.2,19.7,22.6); ironrail(23.1,33,22.6)
# ── home: a timber house with its own greenhouse and balcony ──
def home():
    u0,u1,v0,v1=3.4,11.0,16.2,23.0; b=bldg(u0,u1,v0,v1,5.2,'#f3e2bd',RED); F,G,ln,dp,rise,ov,h=b; timbered(b,(2.75,5.05),(0,3.8,7.6),(0,3.4,6.8))
    q=[F(1.2,.1),F(1.2,2.2),F(2.4,2.2),F(2.4,.1)]; shp(q,'#4f6f4a',1.5,1.5,2,90); L.shape(ell(*F(1.8,1.6),4,6.5),GLOW,line=1.3,ink=IK,bev=0); win(F,5.6,.95,1.5,1.2,'#5c8050',True,4); win(G,1.7,.9,1.1,1.2,'#5c8050',True,5); win(G,5.1,.9,1.1,1.2,'#5c8050',True,6); win(G,3.4,5.7,.8,.8,None,False)
    win(F,1.9,3.45,1.1,1.05,'#5c8050',True,7); win(F,5.7,3.05,1.5,1.45,None,False); balc2(F,5.7,3.0,2.8,8); win(G,3.4,3.45,1.3,1.1,'#5c8050',True,9); roof_(b,u0,u1,v0,v1,RED,'u',7); chimney(9.0,18.2,6.6,9.2,.5)
def balc2(M,c,y,w,sd):
    dx,dy=I(0,.7)[0]-I(0,0)[0],I(0,.7)[1]-I(0,0)[1]; O=lambda a,b:(M(a,b)[0]+dx,M(a,b)[1]+dy); shp([M(c-w/2,y),M(c+w/2,y),O(c+w/2,y),O(c-w/2,y)],TM*1.5,1.3,0); shp([O(c-w/2,y),O(c+w/2,y),O(c+w/2,y-.2),O(c-w/2,y-.2)],TM*1.1,1.3,1)
    for i in range(6): x,y_=O(c-w/2+.2+i*(w-.4)/5,y); bush(x,y_-2,6,sd+i,FLW,2)
    for t in np.linspace(0,1,10): a=c-w/2+w*t; L.stroke([O(a,y),O(a,y+.8)],3,IK); L.stroke([O(a,y),O(a,y+.8)],1.7,TM*1.4)
    L.stroke([M(c-w/2,y+.8),O(c-w/2,y+.8),O(c+w/2,y+.8)],4,IK); L.stroke([M(c-w/2,y+.8),O(c-w/2,y+.8),O(c+w/2,y+.8)],2.4,TM*1.5)
def glasshouse():
    u0,u1,v0,v1,h,rs=-2.6,3.2,17.4,22.2,2.3,1.7; GL=C('#cfe3cf'); L.shadow(PP([(u0,v0,0),(u1,v0,0),(u1,v1+.4,0),(u0-.5,v1+.5,0)]),0,2,6,.42,SH); F=lambda a,y:I(u0+a,v1,y); G=lambda b_,y:I(u0,v0+b_,y); ln,dp=u1-u0,v1-v0
    q1=[G(0,0),G(0,h),G(dp/2,h+rs),G(dp,h),G(dp,0)]; q2=[F(0,0),F(0,h),F(ln,h),F(ln,0)]; R=lambda a,t:I(u0+a*ln,v1-t*dp/2,h+t*rs); q3=[R(0,0),R(1,0),R(1,1),R(0,1)]
    for q,c in((q1,'#e8dba8'),(q2,'#f6e6b0')): L.shape(q,c,line=1.4,ink=IK,bev=0,ga=-.15)
    for i,pl in enumerate(('hydrenga_3','rose_3','daisy_3','peony_3','poppy_3')): os.path.exists(PA+f'plants/{pl}.webp') and sprite(L,PA+f'plants/{pl}.webp',F(.6+i*1.12,.45)[0],F(.6+i*1.12,.45)[1],26)
    for i,pl in enumerate(('marigold_3','snapdragon_3','rose_3')): sprite(L,PA+f'plants/{pl}.webp',G(.9+i*1.5,.45)[0],G(.9+i*1.5,.45)[1],25)
    L.shape(q3,GL,line=1.4,ink=IK,bev=0,ga=-.12,al=.92); 
    for q in(q1,q2): L.shape(q,GL,line=0,bev=0,ga=0,al=.28)
    WHT=C('#7fa070')
    def bar(a,b_,w=2.6): L.stroke([a,b_],w+1.8,IK); L.stroke([a,b_],w,WHT*1.05)
    for i in range(7): a=ln*i/6; bar(F(a,0),F(a,h),2. if i%6 else 3); bar(R(i/6,0),R(i/6,1),2.)
    for i in range(5): b_=dp*i/4; t=h+rs*(1-abs(b_/dp*2-1)); bar(G(b_,0),G(b_,t),2.)
    for a,b_ in((G(0,h),G(dp,h)),(F(0,h),F(ln,h)),(R(0,.5),R(1,.5)),(R(0,1),R(1,1)),(G(0,h),G(dp/2,h+rs)),(G(dp/2,h+rs),G(dp,h))): bar(a,b_,3)
    for f_,l_ in((F,ln),(G,dp)): shp([f_(0,0),f_(0,.42),f_(l_,.42),f_(l_,0)],'#b3a08c',1.3,1.2,3)
    [L.stroke([R(a,.15),R(a+.10,.42)],2.2,'#ffffff',al=.55) for a in(.08,.42,.75)]
job(7,19.6,home); job(0,20.2,glasshouse); fence([(-4,25.4),(12.4,25.4)]); fence([(-4,14.4),(-4,25.4)]); fence([(-4,14.0),(12.4,14.0)])
# ── neighbours ──
def cottage(u0,v0,lu,lv,h,wall,roof,ridge,sd,kind='timber',door='#5c8050'):
    def f():
        q_=np.random.default_rng(sd); st=kind=='stone'; b=bldg(u0,u0+lu,v0,v0+lv,h,wall,roof,ridge,rise=(lv if ridge=='u' else lu)*(.62 if kind=='tall' else .42),stone=st); F,G,ln,dp,rise,ov,h_=b; TR=C('#fbeed6')
        if kind=='timber': timbered(b,(2.6,h-.15) if h>4 else (h-.15,),np.linspace(0,ln,4),(0,dp/2,dp))
        elif kind in('plaster','tall'):
            for M,w_ in((F,ln),(G,dp)):
                shp([M(0,0),M(0,.7),M(w_,.7),M(w_,0)],C(wall)*.72,1.2,1.2,sd)
                for e,sg in((0,1),(w_,-1)): x0,x1=sorted((e,e+sg*.3)); shp([M(x0,.7),M(x0,h),M(x1,h),M(x1,.7)],TR,1.1,1.2)
                for y in([2.85]+([5.7] if h>7 else [])): shp([M(0,y-.08),M(0,y+.08),M(w_,y+.08),M(w_,y-.08)],TR,1.1,1.)
        n=max(2,round(ln/2.7)); rows=[.98,3.35]+([6.1] if h>7 else []); dr=int(q_.integers(n))
        for i in range(n):
            c=ln*(i+.5)/n
            for j,y in enumerate(rows):
                if y+1.2>h: continue
                if j==0 and i==dr: d=[F(c-.55,.05),F(c-.55,1.75)]+[F(c+.55*math.cos(t),1.75+.5*math.sin(t)) for t in np.linspace(math.pi,0,10)]+[F(c+.55,1.75),F(c+.55,.05)]; shp(d,door,1.5,1.5,2,90); L.shape(ell(*F(c,1.65),3.4,4),GLOW,line=1.1,ink=IK,bev=0); L.stroke([F(c-.75,0),F(c+.75,0)],5,'#c8b8a0'); continue
                win(F,c,y,1.05,1.05,door if q_.random()<.75 else None,j<2 and q_.random()<.8,sd+i+j,arch=kind=='stone')
        for c in(dp*.27,dp*.73):
            for j,y in enumerate(rows): y+1.2<h and win(G,c,y,.95,1.0,None,q_.random()<.5,sd+j,arch=kind=='stone')
        win(G,dp/2,h+rise*.25,.75,.7,None,False,arch=True); st and ivyup(F,[(ln-.5,.1),(ln-.3,1.8),(ln-.8,3.6)],.42,sd); roof_(b,u0,u0+lu,v0,v0+lv,roof,ridge,sd,TR*.95 if kind in('plaster','tall') else TM); chimney(u0+lu*(.25 if sd%2 else .72),v0+lv*.35,h+1.,h+(4.2 if kind=='tall' else 3.6),.42)
    job(u0+lu/2,v0+lv/2,f)
def church(u,v):
    def f():
        LS=C('#d2c3a6'); b=bldg(u,u+13,v,v+7.2,5.4,LS,BLU,'u',4.4,stone=True); F,G,ln,dp,rise,ov,h=b
        for c in(5.4,8.2,11.): win(F,c,1.2,1.15,2.1,None,False,int(c),arch=True)
        roof_(b,u,u+13,v,v+7.2,('#546a86','#6c829c'),'u',61,LS*1.1); t=bldg(u-.4,u+3.8,v+3.6,v+7.8,11.6,LS*1.04,BLU,'u',.1,stone=True); F,G=t[0],t[1]
        for M in(F,G): win(M,2.1,8.4,1.1,1.4,None,False,3,arch=True); shp([M(0,7.4),M(0,7.7),M(4.2,7.7),M(4.2,7.4)],LS*1.15,1.2,1.4); shp([M(-.2,11.3),M(-.2,11.8),M(4.4,11.8),M(4.4,11.3)],LS*1.15,1.3,1.5); win(M,2.1,4.6,.9,1.2,None,False,3,arch=True)
        q=[F(.9+0,.05),F(.9,2.0)]+[F(2.1+1.2*math.cos(a),2.0+1.1*math.sin(a)) for a in np.linspace(math.pi,0,14)]+[F(3.3,2.0),F(3.3,.05)]; shp(q,'#7a4a2c',1.6,1.6,2,90); L.stroke([F(2.1,.05),F(2.1,3.0)],1.4,IK); A_,B_,C1=G(-.2,11.8),F(-.0,11.8),F(4.4,11.8); ap=((A_[0]+C1[0])/2,(A_[1]+C1[1])/2-7.4*.93*K)
        for q,k in(([A_,B_,ap],.82),([B_,C1,ap],1.)):
            L.shape(q,C('#6c829c')*k,line=1.7,ink=IK,bev=1.5); mm=L.clipmask(q)
            for z in np.linspace(.1,.92,11): L.stroke([(q[0][0]+(ap[0]-q[0][0])*z,q[0][1]+(ap[1]-q[0][1])*z),(q[1][0]+(ap[0]-q[1][0])*z,q[1][1]+(ap[1]-q[1][1])*z)],1.1,'#3e4f66',clip=mm)
        L.stroke([ap,(ap[0],ap[1]-24)],2.8,IK); L.shape(ell(ap[0],ap[1]-6,4,4),'#e8b34a',line=1.2,ink=IK,bev=1.2)
    job(u+6,v+3.6,f)
GRNR=('#5f7f5c','#799a70'); TER=('#b5613f','#cf7d52'); SLT=('#5d6274','#777d90')
for a in((-13.5,-9,9.5,7,4.8,'#d9c7a6',BRN,'u',11,'stone','#8a4a3a'),(7,-23,8,8,5.2,'#e7b9a2',SLT,'v',13,'plaster','#5a7a9a'),(18.5,-22,6.4,7.6,8.2,'#a9c2c0',TER,'u',14,'tall','#8a4a3a'),(34,-8.2,6.2,7.6,8.3,'#f0c98a',SLT,'v',17,'tall','#4f7a4a'),(40.6,-8.2,6.0,7.6,7.9,'#dfa28e',GRNR,'v',18,'tall','#4b5f8c'),(47,-8.2,6.2,7.6,8.6,'#a8bfae',TER,'v',19,'tall','#8a4a3a'),(56,-8.2,9,7.6,5,PLA,BLU,'u',29),(35,-24,9,8,5.2,'#d9c7a6',RED,'u',20,'stone','#4b5f8c'),(37.5,15,9,8,5.4,PLA,TER,'u',22,'timber','#4b5f8c'),(49,15,8,8,5,'#c9d0b0',BRN,'v',23,'plaster','#8a4a3a'),(-15,15.5,8.6,7.6,4.8,'#f0d9a0',GRNR,'v',24,'plaster','#8a4a3a'),(40,29,10,8,5,'#d9c7a6',SLT,'u',25,'stone','#4f7a4a'),(-28,-9,6.0,7.4,7.9,'#dfa28e',SLT,'v',26,'tall','#4f7a4a'),(-21.6,-9,6.0,7.4,7.4,'#f2dfb4',TER,'v',36,'tall','#4b5f8c'),(-28,15.5,9,7,4.8,PLA,RED,'u',27),(-40,15.5,8,7,5.4,'#a9c2c0',BRN,'v',28,'plaster','#8a4a3a'),(-6.5,-25,9,7.5,5.2,PLA,GRNR,'u',12,'timber','#8a4a3a'),(24.4,42,9,8,5,'#e7b9a2',SLT,'v',35,'plaster','#4f7a4a')): cottage(*a)
church(7,-37)
for i,(u,v,R) in enumerate(((-2.6,-3.5,26),(-4.4,-13.5,28),(3,-12.6,24),(9.5,-12.2,26),(15.8,-13,24),(23,-12,24),(-13,-1.2,22),(28.4,-13,22),(34.6,-13,24),(44,-13,26),(52,-12.4,24),(-6.6,13.4,22),(-7.4,20,26),(12.0,15.2,20),(-6.0,27.5,30),(12.2,31,24),(35.6,14.2,20),(47.8,14.4,22),(35.8,24,26),(36.6,33,30),(47,26,26),(58,14.4,24),(0,-28,26),(13,-28,26),(28,-24,26),(30,-32,24),(-16,8,0),(-9,-27,28),(12.6,22.6,17))): R and tree(u,v,R*1.32,30+i)
for i,(u,v,R) in enumerate(((-3.0,15.4,11),(-1.2,15.2,10),(.8,15.3,11),(12,24.4,10),(9.8,24.4,11),(5.6,24.5,10),(2.0,24.4,11),(-1.2,24.3,10))): job(u,v,lambda u=u,v=v,R=R,i=i:bush(*I(u,v),R,60+i,FLW,4))
for i,(u,v,R) in enumerate(((-9,13.6,24),(-11.5,16.5,30),(-8,23.6,28),(11.5,27.2,24),(12.4,34.5,28),(24.6,36,28),(25.5,40,32),(31,37,30),(24.4,45,34),(-13,3.2,0),(-1.4,-9.2,22),(-7.8,-4.6,24),(1.5,-17,26),(16.6,-16.5,28),(20.2,-13.4,22),(26,-16.6,28),(12,-17.6,24),(35,-15,26),(39,-16,28),(48.5,-15,28),(56,-15,28),(43,-14.2,24),(28,-30,30),(37,-32,30),(-3,-30,30),(44,13.8,20),(54,14,22))): R and tree(u,v,R,90+i)
def bed(u0,u1,v0,v1,sd):
    r=np.random.default_rng(sd); n=max(2,int((u1-u0)/.8)); m=max(1,int((v1-v0)/.8))
    for i in range(n):
        for j in range(m): u,v=u0+(i+.5)*(u1-u0)/n,v0+(j+.5)*(v1-v0)/m; job(u,v,lambda u=u,v=v,k=i*7+j:bush(*I(u,v),r.uniform(9.5,12.5),sd*50+k,(('#f8ecdc','#e58f92','#f2c56a'),('#c9a0d8','#f8ecdc'),('#e0705a','#f2c56a'))[sd%3],4))
for a in((-13,-4.6,12.9,13.7,1),(-3.4,2.8,15.0,15.9,2),(-3.4,2.6,23.4,25.0,3),(4.2,11.6,24.2,25.0,4),(24.2,33,12.9,13.8,5),(35,60,12.9,13.7,6),(34,60,-9.8,-9.0,1),(11.9,12.8,14.4,25,8),(23,24,34.4,44,4),(-4.6,.0,-1.4,-.2,2),(-13,-11.6,-1.4,-.2,3)): bed(*a)
def bench(u,v):
    def f():
        shp(PP([(u,v,.75),(u+1.6,v,.75),(u+1.6,v+.5,.75),(u,v+.5,.75)]),'#b37a4a',1.2,1); [shp(PP([(u+a,v+.5,.72),(u+a+.14,v+.5,.72),(u+a+.14,v+.5,0),(u+a,v+.5,0)]),IR*1.3,1.,0) for a in(.1,1.35)]; shp(PP([(u,v,1.5),(u+1.6,v,1.5),(u+1.6,v,.95),(u,v,.95)]),'#a56c3e',1.2,1)
    job(u,v,f)
# ── the park: a gravel path, a duck pond and the wishing well ──
def ground(q,c,ln=1.2,ink=(96,84,60),**k): L.shape(q,c,line=ln,ink=ink,bev=1.2,ga=.06,tex=cloth(.9,7),**k)
pu=lambda c,R,n=48,wob=.05:[(c[0]+R[0]*(1+wob*math.sin(3*t+1))*math.cos(t),c[1]+R[1]*(1+wob*math.cos(2*t))*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
GRV='#d8c39a'; WELL=(7.4,36.5); POND=(-2.4,37.0)
ground(PP([(13.3,35.4),(13.3,37.6),(9,37.6),(9,35.4)]),GRV); ground(PP(pu(WELL,(3.1,3.1),wob=.02)),GRV); ground(PP([(4.8,35.7),(4.8,37.2),(1.2,37.4),(1.0,35.9)]),GRV); ground(PP(pu(POND,(5.7,4.1))),GRV)
L.shape(PP([(13.4,35.5),(13.4,37.5),(8.4,37.5),(8.4,35.5)]),GRV,line=0,bev=0); L.shape(PP([(5.6,35.8),(5.6,37.1),(.6,37.3),(.6,36.0)]),GRV,line=0,bev=0)
q=PP(pu(POND,(4.8,3.3))); L.shape(q,'#8f8a86',line=1.4,ink=IK,bev=2); q=PP(pu(POND,(4.4,2.9))); L.shape(q,'#6ba3b0',line=1.2,ink=IK,bev=0,ga=-.18); M=L.clipmask(q); L.stroke([(a,b+3) for a,b in q[24:48]+q[:1]],5,'#4d8495',al=.45,clip=M)
for a,b,w in((-6.4,37.4,1.5),(-3.4,37.2,1.1),(-5.2,39.4,1.8),(-2.4,39.6,1.),(-7.6,38.8,.9)): L.stroke([I(POND[0]+(a+4.6)*.8+w*t,POND[1]+(b-38.6)*.8+.12*math.sin(t*6)) for t in np.linspace(0,1,8)],1.6,'#d6ecec',al=.75,clip=M)
for a,b,R,fl in((-7.2,40.2,7,1),(-6.2,40.9,5.5,0),(-1.4,38.0,6,1),(-2.2,37.0,5,0)):
    x,y=I(POND[0]+(a+4.6)*.8,POND[1]+(b-38.6)*.8); L.shape(ell(x,y,R,R*.55),'#6f9a58',line=1.1,ink=IK,bev=1); L.stroke([(x,y),(x+R*.8,y-R*.3)],1.2,'#4b7044')
    if fl: [L.shape(ell(x+d*2.6,y-3-abs(d)*-1,2.1,3.2),'#f3b6c0',line=.8,ink=IK,bev=.6) for d in(-1,1,0)]
def well():
    u,v=WELL; x,y=I(u,v); R=1.25; kx=R*.9*K*1.414; ky=kx*.5; hh=.93*K*1.15; ST=C('#cdbfae')
    L.shadow(ell(x+5,y+4,kx*1.15,ky*1.2),0,2,6,.42,SH); body=[(x-kx,y-hh)]+[(x-kx*math.cos(t),y+ky*math.sin(t)) for t in np.linspace(0,math.pi,24)]+[(x+kx,y-hh)]; L.shape(body,ST,line=1.5,ink=IK,bev=2,ga=.12); m=L.clipmask(body)
    for j in range(1,3): L.stroke([(x-kx*math.cos(t),y-hh+hh*j/3+ky*math.sin(t)) for t in np.linspace(0,math.pi,20)],1.1,'#8a7a6c',clip=m)
    for j in range(3):
        for i in range(7): t=math.pi*(i+.5*(j%2))/6.5; a,b=x-kx*math.cos(t),y-hh+ky*math.sin(t); L.stroke([(a,b+hh*j/3),(a,b+hh*(j+1)/3)],1.,'#8a7a6c',clip=m)
    L.shape(ell(x,y-hh,kx*1.07,ky*1.1),ST*1.12,line=1.5,ink=IK,bev=1.5); L.shape(ell(x,y-hh,kx*.78,ky*.76),'#3f6f80',line=1.3,ink=IK,bev=0,ga=-.2); L.stroke([(x-9,y-hh+2),(x-2,y-hh+3.5),(x+6,y-hh+2)],1.4,'#bfe0e4',al=.8)
    # posts, winding beam and a little tiled roof, all standing on the same ground plan as the houses
    TP=C('#8f5a36')
    for sg in(-1,1): a0=u+sg*1.22; shp([I(a0-.13,v,3.5),I(a0+.13,v,3.5),I(a0+.13,v,.95),I(a0-.13,v,.95)],TP*(1.1 if sg>0 else .95),1.3,1.2,3,90)
    shp([I(u-1.22,v,2.75),I(u+1.22,v,2.75),I(u+1.22,v,2.5),I(u-1.22,v,2.5)],TP*1.15,1.2,1,4); bx,by=I(u,v,1.75); L.stroke([I(u,v,2.6),(bx,by-7)],1.8,'#d9b274'); L.stroke(ell(bx,by-4,5,6,0,16,180,360),1.4,IR); shp([(bx-6,by-4),(bx+6,by-4),(bx+4.6,by+7),(bx-4.6,by+7)],TP*1.3,1.3,1,5); L.stroke([(bx-5.5,by),(bx+5.5,by)],1.2,IR)
    e,g,h0,h1=1.62,1.35,3.25,4.55; shp([I(u-e,v-g,h0),I(u-e,v,h1),I(u-e,v+g,h0)],TP*.72,1.4,1); Rw=lambda a_,t:I(u-e+2*e*a_,v+g*(1-t),h0+(h1-h0)*t); L.shadow([Rw(0,0),Rw(1,0),(Rw(1,0)[0],Rw(1,0)[1]+8),(Rw(0,0)[0],Rw(0,0)[1]+8)],0,2,3,.35,SH); tiles(Rw,8,4,*RED,9)
    for p0,p1 in((I(u-e,v-g,h0),I(u-e,v,h1)),(I(u-e,v,h1),I(u-e,v+g,h0))): shp([p0,p1,(p1[0],p1[1]+5),(p0[0],p0[1]+5)],TP*1.15,1.2,1)
    for i,d in enumerate((-1.1,-.75,.8,1.12)): bush(x+d*kx,y+ky*(.55 if abs(d)<1 else .1)+2,6,200+i,FLW,3)
job(WELL[0],WELL[1]+.6,well)
for i,(u,v,R) in enumerate(((-10.5,30.5,28),(-13.8,36,30),(-13.5,42,30),(-9,46,28),(-2,47.5,30),(4.5,46,28),(10.6,44,24),(11.6,40.6,17),(11.6,31.4,20),(4.2,29.4,22),(-7,28.6,20),(-19,30,30),(-22,37,30),(4,53,30),(11,51,28),(25,37.5,26),(28,54,32),(25,58,30),(35,43,30),(36,35,26),(-32,-3,28),(-17,-3.4,24),(-36,-9,30),(-29,24.6,28),(-17,24.4,26),(-17,14.4,20),(62,-13.4,26),(75,-6,30),(60,14.6,26),(62,22,30),(32,-46,28),(47,-49,30),(58,-36,30),(1,-44,28),(15,-44,26),(28.4,-41,22),(28.6,-52,24),(45,-31,26),(57,-17,26))): tree(u,v,R,300+i)
for a in((1.0,10.8,33.2,34.0,1),(-12.5,-4.6,31.0,31.8,2),(9.6,12.6,39,39.9,3),(-2.4,2.2,42.4,43.2,4)): bed(*a)
bench(4.4,34.2); bench(-1.6,31.6)
bench(3.6,11.5); bench(33,11.5); bench(-8,11.5)
for a in LAMPS: lamp(*a)
for i in range(34): x=i*62+r.uniform(-14,14); y=338+14*math.sin(x*.011)+r.uniform(-4,10); p_=(x-X0)/(.9*K); q_=(y+14-Y0)/(.45*K); tree((p_-q_)/2,(p_+q_)/2,r.uniform(24,36),700+i,('#2f4f4c','#47704c','#8a9a55'))
fence([(-13.5,-10.6),(28,-10.6)]); fence([(34,-10.6),(62,-10.6)])
for _,f in sorted(T_,key=lambda t:t[0]): f()
# ── dusk: the whole town falls into cool shade, and every window and lamp throws its own warm pool of light ──
hh,ww=L.a.shape[:2]; q8=8; lm=np.zeros((hh//q8,ww//q8),np.float32); yy,xx=np.mgrid[0:hh//q8,0:ww//q8].astype(np.float32); xx=xx*q8/S; yy=yy*q8/S
for x,y,R,a in LM:
    if -90<x<W+90 and -90<y<H+90: lm=1-(1-lm)*(1-a*.80*np.exp(-((xx-x)/R)**2-((yy-y)/(R*.75))**2))
lm=cv2.resize(lm,(ww,hh))[...,None].clip(0,1); Y_=(np.arange(hh)/S)[:,None,None]; sk=np.clip((Y_-300)/90,0,1); im=L.a[...,:3]/255; lum=im.mean(-1,keepdims=True)
amb=np.array([.76,.69,.84],np.float32)*(1+.10*np.clip(1-(Y_-300)/500,0,1)); lit=np.array([1.22,1.03,.76],np.float32); keep=np.clip((lum-.72)*3,0,1)*np.clip((im[...,:1]-im[...,2:])*2.2,0,1)
t=np.maximum(lm,keep); im=im*(amb*(1-t)+lit*t)*sk+im*(1-sk); im=1-(1-im)*(1-lm*np.array([.20,.11,.02],np.float32)*sk); L.a[...,:3]=im.clip(0,1)*255
finish(L,(W*.63,150),warm=.16,bloom=.30,vig=.18)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/map3.png',A_)
if S==2: cv2.imwrite(PA+'homes/map.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,86])
f=lambda *a:[round(q*1376/1366) for q in I(*a)]; print(json.dumps(dict(nursery=f(6.3,0,6),pet=f(16.5,0,5.6),florist=f(25,0,6.6),market=f(13,6.6,4.2),home=f(7.2,23,6.4),flats=f(23.6,21.4,5),walk=[f(*a) for a in((1,9.6),(9,9.6),(17.8,9.6),(25,9.4),(17.8,18),(17.8,28),(17.8,36))])))
