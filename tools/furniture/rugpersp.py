"""rectangular rugs lie on the floor: make them narrower at the far side, like the floorboards. rugpersp.py SRC_DIR OUT_DIR (always from the flat originals)"""
import cv2,numpy as np,glob,os,sys
from PIL import Image
for f in sorted(glob.glob(sys.argv[1]+'/*_rug_r*.webp')):
    a=np.array(Image.open(f).convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; al=a[...,3:]/255; a[...,:3]*=al
    ys=np.where(al[...,0].max(1)>.5)[0]; y0,y1=ys[0],ys[-1]; q=.86; c=w/2
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); t=np.clip((Y-y0)/(y1-y0),0,1); k=q+(1-q)*t
    b=cv2.remap(a,((X-c)/k+c).astype(np.float32),Y,cv2.INTER_LANCZOS4,borderValue=(0,0,0,0)).clip(0,255); m=np.maximum(b[...,3:]/255,1e-3); b[...,:3]=(b[...,:3]/m).clip(0,255)
    Image.fromarray(b.round().astype(np.uint8)).save(sys.argv[2]+'/'+os.path.basename(f),quality=93,method=4,exact=True)
