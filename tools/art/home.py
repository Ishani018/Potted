"""Home: the room every garden opens from. Left arch = greenhouse, stairs up to the sunroom, wide doors to the balcony (each shows the real room behind it), green front door on the right."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read().replace('CE=2.72','CE=3.12'); a_=src.index('# ── floor and ceiling'); d_=src.index('# the front door in the left wall'); b_=src.index("# right wall: every flat's door")
exec(src[:a_]); PAL=dict(wall='#f8e6bf',leaf='#e6c993',fl='#fffaf0',ht='#e2806c',foot='#f4e2be',door='#577f84',tim='#a0643c',floor=('#d3a068','#c28a54')); PALS['1b']=PAL; exec(src[a_:d_]); exec(src[d_:b_].replace("'front' if N else 'inside'","'front'").replace('-X+','X-').replace('LFT','RGT').replace("'living'","'out'").replace('see(RGT,po) if N else','see(RGT,po) if 1 else'))
TM=C(PAL['tim']); BRS='#e0a63f'; IR=C('#3b302c'); T='../fu/qh_red/red_'; PR='/Users/ishani/Desktop/Projects/potted/assets/'
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11); foot(B,-X,X,BW,1.,50)
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
def pic(name,q,crop):                                                               # the real room behind the opening
    im=cv2.imread(PR+name)[...,::-1].astype(np.float32); h,w=im.shape[:2]; x0,y0,x1,y1=crop; im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; q=np.array(q); a,b=q.min(0),q.max(0); X0,Y0,X1,Y1=[int(round(v*S)) for v in(*a,*b)]; im=cv2.resize(im,(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA); L.put(im,np.ones(im.shape[:2],np.float32),X0,Y0,L.clipmask(q))
def arch(c,w,y0,sp,name,crop,rise=1.,fw=.13):
    A=lambda r:[(c+r*math.cos(t),sp+r*rise*math.sin(t)) for t in np.linspace(0,math.pi,44)]; hole=A(w)+[(c-w,y0),(c+w,y0)]; F=A(w+fw)+[(c-w-fw,y0),(c+w+fw,y0)]; L.shadow(m_(B,F),4,4,8,.36,SH,clip=BW)
    pic(name,m_(B,hole),crop); hm=L.clipmask(m_(B,hole)); sh=1-cv2.GaussianBlur(hm,(0,0),9*S); L.a[...,:3]=L.a[...,:3]*(1-.55*(sh*hm)[...,None])+C(SH)*.55*(sh*hm)[...,None]
    fr=[*A(w),(c-w,y0),(c-w-fw,y0)]+A(w+fw)[::-1]+[(c+w+fw,y0),(c+w,y0)]; L.shape(m_(B,fr),TM*1.12,line=2.1,ink=IK,bev=5,bk=.7,ga=.06,tex=grain(90,.8,71)); L.stroke(m_(B,hole),1.8,IK,True)
    for sg in(-1,1): shp(m_(B,box(*sorted((c+sg*(w-.03),c+sg*(w+fw+.04))),sp-.05,sp+.04)),TM*1.25)
G=json.load(open('home_glimpse.json'))
arch(-2.62,.47,0,1.62,G['greenhouse'],(.10,.05,.55,1.),1.)
arch(2.02,.80,0,1.52,G['balcony'],(.22,.10,.78,1.),.80)
# ── the landing and its door to the sunroom ──
lx0,lx1,ly,lz=-.10,1.02,1.25,5.15; q=m_(B,box(-1.72,lx1,0,CE-.2)); stones(L,lambda u,v:B(-1.72+u,v),lx1+1.72,CE-.2,15,('#cdbfa6','#d8ccb4','#bfae95','#c9b79c'),4,1.2,(110,92,76),1.,BW)
arch(.48,.36,ly,2.30,G['sunroom'],(.28,.08,.62,1.),1.,.11)
win(B,-1.12,.30,1.62,2.42,120,70,2,(2.0,))
lt=B(-.44,2.66); lantern(L,*lt,.58)
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for x in(-1.80,1.08): L.shadow(m_(B,box(x-.07,x+.13,0,CE)),5,0,7,.26,SH,clip=BW); tim(B,x-.08,x+.08,0,CE-.2,1.06,90,83)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
rafters((-1.80,1.08))
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
space.setback(L,.50,.05)
# ── the stairs climb to the right along the wall: built like real ones ──
# wall under them, side board (string), treads that rest on it, balusters that stand on the treads, newel posts, and the handrail on top of everything
n=7; sx0=-1.72; run=(lx0-sx0)/n; rs=ly/n; tx=lx0-run; FZ=lambda u,v:p(u,v,lz); NO=.032; TH=.046; DK=(30,20,16)     # tx: where the landing begins (the last tread is the landing itself)
nose=lambda x:(x-sx0)/run*rs+rs; RH=.74                                                  # the line through the step edges, and the rail's height above it
L.shadow(P([(sx0-.1,0,lz-.12),(lx1,0,lz-.12),(lx1,0,ZB),(sx0-.1,0,ZB)]),2,2,9,.46,SH,clip=FL)
saw=[(sx0,0)]
for i in range(n-1): saw+=[(sx0+i*run,(i+1)*rs-TH),(sx0+(i+1)*run,(i+1)*rs-TH)]
saw+=[(tx,ly-TH),(lx1,ly-TH),(lx1,0)]
for i in range(n-1):                                                                     # tops of the treads, running back to the wall
    x,y=sx0+i*run,(i+1)*rs
    if y<s.e: L.shape(P([(x-NO,y,ZB),(x+run,y,ZB),(x+run,y,lz),(x-NO,y,lz)]),TM*1.55,line=1.5,ink=IK,bev=0,ga=.06,tex=grain(0,.6,i))
if ly<s.e: L.shape(P([(tx-NO,ly,ZB),(lx1,ly,ZB),(lx1,ly,lz),(tx-NO,ly,lz)]),TM*1.55,line=1.6,ink=IK,bev=0,ga=.05,tex=grain(0,.6,9))
q=m_(FZ,saw); L.shape(q,'#ead9b4',line=2,ink=IK,bev=0,ga=.12,tex=cloth(.35,4)); sm=L.clipmask(q)
# the string: one board, stepped on top, straight underneath, running into the landing beam
SD=.17; low=lambda x:max(0,nose(x)-rs-SD); bx=[(tx+.02,ly-TH-.13),(lx1,ly-TH-.13)]; st=saw[1:-1]+[bx[1],bx[0]]+[(sx0+SD/rs*run,0),(sx0,0)]
L.shadow(m_(FZ,st),1,5,6,.30,SH,clip=sm); L.shape(m_(FZ,st),TM*1.18,line=1.9,ink=IK,bev=3,bk=.5,ga=.06,tex=grain(-38,.6,40))
shp(m_(FZ,box(sx0+SD/rs*run+.10,lx1,0,.13)),TM*1.0,1.8,2.5,32)
# treads: a board each, its nose just over the step below, its back tight against the next riser
for i in range(n-1):
    x,y=sx0+i*run,(i+1)*rs; L.shadow(m_(FZ,box(x-NO*.4,x+run,y-TH-.03,y-TH)),0,1,2.5,.42,SH,clip=sm); shp(rnd(m_(FZ,box(x-NO,x+run-(.0 if i==n-2 else .0),y-TH,y)),2.2),TM*1.50,1.8,2.2,i)
L.shadow(m_(FZ,box(tx,lx1,ly-TH-.035,ly-TH)),0,1,3,.42,SH,clip=sm); shp(rnd(m_(FZ,box(tx-NO,lx1,ly-TH,ly)),2.2),TM*1.50,1.8,2.2,30)
# the pet nook: a small arched door in the wall under the landing, clear of the string and of the table beside it
nc,nw,nh=-.52,.235,.36; ar_=lambda r:[(nc+r*math.cos(t),nh+r*math.sin(t)) for t in np.linspace(0,math.pi,34)]; hole=ar_(nw)+[(nc-nw,.03),(nc+nw,.03)]
L.shadow(m_(FZ,ar_(nw+.07)+[(nc-nw-.07,0),(nc+nw+.07,0)]),2,2,4,.30,SH,clip=sm); L.shape(m_(FZ,ar_(nw+.07)+[(nc-nw-.07,0),(nc+nw+.07,0)]),TM*1.32,line=2,ink=IK,bev=3.5,bk=.6,tex=grain(90,.6,5)); q=m_(FZ,hole); L.shape(q,'#6a4430',line=1.8,ink=IK,bev=0,ga=-.25); cm=L.clipmask(q); L.shadow(m_(FZ,ar_(nw)+[(nc-nw,.30),(nc+nw,.30)]),0,-6,12,.45,SH,clip=cm)
a,b=FZ(nc,.03); L.shape(smooth([(a-52,b+4),(a-50,b-15),(a-34,b-22),(a,b-24),(a+34,b-22),(a+50,b-15),(a+52,b+4)],True,5),'#7fa3a8',line=1.7,ink=IK,bev=4,clip=cm,tex=cloth(.4,6)); L.shape(ell(a,b-15,30,6),'#efe0bc',line=1.3,ink=IK,bev=2,clip=cm)
# balusters: two to a tread, foot on the wood, head in the rail
def bal(x,y0,y1,knob):
    a,b=FZ(x,y0); _,d=FZ(x,y1); L.shape(rect(a-2.4,d,a+2.4,b-1),IR*1.45,line=1.4,ink=DK,bev=1.4,bk=.9,g=(1,0),ga=.3); L.shape(rnd(rect(a-4.6,b-5,a+4.6,b+.5),1.5),IR*1.45,line=1.4,ink=DK,bev=1.4,bk=.8)
    if knob: m=(b+d)/2; L.shape(ell(a,m,5.4,7.2),IR*1.6,line=1.5,ink=DK,bev=2.6,bk=.95); [L.shape(rnd(rect(a-4,m+e-1.5,a+4,m+e+1.5),1),IR*1.45,line=1.2,ink=DK,bev=1) for e in(-9.5,9.5)]
for i in range(n-1):
    for j,u in enumerate((.27,.77)): x=sx0+(i+u)*run; bal(x,(i+1)*rs,nose(x)+RH-.02,j==0)
m=9
for i in range(m): x=tx+(lx1-tx)*(i+.95)/(m+.45); bal(x,ly,ly+RH+.01,i%2==1)
def newel(x,y0,y1):
    """a square turned post with a cap and a ball"""
    w=.052; a,b=FZ(x,y1); L.shadow([FZ(x+w,y0),FZ(x+w+.05,y0),FZ(x+w+.05,y1),FZ(x+w,y1)],1,0,4,.28,SH)
    shp(m_(FZ,box(x-w,x+w,y0,y1)),TM*1.20,2,3.4,60,90); c_=m_(FZ,box(x-w*.45,x+w*.45,y0+.24,y1-.13)); L.shape(rnd(c_,2),TM*1.02,line=1.2,ink=IK,bev=0,ga=.2,g=(1,0),tex=grain(90,.5,3))
    for e in((y0,y0+.14),): shp(m_(FZ,box(x-w*1.35,x+w*1.35,*e)),TM*1.08,1.9,3,61)
    shp(rnd(m_(FZ,box(x-w*1.45,x+w*1.45,y1-.035,y1)),2),TM*1.42,1.9,2.5,62); L.shape(ell(a,b-8.5,9.5,9.5),TM*1.40,line=1.9,ink=IK,bev=4,bk=.8)
# the handrail: a moulded board from newel to newel
def rail(x0,y0,x1_,y1): q=m_(FZ,[(x0,y0),(x1_,y1),(x1_,y1+.052),(x0,y0+.052)]); L.shadow(q,1,5,4,.20,SH); L.shape(q,TM*1.42,line=1.9,ink=IK,bev=2.6,bk=.7,ga=.1,tex=grain(0,.4,7))
nx=sx0-.075; rail(nx,nose(nx)+RH-.02,tx,nose(tx)+RH-.02); rail(tx,ly+RH-.02,lx1,ly+RH-.02)
newel(nx,0,nose(nx)+RH+.10); newel(tx,ly,ly+RH+.12)
# ── curtains on an iron rod over the balcony doors ──
rod=2.62; z=ZB-.10; R=lambda u,v:p(u,v,z); 
def curtain(u0,u1,sg,sd):
    a=[(u0+(u1-u0)*t,rod-.02) for t in np.linspace(0,1,9)]; tie=1.05; mid=u0 if sg<0 else u1; w=u1-u0
    e=lambda v:(1-.50*math.exp(-((v-tie)/.42)**2)) ; vs=np.linspace(rod-.02,.03,26)
    inn=[(mid-sg*0+(-sg)*w*e(v)*1.0,v) for v in vs]; out=[(mid,v) for v in vs]; q=m_(R,inn+out[::-1]); L.shadow(q,5,4,7,.34,SH); L.shape(q,'#95b5b2',line=1.9,ink=IK,bev=5,bk=.5,ga=.1,tex=cloth(.4,sd)); cm=L.clipmask(q)
    for j in range(1,6):
        t=j/6; L.stroke(smooth([R(mid-sg*w*e(v)*t,v) for v in vs[::3]],False,5),(2.6,1.5)[j%2],mix('#95b5b2','#3d5a68',.55 if j%2 else .30),clip=cm); L.stroke(smooth([R(mid-sg*w*e(v)*(t+.05),v) for v in vs[::3]],False,5),2.2,'#b6cfca',clip=cm,al=.8)
    shp(m_(R,[(mid-sg*w*.54,tie-.05),(mid-sg*w*.54,tie+.05),(mid+sg*.02,tie+.09),(mid+sg*.02,tie-.01)]),'#e9dcb8',1.6,2)
curtain(1.14,1.50,-1,1); curtain(2.52,2.88,1,2); L.shape(ell(*R(2.90,1.10),5,5),'#e0a63f',line=1.5,ink=IK,bev=2)
L.tube([R(1.16,rod+.03),R(2.96,rod+.03)],6,IR*1.4); [L.shape(ell(*R(u,rod+.03),7,7),IR*1.5,line=1.6,ink=(24,18,16),bev=3) for u in(2.98,)]; [L.shape(rnd(rect(R(u,0)[0]-4,R(u,rod+.12)[1],R(u,0)[0]+4,R(u,rod-.03)[1]),2),IR*1.5,line=1.4,ink=(24,18,16),bev=1.5) for u in(2.92,)]
for u in(1.24,1.34,1.45,2.58,2.69,2.80): L.stroke(ell(*R(u,rod+.02),5,7),2.4,IR*1.2,True)
# the post that carries the landing: floor to ceiling, in front of the curtain, so the rail and floor end against it
L.shadow(P([(lx1,0,lz-.10),(lx1+.20,0,lz-.10),(lx1+.20,0,lz+.12),(lx1,0,lz+.12)]),3,2,5,.5,SH,clip=FL); L.shadow([FZ(lx1+.14,0),FZ(lx1+.24,0),FZ(lx1+.24,CE),FZ(lx1+.14,CE)],2,0,6,.30,SH)
s.box(L,lx1-.03,lx1+.15,0,CE,lz-.10,lz+.08,TM*1.22,77,90,2.0); s.box(L,lx1-.08,lx1+.20,CE-.11,CE,lz-.15,lz+.10,TM*1.35,76,0,1.8); s.box(L,lx1-.07,lx1+.19,0,.16,lz-.14,lz+.10,TM*1.05,78,0,1.9); s.box(L,lx1-.06,lx1+.18,ly-.14,ly+.02,lz-.13,lz+.09,TM*1.35,79,0,1.8)
# sun from the balcony
for i in range(3): a=1.38+i*.44; sunpatch([(a,.05,ZB),(a+.38,.05,ZB),(a+.38,1.5,ZB),(a,1.5,ZB)],.36)
# ── furniture ──
def spr(n,x,z,dy=0,k_=1.): im=cv2.imread(T+n+'.png',-1); a_,b_=p(x,0,z); sprite(L,T+n+'.png',a_,b_+dy,im.shape[1]/240*s.k(z)*k_)
def art(f,x,y,z,w): a_,b_=p(x,y,z); sprite(L,PR+f,a_,b_,w)
# under the stairs: books and the pets' bowls
import lamps as LP
q=P([(-1.50,0,4.90),(-.72,0,4.90),(-.69,0,4.50),(-1.53,0,4.50)]); L.shadow(q,1,2,3,.36,SH); L.shape(q,'#e6d5ae',line=1.8,ink=IK,bev=1,tex=cloth(.5,2)); L.stroke(P([(-1.44,0,4.86),(-.78,0,4.86),(-.76,0,4.54),(-1.46,0,4.54)]),2,'#678c94',True)
[LP.bowl(L,*p(x,0,4.62),.62,c,k_) for x,c,k_ in((-1.29,'#c4574a','food'),(-.93,'#5f8f9c','water'))]
finish(L,(W*.70,60),warm=.10,bloom=.13,vig=.15,sat=1.05)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); a1=cv2.resize(A_,(W,H),interpolation=cv2.INTER_AREA)
if PAPER: cv2.imwrite(f'rooms/wp/home_{PAPER}.png',a1); sys.exit()
cv2.imwrite('rooms/wp/home_base.png',a1)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/home.png',A_)
if S==2: cv2.imwrite(PR+'homes/home.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,88])
print('greenhouse',B(-2.62,2.3),'sunroom',B(.48,2.85),'balcony',B(2.02,2.35),'door',DOORS)
