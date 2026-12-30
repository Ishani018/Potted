"""Things that stand on the florist's counter, each its own object: the till, the ribbon rack, the pencil cup, the scissors. Same camera as counter.py."""
from house_out import *
import json
s=Space(eye=1.707,hor=103,f=1015,sun=(-.30,-.62,-.62)); p,P=s.p,s.P; T=.95; IK=(46,26,16); M={}
def save(L,n):
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); ys,xs=np.where(a>.02); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; cv2.imwrite(f'cp/{n}.png',q[y0:y1,x0:x1]); M[n]=[round(float(v)/S,1) for v in(x0-PX*S,y0,x1-x0,y1-y0)]
os.makedirs('cp',exist_ok=True); PX=0
def base(L,x0,x1,z0,z1,al=.42): L.shadow(P([(x0-.10,T,z0-.02),(x1,T,z0-.02),(x1,T,z1),(x0-.06,T,z1)]),0,3,7,al,(40,20,10))
# ── the till: cream enamel, brass trim, a drawer that opens ──
CR='#efe0be'; BR='#cf9b48'
def till(L,open_=0.):
    x0,x1=-.83,-.47; base(L,x0,x1,1.34,1.74); Q=lambda y,z,x:p(x,T+y,z); q=lambda a,b:[Q(*a,x0),Q(*a,x1),Q(*b,x1),Q(*b,x0)]; side=lambda pr,c:L.shape([Q(y,z,x1) for y,z in pr],c,line=2.0,ink=IK,bev=4,bk=.6,ga=.14)
    zb=1.74; side([(0,1.36),(.115,1.36),(.115,1.40),(.21,1.60),(.335,1.62),(.335,zb),(0,zb)],C(CR)*.74)
    L.shape(q((.115,1.36),(0,1.36)),'#9a5f33',line=2.0,ink=IK,bev=4,ga=.1,tex=grain(0,1,3)); L.shape([Q(.095,1.36,x0+.03),Q(.095,1.36,x1-.03),Q(.02,1.36,x1-.03),Q(.02,1.36,x0+.03)],'#b06f3c',line=1.5,ink=IK,bev=3,ga=.1,tex=grain(0,1,4))
    X,Y=Q(.058,1.355,(x0+x1)/2); L.shape(rnd(rect(X-22,Y-6,X+22,Y+7),5),BR,line=1.6,ink=(84,50,16),bev=3); L.shape(ell(X,Y,5,5),'#8a5c22',line=1.,bev=0)
    dk=q((.21,1.60),(.115,1.40)); L.shape(q((.115,1.40),(.115,1.36)),C(CR)*1.02,line=1.6,ink=IK,bev=1,ga=0); L.shape(dk,CR,line=2.0,ink=IK,bev=4,ga=.10)
    for j in range(4):
        for i in range(6):
            t=(j+.55)/4.3; y,z=.115+.095*t,1.40+.20*t; x=x0+.05+(x1-x0-.10)*(i+.5)/6; X,Y=Q(y,z,x); R=1015/z*.0245; c=('#fffaf0' if i<4 else '#7f9f74' if i==4 else '#c96a50'); L.shape(ell(X,Y+3.5,R*1.02,R*.80),(110,72,40),line=0,bev=0,ga=0); L.shape(ell(X,Y,R,R*.76),c,line=1.5,ink=IK,bev=2.5,bk=.7,ga=0); L.stroke(ell(X,Y-.5,R*.62,R*.45)[4:14],1.1,C(c)*.72)
    L.shape(q((.335,1.62),(.21,1.60)),CR,line=2.0,ink=IK,bev=4,ga=.1); sc=[Q(.312,1.618,x0+.06),Q(.312,1.618,x1-.06),Q(.232,1.604,x1-.06),Q(.232,1.604,x0+.06)]; L.shape(sc,'#3d4a3c',line=2.2,ink=(84,56,24),bev=2,ga=.2); L.stroke(sc,1.,BR,True)
    L.shape([(sc[0][0]+14,sc[0][1]+3),(sc[0][0]+52,sc[0][1]+3),(sc[3][0]+30,sc[3][1]-3),(sc[3][0]+4,sc[3][1]-3)],'#ffffff',line=0,bev=0,ga=0,al=.10)
    L.shape(q((.335,zb),(.335,1.62)),C(CR)*1.05,line=2.0,ink=IK,bev=3,ga=.05)
    X,Y=Q(.335,1.68,(x0+x1)/2); 
    for dx,dy,r_ in((-14,-6,9),(14,-6,9),(0,-18,10),(0,-2,8)): L.shape(ell(X+dx,Y+dy,r_,r_*.92),'#fffaf0',line=1.4,ink=(120,80,50),bev=2,ga=0)          # a little brass-and-enamel flower on top
    L.shape(ell(X,Y-9,6,5.6),BR,line=1.3,ink=(84,50,16),bev=2)
