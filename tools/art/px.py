"""Redraw a scene as true pixel art: regrade, flatten, trace onto a 3px grid with a small palette."""
import sys, numpy as np, cv2
from sklearn.cluster import MiniBatchKMeans
def load(p): 
    im=cv2.imread(p,cv2.IMREAD_COLOR); return im
def regrade(bgr, cast=0.6, sat=1.12, lift=1.0, target=(2,7), mask=None):
    lab=cv2.cvtColor(bgr.astype(np.float32)/255,cv2.COLOR_BGR2LAB)
    L,a,b=lab[...,0],lab[...,1],lab[...,2]
    # measure the cast on mid tones only
    m=(L>25)&(L<92)
    ma,mb=np.median(a[m]),np.median(b[m])
    # remove cast less in deep shadow, so wood stays wood
    w=np.clip(L/60,0.35,1)
    a2=a-(ma-target[0])*cast*w; b2=b-(mb-target[1])*cast*w
    a2*=sat;b2*=sat
    # tone: stretch and lift mid tones
    lo,hi=np.percentile(L,0.5),np.percentile(L,99.5)
    n=np.clip((L-lo)/(hi-lo),0,1); n=n**(1/lift); L2=4+n*93
    out=cv2.cvtColor(np.dstack([L2,a2,b2]).astype(np.float32),cv2.COLOR_LAB2BGR)
    return (np.clip(out,0,1)*255).astype(np.uint8)
def pixelate(bgr, grid=3, colors=72, flat=(9,28)):
    h,w=bgr.shape[:2]; gw,gh=round(w/grid),round(h/grid)
    f=cv2.pyrMeanShiftFiltering(bgr,flat[0],flat[1],maxLevel=1)
    s=cv2.resize(f,(gw,gh),interpolation=cv2.INTER_AREA)
    # keep dark outlines: blend toward the local minimum where there is a strong dark line
    k=np.ones((grid,grid),np.uint8); mn=cv2.resize(cv2.erode(f,k),(gw,gh),interpolation=cv2.INTER_AREA)
    gl=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY).astype(int)-cv2.cvtColor(mn,cv2.COLOR_BGR2GRAY)
    t=np.clip((gl-14)/40,0,.65)[...,None]; s=(s*(1-t)+mn*t).astype(np.uint8)
    # sharpen a touch so forms stay crisp
    s=np.clip(cv2.addWeighted(s,1.35,cv2.GaussianBlur(s,(0,0),1.1),-.35,0),0,255).astype(np.uint8)
    lab=cv2.cvtColor(s.astype(np.float32)/255,cv2.COLOR_BGR2LAB); X=lab.reshape(-1,3)*[0.8,1.25,1.25]
    km=MiniBatchKMeans(colors,random_state=3,n_init=4,batch_size=8192).fit(X)
    lb=km.labels_.reshape(gh,gw)
    # drop lone pixels: replace by the most common neighbour
    for _ in range(2):
        nb=np.stack([np.roll(np.roll(lb,dy,0),dx,1) for dy,dx in((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1))])
        lone=(nb==lb).sum(0)==0
        srt=np.sort(nb,0); med=srt[4]; lb=np.where(lone,med,lb)
    pal=km.cluster_centers_/[0.8,1.25,1.25]
    out=cv2.cvtColor(pal[lb].astype(np.float32),cv2.COLOR_LAB2BGR); out=(np.clip(out,0,1)*255).round().astype(np.uint8)
    return out
def up(s,k=3): return cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_NEAREST)
def pixelate2(bgr, gw=836, colors=96, flat=(4,12), sharp=.5, line=.0):
    """softer trace: area sampled, palette snapped, speckles removed; thin boards and outlines survive"""
    h,w=bgr.shape[:2]; gh=round(gw*h/w)
    f=cv2.bilateralFilter(bgr,7,22,5); f=cv2.pyrMeanShiftFiltering(f,flat[0],flat[1],maxLevel=0)
    s=cv2.resize(f,(gw,gh),interpolation=cv2.INTER_AREA)
    s=np.clip(s+sharp*(s.astype(np.float32)-cv2.GaussianBlur(s,(0,0),1.0)),0,255).astype(np.uint8)
    lab=cv2.cvtColor(s.astype(np.float32)/255,cv2.COLOR_BGR2LAB); sc=np.array([0.9,1.3,1.3]); X=lab.reshape(-1,3)*sc
    km=MiniBatchKMeans(colors,random_state=3,n_init=3,batch_size=8192).fit(X); pal=km.cluster_centers_/sc
    lb=km.labels_.reshape(gh,gw)
    img=pal[lb].astype(np.float32)
    # a lone pixel that is close in tone to its neighbours joins them; real highlights stay
    med=np.dstack([cv2.medianBlur(img[...,i],3) for i in range(3)])
    same=sum((np.roll(np.roll(lb,dy,0),dx,1)==lb).astype(int) for dy,dx in((0,1),(0,-1),(1,0),(-1,0)))
    d=np.linalg.norm(img-med,axis=2); fix=(same==0)&(d<16); img[fix]=med[fix]
    out=cv2.cvtColor(img,cv2.COLOR_LAB2BGR); return (np.clip(out,0,1)*255).round().astype(np.uint8)
def paint(bgr):
    """clean cel version at full size: flat tone areas, no grain or glow"""
    f=cv2.bilateralFilter(bgr,9,28,7); return cv2.pyrMeanShiftFiltering(f,5,12,maxLevel=0)
