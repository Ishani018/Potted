"""Real perspective for the rooms. A room is measured in metres: x right, y up from the floor, z away from the eye. One eye, one horizon, one sun."""
from paint import *
import paint
paint.G3=('#24381f','#456030','#7f9142')          # the deep, warm greens of the game's own pictures
W,H=1376,768
class Space:
    def __init__(s,eye=1.9,hor=205,f=1100,cx=688,sun=(-.50,-.62,-.62)): s.e,s.h,s.f,s.cx,s.sun=eye,hor,f,cx,np.array(sun,float)
    def p(s,x,y,z): k=s.f/z; return (s.cx+x*k,s.h+(s.e-y)*k)
    def P(s,pts): return [s.p(*q) for q in pts]
    def k(s,z): return s.f/z
    def floor(s,q): q=np.array(q,float); t=q[1]/-s.sun[1]; return tuple(q+s.sun*t)                       # where the sun throws a point on the floor
    def box(s,L,x0,x1,y0,y1,z0,z1,col,seed=0,ang=0,line=1.7,top=1.22,side=.62,front=1.,tex=1.,bev=2.5):
        """a wooden board or post: only the faces the eye can see, the top in the light"""
        w=lambda q,c,a,i:wood(L,q,(C(c)).clip(0,255),a,tex,seed+i,line,bev,.45,(0,1),.10,4)
        if x1<0: w(s.P([(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)]),C(col)*side*1.25,90 if y1-y0>z1-z0 else 0,5)
        if x0>0: w(s.P([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)]),C(col)*side*.85,90 if y1-y0>z1-z0 else 0,6)
        if y1<s.e: w(s.P([(x0,y1,z1),(x1,y1,z1),(x1,y1,z0),(x0,y1,z0)]),C(col)*top,0 if x1-x0>z1-z0 else 90,7)
        if y0>s.e: w(s.P([(x0,y0,z1),(x1,y0,z1),(x1,y0,z0),(x0,y0,z0)]),C(col)*.5,0,8)
        w(s.P([(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)]),C(col)*front,ang,9)
    def disc(s,x,y,z,r,n=44): return [s.p(x+r*math.cos(t),y,z+r*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    def pot(s,L,x,y,z,h,r,col='#b0603a',seed=0,fill='#2c1c14'):
        """a clay pot standing at a real place: its rim and foot are true circles in perspective"""
        k=s.k(z); a=s.p(x,y,z); c=C(col); ry=lambda yy,rr:abs(s.p(x,yy,z-rr)[1]-s.p(x,yy,z+rr)[1])/2
        yt,yr=y+h,y+h*.74; Y=lambda v:s.p(x,v,z)[1]; X=a[0]
        body=list(ell(X,Y(y),r*.66*k,ry(y,r*.66),0,16,0,181))+list(ell(X,Y(yr),r*.90*k,ry(yr,r*.9),0,16,180,361)); L.shape(body,c*.92,line=1.7,bev=4,bk=.8,g=(-1,.2),ga=.30,tex=cloth(1.1,seed))
        rim=list(ell(X,Y(yr),r*k,ry(yr,r),0,16,0,181))+list(ell(X,Y(yt),r*k,ry(yt,r),0,16,180,361)); L.shape(rim,c,line=1.7,bev=3,bk=.8,g=(-1,.2),ga=.30,tex=cloth(1.1,seed+1)); L.shape(ell(X,Y(yt),r*k,ry(yt,r)),c*1.12,line=1.5,bev=0,ga=.15,g=(-1,0)); L.shape(ell(X,Y(yt),r*.82*k,ry(yt,r)*.80),fill,line=1.1,bev=0,ga=.35,g=(0,-1))
def leaves(L,x,y,rx,ry,cols,n=200,size=9,seed=0,clip=None,haze=None,flowers=(),nf=0,line=0):
    """foliage as masses: dark inside, mid-tone body, light only where the sun lands (upper right); many small leaf dabs"""
    r=np.random.default_rng(abs(int(seed))); cols=[C(c) if haze is None else mix(c,haze[0],haze[1]) for c in cols]
    clumps=[(0,.12,1.)]+[(r.uniform(-.62,.62),r.uniform(-.55,.40),r.uniform(.34,.55)) for _ in range(7)]
    m=size*3+4; x0,y0=x-rx*1.5-m,y-ry*1.6-m; w,h=int((rx*3+2*m)*S),int((ry*3.2+2*m)*S); I=np.zeros((h,w,3),np.uint8); I[:]=cols[0].clip(0,255); M=np.zeros((h,w),np.uint8)      # one small canvas for the whole bush: quick
    def dab(q,c,ln=0):
        q=np.round((np.array(q)-[x0,y0])*S*16).astype(np.int32)
        if ln: cv2.polylines(I,[q],True,tuple(map(float,(cols[0]*.55).clip(0,255))),max(1,round(ln*2*S)),cv2.LINE_AA,4); cv2.polylines(M,[q],True,255,max(1,round(ln*2*S)),cv2.LINE_AA,4)
        cv2.fillPoly(I,[q],tuple(map(float,C(c).clip(0,255))),cv2.LINE_AA,4); cv2.fillPoly(M,[q],255,cv2.LINE_AA,4)
    for lay in range(3):
        for cx,cy,cr in clumps:
            for _ in range(int(n*cr*(.9,.9,.45)[lay]/3)):
                a,q=r.uniform(0,2*math.pi),r.uniform(0,1)**.6*cr; u,v=cx+math.cos(a)*q+(0,0,.13)[lay]*cr,cy+math.sin(a)*q*.92+(.08,-.02,-.30)[lay]*cr
                k=size*r.uniform(.65,1.2); b=r.uniform(-.9,.9)+(math.pi if r.random()<.5 else 0); X,Y=x+u*rx,y+v*ry; c=cols[lay]*r.uniform(.86,1.12)
                dab([(X+math.cos(b)*k*t+math.sin(b)*k*z,Y+math.sin(b)*k*t-math.cos(b)*k*z) for t,z in((-.9,0),(-.35,-.36),(.35,-.34),(1,0),(.35,.34),(-.35,.36))],c,line*(lay>0))
                if size>12 and lay: dab([(X-math.cos(b)*k*.7,Y-math.sin(b)*k*.7),(X+math.cos(b)*k*.8,Y+math.sin(b)*k*.8),(X+math.cos(b)*k*.1-math.sin(b)*k*.08,Y+math.sin(b)*k*.1+math.cos(b)*k*.08)],c*1.22)
    for i in range(nf):
        a,q=r.uniform(0,2*math.pi),r.uniform(0,.9); X,Y=x+math.cos(a)*q*rx,y+(math.sin(a)*q*.8-.12)*ry; f=flowers[int(r.integers(len(flowers)))]; c=C(f) if haze is None else mix(f,haze[0],haze[1]*.7); k=size*.52
        for j in range(5): dab(ell(X+math.cos(j*1.257)*k*.55,Y+math.sin(j*1.257)*k*.46,k*.46,k*.40,0,10),c*(1 if j not in(1,2) else .84),line*.6)
        dab(ell(X,Y,k*.24,k*.22,0,8),mix('#d99a3c',c,.25))
    L.put(I.astype(np.float32),M.astype(np.float32)/255,int(x0*S),int(y0*S),clip)
def stones(L,f,wm,hm,rows,cols,seed=0,line=1.5,ink=(44,32,26),k=1.,clip=None):
    """a wall of cut stones: f maps metres (u,v) on the wall to the picture; every stone its own width, colour and wear"""
    q=np.random.default_rng(seed); L.shape([f(0,0),f(wm,0),f(wm,hm),f(0,hm)],'#4d4036',line=line,ink=ink,bev=0,ga=0,clip=clip); h=hm/rows
    for j in range(rows):
        u=-q.uniform(0,.12)
        while u<wm:
            w=q.uniform(.7,1.5)*h*1.5; u0,u1=max(u,0)+.008,min(u+w,wm)-.008; u+=w
            if u1-u0<.03: continue
            J=lambda:q.uniform(-.006,.006); v0,v1=j*h+.008,(j+1)*h-.008; L.shape(rnd([f(u0,v0+J()),f(u1,v0+J()),f(u1,v1+J()),f(u0,v1+J())],4),C(cols[int(q.integers(len(cols)))])*q.uniform(.9,1.08),line=line*.7,ink=ink,bev=3,bk=.55,ga=.14,tex=cloth(1.5,seed+int(u*100)+j*7),clip=clip)
def setback(L,k=.5,haze=.05,r=7):
    """push everything drawn so far one step back: its dark lines and fine contrast soften toward the paint round them, with a little light in the air. Draw what should stand in front after this."""
    al=np.maximum(L.a[...,3:],1e-3); a=L.a[...,:3]/al; h,w=a.shape[:2]; b=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(w//2,h//2),interpolation=cv2.INTER_AREA),(0,0),r*S/2),(w,h)); d=b-a; a=a+d*np.where(d>0,k,k*.35); a=a+(np.array([255,240,212],np.float32)-a)*haze; L.a[...,:3]=a*al
def finish(L,light=(1240,-60),warm=.26,bloom=.22,vig=.42,seed=9,sat=1.):
    """the last pass, as in the old pictures: bloom round the bright places, a warm fall of light, dark warm corners, a trace of paint"""
    a=L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)/255; h,w=a.shape[:2]; lum=a.mean(-1,keepdims=True); b=cv2.resize(a*np.clip((lum-.55)*2.2,0,1),(w//8,h//8),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(b,(0,0),11),(w,h)); a=1-(1-a)*(1-b*bloom)
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); X/=S; Y/=S; d=np.hypot((X-light[0])/900,(Y-light[1])/620); g=np.exp(-d**2)[...,None]*warm; a=1-(1-a)*(1-g*np.array([1.,.80,.46],np.float32))
    v=np.clip(((X-W/2)/(W*.56))**2*.55+((Y-H*.42)/(H*.66))**2*.55,0,1.3)[...,None]*vig; a=a*(1-v*np.array([.72,.86,.92],np.float32)); n=noise(h,w,26*S,15*S,seed)*.018+noise(h,w,3*S,2.2*S,seed+1)*.012; a=a*(1+n[...,None]); a=a.clip(0,1); a=a+.62*(a-.44)*a*(1-a)*1.6; m=a.mean(-1,keepdims=True); a=(m+(a-m)*sat)*np.array([.99,.99,1.045],np.float32); a=a.clip(0,1); L.a[...,:3]=(a.clip(0,1)*255); L.a[...,3]=1
