from paint import *; import sys
W,H=1677,938; L=Layer(W,H); OPEN=sys.argv[1] if len(sys.argv)>1 else ''
GR='#3a7d42'; GD='#265c33'; GL='#5b9f50'; WALL='#fbe3ae'; WD='#a35a2c'; HON='#dda565'; CUS='#f6c985'; PW='#5c3018'
Q=lambda *p:np.array(p,float)
def hull(*a): return cv2.convexHull(np.vstack([np.array(p,np.float32) for p in a]).astype(np.float32))[:,0].astype(float)
def gw(o,p,col=GR,ang=90,seed=0,g=(1,0),ga=.2,bev=5,line=2.4,**k): wood(o,p,col,ang,.55,seed,line,bev,.65,g,ga,k.pop('lines',2),**k)
# ── room ──
L.shape(rect(-20,-20,W+20,H+20),WALL,line=0,bev=0,ga=.07,tex=lambda X,Y:noise(*X.shape,150*S,110*S,3)*.035)
wc=L.clipmask(rect(430,12,1250,548))
# floor: big terracotta tiles, honey light on the ridges
fl=[(-20,790),(150,705),(300,600),(455,566),(1262,566),(1480,600),(W+20,700),(W+20,H+20),(-20,H+20)]; L.shape(fl,'#8f4a22',line=0,bev=0); cf=L.clipmask(fl); r=np.random.default_rng(4); ys=[560,584,622,682,770,875,1000]
for j in range(6):
    a,b=ys[j],ys[j+1]; pr=lambda u,y:(836+u*(y-250)/310,y); u=-1500+(j%2)*92
    while u<1500: L.shape(rnd([pr(u+1.5,a+1.5),pr(u+182,a+1.5),pr(u+182,b-1.5),pr(u+1.5,b-1.5)],6),mix(('#cf7f42','#c4743a','#d98b4c')[int(r.integers(3))],'#b9672f',r.uniform(0,.5)),line=1.4,bev=4,bk=.55,ga=.06,ink='#6e3517',tex=grain(0,.7,int(r.integers(9999))),clip=cf); u+=184
# skirting
L.shadow(rect(800,560,1262,570),0,6,6,.5); gw(L,rect(800,540,1250,566),GR,0,1,(0,1)); rimlight(L,[(802,543),(1249,543)],1.6,.5); gw(L,[(1250,540),(1266,548),(1266,574),(1250,566)],GD,0,2)
L.stroke([(1249,14),(1249,540)],1.6,'#b98a4e',al=.8); L.shape([(1250,0),(1677,-40),(1677,700),(1250,566)],'#eccb8c',line=0,bev=0,ga=0,al=.55)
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
    rimlight(L,[p for p in outl(x0+t*.35,x1-t*.35,top+t*.4,y0-4,y1-4)][:34],2,.5)
    if OPEN==kind:
        L.shape(d,'#fbe2b0',line=0,bev=0,ga=-.2,clip=ci); cd=L.clipmask(d); fy=yf((d0+x1)/2)
        L.shape([(d0,fy-60),(x1,fy-52),(x1,fy+40),(d0,fy+30)],'#c4743a',line=1.6,bev=0,ga=-.2,clip=cd)
        if kind=='food':
            for j,y in enumerate((210,300,390)): 
                for n in range(4): xx=d0+26+n*30; c=('#e58f78','#7fae63','#6f9ac0','#e9b64c')[(n+j)%4]; L.shape(rnd(rect(xx-11,y-40,xx+11,y),4),c,line=1.8,bev=3,clip=cd); L.shape(rect(xx-7,y-27,xx+7,y-13),'#fbf0da',line=1,bev=0,clip=cd)
                wood(L,rect(d0,y,x1,y+11),HON,0,seed=j,clip=cd,lines=2)
        else:
            L.shape(rect(d0+34,170,d0+92,262),'#bfe6f4',line=3,bev=0,ga=-.2,ink=C(WD)*.6,clip=cd); L.stroke([(d0+63,170),(d0+63,262)],3,C(WD),clip=cd); leaf(L,d0+58,fy-60,-2.0,60,30,'#5fa63c',-.2,clip=cd); leaf(L,d0+58,fy-60,-1.2,64,30,'#4a8f3a',.2,clip=cd); leaf(L,d0+58,fy-60,-1.6,74,32,'#74b544',0,clip=cd); L.shape([(d0+40,fy-64),(d0+78,fy-64),(d0+72,fy-26),(d0+46,fy-26)],'#cf7443',bev=5,g=(1,0),ga=.35,clip=cd)
        L.shape(ell(d0+60,300,70,170),'#fff0c0',line=0,bev=0,ga=0,clip=cd,al=.35,soft=22)
        e=d0+w*.13; wood(L,[(d0,top+w*.42),(e,top+w*.30),(e,yf(e)+26),(d0,yf(d0)+3)],WD,90,seed=k,clip=ci,g=(1,0),ga=.3)
    else:
        wood(L,d,'#8d4a22',90,1,k,line=2.6,bev=7,g=(1,0),ga=.10,clip=ci,lines=6); m=w*.085; dd=outl(d0+m,x1-t-m,top+t*1.6+w*.16,yf(d0+m)-4,yf(x1-t-m)-4); wood(L,dd,WD,90,1.1,k+3,line=2.2,bev=4,g=(1,0),ga=.05,clip=ci,lines=9); cd=L.clipmask(dd); a,b=d0+m,x1-t-m
        for z in(.33,.67): x=a+(b-a)*z; L.stroke([(x,0),(x,900)],2.6,'#57270f',clip=cd); L.stroke([(x+2.6,0),(x+2.6,900)],1.3,'#d08a4e',clip=cd,al=.6)
        for v in(.56,.86): y=top+(y0-top)*v; q=[(a-5,y),(b+1,y+w*.07),(b+1,y+w*.23),(a-5,y+w*.19)]; L.shadow(q,2,5,4,.45,clip=cd); wood(L,q,'#b0652f',5,1,k+int(v*9),bev=5); rimlight(L,[(a-3,y+3),(b,y+w*.07+3)],1.8,.6)
        kx,ky=x1-t-m*.9,top+(y0-top)*.63; L.shape(ell(kx+5,ky-2,9,16),(40,18,14),line=0,bev=0,al=.5,soft=2); L.shape(ell(kx,ky,11,15),'#efb23a',bev=6,bk=.95,line=2.2); L.shape(ell(kx-3,ky-5,3,4.5),'#fff3c4',line=0,bev=0,soft=.6)
    L.shape([(d0-2,top+w*.3),(d0+20,top+w*.2),(d0+16,yf(d0)+8),(d0-2,yf(d0)+4)],(30,12,14),line=0,bev=0,ga=0,clip=ci,al=.45,soft=6)
