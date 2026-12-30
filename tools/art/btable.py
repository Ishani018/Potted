"""The bouquet table, looked down on: an empty table with a linen cloth, and every loose thing as its own picture:
buckets (back + front, so flowers stand inside), ribbon rack, bow tray, papers, box, bows, ribbons, and the wrapper (back + front, so the picked flowers sit between)."""
from house_out import *
import json,sys
def fibre(k=1.,seed=0):                                  # clean paper / linen: only a fine even grain, no blotches
    def f(X,Y): h,w=X.shape; return (noise(h,w,2.2*S,2.2*S,seed)*.018+noise(h,w,160*S,130*S,seed+1)*.03)*k
    return f
IK=(58,34,20); PI2=2*math.pi; os.makedirs('bt',exist_ok=True); M={}
def save(L,n,out=None):
    a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8)
    if out: x0,y0,x1,y1=[int(v*S) for v in out]
    else: ys,xs=np.where(a>.02); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    cv2.imwrite(f'bt/{n}.png',q[y0:y1,x0:x1]); M[n]=[round(v/S,1) for v in(x0,y0,x1-x0,y1-y0)]
def daisy(L,x,y,r,c='#fffaf0',ctr='#f2c04e',ink=(120,86,52),clip=None,ln=1.1,rot=0):
    for t in np.arange(0,PI2-.01,PI2/5): L.shape(ell(x+math.cos(t+rot)*r*.58,y+math.sin(t+rot)*r*.58,r*.46,r*.46),c,line=ln,ink=ink,bev=1.2,ga=0,clip=clip)
    L.shape(ell(x,y,r*.32,r*.32),ctr,line=ln*.8,ink=(140,90,30),bev=1,ga=0,clip=clip)
def leaf(L,x,y,a,l,c='#7fa65c',w=.34,clip=None,ln=1.1):
    u=np.array([math.cos(a),math.sin(a)]); n=np.array([-u[1],u[0]]); p=np.array([x,y]); f=lambda t,s:p+u*l*t+n*l*s
    L.shape(smooth([f(0,0),f(.35,w*.5),f(.75,w*.38),f(1,0),f(.75,-w*.38),f(.35,-w*.5)],True,5),c,line=ln,ink=C(c)*.45,bev=1.2,ga=.1,clip=clip); L.stroke([f(.12,0),f(.82,0)],ln*.8,C(c)*.7,clip=clip)
def spray(L,x,y,a,l,clip=None,k=1.,cl=None):                                                      # the little painted garland on the floral paper and the box
    u=np.array([math.cos(a),math.sin(a)]); n=np.array([-u[1],u[0]]); P=lambda t,s:np.array([x,y])+u*l*t+n*l*s
    L.stroke(smooth([P(0,0),P(.35,.07),P(.7,-.02),P(1,.05)],False,8),1.7*k,'#7d9a58',clip=clip)
    for i,t in enumerate((.18,.36,.54,.72,.9)): sg=1 if i%2 else -1; leaf(L,*P(t,.03),a+sg*.9,13*k,('#86a85f','#a3bd74')[i%2],clip=clip,ln=.9*k)
    for t,s,c in((.28,.13,'#f0b7a8'),(.64,-.10,'#f3cd74'),(1.0,.05,'#f0b7a8')): L.shape(ell(*P(t,s),3.6*k,3.6*k),c,line=.9*k,ink=C(c)*.5,bev=1,ga=0,clip=clip)
