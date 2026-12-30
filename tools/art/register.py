"""The cash register both shops share, built like an antique one: a wooden cash drawer, a pale stone ledge, a rounded body with columns of keys that follow its curve, a glass display, a crest, and a crank."""
from paint import *
import math
WOOD='#a8653a'; EN='#6b9a98'; BRASS='#dca548'; INKR=(46,26,16)
def register(o,cx,by,k=1.,tabs=True):
    p=lambda u,v:(cx+u*k,by-v*k); T=lambda *q:[p(*a) for a in q]; box=lambda a,b,c,d:T((a,d),(b,d),(b,c),(a,c)); sh=lambda q,c,**kw:o.shape(q,c,**{**dict(line=1.9*k**.5,ink=INKR,bev=3*k,bk=.6,ga=.12),**kw}); st=lambda q,w,c,**kw:o.stroke(q,w*k,c,**kw)
    # crank: axle, arm, turned grip (behind the body)
    sh(box(88,109,113,122),BRASS,bev=2.5*k,ga=.35,g=(0,1)); sh(rnd(box(103,113,82,125),4*k),BRASS,ga=.3,g=(1,0)); sh(smooth(T((101,85),(115,85),(118,72),(114,58),(102,58),(98,72)),True,6),'#8a4a2c',bev=4*k,bk=.8,ga=.3,g=(1,0)); st(T((104,79),(103,66)),2,'#e0a27c',al=.8)
    # drawer base
    sh(box(-117,117,6,52),WOOD,tex=grain(0,1.1,3)); sh(rnd(box(-102,102,13,45),3*k),C(WOOD)*.84,line=1.5*k**.5,bev=0,tex=grain(0,.8,4)); sh(rnd(box(-95,95,18,41),3*k),C(WOOD)*1.12,line=1.3*k**.5,tex=grain(0,1.,5))
    sh(rnd(box(-122,122,0,9),3*k),C(WOOD)*.92,tex=grain(0,1,6)); sh(rnd(box(-17,17,25,34),4*k),BRASS,line=1.6*k**.5,ga=.3); sh(ell(cx,by-29.5*k,3*k,3*k),'#5a3218',line=0,bev=0)
    # the top of the base, and the stone ledge on it
    sh(T((-108,72),(108,72),(122,57),(-122,57)),C(WOOD)*1.25,tex=grain(0,1,7)); sh(rnd(box(-123,123,50,58),3*k),C(WOOD)*1.05,tex=grain(0,1,8)); sh(T((-90,71),(90,71),(97,61),(-97,61)),'#f6ead0',line=1.5*k**.5,bev=2*k); st(T((-60,69),(-30,65),(-12,67)),1.2,'#d3bd98',al=.8); st(T((30,68),(52,64),(74,66)),1.2,'#d3bd98',al=.8)
    o.shadow(box(-90,90,66,72),0,2*k,4*k,.5,(44,24,18))
    # the rounded body between its two end caps
    R=84; V=lambda t:69+R*math.sin(t); body=box(-79,79,69,69+R); o.shape(body,EN,line=0,bev=0,ga=0); cm=o.clipmask(body); n=40
    for i in range(n):
        a,b=[math.pi/2*j/n for j in(i,i+1.25)]; m=(a+b)/2; L_=.62+.62*max(0,math.cos(m-.80))**1.7; o.shape(box(-79,79,V(a),V(min(b,math.pi/2))),C(EN)*L_,line=0,bev=0,ga=0,clip=cm)
    ks=[-57.5,-34.5,-11.5,11.5,34.5,57.5]
    for c in[-69]+[x+11.5 for x in ks]: st([p(c,V(t)) for t in np.linspace(0,math.pi/2,12)],4.4,INKR,clip=cm); [st([p(c,V(a)),p(c,V(a+.10))],2.7,C(BRASS)*(.62+.62*max(0,math.cos(a-.8))),clip=cm) for a in np.linspace(0,math.pi/2,18)]
    for i,x in enumerate(ks):
        for j in range(4):
            t=.17+j*.275; f=max(.42,math.cos(t*.86)); X,Y=p(x,V(t)); r=8.1*k; c=('#fbf1da','#fbf1da','#fbf1da','#fbf1da','#f0bf62','#d9705a')[i]
            o.shape(ell(X,Y+2.6*k,r*1.03,r*f*1.05),(40,46,44),line=0,bev=0,ga=0,al=.55); sh(ell(X,Y,r,r*f),BRASS,line=1.4*k**.5,bev=1.5*k,ga=.2); o.shape(ell(X,Y-.4*k,r*.70,r*.70*f),c,line=.9*k**.5,ink=(110,70,34),bev=1.2*k,ga=.1)
    o.stroke(body,1.9*k**.5,INKR,True)
    for sg in(-1,1):
        q=smooth(T((sg*76,68),(sg*92,68),(sg*97,84),(sg*97,120),(sg*92,146),(sg*83,156),(sg*76,156)),False,5).tolist(); sh(q,EN,ga=.24,g=(sg,.2),bev=5*k,bk=.7); st(smooth(T((sg*82,76),(sg*88,86),(sg*89,120),(sg*85,142)),False,6),1.8,C(BRASS)*1.05)
    # shoulder, display, glass
    sh(rnd(box(-86,86,151,160),3*k),BRASS,ga=.3); sh(T((-70,203),(70,203),(76,160),(-76,160)),EN,bev=4*k,ga=.2); sh(rnd(box(-64,64,165,197),4*k),BRASS,ga=.25,line=1.6*k**.5); g=rnd(box(-59,59,169,193),3*k); o.shape(g,'#3a3a34',line=1.5*k**.5,ink=INKR,bev=0,ga=-.25); gm=o.clipmask(g)
    if tabs:
        for i,x in enumerate((-36,0,36)):
            sh(rnd(box(x-13,x+13,169,190),2*k),'#fbf1da',line=1.2*k**.5,bev=1.5*k,clip=gm); X,Y=p(x,180); [o.shape(ell(X+3.9*k*math.cos(a),Y+3.9*k*math.sin(a),3*k,3*k,0,14),('#d9705a','#e9b04c','#7f8fb8')[i],line=.8,ink=(110,56,40),bev=0) for a in np.linspace(.3,6.58,6)[:5]]; o.shape(ell(X,Y,2.3*k,2.3*k,0,12),'#fbe08a',line=.7,ink=(130,84,30),bev=0)
    o.shape(T((-50,193),(-34,193),(-44,169),(-60,169)),'#ffffff',line=0,bev=0,ga=0,al=.16,clip=gm)
    # cornice and crest
    sh(rnd(box(-79,79,201,209),3*k),BRASS,ga=.3); cr=smooth(T((-50,209),(-46,217),(-34,218),(-26,229),(-12,231),(0,239),(12,231),(26,229),(34,218),(46,217),(50,209)),False,5).tolist(); sh(cr,BRASS,bev=4*k,bk=.8,ga=.25)
    X,Y=p(0,221); [sh(ell(X+5.4*k*math.cos(a),Y+5.4*k*math.sin(a),4*k,4*k,0,18),'#fbf1da',line=1.2*k**.5,bev=1.5*k) for a in np.linspace(-math.pi/2,1.5*math.pi,6)[:5]]; sh(ell(X,Y,3.4*k,3.4*k),'#e9984c',line=1.1*k**.5,bev=1.5*k)
    for sg in(-1,1): st(smooth(T((sg*14,217),(sg*24,221),(sg*31,214),(sg*24,212)),False,6),1.7,'#8f5c22')
if __name__=='__main__':
    L=Layer(420,370); L.shape([(0,0),(420,0),(420,370),(0,370)],'#c98f57',line=0,bev=0,ga=0); register(L,205,345,1.35); cv2.imwrite('reg.png',L.image()[...,:3])
