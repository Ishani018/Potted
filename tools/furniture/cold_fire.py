"""The same fireplaces with the fire out: the flames become dark hearth, the glowing logs plain wood."""
import cv2,numpy as np
D='/Users/ishani/Desktop/Projects/potted/assets/furn/'
for c in('red','green','cream','purple'):
    a=cv2.imread(D+c+'_fireplace_r0.webp',-1); H=a.shape[0]; b=a[...,:3].astype(np.float32); y,x=np.mgrid[:H,:a.shape[1]]
    up=(x>140)&(x<272)&(y>H-160)&(y<H-98); mid=(x>125)&(x<290)&(y>=H-98)&(y<H-62)
    dark=b[H-150:H-140,150:160].reshape(-1,3).mean(0); hot=(b[...,2]>120)&(b[...,2]-b[...,0]>62)
    b[up]=dark
    lum=(b.max(2)/255.)[...,None]; wood=np.array([38,58,100],np.float32)*(.62+.38*lum); wood=np.where((((y-H)//9)%2==0)[...,None],wood,wood*.86); m=cv2.GaussianBlur((mid&hot).astype(np.float32),(0,0),.8)[...,None]
    b=b*(1-m)+wood*m; a[...,:3]=b.clip(0,255); cv2.imwrite(D+c+'_fireplace_cold.webp',a,[cv2.IMWRITE_WEBP_QUALITY,90])
