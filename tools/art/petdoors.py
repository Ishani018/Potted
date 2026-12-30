"""The pet shop, exactly as its artist drew it: the original picture traced with smooth lines and unchanged colours.
Open doors show the real rooms behind them (foster room, food pantry). petdoors.py ROOT CLOSED_TRACE FOSTER_PNG PANTRY_PNG OUTDIR"""
import cv2,numpy as np,sys
R,T,F,PN,O=sys.argv[1:6]; W,H=1677,938
a=cv2.imread(R+'/art_originals/petshop/shop_closed.png')[...,:3].astype(np.int16); b=cv2.imread(R+'/art_originals/petshop/shop_both_open.png')[...,:3].astype(np.int16)
base=cv2.imread(T); h,w=base.shape[:2]; k=w/W; cv2.imwrite(O+'/petshop.webp',base,[cv2.IMWRITE_WEBP_QUALITY,90])
d=(np.abs(a-b).sum(-1)>36).astype(np.uint8)
def opening(x0,x1,poly):
    """the doorway: where the artist's open and shut pictures differ, kept inside the jambs and above the beds"""
    m=np.zeros_like(d); m[:700,x0:x1]=d[:700,x0:x1]; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m=np.zeros_like(d); cv2.drawContours(m,[cv2.convexHull(max(c,key=cv2.contourArea))],-1,1,-1); q=np.zeros_like(d); cv2.fillPoly(q,[np.array(poly,np.int32)],1); m&=q; y,x=np.where(m); return m,(x.min(),y.min(),np.ptp(x)+1,np.ptp(y)+1)
def door(name,x0,x1,poly,src,cx,y0,y1,HH=768):
    m,(x,y,ww,hh)=opening(x0,x1,poly); s=cv2.imread(src)[...,:3]; sc=s.shape[0]/HH; cy0,cy1=y0*sc,y1*sc; cw=(cy1-cy0)*ww/hh; c=cx*sc; s=s[int(cy0):int(cy1),int(c-cw/2):int(c+cw/2)]
    X,Y,X1,Y1=[int(round(v*k)) for v in(x,y,x+ww,y+hh)]; s=cv2.resize(s,(X1-X,Y1-Y),interpolation=cv2.INTER_AREA).astype(np.float32)
    M=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR),(0,0),2.2); M=np.clip((M-.5)*4+.5,0,1); im=base.astype(np.float32); g=im.copy(); g[Y:Y1,X:X1]=s
    inside=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5)/k; sh=np.exp(-inside/9)*.55; ink=np.clip(2.6-inside,0,1); g=g*(1-sh[...,None])+np.array([14,22,40])*sh[...,None]; g=g*(1-ink[...,None])+np.array([12,24,28])*ink[...,None]; im=im*(1-M[...,None])+g*M[...,None]
    cv2.imwrite(f'{O}/petshop_{name}.webp',im.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]); return im
door('foster',1290,1440,[(1302,0),(1422,0),(1422,583),(1302,561)],F,742,140,740); door('food',1500,1677,[(1512,0),(1664,0),(1664,682),(1590,640),(1512,591)],PN,1128+196,70,765,780)
