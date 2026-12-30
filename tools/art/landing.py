"""The apartment building cut open: three landings, each with the paper, panels and front door of the flat behind it. A staircase climbs on the right."""
import sys; sys.argv=['homes.py','1b']; src=open('homes.py').read(); exec(src[:src.index('# ── floor and ceiling')])
W,H=1366,769; space.W=house_out.W=W; space.H=house_out.H=H; k=W/1672; PM=84.; L=Layer(W,H); O=Layer(W,H); outside(O,hor=300,castle=(200,.8),seed=4)
L.shape(rect(0,0,W,H),'#4a2a1a',line=0,bev=0,ga=0); X0,X1=70,1296
FL={3:(300*k,24,'3'),2:(585*k,345*k-6,'2'),1:(875*k,632*k-6,'1')}; DC=668*k/PM; RUG={3:'#8c3f4a',2:'#4d7a8a',1:'#a24440'}; GOLD='#e3bd6c'; BRS='#e0a63f'; import lamps as LP
def tube(p,w,c): L.tube(p,w,c)
for f,(yf,yt,key) in FL.items():
    PAL=PALS[key]; hh=(yf-yt)/PM; M=lambda u,v,yf=yf:(u*PM,yf-v*PM); U0,U1=X0/PM,X1/PM; TM=C(PAL['tim'])
    wall=L.clipmask(rect(X0,yt,X1,yf)); paper(M,U0,U1,.80,hh,wall,1.,f); 
    def shp(q,c,ln=1.6,bev=2.2,sd=0,ang=0,**a): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.6,ga=.08,tex=grain(ang,.8,sd),**a)
    PC=TM*(1.10 if f!=2 else 1.0); shp(m_(M,box(U0,U1,0,.92)),PC*.92,1.6,0,f,90,clip=wall)
    def panels(a,b):
        n=max(1,round((b-a)/.62)); st=(b-a)/n
        for i in range(n):
            u=a+i*st+.05; v=a+(i+1)*st-.05
            for g,cc,bv in((0,.70,0),(.045,1.10,3),(.105,1.22,1.5)): L.shape(m_(M,box(u+g,v-g,.19+g,.78-g)),PC*cc,line=1.3,ink=C(PAL['tim'])*.38 if f!=2 else (150,120,84),bev=bv,bk=.6,ga=.06,tex=grain(90,.8,i+f*20),clip=wall)
    PST=[232*1./PM,905*1./PM,1062*1./PM]; [panels(a,b) for a,b in((U0+.1,PST[0]-.09),(PST[0]+.09,DC-.72),(DC+.72,PST[1]-.09),(PST[1]+.09,PST[2]-.09),(PST[2]+.09,U1-.1))]
    shp(m_(M,box(U0,U1,0,.13)),TM*.98,1.7,3,f+5); shp(m_(M,box(U0,U1,.84,.93)),TM*1.28,1.7,3,f+6); L.stroke(m_(M,[(U0,.825),(U1,.825)]),2.2,GOLD,clip=wall)
    for x in(X0,X1): L.shadow(rect(x-30,yt,x+30,yf),0,0,16,.34,SH,clip=wall)
    # floor strip in the same boards, then the thick beam that carries it
    yb=yf+34; q=rect(0,yf,W,yb); L.shape(q,'#8a5634',line=0,bev=0,ga=0); fm=L.clipmask(q); r=np.random.default_rng(f); vx=W*.42
    x=-300
    while x<W+300: w=r.uniform(30,34); g=lambda a,y:vx+(a-vx)*(1+(y-yf)*.006); L.shape([(g(x,yf),yf),(g(x+w,yf),yf),(g(x+w,yb),yb),(g(x,yb),yb)],mix('#a9704a','#94603f',r.uniform(0,1)),line=1.2,ink=(78,44,28),bev=1.4,bk=.35,ga=.05,tex=grain(90,.7,int(r.integers(999))),clip=fm); x+=w
    L.shadow(rect(X0,yf-4,X1,yf+5),0,0,5,.45,SH,clip=fm); yn=yb+ (22 if f>1 else 60); wood(L,rect(-10,yb,W+10,yn),TM*1.02,0,1.1,f+30,2,4,.6,(0,1),.12,5); f>1 and L.shadow(rect(0,yn,W,yn+6),0,2,7,.45,SH)
    # crown moulding: a deep beam, a row of dentils, a gilt line, and the posts that carry it
    wood(L,rect(X0,yt-2,X1,yt+13),TM*1.02,0,1,f+40,1.8,3,.6,(0,1),.1,4)
    for i,x in enumerate(np.arange(X0+16,X1-8,13)): L.shape(rect(x,yt+13,x+7,yt+19),TM*1.22,line=1.2,ink=IK,bev=1.2,ga=0)
    L.stroke([(X0,yt+12.4),(X1,yt+12.4)],2,GOLD); L.shadow(rect(X0,yt+15,X1,yt+22),0,2,6,.36,SH,clip=wall)
    for u in PST:
        L.shadow(m_(M,box(u-.09,u+.12,0,hh-.1)),4,0,6,.30,SH,clip=wall); shp(m_(M,box(u-.085,u+.085,0,hh-.13)),TM*1.12,1.8,3,int(u*9),90)
        for du in(-.032,.032): L.stroke(m_(M,[(u+du,1.06),(u+du,hh-.42)]),2.2,TM*.62); L.stroke(m_(M,[(u+du+.013,1.06),(u+du+.013,hh-.42)]),1,TM*1.6)
        shp(m_(M,box(u-.115,u+.115,0,.20)),TM*1.04,1.7,3,2); shp(m_(M,box(u-.105,u+.105,.86,.96)),TM*1.34,1.6,2.5,3); shp(m_(M,box(u-.105,u+.105,hh-.36,hh-.30)),TM*1.34,1.5,2,3)
        shp(smooth(m_(M,[(u-.095,hh-.30),(u-.13,hh-.21),(u-.19,hh-.16),(u-.19,hh-.13),(u+.19,hh-.13),(u+.19,hh-.16),(u+.13,hh-.21),(u+.095,hh-.30)]),True,3),TM*1.3,1.7,3,4)
    # tall window on the left, with its light across the boards
    a0=1.05; win(M,a0+.55,.40,.98,min(1.56,hh-.80),84,f*7,2,(1.28,)); 
    L.shape([(X0+40,yf+5),(X0+112,yf+5),(X0+156,yf+28),(X0+72,yf+28)],'#ffe0a0',line=0,bev=0,ga=0,al=.38,soft=1.2,clip=fm)
    # the front door: one person wide, in a carved surround with half columns, an arch and a keystone
    c=DC; w=.47; dt=1.36; ry=.47; ar=lambda w_,dy=0:[(c+w_*math.cos(a),dt+(ry+dy)*math.sin(a)) for a in np.linspace(math.pi,0,40)]; DF=TM*1.14
    fr=[(c-w-.20,0)]+ar(w+.20,.17)+[(c+w+.20,0)]; L.shadow(m_(M,fr),4,4,8,.45,SH,clip=wall); shp(m_(M,fr),DF,2.1,4,f,90); shp(m_(M,[(c-w-.115,0)]+ar(w+.115,.095)+[(c+w+.115,0)]),DF*.80,1.4,0,f+1,90); shp(m_(M,[(c-w-.085,0)]+ar(w+.085,.07)+[(c+w+.085,0)]),DF*1.2,1.4,2.5,f+2,90); L.stroke(m_(M,ar(w+.155,.13)),2,GOLD)
    for sg in(-1,1):
        u=c+sg*(w+.155); shp(m_(M,box(u-.075,u+.075,0,dt)),DF*1.08,1.7,3.2,9,90)
        for du in(-.028,.028): L.stroke(m_(M,[(u+du,.30),(u+du,dt-.16)]),2,DF*.62); L.stroke(m_(M,[(u+du+.012,.30),(u+du+.012,dt-.16)]),1,DF*1.5)
        shp(m_(M,box(u-.105,u+.105,0,.22)),DF*1.0,1.7,3,4); shp(m_(M,box(u-.105,u+.105,dt-.08,dt+.02)),DF*1.38,1.7,2.5,4)
    top_=dt+ry; shp(m_(M,[(c-.055,top_-.02),(c+.055,top_-.02),(c+.10,top_+.21),(c-.10,top_+.21)]),DF*1.42,1.8,3,4)
    dq=[(c-w,0)]+ar(w)+[(c+w,0)]; dc_=C(PAL['door'])*(1.1 if f==3 else 1.); L.shape(m_(M,dq),dc_,line=2.1,ink=IK,bev=3,bk=.6,ga=.12,tex=grain(90,1,f+3)); DM=L.clipmask(m_(M,dq))
    IR=C('#54463f')
    for i in range(1,5): u=c-w+2*w*i/5; L.stroke(m_(M,[(u,0),(u,2.6)]),1.6,dc_*.52,clip=DM)
    L.shape(m_(M,box(c-w,c+w,0,.17)),C(BRS)*.92,line=1.6,ink=IK,bev=2,ga=.10,clip=DM)
    for v in(.36,1.18):
        h_=c-w; q=[(h_,v-.04),(h_,v+.04),(h_+w*1.0,v+.026),(h_+w*1.08,v+.058),(h_+w*1.32,v),(h_+w*1.08,v-.058),(h_+w*1.0,v-.026)]; L.shape(m_(M,q),IR,line=1.5,ink=IK,bev=2,ga=.08,clip=DM)
        for u in(.15,.48,.80): x,y=M(h_+u*w,v); L.shape(ell(x,y,2,2),IR*1.7,line=1,ink=IK,bev=1)
    ly_=dt+.14; g=[(c+.14*math.cos(a),ly_+.14*math.sin(a)) for a in np.linspace(0,6.28,40)]; L.shape(m_(M,g),'#f3d9a0',line=0,bev=0,ga=.2); gm=L.clipmask(m_(M,g))
    for q in([(c-.14,ly_),(c+.14,ly_)],[(c,ly_-.14),(c,ly_+.14)]): L.stroke(m_(M,q),4.6,IK,clip=gm); L.stroke(m_(M,q),2.4,IR*1.4,clip=gm)
    L.stroke(m_(M,g),6.4,IK,True); L.stroke(m_(M,g),3.6,IR*1.35,True)
    L.shape(m_(M,box(c-.13,c+.13,.70,.78)),BRS,line=1.5,ink=IK,bev=2); L.shape(m_(M,box(c-.095,c+.095,.722,.752)),'#7a4d1c',line=1,ink=IK,bev=0)
    x,y=M(c+w-.095,.80); L.shape(rnd(rect(x-4,y-12,x+4,y+12),2.4),BRS,line=1.4,ink=IK,bev=2); L.shape(ell(x,y,4.4,4.8),'#f0c260',line=1.5,ink=IK,bev=3,bk=.9)
    # one long carpet down the hallway, gold edged like the one in the lobby, with a flower garland
    a_,b_=258,1052; rc=C(RUG[f]); q=[(a_+10,yf+8),(b_-10,yf+8),(b_+12,yf+30),(a_-12,yf+30)]; L.shadow(q,0,2,4,.42,SH); L.shape(q,rc,line=1.8,ink=IK,bev=0,ga=.10,tex=cloth(.45,f)); L.stroke([(a_+16,yf+11),(b_-16,yf+11),(b_+1,yf+27),(a_-1,yf+27)],2.2,GOLD,True)
    ln=[(x,yf+19+2.6*math.sin((x-a_)*.052)) for x in np.arange(a_+26,b_-24,6)]; L.stroke(ln,1.7,mix(RUG[f],'#f0c9a8',.6))
    for i,x in enumerate(np.arange(a_+42,b_-30,60.4)):
        y=yf+19; [L.shape(ell(x+7*math.cos(t),y+3.2*math.sin(t),4.6,2.3),('#f3e6c8','#e8b9a4')[i%2],line=1,ink=rc*.5,bev=0,ga=0) for t in np.linspace(0,6.28,6)[:5]]; L.shape(ell(x,y,2.8,1.6),'#e0a63f',line=0,bev=0,ga=0)
        for sg in(-1,1): L.shape(smooth([(x+sg*17,y+sg*1.5),(x+sg*23,y-3+sg),(x+sg*29,y+sg),(x+sg*23,y+2.4+sg)],True,4),mix(RUG[f],'#f0c9a8',.62),line=0,bev=0,ga=0)
    for sg,x in((-1,a_),(1,b_)): [L.stroke([(x+sg*(-10+j*3.1),yf+9+j*2.9),(x+sg*(-3+j*3.1),yf+9.5+j*2.9)],1.5,'#ecd9b0') for j in range(8)]
    # a painting in a gilt frame, and a gilt name board over the table (the storey's name is written on it in the game)
    def gilt(x0,y0,x1,y1,b):
        L.shadow(rect(x0,y0,x1,y1),3,5,6,.42,SH,clip=wall); L.shape(rnd(rect(x0,y0,x1,y1),3),BRS,line=1.9,ink=IK,bev=3.2,bk=.9,ga=.2); L.shape(rnd(rect(x0+b*.42,y0+b*.42,x1-b*.42,y1-b*.42),2),C(BRS)*.72,line=1,ink=(120,72,20),bev=0,ga=0); L.shape(rect(x0+b*.60,y0+b*.60,x1-b*.60,y1-b*.60),'#f0c568',line=1,ink=(120,72,20),bev=2)
        for x in(x0+1,x1-1):
            for y in(y0+1,y1-1): L.shape(ell(x,y,4.6,4.6),'#f0c568',line=1.5,ink=IK,bev=2.4)
    x,y=984,yf-1.52*PM; gilt(x-52,y-34,x+52,y+34,14); q=rect(x-43,y-25,x+43,y+25); cm_=L.clipmask(q); L.shape(q,('#a9d3dc','#f6c9a0','#f3dcae')[f-1],line=0,bev=0,ga=.25,g=(0,-1)); r=np.random.default_rng(f)
    if f==1:                                                                         # hills and a cottage
        [L.shape(ell(x+a,y+22+b,w_,h_),c_,line=1.1,ink=(60,70,50),bev=2,ga=.1,clip=cm_) for a,b,w_,h_,c_ in((-26,4,44,20,'#8fae72'),(26,8,46,20,'#6f9660'))]; L.shape(rect(x-8,y-4,x+12,y+9),'#f3e3c6',line=1.2,ink=IK,bev=0,clip=cm_); L.shape([(x-12,y-4),(x+2,y-15),(x+16,y-4)],'#b5573f',line=1.2,ink=IK,bev=1,clip=cm_); L.shape(rect(x-1,y+1,x+4,y+9),'#7a4a2c',line=1,ink=IK,bev=0)
    elif f==2:                                                                       # the castle at dusk
        L.shape(ell(x,y+27,64,22),'#7d8f9c',line=1.1,ink=(60,60,80),bev=1,clip=cm_)
        for dx,h_,w_ in((-15,19,6),(0,28,8),(15,17,6)): L.shape(rect(x+dx-w_/2,y+14-h_,x+dx+w_/2,y+14),'#8a7fa6',line=1.1,ink=(50,40,70),bev=1,clip=cm_); L.shape([(x+dx-w_*.75,y+14-h_),(x+dx,y+3-h_),(x+dx+w_*.75,y+14-h_)],'#5f5684',line=1.1,ink=(50,40,70),bev=1,clip=cm_)
        L.shape(rect(x-20,y+4,x+20,y+15),'#8a7fa6',line=1.1,ink=(50,40,70),bev=1,clip=cm_)
    else:                                                                            # a vase of roses
        [flower(L,x+a,y-6+b,9,i,('#c9584c','#f0b8a0','#e8c06a')[i%3]) for i,(a,b) in enumerate(((-13,2),(12,1),(0,-7),(-5,6),(8,8)))]; L.shape(smooth([(x-7,y+4),(x+7,y+4),(x+11,y+14),(x+7,y+23),(x-7,y+23),(x-11,y+14)],True,4),'#5f8f9c',line=1.4,ink=IK,bev=3)
    x,y=808,yf-151; gilt(x-68,y-20,x+68,y+20,9); L.shape(rect(x-62,y-14.5,x+62,y+14.5),'#f6e8c8',line=1,ink=(120,72,20),bev=0,ga=.06,tex=cloth(.4,f))
    # amber glass globes on brass chains, either side of the door
    for sg in(-1,1): LP.globe(L,c*PM+sg*146,yt+66,.50,yt+13)
    # a side table on the right, somewhere for a vase of flowers to stand (its picture is laid on in the app)
    tx=808; ty=yf-58; L.shadow(rect(tx-44,yf-4,tx+52,yf+4),0,3,4,.4,SH)
    for sg in(-1,1): x=tx+sg*36; L.shape(smooth([(x-sg*6,ty+16),(x+sg*7,ty+20),(x+sg*2,ty+38),(x-sg*2,yf-6),(x+sg*5,yf+1),(x-sg*4,yf+2),(x-sg*7,yf-8),(x-sg*4,ty+38)],True,5),TM*1.2,line=1.8,ink=IK,bev=2.4,bk=.7)
    wood(L,rect(tx-42,ty+4,tx+42,ty+20),TM*1.12,0,1,f+60,1.8,3); L.shape(ell(tx,ty+12,2.6,2.6),'#e0a63f',line=1.2,ink=IK,bev=1); wood(L,rect(tx-49,ty-3,tx+49,ty+5),TM*1.3,0,1,f+61,1.8,2.5)
    # the stairwell: an arch with the steps going up behind it (on the top floor, the head of the stairs with its railing)
    sc,sw,sp_=1150/PM,.60,min(1.34,hh-.86); aw=lambda r_:[(sc+r_*math.cos(a),sp_+r_*.70*math.sin(a)) for a in np.linspace(math.pi,0,40)]; hole=[(sc-sw,0)]+aw(sw)+[(sc+sw,0)]; fr=[(sc-sw-.12,0)]+aw(sw+.12)+[(sc+sw+.12,0)]
    L.shadow(m_(M,fr),4,4,7,.40,SH,clip=wall); L.shape(m_(M,fr),TM*1.12,line=2.1,ink=IK,bev=4,bk=.7,ga=.08,tex=grain(90,1,f+4)); L.shape(m_(M,hole),C(PAL['wall'])*.66,line=0,bev=0,ga=.25,g=(0,1)); hm=L.clipmask(m_(M,hole)); V=lambda u,v,d:(sc+(u)*(1-.055*d),v)
    if f<3:
        n=8; rs=.175
        for i in range(n-1,-1,-1):
            hw=(sw+.02)*(1-.05*i); y0,y1=i*rs*(1-.030*i),(i+1)*rs*(1-.030*(i+1))
            L.shape(m_(M,box(sc-hw,sc+hw,y0,y1-.03)),TM*(1.16-.045*i),line=1.4,ink=IK,bev=1.5,ga=.08,tex=grain(0,.8,i),clip=hm); L.shape(m_(M,box(sc-hw,sc+hw,y1-.03,y1+.012)),TM*(1.5-.05*i),line=1.3,ink=IK,bev=1.2,ga=0,clip=hm)
            rh=hw*.58; L.shape(m_(M,box(sc-rh,sc+rh,y0,y1+.012)),C(rc_:=RUG[f])*(1.04-.045*i),line=1.2,ink=C(rc_)*.4,bev=1.2,ga=.18,tex=cloth(.4,i),clip=hm); L.stroke(m_(M,[(sc-rh-.02,y0+.012),(sc+rh+.02,y0+.012)]),2.2,BRS,clip=hm)
        for sg in(-1,1):                                                               # turned balusters under a sloping rail, and a ball-topped newel at the foot
            ed=lambda t:(sc+sg*((sw-.09)-(sw*.36)*t),.80+1.02*t); ft=lambda t:.10+1.05*t
            for t in np.linspace(.14,.94,6): u,v=ed(t); x,y1_=M(u,v); y2_=M(u,ft(t))[1]; L.stroke([(x,y1_),(x,y2_)],5.0-1.4*t,IK,clip=hm); L.stroke([(x,y1_),(x,y2_)],2.8-1.*t,TM*1.55,clip=hm)
            a_,b_=ed(0),ed(1); L.stroke(m_(M,[a_,b_]),8,IK,clip=hm); L.stroke(m_(M,[a_,b_]),5,TM*1.5,clip=hm)
        for sg in(-1,1): u=sc+sg*(sw-.10); shp(m_(M,box(u-.055,u+.055,0,.88)),TM*1.3,1.7,2.4,4,90); shp(m_(M,box(u-.08,u+.08,0,.15)),TM*1.08,1.6,2,4); shp(m_(M,box(u-.08,u+.08,.86,.92)),TM*1.5,1.6,2,4); x,y=M(u,.985); L.shape(ell(x,y,6.2,6.2),TM*1.7,line=1.7,ink=IK,bev=3.4,bk=.9)
    else:
        L.shape(m_(M,box(sc-.26,sc+.26,.95,1.55)),'#f6e0ac',line=2,ink=IK,bev=0,ga=.2,clip=hm); L.stroke(m_(M,[(sc,.95),(sc,1.55)]),3,TM*1.3,clip=hm); L.stroke(m_(M,[(sc-.26,1.25),(sc+.26,1.25)]),3,TM*1.3,clip=hm); L.stroke(m_(M,box(sc-.28,sc+.28,.93,1.57)),4.5,TM*1.2,True,clip=hm)
        L.shape(m_(M,box(sc-sw,sc+sw,0,.10)),TM*.95,line=1.6,ink=IK,bev=2,clip=hm)
        for i in range(7): x,_=M(sc-sw+.10+i*(2*sw-.20)/6,0); tube([(x,M(0,.10)[1]),(x,M(0,.72)[1])],4.4,TM*1.35)
        L.shape(m_(M,box(sc-sw,sc+sw,.72,.80)),TM*1.45,line=1.7,ink=IK,bev=2.5,ga=.06,clip=hm)
    sh_=1-cv2.GaussianBlur(hm,(0,0),7*S); L.a[...,:3]=L.a[...,:3]*(1-.55*(sh_*hm)[...,None])+C(SH)*.55*(sh_*hm)[...,None]; L.stroke(m_(M,hole),2,IK,True)
    for sg in(-1,1): a_,b_=sorted((sc+sg*(sw-.01),sc+sg*(sw+.15))); L.shape(m_(M,box(a_,b_,0,.17)),TM*1.02,line=1.7,ink=IK,bev=2.5,ga=.08); L.shape(m_(M,box(a_,b_,sp_-.05,sp_+.04)),TM*1.3,line=1.6,ink=IK,bev=2,ga=.08)
    # end posts
    for x in(X0-9,X1-7): wood(L,rect(x-9,yt-4,x+16,yf+3),TM*1.05,90,1.1,f+70,2,4,.6,(1,0),.12,4)
