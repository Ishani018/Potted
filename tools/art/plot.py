"""The empty plot and everything you build a house from, seen side-on. 25 units = one square = half a metre.
Usage: PS=2 python3 plot.py bg|blocks|walls|roofs|bits"""
import sys,random,math
import house_out,space
from paint import *
OUT='/Users/ishani/Desktop/Projects/potted/assets/plot/'; os.makedirs(OUT,exist_ok=True); U=25
def save(L,n,size=None,q=88,alpha=True):
    a=L.a; al=np.clip(a[...,3:],0,1); rgb=np.where(al>1e-4,a[...,:3]/np.maximum(al,1e-4),0).clip(0,255)
    im=np.dstack([rgb[...,::-1],al*255]).round().astype(np.uint8) if alpha else a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8)
    if size: im=cv2.resize(im,size,interpolation=cv2.INTER_AREA)
    cv2.imwrite(OUT+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])
def wob(p,k=.7,seed=0):
    r=random.Random(seed); return [(x+r.uniform(-k,k),y+r.uniform(-k,k)) for x,y in p]
def box(x0,y0,x1,y1,seed=0,k=.6,r=2.):
    return rnd(wob(rect(x0,y0,x1,y1),k,seed),r)

def bg():
    W,H=1400,570; house_out.W=space.W=W; house_out.H=space.H=H; L=Layer(W,H); house_out.outside(L,hor=385,castle=(1010,.95),seed=9,trees=1.)
    r=random.Random(4)
    # soft hills between the trees and the lawn, lightest furthest away
    for j,(y,h,c) in enumerate(((442,26,'#a9b98a'),(472,20,'#93ab74'),(500,12,'#7f9c60'))):
        q=[(x,y-h*math.sin(x/ (210+60*j)+j*1.7)*.6-h*.3*math.sin(x/90+j)) for x in range(-20,W+40,20)]
        L.shape(q+[(W+30,H+10),(-30,H+10)],c,line=0,bev=0,ga=.18,g=(0,1),tex=cloth(.35,j))
        L.stroke(q,2.2,mix(c,'#fff0c0',.42),al=.55)
    # the lawn the house stands on
    q=[(x,520+1.1*math.sin(x/37)+.8*math.sin(x/13)) for x in range(-10,W+20,6)]
    L.shape(q+[(W+20,H+20),(-20,H+20)],'#6f9150',line=0,bev=0,ga=.30,g=(0,1),tex=cloth(.5,8))
    for i in range(150):                                                           # little tufts along its edge, in groups
        x=r.choice([60,190,300,455,610,700,880,1010,1130,1290,1370])+r.gauss(0,26); y=521+r.uniform(-1,2)
        for a in(-.5,0,.45): L.stroke([(x,y+2),(x+a*4,y-3),(x+a*9,y-7-r.uniform(0,3))],1.6,mix('#58783f','#8fae62',r.random()))
    L.stroke(q,2.4,'#3f5a30',al=.9); L.stroke([(x,y+3) for x,y in q],2.2,'#a3bf70',al=.8)
    for i in range(13):                                                            # low, wide strokes: mown grass
        x=r.uniform(0,W); y=r.uniform(535,565); L.stroke([(x,y),(x+r.uniform(50,120),y+r.uniform(-1,1))],2.4,'#7fa05a',al=.55,taper=True)
    for sx in(0,1):                                                                # a fence closes the plot at each end
        X=lambda x:(x if not sx else W-x)
        for y in(493,507): L.shape(box(min(X(-8),X(112)),y,max(X(-8),X(112)),y+5,int(y)),'#e9d9b8',line=1.7,bev=2)
        for i in range(6):
            x=6+i*20; a,b=sorted((X(x),X(x+10))); L.shape(wob([(a,524),(a,486),((a+b)/2,479),(b,486),(b,524)],.4,i+sx*9),'#f3e6ca',line=2,bev=2.5)
        for i in range(7): x=X(10+i*15+r.uniform(-4,4)); y=520-r.uniform(5,17); L.stroke([(x,522),(x+1,y)],1.8,'#58783f'); c=('#e88f86','#fff3dc','#e9b44c')[i%3]; [L.shape(ell(x+3.1*math.cos(t),y+3.1*math.sin(t),2.7,2.7),c,line=0,bev=0,ga=0) for t in np.linspace(0,5.03,5)]; L.shape(ell(x,y,1.9,1.9),'#c98a3a',line=0,bev=0,ga=0)
    save(L,'bg',q=90,alpha=False)

# ── blocks: 8 x 8 squares that repeat ──
P=8*U
def rep(f):
    for dx in(-P,0,P): f(dx)
def wood_t():
    L=Layer(P,P); L.shape(rect(-5,-5,P+5,P+5),'#7b4522',line=0,bev=0,ga=0); r=random.Random(2)
    for j in range(16):
        y=j*12.5; cut=sorted([(j*67+13)%P,(j*67+113)%P]); 
        for a,b in((cut[0],cut[1]),(cut[1],cut[0]+P)):
            c=mix('#b8733c','#cc8a4e',r.random()*.9)
            for dx in(-P,0): L.shape(box(a+dx+.6,y+.6,b+dx-.6,y+12.1,j,0,1.6),c,line=0,bev=2.2,hi=.35,lo=.4,ga=.10)
            for dx in(-P,0): 
                for e in(3.6,8.2): L.stroke([(a+dx+6,y+e),((a+b)/2+dx,y+e+1),(b+dx-8,y+e-.4)],.9,'#96592c',al=.55,taper=True)
    save(L,'b_wood',alpha=False)
