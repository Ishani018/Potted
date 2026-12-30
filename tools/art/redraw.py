"""Potted scene redraw. Traces every scene onto a true 2px grid (836 wide), takes the orange cast out,
and hand-redraws the parts that were smeared, grimy or fake-glossy. Usage: redraw.py [names]"""
import sys, random, math
from px import *
from PIL import Image, ImageDraw
R='/Users/ishani/Desktop/Projects/potted/assets/'
def toPIL(b): return Image.fromarray(b[...,::-1])
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16) for i in(0,2,4))
def H(pts): return [(x/2,y/2) for x,y in pts]
def mask(size,polys,holes=()):
    m=Image.new('1',size,0); d=ImageDraw.Draw(m)
    for p in polys: d.polygon(H(p),fill=1)
    for p in holes: d.polygon(H(p),fill=0)
    return m
OAK=dict(b=['#a96a3a','#b17240','#a26435','#b67846'],seam='#7d4826',hi='#c08350',sun=['#e2ab66','#e9b672','#dba25e'],sunseam='#bd8246')
WAL=dict(b=['#83502f','#8a5533','#7c4a2b','#8f5a37'],seam='#5c3520',hi='#9c6540',sun=['#cf935a','#d79d64','#c88a50'],sunseam='#a06838')
def floor(im, polys, holes, back, hor, vx, pal, suns, plank=30, seed=4, shade=True):
    """matte boards in perspective. back=y of far edge, hor=horizon y, vx=vanishing x (picture px)"""
    W,Hh=im.size; m=mask((W,Hh),polys,holes); fl=Image.new('RGB',(W,Hh)); d=ImageDraw.Draw(fl); sf=Image.new('RGB',(W,Hh)); ds=ImageDraw.Draw(sf)
    r=random.Random(seed); hor/=2; vx/=2; y=back/2-6; bottom=Hh; step0=plank/2
    # seams get further apart toward the viewer
    ys=[y]; 
    while ys[-1]<bottom+4: ys.append(ys[-1]+max(3,step0*((ys[-1]-hor)/(bottom-hor))**1.25))
    for a,b in zip(ys,ys[1:]):
        A,B=round(a),round(b); s=((a+b)/2-hor)/(bottom-hor); L=230*s; x=vx-r.random()*L-math.ceil(vx/L+1)*L; last=None
        while x<W+L:
            c=r.choice([i for i in range(4) if i!=last]); last=c
            def X(px,yy): return vx+(px-vx)*((yy-hor)/(((a+b)/2)-hor))
            q=[(X(x,A),A),(X(x+L,A),A),(X(x+L,B),B),(X(x,B),B)]
            d.polygon(q,fill=hx(pal['b'][c])); ds.polygon(q,fill=hx(pal['sun'][c%3]))
            for g in range(int(2+s*3)):     # a few short grain strokes
                gy=r.randint(A+1,max(A+1,B-2)); gx=x+r.random()*L; gl=L*(.08+.14*r.random())
                d.line([(gx,gy),(gx+gl,gy)],fill=hx(pal['b'][(c+2)%4])); ds.line([(gx,gy),(gx+gl,gy)],fill=hx(pal['sun'][(c+1)%3]))
            d.line([(X(x,A),A),(X(x,B),B)],fill=hx(pal['seam'])); ds.line([(X(x,A),A),(X(x,B),B)],fill=hx(pal['sunseam']))
            x+=L
        d.line([(0,B),(W,B)],fill=hx(pal['seam'])); ds.line([(0,B),(W,B)],fill=hx(pal['sunseam']))
        if B-A>5: d.line([(0,B+1),(W,B+1)],fill=hx(pal['hi']))
    if suns:
        sm=mask((W,Hh),suns); fl.paste(sf,(0,0),sm)
    if shade:   # light falloff in small steps: dim by the walls and corners, warm around the sun patches
        a=np.array(fl).astype(float); mm=np.array(m); yy,xx=np.mgrid[0:Hh,0:W]
        top=np.where(mm.any(0),mm.argmax(0),Hh); top=cv2.GaussianBlur(top.astype(np.float32)[None],(0,0),6)[0]
        dep=np.clip((yy-top[None])/(Hh-back/2),0,1); k=.70+.32*dep**.55; k-=.17*np.abs(xx/W-.5)**2*4*(1-.3*dep)
        k-=.10*np.clip((dep-.72)/.28,0,1)             # and dim again right in front of us
        if suns:
            glow=cv2.GaussianBlur(np.array(mask((W,Hh),suns)).astype(np.float32),(0,0),26); glow=glow/max(.01,glow.max()); 
            streak=cv2.GaussianBlur(np.array(mask((W,Hh),suns)).astype(np.float32),(0,0),9)
        else: glow=streak=np.zeros((Hh,W))
        B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16-.47
        q=lambda v,n:np.round(v*n+B4[yy%4,xx%4]*.55)/n   # stepped, with a light weave so the steps don't band
        a*=q(k,22)[...,None]; g=q(glow*.22+streak*.10,24)[...,None]; a+=a*g*np.array([1.15,.95,.55])
        for n,c in((3,.62),(7,.82)): a[(yy>=top[None])&(yy<top[None]+n)&mm]*=c
        if suns: sm=np.array(mask((W,Hh),suns)); a[sm]=a[sm]*.55+np.array(sf).astype(float)[sm]*.52
        fl=Image.fromarray(a.clip(0,255).astype(np.uint8))
    im.paste(fl,(0,0),m); return im
