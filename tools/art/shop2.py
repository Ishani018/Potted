"""The pet shop, traced from its artist's own picture object by object: same places, shapes and colours, drawn with the kit of the other rooms.
shop2.py [food|foster] draws that door standing open."""
from paint import *; import sys
W,H=1677,938; L=Layer(W,H); import space; space.W,space.H=W,H; OPEN=sys.argv[1] if len(sys.argv)>1 else ''
GR='#2f6a38'; GD='#234f2d'; GL='#4b8443'; WALL='#f2d596'; WD='#84492a'; HON='#c9975f'; CUS='#f3cf90'; PW='#5c3018'
Q=lambda *p:np.array(p,float)
def hull(*a): return cv2.convexHull(np.vstack([np.array(p,np.float32) for p in a]).astype(np.float32))[:,0].astype(float)
def gw(o,p,col=GR,ang=90,seed=0,g=(1,0),ga=.2,bev=5,line=2.4,**k): wood(o,p,col,ang,.55,seed,line,bev,.65,g,ga,k.pop('lines',2),**k)
# ── room ──
L.shape(rect(-20,-20,W+20,H+20),WALL,line=0,bev=0,ga=.07,tex=lambda X,Y:noise(*X.shape,150*S,110*S,3)*.035)
wc=L.clipmask(rect(430,12,1250,548))
# floor: big terracotta tiles, honey light on the ridges
fl=[(-20,790),(150,705),(300,600),(455,566),(1262,566),(1480,600),(W+20,700),(W+20,H+20),(-20,H+20)]; L.shape(fl,'#6e3c22',line=0,bev=0); cf=L.clipmask(fl); r=np.random.default_rng(4); ys=[560,584,622,682,770,875,1000]
for j in range(6):
    a,b=ys[j],ys[j+1]; pr=lambda u,y:(836+u*(y-250)/310,y); u=-1500+(j%2)*92
    while u<1500: L.shape(rnd([pr(u+1.5,a+1.5),pr(u+182,a+1.5),pr(u+182,b-1.5),pr(u+1.5,b-1.5)],6),mix(('#ad6a3f','#a26138','#b57246')[int(r.integers(3))],'#985830',r.uniform(0,.5)),line=1.4,bev=4,bk=.55,ga=.06,ink='#6e3517',tex=grain(0,.7,int(r.integers(9999))),clip=cf); u+=184