arch(1465,1706,8,592,676,7,'food'); arch(1264,1446,40,556,586,3,'foster')
# ── left: window wall and front door ──
L.shape([(-20,-20),(432,-20),(432,452),(228,590),(170,715),(-20,800)],GD,line=0,bev=0)
def outside(cl,x0,x1,sd):
    L.shape(rect(x0-5,-20,x1+5,520),'#9fdcf5',line=0,bev=0,ga=-.15,clip=cl); r=np.random.default_rng(sd)
    for cx,cy,s in((x0+.3*(x1-x0),66,1.2),(x0+.85*(x1-x0),130,.9)):
        for j in range(8): L.shape(ell(cx+(j-3.5)*13*s,cy+abs(3.5-j)*4*s+r.uniform(-4,4),22*s,16*s,0,22),'#fffaf0',line=0,bev=6,bk=.25,ga=.08,clip=cl)
    for y,c,n in((230,'#bfe08c',4),(320,'#9ccf62',4),(410,'#77b84c',4)):
        for j in range(n): blob(L,x0+(j+.2)*(x1-x0)/(n-1),y+(j%2)*16,58,56,c,sd+j+y,22,cl)
q=[(228,-20),(322,-20),(322,432),(228,472)]; cw=L.clipmask(q); outside(cw,228,322,3)
for a in(236,290): L.shape([(a+40,-10),(a+58,-10),(a-10,480),(a-34,480)],'#ffffff',line=0,bev=0,ga=0,clip=cw,al=.20)
gw(L,[(228,322),(338,300),(338,322),(228,347)],GR,-11,5,(0,1)); gw(L,rect(320,-20,344,446),GR,90,6); rimlight(L,[(324,0),(324,430)],2,.5)
gw(L,[(228,470),(344,432),(344,446),(228,500)],GR,-18,8,(0,1)); gw(L,rect(344,-20,398,446),GL,90,9,ga=.1); gw(L,[(398,-20),(431,-20),(431,432),(398,446)],GD,90,10)
L.shape([(352,20),(396,90),(396,380),(352,300)],'#a6d874',line=0,bev=0,ga=0,al=.22,soft=6)
gw(L,rect(172,-20,230,700),GD,90,11,lines=3); rimlight(L,[(176,0),(176,690)],2,.4)
gw(L,[(116,-20),(176,14),(176,703),(116,730)],GR,90,12); L.shape([(-20,-20),(116,-8),(116,730),(-20,795)],GR,line=2.4,bev=6,tex=grain(90,.5,13),g=(1,0),ga=-.1)
q=[(10,-20),(117,52),(117,427),(10,462)]; cd=L.clipmask(q); outside(cd,10,117,8); L.shape([(60,-10),(92,-10),(66,470),(30,470)],'#ffffff',line=0,bev=0,ga=0,clip=cd,al=.22)
for a,b,wd in(((117,46),(117,430),9),((8,466),(120,430),10),((10,-20),(120,54),9)): L.tube([a,b],wd,GL,2.2)
for p in([(10,512),(60,497),(60,730),(10,752)],[(86,488),(130,474),(130,700),(86,718)] if 0 else [(78,492),(108,483),(108,700),(78,714)]): L.shape(rnd(p,5),mix(GR,GD,.5),line=2.2,bev=5,bk=-.7,tex=grain(90,.5,4)); rimlight(L,[p[3],p[2]],1.8,.5)
o=Layer(W,H); o.shape(rnd([(133,428),(149,424),(150,492),(135,496)],6),'#8f8a8c',bev=4); o.shape(ell(142,475,2.6,5),'#2a2020',line=0,bev=0); o.shape(ell(153,449,13,16),'#f0a63a',bev=7,bk=.9); o.shape(ell(149,443,4,5),'#ffe6ae',line=0,bev=0,soft=.6); drop(L,o,5,5,4,.45)
# open sign
o=Layer(W,H); o.tube([(55,226),(75,178),(99,218)],3,'#4a3224',1.4); o.shape(ell(75,177,5,5),'#8f8a8c',line=1.8,bev=2); o.shape(rnd([(34,227),(113,211),(115,268),(38,284)],6),'#fbeed3',line=4.2,bev=4,ink='#6b3c20'); drop(L,o,5,6,4,.35)
from PIL import Image as PI,ImageDraw as PD,ImageFont as PF
f=PF.truetype('/Users/ishani/Desktop/Projects/potted/assets/fonts/PottedSerif.ttf',60); t=PI.new('L',(260,110),0); PD.Draw(t).text((130,52),'OPEN',255,font=f,anchor='mm'); t=np.array(t); M=cv2.getAffineTransform(np.float32([[0,0],[260,0],[0,110]]),np.float32([[36*S,225*S],[113*S,210*S],[40*S,284*S]])); m=cv2.warpAffine(t,M,(W*S,H*S),flags=cv2.INTER_AREA).astype(np.float32)/255; L.put(C('#5b3a22'),m,0,0)
# ── bench ──
def slats(p0,p1,p2,p3,n,col,seed,shade):
    p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    for i in range(n): a,b=i/n,(i+1)/n; q=[p0+(p1-p0)*a,p0+(p1-p0)*b,p3+(p2-p3)*b,p3+(p2-p3)*a]; wood(L,q,mix(col,(20,36,18),shade),90,.6,seed+i,line=1.9,bev=3,g=(0,1),ga=.16,lines=1); rimlight(L,[q[0]+[2.5,2],q[3]+[2.5,-2]],1.3,.28)