def brick_t():
    L=Layer(P,P); L.shape(rect(-5,-5,P+5,P+5),'#d9bd98',line=0,bev=0,ga=0,tex=cloth(.4,3)); r=random.Random(5)
    for j in range(24):
        y=j*P/24
        for i in range(8):
            x=(i+.5*(j%2))*25; c=mix('#b4573f','#cd7a58',r.random())
            for dx in(0,-P): L.shape(box(x+.9+dx,y+.8,x+24.2+dx,y+P/24-.7,i*31+j,.25,1.6),c,line=0,bev=1.5,hi=.3,lo=.35,ga=.06)
    save(L,'b_brick',alpha=False)
def stone_t(name='b_stone',back='#8d7a66',cols=('#b9ab96','#d3c6af'),lite=0):
    L=Layer(P,P); L.shape(rect(-5,-5,P+5,P+5),back,line=0,bev=0,ga=0); r=random.Random(11); y=0
    for j,h in enumerate((22,28,20,30,24,26,22,28)):
        x=(j*37)%60
        ws=[]; 
        while sum(ws)<P-60: ws.append(r.choice([28,36,44,52]))
        ws.append(P-sum(ws)); 
        for i,w in enumerate(ws):
            c=mix(cols[0],cols[1],r.random())
            for dx in(-P,0): L.shape(rnd(wob(rect(x+1.1+dx,y+1.1,x+w-1.1+dx,y+h-1.1),1.0,j*50+i),5),c,line=0,bev=3-lite,hi=.4-.2*lite,lo=.42-.2*lite,ga=.10,tex=cloth(.5,i))
            x+=w
        y+=h
    save(L,name,alpha=False)
def painted_t():
    L=Layer(P,P); L.shape(rect(-5,-5,P+5,P+5),'#3f6276',line=0,bev=0,ga=0); r=random.Random(6)
    for j in range(16):
        for dx in(0,): L.shape(rect(-9,j*12.5+.6,P+9,j*12.5+12),mix('#6f98a8','#7ea6b2',r.random()),line=0,bev=1.8,hi=.35,lo=.35,ga=.08)
    save(L,'b_paint',alpha=False)
def edges():
    r=random.Random(3)
    for n,(w,h) in {'e_h':(400,6),'e_v':(6,350)}.items():
        L=Layer(w,h); T=max(w,h); f=lambda t:3+.42*math.sin(t*2*math.pi*7/T)+.25*math.sin(t*2*math.pi*19/T+1); q=[(t,f(t)) if w>h else (f(t),t) for t in range(-4,T+8,4)]
        L.stroke(q,2.5,'#3a2015'); save(L,n)
    L=Layer(400,9)                                                                 # the boards you see on top of a floor
    L.shape(rect(-9,.3,409,8.6),'#d69c60',line=0,bev=1.6,hi=.5,lo=.3,ga=.14)
    for x in range(0,400,50): L.stroke([(x+22,.5),(x+19,8.4)],1.1,'#8a5228',al=.8)
    L.stroke([(-5,8.3),(405,8.3)],1.6,'#5e3519'); save(L,'lip')
    L=Layer(16,40)                                                                 # soft shade under a beam
    for y in range(40): L.shape(rect(-1,y,17,y+1),'#3a1a10',line=0,bev=0,ga=0,al=.40*(1-y/40)**1.7)
    save(L,'shade')
    L=Layer(40,16)
    for x in range(40): L.shape(rect(x,-1,x+1,17),'#3a1a10',line=0,bev=0,ga=0,al=.26*(1-x/40)**1.7)
    save(L,'shade_v')

