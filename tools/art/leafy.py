"""Greens drawn leaf by leaf. Every leaf is a clear shape: dark edge, a lit half, a shaded half, a pale vein. Leaves lie in rows like roof tiles, back to front, so a plant reads as a plant."""
import hang; from hang import *
SHAPE=dict(oval=[(.07,.24),(.24,.45),(.46,.52),(.70,.40),(.89,.17)],heart=[(-.10,.16),(-.12,.38),(.04,.56),(.28,.57),(.54,.42),(.78,.21)],lance=[(.10,.20),(.28,.40),(.50,.46),(.74,.32),(.90,.14)],lobe=[(.16,.30),(.30,.50),(.42,.34),(.58,.52),(.70,.30),(.86,.26)])
def one(L,x,y,a,s,w,pal,t,kind='oval',line=1.05,vein=True):
    """t: 0 in shadow .. 1 in full sun"""
    p=[C(c) for c in pal]; body=p[0]*(1-min(1,t*2))+p[1]*min(1,t*2) if t<.5 else p[1]*(1-(t-.5)*1.5)+p[2]*((t-.5)*1.5); c,q=math.cos(a),math.sin(a); T=lambda P:np.array([(x+u*s*c-v*w*q,y+u*s*q+v*w*c) for u,v in P]); K=SHAPE[kind]
    up=[(0,0)]+[(u,-v) for u,v in K]+[(1,0)]; dn=[(1,0)]+[(u,v) for u,v in K[::-1]]+[(0,0)]; A,B=smooth(T(up),False,5),smooth(T(dn),False,5); lit,shd=(A,B) if (q*LX-c*LY)>0 else (B,A)      # the half that faces the sun
    out=np.vstack([A,B]); ink=mix(p[0]*.62,body*.62,.45); L.shape(out,body*.86,line=0,bev=0,ga=0); L.shape(np.vstack([lit,T([(1,0),(0,0)])]) if lit is A else np.vstack([lit,T([(0,0),(1,0)])]),np.minimum(body*1.07+3,255),line=0,bev=0,ga=0); L.stroke(out,line,ink,True)
    if vein: L.stroke(T([(.06,0),(.84,0)]),max(.9,w*.075),np.minimum(body*1.22+10,255),al=.55)
KINDS={}
def lf(L,x,y,a,s,w,col,heart=False,vein=None,al=1.):
    c=C(col); one(L,x,y,a,s*1.12,w*1.05,(c*.72,c,np.minimum(c*1.25+10,255)),.55,'heart' if heart else 'oval')
def clump(L,x,y,rx,ry,pal,r,size,heart=False,down=.4,asp=.72,tone=(1,1,1)):
    """a mound: rows of leaves from the back (pointing up) to the front (hanging over), the sun on the upper right"""
    s=size*1.66; w=s*min(.80,asp*1.02); kind='heart' if heart else 'lance' if asp<.45 else 'oval'; rows=max(2,int(round(ry*2/(s*.62)))); L.shape(ell(x,y+ry*.06,rx*.80,ry*.78),C(pal[0])*.62,line=0,bev=0,ga=0)
    for j in range(rows):
        t=j/(rows-1); v=-.62+1.10*t; hw=rx*math.sqrt(max(.10,1-v*v))*.86; n=max(2,int(round(hw*2/(s*.60)))); us=np.linspace(-1,1,n) if n>1 else [0]
        for u in sorted(us,key=lambda u:-abs(u)):
            up=t<.34; a=(-math.pi/2+u*1.10) if up else (math.pi/2-u*(1.25-.45*t)); X=x+u*hw*.84+r.normal(0,s*.03); Y=y+v*ry*.86+abs(u)*ry*.10-(0 if up else s*.42*(1-.45*abs(u)))
            sun=.46+.30*u-.30*(t-.40)+r.normal(0,.05); one(L,X,Y,a+r.normal(0,.09),s*(.94+.10*r.random())*(1-.06*t),w,pal,float(np.clip(sun*np.mean(tone),.05,1.)),kind)
    _fill(L,x,y,rx,ry,s,w,pal,r,kind)
def _fill(L,x,y,rx,ry,s,w,pal,r,kind):
    for u in(-.42,.40,0): one(L,x+u*rx*.8,y-ry*.42,math.pi/2-u*1.2+r.normal(0,.08),s*.98,w,pal,.62+.16*u,kind)
def strand(L,x,y,h,out,pal,r,size,heart=False,asp=.72,bend=1.):
    """a trailing stem you can follow with your eye: leaves in turn left and right, smaller to the tip"""
    t=np.linspace(0,1,24); p=np.stack([x+out*(1-(1-t)**2.4)+np.sin(t*4+r.uniform(0,6))*4*t*bend,y+h*t**1.35],1); L.stroke(p,3.6,INKG); L.stroke(p,1.8,mix(pal[1],pal[2],.3)); s0=size*1.38; q=s0*.30; d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; i=0
    while q<d[-1]:
        k=min(23,int(np.searchsorted(d,q))); u=q/d[-1]; s=s0*(1.04-.42*u); sd=1 if i%2 else -1; one(L,p[k][0],p[k][1],math.pi/2-sd*(.92-.25*u)+r.normal(0,.08),s,s*min(.80,asp*1.05),pal,.36+(.26 if sd>0 else 0)+.10*(1-u),'heart' if heart else 'oval',1.0); q+=s*.44; i+=1
    one(L,*p[-1],math.pi/2,s0*.55,s0*.42,pal,.6,'heart' if heart else 'oval',1.0); return p
hang.lf,hang.clump,hang.strand=lf,clump,strand
