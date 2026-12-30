"""The five hanging plants, each with its own habit. Trails and mounds are placed by hand; growth shortens the same trails, so a small plant becomes the big one.
Two pictures per plant: b = behind the ropes, f = over the rim."""
from foliage import *
W,H=340,330; OX,OY=170,118
PAL=dict(petunia=('#2c5a34','#57923c','#9cc04c'),jasmine=('#2c5a40','#4d8a4a','#8dba5a'),bougainvillea=('#36592f','#648f3a','#a5bd4e'),philodendron=('#2b5f38','#569a40','#a8cb50'),stringofpearls=('#35683f','#6ba450','#b4d670'))
def rg(key,i): return np.random.default_rng(sum(map(ord,key))*31+i*977)
def vine(L,key,i,pts,fr,size,gap,kind,asp,pal,dry,spread=(.45,.85),k=1.,t0=1.,stem=2.,pet=4,sx=None):
    """one trailing stem: you can see the stem between the leaves; nodes are uneven; upper leaves lie over lower ones"""
    r=rg(key,i); p,d=path(pts,fr,OX,OY,k if sx is None else sx,1); twig(L,p,stem,pal); N=[]; q=size*.45; j=i
    while q<d[-1]-size*.25: N.append((q,j)); q+=size*gap*r.uniform(.72,1.38)*(1-.22*q/d[-1]); j+=1
    J=[(r.uniform(*spread),r.uniform(.88,1.12),r.normal(0,.12),r.random()) for _ in N]; sag=.75 if dry else 1
    n=len(p)-1; tip=p[-1]; leaf(L,*tip,math.pi/2+.2*(1 if i%2 else -1),size*.52,size*.52*asp,pal,t0+.45,kind)
    for (q,j),(sp,z,e,c) in reversed(list(zip(N,J))):
        b=min(n,int(np.searchsorted(d,q))); u=q/max(d[-1],1); sd=1 if j%2 else -1; s=size*(1.10-.48*u)*z; X,Y=p[b]; x,y=X+sd*pet,Y+pet*.5
        if pet: L.stroke([(X,Y),(x,y)],2.2,mix(pal[0],INKG,.5)); L.stroke([(X,Y),(x,y)],1.1,pal[1])
        a=math.pi/2-sd*sp*sag+e; leaf(L,x,y,a,s,s*asp*(.72 if dry else 1),pal,t0+(.45 if sd>0 else -.30)+(.12 if c>.7 else 0),kind,-sd*-.25*(1 if not dry else -1))
    return p
def mound(L,D,pal,kind,asp,size,k,dry,bend=.35,oy=0):
    """D: (x,y,angle,scale,tone) placed by hand, back to front"""
    for x,y,a,z,t in D:
        g=grav(a); a2=a+(g*.55 if dry and math.sin(a)<.6 else 0); s=size*z; leaf(L,OX+x*k,OY+oy+y*(k*.4+.6)*(.7 if dry and y<0 else 1),a2,s,s*asp*(.74 if dry else 1),pal,t,kind,g*bend*(1.8 if dry else 1) if abs(math.cos(a))>.25 else .1)
def base(L,x,y,rx,ry,pal,k=1): L.shape(ell(OX+x*k,OY+y,rx*k,ry),C(pal[0])*.80,line=0,bev=0,ga=0)
U=-math.pi/2; D_=math.pi/2
def philodendron(B,F,st,dry,k,pal):
    key='philodendron'; sz=(25,29,32)[st-1]; fr=(.36,.70,1.)[st-1]; A=.92
    def pet(L,x,y,X,Y): twig(L,smooth([(OX+x*k,OY+y),(OX+(x*.35+X*.65)*k,OY+(y*.6+Y*.4)),(OX+X*k,OY+Y)],False,8),1.8,pal)
    # tall leaves on their own stalks, loose, the highest one right of the middle
    S1=[(-30,-34,-2.55,.95,.35),(34,-30,-.55,1.0,1.2),(4,-52,-1.25,1.05,1.0),(-14,-30,-1.95,1.0,.7),(20,-26,-.95,.95,1.7)]
    S1=S1 if st==3 else S1[1:] if st==2 else S1[2:]
    q=(.42,.74,1.)[st-1]*(.55 if dry else 1)
    for x,y,a,z,t in S1: pet(B,x*.2,0,x,y*q); mound(B,[(x,y*q,a,z,t)],pal,'heart',A,sz,k,dry,.3)
    V=[(0,[(-34,2),(-56,16),(-63,56),(-55,104),(-62,156)],.90),(1,[(32,2),(54,14),(64,48),(62,84),(70,108)],1.),(2,[(-14,6),(-27,28),(-25,66)],.9)]
    for i,pts,t0 in(V if st>1 else V[:2]): vine(F,key,i,pts,fr,sz*.84,.82,'heart',A,pal,dry,(.30,.75),k,t0)
    if st>1: base(F,0,1,36,8,pal,k)
    M=[(-38,2,2.95,1.0,.25),(41,0,.25,.95,1.0),(-24,4,2.25,.86,.35),(20,6,1.25,.78,.7),(-26,-12,2.45,1.18,.95),(33,-12,.62,1.16,1.55),(-2,-2,1.62,.82,.65),(-6,-17,2.85,.80,1.2),(9,-15,1.15,1.10,1.85)]
    mound(F,M if st==3 else [M[i] for i in((0,1,4,5,6,8) if st==2 else(4,5,6))],pal,'heart',A,sz*(1 if st>1 else .95),k,dry,.3)
