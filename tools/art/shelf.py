"""shelf flowers in the same hand as hang.py: a cushion of leaves in three tones, one outline, big clear blooms. shelf.py -> sf/*.png"""
from hang import *
import leafy; from leafy import lf,clump,strand,one
import cast,foliage
SUN=math.atan2(LY,LX)
def ring(L,x,y,R,n,ln,wd,cols,ink,a0=0,sq=.92,r0=.1,tip=.0,line=1.6,look=(0,0)):
    """a ring of petals; each petal is one flat tone picked by how much it faces the sun, with a darker root"""
    c=[C(q) for q in cols]
    for i in sorted(range(n),key=lambda i:math.sin(a0+i*2*math.pi/n)):
        a=a0+i*2*math.pi/n; e=math.cos(a-SUN); q=lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*R,y+(u*math.sin(a)+v*math.cos(a))*R*sq); pt=smooth([q(r0,-wd*.35),q(ln*.45,-wd),q(ln*.85,-wd*.78),q(ln*(1-tip),0),q(ln*.85,wd*.78),q(ln*.45,wd),q(r0,wd*.35)],True,4)
        L.shape(pt,c[2] if e>.55 else c[1] if e>-.55 else c[1]*.6+c[0]*.4,line=0,bev=0,ga=0); L.shape(smooth([q(0,-wd*.5),q(ln*.42,-wd*.55),q(ln*.52,0),q(ln*.42,wd*.55),q(0,wd*.5)],True,4),c[0],line=0,bev=0,ga=0,al=.45,clip=L.clipmask(pt)); L.stroke(pt,line,ink,True)
def two(L,p,c,ink,k=.36,line=1.7):    # a flat form with its shadow side and its light
    p=np.array(p); m=L.clipmask(p); R=(p.max(0)-p.min(0)).max(); o=p.mean(0); L.shape(p,c[1],line=0,bev=0,ga=0); L.shape((p-o)*.98+o-np.array([LX,LY])*R*k,c[0],line=0,bev=0,ga=0,clip=m,al=.8); L.shape((p-o)*.42+o+np.array([LX,LY])*R*.18,c[2],line=0,bev=0,ga=0,clip=m,al=.85); L.stroke(p,line,ink,True)
def daisy(L,x,y,R,i,r): ring(L,x,y,R,11,1,.21,('#e3c9a8','#fff4de','#ffffff'),(120,84,60),r.uniform(0,1)); two(L,ell(x,y,R*.33,R*.30,0,24),[C('#d08a22'),C('#f5b93a'),C('#ffdf7c')],(110,62,24))
def scal(x,y,R,n,amp,ph,sq=.92): t=np.linspace(0,2*math.pi,n*8,endpoint=False); q=R*(1-amp+amp*np.abs(np.cos(n*t/2+ph))**.8); return np.stack([x+np.cos(t)*q,y+np.sin(t)*q*sq],1)
def layers(L,x,y,R,cols,ink,rings,r):
    c=[C(q) for q in cols]
    for k,(f,n,am) in enumerate(rings): t=k/max(1,len(rings)-1); p=scal(x+LX*R*.10*t,y+LY*R*.12*t,R*f,n,am,k*.7); b=c[0]*(1-t)+c[1]*t if t<.5 else c[1]*(1.5-t)+c[2]*(t-.5) if 1 else 0; b=mix(c[0],c[1],min(1,t*1.7)) if t<.6 else mix(c[1],c[2],(t-.6)/.4); two(L,p,[b*.86,b,np.minimum(b*1.10+8,255)],ink,.30,1.7 if k==0 else 1.2)
