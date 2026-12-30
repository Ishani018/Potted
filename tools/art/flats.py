"""The three flats, empty and ready for furniture. One room plan drawn three ways: timber frame, sprig wallpaper, arched windows, a panelled foot, boards running away from the eye.
flats.py N"""
import sys; import space,house_out; from house_out import *
N=int(sys.argv[1]); H=768; W={1:1366,2:2400,3:2304}[N]; space.W=house_out.W=W; space.H=house_out.H=H
s=Space(eye=1.5,hor=322,f=900,cx=W/2,sun=(.34,-.60,-.62)); p,P=s.p,s.P; ZB=6.05; CE=2.72; X={1:3.42,2:6.55,3:6.35}[N]; IK=(46,26,16); SH=(44,24,18)
PAL={1:dict(wall='#b4b792',leaf='#7d8757',fl='#eee6cb',ht='#d3a05a',foot='#734a31',door='#4f6a48',tim='#6b4029'),
     2:dict(wall='#e2d3b3',leaf='#98996e',fl='#d9a490',ht='#f2e2c0',foot='#66714c',door='#e6d9bd',tim='#744529'),
     3:dict(wall='#5f7455',leaf='#8d9a6c',fl='#d9cba6',ht='#c99a58',foot='#70452c',door='#4d3427',tim='#5f3823')}[N]
L=Layer(W,H); O=Layer(W,H); outside(O,hor=250,castle=({1:.95,2:.24,3:.42}[N]*W,.8),seed=N+2,trees=1.)
Bk=lambda z:(lambda u,v:p(u,v,z)); LFT=lambda u,v:p(-X,v,u); RGT=lambda u,v:p(X,v,u)
m_=lambda M,q:[M(*a) for a in q]; box=lambda a,b,c,d:[(a,d),(b,d),(b,c),(a,c)]
def paper(M,u0,u1,v0,v1,clip,light=1.,seed=0,dk=1.):
    """sprig wallpaper: a small repeat in straight half-drop rows, like a real printed roll"""
    L.shape(m_(M,box(u0,u1,v0,v1)),C(PAL['wall'])*light,line=0,bev=0,ga=.10,g=(-.4,1),tex=cloth(.30,seed),clip=clip); lf=mix(PAL['wall'],PAL['leaf'],.78)*light; fc=mix(PAL['wall'],PAL['fl'],.80)*light; dx,dy=.27,.34; A=lambda u,v:M(u,v)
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
def foot(M,u0,u1,clip,light=1.,sd=0,h=.86,step=.62):
    """the panelled foot of a wall: skirting, framed panels, a rail on top"""
    c=C(PAL['foot'])*light; L.shape(m_(M,box(u0,u1,0,h)),c,line=0,bev=0,ga=.10,tex=grain(0,.7,sd),clip=clip); n=max(1,round((u1-u0)/step)); w=(u1-u0)/n
    for i in range(n): a=u0+i*w; q=m_(M,box(a+.07,a+w-.07,.20,h-.13)); L.shape(q,c*.86,line=1.5,ink=c*.42,bev=0,ga=.10,tex=grain(90,.6,sd+i),clip=clip); L.shape(m_(M,box(a+.115,a+w-.115,.245,h-.175)),c*1.03,line=1.1,ink=c*.55,bev=2.5,bk=.45,ga=.08,tex=grain(90,.6,sd+i+40),clip=clip)
    for a,b,k in((h-.055,h+.02,1.18),(0,.125,.96)): L.shape(m_(M,box(u0,u1,a,b)),c*k,line=1.6,ink=c*.36,bev=2,bk=.5,ga=.08,tex=grain(0,.8,sd+9),clip=clip)
def see(M,q):                                                                     # cut a hole in the wall and look outside
    m=L.clipmask(m_(M,q))[...,None]; L.a=L.a*(1-m)+O.a*m
def win(M,c,w,y0,sp,k,sd=0,lights=3,hs=(1.2,1.55)):
    A=[(c+w*math.cos(t),sp+w*math.sin(t)) for t in np.linspace(0,math.pi,40)]; q=A+[(c-w,y0),(c+w,y0)]; F=[(c+(w+.10)*math.cos(t),sp+(w+.10)*math.sin(t)) for t in np.linspace(0,math.pi,40)]+[(c-w-.10,y0),(c+w+.10,y0)]
    L.shadow(m_(M,F),3,5,7,.38,SH); L.shape(m_(M,F),C(PAL['tim'])*1.12,line=2,ink=IK,bev=4,bk=.7,ga=.08,tex=grain(90,1,sd)); see(M,q); L.stroke(m_(M,q),2,IK,True); window(L,M,c,w,y0,sp,k,sd,C(PAL['tim'])*1.1,lights,hs)
    L.shape(m_(M,box(c-w-.19,c+w+.19,y0-.085,y0+.015)),C(PAL['tim'])*1.25,line=1.8,ink=IK,bev=2.5,ga=.08,tex=grain(0,1,sd+3)); L.shadow(m_(M,box(c-w-.16,c+w+.16,y0-.14,y0-.09)),0,2,4,.35,SH)
