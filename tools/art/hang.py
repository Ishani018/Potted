"""hanging plants, the way 2D artists block them in: a few big clumps, three tones (shadow / body / light), one outline round the whole mass,
and only a handful of finished leaves. Two pictures per plant: what stands behind the ropes, and what spills over the rim in front."""
import sys,os,json; from paint import *
# soil is 106 units wide in these drawings
INKG=np.array([24,40,26],np.float32); LX,LY=.62,-.78     # evening light: from the upper right, behind the town
PAL=dict(petunia=('#2b5a30','#559437','#a3c846'),jasmine=('#285232','#467f38','#8db845'),bougainvillea=('#345a2b','#5f9434','#aac645'),philodendron=('#2c6533','#5fa53b','#b8d552'),stringofpearls=('#35683a','#6aa648','#bbdc68'))
def lf(L,x,y,a,s,w,col,heart=False,vein=None,al=1.):
    c,q=math.cos(a),math.sin(a); U=[(-.10,-.20),(.04,-.50),(.30,-.54),(.66,-.28),(1,0),(.66,.28),(.30,.54),(.04,.50),(-.10,.20),(.04,0)] if heart else [(0,0),(.16,-.34),(.45,-.50),(.76,-.30),(1,0),(.76,.30),(.45,.50),(.16,.34)]
    T=lambda P:np.array([(x+u*s*c-v*w*q,y+u*s*q+v*w*c) for u,v in P]); L.shape(smooth(T(U),True,4),col,line=0,bev=0,ga=.10,g=(-LX,-LY),al=al)
    if vein is not None: L.stroke(smooth(T([(.05,0),(.5,.04),(.88,0)]),False,4),max(1.,w*.07),vein,al=.8); [L.stroke(T([(u,.02),(u+.16,sg*.26)]),max(.8,w*.045),vein,al=.55) for u in(.26,.48) for sg in(-1,1)]
def clump(L,x,y,rx,ry,pal,r,size,heart=False,down=.4,asp=.72,tone=(1,1,1)):
    """a ball of leaves: shadow leaves make the shape, body leaves cover most of it, light leaves sit only on the side that faces the sun"""
    P=[C(c) for c in pal]; n=max(6,int((rx*ry)/(size*size)*7))
    def at(u,a): return x+math.cos(a)*rx*u,y+math.sin(a)*ry*u
    for i in range(int(n*1.3)): a=i/(n*1.3)*2*math.pi+r.uniform(-.2,.2); X,Y=at(r.uniform(.62,.98),a); lf(L,X,Y,math.atan2(math.sin(a)+down,math.cos(a)),size*r.uniform(.8,1.15),size*asp,P[0]*tone[0]*r.uniform(.93,1.07),heart)
    L.shape(ell(x,y,rx*.86,ry*.86),P[0]*.92,line=0,bev=0,ga=0)
    for i in range(int(n*1.25)): a=r.uniform(0,6.283); u=r.random()**.6*.86; X,Y=at(u,a); X+=LX*rx*.10; Y+=LY*ry*.12; lf(L,X,Y,math.atan2(math.sin(a)*u+down,math.cos(a)*u+r.normal(0,.25)),size*r.uniform(.8,1.1),size*asp,P[1]*tone[1]*r.uniform(.92,1.08),heart)
    for i in range(int(n*.62)): a=math.atan2(LY,LX)+r.normal(0,.62); u=r.uniform(.30,.88); X,Y=at(u,a); lf(L,X,Y,math.atan2(math.sin(a)*u+down*.6,math.cos(a)*u+r.normal(0,.3)),size*r.uniform(.72,1.0),size*asp,(P[1]*.35+P[2]*.65)*tone[2]*r.uniform(.94,1.06),heart)
def strand(L,x,y,h,out,pal,r,size,heart=False,asp=.72,bend=1.):
    """one trailing stem: goes over the rim, then falls; leaves in pairs, smaller to the tip"""
    t=np.linspace(0,1,24); p=np.stack([x+out*(1-(1-t)**2.4)+np.sin(t*4+r.uniform(0,6))*4*t*bend,y+h*t**1.35],1); L.stroke(p,2.4,mix(pal[0],(60,40,20),.3)); P=[C(c) for c in pal]; n=max(3,int(h/size*2.0))
    for k,(c,sc) in enumerate(((P[0],1.12),(P[1],1.),(P[1]*.3+P[2]*.7,.8))):
        for i in range(n):
            if k==2 and i%2: continue
            u=(i+.5)/n; q=p[int(u*23)]; sd=1 if (i+k)%2 else -1; s=size*sc*(1.08-.5*u)*r.uniform(.9,1.1); lf(L,q[0]+sd*1.5,q[1]+(0 if k<2 else -2),math.pi/2-sd*r.uniform(.45,.95),s,s*asp,c*r.uniform(.95,1.05),heart)
    lf(L,*p[-1],math.pi/2,size*.55,size*.4,P[1],heart); return p