def marigold(L,x,y,R,i,r): layers(L,x,y,R,('#ee8a1c','#ffb23a','#ffe08a'),(120,56,18),((1,13,.16),(.76,11,.17),(.54,9,.18),(.32,7,.2)),r)
def peony(L,x,y,R,i,r): ring(L,x,y+R*.06,R*1.02,7,1,.44,('#d2557c','#f389a6','#ffb6c6'),(130,42,72),i+.2,.88,0,.10); ring(L,x,y-R*.04,R*.74,6,1,.46,('#dd6488','#fa9fb7','#ffc9d4'),(150,52,84),i+.7,.88,0,.10,1.3); two(L,scal(x,y-R*.08,R*.36,6,.16,i),[C('#e8809c'),C('#ffc0cd'),C('#ffe3e6')],(150,60,90),.3,1.2)
def rose_(cs,ink):
    def f(L,x,y,R,i,r):
        ring(L,x,y+R*.05,R,5,1,.56,cs,ink,.3+i,.9,0); c=[C(q) for q in cs]; two(L,scal(x-R*.02,y-R*.05,R*.66,5,.10,i),c,ink,.32,1.5); two(L,scal(x+R*.02,y-R*.10,R*.42,4,.10,i+1),[c[1]*.93,mix(c[1],c[2],.45),c[2]],ink,.32,1.3)
        t=np.linspace(0,7.2,30); L.stroke(np.stack([x+R*.02+np.cos(t+i)*R*.035*t,y-R*.10+np.sin(t+i)*R*.032*t],1),1.4,mix(c[0],ink,.35))
    return f
rose=rose_(('#a8203a','#d93a4c','#f5747a'),(92,16,34)); goldenrose=rose_(('#d48a1c','#f6b83a','#ffe08a'),(118,68,14)); frostrose=rose_(('#6fa3d0','#a9d1ee','#e6f5ff'),(52,84,128))
def poppy(L,x,y,R,i,r):
    k=('#c2321e','#f0522f','#ff8c62'); ink=(112,26,18); ring(L,x,y-R*.10,R*1.02,4,1,.62,k,ink,.78+i*.3,.86,0); ring(L,x,y+R*.10,R*.82,2,1,.66,k,ink,.4+i*.3,.8,0,0,1.4); two(L,ell(x,y,R*.27,R*.22,0,22),[C('#33202c'),C('#4d3142'),C('#7a5468')],(40,20,30)); [L.shape(ell(x+math.cos(a)*R*.38,y+math.sin(a)*R*.31,R*.05,R*.05,0,10),'#3a2230',line=0,bev=0,ga=0) for a in np.arange(9)*.7]
def hyd_(pals,ink):
    def f(L,x,y,R,i,r):
        c=[C(q) for q in pals[i%len(pals)]]; L.shape(ell(x,y,R*.94,R*.84),c[0]*.85,line=0,bev=0,ga=0); K=[]
        for _ in range(500):
            a,u=r.uniform(0,6.283),math.sqrt(r.random())*.86; q=(x+math.cos(a)*u*R,y+math.sin(a)*u*R*.9)
            if all(math.hypot(q[0]-b[0],q[1]-b[1])>R*.40 for b in K): K.append(q)
        for qx,qy in sorted(K,key=lambda p:-p[1]): e=((qx-x)*LX+(qy-y)*LY)/R; cc=(c[0]*.95,c[0]*.6+c[1]*.4,c[1]) if e<-.28 else (c[0],c[1],c[1]*.6+c[2]*.4) if e<.32 else (c[1],c[2],c[2]*.5+127); ring(L,qx,qy,R*.33,4,1,.56,cc,ink,r.uniform(0,1.5),.92,0,0,1.0); L.shape(ell(qx,qy,R*.055,R*.05,0,8),'#fff2c0',line=0,bev=0,ga=0)
    return f