def blooms(F,key,B,st,k,dry,R,kind):
    """B: (x,y,size,colour,from which stage) by hand; each one turns away from the middle of the plant"""
    r=rg(key,99)
    for x,y,z,c,s0 in B:
        a,b,e=r.normal(0,.14),r.normal(0,.12),r.uniform(.96,1.05)
        if s0>st: continue
        cs=FL[key]; bloom(F,OX+x*k,OY+y*(k if y>0 else k**.7)*(.75 if dry and y<0 else 1),R*z*e*(.84 if dry else 1)*(.86,.94,1.)[st-1],cs[c%len(cs)],r,kind,(float(np.clip(x/85+a,-1,1)),float(np.clip((y+8)/95+b,-1,1))))
def petunia(B,F,st,dry,k,pal):
    """a billow: soft round shoulders, short fat trails, big trumpets on top of everything"""
    key='petunia'; sz=(19,22,24)[st-1]; fr=(.40,.72,1.)[st-1]; A=.66
    S1=[(-40,-16,-2.8,1.,.3),(-26,-26,-2.3,1.05,.6),(38,-20,-.40,1.,1.5),(24,-30,-.85,1.05,1.3),(-10,-34,-1.95,1.05,.8),(8,-33,-1.2,1.1,1.1),(-16,-20,-2.0,1.,.5),(14,-20,-1.1,1.,1.)]
    base(B,0,-14*(.6 if dry else 1),36,20*k*(.7 if dry else 1),pal,k); mound(B,S1 if st==3 else S1[1:],pal,'oval',A,sz*1.15,k,dry,.35)
    V=[(0,[(-38,2),(-60,12),(-70,42),(-63,86),(-72,136)],.8),(1,[(38,2),(62,10),(70,34),(68,82)],1.05),(2,[(-20,6),(-32,26),(-30,56)],.8),(3,[(20,6),(36,24),(38,46)],1.)]
    for i,pts,t0 in(V if st>1 else V[:2]): vine(F,key,i,pts,fr,sz,.56,'oval',A,pal,dry,(.55,1.0),k,t0,pet=2)
    base(F,0,0,44,11,pal,k); M=[(-46,2,2.65,1.,.2),(46,0,.5,1.,1.1),(-30,8,2.1,1.,.5),(30,8,1.05,1.,1.1),(-10,8,1.8,.95,.7),(12,9,1.35,.95,.9),(-36,-8,2.9,1.,.7),(36,-9,.2,1.,1.8),(-14,-8,2.3,1.,1.),(16,-9,.8,1.,1.7),(2,-10,-1.4,.9,1.2)]
    mound(F,M if st==3 else M[2:],pal,'oval',A,sz,k,dry,.35)
    BL=[(6,-16,1.16,1,1),(-22,-20,1.0,1,2),(-42,-4,1.05,0,2),(-14,2,.96,1,2),(33,-13,1.08,2,1),(19,7,.92,2,3),(56,6,.98,2,2),(-64,16,.92,0,3),(-30,17,.86,0,2),(70,33,.82,2,3),(47,28,.84,2,3),(-66,54,.80,0,2),(-33,48,.68,0,3),(-71,112,.62,1,3)]
    blooms(F,key,BL if st>1 else [(8,-10,1.1,1,1),(-26,-2,.9,0,1)],st,k,dry,16.5,'petunia')
