"""The three flats, empty and ready for furniture. One room plan drawn three ways: timber frame, sprig wallpaper, arched windows, a panelled foot, boards running away from the eye.
homes.py KEY (1 2 3 = living rooms; 1b 2b 3b bedrooms; 2k 3k kitchens; 3l the library)"""
import sys,json; import space,house_out; from house_out import *
KEY=sys.argv[1]; FLAT=int(KEY[0]); SUB=KEY[1:]; N=0 if SUB else FLAT; H=768; W={0:1366,1:1366,2:2400,3:2304}[N]; space.W=house_out.W=W; space.H=house_out.H=H
s=Space(eye=1.5,hor=322,f=900,cx=W/2,sun=(.34,-.60,-.62)); p,P=s.p,s.P; ZB=6.05; CE=2.72; X={0:3.42,1:3.42,2:6.55,3:6.35}[N]; IK=(46,26,16); SH=(44,24,18)
PALS={'1':dict(wall='#f8cfa0',leaf='#eab07c',fl='#fff6e2',ht='#d9694a',foot='#f5e0b4',door='#527f4b',tim='#a5683e',floor=('#cf9860','#bf8650')),
     '2':dict(wall='#c6d9d0',leaf='#9dbab0',fl='#fffaf0',ht='#e59a8c',foot='#f6e2ba',door='#f6ead0',tim='#f0dcb0',floor=('#d8a970','#ca965e')),
     '3':dict(wall='#577f84',leaf='#82a5a2',fl='#fbeecb',ht='#f0b64f',foot='#8a5232',door='#6a4029',tim='#744326',floor=('#b57a48','#a16a3e')),
     '1b':dict(wall='#f6c8b4',leaf='#e5a78f',fl='#fff6e6',ht='#d9694a',foot='#f5e0b4',door='#527f4b',tim='#a5683e',floor=('#cf9860','#bf8650')),
     '2b':dict(wall='#d2c2cd',leaf='#b39db4',fl='#fffaf0',ht='#f2bd62',foot='#f6e2ba',door='#f6ead0',tim='#f0dcb0',floor=('#d8a970','#ca965e')),
     '2k':dict(wall='#f9dc92',leaf='#e6b95e',fl='#fffaf0',ht='#e8875a',foot='#95b5b2',door='#f6ead0',tim='#f0dcb0',tile=('#f7ead0','#b0c6bc')),
     '3b':dict(wall='#d79c8f',leaf='#bb7468',fl='#fff0e6',ht='#f2bd62',foot='#8a5232',door='#6a4029',tim='#744326',floor=('#b57a48','#a16a3e')),
     '3k':dict(wall='#f6e4bd',leaf='#dfb988',fl='#fffaf0',ht='#d9694a',foot='#c4694c',door='#6a4029',tim='#744326',tile=('#f5e6c8','#c97c5a')),
     '3l':dict(wall='#8a4b46',leaf='#b07a6e',fl='#f6e3ae',ht='#f0b64f',foot='#7a4629',door='#6a4029',tim='#6c3e24',floor=('#b57a48','#a16a3e'),high=1)}