OL='#5f8443'; L.shadow([(224,560),(455,500),(820,500),(820,604),(456,604),(356,688),(224,688)],4,8,10,.5)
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
ball(480,430,21,'#9ad13c')
# ── leashes ──
o=Layer(W,H); wood(o,rnd(rect(518,79,795,115),4),'#b0652f',0,1.2,70,bev=5,lines=7); rimlight(o,[(522,82),(791,82)],2,.65); drop(L,o,4,9,6,.45)
o=Layer(W,H); ST='#b9bcc2'
def ring(x,y,r_): o.tube(ell(x,y,r_,r_*1.08),3.4,ST,1.5)
def lead(x,w,ya,yb,c,end):
    a=[(x-w/2,ya),(x-w/2,112),(x-w*.42,103),(x,98),(x+w*.42,103),(x+w/2,112),(x+w/2,yb)]; o.tube(np.vstack([a[:1],smooth(a[1:-1],False),a[-1:]]),6.6,c,1.8)
    for X,Y in((x-w/2,ya),(x+w/2,yb)): o.shape(rnd(rect(X-4,Y-4,X+4,Y+5),2),ST,line=1.5,bev=2)
    ring(x-w/2,ya+13,6.5)
    if end: o.tube(smooth([(x+w/2,yb+4),(x+w/2-11,yb+30),(x+w/2-7,yb+46),(x+w/2+7,yb+46),(x+w/2+11,yb+30)]),6,c,1.8)
    else: ring(x+w/2,yb+13,6.5)
