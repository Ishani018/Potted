"""What lies outside the house on every side: a gold and rose sky, the castle far off, soft blue-green trees. Shared by all rooms."""
from space import *
TL=('#2f5a5c','#4f8a80','#b6c67c')
def crown(L,x,y,rx,ry,c,r):
    '''one round mass of a tree: a scalloped edge, a shaded belly, a sunlit cap and a few leaf-group arcs. No single leaves: it is far away.'''
    def sc(X,Y,a,b,n,ph,am=.10): t=np.linspace(0,2*math.pi,n*7,endpoint=False); q=1-am+am*np.abs(np.sin(n*t/2+ph))**.7; return np.stack([X+np.cos(t)*a*q,Y+np.sin(t)*b*q],1)
    n=int(10+rx/9); o=sc(x,y,rx,ry,n,r.uniform(0,3)); L.shape(o,mix(c[0],c[1],.35),line=0,bev=0,ga=0); m=L.clipmask(o)
    L.shape(sc(x+rx*.13,y-ry*.16,rx*.90,ry*.86,n-1,r.uniform(0,3)),c[1],line=0,bev=0,ga=0,clip=m); L.shape(sc(x+rx*.27,y-ry*.34,rx*.62,ry*.54,n-4,r.uniform(0,3)),mix(c[1],c[2],.55),line=0,bev=0,ga=0,clip=m); L.shape(sc(x+rx*.36,y-ry*.47,rx*.36,ry*.29,n-6,r.uniform(0,3)),c[2],line=0,bev=0,ga=0,clip=m,al=.60)
    for _ in range(5): a,u=r.uniform(0,6.28),r.uniform(.2,.75); X,Y,w=x+math.cos(a)*rx*u,y+math.sin(a)*ry*u,rx*r.uniform(.10,.17); L.stroke(smooth([(X-w,Y),(X-w*.4,Y+w*.45),(X+w*.3,Y+w*.35),(X+w,Y-w*.15)],False,4),max(1.4,rx*.022),mix(c[0],c[1],.3),clip=m,al=.25)