hydrangea=hyd_((('#7a62c8','#a48ff0','#cfc2ff'),('#d05a9c','#f58fc0','#ffc3de'),('#5a86d8','#8bb2f6','#c0d8ff')),(66,48,104)); dream=hyd_((('#e070aa','#fba4cc','#ffd3e6'),('#9a7be0','#c2a8fa','#e4d6ff'),('#62a8e4','#9cd0fa','#d0ecff')),(96,64,120))
def lily(L,x,y,R,i,r): k=('#33205c','#5f3f96','#9573d0'); ring(L,x,y,R,3,1,.32,k,(30,16,50),.52,.9,0,-.08); ring(L,x,y,R*.98,3,1,.34,k,(30,16,50),-1.57,.9,0,-.08); [ (L.stroke([(x,y),(x+math.cos(a)*R*.42,y+math.sin(a)*R*.4)],1.6,'#f0c860'),L.shape(ell(x+math.cos(a)*R*.45,y+math.sin(a)*R*.42,R*.08,R*.06,a,12),'#ffd76a',line=1,bev=0,ga=0)) for a in(-2.5,-1.9,-1.2,-.6,.5)]
def hibiscus(L,x,y,R,i,r): ring(L,x,y,R,5,1,.52,('#e8b98a','#fff0cf','#fffdf4'),(130,88,58),-1.57+i,.92,0); two(L,scal(x,y,R*.27,5,.2,0),[C('#b8453a'),C('#e06a56'),C('#f5937c')],(110,36,30)); L.stroke(smooth([(x,y),(x+R*.28,y-R*.36),(x+R*.52,y-R*.46)],False),R*.13,(130,80,30)); L.stroke(smooth([(x,y),(x+R*.28,y-R*.36),(x+R*.52,y-R*.46)],False),R*.075,'#fbd061'); [L.shape(ell(x+R*(.36+.06*k),y-R*(.36+.05*(k%2)),R*.055,R*.055,0,10),'#ffe48a',line=.9,bev=0,ga=0) for k in range(4)]
def bud(L,x,y,R,cols,a,G):
    f=lambda P:np.array([(x+(u*math.cos(a)-v*math.sin(a))*R,y+(u*math.sin(a)+v*math.cos(a))*R) for u,v in P]); two(L,f(smooth([(-.2,-.5),(.6,-.58),(1.35,-.2),(1.45,0),(1.35,.2),(.6,.58),(-.2,.5)],True,4)),[C(c) for c in cols],INKG,.3); two(L,f(smooth([(-.5,-.3),(-.1,-.62),(.62,-.5),(.3,-.16),(.8,0),(.3,.16),(.62,.5),(-.1,.62),(-.5,.3)],True,3)),[C(G[0]),C(G[1]),C(G[2])],INKG,.3,1.5)