def tim(M,a,b,c,d,k=1.,ang=90,sd=0): L.shape(m_(M,box(a,b,c,d)),C(PAL['tim'])*k,line=2,ink=IK,bev=3,bk=.55,ga=.10,g=(1,0) if ang else (0,1),tex=grain(ang,1.1,sd))
def sunpatch(q,al=.40):                                                          # the window's light where the sun really throws it on the floor
    f=[s.floor(a) for a in q]; f=[a for a in f if a[2]>1.2]
    if len(f)>2: L.shape([p(*a) for a in f],'#ffe0a0',line=0,bev=0,ga=0,al=al,soft=1.1,clip=FL)
def sunwin(c,w,y0,sp,z,al=.40,cols=3,hs=(1.2,1.55)):
    e=[y0]+list(hs)+[sp+w*.6]; g=.025
    for i in range(cols):
        a,b=c-w+2*w*i/cols+g,c-w+2*w*(i+1)/cols-g
        for j in range(len(e)-1): sunpatch([(a,e[j]+g,z),(b,e[j]+g,z),(b,e[j+1]-g,z),(a,e[j+1]-g,z)],al)
# ── floor and ceiling ──
Z0=1.5; zb2=ZB+2.0; fl=P([(-X,0,ZB),(X,0,ZB),(X,0,Z0),(-X,0,Z0)]); L.shape(rect(0,0,W,H),'#6d3d22',line=0,bev=0,ga=0); FL=L.clipmask(fl)
def boards(x0,x1,z0,z1,clip,seed=0):
    r=np.random.default_rng(seed); w=.235
    for i in range(int((x1-x0)/w)+1):
        a=x0+i*w; z=z1; 
        z=z1+r.uniform(0,1.2)
        while z>z0: n=z-r.uniform(1.1,1.9); q=P([(a+.004,0,min(z,z1)-.006),(a+w-.004,0,min(z,z1)-.006),(a+w-.004,0,max(n,z0)+.006),(a+.004,0,max(n,z0)+.006)]); (min(z,z1)>max(n,z0)+.05) and L.shape(q,mix('#a9704a','#94603f',r.uniform(0,1)),line=1.3,ink=(78,44,28),bev=1.6,bk=.35,ga=.06,tex=grain(90 if abs(a)<2 else 78 if a<0 else 102,.9,int(r.integers(9999))),clip=clip); z=n
boards(-X,X,Z0,ZB,FL,N)
ce=P([(-X,CE,Z0),(X,CE,Z0),(X,CE,ZB),(-X,CE,ZB)]); CL=L.clipmask(ce); L.shape(ce,mix(PAL['wall'],'#f3deb4',.72),line=0,bev=0,ga=-.18,tex=cloth(.3,8),clip=CL)
L.shadow(P([(-X,CE,ZB),(X,CE,ZB),(X,CE,ZB-.5),(-X,CE,ZB-.5)]),0,0,10,.38,SH,clip=CL)
nb={1:4,2:7,3:7}[N]
for i in range(nb):                                                                # beams overhead run toward us
    x=-X+2*X*(i+.5)/nb; q=P([(x-.09,CE,ZB),(x+.09,CE,ZB),(x+.09,CE,Z0),(x-.09,CE,Z0)]); s.box(L,x-.09,x+.09,CE-.17,CE,2.2,ZB,C(PAL['tim'])*1.02,70+i,0,1.8,front=.9)
# ── side walls ──
for sg,M in((-1,LFT),(1,RGT)):
    cl=L.clipmask(m_(M,box(Z0,ZB,0,CE))); k=.90 if sg>0 else .97; paper(M,Z0+1.5,ZB,.86,CE,cl,k,5+sg); foot(M,Z0+1.5,ZB,cl,k*.95,20+sg); L.shape(m_(M,box(Z0,ZB,CE-.20,CE)),C(PAL['tim'])*.92,line=1.8,ink=IK,bev=3,ga=.1,tex=grain(0,1,3)); L.shadow(m_(M,box(ZB-.5,ZB+.3,0,CE)),0,0,22,.30,SH,clip=cl)