lead(548,21,268,302,'#d8362f',True); lead(600,20,244,290,'#4a72b8',False); lead(651,19,248,276,'#e9a53a',False)
o.tube([(706,112),(706,170)],7,'#8b4ac0',1.8); o.tube(smooth([(706,170),(692,200),(694,226),(706,232),(718,226),(720,200)]),9,'#8b4ac0',2); [o.stroke([(692+i*.0+q*0,196+i*9),(700,200+i*9)],1.4,'#54267c') for i in range(3) for q in(0,)]
for x in(548,600,651,706,767): o.tube([(x,90),(x,106)],4.6,ST,1.6)
# honey bear with a stitched tummy
BE='#ee9a3a'; o.tube(ell(767,108,7,8),3,ST,1.4); 
for p in((753,136,8,8),(781,136,8,8)): o.shape(ell(*p),BE,bev=4)
o.shape(ell(746,196,9,15,.5),BE,bev=4); o.shape(ell(788,196,9,15,-.5),BE,bev=4); o.shape(ell(754,222,12,13),BE,bev=5); o.shape(ell(780,222,12,13),BE,bev=5); o.shape(ell(767,194,18,26),BE,bev=8); o.shape(ell(767,198,11,16),'#ffd08a',line=1.3,bev=3); o.shape(ell(767,150,22,19),BE,bev=8); o.shape(ell(767,156,9,7),'#ffdba6',line=1.2,bev=2)
for x in(758,776): o.shape(ell(x,149,2.4,3),'#2a1610',line=0,bev=0)
o.shape(ell(767,153,3,2.2),'#2a1610',line=0,bev=0); o.stroke(smooth([(762,158),(765,160),(767,157),(769,160),(772,158)],False),1.4,'#5c3018'); o.stroke(smooth([(752,168),(767,175),(782,168)],False),4.5,'#d8362f'); drop(L,o,6,9,5,.36)
# ── the framed painting: a cat and a dog on a hill, painted ──
def painting(x0,y0,x1,y1):
    o=Layer(W,H); wood(o,rnd(rect(x0,y0,x1,y1),3),'#a8602c',90,1,80,bev=7,g=(1,0),ga=.15); a,b,c_,d=x0+15,y0+15,x1-15,y1-15; o.shape(rect(a,b,c_,d),'#fff3da',line=2,bev=3,bk=-.6,ga=0); a+=9;b+=9;c_-=9;d-=9; G=rect(a,b,c_,d); o.shape(G,'#aee0ee',line=0,bev=0,ga=-.3); c=o.clipmask(G); rimlight(o,[(x0+4,y1-6),(x0+4,y0+4),(x1-6,y0+4)],2,.6)
    X=lambda u:a+(c_-a)*u; Y=lambda v:b+(d-b)*v; w=c_-a
    o.shape(ell(X(.80),Y(.17),w*.10,w*.10),'#ffe08a',line=0,bev=0,ga=0,clip=c)
    for u,v,s in((.22,.14,1),(.56,.24,.8)): [o.shape(ell(X(u)+(j-2)*9*s,Y(v)-(2-abs(2-j))*3*s,10*s,7*s),'#fffaf0',line=0,bev=2,ga=.05,clip=c) for j in range(5)]
    o.shape(smooth([(X(-.2),Y(.62)),(X(.25),Y(.46)),(X(.6),Y(.56)),(X(1.2),Y(.44)),(X(1.2),Y(1.2)),(X(-.2),Y(1.2))]),'#a9d08a',line=0,bev=5,clip=c); o.shape(smooth([(X(-.2),Y(.78)),(X(.4),Y(.66)),(X(1.2),Y(.72)),(X(1.2),Y(1.3)),(X(-.2),Y(1.3))]),'#79b357',line=0,bev=5,clip=c)
    o.tube([(X(.12),Y(.62)),(X(.13),Y(.44))],4,'#8d5a32',1); blob(o,X(.13),Y(.36),15,16,'#5fa63c',3,14,c)
    # dog
    DG='#d99748'; dx,dy=X(.62),Y(.62); K=w/150
    e=lambda x,y,rx,ry,col,ang=0,line=1.6,bev=4:o.shape(ell(dx+x*K,dy+y*K,rx*K,ry*K,ang),col,line=line,bev=bev,clip=c)
    o.tube(smooth([(dx+24*K,dy+44*K),(dx+40*K,dy+34*K),(dx+42*K,dy+18*K)],False),7*K,DG,1.5); e(0,34,25,31,DG); e(0,38,13,22,'#fff0d2',0,0,3); e(-13,60,9,7,DG); e(13,60,9,7,DG); e(0,-8,27,24,DG); e(-26,-4,9,20,'#9c5a28',.25); e(26,-4,9,20,'#9c5a28',-.25); e(0,-13,6,18,'#fff0d2',0,0,2); e(0,2,13,10,'#fff0d2',0,1.2,3); e(0,-3,5,3.6,'#3a1c12',0,0,1)
    for q in(-11,11): e(q,-11,3,4,'#3a1c12',0,0,0); e(q-1,-12.4,1.1,1.3,'#ffffff',0,0,0)
    o.stroke(smooth([(dx-6*K,dy+4*K),(dx-2*K,dy+7*K),(dx,dy+2*K),(dx+2*K,dy+7*K),(dx+6*K,dy+4*K)],False),1.5,'#5c3018'); o.stroke(smooth([(dx-17*K,dy+14*K),(dx,dy+19*K),(dx+17*K,dy+14*K)],False),5*K,'#d8443a'); e(0,20,3.6,3.6,'#f3c04a',0,1.2,2)
    # cat
    CT='#9aa3b0'; dx,dy=X(.25),Y(.75); K*=.92
    o.tube(smooth([(dx-16*K,dy+30*K),(dx-32*K,dy+26*K),(dx-31*K,dy+6*K)],False),6*K,CT,1.4); e(0,22,18,23,CT); e(0,27,9,15,'#f7f1e6',0,0,3); e(-8,41,7,5,CT); e(8,41,7,5,CT)
    for q in(-1,1): o.shape([(dx+q*19*K,dy-12*K),(dx+q*17*K,dy-33*K),(dx+q*3*K,dy-21*K)],CT,line=1.6,bev=2,clip=c); o.shape([(dx+q*15.5*K,dy-16*K),(dx+q*15*K,dy-27*K),(dx+q*7*K,dy-20*K)],'#f0a9a0',line=0,bev=0,clip=c)
    e(0,-8,21,17,CT); e(0,-2,10,8,'#f7f1e6',0,0,2)
    for q in(-1,0,1): o.stroke([(dx+q*5*K,dy-23*K),(dx+q*4*K,dy-16*K)],2,'#6b7482')
    for q in(-9,9): e(q,-9,3,4,'#2b4a2a',0,0,0); e(q-1,-10.4,1.1,1.3,'#ffffff',0,0,0)
    e(0,-3.5,2.4,1.8,'#e07a78',0,0,0); o.stroke(smooth([(dx-5*K,dy),(dx-1.5*K,dy+2*K),(dx,dy-1*K),(dx+1.5*K,dy+2*K),(dx+5*K,dy)],False),1.3,'#4a3a38')
    r=np.random.default_rng(3)
    for i in range(17): xx,yy=X((i+.5)/17),Y(.95)+r.uniform(-5,3); small(o,xx,yy+5,-1.57+r.normal(0,.3),12,6,'#4f9647',0,.8,clip=c); (flower(o,xx,yy-3,4.6,i,('#fffaf0','#f6a9a0','#ffd36e')[i%3],'#efb23c') if i%2 else None)
    drop(L,o,6,10,7,.45)
