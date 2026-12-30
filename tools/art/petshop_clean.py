"""The owner's pet shop drawing kept line for line; only its shading, colours and ink are brought to the game's look."""
import cv2,numpy as np,sys
def clean(a,ink=1.):
    a=cv2.resize(a,(2508,1403)) if a.shape[1]!=2508 else a; f=a.copy()
    for _ in range(3): f=cv2.bilateralFilter(f,11,20,9)                                # blotches go, shapes and big shadows stay
    rm=np.zeros(a.shape[:2],np.float32); cv2.ellipse(rm,(int(897*1.4955),int(745*1.4955)),(int(398*1.4955),int(121*1.4955)),0,0,360,1,-1); rm=cv2.GaussianBlur(rm,(0,0),2)[...,None]*.75; rm=np.maximum(rm,.14); f=f*(1-rm)+a.astype(np.float32)*rm; f=f.astype(np.float32)
    hsv=cv2.cvtColor(f/255,cv2.COLOR_BGR2HSV); h,s,v=[hsv[...,i] for i in range(3)]
    def band(c,w,e=10): d=np.abs((h-c+180)%360-180); return np.clip((w+e-d)/e,0,1)
    wall=band(44,9,8)*np.clip((v-.62)/.2,0,1)*np.clip((s-.16)/.15,0,1)
    wood=band(22,12,8)*np.clip((s-.35)/.2,0,1)*(1-wall)
    dg=band(130,32,14)*np.clip((s-.25)/.2,0,1); lg=band(88,20,10)*np.clip((s-.3)/.2,0,1)*(1-dg); pink=band(352,14,8)*np.clip((s-.2)/.15,0,1)*(1-wood)
    ns=s*(1-.34*wall)*(1-.20*wood)*(1-.38*dg)*(1-.26*lg)*(1-.18*pink)
    nv=v**(1-.30*wood)*1; nv=nv**(1-.34*dg)*1; nv=nv**(1-.18*lg); nv=nv**(1-.10*pink); nh=h-4*wall+2*wood+6*lg*0-14*dg
    c=cv2.cvtColor(np.dstack([nh%360,ns.clip(0,1),nv.clip(0,1)]).astype(np.float32),cv2.COLOR_HSV2BGR)*255
    X=lambda q:np.int32(np.array(q,float)*2508/1677); wm=np.zeros(h.shape,np.uint8); cv2.fillPoly(wm,[X([(431,10),(1262,10),(1677,0),(1677,560),(1262,560),(1262,542),(431,542)])],1); w_=(wm*wall*np.clip((v-.8)/.1,0,1))[...,None]; w_=cv2.GaussianBlur(cv2.erode(w_,np.ones((3,3))),(0,0),1.)[...,None]
    base=cv2.GaussianBlur(c*w_,(0,0),40)/np.maximum(cv2.GaussianBlur(w_,(0,0),40)[...,None],.02); lum=base.mean(2,keepdims=True); tgt=np.array([196,226,244],np.float32)*np.clip(lum/222,.86,1.03); c=c*(1-w_*.85)+tgt*w_*.85
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); bh=cv2.morphologyEx(cv2.GaussianBlur(g,(0,0),.8),cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))).astype(np.float32)
    dark=np.clip((96-g.astype(np.float32))/50,0,1); m=np.clip((bh-26)/30,0,1)*dark; n,l,st,_=cv2.connectedComponentsWithStats((m>.35).astype(np.uint8)); keep=np.isin(l,1+np.where((st[1:,2]+st[1:,3]>70))[0]); m*=cv2.dilate(keep.astype(np.uint8),np.ones((3,3)))
    st=(m>.45).astype(np.uint8); br=np.zeros_like(st)                                  # a broken line is carried on across its own gaps
    for an in np.arange(0,180,7.5):
        def ker(n): q=np.zeros((n,n),np.uint8); c_=n//2; d=(np.cos(np.radians(an))*c_,np.sin(np.radians(an))*c_); cv2.line(q,(round(c_-d[0]),round(c_-d[1])),(round(c_+d[0]),round(c_+d[1])),1,1); return q
        o=cv2.morphologyEx(st,cv2.MORPH_OPEN,ker(23)); br|=cv2.morphologyEx(o,cv2.MORPH_CLOSE,ker(45))
    br=br*(cv2.dilate(rm[...,0],np.ones((3,3)))<.2); m=np.maximum(m,cv2.GaussianBlur(br.astype(np.float32),(0,0),.8)*.8)
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); m=cv2.GaussianBlur(m,(0,0),.7)*ink
    m=np.clip(m*1.15,0,1)[...,None]; return (c*(1-m)+np.array([26,38,66],np.float32)*m).clip(0,255)
if __name__=='__main__':
    P='/Users/ishani/Desktop/Projects/potted/'; a=cv2.imread(P+'assets/homes/petshop.webp'); r=clean(a).astype(np.uint8); cv2.imwrite('c1.png',r)
    cv2.imwrite('c1v.png',np.vstack([cv2.resize(r,(1677,938)),np.hstack([a[600:1200,1150:1988],r[600:1200,1150:1989]])]))
