"""cut stems for the flower book, their pencil sketches, and the bloom heads used all over the game"""
import paint,hang; paint.S=3; hang.S=3
from shelf import *
import shelf; shelf.S=3; S=3
import numpy as np
HANGK=dict(petunia='petunia',jasmine='star',Bougainvillea='bract')
KEYS=['daisy','snapdragon','poppy','marigold','peony','hydrenga','rose','stringofpearls','Philodendron','jasmine','petunia','Bougainvillea']+list(RARE)
def save(L,f,pad=6):
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); cv2.imwrite(f,q); return q
def sketch(q,f):
    """the same drawing in pencil: only its dark lines and its outer edge"""
    g=cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32); a=q[...,3].astype(np.float32)/255; g=g*a+255*(1-a); ln=np.clip((cv2.GaussianBlur(g,(0,0),7)-g-10)/60,0,1); e=np.clip(cv2.morphologyEx((a>.5).astype(np.float32),cv2.MORPH_GRADIENT,np.ones((5,5))),0,1); e=cv2.GaussianBlur(e,(0,0),.8)
    n=paint.noise(*g.shape,5,5,3)*.16+.86; al=np.clip(np.maximum(ln*.75,e)*n,0,1)*.92; wash=a*.07; A=np.maximum(al,wash); o=np.zeros(q.shape,np.uint8); o[...,:3]=(52,80,112); o[...,3]=(A*255).astype(np.uint8); cv2.imwrite(f,o)
def pearl(L,x,y,s,P): L.shape(ell(x,y,s,s*1.02,0,24),P[1],line=1.2,bev=0,ga=0,ink=P[0]*.6); m=L.clipmask(ell(x,y,s,s,0,24)); L.shape(ell(x-LX*s*.5,y-LY*s*.55,s*.95,s*.9,0,20),P[0],line=0,bev=0,ga=0,clip=m,al=.55); L.shape(ell(x+LX*s*.38,y+LY*s*.38,s*.32,s*.26,0,14),P[2]*1.08,line=0,bev=0,ga=0)
def bigleaf(L,x,y,a,s,w,pal,heart=False):
    lf(L,x,y,a,s*1.06,w*1.10,INKG,heart); lf(L,x,y,a,s,w,C(pal[1]),heart); c,q=math.cos(a),math.sin(a); hw=.54 if heart else .5
    T=lambda P:np.array([(x+u*s*c-v*w*q,y+u*s*q+v*w*c) for u,v in P]); sd=1 if (-q*-LX+c*-LY)>0 else -1
    L.shape(smooth(T([(.02,0),(.30,sd*hw*.92),(.66,sd*.27),(.98,0),(.5,sd*.03)]),True,5),C(pal[0]),line=0,bev=0,ga=0,al=.62); L.shape(smooth(T([(.16,-sd*.10),(.34,-sd*hw*.72),(.62,-sd*.22),(.5,-sd*.09)]),True,5),C(pal[2]),line=0,bev=0,ga=0,al=.8)
    L.stroke(smooth(T([(-.05,0),(.5,.03),(.90,0)]),False,5),1.7,mix(pal[0],INKG,.4)); [L.stroke(T([(u,0),(u+.17,k*.27)]),1.1,mix(pal[0],INKG,.25),al=.8) for u in(.22,.40,.58) for k in(-1,1)]
def leafpair(L,p,us,s,asp,pal,heart=False):
    for i,u in enumerate(us): q=p[int(u*(len(p)-1))]; sd=-1 if i%2 else 1; a=-1.57+sd*(.95+.12*(i%3)); bigleaf(L,q[0],q[1],a,s*(1-.12*i),s*asp*(1-.12*i),pal,heart)
def head(L,key,x,y,R,i,r):
    k='hydrangea' if key=='hydrenga' else key
    if k in SP: SP[k][0](L,x,y,R,i,r)
    elif key in HANGK: bloom(L,x,y,R,FL[key.lower()][i%len(FL[key.lower()])],np.random.default_rng(5+i),HANGK[key])