def bloom(L,x,y,R,cols,r,kind,look=(0,0)):
    """cols: shadow, body, light, throat. look: where the flower faces; turned flowers get narrower"""
    c=[C(k) for k in cols]; tx,ty=look; m=math.hypot(tx,ty); an=math.atan2(ty,tx) if m else 0; sq=1-.45*min(1,m); ink=mix(c[0]*.45,(50,20,30),.4)
    def T(P): P=np.array(P,float); u=P[:,0]*math.cos(an)+P[:,1]*math.sin(an); v=-P[:,0]*math.sin(an)+P[:,1]*math.cos(an); u*=sq; return np.stack([x+(u*math.cos(an)-v*math.sin(an))*R,y+(u*math.sin(an)+v*math.cos(an))*R],1)
    ph=r.uniform(0,6.28)
    if kind=='petunia':
        t=np.linspace(0,2*math.pi,60,endpoint=False); rad=.88+.13*np.abs(np.cos(2.5*(t-ph)))**.7; O=np.stack([np.cos(t)*rad,np.sin(t)*rad],1); L.shape(T(O),c[1],line=0,bev=0,ga=.0); M=L.clipmask(T(O)); L.shape(T(O*.92+[-LX*.42,-LY*.42]),c[0],line=0,bev=0,ga=0,clip=M,al=.55); L.shape(T(O*.60+[LX*.34,LY*.34]),c[2],line=0,bev=0,ga=0,clip=M,al=.75)
        for i in range(5): a=ph+math.pi/5+i*2*math.pi/5; L.stroke(T([(.18*math.cos(a),.18*math.sin(a)),(.84*math.cos(a),.84*math.sin(a))]),1.5,c[0],al=.8)
        L.shape(T(ell(tx*.14,ty*.14,.27,.25,0,20)),c[3],line=0,bev=0,ga=0); L.shape(T(ell(tx*.14,ty*.14,.09,.09,0,12)),'#ffe9a0',line=0,bev=0,ga=0); L.stroke(T(O),1.5,ink,True)
    elif kind=='star':
        for i in range(5): a=ph+i*2*math.pi/5; q=lambda u,v:(u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a)); pt=smooth(T([q(0,0),q(.42,-.24),q(.78,-.17),q(1.02,0),q(.78,.17),q(.42,.24)]),True,4); L.shape(pt,c[1] if math.cos(a)*LX+math.sin(a)*LY>-.4 else c[0],line=1.2,bev=0,ga=0,ink=ink)
        L.shape(T(ell(0,0,.17,.17,0,14)),c[3],line=0,bev=0,ga=0)
    else:   # bougainvillea: three papery bracts, tiny white flower
        for i in range(3): a=ph+i*2*math.pi/3; q=lambda u,v:(u*math.cos(a)-v*math.sin(a),u*math.sin(a)+v*math.cos(a)); L.shape(smooth(T([q(0,0),q(.35,-.46),q(.78,-.34),q(1.05,0),q(.78,.34),q(.35,.46)]),True,4),c[2] if math.cos(a)*LX+math.sin(a)*LY>.45 else c[1] if math.cos(a)*LX+math.sin(a)*LY>-.5 else c[0],line=1.1,bev=0,ga=0,ink=ink)
        L.shape(T(ell(0,0,.15,.15,0,12)),'#fff3d0',line=0,bev=0,ga=0)
