"""hold.py: the 'holding a bouquet' pose without its own blossoms, so the game can put in the flowers and the bow the player really used.
The painted blossoms (big, bright, not leaf green) are lifted out of the bunch and the greenery beside them is painted in."""
import cv2,numpy as np,glob,sys
P='/Users/ishani/Desktop/Projects/potted/assets/'
F=dict(ben=(.68,.375,.655,.505),clara=(.70,.37,.69,.475),finn=(.715,.43,.68,.525),iris=(.665,.42,.635,.535),maemae=(.705,.39,.69,.52),marisol=(.725,.36,.70,.465),nori=(.69,.41,.685,.515),posy=(.715,.47,.70,.555),theo=(.67,.375,.625,.495),walt=(.67,.40,.595,.525))
L0=dict(ben=.565,clara=.575,finn=.60,iris=.55,maemae=.585,marisol=.60,nori=.575,posy=.59,theo=.557,walt=.525)   # where the cheek ends and the bunch begins
def leafy(n):      # the leaves and tiny white flowers of a bunch: patches to plant with
    im=cv2.imread(f'{P}customers/poses/{n}_hold.png',-1); H,W=im.shape[:2]; h=cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2HSV).astype(int); fx,fy=F[n][:2]; yy,xx=np.mgrid[:H,:W]
    r=(((xx/W-fx)/.16)**2+((yy/H-fy)/.085)**2<1)&(im[...,3]>250); g=(h[...,0]>20)&(h[...,0]<60)&(h[...,1]>60); dark=h[...,2]<75; white=(h[...,1]<75)&(h[...,2]>150); return im[...,:3],r&(g&(h[...,2]<175)|dark|white)
D=[leafy(n) for n in('marisol','posy','walt','ben')]
def one(n):
    im=cv2.imread(f'{P}customers/poses/{n}_hold.png',-1); H,W=im.shape[:2]; fx,fy,bx,by=F[n]; yy,xx=np.mgrid[:H,:W]; c=im[...,:3]; h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(int)
    reg=(((xx/W-fx)/.165)**2+((yy/H-fy)/.092)**2<1)&(im[...,3]>200)&(xx>L0[n]*W+(yy/H-fy)*-.25*W)
    if n in('theo','walt'): reg|=(h[...,0]>17)&(h[...,0]<30)&(h[...,1]>150)&(h[...,2]>150)&(((xx/W-fx)/.2)**2+((yy/H-fy)/.092)**2<1)
    # not the paper bag: its upper edge runs down to the right
    m=(reg&~((h[...,0]>24)&(h[...,0]<85)&(h[...,2]<170))&(h[...,2]>105)).astype(np.uint8); m|=(reg&(h[...,0]<22)&(h[...,1]>110)&(h[...,2]>45)).astype(np.uint8)*(n in('theo','walt'))
    paper=(np.abs(cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(int)-cv2.cvtColor(np.uint8([[[96,160,224]]]),cv2.COLOR_BGR2LAB)[0,0].astype(int)).max(2)<22); pb=cv2.morphologyEx(paper.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))); k,l,s,_=cv2.connectedComponentsWithStats(pb); bag=np.zeros_like(pb)
    for i in range(1,k):
        if s[i,1]+s[i,3]>(by+.02)*H: bag[l==i]=1
    bag=cv2.dilate(bag,np.ones((5,5)))
    m=cv2.morphologyEx(m&(1-bag),cv2.MORPH_OPEN,cv2.getStructuringElement(2,(5,5))); k,l,s,_=cv2.connectedComponentsWithStats(m); g=np.zeros_like(m)
    for i in range(1,k):
        if s[i,4]>35: g[l==i]=1
    g=cv2.dilate(g,cv2.getStructuringElement(2,(9,9)))&reg.astype(np.uint8)&(1-bag)
    out=c.copy(); out[g>0]=(24,46,44); hy,hx=np.where(g>0); rng=np.random.default_rng(4); left=g>0
    P_=[(d,*np.where(o)) for d,o in D]
    for _ in range(1500):
        if not len(hy): break
        i=rng.integers(len(hy)); q=rng.integers(len(D)); d,ys,xs=P_[q]; ok=D[q][1]; j=rng.integers(len(ys)); r=int(rng.integers(5,10)); a,b,u,v=hy[i],hx[i],ys[j],xs[j]
        if min(a,b,u,v)<r or max(a,u)+r>=H or max(b,v)+r>=W: continue
        y,x=np.mgrid[-r:r+1,-r:r+1]; w=((x*x+y*y)<=r*r)&ok[u-r:u+r+1,v-r:v+r+1]&(g[a-r:a+r+1,b-r:b+r+1]>0); out[a-r:a+r+1,b-r:b+r+1][w]=d[u-r:u+r+1,v-r:v+r+1][w]
    # the painted bow comes off the bag
    lab=cv2.cvtColor(c,cv2.COLOR_BGR2LAB).astype(int); kx,ky=int(bx*W),int(by*H); ref=np.median(lab[ky-4:ky+5,kx-14:kx+15].reshape(-1,3),0); BX=dict(marisol=(.64,.762),nori=(.638,.758)).get(n,(0,1)); near=(((xx>BX[0]*W)&(xx<BX[1]*W))|(yy<(by+.012)*H))&(((xx-kx)/(.135*W))**2+((yy-ky-.03*H)/(.095*H))**2<1); mb=(near&(np.abs(lab[...,1:]-ref[1:]).max(2)<17)&(np.abs(lab[...,0]-ref[0])<85)).astype(np.uint8); mb=cv2.morphologyEx(mb,cv2.MORPH_CLOSE,np.ones((5,5))); k,l,s,_=cv2.connectedComponentsWithStats(mb); q=np.zeros_like(mb)
    for i in range(1,k):
        if s[i,4]>40: q[l==i]=1
    q=cv2.dilate(q,cv2.getStructuringElement(2,(7,7)))&near.astype(np.uint8)&(1-g); skin=0; src=((cv2.erode(pb*(bag>0).astype(np.uint8),np.ones((5,5)))>0)&(q==0)&(g==0)&(np.abs(xx/W-bx)<.2)&(np.abs(lab-np.median(lab[(pb>0)&(bag>0)],0)).max(2)<16)).astype(np.uint8)
    _,lb=cv2.distanceTransformWithLabels(1-src,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ty,tx=np.where(src>0); mp=np.zeros((lb.max()+1,3),np.float32); mp[lb[ty,tx]]=c[ty,tx]; fl=cv2.GaussianBlur(mp[lb],(0,0),4); e=cv2.GaussianBlur(q.astype(np.float32),(0,0),.8)[...,None]*(q[...,None]>0); out=(out*(1-e)+fl*e).astype(np.uint8)
    o=im.copy(); o[...,:3]=out; cv2.imwrite(f'{P}customers/poses/{n}_bunch.png',o); return o
def over(b,path,cx,cy,d,rot=0):
    f=cv2.imread(path,-1); k=d/max(f.shape[:2]); f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); h,w=f.shape[:2]; R=cv2.getRotationMatrix2D((w/2,h/2),rot,1); f=cv2.warpAffine(f,R,(w,h)); x,y=int(cx-w/2),int(cy-h/2); a=f[...,3:]/255.; q=b[y:y+h,x:x+w]; q[...,:3]=q[...,:3]*(1-a)+f[...,:3]*a
