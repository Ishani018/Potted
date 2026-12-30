"""A small painter. Every shape gets: rich local colour, a gradient, soft form shading that follows its edge (light from the upper left),
a lit rim, a procedural surface (grain, weave, cloth) and one steady ink line. Everything is drawn on layers so each object can also be saved alone."""
import math,numpy as np,cv2
import os
S=int(os.environ.get("PS","2")); INK=np.array([44,22,14],np.float32); LIGHT=np.array([255,240,200],np.float32)
def C(h): return np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32) if isinstance(h,str) else np.array(h,np.float32)
def mix(a,b,t): return C(a)*(1-t)+C(b)*t
def smooth(p,closed=True,n=8):
    p=np.array(p,float); N=len(p); o=[]
    for i in range(N if closed else N-1):
        g=lambda k:p[k%N] if closed else p[min(max(k,0),N-1)]
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n): t=k/n; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(p[-1])
    return np.array(o)
def rnd(p,r):          # polygon with softened corners
    p=np.array(p,float); N=len(p); o=[]
    for i in range(N):
        a,b,c=p[i-1],p[i],p[(i+1)%N]; u,v=a-b,c-b; lu,lv=np.hypot(*u),np.hypot(*v); q=min(r,lu*.45,lv*.45); s,e=b+u/max(lu,1e-6)*q,b+v/max(lv,1e-6)*q
        for t in(0,.25,.5,.75,1): o.append((1-t)**2*s+2*t*(1-t)*b+t*t*e)
    return np.array(o)
def ell(x,y,rx,ry,a=0,n=48,a0=0,a1=360): t=np.radians(np.linspace(a0,a1,n,endpoint=a1-a0<360)); c,s=math.cos(a),math.sin(a); u,v=np.cos(t)*rx,np.sin(t)*ry; return np.stack([x+u*c-v*s,y+u*s+v*c],1)
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
_n={}
def noise(h,w,fx,fy,seed=0):
    """smooth noise with features fx by fy pixels"""
    r=np.random.default_rng(abs(int(seed))); g=r.standard_normal((int(h/fy)+4,int(w/fx)+4)).astype(np.float32); n=cv2.resize(g,(int(g.shape[1]*fx),int(g.shape[0]*fy)),interpolation=cv2.INTER_CUBIC); return n[int(fy):int(fy)+h,int(fx):int(fx)+w]
def grain(ang=0,k=1.,seed=0):
    def f(X,Y):
        h,w=X.shape; D=int(math.hypot(h,w))+8; n=noise(D,D,130*S,2.6*S,seed)*.55+noise(D,D,60*S,7*S,seed+1)*.6; M=cv2.getRotationMatrix2D((D/2,D/2),-ang,1); n=cv2.warpAffine(n,M,(D,D),borderMode=cv2.BORDER_REFLECT); y,x=(D-h)//2,(D-w)//2; return n[y:y+h,x:x+w]*.10*k
    return f
def cloth(k=1.,seed=0):
    def f(X,Y): h,w=X.shape; return (noise(h,w,46*S,38*S,seed)*.10+noise(h,w,14*S,12*S,seed+1)*.035)*k
    return f
