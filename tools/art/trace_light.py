"""Clean copy of an original picture: enlarged, stair-steps ironed out along each line only, ink kept as dark and thin as drawn, colours unchanged. light.py ROOT_TOOLS IN OUT"""
import sys,cv2,numpy as np
sys.path.insert(0,sys.argv[1]); from trace_background import flow,along
im=cv2.imread(sys.argv[2])[...,:3]; H,W=im.shape[:2]; OW=2508; OH=round(H*OW/W); q=OW/W
B=cv2.resize(im,(OW,OH),interpolation=cv2.INTER_LANCZOS4).astype(np.float32).clip(0,255); L=cv2.GaussianBlur(B.mean(-1),(0,0),q*.7)
tx,ty,co=flow(L,0,q*1.3); I=along(B,tx,ty,4,q*.55,q*1.1); k=np.clip((cv2.GaussianBlur(co,(0,0),q)-.35)/.35,0,1)[...,None]; I=B*(1-k)+I*k
d=I-cv2.GaussianBlur(I,(0,0),q*.7); I=I+d*.22; I+=cv2.GaussianBlur(B,(0,0),q*3)-cv2.GaussianBlur(I,(0,0),q*3)
cv2.imwrite(sys.argv[3],I.clip(0,255).round().astype(np.uint8))