WHAT=sys.argv[1:] or ['table','buckets','rack','tray','paper','box','bows','ribbons','wrap']
if 'table' in WHAT:
    L=Layer(W,H); r=np.random.default_rng(7); n=6; hs=np.cumsum([0]+[H/n]*n)
    for i in range(n): wood(L,[(-20,hs[i]),(W+20,hs[i]),(W+20,hs[i+1]),(-20,hs[i+1])],C('#c08a56')*(1.02,.975,1.0,.965,1.03,.985)[i],0,.32,500+i,1.6,2.2,.35,(0,1),.05,9)
    for i in range(n):
        x=(300,1010,610,1180,180,820)[i]; L.stroke([(x,hs[i]+1),(x,hs[i+1]-1)],1.5,(96,58,32)); [L.shape(ell(x+d,hs[i]+q,2.3,2.3),'#8a5a34',line=.8,bev=0,ga=0) for d in(-12,12) for q in(24,104)]
    L.shape(ell(820,330,1700,900),'#ffe2ae',line=0,bev=0,ga=0,al=.05)
    x0,y0,x1,y1=500,246,1000,594; c=rnd([(x0,y0+2),((x0+x1)/2,y0-1),(x1,y0+1),(x1+2,(y0+y1)/2),(x1,y1),((x0+x1)/2,y1+2),(x0-1,y1),(x0-2,(y0+y1)/2)],7)
    # a clean linen cloth with a scalloped lace edge
    e=[]; st=25
    for (ax,ay),(bx,by) in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))):
        n_=round(math.hypot(bx-ax,by-ay)/st); a0=math.atan2(by-ay,bx-ax)+math.pi
        for i in range(n_): cx,cy=ax+(bx-ax)*(i+.5)/n_,ay+(by-ay)*(i+.5)/n_; rr=math.hypot(bx-ax,by-ay)/n_/2; e+=[(cx+rr*math.cos(a0+t),cy+rr*math.sin(a0+t)) for t in np.linspace(0,math.pi,10)]; 
    L.shadow(e,-5,8,7,.40,(50,26,10)); L.shape(e,'#fffaf0',line=1.7,ink=(138,104,72),bev=2,bk=.3,ga=0)
    for (ax,ay),(bx,by),(nx,ny) in(((x0,y0),(x1,y0),(0,-1)),((x1,y0),(x1,y1),(1,0)),((x1,y1),(x0,y1),(0,1)),((x0,y1),(x0,y0),(-1,0))):
        n_=round(math.hypot(bx-ax,by-ay)/st)
        for i in range(n_): L.shape(ell(ax+(bx-ax)*(i+.5)/n_+nx*5,ay+(by-ay)*(i+.5)/n_+ny*5,2.8,2.8),'#c9a273',line=0,bev=0,ga=0)
    L.shape(c,'#fbf0d9',line=1.3,ink=(196,166,122),bev=0,ga=0)
    L.stroke(rnd(rect(x0+17,y0+17,x1-17,y1-17),8),3.4,'#e79a94',True); L.stroke(rnd(rect(x0+24,y0+24,x1-24,y1-24),7),1.4,'#e79a94',True)
    for X,Y,sx,sy in((x0+44,y0+44,1,1),(x1-44,y0+44,-1,1),(x0+44,y1-44,1,-1),(x1-44,y1-44,-1,-1)):
        for an,l in((math.atan2(sy*.10,sx),30),(math.atan2(sy,sx*.10),30),(math.atan2(sy,sx),22)): leaf(L,X,Y,an,l,'#8db073',w=.30)
        daisy(L,X,Y,14,'#f0a3a0'); daisy(L,X+sx*31,Y+sy*3,7,'#f7d489'); daisy(L,X+sx*3,Y+sy*31,7,'#f7d489')
    cv2.imwrite('rooms/table.png',L.image()[...,:3])
