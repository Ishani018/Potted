"""wallpaper layers for the game: for every room and paper, only the papered parts, cut to size, with soft edges; and the same for each room seen through an arch.
wp/{room}_{paper}.png -> assets/wall/*.webp + src/engine/wallpapers.js"""
import cv2,numpy as np,os,sys,glob
P='/Users/ishani/Desktop/Projects/potted/'; O=P+'assets/wall/'; os.makedirs(O,exist_ok=True); N={'':'','b':':bedroom','k':':kitchen','l':':library','t':':bathroom'}
IDS=['sprig','stripe','peony','damask','gingham','swallow','lemon','night']; NAMES=dict(sprig='Ferns',stripe='Candy stripe',peony='Peony',damask='Damask',gingham='Gingham',swallow='Swallows',lemon='Lemons',night='Night sky')
rooms=['home','1','1b','1k','1t','2','2b','2k','2t','3','3b','3k','3l','3t']; out={}; tot=0
def layer(name,im,base,m):
    global tot
    ys,xs=np.where(m>.02)
    if len(ys)<60: return None
    H,W=m.shape; y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=(m*255).round().astype(np.uint8); q=np.dstack([im,a])[y0:y1,x0:x1]; f=O+name+'.webp'; cv2.imwrite(f,q,[cv2.IMWRITE_WEBP_QUALITY,80]); tot+=os.path.getsize(f)
    return f"[require('../../assets/wall/{name}.webp'), {x0/W:.4f}, {y0/H:.4f}, {(x1-x0)/W:.4f}, {(y1-y0)/H:.4f}]"
for r in rooms:
    b=cv2.imread(f'rooms/wp/{r}_base.png'); V={p:cv2.imread(f'rooms/wp/{r}_{p}.png') for p in IDS}; V={p:v for p,v in V.items() if v is not None}
    if b is None or not V: print('skip',r); continue
    d=np.max([np.abs(v.astype(int)-b).max(2) for v in V.values()],0); m=(d>5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); m=cv2.dilate(m,np.ones((3,3),np.uint8)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8); key='home' if r=='home' else r[0]+N[r[1:]]
    ms={'':m}
    for f in glob.glob(f'rooms/wp/{r}_mask_*.png') if r!='home' else []:
        t=f[-5]; h=cv2.imread(f,0).astype(np.float32)/255; ms['']=ms['']*(1-h); ms[t]=m*h
    for t,mm in ms.items():
        k=key+('>'+N[t][1:] if t else ''); 
        for p,v in V.items():
            q=layer(f"{r}{'_'+t if t else ''}_{p}",v,b,mm)
            if q: out.setdefault(k,{})[p]=q
o="// Made by tools/art/wpack.py. [picture, x, y, w, h] (fractions of the room's picture). 'room>next' is the next room's paper seen through the doorway.\nexport const WALLPAPERS = {\n"+''.join(f"  '{k}': {{ "+', '.join(f'{p}: {q}' for p,q in v.items())+" },\n" for k,v in out.items())+"};\n"
o+="export const PAPERS = [\n  { id: 'original', name: 'Original', src: require('../../assets/wall/swatch_original.webp') },\n"+''.join(f"  {{ id: '{p}', name: '{NAMES[p]}', src: require('../../assets/wall/swatch_{p}.webp') }},\n" for p in IDS)+"];\n"
open(P+'src/engine/wallpapers.js','w').write(o); print({k:len(v) for k,v in out.items()},tot//1000,'KB')