from register import register
L=Layer(W,H); L.shadow([(70,640),(372,640),(396,676),(60,676)],3,6,8,.5,(40,20,10)); register(L,205,672,1.35); save(L,'till')
# ── the ribbon rack: two rods, six reels in the ribbon colours of the game ──
RB=[('red','#c8413f'),('pink','#f09ab4'),('cream','#f4e6c8'),('pinkfloral','#f6c3cf'),('green','#5f9150'),('creamfloral','#f7ecd2')]
L=Layer(W,H); x0,x1,z0,z1=.455,.965,1.47,1.72; WD='#a9683a'; base(L,x0,x1,z0,z1); s.box(L,x0+.02,x1-.02,T,T+.34,z1-.02,z1,C(WD)*.72,1,90,1.6); s.box(L,x1-.025,x1,T,T+.36,z0,z1,WD,2,90,1.9); s.box(L,x0+.02,x1-.02,T,T+.025,z0,z1,WD,3,0,1.7)
def reel(L,cx,y,z,c,kind,w=.128,R=.070,tail=False):
    k=s.k(z); X,Y=p(cx,T+y,z); h=R*k; a=w*k/2; L.shadow(rect(X-a,Y+h*.6,X+a,Y+h*1.25),0,3,5,.35,(30,14,8),clip=L.alpha().clip(0,1))
    b=rect(X-a+7,Y-h*.80,X+a-7,Y+h*.80); L.shape(b,c,line=1.7,ink=C(c)*.42,bev=0,ga=0); m=L.clipmask(b)
    L.shape(rect(X-a,Y+h*.20,X+a,Y+h),C(c)*.76,line=0,bev=0,ga=0,clip=m,al=.75,soft=3); L.shape(rect(X-a,Y-h*.66,X+a,Y-h*.40),np.minimum(C(c)*1.14+14,255),line=0,bev=0,ga=0,clip=m,al=.75,soft=2)
    for u in np.linspace(-.62,.62,6): L.stroke([(X-a+8,Y+h*u),(X+a-8,Y+h*u+.8)],1.,C(c)*.70,al=.55)
    if 'floral' in kind:
        for i,(u,v) in enumerate(((-.5,-.5),(.1,-.35),(.55,-.55),(-.2,.05),(.42,.12),(-.55,.45),(.08,.52),(.6,.6))): x,y_=X+u*(a-10),Y+v*h*.8; [L.shape(ell(x+math.cos(t)*3,y_+math.sin(t)*3,2.3,2.3,0,8),'#cf5a72',line=0,bev=0,ga=0,clip=m) for t in np.arange(0,6.2,1.26)]; L.shape(ell(x,y_,1.7,1.7,0,8),'#f5d27a',line=0,bev=0,ga=0,clip=m); L.stroke([(x+4,y_+4),(x+8,y_+6)],2.2,'#7f9f62',clip=m)
    for sx in(-1,1): L.shape(rnd(rect(X+sx*(a-4)-6,Y-h,X+sx*(a-4)+6,Y+h),5),'#c98a50',line=1.7,ink=IK,bev=3,ga=.1,tex=grain(90,1,int(cx*90)))
    if tail:
        t=smooth([(X-a*.35,Y+h*.75),(X-a*.42,Y+h*1.35),(X-a*.25,Y+h*1.9),(X-a*.42,Y+h*2.35)],False,8); wd=a*.62; L.shape(list(t)+[(x+wd,y_+2) for x,y_ in t[::-1]],np.minimum(C(c)*1.03,255),line=1.6,ink=C(c)*.42,bev=2,ga=.1)
for row,(y,z) in enumerate(((.270,1.50),(.105,1.485))):
    k=s.k(z); X0,Y0=p(x0+.02,T+y,z); X1,_=p(x1-.02,T+y,z); L.shape(rect(X0,Y0-5,X1,Y0+5),'#7d4b29',line=1.5,ink=IK,bev=2)
    for i in range(3): n,c=RB[row*3+i]; reel(L,x0+.108+i*.147,y,z,c,n,tail=False)
s.box(L,x0,x0+.025,T,T+.36,z0,z1,WD,5,90,1.9); s.box(L,x0+.0,x1,T,T+.055,z0-.012,z0+.01,WD,6,0,1.8); save(L,'ribbons')
# ── pencil cup ──
L=Layer(W,H); cx,cz=-.335,1.60; base(L,cx-.05,cx+.05,cz-.05,cz+.05,.4); k=s.k(cz); X,Y=p(cx,T,cz); R=.05*k
for dx,ang,h_,c in((-13,-.16,86,'#d99a3e'),(-2,-.03,98,'#6d8f63'),(10,.10,82,'#c65f4a')):
    a=(X+dx,Y-40); u=np.array([math.sin(ang),-math.cos(ang)]); n=np.array([-u[1],u[0]]); b=np.array(a)+u*h_; L.shape([np.array(a)+n*4.5,b+n*4.5,b-n*4.5,np.array(a)-n*4.5],c,line=1.5,ink=IK,bev=2); L.shape([b+n*4.5,b+u*13,b-n*4.5],'#eccb97',line=1.4,ink=IK,bev=1); L.shape([b+u*8.5+n*1.6,b+u*13,b+u*8.5-n*1.6],'#4a3026',line=0,bev=0)