PALS['1k']=dict(wall='#f7dfb0',leaf='#e2b877',fl='#fffaf0',ht='#d9694a',foot='#c9705a',door='#527f4b',tim='#a5683e',tile=('#f7ead0','#dc9a80')); PALS['1t']=dict(wall='#f8d3c2',leaf='#e6a893',fl='#fffaf0',ht='#d9694a',foot='#f8f0dd',door='#527f4b',tim='#a5683e',tile=('#fbf3e0','#e3a893')); PALS['2t']=dict(wall='#cfe0e6',leaf='#a3c0cb',fl='#fffaf0',ht='#e59a8c',foot='#fbf4e4',door='#f6ead0',tim='#f0dcb0',tile=('#fbf3e0','#8fb3c0')); PALS['3t']=dict(wall='#e9cfa0',leaf='#cda868',fl='#fffaf0',ht='#c4574a',foot='#5f8d96',door='#6a4029',tim='#744326',tile=('#f3e6cc','#5f8d96'))
PAL=PALS[KEY]; DOORS=[]; BLOCKS=[]; ROOM={'':'living','b':'bedroom','k':'kitchen','l':'library','t':'bathroom'}
def door_box(to,M,q): a=np.array([M(*k) for k in q]); x0,y0=a.min(0); x1,y1=a.max(0); DOORS.append(dict(to=to,x0=round(float(max(x0,0)/W),4),y0=round(float(y0/H),4),x1=round(float(min(x1,W)/W),4),y1=round(float(y1/H),4)))
L=Layer(W,H); O=Layer(W,H); outside(O,hor=250,castle=({0:.60,1:.95,2:.24,3:.42}[N]*W,.8),seed=FLAT+2,trees=1.)
Bk=lambda z:(lambda u,v:p(u,v,z)); LFT=lambda u,v:p(-X,v,u); RGT=lambda u,v:p(X,v,u)
m_=lambda M,q:[M(*a) for a in q]; box=lambda a,b,c,d:[(a,d),(b,d),(b,c),(a,c)]
import os; PAPER=os.environ.get('PAPER'); WM=np.zeros((H*S,W*S),np.float32); AM={}; HOLE=None       # WM: where this room's own paper is; AM: the same for each doorway's glimpse
def paper(M,u0,u1,v0,v1,clip,light=1.,seed=0,dk=1.):
    """sprig wallpaper: a small repeat in straight half-drop rows, like a real printed roll"""
    if PAPER: import papers; return papers.draw(PAPER,L,M,u0,u1,v0,v1,clip,light,seed)
    L.shape(m_(M,box(u0,u1,v0,v1)),C(PAL['wall'])*light,line=0,bev=0,ga=.10,g=(-.4,1),tex=cloth(.30,seed),clip=clip); lf=mix(PAL['wall'],PAL['leaf'],.72)*light; fc=mix(PAL['wall'],PAL['fl'],.80)*light; dx,dy=.27,.34; A=lambda u,v:M(u,v)
    lv=lambda u,v,a,n,w:L.shape(smooth([A(u,v),A(u+math.cos(a)*n*.45-math.sin(a)*w,v+math.sin(a)*n*.45+math.cos(a)*w),A(u+math.cos(a)*n,v+math.sin(a)*n),A(u+math.cos(a)*n*.45+math.sin(a)*w,v+math.sin(a)*n*.45-math.cos(a)*w)],True,3),lf,line=0,bev=0,ga=0,clip=clip)
    i0=int(np.floor(u0/dx)); 
    for i in range(i0,int(u1/dx)+2):                                              # each column is one climbing stem that sways left and right
        f=lambda v:i*dx+.040*math.sin(2*math.pi*(v/dy/2+(i%2)*.5)); vs=np.arange(v0-.05,v1+.05,.04); L.stroke([A(f(v),v) for v in vs],1.5,lf,clip=clip)
        n=0; v=v0-.02+(i%2)*dy/2
        while v<v1+.1:
            u=f(v); sg=1 if n%2 else -1; e=(u+sg*.070,v+.075); L.stroke(smooth([A(u,v),A(u+sg*.045,v+.028),A(*e)],False,4),1.4,lf,clip=clip); b=math.pi/2-sg*.25
            lv(u,v+.01,math.pi/2+sg*1.05,.072,.015); lv(u+sg*.03,v+.018,math.pi/2-sg*1.75,.058,.013); lv(u,v+dy*.52,math.pi/2+sg*.95,.066,.014); lv(u,v+dy*.60,math.pi/2-sg*.95,.060,.013)
            for t in range(5): a=t*2*math.pi/5+.3; L.shape(smooth([A(e[0]+math.cos(a+o)*r_,e[1]+math.sin(a+o)*r_) for o,r_ in((-.72,.008),(-.4,.029),(0,.033),(.4,.029),(.72,.008))],True,3),fc,line=0,bev=0,ga=0,clip=clip)
            L.shape([A(e[0]+math.cos(a)*.0085,e[1]+math.sin(a)*.0085) for a in np.linspace(0,6.28,9)],mix(PAL['wall'],PAL['ht'],.85),line=0,bev=0,ga=0,clip=clip); v+=dy; n+=1
def foot(M,u0,u1,clip,light=1.,sd=0,h=None,step=.62):
    """the panelled foot of a wall: skirting, framed panels, a rail on top"""
    h=h or .86; c=C(PAL['foot'])*light; L.shape(m_(M,box(u0,u1,0,h)),c,line=0,bev=0,ga=.10,tex=grain(0,.7,sd),clip=clip); n=max(1,round((u1-u0)/step)); w=(u1-u0)/n
    for i in range(n): a=u0+i*w; q=m_(M,box(a+.07,a+w-.07,.20,h-.13)); L.shape(q,c*.86,line=1.5,ink=c*.42,bev=0,ga=.10,tex=grain(90,.6,sd+i),clip=clip); L.shape(m_(M,box(a+.115,a+w-.115,.245,h-.175)),c*1.03,line=1.1,ink=c*.55,bev=2.5,bk=.45,ga=.08,tex=grain(90,.6,sd+i+40),clip=clip)
    for a,b,k in((h-.055,h+.02,1.18),(0,.125,.96)): L.shape(m_(M,box(u0,u1,a,b)),c*k,line=1.6,ink=c*.36,bev=2,bk=.5,ga=.08,tex=grain(0,.8,sd+9),clip=clip)
