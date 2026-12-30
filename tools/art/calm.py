"""Quieten a room picture so the furniture can stand in front of it: floor boards, stones and paper lose most of their line, big shapes keep theirs; then light falls from the windows and the corners rest."""
import cv2,numpy as np,sys,os
def calm(im,back=.71,k_floor=.42,k_wall=.55,light=1.0,pool=(.5,.80),tile=0):
    a=im[...,3:] if im.shape[2]==4 else None; f=im[...,:3].astype(np.float32)/255; h,w=f.shape[:2]; s=h/768
    base=cv2.bilateralFilter(f,0,.16,7*s) ; base=cv2.bilateralFilter(base,0,.12,9*s)
    med=cv2.medianBlur((f*255).astype(np.uint8),int(17*s)//2*2+1).astype(np.float32)/255          # what the surface would be with no line on it
    y=np.linspace(0,1,h)[:,None]; fl=np.clip((y-(back-.02))/.05,0,1)[...,None]
    k=k_wall*(1-fl)+k_floor*fl
    lum=lambda q:q@np.array([.114,.587,.299],np.float32)
    dark=np.clip((lum(med)-lum(f))/.30,0,1)[...,None]                                               # how much of a line this pixel is
    big=cv2.GaussianBlur((lum(f)<.24).astype(np.float32),(0,0),2.2*s)[...,None]                     # heavy outlines and iron keep more
    kk=np.clip(k+.30*np.clip(big*1.6,0,1),0,1)
    out=f+(med-f)*dark*(1-kk)
    fine=out-cv2.GaussianBlur(out,(0,0),2.4*s); out=out-fine*(1-kk)*.45                                # and the small texture settles down
    if tile:                                                                                           # a checked floor: the two tiles move toward each other
        fm=fl*np.ones((1,w,1),np.float32); mean=cv2.GaussianBlur(out*fm,(0,0),60*s)/np.maximum(cv2.GaussianBlur(fm,(0,0),60*s)[...,None],1e-3)
        out=out+(mean-out)*tile*fm*(1-np.clip(big*1.6,0,1))
    X=np.linspace(0,1,w)[None,:]; r=((X-pool[0])/.62)**2+((y-pool[1])/.75)**2
    g=np.exp(-r*1.15)[...,None]
    warm=np.array([.90,1.0,1.05],np.float32); cool=np.array([1.0,.955,.93],np.float32)
    L=(cool*.90)*(1-g)+(warm*1.055)*g; out=out*(1-light+light*L)
    m=lum(out)[...,None]; out=m+(out-m)*.93
    out=(out.clip(0,1)*255).round().astype(np.uint8); return np.dstack([out,a]) if a is not None else out
if __name__=='__main__':
    src,dst=sys.argv[1:3]; im=cv2.imread(src,-1); cv2.imwrite(dst,calm(im),[cv2.IMWRITE_WEBP_QUALITY,92])
