"""The café: bar and jar shelves on the left, a big arched window on the street, the painting wall, gingham tables and the green front door. Same kit as the flats."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read(); a_=src.index('# ── floor and ceiling'); d_=src.index('# the front door in the left wall'); b_=src.index("# right wall: every flat's door")
exec(src[:a_]); PAL=dict(wall='#fbdcb8',leaf='#eebd94',fl='#fffaf0',ht='#d9694a',foot='#aec7bf',door='#c4574a',tim='#f0daae',floor=('#d3a068','#c28a54')); PALS['1b']=PAL; exec(src[a_:d_]); exec(src[d_:b_].replace("'front' if N else 'inside'","'front'").replace('-X+','X-').replace('LFT','RGT').replace("'living'","'out'").replace('see(RGT,po) if N else','see(RGT,po) if 1 else'))
TM=C(PAL['tim']); BRS='#e0a63f'; GR=C('#688f94'); TM=C('#a5683e'); T='../fu/qh_red/red_'; PL='/Users/ishani/Desktop/Projects/potted/assets/plants/'
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11); foot(B,-X,X,BW,1.,50)
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
for hx,hy,hw,hh,wa,ro,sd in((452,392,58,74,'#f1dcb4','#b0603c',1),(588,392,60,82,'#e8cfa4','#a4533a',4),(520,396,62,60,'#f3e2c2','#8a4632',3)): house(O,hx,hy,hw,hh,wa,ro,.22,sd)
O.shape(rect(400,384,660,420),'#c9a886',line=0,bev=0,ga=.1)
win(B,-1.045,.54,1.04,1.62,148,45,3,(1.33,))
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for x in(-1.93,-.16): L.shadow(m_(B,box(x-.07,x+.13,0,CE)),5,0,7,.26,SH,clip=BW); tim(B,x-.09,x+.09,0,CE-.2,1.06,90,83)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
rafters((-1.93,-.16,1.61))
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
sunwin(-1.045,.54,1.04,1.62,ZB,.40,3,(1.33,))
# ── jars: glass body with its filling inside it, neck, turned lid ──
def jar(x,y,z,w,h,fill,lid='#8a5a36',sd=0,lv=.74):
    k=s.k(z); a,b=p(x,y,z); w*=k; h*=k; e=max(1.5,w*.13); L.shadow(ell(a+3,b,w*.55,e*1.4),0,1,3,.40,SH); r=np.random.default_rng(sd)
    bd=smooth([(a-w*.5,b-h*.06),(a-w*.5,b-h*.70),(a-w*.36,b-h*.82),(a+w*.36,b-h*.82),(a+w*.5,b-h*.70),(a+w*.5,b-h*.06),(a+w*.40,b+e*.5),(a-w*.40,b+e*.5)],True,5); cm=L.clipmask(bd); L.shape(bd,'#d9dfcf',line=0,bev=0,ga=.05,al=.75)
    t=b-h*lv; L.shape([(a-w*.6,t),(a+w*.6,t),(a+w*.6,b+9),(a-w*.6,b+9)],fill,line=0,bev=0,ga=.16,clip=cm)
    for _ in range(int(w*h/20)): u,v=r.uniform(a-w*.46,a+w*.46),r.uniform(t+1,b); L.shape(ell(u,v,2.5,2.0,r.uniform(0,3),10),C(fill)*r.uniform(.82,1.20),line=.7,ink=C(fill)*.55,bev=0,ga=0,clip=cm)
    L.stroke([(a-w*.32,b-h*.66),(a-w*.32,b-h*.16)],w*.08,'#fffdf0',clip=cm,al=.65); L.stroke(bd,1.7,IK,True); q=rnd(rect(a-w*.40,b-h*.97,a+w*.40,b-h*.79),3); L.shape(q,lid,line=1.7,ink=IK,bev=2.5,ga=.15); L.shape(ell(a,b-h*1.0,w*.10,w*.09),lid,line=1.4,ink=IK,bev=1.5)
FIL=['#7a4a2c','#c98a4a','#e9cf9a','#9c5a3c','#89995a','#e2b36a','#5f3a26','#d9a08a']
def shelf(x0,x1,y,seed,n,hh):
    z1,z0=ZB,ZB-.24
    for t in(.12,.88): x=x0+(x1-x0)*t; shp(P([(x-.03,y,z1),(x+.03,y,z1),(x+.03,y-.17,z1),(x-.03,y-.17,z1)]),TM*.95,1.5,2,seed)
    L.shadow(m_(B,box(x0+.03,x1+.05,y-.12,y-.02)),2,4,6,.40,SH,clip=BW)
    s.box(L,x0,x1,y-.05,y,z0,z1,TM*1.45,seed,0); w=(x1-x0-.10)/n
    for i in range(n): jar(x0+.05+w*(i+.5),y,z0+.10,w*.80,hh*(1,.90,.96)[(i+seed)%3],FIL[(i*3+seed)%8],('#8a5a36','#a96f42')[i%2],seed*10+i,(.74,.62,.70)[(i+seed)%3])
shelf(-3.06,-2.14,1.42,1,4,.30); shelf(-3.06,-2.14,1.90,4,4,.29)
_pn='../fu/red_plant_new.png'; _im=cv2.imread(_pn,-1); _a,_b=p(-.66,0,5.72); sprite(L,_pn,_a,_b+6,_im.shape[1]/240*s.k(5.72)*.92)
space.setback(L,.50,.05)
# ── the bar ──
x0,x1,z0,z1,h=-3.30,-1.36,4.30,4.90,1.03; L.shadow(P([(x0-.05,0,z0-.14),(x1+.05,0,z0-.14),(x1+.14,0,z1),(x0,0,z1)]),4,2,9,.50,SH,clip=FL)
s.box(L,x0,x1,0,h-.05,z0,z1,GR*1.0,40,0); F=lambda u,v:p(u,v,z0); n=5
for i in range(n):
    a=x0+.05+i*(x1-x0-.10)/n; b=a+(x1-x0-.10)/n; shp(m_(F,box(a+.045,b-.045,.20,h-.17)),GR*.80,1.5,0,i,90); q=m_(F,box(a+.085,b-.085,.24,h-.21)); shp(q,GR*1.08,1.2,3,i+8,90); cm=L.clipmask(q)
    for t in(.25,.5,.75): u=a+.085+(b-a-.17)*t; L.stroke(m_(F,[(u,.24),(u,h-.21)]),1.2,GR*.66,clip=cm)
shp(m_(F,box(x0-.02,x1+.02,0,.11)),GR*.78,1.7,2.5,9); s.box(L,x0-.05,x1+.07,h-.05,h+.01,z0-.09,z1+.03,C('#b5774a'),60,0,top=1.18); L.shadow(m_(F,box(x0,x1,h-.15,h-.05)),0,0,4,.34,SH)
E_=lambda u,v:p(x1,v,z0+u); shp(m_(E_,box(.08,z1-z0-.08,.20,h-.17)),GR*.62,1.5,0,77,90); shp(m_(E_,box(.14,z1-z0-.14,.24,h-.21)),GR*.80,1.2,2,78,90)
D=lambda u,z:p(u,h+.01,z); ds=lambda u,z,w_,al=.38:L.shadow(ell(D(u,z)[0]+4,D(u,z)[1]+1,w_,w_*.22),0,1,3,al,SH)
# each thing is drawn at full size on its own sheet, then set down smaller at its foot, so its lines stay whole
def small_on(body,u,z,f):
    global L
    keep=L; L=Layer(W,H); exec(body,globals()); a_,b_=D(u,z); M=np.float32([[f,0,(1-f)*a_*S],[0,f,(1-f)*b_*S]]); q=cv2.warpAffine(L.a.astype(np.float32),M,(L.a.shape[1],L.a.shape[0]),flags=cv2.INTER_AREA); L=keep; L.a[...]=L.a*(1-q[...,3:])+q
small_on("# enamel coffee pot\na,b=D(-3.08,4.62); ds(-3.04,4.62,24); L.tube(smooth([(a+25,b-46),(a+45,b-44),(a+44,b-20),(a+27,b-12)],False,8),5,'#f1e6cd'); L.shape(smooth([(a-24,b-18),(a-42,b-42),(a-50,b-56),(a-43,b-59),(a-32,b-46),(a-20,b-38)],True,5),'#f1e6cd',line=1.8,ink=IK,bev=3)\nq=smooth([(a-30,b-3),(a-28,b-22),(a-20,b-56),(a+20,b-56),(a+28,b-22),(a+30,b-3),(a+22,b+4),(a-22,b+4)],True,6); L.shape(q,'#f6ecd6',line=2,ink=IK,bev=6,bk=.6,g=(1,.2),ga=.14); L.shape(smooth([(a-21,b-55),(a-12,b-66),(a+12,b-66),(a+21,b-55)],True,5),'#c4574a',line=1.8,ink=IK,bev=3); L.shape(ell(a,b-69,4,4),BRS,line=1.5,ink=IK,bev=2); L.stroke([(a-21,b-54),(a+21,b-54)],3,'#c4574a')\nfor u,v,sd in((-9,-24,1),(8,-30,2),(1,-13,3)): flower(L,a+u,b+v,7,sd,'#d9786a'); small(L,a+u+5,b+v+3,.5,9,6,'#7a9a55',0,1.)\n",-3.08,4.62,.74)
small_on("# cake under its glass dome\na,b=D(-2.36,4.56); ds(-2.33,4.56,24); L.shape(ell(a,b,17,5),'#f3ead2',line=1.7,ink=IK,bev=2); L.shape([(a-5,b),(a-4,b-15),(a+4,b-15),(a+5,b)],'#f3ead2',line=1.7,ink=IK,bev=2); L.shape(ell(a,b-17,37,8),'#f9f1dc',line=1.9,ink=IK,bev=2.5)\nfor lay in(0,1): L.shape([(a-23,b-20-lay*12),(a+23,b-20-lay*12),(a+23,b-31-lay*12),(a-23,b-31-lay*12)],('#c98a52','#c98a52')[lay],line=1.5,ink=IK,bev=2,ga=.1,tex=cloth(.8,lay)); L.shape(smooth([(a-24,b-33-lay*12),(a-24,b-27-lay*12),(a-17,b-25-lay*12),(a-10,b-28-lay*12),(a-3,b-24-lay*12),(a+5,b-28-lay*12),(a+13,b-25-lay*12),(a+24,b-28-lay*12),(a+24,b-33-lay*12)],True,4),'#fbeedd',line=1.3,ink=IK,bev=1.5)\nL.shape(ell(a,b-45,24,6),'#fdf3e2',line=1.5,ink=IK,bev=1.5); [L.shape(ell(a+u,b-49-(u==0)*1,3.8,3.8),'#c8443a',line=1.2,ink=IK,bev=1.5) for u in(-14,0,14)]\ndm=[(a-32,b-18)]+[(a+32*math.cos(t),b-36-30*math.sin(t)) for t in np.linspace(math.pi,0,30)]+[(a+32,b-18)]; L.shape(dm,'#eef4ea',line=0,bev=0,ga=0,al=.18); L.stroke(dm,1.8,(110,96,84),True); L.stroke([(a+27*math.cos(t),b-37-25*math.sin(t)) for t in np.linspace(2.9,2.0,12)],3,'#ffffff',al=.75); L.shape(ell(a,b-70,4,4),'#f3ead2',line=1.5,ink=IK,bev=2)\n",-2.36,4.56,.84)
# daisies between them; at Ben's end only a cup on its saucer and a folded cloth, low enough to leave him clear
a,b=D(-2.73,4.50); ds(-2.71,4.50,16); s.pot(L,-2.73,h+.01,4.50,.125,.07,'#c97a50',5); sprite(L,PL+'daisy_3.webp',a,b-20,48)
a,b=D(-2.02,4.42); ds(-2.01,4.42,17); L.shape(ell(a,b,19,5),'#f3e6cc',line=1.6,ink=IK,bev=2); L.tube(smooth([(a+9,b-12),(a+18,b-12),(a+16,b-5),(a+8,b-4)],False,6),3,'#aec7bf'); L.shape(smooth([(a-11,b-14),(a+11,b-14),(a+9,b-4),(a+4,b),(a-4,b),(a-9,b-4)],True,5),'#aec7bf',line=1.6,ink=IK,bev=2.5); L.shape(ell(a,b-14,11,3),'#7a4a2c',line=1.5,ink=IK,bev=0)
# ── stools ──
def stool(x,z,hh=.70,r=.17):
    k=s.k(z); L.shadow(s.disc(x+.10,0,z-.05,r*1.05),2,1,5,.42,SH,clip=FL)
    for u,w_ in((-.7,.62),(.7,.62),(-.92,-.6),(.92,-.6)): L.tube([p(x+u*r*1.15,0.0,z+w_*r),p(x+u*r*.72,hh-.03,z+w_*r*.7)],k*.034,TM*(1.35 if w_<0 else .92),1.9)
    L.tube([p(x-r*.95,.24,z-.6*r),p(x+r*.95,.24,z-.6*r)],k*.024,TM*1.25,1.7)
    a_,b_=p(x,hh,z); rx=r*1.12*k; t=ell(a_,b_,rx,rx*.27); bt=ell(a_,b_+.07*k,rx,rx*.27); hull=cv2.convexHull(np.array(t+bt,np.float32))[:,0]; L.shape(hull,C('#94603a')*.9,line=1.9,ink=IK,bev=2,ga=.1); L.shape(t,'#c4574a',line=1.6,ink=IK,bev=4,bk=.5,ga=.08,tex=cloth(.5,3))
for x in(-2.62,-2.02,-1.42): stool(x,3.86)
# ── a round rug, tables and chairs ──
def oval(cx,cz,rx,rz,cs):
    e=lambda f:[p(cx+rx*f*math.cos(t),0,cz+rz*f*math.sin(t)) for t in np.linspace(0,2*math.pi,90)]; L.shadow(e(1.02),0,3,5,.42,SH)
    for i,c in enumerate(cs): L.shape(e(1-i*.115),c,line=1.8 if i==0 else 1.1,ink=IK if i==0 else C(c)*.6,bev=1.5,ga=.06,tex=cloth(.5,i))
    for i in range(len(cs)):
        f=1-i*.115-.057
        for t in np.linspace(0,2*math.pi,int(120*f)): a_=p(cx+rx*(f-.045)*math.cos(t),0,cz+rz*(f-.045)*math.sin(t)); b2=p(cx+rx*(f+.045)*math.cos(t+.03),0,cz+rz*(f+.045)*math.sin(t+.03)); L.stroke([a_,b2],1.1,C(cs[i])*.78,al=.7)
oval(1.02,3.62,1.30,.52,['#b8504a','#f6e6c4','#688f94','#f6e6c4','#d9806c','#f6e6c4','#9dbab6'])
SC=.80
def spr(n,x,z,dy=0): im=cv2.imread(T+n+'.png',-1); a_,b_=p(x,0,z); sprite(L,T+n+'.png',a_,b_+dy,im.shape[1]/240*s.k(z)*SC)
for tx,tz in((.50,5.0),(2.10,5.0)): tx<1 and spr('chair2_r1',tx-.60,tz+.10); spr('chair2_r7',tx+.66,tz+.10); spr('diningtable_r0',tx+.06,tz-.22,6)
import lamps as LP
# hanging lamps over the tables, a big plant by the door
def lamp(x,z,y):
    a_,b_=p(x,y,z); k=s.k(z)/240; rx,ry_=p(x,CE,z); L.shadow(ell(rx,ry_+2,17*k,6*k),0,2,3,.35,SH); LP.pendant(L,a_,b_+8*k,1.0*k,ry_+2,'#5f8f9c')
for x in(.50,1.98): lamp(x,4.6,2.30)
SC=1.

finish(L,(W*.32,60),warm=.10,bloom=.13,vig=.15,sat=1.05)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/cafe.png',A_)
if S==2: cv2.imwrite('/Users/ishani/Desktop/Projects/potted/assets/homes/cafe.webp',A_,[cv2.IMWRITE_WEBP_QUALITY,88])
print(A_.shape,'bar back',D(0,z1),'ben x',p(-1.98,0,5.15),'door',DOORS)