painting(1010,131,1196,337)
# ── cat tree ──
o=Layer(W,H)
def plat(x0,x1,y,d,t,col=HON,sk=16): # a carpeted board seen from slightly above
    top=[(x0+sk*.2,y),(x1-sk,y),(x1,y+d),(x0+sk,y+d)]; o.shape(hull(top,Q(*top)+[0,t]),mix(col,'#8a4f24',.35),bev=3,line=2.4); o.shape([(x0+sk,y+d),(x1,y+d),(x1,y+d+t),(x0+sk,y+d+t)],mix(col,'#8a4f24',.16),line=1.6,bev=3,tex=cloth(.8,int(x0))); o.shape(top,mix(col,'#fff0c8',.22),line=1.8,bev=4,tex=cloth(1.1,int(y))); rimlight(o,[(x0+sk+1,y+d+1.5),(x1-1,y+d+1.5)],1.5,.6)
plat(842,1032,568,25,14,HON,22); rope(o,886,345,585,30); rope(o,976,455,585,30); plat(932,1037,506,14,12); rope(o,976,420,512,30) if 0 else None
plat(838,933,460,13,12); rope(o,886,340,464,30); rope(o,965,285,382,30); 
# little house
o.shape([(914,372),(932,386),(932,458),(914,443)],mix(HON,'#7a4420',.45),bev=4); o.shape([(914,372),(994,369),(1015,385),(932,386)],mix(HON,'#fff0c8',.28),bev=3,tex=cloth(1,3)); o.shape(rnd(rect(932,385,1016,459),4),HON,bev=7,tex=cloth(1.1,7)); o.shape(ell(923,415,4.5,22),'#4a2414',line=1.6,bev=0); o.shape(ell(973,422,28,28),'#4a2414',line=2.6,bev=5,bk=-.7,ga=-.3); o.stroke(ell(973,422,31,31),2.4,'#ffdca6',True,al=.6); o.shape(ell(976,440,20,8),'#d98a72',line=0,bev=3,al=.9)
plat(826,992,319,14,12); rope(o,886,200,323,30); plat(922,1016,269,11,11)
# top bed with a raised rim
o.shape([(824,165),(848,176),(848,204),(842,204),(824,190)],mix(HON,'#7a4420',.3),bev=4); o.shape(rect(842,166,926,196),mix(HON,'#8a4f24',.35),line=2,bev=3); o.shape([(824,165),(916,164),(944,173),(944,176),(918,170),(848,176)],mix(HON,'#fff0c8',.3),line=1.8,bev=2); o.shape(smooth([(846,196),(850,184),(890,180),(932,184),(938,196)]),'#fbe8c8',line=1.8,bev=5); o.shape(rnd([(846,190),(944,190),(945,203),(842,204)],3),HON,bev=4,tex=cloth(1,5)); o.shape([(918,170),(944,173),(945,203),(938,196)],HON,line=1.8,bev=3)
for x,y0,y1,c in((843,205,238,'#e2604e'),(1006,291,316,'#6f9ac0')): o.stroke([(x,y0),(x,y1)],2.4,'#3a2216'); o.shape(ell(x,y1+7,9,9),c,bev=5,bk=.8); o.shape(ell(x-3,y1+4,2.4,2),'#ffffff',line=0,bev=0,al=.7)
L.shadow([(850,600),(1036,600),(1050,612),(870,614)],4,3,6,.6); drop(L,o,13,12,9,.38); ball(1010,496,18,'#f0689a')
# ── plants ──
def basketplant(x,y0,y,rx,h,seed,tr):
    o=Layer(W,H); r=np.random.default_rng(seed)
    for i in range(9): a=math.pi*(1.03+i*.117); leaf(o,x+math.cos(a)*rx*.4,y+2,a,rx*r.uniform(1.05,1.3),rx*.55,'#3a8436',.7*np.sign(math.cos(a)+1e-6),veins=5)
    basket(o,x,y,rx,rx*.24,0,h,'#b8692f',rows=6,cols=9,seed=seed,hang=True)
    for q in(-1,0,1): p=[(x,y0),(x+q*rx*.95,y+2)]; o.tube(p,4.4,'#a5652e',1.7); n=int((y-y0)/7); [o.stroke([(x+q*rx*.95*t-2,y0+(y+2-y0)*t+2),(x+q*rx*.95*t+2,y0+(y+2-y0)*t-2)],1.1,'#5f3514') for t in np.linspace(.04,.96,n)]
    for q,l in tr: trail(o,x+q*rx,y-2,l,8,rx*.52,seed+int(q*9),0)
    for i in range(7): a=math.pi*(1.0+i*.166); leaf(o,x+math.cos(a)*rx*.45,y+5,a,rx*r.uniform(.72,.98),rx*.52,'#5fac38',.9*np.sign(math.cos(a)+1e-6),veins=5)
    for i,q in enumerate((-.62,-.2,.2,.6)): leaf(o,x+q*rx,y+1,math.pi/2-q*.8,rx*.62,rx*.42,'#79bf42',0,veins=5)
    drop(L,o,14,14,9,.34)