def tiled(M,u0,u1,v0,v1,clip,light=1.,col=None,t=.145):
    """glazed wall tiles, each its own, in straight courses"""
    c=C(col if col is not None else PAL['foot'])*light; L.shape(m_(M,box(u0,u1,v0,v1)),c*.72,line=0,bev=0,ga=0,clip=clip); r=np.random.default_rng(7); nv=max(1,round((v1-v0)/t)); hh=(v1-v0)/nv; nu=max(1,round((u1-u0)/t)); w_=(u1-u0)/nu
    for i in range(nu):
        for j in range(nv): L.shape(m_(M,box(u0+i*w_+.006,u0+(i+1)*w_-.006,v0+j*hh+.006,v0+(j+1)*hh-.006)),c*r.uniform(.965,1.03),line=1,ink=c*.62,bev=1.6,bk=.35,ga=.06,clip=clip)
def dado(M,u0,u1,clip,light=1.,sd=0):
    if SUB!='t': return foot(M,u0,u1,clip,light,sd)
    tiled(M,u0,u1,.10,1.10,clip,light); c=C(PAL['door'] if FLAT!=2 else '#6f9bb0')*light
    for a,b,k in((1.08,1.16,1.),(0,.12,.96)): L.shape(m_(M,box(u0,u1,a,b)),c*k,line=1.6,ink=c*.36,bev=2,bk=.5,ga=.08,clip=clip)
def see(M,q):                                                                     # cut a hole in the wall and look outside
    m=L.clipmask(m_(M,q))[...,None]; L.a=L.a*(1-m)+O.a*m
def win(M,c,w,y0,sp,k,sd=0,lights=3,hs=None):
    hs=hs or ((y0+sp)/2,)
    A=[(c+w*math.cos(t),sp+w*math.sin(t)) for t in np.linspace(0,math.pi,40)]; q=A+[(c-w,y0),(c+w,y0)]; F=[(c+(w+.10)*math.cos(t),sp+(w+.10)*math.sin(t)) for t in np.linspace(0,math.pi,40)]+[(c-w-.10,y0),(c+w+.10,y0)]
    L.shadow(m_(M,F),3,5,7,.38,SH); L.shape(m_(M,F),C(PAL['tim'])*1.12,line=2,ink=IK,bev=4,bk=.7,ga=.08,tex=grain(90,1,sd)); see(M,q); L.stroke(m_(M,q),2,IK,True); window(L,M,c,w,y0,sp,k,sd,C(PAL['tim'])*1.1,lights,hs)
    L.shape(m_(M,box(c-w-.19,c+w+.19,y0-.085,y0+.015)),C(PAL['tim'])*1.25,line=1.8,ink=IK,bev=2.5,ga=.08,tex=grain(0,1,sd+3)); L.shadow(m_(M,box(c-w-.16,c+w+.16,y0-.14,y0-.09)),0,2,4,.35,SH)
def tim(M,a,b,c,d,k=1.,ang=90,sd=0): L.shape(m_(M,box(a,b,c,d)),C(PAL['tim'])*k,line=2,ink=IK,bev=3,bk=.55,ga=.10,g=(1,0) if ang else (0,1),tex=grain(ang,1.1,sd))
def sunpatch(q,al=.40):                                                          # the window's light where the sun really throws it on the floor
    f=[s.floor(a) for a in q]; f=[a for a in f if a[2]>1.2]
    if len(f)>2: L.shape([p(*a) for a in f],'#ffe0a0',line=0,bev=0,ga=0,al=al,soft=1.1,clip=FL)
def sunwin(c,w,y0,sp,z,al=.40,cols=3,hs=None):
    hs=hs or ((y0+sp)/2,)
    e=[y0]+list(hs)+[sp+w*.6]; g=.025
    for i in range(cols):
        a,b=c-w+2*w*i/cols+g,c-w+2*w*(i+1)/cols-g
        for j in range(len(e)-1): sunpatch([(a,e[j]+g,z),(b,e[j]+g,z),(b,e[j+1]-g,z),(a,e[j+1]-g,z)],al)