class Layer:
    def __init__(s,W,H): s.W,s.H=W,H; s.a=np.zeros((H*S,W*S,4),np.float32)      # premultiplied, 0..255 / 0..1
    def _mask(s,p,pad=10):
        q=np.array(p,np.float32)*S; x0,y0=np.floor(q.min(0)).astype(int)-pad*S; x1,y1=np.ceil(q.max(0)).astype(int)+pad*S; x0,y0=max(x0,-40*S),max(y0,-40*S); x1,y1=min(x1,s.W*S+40*S),min(y1,s.H*S+40*S)
        if x1<=x0 or y1<=y0: return None
        m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[np.round((q-[x0,y0])*16).astype(np.int32)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255,x0,y0
    def put(s,col,al,x0,y0,clip=None):
        h,w=al.shape; X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+w,s.W*S),min(y0+h,s.H*S)
        if X1<=X0 or Y1<=Y0: return
        sl=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)); A=al[sl]
        if clip is not None: A=A*clip[Y0:Y1,X0:X1]
        c=np.broadcast_to(col,(h,w,3))[sl]; d=s.a[Y0:Y1,X0:X1]; d*=(1-A[...,None]); d[...,:3]+=c*A[...,None]; d[...,3]+=A
    def shape(s,p,col,hi=.42,lo=.5,g=(0,1),ga=.22,bev=7,bk=.55,tex=None,line=2.6,ink=None,clip=None,al=1.,soft=0,shade=None):
        """hi/lo: how far the colour may travel to light/shadow. g: direction the shape gets darker in. bev/bk: size and strength of the rounded edge."""
        r=s._mask(p)
        if r is None: return
        m,x0,y0=r; h,w=m.shape; col=C(col); Y,X=np.mgrid[0:h,0:w].astype(np.float32); v=np.zeros((h,w),np.float32)
        if ga: gx,gy=g; q=np.hypot(gx,gy) or 1; t=((X/w-.5)*gx+(Y/h-.5)*gy)/q; v-=t*2*ga
        if bev: b=cv2.GaussianBlur(m,(0,0),bev*S*.6); dx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)/8; dy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)/8; v+=(dx*.55+dy*.84)*bev*S*1.5*bk*1.4
        if tex: v+=tex(X,Y)
        v=np.clip(v,-1,1); LO=col*np.array([.40,.34,.44],np.float32); HI=col+(LIGHT-col)*.75
        c=col+(HI-col)*(np.maximum(v,0)*hi*2)[...,None].clip(0,1)+(LO-col)*(np.maximum(-v,0)*lo*2)[...,None].clip(0,1)
        if soft: m=cv2.GaussianBlur(m,(0,0),soft*S)
        s.put(c,m*al,x0,y0,clip)
        if line: s.stroke(p,line,ink if ink is not None else mix(LO,INK,.6),True,clip)
    def stroke(s,p,w,col,closed=False,clip=None,al=1.,taper=False):
        q=np.array(p,np.float32)*S; pad=int(w*S+4); x0,y0=np.floor(q.min(0)).astype(int)-pad; x1,y1=np.ceil(q.max(0)).astype(int)+pad; x0,y0=max(x0,-20),max(y0,-20); x1,y1=min(x1,s.W*S+20),min(y1,s.H*S+20)
        if x1<=x0 or y1<=y0: return
        m=np.zeros((y1-y0,x1-x0),np.uint8); I=np.round((q-[x0,y0])*16).astype(np.int32)
        if taper: 
            for i in range(len(I)-1): cv2.line(m,tuple(map(int,I[i])),tuple(map(int,I[i+1])),255,max(1,round(w*S*(1-.8*i/len(I)))),cv2.LINE_AA,4)
        else: cv2.polylines(m,[I],closed,255,max(1,round(w*S)),cv2.LINE_AA,4)
        s.put(C(col),m.astype(np.float32)/255*al,x0,y0,clip)
    def tube(s,p,w,col,line=2.2,hi=.5): 
        col=C(col); s.stroke(p,w+line*2,mix(col*.4,INK,.6)); s.stroke(p,w,col*.72); s.stroke(np.array(p)-[w*.10,w*.08],w*.66,col); s.stroke(np.array(p)-[w*.20,w*.16],w*.22,col+(LIGHT-col)*hi)
    def shadow(s,p,dx=0,dy=0,blur=8,al=.35,col=(52,22,18),clip=None):
        r=s._mask(np.array(p,float)+[dx,dy],pad=int(blur*3))
        if r: m,x0,y0=r; s.put(C(col),cv2.GaussianBlur(m,(0,0),blur*S)*al,x0,y0,clip)
    def glow(s,p,blur=10,al=.3,col=(255,236,180),clip=None): s.shadow(p,0,0,blur,al,col,clip)
    def alpha(s): return s.a[...,3].copy()
    def over(s,o): s.a*=(1-o.a[...,3:]); s.a+=o.a
    def clipmask(s,p): m=np.zeros((s.H*S,s.W*S),np.uint8); cv2.fillPoly(m,[np.round(np.array(p,np.float32)*S*16).astype(np.int32)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
    def image(s):
        o=cv2.resize(s.a,(s.W,s.H),interpolation=cv2.INTER_AREA); A=o[...,3]; return np.dstack([(o[...,:3]/np.maximum(A,1e-3)[...,None])[...,::-1],A*255]).clip(0,255).round().astype(np.uint8)
# ── things ──
def leaf(L,x,y,a,ln,wd,col='#5da03a',bend=.0,clip=None,veins=6):
    """a glossy leaf: one half in light, one in shade, soft ripples between the veins"""
    n=16; q=[(x,y)]; an=a
    for i in range(n): an=a+bend*(i/n); q.append((q[-1][0]+math.cos(an)*ln/n,q[-1][1]+math.sin(an)*ln/n))
    q=np.array(q); d=np.gradient(q,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]; N=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,n+1); w=wd/2*np.sin(np.pi*t**.78)**.8*(1-.12*t); w[-1]=0; w[0]=.5
    A,B=q+N*w[:,None],q-N*w[:,None]; out=np.vstack([A,B[::-1]]); r=L._mask(out)
    if r is None: return
    m,x0,y0=r; h,W=m.shape; Y,X=np.mgrid[0:h,0:W].astype(np.float32); P=np.stack([(X+x0)/S,(Y+y0)/S],-1)
    # nearest point of the midrib gives (along, across)
    D=((P[:,:,None,:]-q[None,None])**2).sum(-1); k=D.argmin(-1); off=((P-q[k])*N[k]).sum(-1); al=((P-q[k])*d[k]).sum(-1); u=(k+al/(ln/n))/n; ac=off/np.maximum(w[k],1)
    up=N[:,1].mean()<0   # which side faces the light
    side=np.where((ac>0)==up,1,-1); v=.20*side+.26*np.cos(2*np.pi*(u*veins-np.abs(ac)*.75))*(.35+.65*(1-np.abs(ac)))-.32*np.abs(ac)**2+.12*(u-.4)
    col=C(col); LO=col*np.array([.33,.42,.40],np.float32); HI=np.minimum(col*np.array([1.42,1.28,1.0],np.float32)+[22,24,4],255); v=np.clip(v,-1,1)[...,None]; c=col+(HI-col)*np.maximum(v,0)*1.35+(LO-col)*np.maximum(-v,0)*1.25
    L.put(c.astype(np.float32),m,x0,y0,clip); ink=mix(LO,(16,30,14),.65)
    for j in range(1,veins):
        t0=j/veins*.86+.04; i=int(t0*n)
        for V,sg in((N,1),(-N,-1)): e=q[min(n,i+2)]+V[min(n,i+2)]*w[min(n,i+2)]*.82; L.stroke([q[i],(q[i]+e)/2+d[i]*1.2,e],max(.7,wd*.018),mix(col,LO,.55),False,clip)
    L.stroke(q[:-1],max(1.1,wd*.045),HI,False,clip); L.stroke(out,2.3,ink,True,clip)
def paw(L,x,y,r,col,M=((1,0),(0,1)),clip=None,al=1.):
    M=np.array(M,float); T=lambda p:(p@M.T)*r+[x,y]
    pad=smooth([(0,-.12),(.34,.12),(.62,.48),(.52,.80),(.2,.76),(0,.72),(-.2,.76),(-.52,.80),(-.62,.48),(-.34,.12)]); L.shape(T(pad),col,line=0,bev=0,ga=.1,clip=clip,al=al)
    for u,v,a in((-.74,-.14,-.5),(-.29,-.62,-.12),(.29,-.62,.12),(.74,-.14,.5)): L.shape(T(ell(u,v,.21,.31,a,20)),col,line=0,bev=0,ga=.1,clip=clip,al=al)
def rope(L,x,y0,y1,w,col='#e6bd82'):
    """a post wound with thick rope"""
    c=C(col); L.shape(rect(x-w/2+1,y0,x+w/2-1,y1),c*.5,line=2.4,bev=0); m=L.clipmask(rect(x-w,y0,x+w,y1)); y=y0-2
    while y<y1+3: L.shape(smooth([(x-w/2-1,y+4),(x-w/2+1,y+.6),(x,y-1.2),(x+w/2-1,y-2.4),(x+w/2+1,y+1.2),(x+w/2-1,y+6.6),(x,y+8.4),(x-w/2+1,y+9.4)],True,4),col,hi=.6,lo=.5,g=(1,.35),ga=.42,bev=3,bk=.55,line=1.1,ink=c*.45,clip=m); y+=9.4
def basket(L,cx,cy,rx,ry,bx,h,col='#a5632f',rows=6,cols=11,seed=0,hang=False):
    """woven basket: fat rounded strands over and under, bent round the body; braided rim, dark mouth"""
    r=np.random.default_rng(seed); body=lambda t:(rx+(bx-rx)*t+math.sin(math.pi*t)*rx*.05 if not hang else rx*math.sqrt(max(.02,1-(max(0,t)*.93)**2.3)))
    side=[(cx+body(t),cy+h*t) for t in np.linspace(0,1,14)]; O=side+list(ell(cx,cy+h,body(1),ry*.75,n=14,a0=0,a1=180))+[(2*cx-x,y) for x,y in side[::-1]]; dk=C(col)*.42; L.shape(O,dk,line=3,bev=0)
    rows=max(4,round(rows*.8)); cols=max(6,round(cols*.8)); M=L.clipmask(O)
    for j in range(rows):
        t0,t1=j/rows,(j+1)/rows
        for i in range(-1,cols+1):
            a0=math.pi*(i+(.5 if j%2 else 0))/cols; a1=a0+math.pi/cols
            if a1<.03 or a0>math.pi-.03: continue
            a0,a1=max(a0,0.0),min(a1,math.pi); f=lambda a,t:(cx-math.cos(a)*body(min(1,t)),cy+h*t+math.sin(a)*ry*(1-.25*t)); am=(a0+a1)/2; tm=(t0+t1)/2; d=(t1-t0)
            c=C(col)*(1+r.uniform(-.06,.06))*(1.22-.42*(am/math.pi)); L.shape(smooth([f(a0,tm),f(a0*.8+a1*.2,t0+d*.02),f(am,t0-d*.06),f(a0*.2+a1*.8,t0+d*.02),f(a1,tm),f(a0*.2+a1*.8,t1-d*.02),f(am,t1+d*.06),f(a0*.8+a1*.2,t1-d*.02)],True,4),c.clip(0,255),hi=.6,lo=.5,ga=.34,g=(.25,1),bev=4.2,bk=.75,line=.9,ink=dk,clip=M)
    L.shape(ell(cx,cy,rx+3.5,ry+2.5),C(col)*.9,line=2.6,bev=0); n=int(rx*.62)
    for i in range(n): a=2*math.pi*i/n; x,y=cx+math.cos(a)*(rx-.5),cy+math.sin(a)*(ry-.5); L.shape(ell(x,y,rx*.135,max(3.2,ry*.25),(.5 if math.sin(a)>0 else -.5),16),C(col)*(1.22-.2*math.cos(a)),line=1,bev=2.4,bk=.7,ga=.25,ink=dk)
    L.shape(ell(cx,cy,rx-rx*.10,ry-ry*.22),'#3a2016',line=1.5,bev=0,ga=.3,g=(0,-1))
# ── layers and light ──
def drop(L,o,dx=7,dy=10,blur=6,al=.42,col=(58,24,22)):
    """lay a painted object on the picture with its own soft cast shadow"""
    a=o.a[...,3]; M=np.float32([[1,0,dx*S],[0,1,dy*S]]); s=cv2.GaussianBlur(cv2.warpAffine(a,M,(a.shape[1],a.shape[0])),(0,0),blur*S)*al; k=L.a[...,3].copy(); s=s*k; L.a[...,:3]=L.a[...,:3]*(1-s[...,None])+C(col)*s[...,None]; L.over(o)
def wood(L,p,col,ang=0,k=1.,seed=0,line=2.4,bev=4,bk=.6,g=(0,1),ga=.12,lines=5,clip=None):
    """a wooden part: gradient, rounded edge, grain, a few drawn grain lines"""
    L.shape(p,col,tex=grain(ang,k,seed),line=0,bev=bev,bk=bk,g=g,ga=ga,clip=clip); q=np.array(p,float); m=L.clipmask(p)*(1 if clip is None else clip); r=np.random.default_rng(abs(int(seed))+99); lo,hi=q.min(0),q.max(0); c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); span=np.hypot(*(hi-lo))
    for _ in range(lines):
        x,y=r.uniform(lo,hi); n=r.uniform(.12,.4)*span; t=np.linspace(-.5,.5,14); w=np.sin(t*6+r.uniform(0,6))*r.uniform(.4,1.6); L.stroke(np.stack([x+c*t*n-s*w,y+s*t*n+c*w],1),r.uniform(.7,1.3),C(col)*.62,clip=m,al=.5)
    if line: L.stroke(p,line,mix(C(col)*.35,INK,.6),True,clip)