def window_sun(x,y,w,h,sk,nx=2,ny=2,gap=9):
    """light from a paned window lying on the floor: nx*ny slanted panes"""
    out=[]
    for i in range(nx):
        for j in range(ny):
            f=lambda u,v:(x+u*w+sk*v,y+v*h)
            gx=gap/w/2; gy=gap/h/2*.6
            u0,u1=i/nx+gx,(i+1)/nx-gx; v0,v1=j/ny+gy,(j+1)/ny-gy
            out.append([f(u0,v0),f(u1,v0),f(u1,v1),f(u0,v1)])
    return out
# ── fixes, one per scene; im is the traced 836-wide picture ──
def apt1(im,o):
    p=[(0,768),(52,742),(180,697),(212,692),(240,674),(284,674),(284,669),(1440,669),(1440,674),(1488,674),(1672,750),(1672,941),(0,941)]
    return floor(im,[p],[],669,430,836,OAK,window_sun(980,728,360,96,120,3,2)+window_sun(330,690,250,40,40,3,2,7))
def apt2(im,o):
    p=[(0,546),(22,540),(50,524),(160,492),(180,493),(236,472),(276,472),(276,468),(1084,468),(1084,471),(1115,471),(1186,488),(1186,492),(1248,492),(1248,440),(1755,440),(1790,441),(1905,452),(1905,526),(1945,526),(1972,540),(2000,542),(2000,625),(0,625)]
    return floor(im,[p],[],440,250,1000,OAK,window_sun(330,488,240,62,120,3,2,8)+window_sun(680,488,240,62,120,3,2,8)+window_sun(1480,452,170,44,90,3,2,6),plank=26)
def apt3(im,o):
    p=[(0,540),(50,518),(175,502),(200,497),(248,497),(300,493),(672,490),(672,496),(720,496),(750,494),(806,470),(1172,468),(1172,495),(1250,500),(1300,502),(1360,495),(1374,495),(1374,468),(1614,468),(1672,493),(1700,494),(1760,500),(1802,502),(1880,515),(1950,525),(1950,545),(2000,549),(2000,667),(0,667)]
    return floor(im,[p],[],466,270,1000,WAL,window_sun(440,512,210,70,130,4,2,7)+window_sun(930,490,170,58,90,4,2,6)+window_sun(1430,490,170,58,90,4,2,6),plank=26)
def lobby(im,o):
    fl=[(56,765),(90,738),(250,739),(402,692),(300,690),(312,680),(345,678),(402,664),(818,664),(818,698),(860,706),(1190,706),(1200,690),(1215,690),(1236,700),(1250,732),(1276,741),(1302,732),(1322,735),(1322,752),(1335,758),(1385,758),(1392,752),(1392,760),(1672,762),(1672,941),(0,941),(0,768)]
    rug=[(-4,848),(166,769),(1327,769),(1455,877),(-4,877)]
    return floor(im,[fl],[rug],664,430,836,OAK,window_sun(400,690,250,62,150,2,2,9),plank=32)