# ── floor and ceiling ──
Z0=1.5; zb2=ZB+2.0; fl=P([(-X,0,ZB),(X,0,ZB),(X,0,Z0),(-X,0,Z0)]); L.shape(rect(0,0,W,H),'#6d3d22',line=0,bev=0,ga=0); FL=L.clipmask(fl)
def boards(x0,x1,z0,z1,clip,seed=0):
    if PAL.get('tile'):
        r=np.random.default_rng(seed); t=.44
        for i in range(int(np.floor(x0/t)),int(x1/t)+1):
            for j in range(int(np.floor(z0/t)),int(z1/t)+1):
                a,b=max(i*t,x0),min(i*t+t,x1); c,d=max(j*t,z0),min(j*t+t,z1)
                if b-a>.02 and d-c>.02: L.shape(P([(a+.007,0,d-.007),(b-.007,0,d-.007),(b-.007,0,c+.007),(a+.007,0,c+.007)]),C(PAL['tile'][(i+j+1)%2])*r.uniform(.94,1.04),line=1.3,ink=(96,66,46),bev=2.2,bk=.35,ga=.05,tex=cloth(.4,int(r.integers(999))),clip=clip)
        return
    r=np.random.default_rng(seed); w=.235
    for i in range(int((x1-x0)/w)+1):
        a=x0+i*w; z=z1; 
        z=z1+r.uniform(0,1.2)
        while z>z0: n=z-r.uniform(1.1,1.9); q=P([(a+.004,0,min(z,z1)-.006),(a+w-.004,0,min(z,z1)-.006),(a+w-.004,0,max(n,z0)+.006),(a+.004,0,max(n,z0)+.006)]); (min(z,z1)>max(n,z0)+.05) and L.shape(q,mix(*PAL.get('floor',('#cf9860','#bd844e')),r.uniform(0,1)),line=1.3,ink=(78,44,28),bev=1.6,bk=.35,ga=.06,tex=grain(90 if abs(a)<2 else 78 if a<0 else 102,.9,int(r.integers(9999))),clip=clip); z=n
boards(-X,X,Z0,ZB,FL,ord(KEY[-1]))
# the ceiling: painted boards laid across the room, in a light tint of the walls
ce=P([(-X,CE,Z0),(X,CE,Z0),(X,CE,ZB),(-X,CE,ZB)]); CL=L.clipmask(ce); CC=mix(PAL['wall'],'#f3d9a6',.50); r_=np.random.default_rng(5); z=ZB; L.shape(ce,CC*.9,line=0,bev=0,ga=0,clip=CL)
while z>Z0: L.shape(P([(-X,CE,z-.006),(X,CE,z-.006),(X,CE,max(z-.40,Z0)+.006),(-X,CE,max(z-.40,Z0)+.006)]),CC*r_.uniform(.955,1.01),line=1.3,ink=tuple(C(CC)*.62),bev=2,bk=.35,ga=.05,tex=grain(0,.45,int(r_.integers(999))),clip=CL); z-=.40
L.shadow(P([(-X,CE,ZB),(X,CE,ZB),(X,CE,ZB-.22),(-X,CE,ZB-.22)]),0,0,9,.34,SH,clip=CL)
for sg in(-1,1): L.shadow(P([(sg*X,CE,ZB),(sg*(X-.16),CE,ZB),(sg*(X-.16),CE,Z0),(sg*X,CE,Z0)]),0,0,9,.30,SH,clip=CL)
def rafters(xs):
    """the beams overhead: they run toward us from the wall beam, which carries their ends"""
    T_=C(PAL['tim']); d=.22; h=.10; zn=2.2
    for i,x in enumerate(xs):
        u=P([(x-h,CE-d,ZB),(x+h,CE-d,ZB),(x+h,CE-d,zn),(x-h,CE-d,zn)]); L.shadow(P([(x-h-.07,CE,ZB),(x+h+.07,CE,ZB),(x+h+.07,CE,zn),(x-h-.07,CE,zn)]),0,0,7,.34,SH,clip=CL); L.shadow(m_(Bk(ZB),box(x-h-.05,x+h+.05,CE-.22,CE-d+.02)),0,2,4,.40,SH)
        if abs(x)>h: e=x-h if x>0 else x+h; L.shape(P([(e,CE,ZB),(e,CE,zn),(e,CE-d,zn),(e,CE-d,ZB)]),T_*1.10,line=1.9,ink=IK,bev=2.5,bk=.5,ga=.06,tex=grain(35 if x<0 else -35,1,90+i))
        L.shape(u,T_*.86,line=1.9,ink=IK,bev=2.5,bk=.5,ga=.06,tex=grain(90 if abs(x)<.6 else 50 if x<0 else -50,1,70+i))
        F=Bk(ZB-.13); q=[(x-.17,CE-d),(x+.17,CE-d),(x+.17,CE-d-.06),(x+.10,CE-d-.20),(x-.10,CE-d-.20),(x-.17,CE-d-.06)]; L.shadow(m_(Bk(ZB),q),2,4,5,.36,SH); L.shape(m_(F,q),T_*1.16,line=1.9,ink=IK,bev=3,bk=.6,ga=.10,tex=grain(0,.8,95+i))       # the corbel under its end