# the front door in the left wall
dc=5.02 if N>1 else 5.0; dw=.46; dt=1.62 if N>1 else 1.55; ar=lambda w,t=0:[(dc+w*math.cos(a),dt+w*math.sin(a)) for a in np.linspace(math.pi,0,30)]
fr=[(dc-dw-.12,0)]+ar(dw+.12)+[(dc+dw+.12,0)]; L.shadow(m_(LFT,fr),4,4,7,.4,SH); L.shape(m_(LFT,fr),C(PAL['tim'])*1.08,line=2.1,ink=IK,bev=4,bk=.7,ga=.08,tex=grain(90,1,4)); dq=[(dc-dw,0)]+ar(dw)+[(dc+dw,0)]; L.shape(m_(LFT,dq),C(PAL['door']),line=2.1,ink=IK,bev=4,bk=.6,ga=.12,tex=grain(90,1,6)); DM=L.clipmask(m_(LFT,dq))
for i in range(1,5): u=dc-dw+2*dw*i/5; L.stroke(m_(LFT,[(u,0),(u,2.2)]),1.6,C(PAL['door'])*.55,clip=DM)
for v in(.22,1.02): L.shape(m_(LFT,box(dc-dw+.03,dc+dw-.03,v,v+.14)),C(PAL['door'])*1.08,line=1.6,ink=C(PAL['door'])*.40,bev=2.5,ga=.08,tex=grain(0,1,8),clip=DM)
see(LFT,[(dc+.17*math.cos(a),1.56+.21*math.sin(a)) for a in np.linspace(0,6.28,30)]); L.stroke(m_(LFT,[(dc+.17*math.cos(a),1.56+.21*math.sin(a)) for a in np.linspace(0,6.28,40)]),7,IK,True); L.stroke(m_(LFT,[(dc+.17*math.cos(a),1.56+.21*math.sin(a)) for a in np.linspace(0,6.28,40)]),4,C(PAL['tim'])*1.35,True); L.stroke(m_(LFT,[(dc-.17,1.56),(dc+.17,1.56)]),3,C(PAL['tim'])*1.2); L.stroke(m_(LFT,[(dc,1.35),(dc,1.77)]),3,C(PAL['tim'])*1.2)
kx,ky=LFT(dc-.32,.93); L.shape(ell(kx+1,ky+2,7,8.5),IK,line=0,bev=0,al=.4,soft=2); L.shape(ell(kx,ky,6,7.5),'#e0a63f',line=1.6,ink=IK,bev=3,bk=.9)
# right wall: a window, or the garden doors of the big flat
if N==3: win(RGT,5.05,.50,.10,1.62,190,31,2,(.75,1.2))
else: win(RGT,5.05,.46,1.02,1.62,190,31,2,(1.32,))
# ── back wall ──
B=Bk(ZB); BW=L.clipmask(m_(B,box(-X,X,0,CE))); paper(B,-X,X,.86,CE,BW,1.,11); foot(B,-X,X,BW,1.,50)
def alcove(c,w,sp,D=1.7,wn=True):
    """a deeper bay behind an arch, with its own floor, walls and window"""
    A=[(c+w*math.cos(t),sp+w*.62*math.sin(t)) for t in np.linspace(0,math.pi,44)]; hole=A+[(c-w,0),(c+w,0)]; zb=ZB+D; F=[(c+(w+.15)*math.cos(t),sp+(w*.62+.15)*math.sin(t)) for t in np.linspace(0,math.pi,44)]+[(c-w-.15,0),(c+w+.15,0)]
    hm=L.clipmask(m_(B,hole)); K=Layer(W,H); global BWALL; keep=L.a.copy(); x0,x1=c-w-.35,c+w+.35; b2=Bk(zb)
    L.shape(m_(B,hole),mix(PAL['wall'],'#f3deb4',.72)*.88,line=0,bev=0,ga=0,clip=hm); boards(x0,x1,ZB-.02,zb,hm,N*7+int(c*3)); cm=L.clipmask(m_(b2,box(x0,x1,0,CE)))*hm; paper(b2,x0,x1,.86,2.5,cm,.93,60); foot(b2,x0,x1,cm,.92,61)
    for sg,xx in((-1,x0),(1,x1)):
        M=lambda u,v,xx=xx:p(xx,v,u); sm=L.clipmask(m_(M,box(ZB,zb,0,CE)))*hm; paper(M,ZB,zb,.86,2.5,sm,.82,62); foot(M,ZB,zb,sm,.80,63); L.stroke(m_(M,[(zb,0),(zb,2.5)]),2,IK,clip=hm)
    L.shape(m_(b2,box(x0,x1,2.36,2.52)),C(PAL['tim'])*.9,line=1.8,ink=IK,bev=3,ga=.1,tex=grain(0,1,5),clip=hm)
    if wn:
        a0=L.a.copy(); win(b2,c,.44,1.04,1.62,118,70+int(c),3,(1.32,)); 
    L.shadow(m_(B,A),0,16,14,.0,SH); sh=1-cv2.GaussianBlur(hm,(0,0),16*S); L.a[...,:3]=L.a[...,:3]*(1-.45*(sh*hm)[...,None])+C(SH)*.45*(sh*hm)[...,None]
    m=hm[...,None]; L.a=keep*(1-m)+L.a*m; fr=[*A,(c-w,0),(c-w-.15,0)]+[(c+(w+.15)*math.cos(t),sp+(w*.62+.15)*math.sin(t)) for t in np.linspace(math.pi,0,44)]+[(c+w+.15,0),(c+w,0)]
    L.shape(m_(B,fr),C(PAL['tim'])*1.1 if N==3 else '#f0e2c4',line=2.1,ink=IK,bev=5,bk=.7,ga=.06,tex=grain(90,.8,71)); 
    for sg in(-1,1): L.shape(m_(B,box(*sorted((c+sg*(w-.02),c+sg*(w+.19))),0,.20)),C(PAL['tim'])*1.0 if N==3 else '#e2d0ac',line=1.8,ink=IK,bev=3,ga=.08)
    for sg in(-1,1): L.shape(m_(B,box(*sorted((c+sg*(w-.03),c+sg*(w+.19))),sp-.06,sp+.04)),C(PAL['tim'])*1.2 if N==3 else '#f7ecd2',line=1.7,ink=IK,bev=2.5,ga=.08)
