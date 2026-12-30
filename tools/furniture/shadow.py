"""softens the furniture's flat grey floor shadow and darkens it where the piece touches the floor. usage: shadow.py SRC_DIR DST_DIR"""
import cv2,numpy as np,sys,glob,os
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
src,dst=sys.argv[1:3]
def one(f):
    im=np.array(Image.open(f).convert('RGBA')).astype(np.float32); a=im[...,3]; solid=a>105; s=(a>0)&~solid
    if s.sum()<400: return 0
    near=cv2.dilate(s.astype(np.uint8),np.ones((41,41)))>0; full=(s|(solid&near)).astype(np.float32); soft=cv2.GaussianBlur(full,(0,0),7)
    h,w=a.shape; y,x=np.mgrid[0:h,0:w]; soft*=np.clip(np.minimum.reduce([w-1-x,h-1-y,x])/12,0,1)
    d=cv2.distanceTransform((~solid).astype(np.uint8),cv2.DIST_L2,5); A=soft*(66+92*np.exp(-(d/11)**1.3)); im[~solid]=(52,28,20,0); im[...,3]=np.where(solid,a,A.clip(0,170))
    Image.fromarray(im.round().astype(np.uint8)).save(f'{dst}/{os.path.basename(f)}',quality=90,method=4,exact=True); return 1
with T(4) as e: print('changed',sum(e.map(one,sorted(glob.glob(src+'/*.webp')))))
