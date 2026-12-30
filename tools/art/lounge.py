"""The pet lounge: window, leads on pegs, a cat tree, a low cupboard of toys and treats, and a big braided rug with room for everyone. Same kit as the flats."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read(); a_=src.index('# ── floor and ceiling'); b_=src.index('# right wall: a window')
exec(src[:a_]); PAL=dict(wall='#dcc3a4',leaf='#98996e',fl='#f6ead2',ht='#cf8f62',foot='#66714c',door='#55704c',tim='#6b4029'); PALS['1b']=PAL; exec(src[a_:b_])
TM=C(PAL['tim']); BRS='#e0a63f'; OAK=C('#a5673a'); win(RGT,4.75,.46,1.02,1.62,190,31,2,(1.32,))
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11); foot(B,-X,X,BW,1.,50)
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
win(B,-1.28,.60,1.02,1.60,148,44)
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
# ── leads on their pegs ──
q=m_(B,box(-.28,.98,1.92,2.05)); L.shadow(q,2,4,5,.4,SH,clip=BW); shp(rnd(q,4),OAK*1.05,1.9,3,4)
for i,(c,ln,kind) in enumerate((('#b4573f',.50,0),('#5f7f92',.62,1),('#6f8a55',.46,0),('#d39a45',.56,1))):
    u=-.12+i*.32; x,y=B(u,1.955); k=148; h=ln*k; pts=smooth([(x-2,y),(x-13,y+h*.5),(x-6,y+h*.92),(x+6,y+h*.92),(x+13,y+h*.5),(x+2,y)],False,8); L.shadow([(a+4,b) for a,b in pts],0,3,4,.22,SH,clip=BW); L.stroke(pts,7,IK); L.stroke(pts,4.4,c); L.stroke([(a-1,b) for a,b in pts],1.2,C(c)*1.3)
    if kind: L.shape(ell(x,y+h*.96+7,7,7),BRS,line=1.7,ink=IK,bev=2.5,bk=.8); L.stroke([(x-3,y+h*.96+7),(x+3,y+h*.96+7)],1.4,'#8a5a1e')
    else:
        a,b=x,y+h*.96+7; L.shape(rnd(rect(a-9,b-3,a+9,b+3),2.5),'#f4e6c8',line=1.6,ink=IK,bev=0); [L.shape(ell(a+s_*9,b+t*3.4,4,4),'#f4e6c8',line=1.5,ink=IK,bev=0) for s_ in(-1,1) for t in(-1,1)]; L.shape(rect(a-10,b-2,a+10,b+2),'#f4e6c8',line=0,bev=0)
    L.shape(ell(x,y,5.5,5.5),TM*1.7,line=1.7,ink=IK,bev=2.5,bk=.8)
for w_,z,x in((0,ZB,0),): sunwin(-1.28,.60,1.02,1.6,ZB,.40)
# ── low cupboard with cubbies ──
cx0,cx1,cz0,cz1,ch=1.34,3.08,5.50,6.02,.98; L.shadow(P([(cx0-.08,0,cz0-.10),(cx1+.05,0,cz0-.10),(cx1+.05,0,cz1),(cx0-.12,0,cz1)]),-2,2,8,.5,SH,clip=FL)
s.box(L,cx0,cx1,.06,ch-.06,cz0,cz1,OAK*.92,40,0); F=lambda u,v:p(u,v,cz0); w=(cx1-cx0)/3
for i in range(3):
    a,b=cx0+i*w+.04,cx0+(i+1)*w-.04
    if i!=1:
        shp(m_(F,box(a,b,.12,ch-.12)),OAK*1.02,1.7,2.5,i,90); shp(m_(F,box(a+.07,b-.07,.20,ch-.20)),OAK*1.14,1.3,3,i+4,90); x,y=F(b-.035 if i==0 else a+.035,.60); L.shape(ell(x,y,3.6,3.6),BRS,line=1.4,ink=IK,bev=1.5); x,y=F((a+b)/2,.52); paw(L,x,y,11,OAK*.72)
    else:
        L.shape(m_(F,box(a,b,.12,ch-.12)),'#4a2c1c',line=1.7,ink=IK,bev=0,ga=.3); shp(m_(F,box(a,b,.50,.54)),OAK*1.1,1.5,1.5,9)
        x,y=F((a+b)/2,.13); basket(L,x,y-33,34,7,29,33,'#b98149',4,9,3)
        for dx,dy,c in((-15,-40,'#b4573f'),(5,-44,'#e8c872'),(20,-38,'#6f8a92')): L.shape(ell(x+dx,y+dy,9,9),c,line=1.6,ink=IK,bev=3.5,bk=.8)
        x,y=F((a+b)/2,.545); 
        for j,c in enumerate(('#8da07c','#d9a48e','#c9b27e')): L.shape(rnd(rect(x-30,y-9-j*9,x+30-j*5,y-j*9),4),c,line=1.5,ink=IK,bev=3,tex=cloth(.3,j))
shp(m_(F,box(cx0-.02,cx1+.02,0,.09)),TM*1.05,1.7,2,7); s.box(L,cx0-.05,cx1+.05,ch-.06,ch,cz0-.05,cz1,OAK*1.08,50,0,top=1.2)
def jar(u,z,h,r,lid,tr,sd):
    x,y=p(u,ch,z); k=s.k(z); H_,R=h*k,r*k; L.shadow(ell(x+3,y,R*1.05,R*.24),0,1,3,.42,SH); L.shape([(x+R*math.cos(t),y+R*.20*math.sin(t)) for t in np.linspace(0,math.pi,20)]+[(x-R,y-H_*.8),(x-R*.78,y-H_),(x+R*.78,y-H_),(x+R,y-H_*.8)],'#dfe3d3',line=1.8,ink=IK,bev=3,bk=.5,g=(-1,.2),ga=.14)
    r_=np.random.default_rng(sd)
    for row in range(4):
        for j in range(4): a,b=x-R*.66+j*R*.44+(row%2)*R*.12-2,y-3-row*H_*.16; L.shape(rnd(rect(a-R*.20,b-H_*.065,a+R*.20,b+H_*.065),3),C(tr)*r_.uniform(.9,1.1),line=1.2,ink=IK,bev=1.5)
    L.stroke([(x-R*.72,y-H_*.74),(x-R*.72,y-H_*.25)],2.6,'#ffffff',al=.6); L.shape(rnd(rect(x-R*.86,y-H_-8,x+R*.86,y-H_+2),3),lid,line=1.8,ink=IK,bev=2.5); L.shape(ell(x,y-H_-10,4.5,4),lid,line=1.6,ink=IK,bev=2)
jar(1.62,5.72,.34,.125,'#b4573f','#c98a4a',1); jar(1.96,5.76,.28,.115,'#6f8a55','#a9704a',2)
x,y=p(2.32,ch,5.72); L.shadow(ell(x+2,y,36,6),0,1,3,.4,SH); [shp(rnd(rect(x-34+j*3,y-10-j*10,x+32-j*4,y-j*10),2),c,1.6,2,j) for j,c in enumerate(('#7a8f8c','#b4573f','#d9b36a'))]
# ── cat tree in the corner ──
TX,TZ=-2.40,5.25; rp='#e3cfa4'; pad='#d99a8a'; pk=C(pad)
def rope_(x,z,y0,y1,r=.075):
    a,b=p(x,y0,z),p(x,y1,z); R=r*s.k(z); L.shape(rect(a[0]-R,b[1],a[0]+R,a[1]+R*.2),rp,line=1.8,ink=IK,bev=4,bk=.6,g=(-1,.1),ga=.2); 
    for yy in np.arange(b[1]+5,a[1],6.2): L.stroke([(a[0]-R+1.5,yy+1.6),(a[0]+R-1.5,yy-1.6)],1.3,(168,128,82))
def plat(x,y,z,r,th=.09,c=pk):
    X_,Y_=p(x,y,z); k=s.k(z); R=r*k; ry=max(3.,abs(p(x,y,z-r)[1]-p(x,y,z+r)[1])/2); h=th*k; L.shadow(ell(X_,Y_+h,R*.9,ry+4),2,7,6,.30,SH); L.shape([(X_+R*math.cos(t),Y_+h+ry*math.sin(t)) for t in np.linspace(0,math.pi,30)]+[(X_+R*math.cos(t),Y_+ry*math.sin(t)) for t in np.linspace(math.pi,0,30)][::1],c*.86,line=1.9,ink=IK,bev=4,bk=.6,ga=.1,tex=cloth(.5,int(R)))
    if y<s.e: L.shape(ell(X_,Y_,R,ry),c*1.10,line=1.9,ink=IK,bev=2,ga=.08,tex=cloth(.5,int(R)+1))
    else: L.shape(ell(X_,Y_+h,R,ry),c*.70,line=1.7,ink=IK,bev=0)
L.shadow(P([(TX-.62,0,TZ-.42),(TX+.72,0,TZ-.42),(TX+.72,0,TZ+.38),(TX-.62,0,TZ+.38)]),4,4,9,.45,SH,clip=FL)
s.box(L,TX-.58,TX+.58,0,.09,TZ-.36,TZ+.36,'#dcb886',30,0)
rope_(TX+.30,TZ+.10,.09,1.78); plat(TX+.30,1.80,TZ+.10,.34); rope_(TX+.30,TZ+.10,.09,1.10); plat(TX+.30,1.12,TZ+.06,.36)
rope_(TX-.28,TZ,.50,.86); s.box(L,TX-.54,TX+.02,.09,.60,TZ-.28,TZ+.26,'#e2bf8e',33,0); x,y=p(TX-.26,.34,TZ-.28); L.shape(ell(x,y,27,29),'#4a2c1c',line=2.1,ink=IK,bev=0,ga=.3); plat(TX-.26,.64,TZ,.33); rope_(TX-.28,TZ,.66,1.34); plat(TX-.28,1.38,TZ,.31)
x,y=p(TX+.58,1.78,TZ); L.stroke([(x,y),(x+1,y+44)],1.7,(120,86,58)); L.shape(ell(x+1,y+52,8.5,8.5),'#b4573f',line=1.7,ink=IK,bev=3,bk=.8)
# ── the braided rug ──
RX,RZ,CZ=2.35,.80,3.95; dsc=lambda f:P([(RX*f*math.cos(t),0,CZ+RZ*f*math.sin(t)) for t in np.linspace(0,2*math.pi,120,endpoint=False)]); L.shadow(dsc(1.0),0,4,6,.45,SH)
cols=['#8d9c74','#f0e2c2','#f0e2c2','#d9a48e','#f0e2c2','#f0e2c2','#a9b593','#f0e2c2','#f0e2c2','#f0e2c2','#d9a48e','#f0e2c2','#f0e2c2']; n=len(cols)
for i,c in enumerate(cols):
    f=1-i/n*.96; L.shape(dsc(f),c,line=1.9 if i==0 else 1.1,ink=IK if i==0 else C(c)*.62,bev=2.2,bk=.3,ga=.04,tex=cloth(.35,i)); m_n=int(150*f)+8; fm=f-.5/n
    for j in range(m_n): t=2*math.pi*j/m_n; g=.36/n; a=(RX*(fm-g)*math.cos(t),0,CZ+RZ*(fm-g)*math.sin(t)); b=(RX*(fm+g)*math.cos(t+.045),0,CZ+RZ*(fm+g)*math.sin(t+.045)); L.stroke(P([a,b]),1.1,C(c)*.80)
finish(L,(W*.34,60),warm=.16,bloom=.18,vig=.26)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/lounge.png',A_)
if S==2: cv2.imwrite('/Users/ishani/Desktop/Projects/potted/assets/homes/lounge.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,86])
print('perch',p(TX+.30,1.80,TZ+.10),p(TX-.28,1.38,TZ),p(TX-.26,.64,TZ-.1),'cup',p(cx0,ch,cz0),p(cx1,0,cz0))
