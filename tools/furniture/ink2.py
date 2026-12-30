"""clean flat drawing: complete outline, unbroken inner lines, one smooth shade shape per part, anti-aliased. ink2.py SRC DST"""
import sys,os,glob,json,numpy as np,cv2; from concurrent.futures import ThreadPoolExecutor as T
SS=3; INK=np.array([20,30,54],np.float32); EL=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def clean(m,n):     # drop specks, fill pinholes
    m=m.astype(np.uint8)
    for inv in(0,1):
        q=(1-m) if inv else m; k,l,s,_=cv2.connectedComponentsWithStats(q,connectivity=8); bad=np.isin(l,[j for j in range(1,k) if s[j,4]<n]); m=np.where(bad,inv,m).astype(np.uint8)
    return m
def ids(idd,cov): 
    v=np.where(cov,idd,-1).astype(np.int32); U=[x for x in np.unique(v) if x>=0]; m={}
    for x in U: m[x]=m[x-1] if x-1 in m else x
    lut=np.arange(-1,257); 
    for x in U: lut[x+1]=m[x]
    v=lut[v+1]; return v,[int(x) for x in np.unique(v) if x>=0]
def shade(nx,ny,nz,idd,cov,th=.24,sg=6):
    lit=(-.45*nx+.62*nz+.5*ny).astype(np.float32); v,U=ids(idd,cov); out=np.zeros(cov.shape,bool)
    for u in U:
        m=(v==u); n=int(m.sum())
        if n<60: continue
        ys,xs=np.where(m); y0,y1,x0,x1=max(0,ys.min()-14),ys.max()+15,max(0,xs.min()-14),xs.max()+15; M=m[y0:y1,x0:x1].astype(np.float32); s=min(sg,max(1.5,n**.5/16)); b=cv2.GaussianBlur(lit[y0:y1,x0:x1]*M,(0,0),s)/np.maximum(cv2.GaussianBlur(M,(0,0),s),1e-3)
        q=clean((b<th)&(M>0),max(40,n*.02)); out[y0:y1,x0:x1]|=(q>0)&(M>0)
    return cv2.medianBlur(out.astype(np.uint8),7)>0
def draw(base):
    c=cv2.imread(base+'_c.png',-1).astype(np.float32); i=cv2.imread(base+'_i.png',-1).astype(np.float32); H,W=c.shape[:2]; pad=9
    c=cv2.copyMakeBorder(c,pad,pad,pad,pad,0); i=cv2.copyMakeBorder(i,pad,pad,pad,pad,0); H+=2*pad; W+=2*pad
    a=c[...,3]/255; rgb=c[...,:3]; nx=i[...,2]/127.5-1; nz=i[...,1]/127.5-1; ny=np.sqrt(np.clip(1-nx*nx-nz*nz,0,1)); cov=i[...,3]>127; idd=cv2.medianBlur(i[...,0].astype(np.uint8),5).astype(np.float32)
    sh=cv2.GaussianBlur(shade(nx,ny,nz,idd,cov).astype(np.float32),(0,0),1.0)
    lab=cv2.cvtColor((rgb/255).clip(0,1),cv2.COLOR_BGR2LAB); L,A,B=[lab[...,k] for k in range(3)]; d=cv2.cvtColor(np.dstack([L*.82-1,A+3,B*.95-1]).astype(np.float32),cv2.COLOR_LAB2BGR)*255; rgb=rgb*(1-sh[...,None])+d*sh[...,None]
    # colour bleeds a little past the edge so the outline always sits on paint
    k=cv2.GaussianBlur(a,(0,0),2)[...,None]; bl=cv2.GaussianBlur(rgb*a[...,None],(0,0),2)/np.maximum(k,1e-3); rgb=np.where(a[...,None]>.97,rgb,bl)
    def edge(x,y):
        t=2; r=lambda q:np.roll(np.roll(q,-y*t,0),-x*t,1); both=cov&r(cov); dd=np.abs(r(idd)-idd)>1.5; n=np.abs(r(nx)-nx)+np.abs(r(nz)-nz); return both&(dd|(n>.95))
    E=clean(cv2.morphologyEx((edge(1,0)|edge(0,1)).astype(np.uint8),cv2.MORPH_CLOSE,EL(2)),26)
    up=lambda q:cv2.resize(q.astype(np.float32),(W*2,H*2),interpolation=cv2.INTER_CUBIC)
    S=(up(cv2.GaussianBlur((a>.5).astype(np.float32),(0,0),1.5))>.5).astype(np.uint8); S=clean(S,200)
    rim=(cv2.dilate(S,EL(5))>0)&~(cv2.erode(S,EL(3))>0); line=up(cv2.GaussianBlur(E.astype(np.float32),(0,0),1.2))>.42
    col=cv2.resize(rgb,(W*2,H*2),interpolation=cv2.INTER_CUBIC).clip(0,255); hsv=col*.30+INK*.75; col=np.where((line&(S>0))[...,None],hsv,col); col=np.where(rim[...,None],INK,col); al=((S>0)|rim).astype(np.float32)
    f=base+'_s.png'
    if os.path.exists(f):
        sa=cv2.copyMakeBorder(cv2.imread(f,-1)[...,3].astype(np.float32)/255,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=0); g=(up(cv2.GaussianBlur(sa,(0,0),4))>.3)&(al==0); col=np.where(g[...,None],np.array([30,44,72],np.float32),col); al=np.where(g,.25,al)
    pm=np.dstack([col*al[...,None],al]).astype(np.float32); o=cv2.resize(pm,(round(W*2/3),round(H*2/3)),interpolation=cv2.INTER_AREA); A_=o[...,3]; r=np.dstack([o[...,:3]/np.maximum(A_,1e-3)[...,None],A_*255]).clip(0,255).round().astype(np.uint8)
    ys,xs=np.where(A_>.02); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; oy,ox=np.where(A_>.6); p2=pad*2/3
    # meta in half-size units like before (x0,y0 from the picture frame without the margin)
    m=lambda v:round(float(v)/2,1)
    return r[y0:y1,x0:x1],dict(x0=m(x0-p2),y0=m(y0-p2),w=m(x1-x0),h=m(y1-y0),ox=m(ox.min()-x0),oy=m(oy.min()-y0),mw=m(ox.max()-ox.min()+1),mh=m(oy.max()-oy.min()+1))
if __name__=='__main__':
    src,dst=sys.argv[1:3]; os.makedirs(dst,exist_ok=True); fs=sorted(f[:-6] for f in glob.glob(src+'/*_c.png'))
    def one(b): r,m=draw(b); n=os.path.basename(b); cv2.imwrite(f'{dst}/{n}.png',r); return n,m
    json.dump(dict(T(6).map(one,fs)),open(dst+'/meta.json','w'))