c0='#dfe4d6'; L.shape([(X-R*1.02,Y-66),(X+R*1.02,Y-66),(X+R*.86,Y)]+[(X+R*.86*math.cos(t),Y+8*math.sin(t)) for t in np.linspace(.15,math.pi-.15,14)]+[(X-R*.86,Y)],c0,line=1.9,ink=IK,bev=6,bk=.8,ga=.16,g=(1,-.2)); m=L.clipmask([(X-R,Y-66),(X+R,Y-66),(X+R*.86,Y),(X-R*.86,Y+7)])
for dx,dy in((-14,-40),(12,-30),(-4,-16)): [L.shape(ell(X+dx+math.cos(t)*4.6,Y+dy+math.sin(t)*4.6,3.6,3.6,0,10),'#6b8fb8',line=0,bev=0,ga=0,clip=m) for t in np.arange(0,6.2,1.26)]; L.shape(ell(X+dx,Y+dy,2.6,2.6),'#f0c765',line=0,bev=0,ga=0)
L.stroke(ell(X,Y-66,R*1.02,7)[0:23],2.0,IK); save(L,'cup')
# ── scissors lying on the counter ──
L=Layer(W,H); G=lambda u,v:p(.40+u*.5,T+.006,1.375+v*.5); a=lambda P_:[G(*q) for q in P_]
for sg in(1,-1):
    bl=a(smooth([(0,0),(-.10,.016*sg),(-.26,.030*sg),(-.27,.026*sg),(-.10,-.012*sg),(.02,-.012*sg)],True,4)); L.shadow(bl,-3,5,3,.35,(40,20,10)); L.shape(bl,'#c5ccca',line=1.7,ink=(48,46,46),bev=2,ga=.2)
for sg in(1,-1):
    o=[G(.02+.115+.075*math.cos(t),-sg*.058+.050*math.sin(t)) for t in np.linspace(0,2*math.pi,40,endpoint=False)]; L.shadow(o,-3,5,3,.3,(40,20,10)); L.stroke(np.vstack([o,o[:1]]),13,IK); L.stroke(np.vstack([o,o[:1]]),9.4,'#4d7a52'); L.stroke([(x-1,y-1.6) for x,y in o[20:36]],2.2,'#9cc08c'); L.stroke([G(0,0),G(.05,-sg*.03)],11,IK); L.stroke([G(0,0),G(.05,-sg*.03)],7.5,'#4d7a52')
X,Y=G(0,0); L.shape(ell(X,Y,5,3.6),'#e0b45a',line=1.3,ink=IK,bev=2); save(L,'scissors')
# ── the customer's speech bubble: a cream cloud with a little flower in it ──
L=Layer(W,H); X,Y=300,300; q=smooth([(X-64,Y),(X-52,Y-36),(X-14,Y-50),(X+30,Y-46),(X+62,Y-20),(X+62,Y+16),(X+34,Y+42),(X+4,Y+46),(X-6,Y+72),(X-26,Y+42),(X-52,Y+30)],True,8)
L.shadow(q,2,5,4,.35,(40,20,10)); L.shape(q,'#fff6e0',line=2.2,ink=(92,58,34),bev=4,bk=.5,ga=.05)
L.stroke(smooth([(X,Y+2),(X+2,Y+16),(X-1,Y+30)],False,6),3.2,'#5f8f4f'); L.shape(smooth([(X+1,Y+22),(X+10,Y+11),(X+22,Y+11),(X+14,Y+22)],True,5),'#7fae62',line=1.3,ink=(50,80,40),bev=1.5)
for t in np.arange(0,6.2,2*math.pi/5): L.shape(ell(X+math.cos(t-1.57)*12,Y-12+math.sin(t-1.57)*12,9.5,9.5),'#f0879a',line=1.4,ink=(130,50,64),bev=2.5)
L.shape(ell(X,Y-12,7,7),'#f7cd62',line=1.3,ink=(130,84,30),bev=2); save(L,'bubble')
json.dump(M,open('cp/meta.json','w')); print(M)
b=cv2.cvtColor(cv2.resize(cv2.imread('rooms/counter.png'),(W*S,H*S)),cv2.COLOR_BGR2RGB).astype(np.float32) if 0 else cv2.resize(cv2.imread('rooms/counter.png'),(W*S,H*S)).astype(np.float32)
for n,(x,y,w,h) in [(a,b) for a,b in M.items() if a!='bubble']: o=cv2.imread(f'cp/{n}.png',-1).astype(np.float32); X,Y=round(x*S),round(y*S); a_=o[max(0,-Y):,max(0,-X):]; X,Y=max(0,X),max(0,Y); hh,ww=min(a_.shape[0],b.shape[0]-Y),min(a_.shape[1],b.shape[1]-X); a_=a_[:hh,:ww]; t=a_[...,3:]/255; b[Y:Y+hh,X:X+ww]=b[Y:Y+hh,X:X+ww]*(1-t)+a_[...,:3]*t
cv2.imwrite('cp_test.png',b)