if 'buckets' in WHAT:
    for n,c in(('cream','#f6e4c0'),('sage','#93bd86'),('blue','#8dbbdc')):
        X,Y,R,RY=300,300,72,40; F=Layer(W,H); B=Layer(W,H)
        sh=ell(X-8,Y+66,74,26); B.shadow(sh,-4,4,9,.50,(50,26,10))
        for s in(-1,1): B.stroke(smooth([(X+s*(R-2),Y-6),(X+s*(R+15),Y+2),(X+s*(R+14),Y+24),(X+s*(R-4),Y+26)],False,8),7,IK); B.stroke(smooth([(X+s*(R-2),Y-6),(X+s*(R+15),Y+2),(X+s*(R+14),Y+24),(X+s*(R-4),Y+26)],False,8),3.8,'#d9c49a')
        B.shape(ell(X,Y,R,RY),C(c)*.84,line=2.2,ink=IK,bev=0,ga=0); m=B.clipmask(ell(X,Y,R-3,RY-3)); B.shape([(X-R,Y-RY),(X-R*.25,Y-RY),(X-R*.55,Y+RY),(X-R,Y+RY)],C(c)*.70,line=0,bev=0,ga=0,clip=m)
        B.shape(ell(X,Y+13,R*.90,RY*.84),'#8fc6d8',line=1.4,ink=(66,112,130),bev=0,ga=0,clip=m); w_=B.clipmask(ell(X,Y+13,R*.90,RY*.84))*m; B.shape(ell(X+10,Y+22,R*.80,RY*.70),'#a9d8e4',line=0,bev=0,ga=0,clip=w_); B.stroke(smooth([(X+4,Y+2),(X+22,Y+4),(X+38,Y+11)],False,8),2.6,'#eefafc',clip=w_); B.stroke(smooth([(X-34,Y+24),(X-20,Y+31),(X-4,Y+33)],False,8),2.,'#d6f0f5',clip=w_)
        e=ell(X,Y,R,RY,0,60); lo=[q for q in(np.array([X+R*math.cos(t),Y+RY*math.sin(t)]) for t in np.linspace(0,math.pi,40))]; foot=[(X+R*.76*math.cos(t),Y+50+26*math.sin(t)) for t in np.linspace(math.pi,0,40)]; body=lo+foot
        F.shape(body,c,line=0,bev=0,ga=0); m=F.clipmask(body); F.shape(smooth([(X-R*.36,Y),(X-R*.42,Y+50),(X-R*.10,Y+90),(X-R*1.3,Y+90),(X-R*1.3,Y)],True,6),C(c)*.84,line=0,bev=0,ga=0,clip=m); F.stroke(smooth([(X+R*.80,Y+34),(X+R*.74,Y+48),(X+R*.62,Y+60)],False,8),4.,'#ffffff',clip=m,al=.6)
        F.stroke([(X+R*.93*math.cos(t),Y+17+RY*.92*math.sin(t)) for t in np.linspace(math.pi,0,40)],2.6,C(c)*.70 if n!='cream' else '#e79a94',clip=m); F.stroke(body,2.2,IK,True)
        rim=[(X+R*math.cos(t),Y+RY*math.sin(t)) for t in np.linspace(-.05,math.pi+.05,44)]; F.stroke(rim,7.6,IK); F.stroke(rim,4.4,np.minimum(C(c)*.55+255*.45,255))
        box_=(X-110,Y-46,X+94,Y+118); save(B,f'bucket_{n}_back',box_); save(F,f'bucket_{n}_front',box_)
RB=[('red','#c8413f'),('pink','#f09ab4'),('cream','#f4e6c8'),('pinkfloral','#f6c3cf'),('green','#5f9150'),('creamfloral','#f7ecd2')]; RC=dict(RB)
def floral(L,x0,x1,y0,y1,clip,k=1.,seed=1,step=17):
    q=np.random.default_rng(seed); j=0
    for yy in np.arange(y0+6,y1,step*.8):
        for xx in np.arange(x0+(j%2)*step*.5,x1,step): x,y=xx+q.uniform(-2,2),yy+q.uniform(-1.5,1.5); [L.shape(ell(x+math.cos(t)*3*k,y+math.sin(t)*3*k,2.3*k,2.3*k,0,8),'#d0607a',line=0,bev=0,ga=0,clip=clip) for t in np.arange(0,6.2,1.26)]; L.shape(ell(x,y,1.7*k,1.7*k,0,8),'#f5d27a',line=0,bev=0,ga=0,clip=clip); L.stroke([(x+4*k,y+4*k),(x+8*k,y+6*k)],2.*k,'#7f9f62',clip=clip)
        j+=1
