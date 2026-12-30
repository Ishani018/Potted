"""Leaves for every plant in Potted. One leaf = a bent spine, a half outline mirrored round it, a shaded and a lit half, a thin tinted line.
Three flat tones only (0 shade, 1 body, 2 light), so a clump reads as one mass with a light side. Shade leaves carry almost no line: the middle stays calm."""
import hang; from hang import *
HALF=dict(
 oval=[(.0,.03),(.10,.24),(.27,.44),(.48,.50),(.72,.37),(.90,.15)],
 heart=[(.05,.0),(-.09,.12),(-.13,.32),(-.02,.52),(.22,.57),(.50,.44),(.78,.20),(.93,.05)],
 spoon=[(.0,.07),(.22,.08),(.42,.17),(.60,.40),(.78,.49),(.93,.32)],
 strap=[(.0,.30),(.25,.44),(.55,.48),(.82,.27),(.95,.08)],
 lance=[(.0,.06),(.14,.26),(.36,.48),(.60,.42),(.84,.17)],
 broad=[(.0,.05),(.06,.26),(.20,.47),(.40,.55),(.62,.45),(.82,.22),(.94,.07)])
TEETH=dict(broad=(7,.045),oval=(0,0))
def lobes(kind):
    if kind=='poppy': return [(0,.05),(.12,.07),(.20,.34),(.29,.36),(.33,.17),(.42,.44),(.53,.46),(.56,.20),(.66,.34),(.76,.33),(.79,.15),(.90,.12)]
    if kind=='trefoil': return [(0,.05),(.14,.10),(.24,.44),(.42,.56),(.52,.42),(.50,.20),(.62,.26),(.80,.24),(.94,.08)]
    if kind=='hibi': return [(0,.05),(.05,.30),(.18,.50),(.36,.55),(.46,.44),(.56,.46),(.70,.30),(.78,.30),(.92,.08)]
def spine(x,y,a,s,bend,n=14):
    u=(np.arange(n)+.5)/n; t=a+bend*u; d=np.stack([np.cos(t),np.sin(t)],1)*s/n; P=np.vstack([[x,y],[x,y]+np.cumsum(d,0)]); T=np.r_[t[0],(t[1:]+t[:-1])/2,t[-1]]; return P,T
def at(sp,s,w,U):
    P,T=sp; n=len(P)-1; o=[]
    for u,v in U:
        k=min(max(u,0),1)*n; i=min(int(k),n-1); f=k-i; q=P[i]*(1-f)+P[i+1]*f; t=T[i]*(1-f)+T[i+1]*f; e=(u-min(max(u,0),1))*s; o.append((q[0]+math.cos(t)*e-math.sin(t)*v*w,q[1]+math.sin(t)*e+math.cos(t)*v*w))
    return np.array(o)
def tone(pal,t):
    p=[C(c) for c in pal]; t=float(np.clip(t,0,2)); return p[0]*(1-t)+p[1]*t if t<1 else p[1]*(2-t)+p[2]*(t-1)
def grav(a): return 1 if math.cos(a)>=0 else -1
def leaf(L,x,y,a,s,w,pal,t=1.,kind='oval',bend=0.,line=1.1,vein=True):
    """t: 0 shade .. 1 body .. 2 light"""
    H=lobes(kind) or HALF[kind]; H=[(0,0)]+smooth(H,False,4).tolist()+[(1,0)]; nt,am=TEETH.get(kind,(0,0))
    if nt and s>13: H=[(u,v+am*((u*nt)%1-.5) if .12<u<.93 else v) for u,v in H]
    sp=spine(x,y,a,s,bend); A=at(sp,s,w,[(u,-v) for u,v in H]); B=at(sp,s,w,H); mid=at(sp,s,w,[(u,0) for u in np.linspace(0,1,9)]); am_=a+bend*.5
    body=tone(pal,t); out=np.vstack([A,B[::-1]]); up=(math.sin(am_)*LX-math.cos(am_)*LY)>0; lit=A if up else B
    L.shape(out,body*.88,line=0,bev=0,ga=0); L.shape(np.vstack([lit,mid[::-1]]),np.minimum(body*1.05+3,255),line=0,bev=0,ga=0)
    ink=mix(tone(pal,min(t,1)*.55)*.62,INKG,.25); L.stroke(out,line if t>.45 else line*.8,ink,True,al=1. if t>.45 else .5)
    if vein and t>.7: L.stroke(mid[:8],max(.9,w*.06),np.minimum(body*1.20+9,255),al=.6)
    elif vein and s>26: L.stroke(mid[:7],.9,body*.76,al=.45)