def rimlight(L,p,w=1.8,al=.55,col=(255,226,170),clip=None): L.stroke(p,w,col,False,clip,al)
# ── plants ──
def small(L,x,y,a,ln,wd,col,lit=0.,line=1.3,lob=False,clip=None):
    """a little leaf: lit half, shaded half, midrib"""
    c,s=math.cos(a),math.sin(a); T=lambda P:np.array([(x+u*ln*c-v*wd*s,y+u*ln*s+v*wd*c) for u,v in P]); col=(C(col)*(1+lit)).clip(0,255)
    if lob: U=[(0,0),(.05,-.30),(.22,-.52),(.36,-.30),(.60,-.36),(.72,-.16),(1,0)]
    else: U=[(0,0),(.16,-.30),(.42,-.48),(.72,-.33),(1,0)]
    D=[(u,-v) for u,v in U[::-1]]; up=smooth(T(U),False,5); dn=smooth(T(D),False,5); flip=(c<0); A,B=(up,dn) if not flip else (dn,up)
    L.shape(np.vstack([up,dn]),col*.80,line=line,bev=0,ga=.18,ink=mix(col*.42,(22,44,24),.5),clip=clip)
    L.shape(np.vstack([A,T([(1,0),(0,0)])]),np.minimum(col*np.array([1.16,1.10,.95]),255),line=0,bev=0,ga=.25,g=(0,1),clip=clip,al=.92)
    L.stroke(T([(.05,0),(.85,0)]),max(.8,wd*.06),np.minimum(col*1.28+6,255),clip=clip,al=.8)