def nursery(im,o):
    d=ImageDraw.Draw(im); r=random.Random(2); W,Hh=im.size
    # the counter top, drawn board by board, up to the register's outline
    area=mask(im.size,[[(0,800),(78,750),(1396,750),(1390,800),(1386,820),(1415,860),(1415,898),(0,898)]],[[(1384,762),(1412,762),(1412,900),(1384,812)]])
    t=Image.new('RGB',im.size); dt=ImageDraw.Draw(t); B=['#ad6630','#b56e36','#a55f2b','#bb763d']
    ys=[374,384,396,410,427,449]
    for n,(a,b) in enumerate(zip(ys,ys[1:])):
        x=-60+r.randint(0,80); last=9
        while x<W:
            L=r.randint(150,260); c=r.choice([i for i in range(4) if i!=last]); last=c
            dt.rectangle([x,a,x+L,b],fill=hx(B[c])); 
            for g in range(5): gy=r.randint(a+2,b-2); gx=x+r.randint(0,L); dt.line([(gx,gy),(gx+r.randint(8,34),gy)],fill=hx(B[(c+2)%4]))
            dt.line([(x,a),(x,b)],fill=hx('#7c4420')); x+=L
        dt.line([(0,b),(W,b)],fill=hx('#7c4420'))
    dt.rectangle([0,374,W,376],fill=hx('#d99a55')); dt.line([(0,377),(W,377)],fill=hx('#8a4f28'))
    im.paste(t,(0,0),area); d.line(H([(0,800),(78,750),(1396,750)]),fill=hx('#5b3322'))
    # woven runner: cream cloth, sage and rose stripes, short fringe
    q=[(168,812),(1340,812),(1392,882),(116,882)]; c=Image.new('RGB',im.size,hx('#efdfbf')); dc=ImageDraw.Draw(c)
    for y in range(400,445):
        for x in range(50,700):
            if (x+y)%4==0: c.putpixel((x,y),hx('#e6d3ae'))
    for y,col in((409,'#8fa06a'),(410,'#8fa06a'),(413,'#cf8f80'),(431,'#cf8f80'),(434,'#8fa06a'),(435,'#8fa06a')): dc.line([(0,y),(W,y)],fill=hx(col))
    for i in range(22):     # little stitched daisies down the middle
        k=i/21; cx=round((205+k*1100)/2); cy=422
        for dx,dy in((0,-2),(0,2),(-2,0),(2,0),(-1,-1),(1,1),(1,-1),(-1,1)): c.putpixel((cx+dx,cy+dy),hx('#fffaf0') if abs(dx)+abs(dy)==2 and dx*dy==0 else hx('#f6ead2'))
        c.putpixel((cx,cy),hx('#e3a94c')); 
        for dx in(-6,-5,5,6): c.putpixel((cx+dx,cy+1),hx('#8fa06a'))
    im.paste(c,(0,0),mask(im.size,[q]))
    d.line(H(q+[q[0]]),fill=hx('#a88560')); d.line(H([(116,884),(1392,884)]),fill=hx('#7c4420'))
    for x in range(58,696,3): d.line([(x,442),(x,444)],fill=hx('#efdfbf'))
    return im
PANES=[(127,235),(247,348),(361,477),(489,588),(601,711)]
def greenhouse(im,o):
    """the original drawing, traced; the milky glass gets the same clear evening view as the balcony"""
    b=load(R+SC['balcony'][0])[205:421,352:1452]; v=cv2.resize(regrade(b,*SC['balcony'][1]),(590,116),interpolation=cv2.INTER_AREA)
    v=toPIL(pixelate2(v,590,64)); a=np.array(im).astype(float); va=np.array(v).astype(float)
    va=va*.9+np.array([255,236,205])*.1                       # a breath of glass
    yy,xx=np.mgrid[0:116,0:590]
    for x0,x1 in PANES:
        u=(xx+123)+(yy*.62)-x0                                # slanted glints, a wide one and a thin one
        va[((u>52)&(u<72)|(u>78)&(u<83))&(xx+123>=x0)&(xx+123<x1)]*=[.86]*3; va[((u>52)&(u<72)|(u>78)&(u<83))&(xx+123>=x0)&(xx+123<x1)]+=np.array([255,246,228])*.14
        for y0,y1 in((54,110),(115,168)):
            a[y0:y1,x0:x1]=va[y0-53:y1-53,x0-123:x1-123]
            a[y0:y0+3,x0:x1]*=.80; a[y0:y1,x0:x0+2]*=.84       # the frame shades the glass
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
SC={ # name: (file, regrade args, colours, hand fix)
 'main':('ui_comps/mainscreen.jpeg',(.25,1.08,1.06,(2,10)),110,None),
 'map':('ui_comps/mapoftown_v3.jpeg',(.3,1.10,1.12,(1,8)),110,None),
 'home':('homeinsidescreen.png',(.62,1.14,1.06,(4,12)),110,None),
 'greenhouse':('rooms/greenhouse.png',(.75,1.2,1.25,(2,9)),100,greenhouse),
 'balcony':('rooms/balcony.png',(.6,1.14,1.06,(3,10)),100,None),
 'sunroom':('rooms/sunroom.png',(.62,1.14,1.06,(4,12)),100,None),
 'nursery':('shop/nursery_v12.png',(.62,1.10,1.08,(5,14)),120,nursery),
 'counter':('shop/counter.png',(.5,1.18,1.18,(2,9)),110,None),
 'workspace':('shop/workspace_v4.png',(.35,1.08,1.15,(5,12)),96,None),
 'cafe':('ui_comps/cafe4.png',(.66,1.12,1.06,(4,12)),110,None),
 'building':('building/building.png',(.6,1.18,1.15,(5,12)),100,None),
 'lobby':('building/lobby.png',(.6,1.14,1.1,(4,11)),100,lobby),
 'apt1':('building/apt1.png',(.62,1.14,1.08,(3,11)),90,apt1),
 'apt2':('building/apt2.png',(.62,1.14,1.08,(3,11)),90,apt2),
 'apt3':('building/apt3.png',(.55,1.16,1.16,(4,11)),90,apt3),
}
def run(n):
    f,g,c,fix=SC[n]; o=load(R+f); s=toPIL(pixelate2(regrade(o,*g),o.shape[1]//2,c))
    if fix: s=fix(s,o)
    s.save(f'out/{n}.png'); return n
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor as P
    with P(5) as ex: print(list(ex.map(run,sys.argv[1:] or SC)))
