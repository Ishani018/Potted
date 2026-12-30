"""The foster room behind the pet shop: window seat with two hideaways, cat tree, towels and toys, daisy beds, soft beds and the paw rug. Same kit as the home."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read(); a_=src.index('# ── floor and ceiling'); d_=src.index('# the front door in the left wall'); b_=src.index("# right wall: every flat's door")
exec(src[:a_]); PAL=dict(wall='#fcdcae',leaf='#efbd80',fl='#fffaf0',ht='#ec7f68',foot='#f5e0b4',door='#a9683c',tim='#b9804e',floor=('#d3a068','#c28a54')); PALS['1b']=PAL; exec(src[a_:d_]); exec(src[d_:b_].replace('LFT','RGT').replace("'living'","'shop'"))
TM=C(PAL['tim']); BRS='#e0a63f'; OAK=C('#a5673a'); GR=C('#a88fae'); TM=C('#8a5231'); T='../fu/qh_green/green_'
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11); foot(B,-X,X,BW,1.,50)
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
win(B,-2.06,.74,1.10,1.62,148,44,4,(1.36,))
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for x in(-.96,): L.shadow(m_(B,box(x-.07,x+.13,0,CE)),5,0,7,.26,SH,clip=BW); tim(B,x-.09,x+.09,0,CE-.2,1.06,90,83)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
rafters((-.96,1.23))
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
sunwin(-2.06,.74,1.10,1.62,ZB,.34,4,(1.36,))
space.setback(L,.50,.05)
# ── the window seat ──
bx0,bx1,bz0,bz1,bh=-3.30,-1.08,5.38,6.03,.56; L.shadow(P([(bx0,0,bz0-.12),(bx1+.08,0,bz0-.12),(bx1+.12,0,bz1),(bx0,0,bz1)]),3,2,8,.48,SH,clip=FL); s.box(L,bx0,bx1,0,bh-.10,bz0,bz1,GR*1.02,40,0); F=lambda u,v:p(u,v,bz0)
def cubby(c):
    w,h=.24,.14; hole=[(c+w*math.cos(t),h+.02+w*.9*math.sin(t)) for t in np.linspace(0,math.pi,30)]+[(c-w,.05),(c+w,.05)]; q=m_(F,[(c+(w+.05)*math.cos(t),h+.02+(w+.03)*.9*math.sin(t)) for t in np.linspace(0,math.pi,30)]+[(c-w-.05,.05),(c+w+.05,.05)]); shp(q,TM*1.35,1.8,2.5,3); q=m_(F,hole); L.shape(q,'#53372a',line=1.7,ink=IK,bev=0,ga=-.2); cm=L.clipmask(q); a,b=F(c,.05); L.shape(smooth([(a-38,b+2),(a-37,b-9),(a-16,b-13),(a+16,b-13),(a+37,b-9),(a+38,b+2)],True,5),'#e9b49a',line=1.5,ink=IK,bev=3,clip=cm)
cubby(-2.78); cubby(-1.62)
for c in(-2.20,): shp(m_(F,box(c-.24,c+.24,.08,bh-.16)),GR*.84,1.4,0,2); shp(m_(F,box(c-.19,c+.19,.12,bh-.20)),GR*1.10,1.2,2.5,6); x,y=F(c,.24); paw(L,x,y,11,GR*1.5)
def cush(x0,x1,y0,y1,z0,z1,c,sd):                                                     # a padded seat with piping and buttons
    q=P([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)]); L.shape(rnd(q,7),C(c)*1.06,line=1.8,ink=IK,bev=3,ga=.05,tex=cloth(.4,sd)); q=P([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)]); L.shape(rnd(q,7),C(c)*.95,line=1.9,ink=IK,bev=4,ga=.12,tex=cloth(.4,sd+1))
cush(bx0,-2.22,bh-.10,bh,bz0-.03,bz1,'#f1e3c4',1); cush(-2.20,bx1+.03,bh-.10,bh,bz0-.03,bz1,'#f1e3c4',2)
for x_,w_,c,sd in((-3.0,.40,'#8db0ae',0),(-2.68,.36,'#d98f74',1),(-1.40,.40,'#f3e6c8',2)):
    a,b=p(x_,bh,5.86); k=s.k(5.86); W_=w_*k; an=(-.12,.10,.14)[sd]; q=[(a+u*W_*math.cos(an)-v*W_*math.sin(an),b-W_*.40+u*W_*math.sin(an)+v*W_*math.cos(an)) for u,v in((-.50,-.50),(-.2,-.44),(.2,-.44),(.50,-.50),(.45,0),(.50,.44),(0,.40),(-.50,.44),(-.45,0))]; q=smooth(q,True,5); L.shadow(q,4,3,5,.35,SH); L.shape(q,c,line=1.8,ink=IK,bev=6,bk=.6,ga=.1,tex=cloth(.5,sd)); cm=L.clipmask(q)
    if sd==0:
        for t in np.linspace(-.5,.5,7): L.stroke([(a+t*W_-3,b-W_),(a+t*W_+3,b+4)],2,'#dfe3b4',clip=cm,al=.7); L.stroke([(a-W_*.6,b-W_*.4+t*W_),(a+W_*.6,b-W_*.4+t*W_)],2,'#dfe3b4',clip=cm,al=.7)
        L.stroke(q,1.8,IK,True)
    else: paw(L,a,b-W_*.42,W_*.20,'#fbeeda' if sd==1 else '#cf8f74',clip=cm)
# ── towels and toys on the right ──
lo=open('lounge.py').read(); i=lo.index('# ── low cupboard'); j=lo.index('# ── cat tree'); cup=lo[i:j]; cup=cup[:cup.index('def jar(')].replace('cx0,cx1,cz0,cz1,ch=1.34,3.08','cx0,cx1,cz0,cz1,ch=1.42,3.10'); exec(cup)
y=1.52; L.shadow(m_(B,box(1.45,3.12,y-.14,y-.03)),2,5,6,.4,SH,clip=BW)
for x in(1.62,2.90): shp(P([(x-.03,y,ZB),(x+.03,y,ZB),(x+.03,y-.17,ZB),(x-.03,y-.17,ZB)]),TM,1.5,2)
s.box(L,1.42,3.08,y-.05,y,ZB-.26,ZB,OAK*1.1,12,0)
for x_,cs in((1.68,('#8db0ae','#f3e6c8','#d98f74','#f3e6c8')),(2.10,('#e9b49a','#f3e6c8','#8fa9a8'))):
    a,b=p(x_,y,ZB-.14); k=s.k(ZB-.14)
    for j_,c in enumerate(cs): h_=.072*k; q=rnd(rect(a-.185*k,b-h_*(j_+1),a+.185*k,b-h_*j_),4.5); L.shape(q,c,line=1.6,ink=IK,bev=3.5,bk=.6,tex=cloth(.5,j_)); L.stroke([(a+.10*k,b-h_*(j_+1)+2),(a+.10*k,b-h_*j_-2)],1.6,C(c)*.72)
a,b=p(2.66,y,ZB-.14); basket(L,a,b-36,38,8,32,36,'#b98149',4,10,5); 
for dx,dy,r_,c in((-18,-38,10,'#d9694a'),(1,-42,11,'#e8c872'),(20,-37,10,'#7ea0a8')): L.shape(ell(a+dx,b+dy,r_,r_),c,line=1.6,ink=IK,bev=4,bk=.8)
L.shape(ell(a,b-36,38,8,0,40,0,181),'#b98149',line=0,bev=0,al=0)
x,y_=p(2.26,ch,5.74); L.shadow(ell(x+3,y_,30,5),0,1,3,.4,SH); s.pot(L,2.26,ch,5.74,.15,.10,'#d98f74',4); sprite(L,'/Users/ishani/Desktop/Projects/potted/assets/plants/daisy_3.webp',x,y_-21,56)
# ── cat tree ──
j=lo.index('# ── cat tree'); k_=lo.index('# ── the braided rug'); exec(lo[j:k_].replace('TX,TZ=-2.40,5.25','TX,TZ=.22,5.35').replace("pad='#d99a8a'","pad='#a88fae'"))
# ── the paw rug ──
def blobp(cx,cz,pts,sc): return P([(cx+u*sc[0],0,cz+v*sc[1]) for u,v in smooth(pts,True,8)])
RC=(.02,3.62); e=lambda f,dy=0:P([(RC[0]+1.36*f*(1+.007*math.sin(30*t))*math.cos(t),0,RC[1]+.56*f*(1+.007*math.sin(30*t))*math.sin(t)) for t in np.linspace(0,2*math.pi,260)])
L.shadow(e(1.),0,4,6,.45,SH); L.shape(e(1.),'#f4e6ca',line=2,ink=IK,bev=4,ga=.05,tex=cloth(.6,1)); L.stroke(e(.93),1.6,'#d9c199',True)
PW=C('#b9785a'); pw=lambda q:L.shape(q,PW,line=1.5,ink=PW*.6,bev=3,ga=.06,tex=cloth(.7,3))
pw(blobp(*RC,[(0,.02),(.36,-.16),(.62,-.46),(.44,-.72),(0,-.62),(-.44,-.72),(-.62,-.46),(-.36,-.16)],(.92,.50)))
for u,v,rx,rz in((-.84,.10,.17,.115),(-.32,.46,.19,.125),(.32,.46,.19,.125),(.84,.10,.17,.115)): pw(P([(RC[0]+u+rx*math.cos(t),0,RC[1]+.03+v*.62+rz*math.sin(t)) for t in np.linspace(0,6.28,40)]))
SEAT={}
def soft(id_,x,z,rx,rz,h,c,cu,pat=0,sq=0):
    """a round or squared pet bed: a fat rolled rim, a cushion sunk inside"""
    pw_=(lambda t:(math.copysign(abs(math.cos(t))**.5,math.cos(t)),math.copysign(abs(math.sin(t))**.5,math.sin(t)))) if sq else (lambda t:(math.cos(t),math.sin(t))); el=lambda f,y:[p(x+rx*f*pw_(t)[0],y,z+rz*f*pw_(t)[1]) for t in np.linspace(0,2*math.pi,70)]
    L.shadow(el(1.08,0),4,4,7,.48,SH); out=cv2.convexHull(np.array(el(1.0,.05)+el(.97,h)+el(.94,0),np.float32))[:,0]; L.shape(out,C(c)*.94,line=2.1,ink=IK,bev=8,bk=.7,ga=.12,tex=cloth(.6,int(x*9))); cm=L.clipmask(out)
    if pat:
        th_=np.linspace(math.pi,2*math.pi,400); ar_=np.array([(p(x+rx*.985*pw_(t)[0],h*.50,z+rz*.985*pw_(t)[1])) for t in th_]); d_s=np.r_[0,np.cumsum(np.hypot(*np.diff(ar_,axis=0).T))]
        for f_ in np.linspace(.13,.87,7): a,b=ar_[np.searchsorted(d_s,f_*d_s[-1])]; paw(L,a,b,6.5,mix(c,'#fff6e4',.62),clip=cm)
    L.shape(el(.97,h),C(c)*1.10,line=1.5,ink=C(c)*.5,bev=5,bk=.7,ga=.04,tex=cloth(.5,2)); L.shape(el(.82,h-.02),C(c)*.62,line=1.7,ink=IK,bev=0); q=el(.79,h-.04); L.shape(q,cu,line=1.4,ink=C(cu)*.6,bev=6,bk=.5,ga=.08,tex=cloth(.6,4)); SEAT[id_]=p(x,h-.06,z-rz*.18)
def daisy(id_,x,z,r):
    L.shadow(s.disc(x,0,z,r*1.05),4,4,7,.48,SH); n=9
    for i in sorted(range(n),key=lambda i:-math.sin(i*2*math.pi/n+.35)):
        t=i*2*math.pi/n+.35; cx_,cz_=x+r*.64*math.cos(t),z+r*.64*math.sin(t); ell_=lambda y,f:[p(cx_+f*r*(.42*math.cos(a)*math.cos(t)-.30*math.sin(a)*math.sin(t)),y,cz_+f*r*(.42*math.cos(a)*math.sin(t)+.30*math.sin(a)*math.cos(t))) for a in np.linspace(0,6.28,34)]
        q=cv2.convexHull(np.array(ell_(0,1.)+ell_(.13,.95),np.float32))[:,0]; L.shape(q,'#f3c9bb',line=1.9,ink=IK,bev=7,bk=.55,ga=.12,tex=cloth(.3,i)); a,b=np.array(p(x+r*.42*math.cos(t),.13,z+r*.42*math.sin(t))),np.array(p(x+r*.80*math.cos(t),.13,z+r*.80*math.sin(t))); L.stroke([a,b],1.5,'#d9c4a0')
    q=cv2.convexHull(np.array(s.disc(x,.08,z,r*.31)+s.disc(x,.17,z,r*.28),np.float32))[:,0]; L.shape(q,'#dfa15a',line=1.9,ink=IK,bev=6,bk=.6,tex=cloth(.8,2)); SEAT[id_]=p(x,.15,z-r*.12)
soft('greenBed',-1.42,4.62,.50,.33,.20,'#ecb95a','#f1e3c4',1); soft('greenDog',1.36,4.70,.54,.33,.18,'#688f94','#f1e3c4',0,1)
daisy('flowerR',2.62,4.60,.44); daisy('flowerL',-2.06,3.52,.56); soft('pinkBed',1.98,3.50,.50,.34,.20,'#e3a196','#f8e4d4',1,1)
# a ball of wool, a bone, a toy mouse
def wool(x,z,r,c): k=s.k(z); a,b=p(x,r,z); R=r*k; L.shadow(ell(a+4,b+R,R,R*.3),0,1,3,.42,SH); q=ell(a,b,R,R); L.shape(q,c,line=1.8,ink=IK,bev=5,bk=.8); cm=L.clipmask(q); [L.stroke(ell(a+u*R,b+v*R,R*.95,R*.55,an,30),1.5,C(c)*.68,True,clip=cm) for u,v,an in((-.4,0,.6),(.4,.2,.6),(0,-.5,-.7),(.2,.7,-.7),(0,0,-.7))]
wool(-1.62,3.98,.085,'#7ea0a8'); wool(1.28,4.12,.075,'#d98f74')
a,b=p(-1.62,0,3.18); q=lambda u,v:(a+u*math.cos(.22)-v*math.sin(.22),b+u*math.sin(.22)+v*math.cos(.22)); bn=smooth([q(*w_) for w_ in((-15,-5),(15,-5),(21,-12),(31,-9),(29,0),(31,9),(21,12),(15,5),(-15,5),(-21,12),(-31,9),(-29,0),(-31,-9),(-21,-12))],True,5); L.shadow(bn,3,4,3,.42,SH); L.shape(bn,'#f6ead0',line=1.9,ink=IK,bev=4)
SEAT['bench']=p(-2.06,bh,5.60); SEAT['cubbyL']=F(-2.78,.05); SEAT['cubbyR']=F(-1.62,.05); SEAT['pawRug']=p(.06,0,3.50); SEAT['treeHouse']=p(TX-.28,1.38,TZ-.05); SEAT['playpen']=p(TX+.30,1.12,TZ)
finish(L,(W*.24,60),warm=.10,bloom=.13,vig=.15,sat=1.05)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/foster.png',A_)
if S==2: cv2.imwrite('/Users/ishani/Desktop/Projects/potted/assets/homes/foster.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,88])
print({k:(round(a*1677/1366),round(b*938/768)) for k,(a,b) in SEAT.items()},DOORS)
