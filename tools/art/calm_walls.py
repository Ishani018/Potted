import cv2,re,os,sys,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from calm import calm
from concurrent.futures import ProcessPoolExecutor as E
S='/private/tmp/claude-501/s/121676348360/scratchpad/bk/night/'; P='/Users/ishani/Desktop/Projects/potted/'
cv2.setNumThreads(2)
def one(a):
    room,f,x,y,w,h=a; src=cv2.imread(S+'homes/'+room,-1)[...,:3]; H,W=src.shape[:2]; ov=cv2.imread(S+'wall/'+f,-1); x0,y0=round(x*W),round(y*H); w0,h0=min(W-x0,round(w*W)),min(H-y0,round(h*H))
    q=cv2.resize(ov,(w0,h0),interpolation=cv2.INTER_AREA if ov.shape[1]>w0 else cv2.INTER_CUBIC); al=q[...,3:].astype(np.float32)/255; full=src.astype(np.float32); full[y0:y0+h0,x0:x0+w0]=full[y0:y0+h0,x0:x0+w0]*(1-al)+q[...,:3]*al
    out=calm(full.astype(np.uint8),k_floor=.34,k_wall=.36 if room=='home_3l.webp' else .5,light=.9)[y0:y0+h0,x0:x0+w0]; out=cv2.resize(out,(ov.shape[1],ov.shape[0]),interpolation=cv2.INTER_AREA)
    cv2.imwrite(P+'assets/wall/'+f,np.dstack([out,ov[...,3]]),[cv2.IMWRITE_WEBP_QUALITY,90]); return f
if __name__=='__main__':
    t=open(P+'src/engine/homes.js').read(); R={k:v for k,v in re.findall(r"^  '?([\w:]+)'?: \{ src: require\('../../assets/homes/([\w.]+)'\)",t,re.M)}; J=[]
    for ln in open(P+'src/engine/wallpapers.js'):
        m=re.match(r"  '([^']+)': \{",ln)
        if m: J+=[(R[m[1].split('>')[0]],f,*map(float,v)) for f,*v in re.findall(r"wall/([\w.]+)'\), ([\d.]+), ([\d.]+), ([\d.]+), ([\d.]+)",ln)]
    with E(4) as e: print(len(list(e.map(one,J))))
