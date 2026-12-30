"""rug fringes came out in shadow brown: give them their cream cotton back, with the strands drawn in. fringe.py ASSETS_FURN_DIR"""
import sys,glob,numpy as np,cv2
from PIL import Image
D=sys.argv[1]
for f in sorted(glob.glob(D+'/*_rug_r*.webp')):
    im=np.array(Image.open(f).convert('RGBA')).astype(np.float32); rgb=im[...,:3]; a=im[...,3]; v=int(f[-6]); s=a>200
    lum=rgb.mean(2); spread=rgb.max(2)-rgb.min(2); m=(s&(lum>50)&(lum<118)&(spread<62)&(rgb[...,0]>=rgb[...,1]-2)&(rgb[...,1]>=rgb[...,2]-2)).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m,8); k=np.zeros_like(m); ys,xs=np.where(s); x0,x1=xs.min(),xs.max()
    for i in range(1,n):
        if st[i,4]>140: k[l==i]=1
    k=cv2.dilate(k,np.ones((3,3),np.uint8))&s&(lum>45); w=cv2.GaussianBlur(k.astype(np.float32),(0,0),.7); w=np.where(k>0,np.maximum(w,.85),0)[...,None]
    cream=np.array([236,219,184.]); H,W=a.shape; y,x=np.mgrid[0:H,0:W]
    if v in(0,4): band=((y%8)<2.0); cream=np.where(band[...,None],np.array([176,142,98.]),cream)
    rgb[:]=rgb*(1-w)+cream*w; Image.fromarray(im.round().clip(0,255).astype(np.uint8)).save(f,quality=92,method=4,exact=True); print(f.split('/')[-1],int(k.sum()),end=' ')