def flower(L,x,y,r,seed=0,col='#fff8ea',heart='#f0b43c',n=5):
    q=np.random.default_rng(abs(int(seed))); a0=q.uniform(0,6)
    for i in range(n): a=a0+i*2*math.pi/n; L.shape(ell(x+math.cos(a)*r*.55,y+math.sin(a)*r*.5,r*.52,r*.36,a,20),col,line=.9,bev=2,bk=.6,ga=.12,ink=(168,128,104))
    L.shape(ell(x,y,r*.27,r*.25,0,16),heart,line=1,bev=1.5)
G3=('#2f6b33','#4a8f3a','#74b544')
def vine(L,path,dens=.12,size=19,spread=17,seed=0,flowers=0.,lob=True,droop=.5,stem=True):
    """a trailing plant built in three depths: dark leaves behind, middle leaves, lit leaves on top, then flowers"""
    r=np.random.default_rng(abs(int(seed))); p=smooth(path,False,14); d=np.gradient(p,axis=0); ln=np.hypot(d[:,0],d[:,1]).sum()
    if stem: L.stroke(p,3.4,'#3d3a1e'); L.stroke(p-[.5,.5],1.5,'#8a7a3c')
    n=int(ln*dens)
    for lay,(c,k,sz) in enumerate(zip(G3,(1.15,1.,.62),(1.02,1.,.92))):
        for j in range(int(n*k)):
            i=int(r.beta(1.25,1.25)*(len(p)-1)); fd=.55+.45*math.sin(math.pi*min(1,max(0,i/(len(p)-1)*.92+.04))); t=math.atan2(d[i,1],d[i,0]); o=r.normal(0,spread*fd*(.62 if lay==2 else .9)); x,y=p[i]+[-math.sin(t)*o,math.cos(t)*o]
            a=math.atan2(math.sin(t)*.4+math.copysign(1,o)*.7*math.cos(t)+droop,math.cos(t)*.5-math.sin(t)*math.copysign(1,o)*.9+r.normal(0,.55)); s=size*sz*r.uniform(.72,1.18)*(.6+.4*fd); small(L,x,y,a,s,s*.92,c,r.uniform(-.1,.1),1.2,lob)
    for j in range(int(n*flowers)): i=int((j+r.uniform(.2,.8))/max(1,n*flowers)*(len(p)-1)); x,y=p[i]+r.normal(0,spread*.45,2); flower(L,x,y,size*r.uniform(.5,.66),j+seed)
