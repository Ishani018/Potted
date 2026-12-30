import re
s=open('shop.py').read()
def r(a,b,n=1):
    global s
    assert a in s,a[:70]; s=s.replace(a,b) if n==0 else s.replace(a,b,n)
s='"""The pet shop, traced from its artist\'s own picture object by object: same places, shapes and colours, drawn with the kit of the other rooms.\nshop2.py [food|foster] draws that door standing open."""\n'+s
r("L=Layer(W,H);","L=Layer(W,H); import space; space.W,space.H=W,H;")
r("GR='#3a7d42'; GD='#265c33'; GL='#5b9f50'; WALL='#fbe3ae'; WD='#a35a2c'; HON='#dda565'; CUS='#f6c985'","GR='#2f6a38'; GD='#234f2d'; GL='#4b8443'; WALL='#f4dca2'; WD='#84492a'; HON='#c9975f'; CUS='#f3cf90'")
r("mix(('#cf7f42','#c4743a','#d98b4c')[int(r.integers(3))],'#b9672f',r.uniform(0,.5))","mix(('#ad6a3f','#a26138','#b57246')[int(r.integers(3))],'#985830',r.uniform(0,.5))"); r("'#8f4a22',line=0,bev=0); cf","'#6e3c22',line=0,bev=0); cf")
r("'#eccb8c',line=0,bev=0,ga=0,al=.55","'#e2c081',line=0,bev=0,ga=0,al=.55")
# doors: dark brown planks, the real rooms behind them
i=s.index("        L.shape(d,'#fbe2b0'"); j=s.index("    else:\n        wood(L,d,'#8d4a22'")
s=s[:i]+"""        im=cv2.imread('rooms/pantry_glimpse.png' if kind=='food' else 'rooms/foster.png')[...,2::-1].astype(np.float32); hh=im.shape[0]; y_0,y_1=(.09,.98) if kind=='food' else (.18,.965); cx_=.785 if kind=='food' else .545
        q=np.array(d); X0,Y0,X1,Y1=[int(round(v*S)) for v in(q[:,0].min(),q[:,1].min(),q[:,0].max(),q[:,1].max())]; ww=(y_1-y_0)*hh*(X1-X0)/(Y1-Y0); c0=im.shape[1]*cx_; im=cv2.resize(im[int(y_0*hh):int(y_1*hh),int(c0-ww/2):int(c0+ww/2)],(X1-X0,Y1-Y0),interpolation=cv2.INTER_AREA)
        M_=(L.clipmask(d)*ci); X2=min(X1,W*S); m=M_[Y0:Y1,X0:X2,None]; L.a[Y0:Y1,X0:X2,:3]=L.a[Y0:Y1,X0:X2,:3]*(1-m)+im[:,:X2-X0]*m; L.stroke(d,2.4,(24,16,12),True,ci)
"""+s[j:]
r("wood(L,d,'#8d4a22'","wood(L,d,'#74411f'"); r("'#b0652f',5,1,k+int(v*9)","'#8f5330',5,1,k+int(v*9)"); r("'#d08a4e',clip=cd,al=.6","'#a9683c',clip=cd,al=.6"); r("arch(1465,1706","arch(1465,1694")
# the garden outside: soft, sunny, far away
i=s.index("def outside("); j=s.index("q=[(228,-20)")
s=s[:i]+"""def outside(cl,x0,x1,sd):
    o=Layer(W,H); o.shape(rect(x0-9,-30,x1+9,520),'#bfe3e2',line=0,bev=0,ga=-.12); r=np.random.default_rng(sd); w=x1-x0
    for x,y,a in((.25,60,30),(.7,40,26),(.55,110,28),(.95,150,30)): o.shape(ell(x0+x*w,y,a,a*.6),'#f7f3df',line=0,bev=0,ga=0)
    for x,y,a,c in((.85,30,34,'#cfdc86'),(1.,100,36,'#bdd070'),(.1,190,34,'#dfe6a0'),(.6,220,40,'#c8da82'),(1.,250,40,'#a9c565'),(.2,300,44,'#a9c868'),(.75,330,44,'#93b957'),(.35,390,46,'#86ae52'),(.95,410,46,'#7ba54c'),(.05,450,46,'#7ba54c'),(.6,470,46,'#6f9a48')): blob(o,x0+x*w,y,a,a*.92,c,sd+int(y),16)
    o.a=cv2.GaussianBlur(o.a,(0,0),3.2*S); o.a*=cl[...,None]; L.over(o)
"""+s[j:]
r("'#fbeed3',line=4.2,bev=4,ink='#6b3c20'","'#ecd3b4',line=6,bev=3,ink='#352823'"); r("L.put(C('#5b3a22'),m,0,0)","L.put(C('#2b1f1b'),m,0,0)")
r("OL='#5f8443'","OL='#56683a'")
r("ball(480,430,21,'#9ad13c')","ball(480,430,21,'#8fb845')")
for a,b in(("302,'#d8362f'","302,'#b8372c'"),("290,'#4a72b8'","290,'#4b4c55'"),("276,'#e9a53a'","276,'#4b4c55'")): r(a,b)
r("'#8b4ac0'","'#7d4fa6'",0); r("BE='#ee9a3a'","BE='#e0964a'"); r("'#b0652f',0,1.2,70","'#a5653a',0,1.2,70")
r("o.stroke(smooth([(752,168),(767,175),(782,168)],False),4.5,'#d8362f'); ","")
# the paw print in its frame
i=s.index("# ── the framed painting"); j=s.index("# ── cat tree ──")
s=s[:i]+"""# ── the framed paw print ──
o=Layer(W,H); wood(o,rnd(rect(1010,131,1196,337),3),'#8f5330',90,1,80,bev=6,g=(1,0),ga=.12); o.shape(rect(1023,145,1183,323),'#f6d9b6',line=2.2,bev=0,ga=.05,tex=cloth(.5,3)); rimlight(o,[(1014,331),(1014,135),(1190,135)],1.8,.45); PB='#6b3f26'
for x,y,a,b,t in((1059,227,12.5,18,-.32),(1084,199,13,20,-.12),(1118,198,13,20,.12),(1143,225,12.5,18,.32)): o.shape(ell(x,y,a,b,t),PB,line=1.4,bev=2,ga=.05)
o.shape(smooth([(1101,224),(1118,231),(1130,248),(1139,264),(1136,281),(1122,286),(1101,281),(1080,286),(1066,281),(1063,264),(1072,248),(1084,231)],True,7),PB,line=1.4,bev=3,ga=.05)
for x,y in((1043,168),(1043,299),(1160,299),(1160,168)): paw(o,x,y,11,'#df9152')
drop(L,o,6,10,7,.42)
"""+s[j:]
r("o.shape(ell(976,440,20,8),'#d98a72',line=0,bev=3,al=.9)","pass"); r("316,'#6f9ac0'","316,'#d8b88c'"); r("238,'#e2604e'","238,'#d8b88c'"); r("ball(1010,496,18,'#f0689a')","ball(1010,496,18,'#e0809b')")
# plants: every leaf where the artist put it
i=s.index("# ── plants ──"); j=s.index("# ── rug:")
s=s[:i]+"""# ── plants: every leaf from its stalk to its tip, as in the picture ──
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
"""+s[j:]
r("RC=['#fde6b0','#fbdc9e','#b9742a','#c98434','#f0923e','#fbdc9e','#fde6b0','#fbdc9e','#fde6b0','#cf6a2a','#e98338','#fde6b0','#fbdc9e','#fde6b0','#fbdc9e','#fde6b0']","RC=['#f4dfb1','#eed4a0','#f4dfb1','#a8743a','#97652f','#d68c4c','#c97d40','#f4dfb1','#eed4a0','#f4dfb1','#b0623a','#c67945','#f4dfb1','#eed4a0','#f4dfb1','#eed4a0']"); r("ell(X0,Y0,RX,RY,0,120),'#e2b878'","ell(X0,Y0,RX,RY,0,120),'#d9b783'")
r("36,'#6f97cf'","36,'#71839f'"); r("20,'#a9c6ea'","20,'#8494ab'"); r("42,'#fbe6c8'","42,'#f2dab6'"); r("30,'#fff6e6'","30,'#f0d4ae'"); r("40,'#f0748a'","40,'#e58690'"); r("40,'#ffb0b8'","40,'#dc7884'"); r("44,'#ff8f9e'","44,'#ea9098'"); r("50,'#ffc2c6'","50,'#e88792'"); r("'#4c93dc'","'#5c93c4'"); r("'#2f6fb8'","'#3f709c'"); r("'#9accf5'","'#8fbbdc'")
r("'#eac39e',bev=9,ga=.2","'#d9b893',bev=9,ga=.2"); r("'#fff0dc',bev=14,bk=.7,ga=.12,line=1.8","'#f6e2c8',bev=14,bk=.6,ga=.08,line=1.2"); 
k=s.index("for j in(1,2):\n    for i in(1,2): x,y=f(i/3,j/3)"); k2=s.index("L.shadow(base,5,8,8,.5)",k); s=s[:k]+s[k2:]
i=s.index("bigplant(30,870"); j=s.index("# ── light ──")
s=s[:i]+"""paws(L,tuple((1391+x,868+y,9) for x,y in((-60,8),(-10,-10),(40,6),(-32,34),(20,32),(78,24),(-86,28))),'#f9dcd6',al=.8)
plant([(18,778,-32,690,66,1),(42,766,128,683,62,2),(62,772,162,808,50,1),(-8,806,-50,840,34,0),(66,806,120,850,38,0),(42,850,102,886,40,0),(28,810,70,853,42,2),(18,836,18,903,46,1)],pot=(18,878,57,44,92,14),root=(20,884))
plant([(1652,820,1579,744,68,1),(1664,802,1706,726,58,1),(1634,826,1535,881,52,1),(1626,864,1574,910,36,0),(1680,846,1720,870,36,0),(1662,846,1694,884,40,2),(1645,864,1645,924,46,1)],pot=(1655,906,58,44,92,21),root=(1656,912))
# ── light: the same last pass as the other rooms ──
space.finish(L,(230,120),warm=.15,bloom=.15,vig=.24); im=L.a[...,:3].copy()
n='shop2'+('_'+OPEN if OPEN else ''); im=cv2.resize(im,(2508,1403),interpolation=cv2.INTER_AREA) if S==2 else im; cv2.imwrite('rooms/'+n+'.png',im[...,::-1].clip(0,255).round().astype(np.uint8))
"""