def jasmine(B,F,st,dry,k,pal):
    """wiry wands that spring up, arch over and hang; small feathery leaves far apart; stars in little bunches"""
    key='jasmine'; fr=(.42,.74,1.)[st-1]; up=(.6 if dry else 1); sz=(28,33,36)[st-1]
    def wand(L,i,pts,fr,s,t0,gap=.62,only=None):
        r=rg(key,i); gap=max(gap,.86); p,d=path(pts,fr,OX,OY,k*.86,1); p[:,1]=np.where(p[:,1]<OY,OY+(p[:,1]-OY)*up*(.55+.45*k),p[:,1]); twig(L,p,1.8,pal,'#6d7a3c'); q=s*.5; j=i; N=[]
        while q<d[-1]-4: N.append((q,j,r.uniform(.8,1.15),r.normal(0,.12))); q+=s*gap*r.uniform(.75,1.35); j+=1
        T=np.gradient(p,axis=0); e=math.atan2(T[-1][1],T[-1][0]); spray(L,*p[-1],e,s*.72,pal,t0+.3,3,'oval',.54,.15,.62,1.15)
        for q,j,z,w in N[::-1]:
            b=min(len(p)-1,int(np.searchsorted(d,q))); th=math.atan2(T[b][1],T[b][0]); sd=1 if j%2 else -1; a=th+sd*(1.0+w); a=a+(math.pi/2-a)*(.25 if not dry else .6) if math.cos(a)>=0 else a+((math.pi/2-a) if a>-math.pi/2 else (-math.pi*1.5-a))*(.25 if not dry else .6)
            spray(L,p[b][0],p[b][1],a,s*z*(1.05-.35*q/d[-1]),pal,t0+(.35 if math.cos(a)>0 else -.10),3,'oval',.54 if not dry else .38,grav(a)*.25,.60,1.2)
        return p
    wand(B,11,[(-8,0),(-22,-30),(-44,-40),(-68,-24)],.62+.38*fr,sz*.95,.45); wand(B,12,[(8,0),(18,-48),(44,-60),(70,-40)],.62+.38*fr,sz*.95,1.1)
    if st>1: wand(B,13,[(0,0),(-6,-40),(2,-66)],.5+.5*fr,sz*.9,.7)
    V=[(0,[(-34,2),(-62,-4),(-76,34),(-68,86),(-76,150)],.7),(1,[(34,2),(60,-4),(76,26),(74,72),(82,104)],1.05),(2,[(-16,6),(-38,28),(-36,84)],.6),(3,[(18,6),(40,28),(44,72)],.95)]
    for i,pts,t0 in([V[2],V[3],V[0],V[1]] if st>1 else V[:2]): wand(F,i,pts,fr,sz*.90,t0,.74)
    M=[(-34,2,2.9,1.05,.4),(36,0,.25,1.05,1.2),(-20,3,2.3,1.,.5),(22,3,.85,1.,.9),(-1,0,1.6,.95,.65),(20,-8,.45,1.05,1.6)]
    base(F,0,1,36,8,pal,k)
    for x,y,a,z,t in(M if st>1 else M[2:]): g=grav(a); spray(F,OX+x*k*.8,OY+y*k,a+(.4*g if dry else 0),sz*z*1.05,pal,t,3 if y<0 else 5,'oval',.56,g*.35,.60 if y<0 else .52,1.15)
    BL=[(11,-14,1.12,0,1),(28,-6,1.,0,1),(19,8,.92,0,2),(-7,-8,.96,0,2),(-40,2,1.05,0,1),(-53,12,.92,0,2),(-35,18,.80,0,3),(58,12,1.0,0,2),(65,28,.84,0,3),(-63,62,.95,0,2),(-55,76,.78,0,3),(-33,60,.82,0,3),(69,74,.86,0,3),(38,52,.84,0,3),(-65,118,.70,0,3)]
    blooms(F,key,BL,st,k,dry,13,'star')