def trail(L,x,y,h,sway=6,size=17,seed=0,flowers=0):
    r=np.random.default_rng(abs(int(seed))); t=np.linspace(0,1,9); p=smooth(np.stack([x+np.sin(t*3.2+r.uniform(0,3))*sway*t,y+t*h],1),False,8); L.stroke(p,2.6,'#3d4a1e'); n=max(3,int(h/size*1.7))
    for lay in(0,1):
        for j in range(n): i=int((j+.5)/n*(len(p)-1)); sd=(-1)**(j+lay); s=size*(1.05-.4*j/n)*r.uniform(.85,1.1); small(L,*p[i],math.pi/2-sd*r.uniform(.45,1.0),s,s*.78,G3[lay+1 if j%3 else lay],r.uniform(-.08,.1),1.2,False)
    if flowers: flower(L,*p[len(p)//2],size*.5,seed)
def frond(L,x,y,a,ln,droop,col,seed=0,w=.17):
    """one fern frond, like the old botanical plates: an arching rib, opposite leaflets, longest a third of the way along"""
    r=np.random.default_rng(abs(int(seed))); n=30; q=[(x,y)]; an=a
    for i in range(n): an+=droop/n*(.4+1.3*i/n); q.append((q[-1][0]+math.cos(an)*ln/n,q[-1][1]+math.sin(an)*ln/n))
    q=np.array(q); d=np.gradient(q,axis=0); L.stroke(q,3.2,mix(col,(30,34,14),.65),taper=True)
    for i in range(3,n+1):
        t=i/n; s=ln*w*(math.sin(math.pi*min(1,t*.92+.08)**.72)**.8)*(1.02-.35*t)+2; th=math.atan2(d[i,1],d[i,0])
        for sd in(-1,1):
            up=(math.cos(th)*sd<0); A=th+sd*(1.18-.5*t)+r.normal(0,.05); c=C(col)*(1.16 if up else .84)*(1+.18*t); e=(math.cos(A),math.sin(A)); N=(-e[1],e[0]); b=ln/n*.62; P=[q[i]-np.array(N)*b*.7,q[i]+np.array(e)*s*.5-np.array(N)*b*1.0,q[i]+np.array(e)*s,q[i]+np.array(e)*s*.5+np.array(N)*b*.8,q[i]+np.array(N)*b*.7]
            L.shape(smooth(P,True,4),c.clip(0,255),line=.9,bev=0,ga=.28,ink=mix(c*.45,(18,44,24),.5))
    L.stroke(q,1.3,np.minimum(C(col)*1.5+14,255),taper=True)
def fern(L,x,y,s,seed=1):
    r=np.random.default_rng(abs(int(seed))); K=[]
    for i in range(11): K.append((0,-math.pi/2+(i-5)*.235+r.normal(0,.05),s*r.uniform(.86,1.05),'#2f6d35'))
    for i in range(10): K.append((1,-math.pi/2+(i-4.5)*.33+r.normal(0,.06),s*r.uniform(.78,.98),'#478f3b'))
    for i in range(8): K.append((2,-math.pi/2+(i-3.5)*.44+r.normal(0,.06),s*r.uniform(.52,.76),'#6cae43'))
    for lay,a,l,c in K: b=math.cos(a); frond(L,x+b*s*.06,y+r.uniform(-2,3),a,l,(1.25+.5*lay)*np.sign(b+1e-6)*(.55+.55*abs(b)),c,int(r.integers(1e6)),.155)
def blob(L,x,y,rx,ry,col,seed=0,n=34,clip=None):
    """a far tree or bush: soft dabs, dark below, sunlit above, no lines"""
    r=np.random.default_rng(abs(int(seed))); col=C(col)
    for lay in range(3):
        for _ in range(n): a,q=r.uniform(0,2*math.pi),r.uniform(0,1)**.5; k=(.80,.98,1.16)[lay]; oy=(.18,0,-.22)[lay]; s=(.40,.30,.18)[lay]; X,Y=x+math.cos(a)*rx*q*(1-lay*.1),y+(math.sin(a)*q*(1-lay*.16)+oy)*ry; L.shape(ell(X,Y,rx*s*r.uniform(.7,1.2),ry*s*r.uniform(.6,1.1),0,14),(col*k+(np.array([10,12,-6]) if lay==2 else 0)).clip(0,255),line=0,bev=0,ga=.08,clip=clip)
def sprite(L,f,cx,feet,w):
    p=cv2.imread(f,-1).astype(np.float32); W=round(w*S); H=round(W*p.shape[0]/p.shape[1]); a=p[...,3:]/255; q=cv2.resize(np.dstack([p[...,2::-1]*a,a]),(W,H),interpolation=cv2.INTER_AREA if W<p.shape[1] else cv2.INTER_CUBIC); A=q[...,3].clip(0,1); L.put((q[...,:3]/np.maximum(A,1e-3)[...,None]).clip(0,255),A,round(cx*S-W/2),round(feet*S-H))