if 'rack' in WHAT:
    L=Layer(W,H); x0,y0,x1,y1=1022,102,1304,290; WD='#a9683a'; o=rnd(rect(x0,y0,x1,y1),8); L.shadow(o,-7,9,8,.46,(50,26,10)); L.shape(o,WD,line=2.1,ink=IK,bev=5,ga=.08,tex=grain(0,.35,3)); i_=rect(x0+13,y0+13,x1-13,y1-13); L.shape(i_,C(WD)*.58,line=1.7,ink=IK,bev=0,ga=.05,tex=grain(0,.35,4)); m=L.clipmask(i_); L.shape(rect(x0,y0,x1,y0+26),(30,14,8),line=0,bev=0,ga=0,al=.4,soft=6,clip=m); L.shape(rect(x1-26,y0,x1,y1),(30,14,8),line=0,bev=0,ga=0,al=.35,soft=6,clip=m)
    order=['red','pink','cream','pinkfloral','creamfloral','green']
    for row,Y in enumerate((151,239)):
        L.shape(rect(x0+13,Y-4,x1-13,Y+4),'#c79660',line=1.4,ink=IK,bev=2)
        for i in range(3):
            n=order[row*3+i]; c=RC[n]; X=1077+i*86; a,h=37,33; L.shadow(rect(X-a,Y-h,X+a,Y+h),-4,6,5,.5,(24,12,6),clip=m); b=rect(X-a+6,Y-h*.82,X+a-6,Y+h*.82); L.shape(b,c,line=1.7,ink=C(c)*.42,bev=0,ga=0); mm=L.clipmask(b)
            L.shape(rect(X-a,Y+h*.25,X+a,Y+h),C(c)*.74,line=0,bev=0,ga=0,clip=mm,al=.75,soft=4); L.shape(rect(X-a,Y-h*.55,X+a,Y-h*.2),np.minimum(C(c)*1.13+14,255),line=0,bev=0,ga=0,clip=mm,al=.8,soft=3); [L.stroke([(X-a+7,Y+h*u),(X+a-7,Y+h*u+1)],1.,C(c)*.68,al=.55) for u in np.linspace(-.6,.6,6)]
            if 'floral' in n: floral(L,X-a+13,X+a-9,Y-h*.8,Y+h*.7,mm,1.05,i)
            for s in(-1,1): L.shape(rnd(rect(X+s*(a-3)-5.5,Y-h,X+s*(a-3)+5.5,Y+h),5),'#d09a5e',line=1.7,ink=IK,bev=3,ga=.1,tex=grain(90,.35,i))
    save(L,'rack')
if 'reels' in WHAT:
    for n,c in RB:
        L=Layer(W,H); X,Y,a,h=300,300,74,66; b=rect(X-a+12,Y-h*.82,X+a-12,Y+h*.82); L.shape(b,c,line=3,ink=C(c)*.42,bev=0,ga=0); m=L.clipmask(b); L.shape(rect(X-a,Y+h*.25,X+a,Y+h),C(c)*.74,line=0,bev=0,ga=0,clip=m,al=.75,soft=7); L.shape(rect(X-a,Y-h*.55,X+a,Y-h*.2),np.minimum(C(c)*1.13+14,255),line=0,bev=0,ga=0,clip=m,al=.8,soft=5); [L.stroke([(X-a+14,Y+h*u),(X+a-14,Y+h*u+1)],1.6,C(c)*.68,al=.55) for u in np.linspace(-.6,.6,6)]
        if 'floral' in n: floral(L,X-a+22,X+a-16,Y-h*.8,Y+h*.7,m,1.9,1,32)
        for s in(-1,1): L.shape(rnd(rect(X+s*(a-6)-11,Y-h,X+s*(a-6)+11,Y+h),9),'#d09a5e',line=3,ink=IK,bev=5,ga=.1,tex=grain(90,.35,3))
        save(L,f'reel_{n}')
if 'tray' in WHAT:
    L=Layer(W,H); x0,y0,x1,y1=1022,372,1340,584; WD='#b57643'; o=rnd(rect(x0,y0,x1,y1),12); L.shadow(o,-7,9,8,.46,(50,26,10)); L.shape(o,WD,line=2.1,ink=IK,bev=5,ga=.08,tex=grain(0,.35,9)); i_=rnd(rect(x0+15,y0+15,x1-15,y1-15),6); L.shape(i_,'#efdcc0',line=1.8,ink=IK,bev=0,ga=.05,tex=fibre(2.2,6)); m=L.clipmask(i_)
    for k in range(-14,40): L.stroke([(x0+k*15,y0),(x0+k*15-90,y1)],1.0,'#e3bfae',al=.75,clip=m)
    for a_ in(rect(x0,y0,x1,y0+27),rect(x1-27,y0,x1,y1)): L.shape(a_,(70,36,20),line=0,bev=0,ga=0,al=.38,soft=6,clip=m)
    for x in(x0+7.5,x1-7.5): L.shape(rnd(rect(x-3,(y0+y1)/2-24,x+3,(y0+y1)/2+24),3),'#5b3620',line=1.2,ink=IK,bev=0,ga=0)
    save(L,'tray')