if N==2:
    for c in(-4.1,-1.9): win(B,c,.55,1.02,1.60,148,int(c*5)+60)
    alcove(3.3,1.55,1.30)
if N==3:
    win(B,-4.35,.58,1.02,1.58,148,40); alcove(-.75,1.30,1.38); alcove(3.55,1.30,1.38)
# timber frame of the back wall
tim(B,-X,X,CE-.22,CE,1.,0,80); L.shadow(m_(B,box(-X,X,CE-.30,CE-.22)),0,2,6,.36,SH,clip=BW)
for x in {1:(),2:(.82,),3:(-2.95,1.40)}[N]: L.shadow(m_(B,box(x-.12,x+.16,0,CE)),6,0,7,.30,SH,clip=BW); tim(B,x-.12,x+.12,0,CE-.1,1.06,90,83)
for sg in(-1,1): a=sg*X; L.shadow(m_(B,box(a-.2,a+.2,0,CE)),0,0,9,.30,SH,clip=BW); tim(B,min(a,a-sg*.17),max(a,a-sg*.17),0,CE,1.05,90,85)
# where the walls meet the floor
L.shadow(P([(-X,0,ZB),(X,0,ZB),(X,0,ZB-.16),(-X,0,ZB-.16)]),0,0,7,.42,SH,clip=FL)
for sg in(-1,1): L.shadow(P([(sg*X,0,ZB),(sg*(X-.18),0,ZB),(sg*(X-.18),0,Z0),(sg*X,0,Z0)]),0,0,8,.36,SH,clip=FL)
# sunlight on the floor
if N==1: sunwin(-3.0,.5,1.0,1.4,ZB,.34); sunwin(.9,.55,.9,1.5,ZB-.9,.38)
if N==2: sunwin(-4.1,.55,1.02,1.60,ZB,.40); sunwin(-1.9,.55,1.02,1.60,ZB,.40); sunwin(3.3,.44,1.04,1.62,ZB+.6,.34)
if N==3: sunwin(-4.35,.58,1.02,1.58,ZB,.36); sunwin(-.75,.44,1.04,1.62,ZB+.6,.32); sunwin(3.55,.44,1.04,1.62,ZB+.6,.32)
finish(L,(W*.72,40),warm=.14,bloom=.16,vig=.26)
cv2.imwrite(f'rooms/flat{N}.png',L.image()[...,:3])
q=lambda *a:[round(p(*a)[0]/W,3),round(p(*a)[1]/H,3)]; zs=lambda sx:900/((W/2)/X); print(N,W,H,'back',q(-X,0,ZB),q(X,0,ZB),'side y',round((322+1.5*(W/2)/X)/H,3),'wall v',q(0,CE-.24,ZB)[1],q(0,.9,ZB)[1])