def spike(L,x0,y0,x1,y1,R,n,pal=('#d0486a','#f4788a','#ffb0b0')):
    c=[C(q) for q in pal]; ink=mix(c[0]*.45,(60,20,20),.4)
    for q in range(n):
        u=q/(n-1); x,y=x0+(x1-x0)*u,y0+(y1-y0)*u; s=R*(1-.52*u)
        if u>.78: two(L,ell(x,y,s*.62,s*.85,0,18),c,ink,.3,1.4)
        else: snap(L,x-s*.62,y,s,c,-1,ink); snap(L,x+s*.62,y-s*.3,s,c,1,ink)
def monst(L,X,Y,a,s):
    f=lambda P:np.array([(X+(u*math.cos(a)-v*math.sin(a))*s,Y+(u*math.sin(a)+v*math.cos(a))*s) for u,v in P]); hf=[(0,.34),(.16,.50),(.30,.52),(.34,.24),(.42,.50),(.56,.46),(.60,.20),(.68,.40),(.82,.28),(1.04,0)]; o=rnd(f(hf+[(u,-v) for u,v in hf[-2::-1]]+[(-.12,-.18),(.02,0),(-.12,.18)]),4); two(L,o,[C(q) for q in('#d97f94','#f7b1bf','#ffd6dc')],(120,50,70)); m=L.clipmask(o)
    for sg,u,c in((1,.10,'#7fb35e'),(-1,.34,'#fff2e6'),(1,.52,'#7fb35e'),(-1,.08,'#fff2e6')): L.shape(smooth(f([(u,sg*.10),(u+.10,sg*.32),(u+.2,sg*.42),(u+.18,sg*.16)]),True,4),c,line=0,bev=0,ga=0,clip=m,al=.9)
    L.stroke(f([(0,0),(.94,0)]),2.2,'#d0687f')