def outside(L,hor=205,castle=(560,1.),seed=1,trees=1.,top='#8fb6c4',mood=0.):
    r=np.random.default_rng(seed); Y=np.linspace(0,H,H*S)[:,None,None]; t=(Y/(hor+10)).clip(0,1); a,b,c=C(top),mix('#f3cdb0','#ee9f86',mood),mix('#ffe49c','#ffc766',mood); sky=np.where(t<.5,a+(b-a)*(t*2),b+(c-b)*(t*2-1)); L.put(sky.repeat(W*S,1).astype(np.float32),np.ones((H*S,W*S),np.float32),0,0)
    for _ in range(16):
        x,y,w=r.uniform(0,W),r.uniform(10,hor*.8),r.uniform(60,190); cc=mix(mix('#f7b9a0','#d97f8c',mood),mix('#fff0c4','#ffd98c',mood),r.uniform(0,1))
        for _ in range(4): L.shape(ell(x+r.normal(0,w*.35),y+r.normal(0,3),w*r.uniform(.3,.6),r.uniform(3,7),0,20),cc,line=0,bev=0,ga=0,al=.38,soft=2.5)
    HZ=mix('#f6cf9c','#f2a878',mood); xs=np.linspace(-20,W+20,26); L.shape(list(smooth([(x,hor-26+r.normal(0,9)) for x in xs],False,5))+[(W+20,H),(-20,H)],mix('#7d93a2',HZ,.42),line=0,bev=0,ga=.15,soft=1)
    cx,k=castle; cc=mix(mix('#6f869c','#5c5f8e',mood),HZ,.34-.14*mood); hl=mix(cc,'#ffc98a',.35)            # the castle on its hill: towers of different widths behind a wall
    L.shape(smooth([(cx-250*k,hor+30),(cx-150*k,hor-8*k),(cx-60*k,hor-34*k),(cx+60*k,hor-36*k),(cx+160*k,hor-6*k),(cx+270*k,hor+30)],False,8).tolist(),cc*.92,line=0,bev=0,ga=.12,soft=.6); gy=hor-30*k
    def tower(dx,w,h,cone,c): 
        X=cx+dx*k; w*=k; h*=k; L.shape(rect(X-w/2,gy-h,X+w/2,gy+20*k),c,line=0,bev=0,ga=.05); L.shape(rect(X+w*.20,gy-h,X+w/2,gy+10*k),hl,line=0,bev=0,ga=0,al=.55); L.shape(rect(X-w*.62,gy-h-5*k,X+w*.62,gy-h+3*k),c*.94,line=0,bev=0,ga=0); L.shape([(X-w*.66,gy-h-4*k),(X,gy-h-cone*k),(X+w*.66,gy-h-4*k)],c*.86,line=0,bev=0,ga=0); L.stroke([(X,gy-h-cone*k),(X,gy-h-(cone+9)*k)],1.1,c*.8)
        for j in range(int(h/(22*k))): 
            if r.random()<.6: L.shape(rnd(rect(X-1.6*k,gy-h+(10+j*22)*k,X+1.6*k,gy-h+(17+j*22)*k),1),'#ffd98a',line=0,bev=0,ga=0,al=.85)
    for a in((-34,17,66,40),(30,15,74,44),(2,24,92,60)): tower(*a,mix(cc,HZ,.12))
    L.shape(rect(cx-74*k,gy-34*k,cx+78*k,gy+26*k),cc,line=0,bev=0,ga=.08); L.shape([(cx-52*k,gy-34*k),(cx-40*k,gy-56*k),(cx+18*k,gy-56*k),(cx+30*k,gy-34*k)],cc*.86,line=0,bev=0,ga=.05)
    for i in range(12): L.shape(rect(cx+(-74+i*13)*k,gy-39*k,cx+(-67+i*13)*k,gy-33*k),cc,line=0,bev=0,ga=0)
    for a in((-78,20,44,30),(-56,13,58,34),(56,14,52,32),(82,22,40,30)): tower(*a,cc*.97)
    def fir(x,y,h,w,cols,sd):                                                                       # a fir: layered skirts, lit on the right
        q=np.random.default_rng(sd); n=6
        for i in range(n)[::-1]:
            t=i/(n-1); yy=y-h*(1-t)*.92; ww=w*(.16+.84*t)*.5; e=[(x,yy-h*.16)]+[(x+ww*u+q.normal(0,1),yy+h*.10*(1-.25*abs(u))+(3 if j%2 else -2)) for j,u in enumerate(np.linspace(1,-1,9))]; L.shape(e,cols[0]*(1.0+.10*(1-t)),line=0,bev=0,ga=.10); L.shape([(x,yy-h*.15),(x+ww*.86,yy+h*.06),(x+ww*.45,yy+h*.05),(x+ww*.12,yy+h*.03)],mix(cols[1],cols[2],.35),line=0,bev=0,ga=0,al=.8)
    for lay,(n,y,rx,ry,h) in enumerate(((11,8,66,40,.46),(9,66,96,64,.24),(7,150,128,96,.08))):
        L.shape(list(smooth([(x,hor+y+20+r.normal(0,8)) for x in np.linspace(-20,W+20,18)],False,5))+[(W+20,H),(-20,H)],haze_(TL[0],HZ,h),line=0,bev=0,ga=.1)
        for i in range(n):
            x=(i+.5+r.uniform(-.28,.28))*W/n; c=[haze_(mix(t,('#6f8f4e','#3f7a6e','#8a8f52')[int(r.integers(3))],.22)*(1-.16*mood),HZ,h*(1-.35*mood)) for t in TL]
            if (i+lay)%4==1: fir(x,hor+y+ry*1.4,ry*r.uniform(2.6,3.3),rx*r.uniform(.8,1.0),c,seed*70+lay*9+i); continue
            X,Y0,w,q=x,hor+y+r.uniform(-8,12),rx*r.uniform(.85,1.2),ry*r.uniform(.9,1.25)
            for u,v,k_ in((-.5,.25,.62),(.5,.22,.60),(0,.45,.8),(-.22,-.28,.62),(.26,-.36,.60)):                 # a crown is a few round masses, each with its own light side
                    cx_,cy_=X+u*w,Y0+v*q; crown(L,cx_,cy_,w*k_*.66,q*k_*.72,[c[0],c[1]*(.96+.05*u),mix(c[2],'#ffe09a',.25)],r)
    a=L.a.copy(); L.a=cv2.GaussianBlur(a,(0,0),1.15*S)                                                # out of focus: it stays behind the plants
