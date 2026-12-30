"""For the finer pet drawings: the inside stays the artist's own, stair-steps are ironed out along the lines, and the jagged outer line is redrawn smooth. soft.py OUT files..."""
import cv2,numpy as np,os,sys
from concurrent.futures import ProcessPoolExecutor as T
def soft(f,U=3,it=3):
    im=cv2.imread(f,-1); im=cv2.copyMakeBorder(im,12,12,12,12,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=(im[...,3]>127).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(a); keep=np.isin(l,[i for i in range(1,n) if s[i,4]>a.sum()*.02]); a=keep.astype(np.uint8); H,W=a.shape
    n,l,s,_=cv2.connectedComponentsWithStats(1-a); a[np.isin(l,[i for i in range(1,n) if s[i,4]<60])]=1      # pinholes
    rgb=im[...,:3].copy(); bad=(1-a).astype(np.uint8); far=cv2.inpaint(rgb,cv2.dilate(bad,None),3,cv2.INPAINT_TELEA) if False else rgb
    d,lab=cv2.distanceTransformWithLabels((1-cv2.erode(a,None)).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(cv2.erode(a,None)>0); lut=np.zeros((lab.max()+1,2),int); lut[lab[ys,xs]]=np.stack([ys,xs],1); q=lut[lab]; far=rgb[q[...,0],q[...,1]]
    size=max(np.ptp(ys),np.ptp(xs)); st=size/62.          # about one drawn step
    big=cv2.resize(far,(W*U,H*U),interpolation=cv2.INTER_CUBIC); k=max(3,int(st*U*.55)|1)
    for _ in range(it): big=cv2.medianBlur(big,k)
    A=cv2.GaussianBlur(cv2.resize(a.astype(np.float32),(W*U,H*U),interpolation=cv2.INTER_LINEAR),(0,0),st*U*.62); m=(A>.5).astype(np.uint8); din=cv2.distanceTransform(m,cv2.DIST_L2,5)
    w=st*U*.80; edge=(din<w)&(m>0); im8=big.astype(np.float32); lum=im8.mean(-1); ring=lum[(din>0)&(din<w*1.2)]; ink=np.array([24,32,52],np.float32)
    soft_=np.clip((w+1.2-din)/2.4,0,1)[...,None]; im8=im8*(1-soft_)+ink*soft_
    al=np.clip((A-.5)*st*U*1.5+.5,0,1); o=np.dstack([im8*al[...,None],al]); z=min(1.,460/size)/U*(1 if size>300 else 1); o=cv2.resize(o,(int(W*U*z),int(H*U*z)),interpolation=cv2.INTER_AREA); A=o[...,3]
    r=np.dstack([o[...,:3]/np.maximum(A,1e-3)[...,None],A*255]).clip(0,255).round().astype(np.uint8); y,x=np.where(A>.05); return r[y.min():y.max()+1,x.min():x.max()+1]
def job(a): f,o=a; r=soft(f); cv2.imwrite(f'{o}/{os.path.basename(f)}',r); return os.path.basename(f),r.shape
if __name__=='__main__':
    cv2.setNumThreads(1); os.makedirs(sys.argv[1],exist_ok=True)
    with T(4) as ex: r=list(ex.map(job,[(f,sys.argv[1]) for f in sys.argv[2:]])); print(len(r),r[:3])