r("WALL='#f4dca2'","WALL='#f2d596'"); r("warm=.15,bloom=.15,vig=.24","warm=.12,bloom=.07,vig=.24")
# teddy: plain and simple, legs down
i=s.index("for p in((753,136,8,8)"); j=s.index("drop(L,o,6,9,5,.36)",i)
s=s[:i]+"""o.shape(ell(757,221,10,14,.15),BE,bev=5); o.shape(ell(778,221,10,14,-.15),BE,bev=5); o.shape(ell(752,194,7,16,.35),BE,bev=4); o.shape(ell(783,194,7,16,-.35),BE,bev=4); o.shape(ell(767.5,192,15.5,24),BE,bev=8)
for x in(750,785): o.shape(ell(x,136,6.5,6.5),BE,bev=3)
o.shape(ell(767.5,151,22.5,21),BE,bev=8); o.shape(ell(767.5,158,8.5,6.5),'#f0b878',line=0,bev=2)
for x in(757,778): o.shape(ell(x,150,2.3,2.8),'#2a1610',line=0,bev=0)
o.shape(ell(767.5,155.5,3.2,2.3),'#2a1610',line=0,bev=0); o.stroke(smooth([(763,160),(765.5,162),(767.5,160),(769.5,162),(772,160)],False),1.3,'#4a2a18'); """+s[j:]
r("o.shape(smooth([(846,196),(850,184),(890,180),(932,184),(938,196)]),'#fbe8c8',line=1.8,bev=5); ","")
# beds: one calm colour, soft paw prints
r("D=C(col)*(np.array([.86,.70,.60]) if C(col)[2]<215 and C(col)[0]>240 else np.array([.74,.68,.80]))","D=C(col)*np.array([.88,.83,.83])"); r("paws(o,face,mix(pw,D,.25),clip=c0)","paws(o,face,mix(pw,D,.35),clip=c0)"); r("paws(o,pts,pw,clip=cT)","paws(o,pts,mix(pw,col,.22),clip=cT)"); r("mix(col,(255,255,255),.45),clip=cT,al=.7","mix(col,(255,255,255),.25),clip=cT,al=.6"); r("o.stroke(I,3,mix(col,(255,255,255),.5),True,al=.55)","o.stroke(I,2.4,mix(col,(255,255,255),.28),True,al=.5)"); r("mix(col,(50,24,50),.42)","mix(col,(60,34,34),.36)")
# the quilted mat: plump, no hard seams
i=s.index("o=Layer(W,H); q=[(248,692),(490,708)"); j=s.index("L.shadow(base,5,8,8,.5)",i)
s=s[:i]+"""o=Layer(W,H); base=smooth([(250,692),(292,690),(332,698),(372,696),(412,700),(452,698),(488,704),(496,716),(494,730),(470,748),(446,770),(424,794),(404,818),(386,821),(340,816),(296,815),(252,806),(208,808),(160,805),(137,798),(139,785),(162,767),(186,748),(208,724),(228,702)],True,6); o.shape(base,'#dcbd98',bev=9,ga=.18,line=2.2); topm=smooth([(250,692),(292,690),(332,698),(372,696),(412,700),(452,698),(488,704),(490,714),(468,732),(444,754),(422,777),(400,800),(384,803),(340,798),(296,797),(252,789),(208,790),(162,788),(141,786),(162,767),(186,748),(208,724),(228,702)],True,6); o.shape(topm,'#f3dec2',line=0,bev=10,bk=.5,ga=.08,tex=cl(3)); cm=o.clipmask(topm)
for a,m,b in(((322,694),(288,740),(244,792)),((404,698),(372,744),(330,800)),((206,726),(330,738),(466,738)),((172,760),(300,768),(434,768))): o.stroke(smooth([a,m,b],False),7,'#cfab86',clip=cm,al=.45); o.stroke(smooth([a,m,b],False),1.6,'#b58d68',clip=cm,al=.9); o.stroke(smooth([(a[0]+6,a[1]+4),(m[0]+6,m[1]+5),(b[0]+6,b[1]+4)],False),4,'#fff3df',clip=cm,al=.6)
"""+s[j:]
# rug: cream rings lie smooth, the gold ring keeps its fat braid
r("line=.8,bev=3.2,bk=.6,ga=.2,g=(.5,1),ink=C(c)*np.array([.76,.66,.56]))","line=.8 if j in(3,4) else .5,bev=3.2 if j in(3,4) else 2.4,bk=.6 if j in(3,4) else .34,ga=.2 if j in(3,4) else .08,g=(.5,1),ink=C(c)*(np.array([.62,.55,.5]) if j in(3,4) else np.array([.86,.80,.74])))")
# glazing bars and arches
r("for a,b,wd in(((117,46),(117,430),9),((8,466),(120,430),10),((10,-20),(120,54),9)): L.tube([a,b],wd,GL,2.2)","for a,b,wd in(((117,50),(117,428),5),((8,465),(119,429),6),((10,-20),(119,52),5)): L.tube([a,b],wd,GR,2)")
r("yf(d0+m)-4,yf(x1-t-m)-4","yf(d0+m)-4,yf(x1-t-m)-4"); r("top+t*.4,y0-4,y1-4)][:34],2,.5)","top+t*.4,y0-4,y1-4)][:34],1.6,.2)")
i=s.index("        for v in(.56,.86): y=top"); j=s.index("        kx,ky=x1-t",i)
s=s[:i]+"""        for v,hh in((.56,.30),(.885,.60)):
            y=top+(y0-top)*v; q=[(a-1,y),(b+1,y+w*.05),(b+1,y+w*(hh+.05)),(a-1,y+w*hh)]; wood(L,q,'#7d4526',4,1,k+int(v*9),line=2,bev=2.5,ga=.05,clip=cd); rimlight(L,[(a+1,y+2.5),(b-1,y+w*.05+2.5)],1.3,.25,clip=cd)
"""+s[j:]
r("PD.Draw(t).text((130,52),'OPEN',255,font=f,anchor='mm')","PD.Draw(t).text((130,52),'OPEN',255,font=f,anchor='mm',stroke_width=3)"); r("PottedSerif.ttf',60)","PottedSerif.ttf',68)")
open('shop2.py','w').write(s)
