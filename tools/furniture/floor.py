"""Floor shadows and shipping. floor.py THEME... : takes the inked pieces of qv3_THEME, lays one connected shadow on the floor under each, writes assets/furn and merge.json.
The footprint is found from the drawing itself: the lowest edge of the piece is the front of its footprint, and the footprint is the same turned half round its middle."""
import cv2,numpy as np,json,glob,os,sys
from concurrent.futures import ThreadPoolExecutor as T
OUT=os.environ.get('OUT','/Users/ishani/Desktop/Projects/potted/assets/furn'); FLAT={'rug','rugoval','runner'}; WALL={'potrack','window','bathmirror','hood','wallshelf','plank','planklet','brush','roller','hammer'}
def one(a):
    n,q,cx,cy,d=a; ty=n.split('_')[1]; im=cv2.imread(f'{d}/{n}.png',-1).astype(np.float32); al=im[...,3]/255; w,h=im.shape[1],im.shape[0]; cx,cy=cx*2,cy*2     # picture is at 2x
    col=im[...,:3]; ghost=(al>0)&(al<.30)&(np.abs(col-np.array([30,44,72])).max(2)<14); al=np.where(ghost,0,al)                                                     # the old hard shadow goes
    P=(60,70,170,60) if ty not in WALL|FLAT else (8,8,8,8); L,U,R,D=P; al=cv2.copyMakeBorder(al,U,D,L,R,0); col=cv2.copyMakeBorder(col,U,D,L,R,cv2.BORDER_REPLICATE); cx+=L; cy+=U; H,W=al.shape; sh=np.zeros((H,W),np.float32)
    if ty in FLAT: sh=cv2.GaussianBlur(np.roll((al>.5).astype(np.float32),(4,5),(0,1)),(0,0),3)*.30
    elif ty in WALL: sh=cv2.GaussianBlur(np.roll((al>.5).astype(np.float32),(7,6),(0,1)),(0,0),4)*.26
    else:
        s=al>.5; ys,xs=np.where(s); top=ys.min(); pts=[(x,np.where(s[:,x])[0].max()) for x in range(xs.min(),xs.max()+1) if s[:,x].any()]; pts=np.array([(x,y) for x,y in pts if y>=cy-2],np.float32)
        if len(pts)<4: pts=np.array([(cx-20,cy+8),(cx+20,cy+8)],np.float32)
        F=np.vstack([pts,2*np.array([cx,cy])-pts]).astype(np.float32); hull=cv2.convexHull(F)[:,0]; tall=cy-top; ln=min(24+tall*.16,92); dx,dy=ln,-ln*.20
        if ty in('lamp','coatrack','ladder','towelrail','mirror'): ln*=.62; dx,dy=ln,-ln*.2
        m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.round(hull).astype(np.int32),255); c=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(c,np.round(cv2.convexHull(np.vstack([hull,hull*.94+np.array([cx,cy])*.06+[dx,dy]]).astype(np.float32))[:,0]).astype(np.int32),255)
        sh=1-(1-cv2.GaussianBlur(c.astype(np.float32)/255,(0,0),5)*.25)*(1-cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))).astype(np.float32)/255,(0,0),4)*.24)
    A=al+sh*(1-al); o=np.dstack([(col*al[...,None]+np.array([22,30,54],np.float32)*(sh*(1-al))[...,None])/np.maximum(A,1e-3)[...,None],A*255]).clip(0,255)
    ys,xs=np.where(A>.012); x0,x1,y0,y1=xs.min()//2*2,xs.max()+1,ys.min()//2*2,ys.max()+1; x1+=(x1-x0)%2; y1+=(y1-y0)%2; o=o[y0:min(y1,H),x0:min(x1,W)]; o=cv2.copyMakeBorder(o,0,(y1-y0)-o.shape[0],0,(x1-x0)-o.shape[1],cv2.BORDER_CONSTANT,value=0)
    cv2.imwrite(f'{OUT}/{n}.webp',o.round().astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92]); sy,sx=np.where(al>.6)
    r=lambda v:round(float(v)/2,1); return n,[r(x1-x0),r(y1-y0),round((cx-x0)/2),round((cy-y0)/2),r(sx.min()-x0),r(sy.min()-y0),r(sx.max()-sx.min()+1),r(sy.max()-sy.min()+1)]
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); J=[]; OLD=json.load(open('oldmeta.json'))
    for th in sys.argv[1:]:
        src,d=(th.split(':')+[None])[:2] if ':' in th else (f'v3_{th}',f'qv3_{th}'); m=json.load(open(d+'/meta.json')); org={}
        for f in sorted(glob.glob(src+'/meta_*.json'),key=os.path.getmtime): org.update(json.load(open(f)))
        J+=[(n,q,org[n]['cx']-q['x0'],org[n]['cy']-q['y0'],d) for n,q in m.items() if n in org]
        # measurements overwritten by a repair run: the piece has the same shape as last time, so its middle is where it was
        for n,q in m.items():
            if n in org: continue
            if n in OLD: w,h,cx,cy,ox,oy,mw,mh=OLD[n]; J.append((n,q,q['mw']*(cx-ox)/mw,q['mh']*(cy-oy)/mh,d))
            else: print('NO MEASURE',n)
    # the floor point must lie inside the piece, near its foot. A repaired picture can have lost its measurement: the shape is the
    # same in every colour, so it is taken from another colour, measured from the left and up from the foot.
    LOW={'littertray','petbed','petbowl','bookpile','fruitbowl','teaset'}; ok=lambda n,q,cx,cy:n.split('_')[1] in FLAT|WALL or (.2<cx/q['mw']<.8 and (.35 if n.split('_')[1] in LOW else .6)<cy/q['mh']<1.02)
    good={n.split('_',1)[1]:(cx,q['mh']-cy) for n,q,cx,cy,d in J if ok(n,q,cx,cy)}
    for i,(n,q,cx,cy,d) in enumerate(J):
        if not ok(n,q,cx,cy):
            g=good.get(n.split('_',1)[1])
            if g is None:                                      # no colour has it: the middle this piece has in its other turns
                F=[(a/b['mw'],c/b['mh']) for m2,b,a,c,_ in J if m2.split('_')[1]==n.split('_')[1] and ok(m2,b,a,c)]; g=(q['mw']*sum(x for x,_ in F)/len(F),q['mh']*(1-sum(y for _,y in F)/len(F)))
            print('FIXED',n); J[i]=(n,q,g[0],q['mh']-g[1],d)
    with T(3) as e: M=dict(e.map(one,J))
    json.dump(M,open('merge.json','w')); print(len(M))