def bunch(L,x,y,rx,ry,r,n,dry,t=0,R=11.5):
    """papery bracts crowded into one loose mass: dark behind, bright on the sun side, a few finished flowers, a couple straying off the edge"""
    d,m,l=[C(c) for c in('#96205f','#cf3682','#f56f9f')]; P=(d,m,l); z=.84 if dry else 1; N=max(6,int((rx+ry)/4.6)); a0=r.uniform(0,6)
    for i in range(N): a=a0+i/N*6.283+r.normal(0,.22); q=r.uniform(.50,.80); X,Y=x+math.cos(a)*rx*q,y+math.sin(a)*ry*q; leaf(L,X-math.cos(a)*R*.5,Y-math.sin(a)*R*.5,a+r.normal(0,.35),R*1.35*z,R*1.22,P,.45+t+.45*(math.cos(a)*LX+math.sin(a)*LY),'oval',0,1.,False)
    L.shape(ell(x,y,rx*.60,ry*.60),mix(d,m,.35),line=0,bev=0,ga=0); K=[]
    for _ in range(400):
        a,u=r.uniform(0,6.283),math.sqrt(r.random())*.86; q=(math.cos(a)*u*rx,math.sin(a)*u*ry)
        if len(K)<n and all(math.hypot(q[0]-b[0],q[1]-b[1])>R*1.22 for b in K): K.append(q)
    for qx,qy in sorted(K,key=lambda q:q[0]*LX+q[1]*LY):
        e=(qx/rx*LX+qy/ry*LY)+t; c=[mix(d,m,.45),mix(d,m,.85),mix(m,l,.10)] if e<-.12 else [m*.95,mix(m,l,.30),mix(m,l,.7)] if e<.30 else [mix(m,l,.35),mix(m,l,.9),'#ff9dba']; bloom(L,x+qx,y+qy,R*z*r.uniform(.94,1.08)*(1.12 if e>.3 else 1),(c[0],c[1],c[2],'#ffffff'),r,'bract',(qx/rx*.5,qy/ry*.5))
def bougainvillea(B,F,st,dry,k,pal):
    """woody canes that shoot up and bow down under heavy bunches; lopsided, the big side to the right"""
    key='bougainvillea'; sz=(19,21,23)[st-1]; up=(.62 if dry else 1)*(.55+.45*k); fr=(.55,.80,1.)[st-1]; cane='#8a5a38'; A=.60
    def go(L,i,pts,s,t0,stem=2.6): return vine(L,key,i,[(x,y*up if y<0 else y*(.35+.65*(k-.55)/.45 if st<3 else 1)) for x,y in pts],1.,s,.70,'oval',A,pal,dry,(.6,1.15),k,t0,stem=stem,pet=2)
    base(B,0,-10,30,14*k*(.7 if dry else 1),pal,k); S1=[(-30,-12,-2.6,1.1,.3),(28,-14,-.5,1.1,1.2),(-10,-24,-1.9,1.1,.6),(12,-26,-1.1,1.1,1.1)]; mound(B,S1,pal,'oval',A,sz*1.15,k,dry)
    if st>1: go(B,21,[(4,0),(12,-34),(34,-50),(58,-38),(68,-14)],sz,1.,3.2)
    go(B,22,[(-6,0),(-20,-34),(-46,-40)],sz,.5,3.)
    V=[(0,[(30,0),(60,-14),(84,12),(86,62),(78,114)],1.05),(1,[(-30,2),(-56,-4),(-70,28),(-66,76)],.7),(2,[(16,6),(36,24),(40,58)],.9),(3,[(-14,6),(-30,26),(-30,44)],.6)]
    for i,pts,t0 in(V if st>1 else V[:2]): go(F,i,pts,sz*.95,t0)
    base(F,0,1,42,10,pal,k); M=[(-42,2,2.7,1.,.25),(42,1,.4,1.,1.1),(-24,8,2.1,1.,.5),(26,8,1.05,1.,1.1),(0,8,1.6,1.,.75),(-30,-8,2.8,1.,.8),(30,-8,.3,1.,1.75),(-10,-6,2.2,1.,1.),(12,-8,.9,1.,1.6)]; mound(F,M if st>1 else M[2:],pal,'oval',A,sz*1.02,k,dry)
    G=[(-58,6,19,12,5,2,-.12),(-68,46,10,16,4,3,-.16),(-20,-13,14,10,4,3,0),(22,-10,27,15,9,1,.10),(74,2,20,15,7,2,.10),(86,42,12,21,6,2,.04),(79,102,8,13,2,3,0),(39,48,8,13,3,3,0)]
    if st==3: bunch(B,OX+54,OY-40*up,15,8,rg(key,71),3,dry,.05,10.5)
    if st==1: G=[(20,-6,17,13,5,1,.05)]
    for i,(x,y,rx,ry,n,s0,t) in enumerate(G):
        q=(.95,.86,1.)[st-1]
        if s0<=st: bunch(F,OX+x*k,OY+(y*k if y>0 else y*up),rx*q,ry*q,rg(key,50+i),max(2,int(n*q)),dry,t,(10.5,10.5,11.5)[st-1])