basketplant(449,-6,116,55,64,5,((-1,132),(1.02,126),(-.7,60))); basketplant(1196,-6,84,37,50,9,((-1.02,112),(1.0,116),(.6,46))); basketplant(12,-30,84,40,60,12,((.9,128),(.4,70)))
def bigplant(x,y,rx,h,s,seed,back=True):
    o=Layer(W,H); r=np.random.default_rng(seed); basket(o,x,y,rx,rx*.25,rx*.72,h,'#b8692f',rows=7,cols=10,seed=seed)
    K=[(-1.95,1.0,'#2f7a35',-.2),(-1.12,1.08,'#35863a',.25),(-2.55,.92,'#3a8a38',-.45),(-.52,.98,'#3f9139',.5),(-1.55,.80,'#4a9c3b',.0),(-2.85,.62,'#4d9f3a',-.6),(-.22,.68,'#56aa3c',.65),(-2.15,.56,'#66b53e',-.35),(-.95,.56,'#6cba40',.4)]
    for a,l,c,b in K:
        q=(x+math.cos(a)*s*l*.34,y-4+math.sin(a)*s*l*.40); o.tube(smooth([(x+math.cos(a)*rx*.3,y+3),((x+q[0])/2+math.cos(a)*2,(y+q[1])/2),q],False),5,'#6aa83c',1.5); leaf(o,q[0],q[1],a,s*l*.72,s*l*.40,c,b,veins=8)
    o.shape(ell(x,y+rx*.1,rx*.8,rx*.13,0,20,0,180),'#3a2016',line=0,bev=0,al=.0); L.shadow(ell(x+8,y+h+2,rx*.9,rx*.2),0,0,6,.6); drop(L,o,14,12,9,.36)
bigplant(1173,486,56,86,175,3)
# ── rug: braided rings, every strand drawn ──
RX,RY=402,125; X0,Y0=898,744; L.shadow(ell(X0,Y0+5,RX+3,RY+3,0,90),4,6,6,.5); L.shape(ell(X0,Y0+5,RX,RY,0,120),'#b98544',line=2.6,bev=3); L.shape(ell(X0,Y0,RX,RY,0,120),'#e2b878',line=2.2,bev=0)
RC=['#fde6b0','#fbdc9e','#b9742a','#c98434','#f0923e','#fbdc9e','#fde6b0','#fbdc9e','#fde6b0','#cf6a2a','#e98338','#fde6b0','#fbdc9e','#fde6b0','#fbdc9e','#fde6b0']; n=len(RC)
for j,c in enumerate(RC):
    k0=1-j/n; k=1-(j+.5)/n; wd=1/n; m=max(9,int(2*math.pi*k*21)); r=np.random.default_rng(j); L.stroke(ell(X0,Y0,RX*k0-1,RY*k0-1,0,120),1.2,C(c)*np.array([.7,.58,.46]),True)
    for i in range(m):
        a=2*math.pi*(i+.5*(j%2))/m; da=2*math.pi/m; f=lambda aa,kk:(X0+math.cos(aa)*RX*kk,Y0+math.sin(aa)*RY*kk); q=[f(a-da*.75,k+wd*.40),f(a-da*.1,k+wd*.5),f(a+da*.65,k-wd*.1),f(a+da*.75,k-wd*.42),f(a+da*.1,k-wd*.5),f(a-da*.65,k+wd*.08)]
        L.shape(smooth(q,True,3),C(c)*r.uniform(.94,1.05),line=.8,bev=3.2,bk=.6,ga=.2,g=(.5,1),ink=C(c)*np.array([.76,.66,.56]))