haze_=lambda c,h,t:mix(c,h,t)
TB='#8a4f2a'; DKW=(48,26,16)
def beam(L,q,col=TB,ang=0,sd=0,line=1.7,bev=3,bk=.5): wood(L,q,col,ang,1.1,sd,line,bev,bk,(0,1),.12,4)
def window(L,M,c,w,y0,sp,k,sd=0,col=TB,lights=3,hs=(),wall=None):
    """an arched window in any wall. M maps wall metres (u,v) to the picture; wall=(u0,u1,vtop) also fills the timber round the arch"""
    A=lambda r,a0,a1,n=30:[(c+r*math.cos(math.radians(a)),sp+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]; m=lambda q:[M(*a) for a in q]; g=k
    if wall:
        u0,u1,vt=wall
        for a0,a1,u in((90,180,u0),(90,0,u1)): beam(L,m([(c,vt),(c,sp+w)]+A(w,a0,a1)+[(u,sp),(u,vt)]),C(col)*.96,0,sd+int(a1),1.5,2)
        for a,b in((u0,c-w),(c+w,u1)): beam(L,m([(a,sp),(b,sp),(b,y0),(a,y0)]),C(col)*.96,90,sd+3,1.5,2)
    glass=L.clipmask(m(A(w-.02,180,0,40)+[(c+w-.02,y0+.005),(c-w+.02,y0+.005)]))                 # bars live in the opening only: they can never poke through the frame
    def bar(q,t,cc=col): q=np.array(q,float); L.stroke(q,t*g+2.4,DKW,clip=glass); L.stroke(q,t*g,C(cc)*.80,clip=glass); L.stroke(q+[t*g*.18,-t*g*.12],t*g*.55,C(cc)*1.12,clip=glass)
    for a in(36,72,108,144): bar(m([(c+w*.34*math.cos(math.radians(a)),sp+w*.34*math.sin(math.radians(a))),(c+w*math.cos(math.radians(a)),sp+w*math.sin(math.radians(a)))]),.024)
    bar(m(A(w*.34,0,180,16)),.024)
    for i in range(1,lights): u=c-w+2*w*i/lights; bar(m([(u,sp),(u,y0)]),.026)
    for h in hs: bar(m([(c-w,h),(c+w,h)]),.022)
    bar(m([(c-w,sp),(c+w,sp)]),.050); q=m(A(w,0,180,40)); L.shape(q+m(A(w-.055,180,0,40)),col,line=1.6,ink=DKW,bev=2.5,bk=.6,ga=0,tex=cloth(1.,sd))
    for sg in(-1,1): beam(L,m([(c+sg*w,sp),(c+sg*(w-.055),sp),(c+sg*(w-.055),y0),(c+sg*w,y0)]),col,90,sd+9+sg,1.5,2)
def lantern(L,x,y,k,lit=True,sg=None):
    """the wrought-iron lantern that hangs on the house walls"""
    I=(44,34,30); T=lambda q:[(x+a*k,y+b*k) for a,b in q]
    if lit: L.glow(ell(x,y,60*k,66*k),26*k,.42,(255,206,120))
    sg=sg or (1 if x>1366*.5 else -1); pl=T([(sg*36,-74),(sg*27,-74),(sg*27,-30),(sg*36,-30)]); L.shadow(pl,2,2,3,.35,(44,24,18)); L.shape(rnd(pl,3*k),'#4a3b34',line=1.6,ink=I,bev=2); [L.shape(ell(*T([(sg*31.5,b)])[0],1.7*k,1.7*k),'#8a7a6c',line=0,bev=0,ga=0) for b in(-69,-35)]     # plate on the wall, arm out of it, ring, lantern
    arm=smooth(T([(sg*29,-42),(sg*20,-60),(sg*7,-64),(0,-56)]),False,7); L.stroke(arm,5.6*k,I); L.stroke(arm,3*k,'#5d4c43'); L.stroke(T([(sg*29,-62),(sg*17,-61)]),3.4*k,I); L.stroke(ell(x,y-50*k,4*k,5*k,0,18),2.4*k,I,True); L.shape(T([(-17,-22),(17,-22),(12,24),(-12,24)]),'#ffdf94',line=1.8,ink=I,bev=5,bk=.4,ga=.1)
    for a,b in((-6,-4),(6,4)): L.stroke(T([(a,-22),(b,24)]),2.2*k,I)
    L.shape(T([(-23,-22),(-9,-38),(9,-38),(23,-22)]),'#4a3b34',line=1.6,ink=I,bev=2); L.shape(T([(-4,-46),(4,-46),(6,-38),(-6,-38)]),'#4a3b34',line=1.4,ink=I,bev=1.5); L.shape(T([(-15,24),(15,24),(7,34),(-7,34)]),'#4a3b34',line=1.6,ink=I,bev=2); L.shape(ell(x,y+38*k,3.4*k,4.4*k),'#4a3b34',line=1.3,ink=I,bev=1)
def house(L,x,y,w,h,wall,roof,t,sd,HZ='#ffdca0'):
    q=np.random.default_rng(sd); K=mix('#4a2f1f',HZ,t); wl,rf=mix(wall,HZ,t),mix(roof,HZ,t); d=w*.42*(1 if x<688 else -1); a=y-h-w*.60; lo,hi=x-w/2,x+w/2; f=hi if d>0 else lo                 # gable and one long side, turned to the middle
    L.shape([(f,y),(f+d,y-3),(f+d,y-h-2),(f,y-h)],wl*.80,line=1.1,ink=K,bev=0,ga=.15); L.shape([(f+(3 if d>0 else -3),y-h+4),(f+d,y-h+1),(x+d,a+1),(x,a)],rf*.92,line=1.1,ink=K,bev=0,ga=.18,tex=cloth(1.4,sd))
    for i in(1,2,3): L.stroke([(f+(x-f)*i/4,y-h+(a-y+h)*i/4),(f+d+(x-f)*i/4,y-h+(a-y+h)*i/4)],.8,rf*.7,al=.6)
    L.shape([(lo,y),(lo,y-h),(x,a),(hi,y-h),(hi,y)],wl,line=1.1,ink=K,bev=0,ga=.16,tex=cloth(1.,sd+1))
    for z in(-1,1): L.stroke([(x+z*(w/2+5),y-h+6),(x,a-3)],4.2,K); L.stroke([(x+z*(w/2+4),y-h+5),(x,a-3)],2.2,rf*.85)
    for u in(-.46,-.16,.16,.46): L.stroke([(x+u*w,y-h),(x+u*w,y)],1.7,K,al=.85)
    for v in(0,.5): L.stroke([(lo,y-h+h*v),(hi,y-h+h*v)],2.,K,al=.85)
    L.stroke([(lo+w*.04,y-h*.5),(x-w*.16,y-h)],1.4,K,al=.7); L.stroke([(hi-w*.04,y-h*.5),(x+w*.16,y-h)],1.4,K,al=.7)
    for u,v in((-.31,.75),(.31,.75),(0,.75),(-.31,.27),(.31,.27),(0,1.28)): L.shape(rect(x+u*w-w*.075,y-h*v-w*.10,x+u*w+w*.075,y-h*v+w*.10),mix('#ffcf73' if q.random()<.6 else '#6d8c8c',HZ,t*.5),line=1.1,ink=K,bev=0,ga=.2)

def baluster(L,x,y0,y1,w,col,seed=0,ink=(46,26,16)):
    """a turned wooden baluster, from the rail y0 down to y1; w is its widest half"""
    P_=[(.62,0),(.62,.06),(.40,.10),(.56,.14),(.34,.20),(.40,.30),(.74,.46),(.98,.62),(.92,.72),(.50,.80),(.42,.84),(.60,.88),(.40,.91),(.64,.95),(.64,1)]; q=smooth([(x-u*w,y0+(y1-y0)*v) for u,v in P_]+[(x+u*w,y0+(y1-y0)*v) for u,v in P_[::-1]],True,4); L.shape(q,col,line=1.5,ink=ink,bev=3,bk=.9,g=(-1,0),ga=.34,tex=grain(90,.8,seed))

# ── climbers on the timber: one clear stem, whole leaves in turn on both sides, gaps between; softer than the plants you look after ──
import foliage
IVY=('#3e5937','#5f7d42','#8a9f54')
def _climb(L,p,size,seed,gap,flowers=0,tip=.5):
    r=np.random.default_rng(abs(int(seed))+77); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; T=np.gradient(p,axis=0); L.stroke(p,3.2,(74,58,34)); L.stroke(p,1.6,(128,104,60)); q=size*.3; j=0; N=[]
    while q<d[-1]: N.append((q,j,r.uniform(.8,1.2),r.normal(0,.18))); q+=size*gap*r.uniform(.65,1.45); j+=1
    F=[]
    for q,j,z,e in N:
        i=min(len(p)-1,int(np.searchsorted(d,q))); th=math.atan2(T[i][1],T[i][0]); sd=1 if j%2 else -1; a=th+sd*1.15+e; a=math.atan2(math.sin(a)+.55,math.cos(a)); s=size*z*(1-(1-tip)*q/d[-1]); foliage.leaf(L,p[i][0]+math.cos(a)*3,p[i][1]+math.sin(a)*3,a,s*1.15,s*1.05,IVY,(1.35 if math.cos(a)>.1 else .7)+r.normal(0,.12),'trefoil',.15*sd,1.0)
        if flowers and j%9==4: F.append((p[i][0]-math.cos(a)*size*.35,p[i][1]-math.sin(a)*size*.35))
    for k,(x,y) in enumerate(F): flower(L,x,y,size*.40,seed+k,'#f4e6cf')
def vine(L,path,dens=.12,size=19,spread=17,seed=0,flowers=0.,**k): _climb(L,smooth(path,False,14),size*1.42,seed,.40,flowers,.75)
def trail(L,x,y,h,sway=6,size=17,seed=0,flowers=0): r=np.random.default_rng(abs(int(seed))); t=np.linspace(0,1,40); _climb(L,np.stack([x+np.sin(t*3.2+r.uniform(0,3))*sway*t,y+t*h],1),size*1.3,seed,.62)
