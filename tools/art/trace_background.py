"""Trace a pixel background by hand-like strokes: every edge is followed along its own direction, so stair-steps become clean lines; layout, objects and colours stay the artist's.
bg.py in out [drawn pixel size=2]"""
import cv2,numpy as np,sys
cv2.setNumThreads(3)
def flow(L,s1,s2):                                # direction of the line at each point
    gx=cv2.Scharr(L,cv2.CV_32F,1,0); gy=cv2.Scharr(L,cv2.CV_32F,0,1); g=lambda a:cv2.GaussianBlur(a,(0,0),s2); a,b,c=g(gx*gx),g(gx*gy),g(gy*gy); th=.5*np.arctan2(2*b,a-c)+np.pi/2; co=np.sqrt((a-c)**2+4*b*b)/(a+c+1e-3); return np.cos(th),np.sin(th),co
def along(I,tx,ty,n,h,w):                       # average along the line, following its bends
    H,W=I.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); out=I.copy(); ws=np.ones((H,W,1),np.float32)
    for sg in(1,-1):
        x,y=X.copy(),Y.copy(); px,py=tx*sg,ty*sg; dx,dy=px,py
        for i in range(1,n+1):
            x+=dx*h; y+=dy*h; s=cv2.remap(I,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=(np.exp(-(i*h)**2/(2*w*w))*np.exp(-((s-I)**2).sum(-1)/(2*46**2)))[...,None].astype(np.float32); out+=s*k; ws+=k
            nx=cv2.remap(tx,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ny=cv2.remap(ty,x,y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); f=np.where(nx*dx+ny*dy<0,-1,1).astype(np.float32); dx,dy=nx*f,ny*f
    return out/ws
def shock(I,s,k,n):                               # crisp the edges again
    for _ in range(n):
        g=cv2.GaussianBlur(I,(0,0),s); l=cv2.GaussianBlur(g.mean(-1),(0,0),s*.6); lap=cv2.Laplacian(l,cv2.CV_32F,ksize=5); e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)); t=np.clip(lap/6,-1,1)[...,None]; I=I*(1-abs(t)*k)+(cv2.erode(I,e)*(t>0)+cv2.dilate(I,e)*(t<=0))*abs(t)*k
    return I
def tr(f,o,p=2.):
    im=cv2.imread(f)[...,:3]; H,W=im.shape[:2]; nat=cv2.resize(im,(round(W/p),round(H/p)),interpolation=cv2.INTER_AREA); OW=2732; q=OW/nat.shape[1]; OH=round(H*OW/W)
    B=cv2.resize(nat,(OW,OH),interpolation=cv2.INTER_CUBIC).astype(np.float32); I=cv2.GaussianBlur(B,(0,0),q*.34)
    L=cv2.GaussianBlur(I.mean(-1),(0,0),q*.25); tx,ty,co=flow(L,0,q*.8); I=along(I,tx,ty,5,q*.4,q*.95); I=shock(I,q*.36,.34,2)
    # small sparkling things (petals, bulbs, far cobbles) keep the artist's own dabs; long clean edges take the traced line
    soft=cv2.GaussianBlur(B,(0,0),q*.40); g=cv2.GaussianBlur(co,(0,0),q*1.2); k=np.clip((g-.45)/.4,0,1)[...,None]; I=I*(.45+.55*k)+soft*(.55-.55*k)
    d=I-cv2.GaussianBlur(I,(0,0),q*.5); I=I+d*.55
    # exactly the original colours and light
    I+=cv2.GaussianBlur(B,(0,0),q*2.2)-cv2.GaussianBlur(I,(0,0),q*2.2); cv2.imwrite(o,I.clip(0,255).astype(np.uint8)); print(f.split('/')[-1],OW,OH)
if __name__=='__main__': tr(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 2.)