# ── beds ──
def shrink(p,k,dy=0): p=np.array(p,float); c=p.mean(0); return (p-c)*k+c+[0,dy]
def bed(top,inner,h,col,pw,pts,face,seed,cush=None,seams=()):
    """padded bed: outer wall, fat rounded rim, sunken inside with a soft cushion, seams and piping"""
    o=Layer(W,H); T=smooth(top,True,7); I=smooth(inner,True,7); D=C(col)*(np.array([.86,.70,.60]) if C(col)[2]<215 and C(col)[0]>240 else np.array([.74,.68,.80])); o.shape(hull(T,T+[0,h]),D,bev=12,ga=.22,tex=cl(seed)); c0=o.clipmask(hull(T,T+[0,h])); paws(o,face,mix(pw,D,.25),clip=c0); o.shape(T,col,bev=12,bk=.8,ga=.06,tex=cl(seed+1),line=2)
    cT=o.clipmask(T)
    for a,b in seams: o.stroke(smooth([a,((a[0]+b[0])/2+3,(a[1]+b[1])/2-4),b],False),2,C(col)*.55,clip=cT); o.stroke(smooth([(a[0]+3,a[1]+1),((a[0]+b[0])/2+6,(a[1]+b[1])/2-3),(b[0]+3,b[1])],False),1.6,mix(col,(255,255,255),.45),clip=cT,al=.7)
    paws(o,pts,pw,clip=cT); o.shape(I,mix(col,(50,24,50),.42),line=2.4,bev=8,bk=-.8,ga=-.2); cI=o.clipmask(I); cu=cush or mix(col,(255,240,220),.35); J=shrink(I,.93,9); o.shape(J,cu,bev=14,bk=.75,tex=cl(seed+2),line=1.8,clip=cI); m=J.mean(0); w=np.ptp(J[:,0]); hh=np.ptp(J[:,1])
    cJ=o.clipmask(J)*cI
    for u,v,l in((-.20,-.10,.16),(.12,-.16,.18),(.22,.12,.14),(-.08,.16,.2)):   # soft creases where a pet has slept
        x,y=m+[u*w,v*hh]; k=smooth([(x-l*w/2,y+hh*.03),(x,y-hh*.045),(x+l*w/2,y+hh*.03)],False); o.stroke(k+[0,2.5],5,mix(cu,col,.75),clip=cJ,al=.35); o.stroke(k,1.5,mix(C(cu)*.7,col,.4),clip=cJ,al=.75)
    o.stroke(I,3,mix(col,(255,255,255),.5),True,al=.55); L.shadow(hull(T,T+[0,h]),6,8,8,.5); L.over(o)
bed([(376,650),(410,612),(452,587),(545,584),(640,587),(669,604),(655,636),(612,664),(500,670),(396,664)],[(412,646),(462,608),(545,603),(630,606),(628,620),(594,650),(500,655)],36,'#6f97cf','#fff3e4',((465,595,7),(505,592,7),(555,592,7),(600,594,7),(640,597,6),(432,612,6),(412,628,6),(645,617,6),(628,640,6),(436,660,7),(480,664,7),(530,664,7),(578,660,7),(394,650,6)),((392,682,9),(436,691,9),(486,695,9),(540,697,9),(586,692,9),(628,674,8)),20,'#a9c6ea',(((452,587),(466,607)),((640,587),(626,607)),((396,664),(416,646)),((612,664),(592,649))))
o=Layer(W,H); q=[(248,692),(490,708),(396,790),(142,786)]; P0=np.array(q,float); f=lambda s,t:(P0[0]*(1-s)+P0[1]*s)*(1-t)+(P0[3]*(1-s)+P0[2]*s)*t; base=smooth([(244,692),(300,686),(400,696),(494,706),(496,724),(400,806),(390,812),(270,806),(146,800),(138,784),(190,740)],True,6); o.shape(base,'#eac39e',bev=9,ga=.2)
for j in range(3):
    for i in range(3): a,b,c_,d=[f(*z) for z in((i/3,j/3),((i+1)/3,j/3),((i+1)/3,(j+1)/3),(i/3,(j+1)/3))]; m=(a+b+c_+d)/4; e=lambda u,v:(u+v)/2+(((u+v)/2)-m)*.16-[0,2]; o.shape(smooth([a,e(a,b),b,e(b,c_),c_,e(c_,d),d,e(d,a)],True,5),'#fff0dc',bev=14,bk=.7,ga=.12,line=1.8,tex=cl(j*3+i),ink='#a87350')