def sprig(key):
    L=Layer(180,240); r=np.random.default_rng(sum(map(ord,key))); st=lambda p,G,w=4: (stem(L,p,w,G),smooth(p,False,12))[1]; k='hydrangea' if key=='hydrenga' else key
    if k in SP:
        fn,R0,bc,G,asp,hf=SP[k]; big=k in('hydrangea','dreamhydrangea'); R=52 if big else {'marigold':42,'peony':45,'midnightlily':50,'ivoryhibiscus':50,'daisy':44}.get(k,43); top=66
        a=st([(92,234),(88,170),(96,116),(92,top)],G); b=None
        if not big: b=st([(90,176),(118,146),(136,122),(140,104)],G,3); 
        leafpair(L,a,(.18,.34,.50) if not big else (.22,.36,.50),62 if asp>.5 else 60,asp*(.86 if asp>.7 else .8),G)
        if b is not None: bud(L,140,102,R*.42,bc,-1.35,G)
        fn(L,88,top,R,1,r)
    elif key=='snapdragon': a=st([(92,236),(88,170),(92,110),(90,30)],G0); leafpair(L,a,(.10,.22,.34,.44),58,.30,G0); spike(L,90,136,90,22,19,8)
    elif key in HANGK:
        pal=PAL[key.lower()]; a=st([(60,236),(66,180),(104,130),(96,70),(70,34)],pal,3.4); leafpair(L,a,(.10,.24,.40,.56,.74,.92),44,.66,pal)
        for i,(x,y,R) in enumerate({'petunia':((112,150,30),(72,96,37),(122,62,31)),'jasmine':((114,156,24),(70,128,24),(116,102,26),(74,68,25),(108,40,24)),'Bougainvillea':((116,160,27),(76,136,28),(120,108,29),(76,84,30),(114,56,28),(72,36,24))}[key]): head(L,key,x,y,R,i,r)
    elif key=='Philodendron':
        pal=PAL['philodendron']; a=st([(84,236),(92,190),(82,140),(92,92),(88,66)],pal,3.6)
        for u,s,sd in((.98,50,.2),(.72,50,-1),(.50,52,1),(.28,52,-1),(.12,44,1)): q=a[int(u*(len(a)-1))]; e=(q[0]+sd*22,q[1]-10); L.stroke([q,e],5,INKG); L.stroke([q,e],2.4,C(pal[1])); bigleaf(L,e[0],e[1],-1.57+sd*1.45 if abs(sd)==1 else -1.2,s,s*.92,pal,True)
    elif key=='stringofpearls':
        P=[C(c) for c in PAL['stringofpearls']]
        for x0,x1,h,ph in((74,44,176,0),(84,78,214,1.4),(96,112,196,2.2),(106,142,150,3.1)):
            t=np.linspace(0,1,60); p=np.stack([x0+(x1-x0)*(1-(1-t)**2)+np.sin(t*5+ph)*4*t,14+h*t],1); L.stroke(p,2.6,P[0]*.7); y=6
            for j in range(3,60,4): sd=1 if (j//4)%2 else -1; pearl(L,p[j][0]+sd*4.6,p[j][1],7.4-1.8*j/60,P)
        L.stroke(smooth([(60,20),(90,10),(122,20)],False),6,INKG); L.stroke(smooth([(60,20),(90,10),(122,20)],False),3,'#8a6a3a')
    elif key=='blushmonstera':
        for x,y,a,s in((52,150,-2.35,56),(126,136,-.75,60),(88,84,-1.5,78)): p=smooth([(92,236),(91,190),((x+92)/2,(y+190)/2),(x,y)],False,8); L.stroke(p,7,INKG); L.stroke(p,4,'#c98a76'); monst(L,x,y,a,s)
    else:
        moon=key=='moonbell'; G=G0 if moon else GB; a=st([(70,236),(66,150),(84,60),(130,44)],G); p=smooth([(70,236),(66,150),(78,64),(122,42),(158,72)],False,14); L.stroke(p,7,INKG); L.stroke(p,3.8,G[1] if moon else '#c06a62'); leafpair(L,a,(.06,.20,.34),70,.30 if moon else .52,G)
        for i in range(5): q=p[len(p)-1-int(i*len(p)*.115)]; (bell if moon else heartf)(L,q[0],q[1]+20,19-i*.9)
    finish(L,False); q=save(L,f'bk/sp_{key}.png'); sketch(q,f'bk/sk_{key}.png')
def heads(key):
    L=Layer(120,120); r=np.random.default_rng(3); k='hydrangea' if key=='hydrenga' else key
    if k in SP or key in HANGK:
        if key=='jasmine': [head(L,key,x,y,R,i,r) for i,(x,y,R) in enumerate(((36,74,28),(84,76,27),(60,38,31)))]
        elif key=='Bougainvillea': [head(L,key,x,y,R,i,r) for i,(x,y,R) in enumerate(((36,76,29),(84,78,28),(60,38,32)))]
        else:
            if k in SP and k not in('hydrangea','dreamhydrangea'): G=SP[k][3]; [bigleaf(L,60+math.cos(a)*26,66+math.sin(a)*22,a,32,22,G) for a in(.5,2.6)]
            head(L,key,60,58,{'daisy':50,'poppy':49,'petunia':49}.get(key,46),1,r)
    elif key=='snapdragon': spike(L,60,104,60,14,17,6)
    elif key=='Philodendron': bigleaf(L,60,24,1.57,84,84,PAL['philodendron'],True)
    elif key=='stringofpearls':
        P=[C(c) for c in PAL['stringofpearls']]
        for x,h in((22,64),(42,96),(62,84),(82,100),(100,60)): L.stroke([(x,12),(x,12+h)],2.4,P[0]*.7); [pearl(L,x+(4 if j%2 else -4),14+j*13,9,P) for j in range(int(h/13)+1)]
    elif key=='blushmonstera': monst(L,60,96,-1.57,84)
    else: moon=key=='moonbell'; p=smooth([(14,34),(50,12),(104,30)],False,12); L.stroke(p,7,INKG); L.stroke(p,3.8,G0[1] if moon else '#c06a62'); [(bell if moon else heartf)(L,x,y+18,17) for x,y in((28,26),(60,20),(94,30))]
    finish(L,False); save(L,f'bk/hd_{key}.png')
def job(k): sprig(k); heads(k)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(5) as p: p.map(job,KEYS,chunksize=1)
    from PIL import Image
    W=Image.new('RGB',(1800,1240),(250,238,212))
    for i,k in enumerate(KEYS):
        x,y=(i%10)*180,(i//10)*620
        for f,h,yy in(('sp',240,0),('sk',240,240),('hd',120,490)): im=Image.open(f'bk/{f}_{k}.png'); im=im.resize((int(im.width*h/im.height),h),3); W.paste(im,(x+(180-im.width)//2,y+yy),im)
    W.save('bkv.png')