def bell(L,x,y,R,ink=(52,40,104)): two(L,smooth([(x-R*.2,y-R*.8),(x+R*.2,y-R*.8),(x+R*.52,y-R*.2),(x+R*.6,y+R*.45),(x+R*.9,y+R*.88),(x+R*.42,y+R*.72),(x,y+R*1.02),(x-R*.42,y+R*.72),(x-R*.9,y+R*.88),(x-R*.6,y+R*.45),(x-R*.52,y-R*.2)],True,4),[C('#6656c0'),C('#9484ec'),C('#cbc0ff')],ink,.3); L.shape(ell(x,y+R*.98,R*.15,R*.13,0,10),'#ffe08a',line=1,bev=0,ga=0)
def heartf(L,x,y,R): t=np.linspace(0,2*math.pi,34,endpoint=False); p=np.stack([x+R*.062*16*np.sin(t)**3,y-R*.062*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))],1); L.shape(smooth([(x-R*.14,y+R*.7),(x+R*.14,y+R*.7),(x+R*.24,y+R*1.4),(x,y+R*1.2),(x-R*.24,y+R*1.4)],True,3),'#fff2e6',line=1.4,bev=0,ga=0,ink=(120,60,70)); two(L,p,[C('#c93468'),C('#f0608e'),C('#ff9fbc')],(112,24,60),.3)
def snap(L,x,y,R,c,sd,ink): two(L,smooth([(x-sd*R*.55,y-R*.95),(x,y-R*.72),(x+sd*R*.6,y-R*.9),(x+sd*R*.62,y-R*.1),(x-sd*R*.2,y-R*.1)],True,3),c,ink,.3,1.3); two(L,smooth([(x-sd*R*.5,y-R*.2),(x+sd*R*.7,y-R*.28),(x+sd*R*1.05,y+R*.3),(x+sd*R*.55,y+R*.75),(x,y+R*.68),(x-sd*R*.5,y+R*.5)],True,3),c,ink,.3,1.3); L.shape(ell(x+sd*R*.2,y+R*.05,R*.32,R*.2,0,14),'#ffe08a',line=0,bev=0,ga=0)
def stem(L,p,w,G): p=smooth(p,False,8); L.stroke(p,w+3.2,INKG); L.stroke(p,w,G[1]); L.stroke(p+[LX*w*.2,0],w*.35,G[2])
G0=('#2f6334','#5b9a3a','#a9cc4a'); GB=('#2c6440','#4f9550','#98c668')
SP=dict(daisy=(daisy,16,('#e3c9a8','#fff4de','#ffffff'),G0,.55,1.05),marigold=(marigold,18,('#ee8a1c','#ffb23a','#ffe08a'),G0,.5,.95),rose=(rose,19,('#a8203a','#d93a4c','#f5747a'),GB,.74,1.05),peony=(peony,20,('#d2557c','#f389a6','#ffb6c6'),G0,.56,.98),poppy=(poppy,19,('#c2321e','#f0522f','#ff8c62'),G0,.46,1.12),hydrangea=(hydrangea,27,('#86a850','#b7cf72','#dce6a0'),GB,.78,1.0),
 goldenrose=(goldenrose,21,('#d48a1c','#f6b83a','#ffe08a'),GB,.74,1.05),frostrose=(frostrose,21,('#6fa3d0','#a9d1ee','#e6f5ff'),GB,.74,1.05),dreamhydrangea=(dream,29,('#e070aa','#fba4cc','#ffd3e6'),GB,.78,1.0),midnightlily=(lily,23,('#33205c','#5f3f96','#9573d0'),G0,.42,1.12),ivoryhibiscus=(hibiscus,23,('#e8b98a','#fff0cf','#fffdf4'),GB,.74,1.0))