for j in(1,2):
    for i in(1,2): x,y=f(i/3,j/3); o.shape(ell(x,y,4,3),'#e9a08a',line=1.4,bev=2)
L.shadow(base,5,8,8,.5); L.over(o)
bed([(1282,596),(1330,582),(1410,579),(1496,582),(1545,602),(1590,632),(1580,652),(1460,664),(1335,664),(1306,634)],[(1326,604),(1410,600),(1484,603),(1548,637),(1450,647),(1358,646)],42,'#fbe6c8',PW,((1345,593,6),(1395,590,6),(1450,590,6),(1520,602,7),(1562,628,7),(1550,648,7),(1500,655,7),(1450,657,7),(1395,657,7),(1350,655,7)),((1325,668,9),(1362,684,9),(1420,686,9),(1480,684,9),(1540,680,8)),30,'#fff6e6',(((1496,582),(1482,602)),((1580,650),(1546,638)),((1335,664),(1358,646))))
# the blue throw slipping off the bed
o=Layer(W,H); q=smooth([(1151,634),(1185,617),(1225,612),(1255,604),(1282,588),(1306,592),(1330,614),(1352,628),(1382,646),(1378,655),(1345,648),(1318,640),(1304,648),(1298,668),(1262,676),(1230,687),(1212,676),(1196,658)]); o.shape(q,'#4c93dc',bev=10,tex=cl(4)); c=o.clipmask(q)
for a,m,b in(((1290,590),(1262,630),(1228,684)),((1262,602),(1226,632),(1208,670)),((1306,596),(1290,632),(1280,674))): o.stroke(smooth([a,m,b],False),8,'#2f6fb8',clip=c,al=.5); o.stroke(smooth([(a[0]+8,a[1]),(m[0]+9,m[1]),(b[0]+9,b[1])],False),5,'#9accf5',clip=c,al=.6)
paws(o,((1172,636,7),(1203,624,7),(1230,637,7),(1264,612,7),(1290,602,6),(1287,618,6),(1300,632,6),(1254,640,6),(1265,654,7),(1226,664,7),(1198,648,6),(1330,630,6)),'#e8f4ff',clip=c); drop(L,o,6,8,6,.42)
bed([(1378,690),(1420,676),(1530,673),(1632,676),(1690,702),(1730,740),(1690,772),(1560,776),(1450,774),(1400,735)],[(1420,702),(1530,697),(1612,700),(1672,740),(1600,755),(1480,754),(1444,732)],40,'#f0748a','#fff0ee',((1395,697,8),(1440,688,8),(1500,684,8),(1560,684,8),(1620,686,8),(1660,700,8),(1402,722,8),(1424,744,8),(1452,766,8),(1510,767,8),(1570,768,8),(1630,766,8)),((1410,772,9),(1460,796,10),(1520,800,10),(1590,800,10)),40,'#ffb0b8',(((1632,676),(1612,700)),((1450,774),(1480,754)),((1378,690),(1420,702))))
ball(1316,714,30,'#3f86c8','yarn')
bed(list(ell(1391,874,188,76,0,14)),list(ell(1391,868,140,47,0,14)),44,'#ff8f9e','#fff0ee',tuple((1391+math.cos(a)*165,876+math.sin(a)*61,9) for a in np.linspace(.2,6.1,15)),((1250,930,10),(1330,950,10)),50,'#ffc2c6')
bigplant(30,870,58,100,190,14); bigplant(1642,898,56,90,185,21)
# ── light ──
im=L.a[...,:3]; h,w=im.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); X,Y=xx/S,yy/S
sun=np.zeros((h,w),np.float32); [cv2.fillPoly(sun,[(np.array(p,np.float32)*S).astype(np.int32)],1.) for p in([(330,690),(480,640),(980,900),(760,960)],[(560,625),(680,605),(1230,860),(1090,900)])]; sun=cv2.GaussianBlur(sun,(0,0),10*S); im+=(np.array([255,232,170],np.float32)-im)*(sun*.13)[...,None]
im+=(np.array([255,248,214],np.float32)-im)*(np.exp(-((X-270)/210)**2-((Y-230)/300)**2)*.09)[...,None]
v=np.clip((Y-820)/900,0,.13)+np.clip((60-Y)/900,0,.06)+np.clip((X-1450)/2600,0,.08); im*=1-v[...,None]*np.array([.7,.95,.9],np.float32)
m=im.mean(2,keepdims=True); im[:]=((m+(im-m)*1.08)/255).clip(0,1)**.97*255
n='shop'+('_'+OPEN if OPEN else '_closed'); cv2.imwrite(n+'.png',L.image()[...,:3]); cv2.imwrite(n+'2x.png',im[...,::-1].clip(0,255).round().astype(np.uint8))
