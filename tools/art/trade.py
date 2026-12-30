"""The flower market stall: a timber booth open to the street, shelves at the back, a broad counter in front and the iron scales: coins in one pan, flowers in the other. The plants are live pictures laid on in the app."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read(); a_=src.index('# ── floor and ceiling'); exec(src[:a_]); TM=C('#a3693f'); OAK=C('#cd9259'); IR=C('#5d6468'); BRS='#e0a63f'
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
B=Bk(ZB)
# ── the street outside, soft and far ──
for hx,hy,hw,hh,wa,ro,sd in((60,560,150,210,'#f1dcb4','#b0603c',1),(215,560,130,170,'#e8cfa4','#a4533a',4),(1305,560,150,205,'#f3e2c2','#8a4632',3),(1160,560,130,175,'#ecd8b0','#b0603c',7)): house(O,hx,hy,hw,hh,wa,ro,.30,sd)
O.shape(rect(-10,545,W+10,H+10),'#bfa58c',line=0,bev=0,ga=.1); r=np.random.default_rng(4)
for j in range(7):
    y=552+j*j*2.6+j*9; h_=9+j*4.5; w_=34+j*12; x=-r.uniform(0,30)
    while x<W: O.shape(rnd(rect(x+1.5,y,x+w_*r.uniform(.85,1.1)-1.5,y+h_),4),mix('#cdb79c','#b09a88',r.uniform()),line=1,ink=(130,106,90),bev=2,ga=.05); x+=w_
a=O.a.copy(); O.a=cv2.GaussianBlur(a,(0,0),.9*S); L.a=O.a.copy()
# a striped awning edge of the next stall on the right
for i in range(6): L.shape([(1262+i*20,236),(1282+i*20,236),(1290+i*22,300),(1268+i*22,300)],('#f6ead0','#8db0ae')[i%2],line=1.4,ink=(110,92,70),bev=1.5,ga=.1); L.shape(ell(1279+i*22,300,11,9,0,20,0,181),('#f6ead0','#8db0ae')[i%2],line=1.4,ink=(110,92,70),bev=1.5)
# ── the booth: board wall at the back, side posts, roof ──
x0,x1=-2.55,2.55; q=m_(B,box(x0,x1,0,2.55)); BW=L.clipmask(q); L.shadow(q,0,6,14,.35,SH); L.shape(q,C('#577f84')*.9,line=2,ink=IK,bev=0,ga=.06); r=np.random.default_rng(2); n=17
for i in range(n): a=x0+(x1-x0)*i/n; shp(m_(B,box(a+.004,a+(x1-x0)/n-.004,0,2.55)),C('#6d979a')*r.uniform(.95,1.05),1.3,1.6,i,90,clip=BW)
rf=P([(x0-.25,2.62,ZB),(x1+.25,2.62,ZB),(3.3,2.62,2.6),(-3.3,2.62,2.6)]); L.shape(rf,TM*.82,line=2,ink=IK,bev=0,ga=-.15,tex=grain(0,.8,3)); RM=L.clipmask(rf)
for i in range(13): z=ZB-(ZB-2.6)*i/13; L.stroke([p(-3.4,2.62,z),p(3.4,2.62,z)],1.5,TM*.45,clip=RM)
for t in(-1.55,0,1.55): shp(P([(t-.08,2.60,ZB),(t+.08,2.60,ZB),(t+.08,2.60,2.6),(t-.08,2.60,2.6)]),TM*.95,1.8,3,int(t*5),90,clip=RM)
L.shadow(m_(B,box(x0,x1,2.28,2.55)),0,4,12,.45,SH,clip=BW); shp(m_(B,box(x0-.06,x1+.06,2.34,2.66)),TM*1.05,2,3,7)
# shelves
SH_=[]
def shelf(a,b,y):
    L.shadow(m_(B,box(a+.04,b,y-.17,y-.04)),2,5,7,.42,SH,clip=BW)
    for t in(.12,.88): x=a+(b-a)*t; shp(P([(x-.03,y,ZB),(x+.03,y,ZB),(x+.03,y-.18,ZB),(x-.03,y-.18,ZB)]),TM,1.5,2)
    s.box(L,a,b,y-.055,y,ZB-.30,ZB,OAK*1.12,int(y*30),0); SH_.append((p(a,y,ZB-.15),p(b,y,ZB-.15)))
shelf(-2.38,-.30,1.72); shelf(-2.38,-.30,1.06); shelf(.30,2.38,1.72); shelf(.30,2.38,1.06)
for sg in(-1,1): shp(m_(B,box(*sorted((sg*2.55,sg*2.38)),0,2.36)),TM*1.05,1.9,3,8+sg,90)      # corner posts that carry the back beam
# front posts and braces, and the front beam they hold
shp(m_(Bk(3.75),box(-3.4,3.4,2.46,2.66)),TM*1.08,2,3,11)
for sg in(-1,1):
    x=sg*2.62; z=3.75; shp(P([(x-sg*.10,1.98,z),(x-sg*.10,1.76,z),(x-sg*.74,2.50,z),(x-sg*.56,2.56,z)]),TM*1.05,1.9,3,3,45); L.shadow(m_(Bk(z),box(x-.13,x+.16,0,2.7)),5,0,8,.3,SH); s.box(L,x-.14,x+.14,0,2.8,z-.13,z+.13,TM*1.12,20+sg,90)
space.setback(L,.55,.06)
# ── the counter ──
cy=.92; c0,c1=3.62,1.42; L.shadow(P([(-3.6,cy,c0),(3.6,cy,c0),(3.6,cy+.03,c0),(-3.6,cy+.03,c0)]),0,-6,11,.6,SH); q=P([(-3.6,cy,c0),(3.6,cy,c0),(3.6,cy,c1),(-3.6,cy,c1)]); L.shape(q,OAK*1.1,line=2,ink=IK,bev=0,ga=.10); CM=L.clipmask(q); r=np.random.default_rng(6); n=6; zs=[1/(1/c0+(1/c1-1/c0)*(t**1.12)) for t in np.linspace(0,1,n+1)]
for i in range(n):
    b,a=zs[i],zs[i+1]; x=-3.6
    while x<3.6: n_=3.61; shp(P([(x+.003,cy,b-.003),(n_-.003,cy,b-.003),(n_-.003,cy,a+.003),(x+.003,cy,a+.003)]),C('#c98f57')*r.uniform(1.0,1.12),1.4,1.6,int(r.integers(999)),0,clip=CM); x=n_
shp(P([(-3.6,cy,c1),(3.6,cy,c1),(3.6,cy-.3,c1),(-3.6,cy-.3,c1)]),OAK*.86,2.2,4,4)
# a linen runner with a green stripe and little stitched flowers
rq=lambda a,b,za,zb:P([(a,cy,za),(b,cy,za),(b,cy,zb),(a,cy,zb)]); L.shadow(rq(-1.16,1.16,2.86,1.86),1,4,5,.42,SH); L.shape(rq(-1.16,1.16,2.86,1.86),'#fbeecd',line=1.9,ink=IK,bev=2,ga=.08,tex=cloth(.5,3)); RQ=L.clipmask(rq(-1.16,1.16,2.86,1.86))
for a,b in((2.78,2.70),(1.98,1.93)): L.shape(rq(-1.16,1.16,a,b),'#688f94',line=1.1,ink=(96,112,76),bev=0,ga=0,clip=RQ)
for sg in(-1,1):
    for zz in np.arange(1.88,2.86,.045): L.stroke(P([(sg*1.16,cy,zz),(sg*1.24,cy,zz-.01)]),1.7,'#e6d5ae')
    for zz,c in((2.50,'#c98362'),(2.28,'#688f94'),(2.10,'#c98362')):
        [L.shape(P([(sg*1.00+.035*math.cos(a)+.026*math.cos(b),cy,zz+.045*math.sin(a)+.034*math.sin(b)) for b in np.linspace(0,6.28,14)]),c,line=1,ink=C(c)*.6,bev=0,ga=0,clip=RQ) for a in np.linspace(0,6.28,6)[:5]]; L.shape(P([(sg*1.00+.02*math.cos(b),cy,zz+.026*math.sin(b)) for b in np.linspace(0,6.28,12)]),'#efc56a',line=0,bev=0,ga=0,clip=RQ)
# ── the scales ──
Z=2.36; k=s.k(Z)*.70; X0,Y0=p(0,cy,Z); m=lambda u,v:(X0+u*k,Y0-v*k); K=(38,34,36); met=lambda q,c=1.,b=5: L.shape(q,IR*c,line=2.2,ink=K,bev=b,bk=.95,g=(1,.1),ga=.22)
L.shadow(ell(X0+10,Y0+4,.40*k,.10*k),4,4,8,.5,SH)
finish(L,(W*.80,60),warm=.10,bloom=.14,vig=.14,sat=1.05); BG=L; CLEAN=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); PARTS={}; PR='/Users/ishani/Desktop/Projects/potted/assets/homes/'
def part(n):                                                                           # cut the finished layer out as its own picture
    global L; a=L.a; al=a[...,3]; ys,xs=np.where(al>.004); y0,y1,x0_,x1_=ys.min(),ys.max()+1,xs.min(),xs.max()+1; c=a[y0:y1,x0_:x1_]; A=c[...,3:]; rgb=c[...,:3]/np.maximum(A,1e-4)*np.array([1.03,1.,.95],np.float32); im=np.dstack([rgb[...,::-1].clip(0,255),A[...,0]*255]).round().astype(np.uint8)
    if S==2: cv2.imwrite(PR+f'scale_{n}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,90])
    PARTS[n]=[round(float(v)/S,1) for v in(x0_,y0,x1_-x0_,y1-y0)]; BG.over(L); L=Layer(W,H)
L=Layer(W,H)
def turned(pr,c=1.):                                                                   # profile of (half width, height)
    l=[m(-w,v) for w,v in pr]; r_=[m(w,v) for w,v in pr[::-1]]; met(smooth(l,False,5).tolist()+smooth(r_,False,5).tolist(),c,6)
L.shape(ell(X0,Y0-4,.37*k,.085*k),IR*.8,line=2.2,ink=K,bev=4,bk=.8); L.shape(ell(X0,Y0-14,.35*k,.078*k),IR*1.12,line=2.,ink=K,bev=4,bk=.9); L.shape(ell(X0,Y0-23,.26*k,.055*k),IR*1.0,line=1.9,ink=K,bev=4,bk=.9)
turned([(.23,.085),(.16,.13),(.085,.20),(.060,.27)]); turned([(.055,.26),(.085,.30),(.055,.345)],1.15); turned([(.043,.34),(.036,.60),(.036,1.00),(.045,1.24)],1.05)
[L.shape(rnd([m(-w,v),m(w,v),m(w,v+.035),m(-w,v+.035)],3),C(BRS),line=1.9,ink=K,bev=3,bk=.9) for w,v in((.062,.355),(.060,1.20))]
part('stand')
beam_=lambda sg:smooth([m(0,1.37),m(sg*.16,1.40),m(sg*.36,1.36),m(sg*.60,1.27),m(sg*.80,1.235),m(sg*.90,1.26),m(sg*.90,1.215),m(sg*.80,1.18),m(sg*.60,1.205),m(sg*.36,1.275),m(sg*.16,1.30),m(0,1.27)],False,7)
for sg in(-1,1): met(beam_(sg),1.10,5)
turned([(.060,1.23),(.075,1.27),(.078,1.38),(.060,1.42)],1.1); L.shape(ell(*m(0,1.325),.040*k,.040*k),BRS,line=1.9,ink=K,bev=4,bk=.95); turned([(.032,1.42),(.048,1.47),(.026,1.52)],1.1); L.shape(ell(*m(0,1.575),.055*k,.060*k),BRS,line=2,ink=K,bev=6,bk=.95)
for sg in(-1,1): L.stroke(ell(*m(sg*.86,1.215),7,7),4.8,K,True); L.stroke(ell(*m(sg*.86,1.215),7,7),2.4,IR*1.5,True)
part('beam')
def chain(a,b):
    a,b=np.array(a),np.array(b); d=np.hypot(*(b-a)); an=math.atan2(*(b-a)[::-1]); n=int(d/8.6)
    for i in range(n): c=a+(b-a)*(i+.5)/n; q=ell(*c,5.4,2.9 if i%2 else 1.2,an,18); L.stroke(q,3.6,K,True); L.stroke(q,1.7,IR*1.65,True)
PAN={}
def pan(sg,v):
    u=sg*.86; hx,hy=m(u,1.20); top=(hx,hy+5); r_=.36*k; ry=.085*k; a,b=m(u,v)
    chain(top,(a,b-ry)); q=[(a+r_*math.cos(t),b+r_*.36*math.sin(t)) for t in np.linspace(0,math.pi,40)]; met(q,.95,7); L.shape(ell(a,b,r_,ry),IR*1.45,line=2.1,ink=K,bev=3,bk=.6); L.shape(ell(a,b+2,r_*.88,ry*.78),IR*.92,line=1.4,ink=K,bev=0,ga=-.35)
    return a,b,r_,ry,top
def rest(a,b,r_,ry,top):
    for sg in(-1,1): chain(top,(a+sg*r_*.93,b+ry*.2))
def coin(x,y,R,ry,t=9):
    e=lambda dy:ell(x,y+dy,R,ry); q=cv2.convexHull(np.array(np.vstack([e(0),e(t)]),np.float32))[:,0]; L.shape(q,'#c98b32',line=1.8,ink=IK,bev=3,bk=.8,g=(1,0),ga=.2); [L.stroke([(x+R*u,y+ry*math.sqrt(1-u*u)+1),(x+R*u,y+ry*math.sqrt(1-u*u)+t-1)],1,'#8a5a1e') for u in np.linspace(-.85,.85,11)]; L.shape(e(0),'#efbe52',line=1.7,ink=IK,bev=3,bk=.7); L.stroke(ell(x,y,R*.78,ry*.78),1.3,'#b57a2a',True)
    for t_ in np.linspace(0,6.28,6)[:5]: L.shape(ell(x+R*.34*math.cos(t_),y+ry*.34*math.sin(t_),R*.19,ry*.19),'#c98b32',line=0,bev=0,ga=0)
A1=pan(-1,.36); a,b,R,ry,_=A1
for x,y in((-44,-6),(42,-8),(0,-3),(-24,-17),(24,-18),(-46,-17),(2,-29),(-20,-31),(3,-42)): coin(a+x,b+y,27,10)
rest(*A1); part('left'); A2=pan(1,.36); PAN=A2; rest(*A2); part('right')
A_=BG.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/trade_all.png',A_); cv2.imwrite('rooms/trade.png',CLEAN)
if S==2: cv2.imwrite(PR+'trade.webp',CLEAN,[cv2.IMWRITE_WEBP_QUALITY,88])
f=lambda q:[round(float(v),1) for v in q]; print(json.dumps(dict(parts=PARTS,pivot=f(m(0,1.325)),hooks=[f(m(-.86,1.215)),f(m(.86,1.215))],shelves=[(f(a),f(b)) for a,b in SH_],pan=f(A2[:3]),counter=[f(p(0,cy,c0))[1],f(p(0,cy,c1))[1]])))