# ── side walls ──
for sg,M in((-1,LFT),(1,RGT)):
    cl=L.clipmask(m_(M,box(Z0,ZB,0,CE))); k=.90 if sg>0 else .97; paper(M,Z0+1.5,ZB,.86,CE,cl,k,5+sg); dado(M,Z0+1.5,ZB,cl,k*.95,20+sg); L.shape(m_(M,box(Z0,ZB,CE-.22,CE)),C(PAL['tim'])*.97,line=1.8,ink=IK,bev=3,ga=.1,tex=grain(0,1,3)); L.shadow(m_(M,box(ZB-.5,ZB+.3,0,CE)),0,0,22,.30,SH,clip=cl)
# the front door in the left wall
dc=5.40 if N>1 else 5.0; dw=.46; dt=1.62 if N>1 else 1.55; ar=lambda w,t=0:[(dc+w*math.cos(a),dt+w*math.sin(a)) for a in np.linspace(math.pi,0,30)]
DOORKIND='front' if N else 'inside'
def dshp(q,c,ln=1.8,bev=2.5,sd=0,ang=90,**k): L.shape(m_(LFT,q),c,line=ln,ink=IK,bev=bev,bk=.55,ga=.08,tex=grain(ang,1,sd),**k)
if DOORKIND=='front':
    # to the landing or the street: arched, heavy planks, iron strap hinges and studs, a barred round light, letter slot, bolt and a doormat
    IR=C('#54463f'); D_=C(PAL['door']); door_box('out',LFT,[(dc-dw,0),(dc+dw,0),(dc,dt+dw)]); fr=[(dc-dw-.14,0)]+ar(dw+.14)+[(dc+dw+.14,0)]; L.shadow(m_(LFT,fr),4,4,7,.4,SH); dshp(fr,C(PAL['tim'])*1.08,2.1,4,4); dshp([(dc-dw-.05,0)]+ar(dw+.05)+[(dc+dw+.05,0)],C(PAL['tim'])*.80,1.5,1.5,5); dq=[(dc-dw,.03)]+ar(dw)+[(dc+dw,.03)]; dshp(dq,D_,2.1,4,6); DM=L.clipmask(m_(LFT,dq))
    for i in range(1,5): u=dc-dw+2*dw*i/5; L.stroke(m_(LFT,[(u,0),(u,2.2)]),1.8,D_*.52,clip=DM)
    dshp(box(dc-dw,dc+dw,.03,.20),IR*1.25,1.6,2,7,0,clip=DM)                                                                        # iron kick plate
    for v in(.40,1.18):                                                                                                                # strap hinges reach across from the far side, ending in a leaf
        h_=dc+dw; q=[(h_,v-.045),(h_,v+.045),(h_-.50,v+.03),(h_-.55,v+.065),(h_-.66,v),(h_-.55,v-.065),(h_-.50,v-.03)]; dshp(q,IR,1.6,2,0,clip=DM)
        for u in(.10,.28,.46): x,y=LFT(h_-u,v); L.shape(ell(x,y,2.6,3.1),IR*1.7,line=1,ink=IK,bev=1)
    po=lambda r:[(dc+r*math.cos(a),1.60+r*1.12*math.sin(a)) for a in np.linspace(0,6.28,40)]; see(LFT,po(.15)); g_=L.clipmask(m_(LFT,po(.15)))
    for q in([(dc-.15,1.60),(dc+.15,1.60)],[(dc,1.40),(dc,1.80)]): L.stroke(m_(LFT,q),5,IK,clip=g_); L.stroke(m_(LFT,q),2.6,IR*1.4,clip=g_)
    L.stroke(m_(LFT,po(.165)),8,IK,True); L.stroke(m_(LFT,po(.165)),4.8,IR*1.35,True)
    q=box(dc-.17,dc+.17,.86,.96); dshp(q,'#e0a63f',1.6,2.5,0); dshp(box(dc-.125,dc+.125,.89,.925),'#7a4d1c',1.1,0,0)                    # letter slot
    dshp(box(dc-.42,dc-.33,.80,1.06),'#e0a63f',1.5,2,0); a,b=LFT(dc-.375,.97); L.shape(ell(a,b,5.6,7),'#f0c260',line=1.6,ink=IK,bev=3,bk=.9); dshp(box(dc-.45,dc-.20,1.36,1.41),IR*1.3,1.4,1.5,0,clip=DM)
    q=P([(-X+.10,0,dc+dw-.02),(-X+.62,0,dc+dw-.02),(-X+.62,0,dc-dw+.02),(-X+.10,0,dc-dw+.02)]); L.shadow(q,1,2,3,.38,SH); L.shape(q,'#b98a55',line=1.8,ink=IK,bev=0,ga=.08,tex=cloth(.35,9)); L.stroke(P([(-X+.15,0,dc+dw-.08),(-X+.57,0,dc+dw-.08),(-X+.57,0,dc-dw+.08),(-X+.15,0,dc-dw+.08)]),2.6,'#7d5532',True)