def twig(L,p,w,pal,c=None):
    c=C(c) if c is not None else mix(pal[1],pal[2],.15); L.stroke(p,w+1.5,mix(pal[0],INKG,.6)); L.stroke(p,w,c)
def spray(L,x,y,a,s,pal,t,n=5,kind='oval',fat=.62,bend=0.,small=.42,term=1.1,stemc=None):
    """a compound leaf: one rib, leaflets in pairs, one at the end"""
    sp=spine(x,y,a,s*.72,bend); twig(L,sp[0],1.5,pal,stemc); k=(n-1)//2; ls=s*small
    for j in range(k):
        u=.30+.62*j/max(1,k); q=at(sp,s*.72,1,[(u,0)])[0]; th=a+bend*u; m=ls*(.86+.20*math.sin(math.pi*(j+1)/(k+1)))
        for sd in(-1,1): up=math.cos(th)*sd<0; leaf(L,q[0],q[1],th+sd*(1.05-.12*j),m,m*fat,pal,t+(.22 if up else -.22),kind,sd*-.25,.95,m>11)
    q=sp[0][-1]; leaf(L,q[0]-math.cos(a+bend)*2,q[1]-math.sin(a+bend)*2,a+bend,ls*term,ls*term*fat,pal,t+.1,kind,bend*.2,1.)
def path(pts,frac=1.,ox=0,oy=0,sx=1.,sy=1.):
    p=smooth([(ox+x*sx,oy+y*sy) for x,y in pts],False,16); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; m=d<=d[-1]*frac+.01; return p[m],d[m]
def finish(L,dry):
    """one steady outline round the mass and a thin warm edge on the sun side"""
    a=L.a[...,3]; m=(a>.5).astype(np.uint8); f=m.astype(np.float32); rgb=L.a[...,:3]/np.maximum(a,1e-3)[...,None]
    d=1.5*S; sh=cv2.warpAffine(f,np.float32([[1,0,-LX*d],[0,1,-LY*d]]),(a.shape[1],a.shape[0])); edge=cv2.GaussianBlur(np.clip(f-sh,0,1),(0,0),.5*S*.5)[...,None]; rgb=rgb+(np.minimum(rgb*1.30+[30,30,8],255)-rgb)*edge*.7
    if dry: g=rgb.mean(-1,keepdims=True); rgb=(rgb*.66+g*.34)*np.array([1.10,.95,.68],np.float32)+[14,8,0]
    fs=cv2.GaussianBlur(f,(0,0),.5*S); body=np.clip((fs-.5)*2.6+.5,0,1); big=cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(1.9*S)+1,)*2)); big=cv2.GaussianBlur(big,(0,0),.5*S); A=np.clip((big-.5)*2.6+.5,0,1); c=INKG*(1-body[...,None])+rgb.clip(0,255)*body[...,None]; L.a=np.dstack([c*A[...,None],A]).astype(np.float32)
def save(L,f,ox,oy):
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); ys,xs=np.where(q[...,3]>3)
    if not len(ys): return None
    if ys.min()==0 or xs.min()==0 or ys.max()==q.shape[0]-1 or xs.max()==q.shape[1]-1: print('CUT AT EDGE',f)
    q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f,q); return dict(w=q.shape[1],h=q.shape[0],ax=int(ox*S-xs.min()),ay=int(oy*S-ys.min()))