if 'paper' in WHAT:
    for n in('kraft','floral'):
        L=Layer(W,H); r=np.random.default_rng(5 if n=='kraft' else 8); x0,y0,w,h=200,150,420,370; q=[]
        for (ax,ay),(bx,by) in(((x0,y0),(x0+w,y0)),((x0+w,y0),(x0+w,y0+h)),((x0+w,y0+h),(x0,y0+h)),((x0,y0+h),(x0,y0))):
            for t in np.linspace(0,1,9)[:-1]: k=0 if t==0 else r.uniform(-2.6,2.6); q.append((ax+(bx-ax)*t+k*(ay!=by),ay+(by-ay)*t+k*(ax!=bx)))
        q=rnd(q,3); c='#d6a66b' if n=='kraft' else '#fbf0d6'; L.shape(q,c,line=2.6,ink=(116,74,40) if n=='kraft' else (150,112,72),bev=4,bk=.45,ga=.09,g=(-1,.6),tex=fibre(1.2,9)); m=L.clipmask(q)
        for (a,b,s) in(((x0+w*.32,y0-5),(x0+w*.30,y0+h+5),1),((x0-5,y0+h*.52),(x0+w+5,y0+h*.50),1),((x0+w*.66,y0-5),(x0+w*.68,y0+h+5),-1)):             # soft folds from being kept flat in a pile
            v=np.array(b)-np.array(a); nn=np.array([-v[1],v[0]])/np.linalg.norm(v); L.shape([a,b,np.array(b)+nn*14,np.array(a)+nn*14],C(c)*.86,line=0,bev=0,ga=0,al=.20,soft=5,clip=m); L.shape([a,b,np.array(b)-nn*10,np.array(a)-nn*10],'#fffdf4',line=0,bev=0,ga=0,al=.13,soft=4,clip=m)
        if n=='floral':
            L.stroke(rnd(rect(x0+17,y0+17,x0+w-17,y0+h-17),5),1.8,'#c9b98a',True,al=.8)
            for sx,sy in((0,0),(1,0),(0,1),(1,1)):
                X,Y=x0+(34 if not sx else w-34),y0+(34 if not sy else h-34); dx=1 if not sx else -1; dy=1 if not sy else -1
                spray(L,X+dx*8,Y,0 if dx>0 else math.pi,96,m,1.25); spray(L,X,Y+dy*8,math.pi/2*dy,84,m,1.25); daisy(L,X,Y,20,ln=1.5,clip=m,rot=.3); daisy(L,X+dx*30,Y+dy*3,12,'#f3b0ae',ln=1.3,clip=m)
        save(L,f'paper_{n}')
