"""Trace the game's own pet drawings as they are: read the original pixel grid, then redraw each colour area with a smooth edge.
Same pose, face and markings; only the pixel steps go. trace.py OUT files..."""
import cv2,numpy as np,glob,os,sys
from concurrent.futures import ProcessPoolExecutor as T
def period(im,lo=2.6,hi=20.5):
    """the size of one drawn pixel: the step at which edges line up, both ways, checked by how little is lost when redrawn on that grid"""
    a=np.dstack([im[...,:3]*(im[...,3:]/255.),im[...,3]]).astype(np.float32); H,W=a.shape[:2]; best=(1e9,0,0,0); gx=np.abs(np.diff(a,axis=1)).sum((0,2)); gy=np.abs(np.diff(a,axis=0)).sum((1,2)); c=[]
    for p in np.arange(lo,hi,.05):
        s=0; o_=[]
        for g in(gx,gy):
            n=int(len(g)/p)-1; k=[g[np.clip(np.round(o+np.arange(n)*p).astype(int),0,len(g)-1)].mean() for o in np.arange(0,p,.5)]; s+=max(k)/g.mean()*(1-1/p)**0; o_.append(np.argmax(k)*.5)
        c.append(((s/2-1)/(p-1)**.5 if p>1 else 0,p,*o_))
    return max(c)
def epx(l):
    P=np.pad(l,1,mode='edge'); A,B,C,D,E=P[:-2,1:-1],P[1:-1,2:],P[1:-1,:-2],P[2:,1:-1],l; o=np.repeat(np.repeat(l,2,0),2,1)
    o[::2,::2]=np.where((C==A)&(C!=D)&(A!=B),A,E); o[::2,1::2]=np.where((A==B)&(A!=C)&(B!=D),B,E); o[1::2,::2]=np.where((D==C)&(D!=B)&(C!=A),C,E); o[1::2,1::2]=np.where((B==D)&(B!=A)&(D!=C),D,E); return o
def trace(f,K=26,px=6,sig=.62,ink=(24,34,58)):
    im=cv2.imread(f,-1); im=cv2.copyMakeBorder(im,24,24,24,24,cv2.BORDER_CONSTANT,value=(0,0,0,0)); sc,p,ox,oy=period(im,*((8,20.5) if '/pets/' in f else (3.6,8.2))); H,W=im.shape[:2]; ox=(ox+1)%p; oy=(oy+1)%p
    xs=ox+p*np.arange(-1,int(W/p)+1); ys=oy+p*np.arange(-1,int(H/p)+1); r=max(1,int(p*.28)); G=np.zeros((len(ys),len(xs),4),np.float32)
    for j,y in enumerate(ys):
        for i,x in enumerate(xs):
            u,v=int(round(x+p/2)),int(round(y+p/2))
            if u+r<0 or v+r<0 or u-r>=W or v-r>=H: continue
            q=im[max(0,v-r):v+r+1,max(0,u-r):u+r+1].reshape(-1,4)
            if len(q): G[j,i]=np.median(q,0)
    op=G[...,3]>127; lab=cv2.cvtColor((G[None,op][...,:3]/255).astype(np.float32),cv2.COLOR_BGR2LAB)[0]; cv2.setRNGSeed(2)
    k=min(K,len(np.unique(lab.round(),axis=0))); _,l,cen=cv2.kmeans(lab,k,None,(3,60,.2),4,cv2.KMEANS_PP_CENTERS); L=np.zeros(op.shape,np.int32); L[op]=l[:,0]+1; g=epx(epx(L)); s=px/4*1.0
    N=k+1; out=np.zeros((g.shape[0]*px//2,g.shape[1]*px//2,3),np.float32); sz=(out.shape[1],out.shape[0]); best=np.full(sz[::-1],-1.,np.float32); idx=np.zeros(sz[::-1],np.int32)
    lum=np.r_[60,cen[:,0]]; cnt=np.bincount(L.ravel(),minlength=N)/op.sum(); sig2=sig*px*2
    for c in range(N):
        m=cv2.GaussianBlur(cv2.resize((g==c).astype(np.float32),sz,interpolation=cv2.INTER_LINEAR),(0,0),sig2*.5); w=1.0+(.42 if c and cnt[c]<.035 else 0)+(.10 if c and lum[c]<26 else 0); m*=w; b=m>best; best[b]=m[b]; idx[b]=c
    col=cv2.cvtColor(np.vstack([[[30,0,0]],cen]).astype(np.float32)[None],cv2.COLOR_LAB2BGR)[0]*255; dk=(lum<22); dk[0]=False
    img=col[idx]; al=(idx>0).astype(np.float32)
    S=2; o=cv2.resize(np.dstack([img*al[...,None],al]),(sz[0]//S,sz[1]//S),interpolation=cv2.INTER_AREA); A=o[...,3]; o=np.dstack([o[...,:3]/np.maximum(A,1e-3)[...,None],A*255]).clip(0,255).round().astype(np.uint8)
    y,x=np.where(A>.05); return o[y.min():y.max()+1,x.min():x.max()+1],p,(round(sc,2),k)
def job(a): f,o=a; r,p,i=trace(f); cv2.imwrite(f'{o}/{os.path.basename(f)}',r); return os.path.basename(f),r.shape,round(float(p),2),i
if __name__=='__main__':
    cv2.setNumThreads(1); o=sys.argv[1]; os.makedirs(o,exist_ok=True)
    with T(4) as ex: [print(*r,flush=True) for r in ex.map(job,[(f,o) for f in sys.argv[2:]])]