else:
    # between rooms: a light square-topped door with four sunk panels, a moulded casing and a porcelain knob
    PC=C({1:'#f3e4c6',2:'#f8efda',3:'#d9b98a'}[FLAT]); CS=C({1:'#e6cfa4',2:'#eeddba',3:'#b98a5a'}[FLAT]); H_=2.02; door_box('bedroom' if SUB=='t' else 'living',LFT,[(dc-dw,0),(dc+dw,0),(dc,H_)])
    fr=box(dc-dw-.13,dc+dw+.13,0,H_+.13); L.shadow(m_(LFT,fr),4,4,7,.36,SH); dshp(fr,CS,2.1,3.5,4); dshp(box(dc-dw-.18,dc+dw+.18,H_+.11,H_+.20),CS*1.06,1.8,2.5,5,0); dshp(box(dc-dw-.05,dc+dw+.05,0,H_+.05),CS*.84,1.4,1,6); dshp(box(dc-dw,dc+dw,.02,H_),PC,2,3,7)
    for a,b in((dc-dw+.09,dc-.045),(dc+.045,dc+dw-.09)):
        for v0,v1 in((.16,.82),(1.02,H_-.12)): dshp(box(a,b,v0,v1),PC*.84,1.5,0,8); dshp(box(a+.045,b-.045,v0+.045,v1-.045),PC*1.04,1.2,2.5,9)
    for v in(.34,1.66): dshp(box(dc+dw-.02,dc+dw+.025,v,v+.13),'#e0a63f',1.3,1.5,0)
    dshp(box(dc-.44,dc-.38,.84,1.02),'#e0a63f',1.4,1.5,0); a,b=LFT(dc-.41,.95); L.shape(ell(a,b,6,7.4),'#fbf4e6',line=1.7,ink=IK,bev=3,bk=.8)