# skirting
L.shadow(rect(800,560,1262,570),0,6,6,.5); gw(L,rect(800,540,1250,566),GR,0,1,(0,1)); rimlight(L,[(802,543),(1249,543)],1.6,.5); gw(L,[(1250,540),(1266,548),(1266,574),(1250,566)],GD,0,2)
L.stroke([(1249,14),(1249,540)],1.6,'#b98a4e',al=.8); L.shape([(1250,0),(1677,-40),(1677,700),(1250,566)],'#e2c081',line=0,bev=0,ga=0,al=.55)
# light through the window lies across the wall in two soft bands
for x in(470,600): L.shape([(x,100),(x+92,130),(x+430,560),(x+300,560)],'#fff4cf',line=0,bev=0,ga=0,clip=wc,al=.42,soft=7)
gw(L,rect(426,-10,1262,13),GD,0,3,(0,1)); L.shadow(rect(430,12,1250,20),0,2,4,.4)
# ── arches ──
def arch(x0,x1,top,y0,y1,k,kind):
    """green arch with a deep left reveal, a plank door inside. y0/y1: floor at its left and right edge"""
    w=x1-x0; cy=top+w*.72
    def outl(a,b,t,ya,yb): c=(a+b)/2; R_=(b-a)/2; q=[(c-math.cos(z)*R_,t+R_*1.36-math.sin(z)*R_*1.36) for z in np.linspace(0,math.pi,40)]; return [(a,ya)]+q+[(b,yb)]
    yf=lambda x:y0+(y1-y0)*(x-x0)/w; t=w*.115; o=outl(x0,x1,top,y0,y1); L.shadow(o,-7,6,8,.34); gw(L,o,GR,90,k,ga=.22,bev=8); 
    i=outl(x0+t,x1-t,top+t*1.15,yf(x0+t),yf(x1-t)); L.shape(i,'#17452a',line=2.2,bev=0,ga=0); d0=x0+t+w*.13; d=outl(d0,x1-t,top+t*1.6,yf(d0)+3,yf(x1-t)); ci=L.clipmask(i)
    rimlight(L,[p for p in outl(x0+t*.35,x1-t*.35,top+t*.4,y0-4,y1-4)][:34],1.6,.2)
    if OPEN==kind:
        im=cv2.imread('rooms/pantry_glimpse.png' if kind=='food' else 'rooms/foster.png')[...,2::-1].astype(np.float32); hh=im.shape[0]; y_0,y_1=(.09,.98) if kind=='food' else (.18,.965); cx_=.785 if kind=='food' else .545
        q=np.array(d); X0,Y0,X1,Y1=[int(round(v*S)) for v in(q[:,0].min(),q[:,1].min(),q[:,0].max(),q[:,1].max())]; ww=(y_1-y_0)*hh*(X1-X0)/(Y1-Y0); c0=im.shape[1]*cx_; im=cv2.resize(im[int(y_0*hh):int(y_1*hh),int(c0-ww/2):int(c0+ww/2)],(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
        M_=(L.clipmask(d)*ci); X2=min(X1,W*S); m=M_[Y0:Y1,X0:X2,None]; L.a[Y0:Y1,X0:X2,:3]=L.a[Y0:Y1,X0:X2,:3]*(1-m)+im[:,:X2-X0]*m; L.stroke(d,2.4,(24,16,12),True,ci)
    else:
        wood(L,d,'#74411f',90,1,k,line=2.6,bev=7,g=(1,0),ga=.10,clip=ci,lines=6); m=w*.085; dd=outl(d0+m,x1-t-m,top+t*1.6+w*.16,yf(d0+m)-4,yf(x1-t-m)-4); wood(L,dd,WD,90,1.1,k+3,line=2.2,bev=4,g=(1,0),ga=.05,clip=ci,lines=9); cd=L.clipmask(dd); a,b=d0+m,x1-t-m
        for z in(.33,.67): x=a+(b-a)*z; L.stroke([(x,0),(x,900)],2.6,'#57270f',clip=cd); L.stroke([(x+2.6,0),(x+2.6,900)],1.3,'#a9683c',clip=cd,al=.6)
        for v,hh in((.56,.30),(.885,.60)):
            y=top+(y0-top)*v; q=[(a-1,y),(b+1,y+w*.05),(b+1,y+w*(hh+.05)),(a-1,y+w*hh)]; wood(L,q,'#7d4526',4,1,k+int(v*9),line=2,bev=2.5,ga=.05,clip=cd); rimlight(L,[(a+1,y+2.5),(b-1,y+w*.05+2.5)],1.3,.25,clip=cd)
        kx,ky=x1-t-m*.9,top+(y0-top)*.63; L.shape(ell(kx+5,ky-2,9,16),(40,18,14),line=0,bev=0,al=.5,soft=2); L.shape(ell(kx,ky,11,15),'#efb23a',bev=6,bk=.95,line=2.2); L.shape(ell(kx-3,ky-5,3,4.5),'#fff3c4',line=0,bev=0,soft=.6)
    L.shape([(d0-2,top+w*.3),(d0+20,top+w*.2),(d0+16,yf(d0)+8),(d0-2,yf(d0)+4)],(30,12,14),line=0,bev=0,ga=0,clip=ci,al=.45,soft=6)
arch(1465,1694,8,592,676,7,'food'); arch(1264,1446,40,556,586,3,'foster')
# ── left: window wall and front door ──
L.shape([(-20,-20),(432,-20),(432,452),(228,590),(170,715),(-20,800)],GD,line=0,bev=0)
def outside(cl,x0,x1,sd):
    o=Layer(W,H); o.shape(rect(x0-9,-30,x1+9,520),'#bfe3e2',line=0,bev=0,ga=-.12); r=np.random.default_rng(sd); w=x1-x0
    for x,y,a in((.25,60,30),(.7,40,26),(.55,110,28),(.95,150,30)): o.shape(ell(x0+x*w,y,a,a*.6),'#f7f3df',line=0,bev=0,ga=0)
    for x,y,a,c in((.85,30,34,'#cfdc86'),(1.,100,36,'#bdd070'),(.1,190,34,'#dfe6a0'),(.6,220,40,'#c8da82'),(1.,250,40,'#a9c565'),(.2,300,44,'#a9c868'),(.75,330,44,'#93b957'),(.35,390,46,'#86ae52'),(.95,410,46,'#7ba54c'),(.05,450,46,'#7ba54c'),(.6,470,46,'#6f9a48')): blob(o,x0+x*w,y,a,a*.92,c,sd+int(y),16)
    o.a=cv2.GaussianBlur(o.a,(0,0),3.2*S); o.a*=cl[...,None]; L.over(o)
q=[(228,-20),(322,-20),(322,432),(228,472)]; cw=L.clipmask(q); outside(cw,228,322,3)
for a in(236,290): L.shape([(a+40,-10),(a+58,-10),(a-10,480),(a-34,480)],'#ffffff',line=0,bev=0,ga=0,clip=cw,al=.20)
gw(L,[(228,322),(338,300),(338,322),(228,347)],GR,-11,5,(0,1)); gw(L,rect(320,-20,344,446),GR,90,6); rimlight(L,[(324,0),(324,430)],2,.5)
gw(L,[(228,470),(344,432),(344,446),(228,500)],GR,-18,8,(0,1)); gw(L,rect(344,-20,398,446),GL,90,9,ga=.1); gw(L,[(398,-20),(431,-20),(431,432),(398,446)],GD,90,10)
L.shape([(352,20),(396,90),(396,380),(352,300)],'#a6d874',line=0,bev=0,ga=0,al=.22,soft=6)
gw(L,rect(172,-20,230,700),GD,90,11,lines=3); rimlight(L,[(176,0),(176,690)],2,.4)
gw(L,[(116,-20),(176,14),(176,703),(116,730)],GR,90,12); L.shape([(-20,-20),(116,-8),(116,730),(-20,795)],GR,line=2.4,bev=6,tex=grain(90,.5,13),g=(1,0),ga=-.1)
q=[(10,-20),(117,52),(117,427),(10,462)]; cd=L.clipmask(q); outside(cd,10,117,8); L.shape([(60,-10),(92,-10),(66,470),(30,470)],'#ffffff',line=0,bev=0,ga=0,clip=cd,al=.22)
for a,b,wd in(((117,50),(117,428),5),((8,465),(119,429),6),((10,-20),(119,52),5)): L.tube([a,b],wd,GR,2)
for p in([(10,512),(60,497),(60,730),(10,752)],[(86,488),(130,474),(130,700),(86,718)] if 0 else [(78,492),(108,483),(108,700),(78,714)]): L.shape(rnd(p,5),mix(GR,GD,.5),line=2.2,bev=5,bk=-.7,tex=grain(90,.5,4)); rimlight(L,[p[3],p[2]],1.8,.5)
o=Layer(W,H); o.shape(rnd([(133,428),(149,424),(150,492),(135,496)],6),'#8f8a8c',bev=4); o.shape(ell(142,475,2.6,5),'#2a2020',line=0,bev=0); o.shape(ell(153,449,13,16),'#f0a63a',bev=7,bk=.9); o.shape(ell(149,443,4,5),'#ffe6ae',line=0,bev=0,soft=.6); drop(L,o,5,5,4,.45)
# open sign
o=Layer(W,H); o.tube([(55,226),(75,178),(99,218)],3,'#4a3224',1.4); o.shape(ell(75,177,5,5),'#8f8a8c',line=1.8,bev=2); o.shape(rnd([(34,227),(113,211),(115,268),(38,284)],6),'#ecd3b4',line=6,bev=3,ink='#352823'); drop(L,o,5,6,4,.35)
from PIL import Image as PI,ImageDraw as PD,ImageFont as PF
f=PF.truetype('/Users/ishani/Desktop/Projects/potted/assets/fonts/PottedSerif.ttf',68); t=PI.new('L',(260,110),0); PD.Draw(t).text((130,52),'OPEN',255,font=f,anchor='mm',stroke_width=3); t=np.array(t); M=cv2.getAffineTransform(np.float32([[0,0],[260,0],[0,110]]),np.float32([[36*S,225*S],[113*S,210*S],[40*S,284*S]])); m=cv2.warpAffine(t,M,(W*S,H*S),flags=cv2.INTER_AREA).astype(np.float32)/255; L.put(C('#2b1f1b'),m,0,0)
# ── bench ──
def slats(p0,p1,p2,p3,n,col,seed,shade):
    p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    for i in range(n): a,b=i/n,(i+1)/n; q=[p0+(p1-p0)*a,p0+(p1-p0)*b,p3+(p2-p3)*b,p3+(p2-p3)*a]; wood(L,q,mix(col,(20,36,18),shade),90,.6,seed+i,line=1.9,bev=3,g=(0,1),ga=.16,lines=1); rimlight(L,[q[0]+[2.5,2],q[3]+[2.5,-2]],1.3,.28)
OL='#56683a'; L.shadow([(224,560),(455,500),(820,500),(820,604),(456,604),(356,688),(224,688)],4,8,10,.5)
slats((456,515),(816,515),(816,598),(456,598),7,OL,30,.12); slats((352,580),(456,512),(456,600),(352,683),4,OL,40,.38); slats((225,578),(354,578),(354,683),(225,683),2,OL,50,.05)
gw(L,rect(456,496,822,517),mix(OL,(255,255,200),.12),0,60,(0,1)); gw(L,[(354,558),(458,494),(458,514),(354,580)],mix(OL,(20,36,18),.2),-30,61,(0,1)); gw(L,rect(222,556,359,580),mix(OL,(255,255,200),.12),0,62,(0,1)); rimlight(L,[(225,559),(356,559)],1.8,.5); rimlight(L,[(458,499),(820,499)],1.8,.5)
def paws(o,pts,col=PW,M=((1,0),(0,1)),clip=None,al=1.):
    for x,y,s in pts: paw(o,x,y-s*.2,s,col,M,clip,al)
cl=lambda s:cloth(1.,s)
o=Layer(W,H); o.shape(rnd([(456,470),(820,470),(822,494),(816,497),(460,497)],7),mix(CUS,'#c9803e',.25),bev=8,tex=cl(1)); o.shape(rnd([(430,431),(812,434),(822,444),(822,476),(462,474),(452,462)],9),CUS,bev=7,tex=cl(2),line=2)
c=o.clipmask(rnd([(430,431),(812,434),(822,444),(822,497),(456,497)],8)); paws(o,((498,481,12),(560,484,12),(740,482,12),(795,483,12),(500,452,9),(560,448,9),(795,452,9),(815,463,9)),clip=c)
o.shape(rnd([(228,505),(352,527),(352,558),(228,554)],7),mix(CUS,'#c9803e',.22),bev=8,tex=cl(3)); o.shape(rnd([(350,528),(456,468),(457,500),(352,560)],7),mix(CUS,'#a8622c',.42),bev=8,tex=cl(4)); o.shape(rnd([(228,498),(346,444),(434,434),(460,464),(358,527),(228,524)],12),CUS,bev=8,tex=cl(5),line=2)
paws(o,((247,535,12),(318,545,12),(302,473,11),(356,480,11),(290,505,11),(334,508,11),(382,457,10),(407,474,10),(248,502,11)),clip=None); paws(o,((376,524,10),(408,506,10),(443,484,8)),mix(PW,'#30150a',.3),((.75,0),(-.35,1)))
drop(L,o,4,7,6,.42)
# blanket: folded triangle with a fat hem
o=Layer(W,H); q=smooth([(512,454),(560,440),(630,423),(738,424),(796,441),(792,448),(752,462),(728,486),(700,530),(680,553),(660,545),(620,500),(575,472),(520,459)]); o.shape(q,'#ffc777',bev=9,tex=cl(8)); c=o.clipmask(q)
for a,b in(((560,448),(668,520)),((640,430),(690,520)),((730,430),(706,500))): o.stroke(smooth([a,((a[0]+b[0])/2+8,(a[1]+b[1])/2-6),b],False),5,'#eda255',clip=c,al=.55); o.stroke(smooth([(a[0]+7,a[1]),((a[0]+b[0])/2+15,(a[1]+b[1])/2-6),(b[0]+5,b[1])],False),4,'#ffe2ac',clip=c,al=.6)
e=smooth([(516,456),(575,470),(622,498),(656,540),(680,548),(700,528),(728,484),(754,460),(792,445)],False); o.tube(e,10,'#ffe3bd'); 
for i in range(2,len(e)-2,3): o.stroke([e[i]+[-1.5,-3],e[i]+[1.5,3]],1.1,'#c98a58',al=.7)
drop(L,o,5,8,6,.42)
def ball(x,y,rr,col,kind='seam',o=None):
    o=Layer(W,H); o.shape(ell(x,y,rr,rr),col,bev=rr*.55,bk=.7,ga=.3,g=(.6,1)); c=o.clipmask(ell(x,y,rr-1,rr-1)); d=C(col)*.62
    if kind=='seam': [o.stroke(smooth(p,False),1.8,d,clip=c) for p in([(x-rr,y-rr*.3),(x-rr*.2,y-rr*.05),(x+rr*.5,y-rr)],[(x-rr*.7,y+rr*.8),(x+rr*.1,y+rr*.25),(x+rr,y+rr*.2)],[(x-rr*.25,y-rr*.05),(x+rr*.1,y+rr*.25)])]
    else:
        for i,(a,cc) in enumerate(((.2,'#f3b550'),(1.25,'#3f86c8'),(2.3,'#f3b550'),(.75,'#2f6fb0'),(1.8,'#3f86c8'))):
            for j in range(-3,4): nx,ny=-math.sin(a),math.cos(a); t=np.linspace(-1,1,16); k=j*rr*.17+(i-2)*rr*.22; P=np.stack([x+np.cos(a)*t*rr+nx*(k+rr*.25*(1-t*t)),y+np.sin(a)*t*rr+ny*(k+rr*.25*(1-t*t))],1); (o.stroke(P,rr*.17+1.4,C(cc)*.45,clip=c),o.stroke(P,rr*.17,cc,clip=c)) if abs(j)<2 else None
        o.stroke(ell(x,y,rr,rr),2.4,'#132a40',True)
    o.shape(ell(x-rr*.36,y-rr*.42,rr*.24,rr*.16,-.6),'#ffffff',line=0,bev=0,al=.55,soft=1.2); L.shadow(ell(x+3,y+rr-1,rr*.8,rr*.2),0,0,3,.6); drop(L,o,5,5,5,.35)
ball(480,430,21,'#8fb845')
# ── leashes ──
o=Layer(W,H); wood(o,rnd(rect(518,79,795,115),4),'#a5653a',0,1.2,70,bev=5,lines=7); rimlight(o,[(522,82),(791,82)],2,.65); drop(L,o,4,9,6,.45)
o=Layer(W,H); ST='#b9bcc2'
def ring(x,y,r_): o.tube(ell(x,y,r_,r_*1.08),3.4,ST,1.5)
def lead(x,w,ya,yb,c,end):
    a=[(x-w/2,ya),(x-w/2,112),(x-w*.42,103),(x,98),(x+w*.42,103),(x+w/2,112),(x+w/2,yb)]; o.tube(np.vstack([a[:1],smooth(a[1:-1],False),a[-1:]]),6.6,c,1.8)
    for X,Y in((x-w/2,ya),(x+w/2,yb)): o.shape(rnd(rect(X-4,Y-4,X+4,Y+5),2),ST,line=1.5,bev=2)
    ring(x-w/2,ya+13,6.5)
    if end: o.tube(smooth([(x+w/2,yb+4),(x+w/2-11,yb+30),(x+w/2-7,yb+46),(x+w/2+7,yb+46),(x+w/2+11,yb+30)]),6,c,1.8)
    else: ring(x+w/2,yb+13,6.5)
lead(548,21,268,302,'#b8372c',True); lead(600,20,244,290,'#4b4c55',False); lead(651,19,248,276,'#4b4c55',False)
o.tube([(706,112),(706,170)],7,'#7d4fa6',1.8); o.tube(smooth([(706,170),(692,200),(694,226),(706,232),(718,226),(720,200)]),9,'#7d4fa6',2); [o.stroke([(692+i*.0+q*0,196+i*9),(700,200+i*9)],1.4,'#54267c') for i in range(3) for q in(0,)]
for x in(548,600,651,706,767): o.tube([(x,90),(x,106)],4.6,ST,1.6)
# honey bear with a stitched tummy
BE='#e0964a'; o.tube(ell(767,108,7,8),3,ST,1.4); 
o.shape(ell(757,221,10,14,.15),BE,bev=5); o.shape(ell(778,221,10,14,-.15),BE,bev=5); o.shape(ell(752,194,7,16,.35),BE,bev=4); o.shape(ell(783,194,7,16,-.35),BE,bev=4); o.shape(ell(767.5,192,15.5,24),BE,bev=8)
for x in(750,785): o.shape(ell(x,136,6.5,6.5),BE,bev=3)
o.shape(ell(767.5,151,22.5,21),BE,bev=8); o.shape(ell(767.5,158,8.5,6.5),'#f0b878',line=0,bev=2)
for x in(757,778): o.shape(ell(x,150,2.3,2.8),'#2a1610',line=0,bev=0)
o.shape(ell(767.5,155.5,3.2,2.3),'#2a1610',line=0,bev=0); o.stroke(smooth([(763,160),(765.5,162),(767.5,160),(769.5,162),(772,160)],False),1.3,'#4a2a18'); drop(L,o,6,9,5,.36)
# ── the framed paw print ──
o=Layer(W,H); wood(o,rnd(rect(1010,131,1196,337),3),'#8f5330',90,1,80,bev=6,g=(1,0),ga=.12); o.shape(rect(1023,145,1183,323),'#f6d9b6',line=2.2,bev=0,ga=.05,tex=cloth(.5,3)); rimlight(o,[(1014,331),(1014,135),(1190,135)],1.8,.45); PB='#6b3f26'
for x,y,a,b,t in((1059,227,12.5,18,-.32),(1084,199,13,20,-.12),(1118,198,13,20,.12),(1143,225,12.5,18,.32)): o.shape(ell(x,y,a,b,t),PB,line=1.4,bev=2,ga=.05)
o.shape(smooth([(1101,224),(1118,231),(1130,248),(1139,264),(1136,281),(1122,286),(1101,281),(1080,286),(1066,281),(1063,264),(1072,248),(1084,231)],True,7),PB,line=1.4,bev=3,ga=.05)
for x,y in((1043,168),(1043,299),(1160,299),(1160,168)): paw(o,x,y,11,'#df9152')
drop(L,o,6,10,7,.42)
# ── cat tree ──
o=Layer(W,H)
def plat(x0,x1,y,d,t,col=HON,sk=16): # a carpeted board seen from slightly above
    top=[(x0+sk*.2,y),(x1-sk,y),(x1,y+d),(x0+sk,y+d)]; o.shape(hull(top,Q(*top)+[0,t]),mix(col,'#8a4f24',.35),bev=3,line=2.4); o.shape([(x0+sk,y+d),(x1,y+d),(x1,y+d+t),(x0+sk,y+d+t)],mix(col,'#8a4f24',.16),line=1.6,bev=3,tex=cloth(.8,int(x0))); o.shape(top,mix(col,'#fff0c8',.22),line=1.8,bev=4,tex=cloth(1.1,int(y))); rimlight(o,[(x0+sk+1,y+d+1.5),(x1-1,y+d+1.5)],1.5,.6)
plat(842,1032,568,25,14,HON,22); rope(o,886,345,585,30); rope(o,976,455,585,30); plat(932,1037,506,14,12); rope(o,976,420,512,30) if 0 else None
plat(838,933,460,13,12); rope(o,886,340,464,30); rope(o,965,285,382,30); 
# little house
o.shape([(914,372),(932,386),(932,458),(914,443)],mix(HON,'#7a4420',.45),bev=4); o.shape([(914,372),(994,369),(1015,385),(932,386)],mix(HON,'#fff0c8',.28),bev=3,tex=cloth(1,3)); o.shape(rnd(rect(932,385,1016,459),4),HON,bev=7,tex=cloth(1.1,7)); o.shape(ell(923,415,4.5,22),'#4a2414',line=1.6,bev=0); o.shape(ell(973,422,28,28),'#4a2414',line=2.6,bev=5,bk=-.7,ga=-.3); o.stroke(ell(973,422,31,31),2.4,'#ffdca6',True,al=.6); pass
plat(826,992,319,14,12); rope(o,886,200,323,30); plat(922,1016,269,11,11)
# top bed with a raised rim
o.shape([(824,165),(848,176),(848,204),(842,204),(824,190)],mix(HON,'#7a4420',.3),bev=4); o.shape(rect(842,166,926,196),mix(HON,'#8a4f24',.35),line=2,bev=3); o.shape([(824,165),(916,164),(944,173),(944,176),(918,170),(848,176)],mix(HON,'#fff0c8',.3),line=1.8,bev=2); o.shape(rnd([(846,190),(944,190),(945,203),(842,204)],3),HON,bev=4,tex=cloth(1,5)); o.shape([(918,170),(944,173),(945,203),(938,196)],HON,line=1.8,bev=3)
for x,y0,y1,c in((843,205,238,'#d8b88c'),(1006,291,316,'#d8b88c')): o.stroke([(x,y0),(x,y1)],2.4,'#3a2216'); o.shape(ell(x,y1+7,9,9),c,bev=5,bk=.8); o.shape(ell(x-3,y1+4,2.4,2),'#ffffff',line=0,bev=0,al=.7)
L.shadow([(850,600),(1036,600),(1050,612),(870,614)],4,3,6,.6); drop(L,o,13,12,9,.38); ball(1010,496,18,'#e0809b')
# ── plants: every leaf from its stalk to its tip, as in the picture ──
LC=('#41752f','#5c9135','#84a83a')
def tl(o,x0,y0,x1,y1,wd,c):
    a=math.atan2(y1-y0,x1-x0); ln=math.hypot(x1-x0,y1-y0); n=16; b=.34*(1 if math.cos(a)>=0 else -1)*(1 if abs(math.cos(a))>.35 else 0); t=np.linspace(0,1,n+1); q=np.stack([x0+(x1-x0)*t,y0+(y1-y0)*t],1); N0=np.array([-math.sin(a),math.cos(a)]); q=q-N0*(np.sin(np.pi*t)*ln*b*.22)[:,None]
    d=np.gradient(q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]; N=np.stack([-d[:,1],d[:,0]],1); w=wd/2*np.sin(np.pi*t**.80)**.62; w[0]=.8; w[-1]=0; A,B=q+N*w[:,None],q-N*w[:,None]; out=np.vstack([A,B[::-1]]); m=o._mask(out)
    if m is None: return
    m,mx,my=m; h,W_=m.shape; Y,X=np.mgrid[0:h,0:W_].astype(np.float32); P=np.stack([(X+mx)/S,(Y+my)/S],-1); D=((P[:,:,None,:]-q[None,None])**2).sum(-1); k=D.argmin(-1); off=((P-q[k])*N[k]).sum(-1); al=((P-q[k])*d[k]).sum(-1); u=(k+al/(ln/n))/n; ac=off/np.maximum(w[k],1); vn=6 if ln>50 else 4
    up=N[:,1].mean()<0; side=np.where((ac>0)==up,1,-1); v=.16*side+.17*np.cos(2*np.pi*(u*vn-np.abs(ac)*.8))*(1-np.abs(ac)*.6)-.22*np.abs(ac)**2; col=C(LC[c]); LO=col*np.array([.42,.48,.50],np.float32); HI=np.minimum(col*np.array([1.34,1.22,1.05],np.float32)+[18,18,4],255); v=v[...,None]; o.put((col+(HI-col)*np.maximum(v,0)*1.4+(LO-col)*np.maximum(-v,0)*1.3).astype(np.float32),m,mx,my); ink=(38,44,24)
    if ln>22:
        for z in range(1,vn):
            i_=int((z/vn*.86+.02)*n)
            for V,_ in((N,1),(-N,-1)): e=q[min(n,i_+2)]+V[min(n,i_+2)]*w[min(n,i_+2)]*.80; o.stroke([q[i_],(q[i_]+e)/2+d[i_]*1.2,e],max(.8,wd*.022),mix(col,LO,.75))
    o.stroke(q[:-1],max(1.1,wd*.04),mix(col,LO,.8)); o.stroke(out,2.2,ink,True)
def plant(leaves,pot=None,hang=None,root=None,stems=(),sh=(12,12)):
    o=Layer(W,H)
    if root:
        cx,y,rx,b,h,sd=pot; basket(o,cx,y,rx,rx*.24,b,h,'#a9663a',rows=8,cols=12,seed=sd)
        for l in leaves:
            if len(l)<7: a,b_=np.array(root),np.array(l[:2],float); o.tube(smooth([a+[(b_[0]-a[0])*.12,0],(a*.45+b_*.55)+[(a[0]-b_[0])*.12,-3],b_],False),4.6,'#5a8a38',1.4)
    if hang:
        cx,y,rx,h,sd,ap,ends=hang
        for e in ends[1:2]: o.tube([ap,e],4.6,'#8a5430',1.6)
        for l in leaves[:6]: tl(o,*l[:6])
        basket(o,cx,y,rx,rx*.24,0,h,'#a9663a',rows=7,cols=10,seed=sd,hang=True)
        for e in(ends[0],ends[2]):
            o.tube([ap,e],5,'#8a5430',1.7); n=int(math.dist(ap,e)/7)
            for t in np.linspace(.04,.96,n): x_,y_=ap[0]+(e[0]-ap[0])*t,ap[1]+(e[1]-ap[1])*t; o.stroke([(x_-2,y_+2),(x_+2,y_-2)],1.1,'#4e2d18')
        leaves=leaves[6:]
    for st in stems: o.tube(smooth(st,False),3.2,'#4e7d33',1.3)
    for l in leaves: tl(o,*l[:6])
    drop(L,o,*sh,8,.36)
X_=(0,)
plant([(416,72,382,58,24,2),(489,70,529,64,23,1),(446,84,431,60,21,1),(452,82,474,62,21,1),(462,94,488,82,19,0),(490,86,507,85,15,0),
  (414,98,359,107,26,2),(495,96,537,121,26,1),(410,118,424,98,20,0),(462,98,481,118,23,1),(394,120,358,148,24,2),(434,92,428,108,17,2),(438,94,448,114,16,2),(443,109,431,143,26,2),(404,120,405,151,25,2),(484,113,493,137,16,1),(504,130,534,160,24,1),
  (393,157,371,186,21,2),(400,175,420,199,19,2),(397,197,378,222,19,2),(400,215,419,233,15,2),(397,231,398,259,19,2),(504,173,482,200,21,1),(508,167,530,193,21,1),(504,204,486,228,19,1),(507,199,523,222,17,1),(508,227,509,255,19,1)],
  hang=(451,121,54,60,5,(449,-10),((401,121),(449,76),(500,117))),stems=([(397,140),(399,178),(396,206),(397,234)],[(502,142),(506,168),(504,196),(507,230)]))
plant([(1178,46,1152,39,21,1),(1218,45,1247,42,19,1),(1194,63,1183,38,16,1),(1196,61,1210,42,15,1),(1202,68,1220,62,14,0),(1222,60,1231,60,11,0),
  (1176,67,1133,77,21,1),(1224,68,1252,85,20,1),(1186,66,1174,79,14,0),(1202,69,1215,83,16,1),(1184,64,1181,76,13,2),(1196,64,1193,80,13,2),(1157,86,1134,110,21,1),(1166,87,1167,110,18,2),(1184,79,1183,104,17,1),(1214,81,1221,100,12,1),(1232,95,1251,120,20,1),
  (1158,110,1141,125,14,2),(1160,123,1143,148,16,2),(1163,127,1177,150,16,1),(1162,152,1147,172,17,1),(1165,162,1177,181,14,1),(1163,179,1163,203,16,1),(1229,130,1215,154,16,1),(1232,127,1248,149,17,1),(1228,160,1215,183,15,1),(1232,157,1244,179,15,1),(1231,183,1231,208,15,1)],
  hang=(1197,86,34,47,9,(1196,-10),((1166,86),(1193,46),(1229,82))),stems=([(1160,100),(1162,130),(1163,160),(1163,180)],[(1228,104),(1230,136),(1229,162),(1231,186)]))
plant([(28,32,76,21,25,2),(2,52,16,20,28,1),(-10,50,-20,20,28,1),(5,54,30,42,18,0),(33,46,50,46,15,0),(0,60,-30,66,24,1),
  (38,58,82,84,29,1),(26,60,38,80,16,0),(8,55,22,80,28,2),(18,81,35,103,20,1),(49,96,79,127,26,1),
  (48,141,23,172,24,2),(50,138,75,163,23,1),(48,175,26,201,21,2),(50,168,66,191,19,1),(49,196,49,224,18,2)],
  hang=(6,82,45,62,12,(6,-20),((-30,80),(2,40),(43,79))),stems=([(45,104),(49,140),(47,170),(49,198)],))
plant([(1168,410,1115,344,56,1),(1186,400,1244,325,56,1),(1156,412,1073,462,48,1),(1202,406,1284,433,46,1),(1143,444,1107,475,28,0),(1168,446,1140,471,26,0),(1206,434,1251,471,36,0),(1174,436,1208,473,36,2)],pot=(1173,482,56,43,86,3),root=(1173,486))
# ── rug: braided rings, every strand drawn ──
RX,RY=402,125; X0,Y0=898,744; L.shadow(ell(X0,Y0+5,RX+3,RY+3,0,90),4,6,6,.5); L.shape(ell(X0,Y0+5,RX,RY,0,120),'#b98544',line=2.6,bev=3); L.shape(ell(X0,Y0,RX,RY,0,120),'#d9b783',line=2.2,bev=0)
RC=['#f4dfb1','#eed4a0','#f4dfb1','#a8743a','#97652f','#d68c4c','#c97d40','#f4dfb1','#eed4a0','#f4dfb1','#b0623a','#c67945','#f4dfb1','#eed4a0','#f4dfb1','#eed4a0']; n=len(RC)
for j,c in enumerate(RC):
    k0=1-j/n; k=1-(j+.5)/n; wd=1/n; m=max(9,int(2*math.pi*k*21)); r=np.random.default_rng(j); L.stroke(ell(X0,Y0,RX*k0-1,RY*k0-1,0,120),1.2,C(c)*np.array([.7,.58,.46]),True)
    for i in range(m):
        a=2*math.pi*(i+.5*(j%2))/m; da=2*math.pi/m; f=lambda aa,kk:(X0+math.cos(aa)*RX*kk,Y0+math.sin(aa)*RY*kk); q=[f(a-da*.75,k+wd*.40),f(a-da*.1,k+wd*.5),f(a+da*.65,k-wd*.1),f(a+da*.75,k-wd*.42),f(a+da*.1,k-wd*.5),f(a-da*.65,k+wd*.08)]
        L.shape(smooth(q,True,3),C(c)*r.uniform(.94,1.05),line=.8 if j in(3,4) else .5,bev=3.2 if j in(3,4) else 2.4,bk=.6 if j in(3,4) else .34,ga=.2 if j in(3,4) else .08,g=(.5,1),ink=C(c)*(np.array([.62,.55,.5]) if j in(3,4) else np.array([.86,.80,.74])))
# ── beds ──
def shrink(p,k,dy=0): p=np.array(p,float); c=p.mean(0); return (p-c)*k+c+[0,dy]
def bed(top,inner,h,col,pw,pts,face,seed,cush=None,seams=()):
    """padded bed: outer wall, fat rounded rim, sunken inside with a soft cushion, seams and piping"""
    o=Layer(W,H); T=smooth(top,True,7); I=smooth(inner,True,7); D=C(col)*np.array([.88,.83,.83]); o.shape(hull(T,T+[0,h]),D,bev=12,ga=.22,tex=cl(seed)); c0=o.clipmask(hull(T,T+[0,h])); paws(o,face,mix(pw,D,.35),clip=c0); o.shape(T,col,bev=12,bk=.8,ga=.06,tex=cl(seed+1),line=2)
    cT=o.clipmask(T)
    for a,b in seams: o.stroke(smooth([a,((a[0]+b[0])/2+3,(a[1]+b[1])/2-4),b],False),2,C(col)*.55,clip=cT); o.stroke(smooth([(a[0]+3,a[1]+1),((a[0]+b[0])/2+6,(a[1]+b[1])/2-3),(b[0]+3,b[1])],False),1.6,mix(col,(255,255,255),.25),clip=cT,al=.6)
    paws(o,pts,mix(pw,col,.22),clip=cT); o.shape(I,mix(col,(60,34,34),.36),line=2.4,bev=8,bk=-.8,ga=-.2); cI=o.clipmask(I); cu=cush or mix(col,(255,240,220),.35); J=shrink(I,.93,9); o.shape(J,cu,bev=14,bk=.75,tex=cl(seed+2),line=1.8,clip=cI); m=J.mean(0); w=np.ptp(J[:,0]); hh=np.ptp(J[:,1])
    cJ=o.clipmask(J)*cI
    for u,v,l in((-.20,-.10,.16),(.12,-.16,.18),(.22,.12,.14),(-.08,.16,.2)):   # soft creases where a pet has slept
        x,y=m+[u*w,v*hh]; k=smooth([(x-l*w/2,y+hh*.03),(x,y-hh*.045),(x+l*w/2,y+hh*.03)],False); o.stroke(k+[0,2.5],5,mix(cu,col,.75),clip=cJ,al=.35); o.stroke(k,1.5,mix(C(cu)*.7,col,.4),clip=cJ,al=.75)
    o.stroke(I,2.4,mix(col,(255,255,255),.28),True,al=.5); L.shadow(hull(T,T+[0,h]),6,8,8,.5); L.over(o)
bed([(376,650),(410,612),(452,587),(545,584),(640,587),(669,604),(655,636),(612,664),(500,670),(396,664)],[(412,646),(462,608),(545,603),(630,606),(628,620),(594,650),(500,655)],36,'#71839f','#fff3e4',((465,595,7),(505,592,7),(555,592,7),(600,594,7),(640,597,6),(432,612,6),(412,628,6),(645,617,6),(628,640,6),(436,660,7),(480,664,7),(530,664,7),(578,660,7),(394,650,6)),((392,682,9),(436,691,9),(486,695,9),(540,697,9),(586,692,9),(628,674,8)),20,'#8494ab',(((452,587),(466,607)),((640,587),(626,607)),((396,664),(416,646)),((612,664),(592,649))))
o=Layer(W,H); base=smooth([(250,692),(292,690),(332,698),(372,696),(412,700),(452,698),(488,704),(496,716),(494,730),(470,748),(446,770),(424,794),(404,818),(386,821),(340,816),(296,815),(252,806),(208,808),(160,805),(137,798),(139,785),(162,767),(186,748),(208,724),(228,702)],True,6); o.shape(base,'#dcbd98',bev=9,ga=.18,line=2.2); topm=smooth([(250,692),(292,690),(332,698),(372,696),(412,700),(452,698),(488,704),(490,714),(468,732),(444,754),(422,777),(400,800),(384,803),(340,798),(296,797),(252,789),(208,790),(162,788),(141,786),(162,767),(186,748),(208,724),(228,702)],True,6); o.shape(topm,'#f3dec2',line=0,bev=10,bk=.5,ga=.08,tex=cl(3)); cm=o.clipmask(topm)
for a,m,b in(((322,694),(288,740),(244,792)),((404,698),(372,744),(330,800)),((206,726),(330,738),(466,738)),((172,760),(300,768),(434,768))): o.stroke(smooth([a,m,b],False),7,'#cfab86',clip=cm,al=.45); o.stroke(smooth([a,m,b],False),1.6,'#b58d68',clip=cm,al=.9); o.stroke(smooth([(a[0]+6,a[1]+4),(m[0]+6,m[1]+5),(b[0]+6,b[1]+4)],False),4,'#fff3df',clip=cm,al=.6)
L.shadow(base,5,8,8,.5); L.over(o)
bed([(1282,596),(1330,582),(1410,579),(1496,582),(1545,602),(1590,632),(1580,652),(1460,664),(1335,664),(1306,634)],[(1326,604),(1410,600),(1484,603),(1548,637),(1450,647),(1358,646)],42,'#f2dab6',PW,((1345,593,6),(1395,590,6),(1450,590,6),(1520,602,7),(1562,628,7),(1550,648,7),(1500,655,7),(1450,657,7),(1395,657,7),(1350,655,7)),((1325,668,9),(1362,684,9),(1420,686,9),(1480,684,9),(1540,680,8)),30,'#f0d4ae',(((1496,582),(1482,602)),((1580,650),(1546,638)),((1335,664),(1358,646))))
# the blue throw slipping off the bed
o=Layer(W,H); q=smooth([(1151,634),(1185,617),(1225,612),(1255,604),(1282,588),(1306,592),(1330,614),(1352,628),(1382,646),(1378,655),(1345,648),(1318,640),(1304,648),(1298,668),(1262,676),(1230,687),(1212,676),(1196,658)]); o.shape(q,'#5c93c4',bev=10,tex=cl(4)); c=o.clipmask(q)
for a,m,b in(((1290,590),(1262,630),(1228,684)),((1262,602),(1226,632),(1208,670)),((1306,596),(1290,632),(1280,674))): o.stroke(smooth([a,m,b],False),8,'#3f709c',clip=c,al=.5); o.stroke(smooth([(a[0]+8,a[1]),(m[0]+9,m[1]),(b[0]+9,b[1])],False),5,'#8fbbdc',clip=c,al=.6)
paws(o,((1172,636,7),(1203,624,7),(1230,637,7),(1264,612,7),(1290,602,6),(1287,618,6),(1300,632,6),(1254,640,6),(1265,654,7),(1226,664,7),(1198,648,6),(1330,630,6)),'#e8f4ff',clip=c); drop(L,o,6,8,6,.42)
bed([(1378,690),(1420,676),(1530,673),(1632,676),(1690,702),(1730,740),(1690,772),(1560,776),(1450,774),(1400,735)],[(1420,702),(1530,697),(1612,700),(1672,740),(1600,755),(1480,754),(1444,732)],40,'#e58690','#fff0ee',((1395,697,8),(1440,688,8),(1500,684,8),(1560,684,8),(1620,686,8),(1660,700,8),(1402,722,8),(1424,744,8),(1452,766,8),(1510,767,8),(1570,768,8),(1630,766,8)),((1410,772,9),(1460,796,10),(1520,800,10),(1590,800,10)),40,'#dc7884',(((1632,676),(1612,700)),((1450,774),(1480,754)),((1378,690),(1420,702))))
ball(1316,714,30,'#3f86c8','yarn')
bed(list(ell(1391,874,188,76,0,14)),list(ell(1391,868,140,47,0,14)),44,'#ea9098','#fff0ee',tuple((1391+math.cos(a)*165,876+math.sin(a)*61,9) for a in np.linspace(.2,6.1,15)),((1250,930,10),(1330,950,10)),50,'#e88792')
paws(L,tuple((1391+x,868+y,9) for x,y in((-60,8),(-10,-10),(40,6),(-32,34),(20,32),(78,24),(-86,28))),'#f9dcd6',al=.8)
plant([(18,778,-32,690,66,1),(42,766,128,683,62,2),(62,772,162,808,50,1),(-8,806,-50,840,34,0),(66,806,120,850,38,0),(42,850,102,886,40,0),(28,810,70,853,42,2),(18,836,18,903,46,1)],pot=(18,878,57,44,92,14),root=(20,884))
plant([(1652,820,1579,744,68,1),(1664,802,1706,726,58,1),(1634,826,1535,881,52,1),(1626,864,1574,910,36,0),(1680,846,1720,870,36,0),(1662,846,1694,884,40,2),(1645,864,1645,924,46,1)],pot=(1655,906,58,44,92,21),root=(1656,912))
# ── light: the same last pass as the other rooms ──
space.finish(L,(230,120),warm=.12,bloom=.07,vig=.24); im=L.a[...,:3].copy()
n='shop2'+('_'+OPEN if OPEN else ''); im=cv2.resize(im,(2508,1403),interpolation=cv2.INTER_AREA) if S==2 else im; cv2.imwrite('rooms/'+n+'.png',im[...,::-1].clip(0,255).round().astype(np.uint8))