if 'box' in WHAT:
    K='#d9a868'; IN='#b98247'
    def deco(L,m,x0,x1,y0,y1): spray(L,x0+20,y1-8,-1.15,(y1-y0)*.95,m,1.5); spray(L,x1-20,y1-8,-1.99,(y1-y0)*.95,m,1.5); daisy(L,x0+34,y0+(y1-y0)*.42,17,ln=1.5,clip=m); daisy(L,x1-34,y0+(y1-y0)*.42,17,ln=1.5,clip=m,rot=.4)
    x0,x1,y0,y1=200,560,300,480
    L=Layer(W,H); top=rnd(rect(x0,y0,x1,y1),6); fr=[(x0+3,y1-3),(x1-3,y1-3),(x1-8,y1+62),(x0+8,y1+62)]; L.shape(fr,C(K)*.84,line=2.8,ink=IK,bev=4,ga=.10,tex=fibre(1.,3)); L.shape(top,K,line=2.8,ink=IK,bev=5,bk=.6,ga=.10,g=(-1,.5),tex=fibre(1.,4)); m=L.clipmask(top); L.stroke([(x0+8,y1-9),(x1-8,y1-9)],1.6,C(K)*.76); deco(L,m,x0+6,x1-6,y0,y1); X=(x0+x1)/2; L.shape([(X-24,y1-3)]+[(X-24*math.cos(t),y1-3+20*math.sin(t)) for t in np.linspace(0,math.pi,20)],C(IN)*.6,line=2.4,ink=IK,bev=0,ga=0)
    daisy(L,X,y0+(y1-y0)*.46,25,'#f3b0ae',ln=1.8); leaf(L,X-20,y0+(y1-y0)*.5,2.9,30,ln=1.5); leaf(L,X+20,y0+(y1-y0)*.5,.25,30,ln=1.5); save(L,'box_top')
    def openbox(L,lid):
        if lid=='open': lb=[(x0+18,y0),(x1-18,y0),(x1+4,y0-104),(x0-4,y0-104)]; L.shape(lb,C(K)*.93,line=2.8,ink=IK,bev=5,ga=.12,g=(0,1),tex=fibre(1.,5)); [L.shape([(xa,y0+8),(xa,y1-4),(xb,y1+26),(xb,y0-14)],C(K)*(1.0 if xb>xa else .90),line=2.8,ink=IK,bev=5,ga=.10,tex=fibre(1.,6)) for xa,xb in((x0+4,x0-62),(x1-4,x1+62))]
        L.shape(rect(x0,y0,x1,y1),IN,line=2.8,ink=IK,bev=0,ga=.1); m=L.clipmask(rect(x0+2,y0+2,x1-2,y1)); L.shape(rect(x0,y0,x1,y0+40),C(IN)*.62,line=0,bev=0,ga=0,al=.7,soft=7,clip=m)
        r=np.random.default_rng(3); t=[]; 
        for a in np.linspace(0,PI2,26,endpoint=False): k=1+(.045 if int(a*100)%2 else -.045)+r.uniform(-.03,.03); t.append(((x0+x1)/2+158*k*np.sign(math.cos(a))*abs(math.cos(a))**.5,(y0+y1)/2+10+74*k*np.sign(math.sin(a))*abs(math.sin(a))**.5))
        t=smooth(t,True,3); L.shadow(t,0,4,6,.4,(50,26,10),clip=m); L.shape(t,'#fdf1e2',line=1.9,ink=(170,126,96),bev=6,bk=.8,ga=.06,clip=m); [L.stroke(smooth([((x0+x1)/2+u*150,y0+38+v*20),((x0+x1)/2+u*112,y0+62+v*24),((x0+x1)/2+u*96+8,y0+100-v*8)],False,6),1.7,'#e4c9b2') for u,v in((-.9,0),(-.4,.5),(.3,.2),(.8,.4),(.55,1.4),(-.7,1.5))]
        f=[(x0-2,y1-4),(x1+2,y1-4),(x1-6,y1+58),(x0+6,y1+58)]; L.shape(f,C(K)*.90,line=2.8,ink=IK,bev=4,ga=.10,tex=fibre(1.,7)); mm=L.clipmask(f); daisy(L,x0+46,y1+28,14,ln=1.4,clip=mm); daisy(L,x1-46,y1+28,14,ln=1.4,clip=mm); leaf(L,x0+62,y1+30,.2,24,clip=mm); leaf(L,x1-62,y1+30,2.94,24,clip=mm)
    ob=(x0-72,y0-114,x1+72,y1+66); L=Layer(W,H); openbox(L,'open'); save(L,'box_open',ob)
    L=Layer(W,H); openbox(L,'closing'); lb=[(x0-6,y0-20),(x1+6,y0-20),(x1+16,y0+96),(x0-16,y0+96)]; L.shadow(lb,0,14,8,.4,(50,26,10)); L.shape(lb,K,line=2.8,ink=IK,bev=5,ga=.12,g=(0,-1),tex=fibre(1.,8)); m=L.clipmask(lb); deco(L,m,x0,x1,y0-14,y0+88); save(L,'box_closing',ob)