FL=dict(petunia=[('#8e2470','#d8439a','#f58cc4','#6b1450'),('#54309a','#8a5bd0','#b896ee','#371a70'),('#c4537f','#f28fb4','#ffc6d8','#a62f63')],jasmine=[('#d9cfc6','#fffaf0','#ffffff','#f0c04c')],bougainvillea=[('#8f1b5c','#d62f83','#f7689f','#ffffff'),('#a3245f','#e2458c','#ff86ae','#ffffff')])
KIND=dict(petunia='petunia',jasmine='star',bougainvillea='bract')
def finish(L,dry):
    """one steady outline round the whole mass, a warm edge where the sun catches it, then nothing else"""
    a=L.a[...,3]; m=(a>.5).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); f=m.astype(np.float32); rgb=L.a[...,:3]/np.maximum(a,1e-3)[...,None]
    d=int(3*S); sh=cv2.warpAffine(f,np.float32([[1,0,-LX*d],[0,1,-LY*d]]),(a.shape[1],a.shape[0])); edge=cv2.GaussianBlur(np.clip(f-sh,0,1),(0,0),.8)[...,None]; rgb=rgb+(np.array([255,226,140],np.float32)-rgb)*edge*.62
    if dry: g=rgb.mean(-1,keepdims=True); rgb=(rgb*.62+g*.38)*np.array([1.10,.93,.66],np.float32)+[14,8,0]
    fs=cv2.GaussianBlur(f,(0,0),1.); body=np.clip((fs-.5)*2.6+.5,0,1); big=cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(2.1*S)+1,)*2)); big=cv2.GaussianBlur(big,(0,0),1.); A=np.clip((big-.5)*2.6+.5,0,1); c=INKG*(1-body[...,None])+rgb*body[...,None]; L.a=np.dstack([c*A[...,None],A]).astype(np.float32)