STEM=dict(daisy=('lance',.36,1.1),marigold=('lance',.38,1.1),rose=('oval',.62,1.15),goldenrose=('oval',.62,1.15),frostrose=('oval',.62,1.15),peony=('lance',.42,1.3),poppy=('lance',.36,1.2),hydrangea=('broad',.72,1.2),dreamhydrangea=('broad',.72,1.2),midnightlily=('lance',.28,1.55),ivoryhibiscus=('hibi',.70,1.3))
RARE=('goldenrose','moonbell','dreamhydrangea','blushmonstera','midnightlily','frostrose','bleedingheart','ivoryhibiscus'); NAMES=('daisy','hydrangea','marigold','peony','poppy','rose','snapdragon')+RARE
def cushion(L,ox,oy,w,h,G,r,size,asp,dry,front=False): (cast.front if front else cast.back)(L,ox,oy,*NOW,dry)
NOW=('daisy',1.)
def make(key,st,dry,out):
    global NOW; W,H=300,280; ox,oy=150,235; r=np.random.default_rng(sum(map(ord,key))*5+st*7); L=Layer(W,H); rare=key in RARE; lv=st if not rare else (1,3)[st-1]; k=(.52,.80,1.)[lv-1]; sag=.66 if dry else 1; NOW=(key,k)
    if key in SP:
        fn,R,bc,G,asp,hf=SP[key]; G=cast.GR[key]; w,h=50*k+4,38*k+6; size=(15 if key!='hydrangea' else 19)*(.8+.3*k); top=(56,82,104)[lv-1]*hf*sag; big=key in('hydrangea','dreamhydrangea')
        n=((1,3,4) if big else (1,4,6))[lv-1]; n=min(n,4) if rare else n; Rr=R*1.27*(.80,.93,1.)[lv-1]*(.86 if dry else 1)
        SPT={1:[(0,1)],3:[(-.52,.74),(.54,.70),(0,1.04)],4:[(-.78,.72),(.80,.60),(-.16,1.12),(.34,.92)],6:[(-.98,.62),(.96,.74),(-.52,1.02),(.46,1.06),(.08,.70),(-.02,1.34)]}[n]
        if big and n==4: SPT=[(-.72,.66),(.72,.68),(0,1.06),(0,.42)]
        SPT=[(ox+x*(w*1.0+Rr*.30)*(1.1 if dry else 1)+r.normal(0,1.6),oy-y*top*.86-6) for x,y in SPT]; B=[] if lv==1 and not rare else [(-1.12,.86,-2.2),(1.14,.92,-.9)][:lv]
        cushion(L,ox,oy,w,h,G,r,size,asp,dry)
        for x,y in SPT: stem(L,[(ox+(x-ox)*.15,oy),(ox+(x-ox)*.55,oy-(oy-y)*.55),(x,y)],3,G)
        for x,y,a in B: X,Y=ox+x*w*1.02,oy-y*top*.72; stem(L,[(ox+(X-ox)*.2,oy),(ox+(X-ox)*.7,oy-(oy-Y)*.5),(X,Y)],2.4,G); bud(L,X,Y,Rr*.42,bc,a if not dry else (2.2 if x<0 else .9),G) if not big else fn(L,X,Y,Rr*.46,2,r)
        if lv==1 and not rare: x,y=SPT[0]; (bud(L,x,y,Rr*.80,bc,-1.57 if not dry else .7,G) if key!='hydrangea' else hyd_((bc,),(70,96,50))(L,x,y,Rr*.72,0,r))
        for x,y in SPT:      # a pair of leaves on each tall stem
            if y<oy-top*.55:
                for sd in(-1,1): X,Y=ox+(x-ox)*(.62 if sd<0 else .72),oy-(oy-y)*(.60 if sd<0 else .72); a=-1.57+sd*.95+(sd*.9 if dry else 0); kd,asp2,z=STEM[key]; foliage.leaf(L,X,Y,a,size*z,size*z*asp2*(.78 if dry else 1),G,.6 if sd<0 else 1.35,kd,sd*.3)
        if not(lv==1 and not rare):
            for i,(x,y) in enumerate(sorted(SPT,key=lambda q:q[1])): fn(L,x,y,Rr*(1.08,.86,1.,.92,1.04,.84)[i%6],i,r)
        cushion(L,ox,oy,w,h,G,r,size,asp,dry,True)
    elif key=='snapdragon':
        G0=cast.GR[key]; w,h=50*k+4,30*k+6; cushion(L,ox,oy,w,h,G0,r,17,.34,dry); K=[[C(q) for q in c] for c in(('#d0486a','#f4788a','#ffb0b0'),('#e0702e','#fb9c56','#ffc994'),('#e0a42c','#ffce5c','#ffeba6'))]
        for j,(x,t) in enumerate({1:[(0,64)],2:[(-24,78),(26,82),(0,104)],3:[(-50,82),(50,86),(-27,108),(28,112),(0,134)]}[st]):
            t*=sag; X=ox+x*(1.15 if dry else 1); stem(L,[(ox+x*.2,oy),(ox+x*.7,oy-t*.5),(X,oy-t)],3.2,G0); c=K[(j*2+1)%3 if st>1 else 0]; n=(5,6,7)[st-1]; ink=mix(c[0]*.45,(60,20,20),.4)
            for q in range(n):
                u=q/(n-1); y=oy-t*(.42+.58*u); R=(10.5-5*u)*(.85+.15*k); xx=ox+x*(.62+.38*u)
                if u>.8: two(L,ell(xx,y,R*.6,R*.8,0,16),[c[0],c[1],c[2]],ink,.3,1.2)
                else: snap(L,xx-R*.62,y,R,c,-1,ink); snap(L,xx+R*.62,y-R*.3,R,c,1,ink)
        cushion(L,ox,oy,w,h,G0,r,18,.34,dry,True)
    elif key=='blushmonstera':
        PK=('#d97f94','#f7b1bf','#ffd6dc')
        for i,(x,t,s) in enumerate(((-.5,56,40),(.5,64,40),(0,92,46)) if st==1 else ((-.95,52,48),(.95,56,48),(-.55,92,54),(.6,96,54),(0,126,60),(.05,58,46))):
            X,Y=ox+x*58,oy-t*sag; stem(L,[(ox+x*6,oy),(ox+x*34,oy-t*.55),(X,Y)],3.4,('#7a4a40','#b57a68','#dca48c')); a=-1.57+x*1.0; a=a if not dry else (1.0 if x>=0 else 2.1)
            f=lambda P:np.array([(X+(u*math.cos(a)-v*math.sin(a))*s,Y+(u*math.sin(a)+v*math.cos(a))*s) for u,v in P]); hf=[(0,.34),(.16,.50),(.30,.52),(.34,.24),(.42,.50),(.56,.46),(.60,.20),(.68,.40),(.82,.28),(1.04,0)]; o=f(hf+[(u,-v) for u,v in hf[-2::-1]]+[(-.12,-.18),(.02,0),(-.12,.18)]); o=rnd(o,3); two(L,o,[C(q) for q in PK],(124,54,70),.26,2.); m=L.clipmask(o)
            for sg,u,c in((1,.10,'#7fb35e'),(-1,.34,'#fff2e6'),(1,.52,'#7fb35e'),(-1,.08,'#fff2e6')): L.shape(smooth(f([(u,sg*.10),(u+.10,sg*.32),(u+.2,sg*.42),(u+.18,sg*.16)]),True,4),c,line=0,bev=0,ga=0,clip=m,al=.9)
            L.stroke(f([(0,0),(.94,0)]),2,'#d0687f')
    else:
        moon=key=='moonbell'; w,h=(34,24) if st==1 else (50,34); G=cast.GR[key]; cushion(L,ox,oy,w,h,G,r,19 if moon else 16,.30 if moon else .6,dry)
        for x,t in(((38,86),(-34,74)) if st==1 else ((66,112),(-66,116),(34,140),(-32,144))):
            t*=sag; p=smooth([(ox,oy),(ox+x*.18,oy-t*.62),(ox+x*.55,oy-t),(ox+x,oy-t*.86),(ox+x*1.22,oy-t*.58)],False,10); L.stroke(p,5.4,INKG); L.stroke(p,2.8,G[1] if moon else '#c06a62'); n=3 if st==1 else 5
            for i in range(n): q=p[len(p)-1-int(i*(len(p)*.52)/n)]; R=(8.5,10.5)[st-1]*(1-.05*i); (bell if moon else heartf)(L,q[0],q[1]+R*1.05,R)
        cushion(L,ox,oy,w,h,G,r,20 if moon else 17,.30 if moon else .6,dry,True)
    foliage.finish(L,dry); a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); ys,xs=np.where(q[...,3]>3); q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]; f=f'{key}_{st}{"w" if dry else ""}'; cv2.imwrite(f'{out}/{f}.png',q); return f,dict(w=q.shape[1],h=q.shape[0],ax=int(ox*S-xs.min()),ay=int(oy*S-ys.min()))
def job(a): return make(*a)
if __name__=='__main__':
    os.makedirs('sf',exist_ok=True); from multiprocessing import Pool
    with Pool(4) as p: m=dict(p.map(job,[(n,s,d,'sf') for n in NAMES for s in((1,2) if n in RARE else (1,2,3)) for d in(False,True)],chunksize=2))
    json.dump(m,open('sf/meta.json','w')); print(len(m)); from PIL import Image
    W=Image.new('RGB',(2250,1290),(214,176,140))
    KS=[(n,s) for n in NAMES for s in (('2','2w') if n in RARE else ('2','3'))]
    for i,(n,s) in enumerate(KS):
        im=Image.open(f'sf/{n}_{s}.png'); im=im.resize((im.width*42//100,im.height*42//100),3); W.paste(im,((i%8)*280+20,(i//8)*320+310-im.height),im)
    W=W; W.save('sv.png')
