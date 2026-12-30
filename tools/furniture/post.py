"""renders -> game sprites: area-sampled to the room grid, inked from the id pass, small palette, soft stepped shadow"""
import sys,os,glob,json; sys.path.insert(0,'..')
import numpy as np, cv2
from sklearn.cluster import KMeans
def sprite(base,colors=30,ink=(38,22,14)):
    c=cv2.imread(base+'_c.png',-1).astype(np.float32); i=cv2.imread(base+'_i.png',-1).astype(np.float32); H,W=c.shape[:2]
    sh=cv2.imread(base+'_s.png',-1) if os.path.exists(base+'_s.png') else None
    if sh is None: gw,gh=W//SSF(W,H,base),H//SSF(W,H,base)
    else: gh,gw=sh.shape[:2]
    S=W//gw
    al=c[...,3]/255; rgb=c[...,:3]; pm=np.dstack([rgb*al[...,None],al]); s=cv2.resize(pm,(gw,gh),interpolation=cv2.INTER_AREA); a=s[...,3]; col=s[...,:3]/np.maximum(a,1e-3)[...,None]
    solid=a>.5
    # ink: where the part or the surface direction changes sharply
    ia=i[...,3]>127; idd=i[...,0]; nr=i[...,1:3]     # b=object random, g=normal z, r=normal x
    def edge(x,y):
        k=max(1,S//2); e=np.zeros(ia.shape,bool); e2=np.zeros(ia.shape,bool)
        a2=np.roll(np.roll(ia,-y*k,0),-x*k,1); both=ia&a2
        d=np.abs(np.roll(np.roll(idd,-y*k,0),-x*k,1)-idd)>1.5; n=np.abs(np.roll(np.roll(nr,-y*k,0),-x*k,1)-nr).sum(2)
        return both&d&(n>14), both&~d&(n>95)
    E=np.zeros(ia.shape,np.float32); E2=E.copy()
    for x,y in((1,0),(0,1)): p,q=edge(x,y); E=np.maximum(E,p); E2=np.maximum(E2,q)
    e=cv2.resize(E,(gw,gh),interpolation=cv2.INTER_AREA); e2=cv2.resize(E2,(gw,gh),interpolation=cv2.INTER_AREA)
    # painterly lift: warm lights, cooler plum shadows
    lc=(col/255).clip(0,1)**2.2*np.array([1.17,1.0,.955]); col=lc.clip(0,1)**(1/2.2)*255        # neutral daylight, no yellow film
    L=cv2.cvtColor((col/255).clip(0,1).astype(np.float32),cv2.COLOR_BGR2LAB); l=L[...,0]; L[...,0]=np.clip((l-50)*1.1+53,3,98);  L[...,1]+=np.clip((45-l)/45,0,1)*4; L[...,1:]*=1.08
    L[...,0]*=1-np.clip(e*1.5,0,1)*.42; L[...,0]*=1-np.clip(e2*1.5,0,1)*.2
    X=L[solid]; km=KMeans(min(colors,len(X)),n_init=2,random_state=1).fit(X*[.9,1.3,1.3]); pal=km.cluster_centers_/[.9,1.3,1.3]; Q=np.zeros_like(L); Q[solid]=pal[km.labels_]
    med=np.dstack([cv2.medianBlur(Q[...,k].astype(np.float32),3) for k in range(3)]); lab=np.full(solid.shape,-1); lab[solid]=km.labels_
    same=sum((np.roll(np.roll(lab,dy,0),dx,1)==lab).astype(int) for dy,dx in((0,1),(0,-1),(1,0),(-1,0))); ins=cv2.erode(solid.astype(np.uint8),np.ones((3,3)))>0; f=(same==0)&ins&(np.linalg.norm(Q-med,axis=2)<13); Q[f]=med[f]
    out=(cv2.cvtColor(Q.astype(np.float32),cv2.COLOR_LAB2BGR).clip(0,1)*255)
    # outline: one grid pixel inside the edge, tinted by the piece's own colour
    rim=solid&~(cv2.erode(solid.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)),borderValue=0)>0); out[rim]=out[rim]*.30+np.array(ink[::-1])*.5
    A=np.where(solid,255,0).astype(np.float32)
    if sh is not None:
        sa=sh[...,3].astype(np.float32)/255; sa=cv2.GaussianBlur(sa,(0,0),1.2); st=np.round(sa*7)/7*.5; st[st<.06]=0; m=~solid; out[m]=np.array([22,30,52]); A[m]=st[m]*255
    r=np.dstack([out,A]).clip(0,255).round().astype(np.uint8); ys,xs=np.where(r[...,3]>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; my,mx=np.where(solid)
    return r[y0:y1,x0:x1],dict(w=int(x1-x0),h=int(y1-y0),ox=int(mx.min()-x0),oy=int(my.min()-y0),mw=int(mx.max()-mx.min()+1),mh=int(my.max()-my.min()+1))
def SSF(W,H,b): return SS
SS=3
if __name__=='__main__':
    src,dst=sys.argv[1:3]; SS=int(sys.argv[3]) if len(sys.argv)>3 else 3; os.makedirs(dst,exist_ok=True); from concurrent.futures import ThreadPoolExecutor as T; import functools
    def one(p):
        b=p[:-6]; r,m=sprite(b); n=os.path.basename(b); cv2.imwrite(f'{dst}/{n}.png',cv2.resize(r,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST)); return n,m
    ps=[p for p in sorted(glob.glob(src+'/*_c.png')) if os.path.exists(p[:-6]+'_i.png')]
    with T(3) as ex: M=dict(ex.map(one,ps))
    json.dump(M,open(dst+'/meta.json','w'))