def walls():
    """8 m x 7 m of every paper, made to repeat sideways"""
    import papers
    papers.ground=lambda L,M,u0,u1,v0,v1,clip,light,col,seed:L.shape([M(u0,v1),M(u1,v1),M(u1,v0),M(u0,v0)],C(col)*light,line=0,bev=0,ga=0,clip=clip)
    PM=120; Wm,Hm=4,3.5
    per={'sprig':.68,'stripe':.34,'peony':1.0,'damask':.72,'gingham':None,'swallow':None,'lemon':None,'night':None}
    src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'papers.py')).read(); import re
    for n in papers.IDS:
        m=re.search(r"name=='%s'.*?dx,dy=([.\d]+),([.\d]+)"%n,src,re.S); p=per[n] or (2*float(m.group(1)) if m else .4); k=round(Wm/p)*p/Wm; q=float(m.group(2)) if m else {'stripe':.30,'gingham':p}.get(n,p); kv=max(1,round(Hm/q))*q/Hm      # stretched a hair so that it repeats, both ways
        L=Layer(int(Wm*PM),int(Hm*PM)); papers.draw(n,L,lambda u,v:(u*PM/k,Hm*PM-v*PM/kv),0,Wm*k,0,Hm*kv,L.clipmask(rect(0,0,Wm*PM,Hm*PM))); save(L,'w_'+n,(800//2,700//2),alpha=False); print(n,p,q,round(k,3),round(kv,3))
    for n,c in(('plaster','#ecdcbb'),('mint','#b9cdb0')):
        L=Layer(200,175); L.shape(rect(-5,-5,205,180),c,line=0,bev=0,ga=0)
        r=random.Random(1)
        for i in range(16): x,y=r.uniform(10,160),r.uniform(6,170); L.stroke([(x,y),(x+r.uniform(12,30),y+r.uniform(-1.5,1.5))],2.6,mix(c,'#fff8e6' if i%2 else '#b79a72',.35),al=.45,taper=True)
        save(L,'w_'+n,alpha=False)
    L=Layer(200,175); L.shape(rect(-5,-5,205,180),'#94633c',line=0,bev=0,ga=0); r=random.Random(7)
    for i in range(16): 
        x=i*12.5; L.shape(rect(x+.5,-6,x+12,182),mix('#c4925f','#d2a472',r.random()),line=0,bev=1.4,hi=.25,lo=.3,ga=0)
        L.stroke([(x+4+r.random()*4,r.uniform(5,60)),(x+5,r.uniform(80,170))],.9,'#a97543',al=.5,taper=True)
    save(L,'w_boards',alpha=False)

def roof(w,name,cols):
    """a gable roof w squares wide with its tie beam: rises one square for every two along"""
    OV=11; h=w/4*U; TH=17; W=w*U+OV*2; H=h+U+TH+16; L=Layer(int(W),int(H+.5)); cx=W/2; base=H-U; top=base-h; r=random.Random(w)
    L.shape(wob([(OV+1,base+4),(cx,top),(W-OV-1,base+4)],.3,w),'#ead8b4',line=2,bev=0,ga=.16,tex=cloth(.5,w))
    # timbers of the gable, and a small round window when there is room for one
    n=max(1,w//8)
    for i in range(-n,n+1):
        x=cx+i*(w*U*.5/(n+1)); y=top+abs(x-cx)/2+10
        if base-y>16 and not(i==0 and h>58): L.shape(box(x-4,y,x+4,base+3,i),'#a9683a',line=1.7,bev=2)
    if h>58:
        R=min(19,h*.2); y=base-h*.36; L.shape(ell(cx,y,R+5,R+5),'#a9683a',line=2.2,bev=3); L.shape(ell(cx,y,R,R),'#ffdf9c',line=1.8,bev=0,ga=.3); L.stroke([(cx-R,y),(cx+R,y)],2.6,'#8a5228'); L.stroke([(cx,y-R),(cx,y+R)],2.6,'#8a5228')
    L.shape(box(OV,base,W-OV,H-1.4,1),'#b8733c',line=2.5,bev=3); [L.stroke([(OV+8,base+e),(W-OV-8,base+e+.6)],1.,'#8f5429',al=.6) for e in(8,15)]
    # the tiles: three rows of scallops down each slope
    for sg in(-1,1):
        P_=lambda t,d:(cx+sg*t*(w*U/2+OV-1),top+t*(w*U/2+OV-1)/2+d-TH*.55)
        L.shape([P_(0,-1),P_(1,-1),P_(1,TH+2),P_(0,TH+2)],mix(cols[0],'#2c1410',.35),line=2.6,bev=0)
        m=max(4,round(w*1.35))
        for row in(2,1,0):
            for i in range(m-1,-1,-1):
                a=(i+(.5 if row==1 else 0))/m; b=min(1.,a+1/m); 
                if a>=1: continue
                y0,y1=row*TH/3-1,(row+1)*TH/3+3.0; q=[P_(a,y0),P_(b,y0),P_(b,y1-2.2),P_(b-(b-a)*.25,y1),P_(a+(b-a)*.25,y1),P_(a,y1-2.2)]
                L.shape(q,mix(cols[0],cols[1],r.random()),line=1.0,ink=mix(cols[0],'#2c1410',.6),bev=1.6,hi=.4,lo=.3,ga=.05)
        L.stroke([P_(0,-1),P_(1,-1)],2.6,'#3a2015'); L.stroke([P_(1,-1),P_(1,TH+3)],2.6,'#3a2015'); L.stroke([P_(1,TH+2.6),P_(.02,TH+2.6)],2.2,'#3a2015')
    L.shape(ell(cx,top-TH*.5+3,7,6.5),mix(cols[0],cols[1],.8),line=2.3,bev=3)
    save(L,f'r_{name}_{w}'); return L.W,L.H

def bits():
    # everything here is 120 units to the metre, like the furniture
    L=Layer(150,262); A=lambda x0,x1,y0,yb:[(x0,yb)]+[((x0+x1)/2-(x1-x0)/2*math.cos(t),y0+(x1-x0)*.36-(x1-x0)*.36*math.sin(t)) for t in np.linspace(0,math.pi,22)]+[(x1,yb)]
    L.shape(A(6,144,8,258),'#b8733c',line=4,bev=6,tex=grain(math.pi/2,1.)); L.shape(A(22,128,26,254),'#5f8fa0',line=3.4,bev=0,ga=.18); m=L.clipmask(A(23,127,27,253))
    for i in range(1,6): x=22+i*17.7; L.stroke([(x,20),(x,254)],2,'#41697a',clip=m)
    for i in range(6): x=26+i*17.7; L.stroke([(x,20),(x,250)],2.2,'#83b0bd',clip=m,al=.6)
    L.shape(ell(75,84,21,27),'#8a5228',line=3,bev=3); L.shape(ell(75,84,15,21),'#ffe2a2',line=2,bev=0,ga=.3); L.stroke([(75,63),(75,105)],3,'#8a5228'); L.stroke([(60,84),(90,84)],3,'#8a5228')
    for y in(138,222): L.shape(wob([(22,y-4),(82,y-3),(94,y),(82,y+3),(22,y+4)],.3,y),'#4a3a36',line=2,bev=1)
    L.shape(ell(114,170,6,6),'#e6b557',line=2.4,bev=2); L.shape(box(2,250,148,261,2),'#cbbba0',line=3.2,bev=3); save(L,'door')
    L=Layer(60,60)
    for x in(11,43): L.shape(rect(x,-9,x+7,69),'#c4844a',line=2.6,bev=2.4,tex=grain(math.pi/2,.8))
    for y in(14,44): L.shape(box(8,y,53,y+7,y,.2),'#d79a5c',line=2.4,bev=2.4)
    save(L,'ladder')
    L=Layer(60,60)                                                                 # a platform: a plank on two small brackets
    for x in(8,44): L.shape([(x,20),(x+9,20),(x+9,30),(x+4,38),(x,30)],'#8a5228',line=2.2,bev=2)
    L.shape(rect(-9,3,69,20),'#c98a50',line=2.8,bev=3); L.stroke([(-4,12),(64,12.6)],1.2,'#96592c',al=.6); save(L,'platform')
    # tool pictures: a pickaxe for knocking out, a gloved hand for moving things
    L=Layer(120,120); L.shape([(30,108),(72,38),(82,44),(41,114)],'#c4844a',line=3.4,bev=4)
    L.shape(smooth([(22,44),(46,20),(76,16),(104,32),(114,62),(98,46),(78,38),(54,36)],True,6),'#8fa0a6',line=3.6,bev=5); L.shape(rnd([(66,24),(88,30),(82,50),(61,43)],4),'#6f5140',line=3,bev=3); save(L,'t_break')
    L=Layer(120,120); G='#d99a5c'
    for x,y,a in((36,38,-.16),(53,28,-.05),(70,30,.07),(86,42,.2)):
        c,q=math.cos(a),math.sin(a); L.shape(rnd([(x-8*c,y-8*q),(x+8*c,y+8*q),(x+8*c-q*36,y+8*q+c*36),(x-8*c-q*36,y-8*q+c*36)],7),G,line=3.4,bev=4)
    L.shape(rnd([(28,62),(94,62),(90,92),(34,92)],9),G,line=3.4,bev=4); L.shape(rnd(rect(33,63,90,76),4),G,line=0,bev=0)
    L.shape(smooth([(90,74),(104,58),(112,64),(104,82),(88,92)],True,6),G,line=3.4,bev=4); L.shape(rnd(rect(34,90,90,108),5),'#7e9f68',line=3.4,bev=4); [L.stroke([(x,93),(x,105)],1.8,'#5d7a4a') for x in(47,62,77)]
    save(L,'t_hand')

# ── the flats: the front of the apartment building, with a home cut open in it ──
def shell_t():                                                                     # its dressed stone: big pale blocks, two squares high
    L=Layer(P,P); L.shape(rect(-5,-5,P+5,P+5),'#9d8a70',line=0,bev=0,ga=0); r=random.Random(11)
    for j in range(8):
        off=(j%2)*50
        for i in range(2):
            c=mix('#d8c6a6','#e6d8bc',r.random())
            for dx in(-P,0,P): L.shape(box(i*100+off+dx+.8,j*25+.8,(i+1)*100+off+dx-.8,j*25+24.2,j*7+i,0,2.),c,line=0,bev=2,hi=.3,lo=.3,ga=.08,tex=cloth(.3,j))
    save(L,'b_shell',alpha=False)
def pane(L,cx,y0,w,h,seed=0,box_=True):                                            # one tall lit window of the building, with flowers under it
    r=random.Random(seed); A=lambda q:[(cx-w/2-q,y0+h)]+[(cx-(w/2+q)*math.cos(t),y0+w*.42-(w*.42+q)*math.sin(t)) for t in np.linspace(0,math.pi,20)]+[(cx+w/2+q,y0+h)]
    L.shape(A(8),'#eadcc0',line=2,bev=3); L.shape(A(2),'#7a4a2a',line=1.8,bev=2); L.shape(A(-2),'#ffd98c',line=1.2,bev=0,ga=.35,g=(0,1)); m=L.clipmask(A(-2))
    for sx in(-1,1): L.shape(smooth([(cx+sx*w/2,y0-6),(cx+sx*w*.16,y0-4),(cx+sx*w*.24,y0+h*.4),(cx+sx*w*.42,y0+h*.75),(cx+sx*w/2,y0+h*.8)],True,6),'#f6e3c0',line=1.1,bev=1.5,clip=m)
    L.stroke([(cx,y0),(cx,y0+h)],2.6,'#7a4a2a',clip=m); L.stroke([(cx-w/2,y0+h*.45),(cx+w/2,y0+h*.45)],2.6,'#7a4a2a',clip=m)
    if box_:
        L.shape(box(cx-w/2-9,y0+h-2,cx+w/2+9,y0+h+11,seed),'#8a5228',line=1.9,bev=2.4)
        for i in range(26): x=cx+r.uniform(-w/2-8,w/2+8); y=y0+h-3-r.uniform(0,10); L.shape(ell(x,y,5,2.6,r.uniform(-1.3,1.3)),mix('#4f7a3c','#86a85c',r.random()),line=.8,bev=.8)
        for i in range(9): x=cx+r.uniform(-w/2-5,w/2+5); y=y0+h-6-r.uniform(0,9); L.shape(ell(x,y,3.6,3.4),('#e88f86','#fff3dc','#d97aa0')[i%3],line=1,bev=1)
def front(n,c0,c1):
    W,H=1400,660; L=Layer(W,H); x0,x1,y0,y1=c0*U,(c1+1)*U,70+4*U,520; r=random.Random(n)
    L.shape(rect(-5,-5,W+5,H+5),'#a8967a',line=0,bev=0,ga=0)
    for j in range(27):                                                            # rows of stone; only a few stand out, so it stays quiet
        for i in range(-1,18):
            a=i*84+(j%2)*42; L.shape(box(a+.7,j*25+.7,a+83.3,j*25+24.3,j*31+i,.2,2),mix('#cbb999','#d9c9ab',r.random()),line=0,bev=1.6,hi=.22,lo=.26,ga=.06)
    span=[x for x in range(70,1400,140)]
    for i,x in enumerate(span): pane(L,x,44,46,74,n*20+i)                         # the windows of the storey above
    if n==1:                                                                       # ground floor: a plinth, the pavement and clipped bushes
        L.shape(rect(-5,522,W+5,560),'#b6a489',line=2,bev=3); L.shape(rect(-5,560,W+5,H+5),'#8d8792',line=2.4,bev=2,ga=.2)
        for i in range(16): L.stroke([(i*94+20,562),(i*94+2,H)],1.8,'#6f6a78',al=.8)
        for x in list(range(40,int(x0)-20,62))+list(range(int(x1)+40,W,62)): blob(L,x,540,30,24,'#5d8048',x); [L.shape(ell(x+r.uniform(-22,22),536+r.uniform(-12,12),3.2,3),('#fff3dc','#e88f86')[k%2],line=.9,bev=.8) for k in range(6)]
    else:
        L.shape(rect(-5,524,W+5,540),'#eadcc0',line=2.2,bev=3.4); 
        for i,x in enumerate(span): pane(L,x,562,46,110,n*30+i,False)
    if n==3:                                                                       # top floor: the eaves and the red roof
        L.shape(rect(-5,-5,W+5,124),'#8f3f33',line=0,bev=0,ga=.2)
        for j in range(8):
            for i in range(-1,60): a=i*24+(j%2)*12; L.shape(rnd([(a,j*17-6),(a+24,j*17-6),(a+24,j*17+8),(a+12,j*17+14),(a,j*17+8)],3),mix('#9c4637','#b85a44',r.random()),line=1.2,bev=1.6)
        for x in(210,490,910,1190):
            L.shape([(x-46,122),(x-46,62),(x,24),(x+46,62),(x+46,122)],'#e3d3b2',line=2.4,bev=3); pane(L,x,62,34,48,x,True); L.stroke([(x-52,66),(x,20),(x+52,66)],7,'#54708a'); L.stroke([(x-52,66),(x,20),(x+52,66)],1.6,'#8fa9bb')
    for y in(134,): L.shape(rect(-5,y,W+5,y+13),'#eadcc0',line=2.2,bev=3.4); L.shape(rect(-5,y+13,W+5,y+19),'#b9a585',line=0,bev=1)
    for sx,x in((-1,x0-23),(1,x1+23)):                                             # a lamp each side of the opening, and ivy climbing the edge
        g=ell(x,300,56,60); 
        for q,al in((56,.10),(40,.14),(24,.2)): L.shape(ell(x,300,q,q*1.1),'#ffd98a',line=0,bev=0,ga=0,al=al)
        L.stroke([(x-sx*18,322),(x,322),(x,314)],3.4,'#3d2a24'); L.shape([(x-9,284),(x+9,284),(x+7,312),(x-7,312)],'#ffe6a8',line=2.2,bev=0,ga=.3); L.shape([(x-12,285),(x,273),(x+12,285)],'#4a3530',line=1.8,bev=1.5); L.shape(rect(x-8,311,x+8,316),'#4a3530',line=1.5,bev=1)
        vine(L,[(x+sx*6,522),(x-sx*7,470),(x+sx*5,420),(x-sx*4,366)],.07,9,9,n*3+sx,.12)
    save(L,f'flat_{n}',q=88,alpha=False)
def gdoor():
    L=Layer(150,262); A=lambda x0,x1,y0,yb:[(x0,yb)]+[((x0+x1)/2-(x1-x0)/2*math.cos(t),y0+(x1-x0)*.36-(x1-x0)*.36*math.sin(t)) for t in np.linspace(0,math.pi,22)]+[(x1,yb)]
    L.shape(A(6,144,8,258),'#efe3c8',line=4,bev=6); L.shape(A(20,130,24,254),'#6d9468',line=3.4,bev=3); g=A(32,118,38,196); L.shape(g,'#bfe0e2',line=2.6,bev=0,ga=.25,g=(0,1)); m=L.clipmask(g); r=random.Random(3)
    for i in range(46): L.shape(ell(41+r.uniform(0,68),192-min(62,abs(r.gauss(0,34))),11,5.5,r.uniform(-1.4,1.4)),mix('#5b8a4a','#9cc070',r.random()),line=1,bev=1,clip=m)
    for i in range(12): L.shape(ell(42+r.uniform(0,66),186-r.uniform(0,56),6,5.6),('#e88f86','#fff3dc','#d97aa0','#e9b44c')[i%4],line=1.3,bev=1.4,clip=m)
    L.stroke([(50,48),(40,110)],4,'#ffffff',al=.5,clip=m); L.stroke([(75,30),(75,196)],4.4,'#6d9468',clip=m); L.stroke([(32,118),(118,118)],4.4,'#6d9468',clip=m)
    L.shape(box(33,208,117,244,2),'#7ea677',line=2.4,bev=2.6); L.shape(ell(122,176,5.4,5.4),'#e6b557',line=2.4,bev=2); L.shape(box(2,250,148,261,2),'#cbbba0',line=3.2,bev=3); save(L,'gdoor')

# ── windows and everything for the outside; 120 units to the metre, squares are 60 ──
def view(L,m,x0,y0,x1,y1,night,seed=0):                                            # what you see through the glass
    r=random.Random(seed); H=y1-y0; W=x1-x0; MX=.5 if W>100 else .64 if W<80 else .62
    L.shape(rect(x0-4,y0-4,x1+4,y1+4),'#3f5688' if night else '#a5d3df',line=0,bev=0,ga=.22,g=(0,1),clip=m)
    if night:
        for i in range(9): L.shape(ell(x0+r.uniform(.06,.94)*W,y0+r.uniform(.05,.5)*H,1.5,1.5),'#fff3cf',line=0,bev=0,ga=0,clip=m)
        L.shape(ell(x0+W*MX,y0+H*.24,9,9),'#fff0c0',line=0,bev=0,ga=0,clip=m); L.shape(ell(x0+W*MX+5,y0+H*.24-3,8,8),'#3f5688',line=0,bev=0,ga=0,clip=m)
    else:
        for cx,cy,q in((.28,.2,1.),(.74,.36,.8)):
            for dx,dy,R in((-13,2,8),(0,-2,11),(13,2,8)): L.shape(ell(x0+W*cx+dx*q,y0+H*cy+dy*q,R*q*1.3,R*q*.75),'#fbf4e2',line=0,bev=0,ga=0,clip=m)
    for y,h,c,k in((.62,9,'#8fb08a',.0),(.76,7,'#6f9658',1.9)):
        q=[(x0-6+(W+12)*t,y0+H*y-h*math.sin(t*4.2+k+seed)) for t in np.linspace(0,1,16)]; L.shape(q+[(x1+6,y1+6),(x0-6,y1+6)],mix(c,'#2b3a63',.62) if night else c,line=0,bev=0,ga=.12,clip=m); L.stroke(q,1.5,mix(c,'#2b3a63',.35) if night else mix(c,'#fff0c0',.45),al=.7,clip=m)
def tree(L,m,x,y,k,night):                                                         # a round tree out on the hill
    d=lambda c:mix(c,'#2b3a63',.6) if night else c
    L.stroke([(x,y+2),(x,y-13*k)],3.4*k,d('#8a5a34'),clip=m)
    for dx,dy,R in((-6,-15,8),(6,-15,8),(0,-22,9.5)): L.shape(ell(x+dx*k,y+dy*k,R*k,R*k*.92),d('#5f8f4c'),line=0,bev=0,ga=.1,clip=m)
    for dx,dy in((-4,-24),(4,-18),(-8,-15)): L.shape(ell(x+dx*k,y+dy*k,3.2*k,2.3*k),d('#86b266'),line=0,bev=0,ga=0,clip=m)
def blooms(L,x0,x1,y,seed,n=1.):                                                   # a neat row of flowers: a low bank of leaves, every bloom whole and clear
    r=random.Random(seed); m=int((x1-x0)/17*n); G='#3f6431'
    for row in(0,1):
        k=m*2+row
        for i in range(k+1):
            x=x0+i*(x1-x0)/k; a=-math.pi/2+(x-(x0+x1)/2)/(x1-x0)*1.3+r.uniform(-.3,.3); ln=(17,11)[row]
            L.shape(ell(x+math.cos(a)*ln*.5,y+math.sin(a)*ln*.6,ln*.62,4.6,a),('#6d9a4e','#86b05e')[(i+row)%2],line=1.2,ink=C(G),bev=1.2)
    for i in range(m):
        x=x0+(i+.5)*(x1-x0)/m; q=y-8-(9 if i%2 else 1); c=('#ee8d86','#fff4de','#e6a0bb')[i%3]; ink=mix(c,'#7a2f38',.62)
        for t in range(5): a=t*2*math.pi/5-math.pi/2; L.shape(ell(x+4.7*math.cos(a),q+4.7*math.sin(a),4.5,4.1,a),c,line=1.2,ink=ink,bev=1,ga=.06)
        L.shape(ell(x,q,3.1,3.1),'#f2b740',line=1,ink=C('#9a6420'),bev=.8)
def curtains(L,m,x0,y0,x1,y1,col):
    W=x1-x0;H=y1-y0
    for sx in(-1,1):
        X=lambda t:(x0+t*W if sx<0 else x1-t*W)
        q=smooth([(X(-.05),y0-5),(X(.34),y0-5),(X(.29),y0+H*.3),(X(.15),y0+H*.56),(X(.2),y0+H+5),(X(-.05),y0+H+5)],True,7); L.shape(q,col,line=1.9,bev=2.2,clip=m,tex=cloth(.4,3))
        for t in(.07,.16): L.stroke([(X(t+.05),y0),(X(t),y0+H*.52)],1.3,mix(col,'#8a5a3a',.4),al=.6,clip=m,taper=True)
        L.shape(box(min(X(-.02),X(.17)),y0+H*.54,max(X(-.02),X(.17)),y0+H*.59,3,.2),'#e6b557',line=1.5,bev=1.5,clip=m)
def windows():
    arch=lambda x0,x1,y0,yb,k=.5:[(x0,yb)]+[((x0+x1)/2-(x1-x0)/2*math.cos(t),y0+(x1-x0)*k-(x1-x0)*k*math.sin(t)) for t in np.linspace(0,math.pi,26)]+[(x1,yb)]
    for night in(0,1):
        n='_n' if night else ''
        # the plain one: four panes, cream frame, check curtains and a sill
        L=Layer(132,160); L.shape(box(6,6,126,146,1),'#f0e2c4',line=3.2,bev=4); g=rnd(rect(18,18,114,136),2); L.shape(g,'#a5d3df',line=2.6,bev=0); m=L.clipmask(g); view(L,m,18,18,114,136,night,1); tree(L,m,84,112,1.25,night)
        L.shape(rect(63,14,69,140),'#f0e2c4',line=2,bev=1.8,clip=m); L.shape(rect(14,72,118,78),'#f0e2c4',line=2,bev=1.8,clip=m); curtains(L,m,18,18,114,136,'#f0b9a4'); L.shape(box(1,142,131,156,2),'#e2cfa8',line=3,bev=3.4); save(L,'win_square'+n)
        # a tall arched one in warm wood
        L=Layer(126,196); L.shape(arch(5,121,5,182),'#b8733c',line=3.4,bev=4.6,tex=grain(math.pi/2,.9)); g=arch(18,108,18,172); L.shape(g,'#a5d3df',line=2.6,bev=0); m=L.clipmask(g); view(L,m,18,18,108,172,night,4); tree(L,m,40,140,1.7,night); tree(L,m,90,128,1.1,night)
        L.shape(rect(60,12,66,176),'#b8733c',line=2,bev=1.8,clip=m); L.shape(rect(14,64,112,70),'#b8733c',line=2,bev=1.8,clip=m); L.shape(rect(14,117,112,122),'#b8733c',line=1.9,bev=1.6,clip=m)
        L.shape(box(0.8,178,125,192,2),'#cc8a4e',line=3,bev=3.4); save(L,'win_arch'+n)
        # a round one
        L=Layer(104,104); L.shape(ell(52,52,48,48),'#b8733c',line=3.4,bev=4.6); g=ell(52,52,36,36); L.shape(g,'#a5d3df',line=2.6,bev=0); m=L.clipmask(g); view(L,m,16,16,88,88,night,2); tree(L,m,72,74,1.,night)
        L.shape(rect(49,12,55,92),'#b8733c',line=2,bev=1.8,clip=m); L.shape(rect(12,49,92,55),'#b8733c',line=2,bev=1.8,clip=m); save(L,'win_round'+n)
        # a wide one with green shutters and a box of flowers
        L=Layer(236,176)
        for a,b in((5,55),(181,231)):
            L.shape(box(a,10,b,134,a),'#7c9f74',line=3,bev=3.4); [L.shape(box(a+8,y,b-8,y+7,int(y),.2,1),'#90b286',line=1.3,ink=C('#52734c'),bev=1.6) for y in np.arange(20,120,12.6)]
        L.shape(box(52,4,184,140,3),'#f0e2c4',line=3.2,bev=4); g=rnd(rect(64,16,172,130),2); L.shape(g,'#a5d3df',line=2.6,bev=0); m=L.clipmask(g); view(L,m,64,16,172,130,night,7); tree(L,m,84,96,1.2,night); tree(L,m,154,92,1.,night)
        for x in(97,133): L.shape(rect(x,12,x+6,134),'#f0e2c4',line=2,bev=1.8,clip=m)
        L.shape(rect(60,52,176,58),'#f0e2c4',line=2,bev=1.8,clip=m)
        blooms(L,56,180,144,5); L.shape(box(48,141,188,168,4),'#b8733c',line=3,bev=4,tex=grain(0,.8)); L.stroke([(56,155),(180,155.6)],1.3,'#8f5429',al=.6); save(L,'win_flower'+n)
def outside_():
    # white pickets: two to a square, so a run of them joins up. The top of the picture is 40 above the square's own top.
    L=Layer(60,100)
    for y in(46,76): L.shape(rect(-9,y,69,y+8),'#e6d6b4',line=2.4,bev=2.4)
    for x in(6,36): L.shape(wob([(x,99),(x,30),(x+9,18),(x+18,30),(x+18,99)],.3,x),'#f6ead0',line=2.8,bev=3)
    save(L,'fence')
    L=Layer(60,100); L.shape(rect(-9,90,69,96),'#4d4a52',line=2.2,bev=1.8)          # a balcony rail: thin iron under a wooden hand rail
    for x in(8,28,48): L.shape(rect(x,26,x+4.4,92),'#4d4a52',line=1.7,bev=1.5); L.shape(ell(x+2.2,58,5.2,5.2),'#5f5b66',line=1.8,bev=1.8)
    L.shape(rect(-9,16,69,28),'#b8733c',line=2.6,bev=3); save(L,'rail')
    L=Layer(60,60); L.shape(rect(-9,3,69,17),'#c98a50',line=2.8,bev=3); L.stroke([(-4,10),(64,10.4)],1.2,'#96592c',al=.6); L.shape(rect(-9,17,69,25),'#a9683a',line=2.4,bev=2); save(L,'deck')      # a balcony floor: boards on a beam
    L=Layer(120,110); L.shape(smooth([(6,98),(18,98),(26,72),(48,44),(104,14),(104,2),(88,2),(36,26),(12,56)],True,7),'#a9683a',line=2.8,bev=3.4); L.shape(box(2,2,15,106,1,.2),'#b8733c',line=2.8,bev=3); save(L,'brace')      # and the bracket that carries it
    L=Layer(120,110)                                                                # the balcony's own picture in the bar
    for x in(26,46,66,86): L.shape(rect(x,24,x+5,62),'#4d4a52',line=1.8,bev=1.5)
    L.shape(rect(16,14,108,26),'#b8733c',line=2.8,bev=3); [L.shape(box(x,8,x+11,64,1,.2),'#f0e2c4',line=2.8,bev=3) for x in(10,101)]
    L.shape(smooth([(14,104),(24,104),(34,84),(62,74),(62,66),(14,66)],True,6),'#a9683a',line=2.6,bev=3); L.shape(box(4,60,116,74,2,.2),'#c98a50',line=2.8,bev=3); save(L,'balcony')
    L=Layer(30,108); L.shape(box(6,18,24,107,1,.3),'#f0e2c4',line=2.8,bev=3); L.shape(box(2,13,28,22,2,.3),'#e2cfa8',line=2.6,bev=2.4); L.shape(ell(15,8,6.4,6.2),'#f0e2c4',line=2.4,bev=2.4); save(L,'post')
    L=Layer(60,60); L.shape(rect(18,-9,42,69),'#efe0c0',line=2.8,bev=4); [L.stroke([(x,-2),(x,62)],1.6,'#bfa67e',al=.75) for x in(25,30,35)]; save(L,'pillar')
    L=Layer(60,24); L.shape(box(3,1.6,57,10,1,.2),'#e2cfa8',line=2.6,bev=2.6); L.shape(rnd([(8,10),(52,10),(44,22),(16,22)],2),'#efe0c0',line=2.4,bev=2.4); save(L,'pillar_top')
    L=Layer(60,24); L.shape(box(12,2,48,12,1,.2),'#efe0c0',line=2.4,bev=2.4); L.shape(box(4,11,56,23,2,.2),'#d3c09a',line=2.6,bev=2.8); save(L,'pillar_foot')
    # the chimney: courses of brick, a stone cap and a clay pot. Its foot goes behind the roof.
    L=Layer(96,190); L.shape(rnd([(35,30),(61,30),(65,6),(31,6)],2),'#c9764f',line=2.8,bev=3.4); L.shape(box(28,3,68,12,2,.2),'#d98a60',line=2.4,bev=2.4)
    b=rect(18,42,78,188); L.shape(b,'#d9bd98',line=0,bev=0,ga=0); m=L.clipmask(b); r=random.Random(3)
    for j in range(16):
        for i in range(-1,4): x=18+i*24+(j%2)*12; L.shape(box(x+1,43+j*9.6,x+23,43+j*9.6+8.2,j*7+i,.3,1.2),mix('#b4573f','#cf7a58',r.random()),line=0,bev=1.6,hi=.35,lo=.3,ga=.06,clip=m)
    L.stroke([(18,42),(18,188)],3,'#3a2015'); L.stroke([(78,42),(78,188)],3,'#3a2015'); L.shape(box(9,28,87,43,4),'#d8c6a6',line=3,bev=3.4); save(L,'chimney')
    L=Layer(72,60)                                                                  # one puff of smoke: a small cloud
    for x,y,q in((22,36,15),(38,24,17),(52,36,14),(37,40,15)): L.shape(ell(x,y,q+1.6,q+1.6),'#c9b8ac',line=0,bev=0,ga=0)
    for x,y,q in((22,35,14.4),(38,23,16.4),(52,35,13.4),(37,38,14.4)): L.shape(ell(x,y,q,q),'#fbf3e6',line=0,bev=0,ga=0)
    for x,y,q in((30,42,9),(48,41,7)): L.shape(ell(x,y,q*1.3,q*.7),'#eadccd',line=0,bev=0,ga=0)
    save(L,'puff')
    # a long wooden box of flowers that stands on the ground, a step or a balcony
    L=Layer(150,92); blooms(L,16,134,48,11,.95); [L.shape(box(x,80,x+14,91,x,.2),'#8a5228',line=2.4,bev=2) for x in(18,118)]
    L.shape(box(6,44,144,84,4),'#b8733c',line=3.2,bev=4.4,tex=grain(0,.9)); L.stroke([(14,64),(136,64.6)],1.6,'#8f5429',al=.7); [L.shape(box(x,42,x+9,86,x,.2),'#cc8a4e',line=2.4,bev=2.2) for x in(18,123)]; save(L,'flowerbox')

def rugs_():
    """Rugs from the side. A long low band: far edge short, near edge long, with a thin edge of its own thickness."""
    SETS={'red':('#bf5140','#eeb792','#f6dcae'),'green':('#7d9a5c','#d6cf9c','#f2e6b8'),'cream':('#f2b9a0','#ffe6c2','#fff6e0'),'purple':('#9a7eb4','#dcc4d2','#f3e2dc')}
    for c,(a,b,f) in SETS.items():
        def flower(L,x,y,q,m):
            for i in range(6): t=i*math.pi/3+.3; L.shape(ell(x+math.cos(t)*q,y+math.sin(t)*q*.42,q*.6,q*.3),f,line=0,bev=0,ga=0,clip=m)
            L.shape(ell(x,y,q*.42,q*.24),mix(a,'#7a3a20',.25),line=0,bev=0,ga=0,clip=m)
        W=216; L=Layer(W,36); r=random.Random(4)                                     # the long one, with fringe
        for i in range(8):
            t=(i+.5)/8; y=6+t*22
            for s in(-1,1): x=W/2+s*(82+t*17); L.stroke([(x,y),(x+s*(7+r.random()*2),y+1.6)],2.6,'#6b4a34'); L.stroke([(x,y),(x+s*(6+r.random()*2),y+1.4)],1.3,f)
        L.shape(rnd([(8,27),(W-8,27),(W-8,32.5),(8,32.5)],2),mix(a,'#5a2a30',.22),line=1.7,bev=0,ga=0); q=rnd([(27,4),(W-27,4),(W-8,28.5),(8,28.5)],2); L.shape(q,b,line=1.5,bev=0,ga=0); m=L.clipmask(q)
        L.shape([(35,7.4),(W-35,7.4),(W-21,24.6),(21,24.6)],a,line=0,bev=0,ga=.1,clip=m); L.stroke([(40,9.6),(W-40,9.6),(W-29,22.2),(29,22.2)],1.2,b,closed=True,clip=m)
        for x,q2 in((W/2,9),(W/2-44,6.4),(W/2+44,6.4)): flower(L,x,16,q2,m)
        for x in(W/2-22,W/2+22,W/2-66,W/2+66): L.shape([(x-6,16),(x,13.4),(x+6,16),(x,18.6)],b,line=0,bev=0,ga=0,clip=m)
        save(L,'rug_rug_'+c)
        for n,W,k in(('rugoval',204,3),('runner',150,1)):                                # an oval and a round one: rings of colour
            L=Layer(W,36); w=W/2-6; L.shape(ell(W/2,19.4,w,14.2),mix(a,'#5a2a30',.22),line=1.7,bev=0,ga=0); q=ell(W/2,15.8,w,12.4); L.shape(q,b,line=1.5,bev=0,ga=0); m=L.clipmask(q)
            L.shape(ell(W/2,16.4,w-10,10),a,line=0,bev=0,ga=.1,clip=m); L.stroke(ell(W/2,16.4,w-18,7.8),1.2,b,closed=True,clip=m)
            for i in range(24): t=i*math.pi/12; L.shape(ell(W/2+math.cos(t)*(w-5),16.5+math.sin(t)*11.2,2.2,.9),a,line=0,bev=0,ga=0,clip=m)
            for x,q2 in([(W/2,9)] if k==1 else [(W/2,8.4),(W/2-38,5.6),(W/2+38,5.6)]): flower(L,x,16,q2,m)
            save(L,f'rug_{n}_{c}')

which=sys.argv[1]
if which=='tail': L=Layer(32,22); L.shape([(5,-6),(27,-6),(16,18)],'#fdf0d6',line=2.6,ink='#4a2a10',bev=0,ga=0); save(L,'tail')      # the point under somebody's words
if which=='rugs': rugs_()
if which=='bg': bg()
if which=='blocks': wood_t(); brick_t(); stone_t(); painted_t(); edges()
if which=='walls': walls(); stone_t('w_stone','#a89a86',('#c9bda8','#d9cfba'),1)
if which=='roofs':
    d={}
    for w in range(4,26,2):
        for n,c in(('clay',('#b4573f','#cf7a58')),('slate',('#54708a','#7391a6')),('moss',('#6d7d4c','#90a066'))): d[w]=roof(w,n,c)
    print(d)
if which=='bits': bits()
if which=='flats': shell_t(); gdoor()
if which.startswith('front'): n=int(which[-1]); front(n,*{1:(14,41),2:(12,43),3:(10,45)}[n])

if which=='outside': windows(); outside_()