if 'bows' in WHAT:
    for n,c in RB:
        for v in(0,1):
            L=Layer(W,H); X,Y=300,300; c_=C(c); ink=c_*.40; dk=c_*.70; lt=np.minimum(c_*1.10+12,255); fl='floral' in n
            def sh(q,col,sd=0,g=(0,1)):
                L.shape(q,col,line=2.9,ink=ink,bev=6,bk=.75,ga=.16,g=g)
                if fl: m=L.clipmask(q); a=np.array(q); floral(L,a[:,0].min()+8,a[:,0].max(),a[:,1].min()+4,a[:,1].max(),m,1.7,sd,27)
            for s in(-1,1):
                if v==0: t=smooth([(X+s*2,Y),(X+s*28,Y+34),(X+s*50,Y+78),(X+s*62,Y+104)],False,8); w_=19
                else: t=smooth([(X+s*2,Y),(X+s*30,Y+28),(X+s*42,Y+62),(X+s*68,Y+84),(X+s*94,Y+88)],False,8); w_=15
                d=np.gradient(t,axis=0); nn=np.stack([-d[:,1],d[:,0]],1)/np.linalg.norm(d,axis=1,keepdims=True); ww=np.linspace(.45,1,len(t))[:,None]*w_; tip=t[-1]-d[-1]/np.linalg.norm(d[-1])*12; sh(list(t+nn*ww)+[tip]+list((t-nn*ww)[::-1]),c_*.93,s+3)
            for s in(-1,1):
                k=1.0 if v==0 else .9; lo=smooth([(X+s*4,Y-7),(X+s*44*k,Y-46*k),(X+s*88*k,Y-56*k),(X+s*110*k,Y-26*k),(X+s*98*k,Y+20*k),(X+s*50*k,Y+22*k),(X+s*4,Y+9)],True,8); sh(lo,lt,s+7)
                hole=smooth([(X+s*40,Y-7),(X+s*70*k,Y-19*k),(X+s*111*k,Y-24*k),(X+s*100*k,Y+3*k),(X+s*66*k,Y+3)],True,7); m=L.clipmask(lo); L.shape(hole,dk,line=2.2,ink=ink,bev=2,ga=.12,clip=m)
                for a,b in(((8,-3),(34,-13)),((8,3),(32,9))): L.stroke(smooth([(X+s*a[0],Y+a[1]),(X+s*(a[0]+b[0])/2,Y+(a[1]+b[1])/2-1),(X+s*b[0],Y+b[1])],False,5),2.,ink,al=.75)
            L.shape(rnd(rect(X-14,Y-17,X+14,Y+17),9),lt,line=2.9,ink=ink,bev=6,bk=.9,ga=.12); [L.stroke([(X+d,Y-10),(X+d*.7,Y+10)],1.7,dk) for d in(-5,4)]; save(L,f'bow_{n}_{v}')
if 'ribbons' in WHAT:
    for n,c in RB: L=Layer(W,H); q=rect(100,200,1100,289); L.shape(q,c,line=0,bev=0,ga=0); m=L.clipmask(q); L.shape(rect(100,200,1100,222),np.minimum(C(c)*1.1+12,255),line=0,bev=0,ga=0,al=.7,soft=5,clip=m); L.shape(rect(100,262,1100,289),C(c)*.80,line=0,bev=0,ga=0,al=.8,soft=6,clip=m); 'floral' in n and floral(L,112,1096,206,286,m,2.6,3,46); [L.stroke([(100,y),(1100,y)],4.5,C(c)*.45) for y in(202.5,286.5)]; [L.stroke([(100,y),(1100,y)],1.8,np.minimum(C(c)*1.2+20,255),al=.7) for y in(213,276)]; save(L,f'ribbon_{n}',(100,200,1100,289))