# right wall: every flat's door to its own garden, a glazed one with that garden behind the glass (the smaller rooms have a window here)
GARDEN={1:('balcony_flat',(.10,.14,.62,.86)),2:('sunroom_flat',(.20,.10,.72,.92)),3:('greenhouse_flat',(.16,.06,.70,.84))}
if N:
    gc=5.40 if N>1 else 5.06; gw=.45; gt=1.58; ga_=lambda w:[(gc+w*math.cos(a),gt+w*math.sin(a)) for a in np.linspace(math.pi,0,34)]; T_=C(PAL['tim']) if N!=2 else C('#f0e2c4'); DC=C(PAL['door'])
    fr=[(gc-gw-.11,0)]+ga_(gw+.11)+[(gc+gw+.11,0)]; L.shadow(m_(RGT,fr),-4,4,7,.4,SH); L.shape(m_(RGT,fr),T_*1.08,line=2.1,ink=IK,bev=4,bk=.7,ga=.08,tex=grain(90,1,4)); dq=[(gc-gw,.03)]+ga_(gw)+[(gc+gw,.03)]; L.shape(m_(RGT,dq),DC*1.02,line=2.1,ink=IK,bev=4,bk=.6,ga=.12,tex=grain(90,1,6))
    gl=[(gc-gw+.09,.62)]+ga_(gw-.09)+[(gc+gw-.09,.62)]; q_=np.array(m_(RGT,gl)); f_,cr=GARDEN[N]; im=cv2.imread('/Users/ishani/Desktop/Projects/potted/assets/rooms/'+f_+'.webp')[...,::-1].astype(np.float32); hh,ww=im.shape[:2]; im=im[int(cr[1]*hh):int(cr[3]*hh),int(cr[0]*ww):int(cr[2]*ww)]
    X0,Y0=[int(math.floor(v*S)) for v in q_.min(0)]; X1,Y1=[int(math.ceil(v*S)) for v in q_.max(0)]; X1=min(X1,W*S); im=cv2.resize(im,(int((q_.max(0)[0]*S)-X0)+1,Y1-Y0),interpolation=cv2.INTER_AREA)[:,:X1-X0]; L.put(im,np.ones(im.shape[:2],np.float32),X0,Y0,L.clipmask(m_(RGT,gl))); gm=L.clipmask(m_(RGT,gl))
    L.shape(m_(RGT,gl),'#fff0cc',line=0,bev=0,ga=0,al=.12,clip=gm); L.stroke(m_(RGT,gl),2,IK,True)
    for q in([(gc,.62),(gc,gt+gw-.09)],[(gc-gw+.09,1.10),(gc+gw-.09,1.10)],[(gc-gw+.09,gt),(gc+gw-.09,gt)]): L.stroke(m_(RGT,q),6.5,IK,clip=gm); L.stroke(m_(RGT,q),3.8,DC*1.22,clip=gm)
    L.shape(m_(RGT,box(gc-gw+.11,gc+gw-.11,.14,.50)),DC*.84,line=1.6,ink=DC*.4,bev=0,ga=.1); L.shape(m_(RGT,box(gc-gw+.16,gc+gw-.16,.19,.45)),DC*1.10,line=1.3,ink=DC*.5,bev=3,ga=.08,tex=grain(90,1,7))
    kx,ky=RGT(gc+gw-.055,.92); L.shape(ell(kx,ky,5.5,7),'#e0a63f',line=1.6,ink=IK,bev=3,bk=.9); L.shape(m_(RGT,box(gc-gw-.11,gc+gw+.11,0,.03)),T_*.9,line=1.6,ink=IK,bev=1); door_box('garden',RGT,[(gc-gw,0),(gc+gw,0),(gc,gt+gw)])
else: win(RGT,5.05,.46,1.02,1.62,190,31,2,(1.32,))
# ── back wall ──
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11)
OPEN={1:((-1.55,.80,1.24,'k'),(2.12,.50,1.52,'b')),2:((-.75,.52,1.56,'b'),(3.3,1.55,1.30,'k')),3:((-3.66,.48,1.54,'b'),(-.75,1.30,1.38,'k'),(3.55,1.30,1.38,'l'))}.get(N) or (((-1.85,.47,1.50,'t'),) if SUB=='b' else ())
POSTS={2:(.82,),3:(-2.72,1.40)}.get(N,())
e_=sorted([(-X,-X+.17),(X-.17,X)]+[(c-w-.15,c+w+.15) for c,w,_,_ in OPEN]+[(x-.12,x+.12) for x in POSTS])
for (a0,a1),(b0,b1) in zip(e_[:-1],e_[1:]): b0-a1>.03 and dado(B,a1-.02,b0+.02,BW,1.,50+int(a1*7))                     # whole panels between one upright and the next
VIEWS={}
def opening(c,w,sp,to):
    """an arched way through: the real room behind it, seen through the hole, then a frame that closes the edge all round"""
    A=[(c+w*math.cos(t),sp+w*.62*math.sin(t)) for t in np.linspace(0,math.pi,44)]; hole=A+[(c-w,0),(c+w,0)]; q=np.array(m_(B,hole)); (X0,Y0),(X1,Y1)=q.min(0),q.max(0); hm=L.clipmask(q); AM[to]=hm
    im=cv2.imread(f"rooms/wp/{FLAT}{to}_{PAPER or 'base'}.png")[...,::-1].astype(np.float32); fy=.87*768; k=(Y1-Y0)/(fy-.15*768); cx={'b':880,'k':(765 if w<1 else 700),'t':800,'l':683}[to]; ox,oy=(X0+X1)/2-k*cx,Y1-k*fy
    M_=np.float32([[k*S,0,(ox)*S],[0,k*S,oy*S]]); L.put(cv2.warpAffine(im,M_,(W*S,H*S),flags=cv2.INTER_AREA if k*S<1 else cv2.INTER_CUBIC),np.ones((H*S,W*S),np.float32),0,0,hm)
    sh=1-cv2.GaussianBlur(hm,(0,0),7*S); L.a[...,:3]=L.a[...,:3]*(1-.55*(sh*hm)[...,None])+C(SH)*.55*(sh*hm)[...,None]; VIEWS[ROOM[to]]=[round(float(v),4) for v in(X0/W,Y0/H,X1/W,Y1/H,ox/W,oy/H,k)]
    tc=C(PAL['tim']) if FLAT!=2 else C('#ecdcb8'); fr=[*A,(c-w,0),(c-w-.15,0)]+[(c+(w+.15)*math.cos(t),sp+(w*.62+.15)*math.sin(t)) for t in np.linspace(math.pi,0,44)]+[(c+w+.15,0),(c+w,0)]; L.shadow(m_(B,[(c+(w+.15)*math.cos(t),sp+(w*.62+.15)*math.sin(t)) for t in np.linspace(math.pi,0,44)]+[(c+w+.15,0),(c-w-.15,0)]),3,4,8,.0,SH)
    L.shape(m_(B,fr),tc*1.1,line=2.1,ink=IK,bev=5,bk=.7,ga=.06,tex=grain(90,.8,71)); 
    for sg in(-1,1):
        a,b=sorted((c+sg*w,c+sg*(w+.15))); L.shape(m_(B,box(a-.02,b+.02,0,.20)),tc*1.0,line=1.8,ink=IK,bev=3,ga=.08); L.shape(m_(B,box(a-.03,b+.03,sp-.06,sp+.04)),tc*1.2,line=1.7,ink=IK,bev=2.5,ga=.08)
    door_box(ROOM[to],B,[(c-w,0),(c+w,0),(c,sp+w*.62)]); DOORS[-1]['view']=VIEWS[ROOM[to]]
