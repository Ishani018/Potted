"""Fabric and rug patterns for the furniture, drawn here (tileable where needed)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
T={ # cloth, cloth dark, cream, bloom, bloom dark, heart, leaf, rug ground, rug border
 'green':dict(c='#7d9a62',d='#647f4c',cream='#f3e6cb',b='#e7a08c',bd='#c97763',h='#f4cf73',l='#7c9660',ld='#5d7746',rg='#6f8a58',rb='#efe0c0'),
 'purple':dict(c='#9a83b8',d='#7d679b',cream='#f3e8d8',b='#a287c6',bd='#7f63a8',h='#f2cf7a',l='#8a9f6c',ld='#697f50',rg='#8d76ab',rb='#f0e3cf'),
 'red':dict(c='#bb5148',d='#983b37',cream='#f6e8cf',b='#cc5449',bd='#a03a35',h='#f1c765',l='#7f9560',ld='#5f7646',rg='#a9463f',rb='#f1e0bf'),
 'cream':dict(c='#e3aea2',d='#c98d82',cream='#f8eddc',b='#e79a97',bd='#cf7776',h='#f5d488',l='#9db07e',ld='#7a9060',rg='#e6b9ab',rb='#faf0df'),
}
def flower(d,x,y,r,t,rot=0,n=5,W=512):
    for ox in(-W,0,W):
        for oy in(-W,0,W):
            X,Y=x+ox,y+oy
            if not(-60<X<W+60 and -60<Y<W+60): continue
            for i in range(n):
                a=rot+i*2*math.pi/n; px,py=X+math.cos(a)*r*.62,Y+math.sin(a)*r*.62; q=r*.52
                d.ellipse([px-q,py-q,px+q,py+q],fill=hx(t['b'])); 
                d.ellipse([px-q*.55+math.cos(a)*q*-.3,py-q*.55+math.sin(a)*q*-.3,px+q*.4,py+q*.4],fill=hx(t['bd']))
            q=r*.36; d.ellipse([X-q,Y-q,X+q,Y+q],fill=hx(t['h']))
def leaf(d,x,y,L,a,col,W=512):
    for ox in(-W,0,W):
        for oy in(-W,0,W):
            X,Y=x+ox,y+oy
            if not(-60<X<W+60 and -60<Y<W+60): continue
            ux,uy=math.cos(a),math.sin(a); pts=[]
            for k in range(9): s=k/8; w=math.sin(s*math.pi)*L*.24; pts.append((X+ux*L*s-uy*w,Y+uy*L*s+ux*w))
            for k in range(8,-1,-1): s=k/8; w=math.sin(s*math.pi)*L*.24; pts.append((X+ux*L*s+uy*w,Y+uy*L*s-ux*w))
            d.polygon(pts,fill=hx(col))
def floral(t,name):
    W=512; im=Image.new('RGB',(W,W),hx(t['cream'])); d=ImageDraw.Draw(im); r=random.Random(5)
    P=[(80,90),(300,60),(430,190),(190,230),(60,330),(330,330),(470,440),(200,450)]
    for i,(x,y) in enumerate(P):
        a=r.random()*6.28
        for k in range(3): leaf(d,x+math.cos(a+k*2.1)*22,y+math.sin(a+k*2.1)*22,44,a+k*2.1,t['l'] if k%2 else t['ld'])
        flower(d,x,y,34 if i%2 else 27,t,a)
    for i in range(26):
        x,y=r.randint(0,W),r.randint(0,W)
        if all(math.hypot(min(abs(x-p[0]),W-abs(x-p[0])),min(abs(y-p[1]),W-abs(y-p[1])))>66 for p in P):
            if i%3: leaf(d,x,y,26,r.random()*6.28,t['l'])
            else: d.ellipse([x-8,y-8,x+8,y+8],fill=hx(t['b']))
    im.save(f'tex/{name}_floral.png')
def plaid(t,name):
    W=512; im=Image.new('RGB',(W,W),hx(t['c'])); a=im.load(); import numpy as np
    A=np.zeros((W,W,3),float)+hx(t['c'])
    for k,(p,w,c,o) in enumerate(((0,120,t['d'],.45),(170,26,t['cream'],.55),(256,120,t['d'],.45),(426,26,t['cream'],.55),(210,8,t['h'],.5),(466,8,t['h'],.5))):
        A[p:p+w]=A[p:p+w]*(1-o)+np.array(hx(c))*o; A[:,p:p+w]=A[:,p:p+w]*(1-o)+np.array(hx(c))*o
    Image.fromarray(A.astype('uint8')).save(f'tex/{name}_plaid.png')
def check(t,name):
    W=512; import numpy as np; A=np.zeros((W,W,3),float)+hx(t['cream']); n=W//4
    y,x=np.mgrid[0:W,0:W]; s=((x//n)%2).astype(float)+((y//n)%2); c=np.array(hx(t['c']))
    A=A*(1-s[...,None]*.42)+c*s[...,None]*.42; Image.fromarray(A.astype('uint8')).save(f'tex/{name}_check.png')
def rug(t,name,kind):
    W,H=(1024,640) if kind!='round' else (900,900); S=2; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    def shape(m,c):
        b=[m,m,W-m-1,H-m-1]
        (d.rectangle if kind=='rect' else d.ellipse)(b,fill=hx(c)+(255,))
    g,b=(t['rg'],t['rb'])
    shape(0,b); shape(34,g); shape(84,b); shape(100,g)
    cx,cy=W/2,H/2
    # border of little blooms
    import itertools
    pts=[]
    if kind=='rect':
        for i in range(13): x=59+i*(W-118)/12; pts+= [(x,59),(x,H-59)]
        for i in range(1,7): y=59+i*(H-118)/7; pts+= [(59,y),(W-59,y)]
    else:
        n=34 if kind!='round' else 32
        for i in range(n): a=i*2*math.pi/n; pts.append((cx+math.cos(a)*(W/2-59),cy+math.sin(a)*(H/2-59)))
    for i,(x,y) in enumerate(pts):
        if i%2: d.ellipse([x-13,y-13,x+13,y+13],fill=hx(t['cream'])+(255,)); d.ellipse([x-5,y-5,x+5,y+5],fill=hx(t['h'])+(255,))
        else: leaf(d,x-14,y,28,0,t['ld'],99999)
    # wreath and middle
    for i in range(16):
        a=i*2*math.pi/16; rx,ry=(W*.27,H*.24) if kind!='round' else (W*.26,W*.26); x,y=cx+math.cos(a)*rx,cy+math.sin(a)*ry
        leaf(d,x,y,58,a+1.9,b,99999); leaf(d,x,y,50,a-1.2+3.14,b,99999)
        if i%2==0: flower(d,x,y,25,dict(t,b=t['cream'],bd=t['rb']),a,W=99999)
    flower(d,cx,cy,64,dict(t,b=t['cream'],bd=t['b']),0,8,W=99999)
    if kind=='rect':
        for sx,sy in itertools.product((1,-1),(1,-1)):
            x,y=cx+sx*(W/2-170),cy+sy*(H/2-165)
            for k in range(3): leaf(d,x,y,62,math.atan2(-sy,-sx)+(k-1)*.8+math.pi,b,99999)
            flower(d,x,y,27,dict(t,b=t['cream'],bd=t['rb']),0,W=99999)
    im.save(f'tex/{name}_rug_{kind}.png')
def wicker():
    import numpy as np; W=256; y,x=np.mgrid[0:W,0:W]; c=32; k=((x//c)+(y//(c//2)))%2
    A=np.where(k[...,None]==0,np.array([206,158,92]),np.array([176,124,66])).astype(float)
    A*=(1-.28*(np.abs((x%c)/c-.5)*2)**3)[...,None]; A[(y%(c//2))<3]*=.72; Image.fromarray(A.astype('uint8')).save('tex/wicker.png')
def mirror():
    W,H=256,512; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): k=y/H; d.line([(0,y),(W,y)],fill=(int(196-30*k),int(214-28*k),int(214-16*k)))
    for o,w in((-60,60),(30,18)): d.polygon([(o+260,0),(o+260+w,0),(o+w-20,H),(o-20,H)],fill=(228,238,232))
    im.save('tex/mirror.png')
def fire():
    W=256; im=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(im); r=random.Random(3)
    for c,k in(('#e2622a',1),('#f59a35',.74),('#fde08a',.42)):
        for x,h,w in((60,150,46),(105,215,60),(150,180,56),(198,140,44)):
            h*=k; w*=k; pts=[(x-w*.5,W),(x-w*.62,W-h*.35),(x-w*.12,W-h*.7),(x+w*.08,W-h),(x+w*.3,W-h*.66),(x+w*.62,W-h*.3),(x+w*.5,W)]; d.polygon(pts,fill=hx(c)+(255,))
    im.filter(ImageFilter.GaussianBlur(3)).save('tex/fire.png')
for n,t in T.items(): floral(t,n); plaid(t,n); check(t,n); [rug(t,n,k) for k in('rect','oval','round')]
wicker(); mirror(); fire()