if 'wrap' in WHAT:
    OX,OY=380,70; P=lambda q:[(OX+x,OY+y) for x,y in q]; bx=(OX,OY,OX+600,OY+630)
    for n in('kraft','floral'):
        c=C('#d6a66b'); in_=c*.80; ck=(104,64,34); fc=C('#fbf0d6')
        B=Layer(W,H); r=np.random.default_rng(2)
        def sheet(L,q,col,sd,clip=None): L.shape(P(q),col,line=3.4,ink=ck,bev=6,bk=.6,ga=.14,g=(-.6,1),tex=fibre(1.2,sd))
        if n=='floral': sheet(B,[(56,96),(150,22),(214,66),(302,2),(388,64),(462,20),(552,100),(470,330),(300,440),(130,330)],fc,21); mb=B.clipmask(P([(56,96),(150,22),(214,66),(302,2),(388,64),(462,20),(552,100),(470,330),(300,440),(130,330)])); [spray(B,OX+x,OY+y,a,86,mb,1.6) for x,y,a in((92,110,-.75),(222,78,-.7),(330,44,.65),(440,58,.6),(520,120,2.0),(160,56,1.7))]
        q=[(40,150),(104,74),(196,104),(300,46),(404,104),(500,70),(562,152),(474,340),(300,450),(126,340)]; sheet(B,q,in_*1.02,22); m=B.clipmask(P(q)); B.shape(P([(110,250),(300,160),(490,250),(440,420),(300,460),(160,420)]),in_*.70,line=0,bev=0,ga=0,al=.75,soft=26,clip=m); [B.stroke(P([(x0_,y0_),(300,430)]),2.2,in_*.72,al=.6,clip=m) for x0_,y0_ in((104,74),(196,104),(404,104),(500,70))]
        for x,y,a,l in((122,176,-2.2,74),(170,128,-1.95,78),(300,96,-1.57,64),(236,110,-1.8,60),(364,110,-1.3,60),(432,130,-1.2,78),(480,178,-.95,74),(104,226,-2.7,60),(498,228,-.45,60)):         # greenery round the flowers
            u=np.array([math.cos(a),math.sin(a)]); b0=np.array([x,y]); B.stroke(P([b0-u*70,b0+u*l*.8]),4,'#5d7f45')
            for t in(.0,.3,.6,.9): [leaf(B,OX+b0[0]+u[0]*l*t,OY+b0[1]+u[1]*l*t,a+s*.75,36-10*t,('#7fa65c','#6d9650')[int(t*10)%2],.5,ln=2.2) for s in(-1,1)]
        for x,y in((150,92),(208,60),(394,62),(456,96),(88,190),(514,192),(300,34)): [B.shape(ell(OX+x+dx,OY+y+dy,8,8),'#fffaf0',line=2.,ink=(132,104,70),bev=2,ga=0) for dx,dy in((0,0),(17,8),(-13,13),(6,-15))]
        save(B,f'wrap_{n}_back',bx)
        F=Layer(W,H); fl_=[(258,494),(342,494),(396,606),(352,626),(300,612),(250,628),(204,606)]; sheet(F,fl_,c*.95,23); [F.stroke(P([(300+d*.35,508),(300+d,606)]),2.4,c*.62,al=.8) for d in(-58,-26,8,40,66)]
        lft=[(6,196),(96,214),(214,268),(344,344),(400,384),(346,500),(256,500),(176,432),(70,300)]; rgt=[(594,196),(504,214),(386,268),(256,344),(200,384),(254,500),(344,500),(424,432),(530,300)]
        if n=='floral':
            for q,sd in(([(20,160),(112,176),(236,244),(372,340),(300,470),(120,380)],24),([(580,160),(488,176),(364,244),(228,340),(300,470),(480,380)],25)): sheet(F,q,fc,sd)
        F.shadow(P(rgt),-4,6,8,.35,(60,30,12),clip=F.alpha().clip(0,1)); sheet(F,rgt,c,26); m=F.clipmask(P(rgt)); [F.stroke(P([a,(306,492)]),2.2,c*.66,al=.6,clip=m) for a in((548,240),(470,262),(400,300))]
        if n=='floral': spray(F,OX+556,OY+236,2.35,190,m,1.9); daisy(F,OX+486,OY+290,24,ln=2,clip=m)
        F.shadow(P(lft),8,5,9,.42,(60,30,12),clip=m); sheet(F,lft,c*1.04,27); m=F.clipmask(P(lft)); [F.stroke(P([a,(296,492)]),2.2,c*.68,al=.6,clip=m) for a in((52,240),(130,262),(214,306))]
        if n=='floral': spray(F,OX+44,OY+236,.78,250,m,1.9); daisy(F,OX+120,OY+290,24,ln=2,clip=m); daisy(F,OX+236,OY+352,19,'#f3b0ae',ln=2,clip=m); spray(F,OX+190,OY+400,.5,110,m,1.6)
        for y in(490,498,506): F.stroke(P(smooth([(255,y-2),(300,y+5),(345,y-2)],False,8)),7,ck); F.stroke(P(smooth([(255,y-2),(300,y+5),(345,y-2)],False,8)),3.6,'#e3c088')
        save(F,f'wrap_{n}_front',bx)
json.dump(M,open('bt/meta_%s.json'%'_'.join(WHAT[:2]),'w')); print(M)