for o in OPEN: opening(*o)
if N==2: [win(B,c,.52,1.02,1.60,148,int(c*5)+60) for c in(-5.0,-3.2)]
if N==3: win(B,-5.18,.48,1.02,1.60,148,40)
WINS={'b':((1.35,.58,1.02,1.60),),'k':((-.2,.56,1.20,1.62),),'l':((-2.12,.44,1.02,1.62),(2.12,.44,1.02,1.62)),'t':((.95,.46,1.38,1.68),)}.get(SUB,())
for i_,w_ in enumerate(WINS): win(B,*w_,148,44+i_,2 if SUB in 'tl' else 3)
# timber frame of the back wall
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for x in POSTS: L.shadow(m_(B,box(x-.12,x+.16,0,CE)),6,0,7,.30,SH,clip=BW); tim(B,x-.12,x+.12,0,CE-.1,1.06,90,83)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
rafters({0:(-X/3,X/3),1:(-X/3,X/3),2:(-3.98,-1.58,.82,3.22),3:(-4.78,-2.72,-.66,1.40,3.46)}[N])
# where the walls meet the floor
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
# sunlight on the floor
if N==2: sunwin(-5.0,.52,1.02,1.60,ZB,.40); sunwin(-3.2,.52,1.02,1.60,ZB,.40)
if N==3: sunwin(-5.18,.48,1.02,1.60,ZB,.36)
if SUB in('b','l'): [sunwin(*w_,ZB,.38,3 if SUB=='b' else 2) for w_ in WINS]
space.setback(L,.42,.04)
if SUB in('b','k'): exec(open('fit.py').read())
finish(L,(W*.72,40),warm=.10,bloom=.12,vig=.15,sat=1.05)
A_=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); A_=cv2.resize(A_,(W,H),interpolation=cv2.INTER_AREA)
if PAPER: cv2.imwrite(f'rooms/wp/{KEY}_{PAPER}.png',A_); sys.exit()
for t_,h_ in AM.items(): cv2.imwrite(f'rooms/wp/{KEY}_mask_{t_}.png',cv2.resize((h_*255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA))
cv2.imwrite(f'rooms/wp/{KEY}_base.png',A_)
cv2.imwrite(f'rooms/home_{KEY}.png',L.image()[...,:3])
json.dump(dict(w=W,h=H,back=.71,bl=round(.5-X*900/ZB/W,3),br=round(.5+X*900/ZB/W,3),side=round((322+1.5*(W/2)/X)/H,3),doors=DOORS,blocks=BLOCKS),open(f'rooms/home_{KEY}.json','w'))