def stringofpearls(B,F,st,dry,k,pal):
    """a low cushion of peas and a bead curtain: thin threads of very different lengths, air between the beads"""
    key='stringofpearls'; P=[C(c) for c in pal]; ink=mix(P[0]*.6,INKG,.4)
    def bead(L,x,y,s,t):
        c=tone(pal,t); w=s*(.80 if dry else 1); o=ell(x,y,w,s*1.04,0,20); L.shape(o,c*.84,line=0,bev=0,ga=0); L.shape(ell(x+LX*s*.18,y+LY*s*.18,w*.78,s*.80,0,18),c,line=0,bev=0,ga=0); L.stroke(o,1.,ink,True)
        if t>.6 and not dry: L.shape(ell(x+LX*s*.42,y+LY*s*.42,s*.24,s*.19,-.6,10),np.minimum(P[2]*1.12+14,255),line=0,bev=0,ga=0)
    r=rg(key,1); sg=.6 if dry else 1; hh=(14,21,27)[st-1]*sg
    base(B,0,-hh*.35,44,hh*.62,pal,k)
    for row,(yy,n,t) in enumerate(((1.0,5,.35),(.62,7,.6),(.22,8,.8))):
        n=max(3,round(n*k)); 
        for i in range(n): u=(i+.5)/n*2-1+r.normal(0,.05); bead(B,OX+u*44*k*(.70+.15*row),OY-hh*yy*math.sqrt(max(.1,1-.75*u*u))+r.normal(0,1),r.uniform(6.2,7.6),t+.55*(u>.05)+r.normal(0,.08))
    ST=[(-46,-24,132,1),(-38,-18,62,2),(-27,-9,96,1),(-15,-5,34,2),(-4,0,58,3),(9,2,26,2),(20,6,74,1),(31,12,44,3),(38,17,112,2),(47,25,84,1)]; fr=(.34,.66,1.)[st-1]
    Z=[s for s in ST if s[3]<=st+(1 if st>1 else 0)]
    for i,(x,o,h,s0) in sorted(enumerate(Z),key=lambda q:-abs(q[1][0])):
        q=rg(key,20+int(x)+60); h=h*fr*q.uniform(.95,1.05)+8; t=np.linspace(0,1,50); p=np.stack([OX+x*k+o*k*(1-(1-t)**2.6)+np.sin(t*3.4+q.uniform(0,6))*3.5*t*fr,OY+4+h*t**1.25+3*(1-(x/50)**2)],1); twig(F,p,1.5,pal); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; s=4.; K=[]; n=0
        while s<d[-1]: K.append((s,n)); s+=(8.6+4.2*s/d[-1])*q.uniform(.85,1.35); n+=1
        for s,n in K: j=min(49,int(np.searchsorted(d,s))); u=s/d[-1]; sd=(-1)**n; bead(F,p[j][0]+sd*q.uniform(1.2,2.8),p[j][1],(6.3-1.7*u)*q.uniform(.88,1.10),(.62 if x<-10 else .95)+(.35 if sd>0 else 0))
        bead(F,p[-1][0],p[-1][1]+2,3.6,1.2)
    K=[(-42,2,.3),(-29,6,.5),(-14,8,.6),(2,9,.8),(17,8,1.),(31,6,1.1),(43,2,1.2),(-35,-5,.7),(-21,-2,.8),(-6,0,1.),(10,-1,1.2),(25,-3,1.6),(38,-6,1.7)]
    for i,(x,y,t) in enumerate(K):
        if st==3 or i%2==0 or i>6: bead(F,OX+x*k,OY+y*(.6 if st==1 else .85),r.uniform(6.4,7.8),t)
def make(key,st,dry,out):
    k=(.55,.80,1.)[st-1]; B,F=Layer(W,H),Layer(W,H); globals()[key](B,F,st,dry,k,PAL[key]); M=[]
    for nm,L in(('b',B),('f',F)): finish(L,dry); M.append(save(L,f'{out}/{key}_{st}{"w" if dry else ""}{nm}.png',OX,OY))
    return f'{key}_{st}{"w" if dry else ""}',M