def make(key,st,dry,out):
    W,H=340,330; ox,oy=170,118; r=np.random.default_rng(sum(map(ord,key))*3+st); pal=PAL[key]; heart=key=='philodendron'; k=(.5,.78,1.)[st-1]; size=(21 if heart else 18)*(.82,.95,1.)[st-1]; B,F=Layer(W,H),Layer(W,H); dn=.4+(.7 if dry else 0); sag=.62 if dry else 1; asp=.92 if heart else .66
    if dry: asp*=.72
    pts=[]
    if key=='stringofpearls':
        P=[C(c) for c in pal]
        def bead(L,x,y,s,t=1.): L.shape(ell(x,y,s,s*1.02,0,18),P[1]*t,line=1.1,bev=0,ga=0,ink=P[0]*.7); m=L.clipmask(ell(x,y,s,s,0,18)); L.shape(ell(x-LX*s*.5,y-LY*s*.55,s*.95,s*.9,0,16),P[0]*t,line=0,bev=0,ga=0,clip=m,al=.55); L.shape(ell(x+LX*s*.38,y+LY*s*.38,s*.34,s*.28,0,12),P[2]*1.08,line=0,bev=0,ga=0)
        for i in range((14,34,56)[st-1]): a=-r.uniform(.05,3.09); u=r.random()**.5; bead(B if u>.4 else F,ox+math.cos(a)*u*50*(.55+.45*k),oy+4+math.sin(a)*u*24*k*sag,r.uniform(5,7),.86+.2*(math.cos(a)*LX>0))
        n=(4,8,12)[st-1]; X=np.linspace(-46,46,n)*(.7+.3*k)
        for i in sorted(range(n),key=lambda i:abs(X[i])): 
            h=(46,86,128)[st-1]*(.42+.62*abs(math.sin(i*2.1+1)))*(1.12 if abs(X[i])>24 else .62); t=np.linspace(0,1,40); p=np.stack([ox+X[i]+X[i]*.42*(1-(1-t)**2)+np.sin(t*4+i)*2.5*t,oy+6+h*t**1.2],1); F.stroke(p,1.8,P[0]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; s=0
            while s<d[-1]: j=int(np.searchsorted(d,s)); z=(6.4-2.4*s/max(d[-1],1))*r.uniform(.85,1.1)*(.8 if dry else 1); bead(F,p[min(39,j)][0]+r.uniform(-1.6,1.6),p[min(39,j)][1],z,1.0 if X[i]>0 else .9); s+=z*r.uniform(1.35,1.9)
    else:
        # the dome: behind the ropes a big ball, in front three uneven ones that roll over the rim
        top=(30,46,60)[st-1]*sag; clump(B,ox-4,oy-top*.42,(26,40,46)[st-1],top*.72,pal,r,size,heart,dn*.3,asp,(.9,.9,1.))
        if st>1: clump(B,ox+26*k,oy-top*.34,25*k,top*.52,pal,r,size,heart,dn*.4,asp,(.95,.98,1.))
        S1=((-20,60,-16),(22,38,12)) if st==1 else ((-44,104,-26),(46,78,24),(-26,52,-10),(33,44,10)) if st==2 else ((-50,140,-36),(50,108,34),(-30,84,-14),(34,58,14))
        for x,h,o in S1: p=strand(F,ox+x*.84,oy+2,h*(1.03 if dry else 1)*r.uniform(.88,1.1),o*(.4 if dry else .62),pal,r,size*.92,heart,asp); pts+=[(q[0],q[1],'t') for q in p[4:20:5 if st>1 else 8]]
        for x,y,rx,ry in (((-6,-2,30,13),) if st==1 else ((-32,2,28,17),(28,0,30,15),(0,-7,26,13)) if st==2 else ((-41,5,32,22),(39,4,33,20),(-6,-8,32,17),(16,2,20,12))): clump(F,ox+x*.86,oy+y*1.0+(3 if dry else 0),rx*.88,ry,pal,r,size,heart,dn,asp)
        # focal leaves: the few that are fully drawn
        for i in range((2,4,6)[st-1]):
            a=-.4+r.normal(0,.5); x=ox+r.uniform(-42,46)*k; y=oy+r.uniform(-14,6); s=size*1.12; lf(F,x+1,y+2,a+dn,s*1.05,s*asp*1.1,C(pal[0])*.8,heart); lf(F,x,y,a+dn,s,s*asp,C(pal[1])*.45+C(pal[2])*.6,heart,mix(pal[0],pal[1],.4))
        if heart and st>1:
            for i in range(4): x=ox+r.uniform(-50,50)*k; y=oy+r.uniform(-6,14); lf(F,x,y,1.2+r.normal(0,.6),size,size*asp,'#dcea92',True,'#86ba50')
        if key in FL:
            R=dict(petunia=15.5,jasmine=11.5,bougainvillea=12.5)[key]*(.9,.95,1.)[st-1]*(.82 if dry else 1); n=dict(petunia=(2,9,17),jasmine=(3,12,24),bougainvillea=(4,20,38))[key][st-1]
            # bunches: crowded on the lit top right, thinning out down the trails
            bun=[(-10,-20,20,12,.34),(34,-14,22,14,.38),(-42,4,20,14,.28)] if st>1 else [(4,-6,22,8,1)]; keep=[]; tr=0
            while len(keep)<n and tr<900:
                tr+=1
                if st>1 and pts and r.random()<(.30 if key!='jasmine' else .42): q=pts[r.integers(len(pts))]; x,y=q[0]+r.normal(0,4),q[1]+r.normal(0,3); z=.80; lk=((x-ox)/110,.55)
                else: b=bun[r.choice(len(bun),p=np.array([v[4] for v in bun])/sum(v[4] for v in bun))]; x,y=ox+b[0]*k+r.normal(0,b[2]*k*.75),oy+b[1]*k+r.normal(0,b[3]*k*.7); z=1.; lk=((x-ox)/80,(y-oy)/90)
                if all(math.hypot(x-a[0],y-a[1])>R*(1.32 if key!='bougainvillea' else .98)*(a[2]+z)/2 for a in keep): keep.append((x,y,z,lk))
            for i,(x,y,z,lk) in enumerate(sorted(keep,key=lambda q:q[1])): cs=FL[key]; c=cs[(0 if x<ox-18 else 1 if x<ox+22 else 2) if key=='petunia' and i%4 else i%len(cs)]; bloom(F,x,y,R*z*r.uniform(.92,1.1),c,r,KIND[key],(np.clip(lk[0]+r.normal(0,.15),-1,1),np.clip(lk[1]+r.normal(0,.12),-1,1)))
    M=[]
    for nm,L in(('b',B),('f',F)):
        finish(L,dry); im=L.image(); im=cv2.resize(im,None,fx=1,fy=1); a=np.clip(L.a[...,3],0,1); rgb=(L.a[...,:3]/np.maximum(L.a[...,3:],1e-3)).clip(0,255); q=np.dstack([rgb[...,::-1],a*255]).round().astype(np.uint8); ys,xs=np.where(q[...,3]>3)
        if not len(ys): M.append(None); continue
        q=q[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f'{out}/{key}_{st}{"w" if dry else ""}{nm}.png',q); M.append(dict(w=q.shape[1],h=q.shape[0],ax=int(ox*S-xs.min()),ay=int(oy*S-ys.min())))
    return f'{key}_{st}{"w" if dry else ""}',M
def job(a): return make(*a)
