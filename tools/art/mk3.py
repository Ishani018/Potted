s=open('mk2.py').read(); cut="open('shop2.py','w').write(s)"
add='''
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
'''
open('mk2b.py','w').write(s.replace(cut,add+cut))