if __name__=='__main__':
    import re; o=[]; blo=open('/Users/ishani/Desktop/Projects/potted/src/engine/flowers.js').read(); src=open(P+'../src/engine/assets.js').read(); T=lambda k:P+re.search(r"\b"+k+r"\w*: require\('(?:\.\./)+assets/([^']+)'",blo[blo.index('BLOOM = {'):]).group(1); B=lambda c:P+re.search(r"\b"+c+r": \[require\('../../assets/([^']+)'",src[src.index('BOW_IMAGES'):]).group(1)
    mix=[('rose','daisy','rose','red'),('daisy','poppy','daisy','cream'),('peony','rose','marigold','green'),('hydr','hydr','hydr','pink'),('marigold','rose','peony','pinkfloral')]
    for i,n in enumerate(F):
        b=one(n); bare=b.copy(); H,W=b.shape[:2]; fx,fy,bx,by=F[n]; q=mix[i%5]
        for k,dx,dy,r in((0,-.066,.0,14),(2,.082,.006,-14),(1,.008,.014,0)): over(b,T(q[k]),(fx+dx)*W,(fy+dy)*H,.195*W,r)
        over(b,B(q[3]),bx*W,(by+.028)*H,.21*W)
        for z in(bare,b): a=z[...,3:]/255.; o.append((z[...,:3]*a+np.array([190,215,235])*(1-a)).astype('uint8')[int(H*.15):int(H*.75),int(W*.2):])
    cv2.imwrite('/private/tmp/claude-501/s/121676348360/scratchpad/ph.png',np.vstack([np.hstack(o[j:j+7]) if len(o[j:j+7])==7 else np.hstack(o[j:]+[o[0]*0]*(7-len(o[j:]))) for j in range(0,20,7)]))