# the outside walls, cut through: stone on both sides
for ex,sd in((0,3),(W-50,8)):
    r=np.random.default_rng(sd); q=rect(ex-5,0,ex+55,H); L.shape(q,'#8d7358',line=0,bev=0,ga=0); cm=L.clipmask(rect(ex,0,ex+50,H)); y=0; j=0
    while y<H:
        x=ex-20-(j%2)*18
        while x<ex+50: w=r.uniform(26,40); L.shape(rnd(rect(x+1,y+1,x+w-1,y+21),4),C('#cdb48c')*r.uniform(.88,1.05),line=1.4,ink=(84,60,42),bev=3,bk=.5,ga=.1,tex=cloth(.5,int(r.integers(99))),clip=cm); x+=w
        y+=22; j+=1
    L.stroke([(ex+(50 if ex==0 else 0),0),(ex+(50 if ex==0 else 0),H)],2.4,IK)
space.setback(L,.35,.03)
finish(L,(260,80),warm=.10,bloom=.13,vig=.15,sat=1.05)
A=L.a[...,:3][...,::-1].clip(0,255).round().astype(np.uint8); cv2.imwrite('rooms/landing.png',A)
if S==2: cv2.imwrite('/Users/ishani/Desktop/Projects/potted/assets/homes/landing.webp',A,[cv2.IMWRITE_WEBP_QUALITY,86])
print(A.shape)
