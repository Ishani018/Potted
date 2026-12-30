# what is built into a room, so you know at once which room it is. Runs inside homes.py. Each piece: carcass, then what sits in it, then what stands on it.
TM=C(PAL['tim']) if FLAT!=2 else C('#ecdcb8'); BRS='#e0a63f'; EN=C('#fdf6e6'); TOPW=C('#b9743f')
def shp(q,c,ln=1.7,bev=2.5,sd=0,ang=0,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.5,ga=.08,tex=grain(ang,.8,sd),**k)
def smooths(q,c,ln=1.8,bev=4,**k): L.shape(q,c,line=ln,ink=IK,bev=bev,bk=.6,**{**dict(ga=.12,g=(1,.2)),**k})
def grnd(x0,x1,z0,z1,al=.48): L.shadow(P([(x0-.03,0,z0-.12),(x1+.03,0,z0-.12),(x1+.06,0,z1),(x0,0,z1)]),2,2,8,al,SH,clip=FL)
def block(x0,x1,z): BLOCKS.append([round(p(x0,0,z)[0]/W,4),round(p(x1,0,z)[0]/W,4),round(p(0,0,z)[1]/H,4)])
def knob(x,y,z,r=4.2): a,b=p(x,y,z); L.shape(ell(a,b,r,r),BRS,line=1.4,ink=IK,bev=1.8,bk=.9)
def door(x0,x1,y0,y1,z,c,kn=1): F=Bk(z); shp(m_(F,box(x0,x1,y0,y1)),c,1.6,2.5,3,90); shp(m_(F,box(x0+.05,x1-.05,y0+.05,y1-.05)),C(c)*.86,1.2,0,4,90); shp(m_(F,box(x0+.075,x1-.075,y0+.075,y1-.075)),C(c)*1.05,1.1,2,5,90); kn and knob(x1-.035 if kn>0 else x0+.035,y1-.14,z)
def drawer(x0,x1,y0,y1,z,c): F=Bk(z); shp(m_(F,box(x0,x1,y0,y1)),C(c)*1.03,1.6,2.5,6); knob((x0+x1)/2,(y0+y1)/2,z)
def pot_(x,y,z,h,w,c,plant=1):
    a,b=p(x,y,z); k=s.k(z); L.shadow(ell(a+2,b,w*k*.6,4),0,1,3,.4,SH)
    if plant:
        r_=np.random.default_rng(int(x*97)%999+3)
        for i in range(17): t=-math.pi/2+(i/16-.5)*2.5; n=(.13+.06*r_.uniform())*k; leaf(L,a+(i/16-.5)*w*k*.6,b-h*k,t,n,n*.34,('#6f9a5a','#86ad66','#5d8a55')[i%3])
    smooths([(a-w*k*.42,b),(a+w*k*.42,b),(a+w*k*.5,b-h*k),(a-w*k*.5,b-h*k)],c,1.6,3)
if SUB=='k':
    CB={1:'#7fa08a',2:'#7fa6b8',3:'#5f8088'}[FLAT]; WL={1:'#f8eed6',2:'#fbf3e0',3:'#f3e2c0'}[FLAT]; z0,z1,h=5.42,ZB-.01,.90; x0,x1=-2.38,1.02; wx=-.2
    x0,x9=-X+.17,X-.17; tw=L.clipmask(m_(B,box(x0,x9,h,1.62))); keep=L.a.copy(); tiled(B,x0,x9,h,1.50,tw,1.0,WL,.125); shp(m_(B,box(x0,x9,1.49,1.535)),TM*1.1,1.5,2,8)                     # splashback, stopping at the window's frame
    wq=[(wx+(.56+.10)*math.cos(t),1.62+(.56+.10)*math.sin(t)) for t in np.linspace(0,math.pi,40)]+[(wx-.75,1.10),(wx+.75,1.10)]; wm=L.clipmask(m_(B,box(wx-.755,wx+.755,1.112,1.222)))+L.clipmask(m_(B,box(wx-.665,wx+.665,1.2,1.62))); wm=np.clip(wm,0,1)[...,None]; L.a=L.a*(1-wm)+keep*wm
if SUB=='b':
    # curtains at the window, a built-in wardrobe in the corner by the bathroom
    c,w,y0,sp=WINS[0]; CU={1:'#c9705a',2:'#8f7fa8',3:'#a8453f'}[FLAT]; Q=Bk(ZB-.06); rod=2.40; q=[(c-1.02,rod),(c+1.02,rod)]
    for sg in(-1,1):
        e=lambda v:.36-.13*math.exp(-((v-1.15)/.30)**2); vs=np.linspace(rod-.02,.66,22); q_=m_(Q,[(c+sg*(.98-e(v)),v) for v in vs]+[(c+sg*.98,v) for v in vs[::-1]]); L.shadow(q_,4,4,6,.34,SH); L.shape(q_,CU,line=1.9,ink=IK,bev=4,bk=.5,ga=.1,tex=cloth(.4,3)); cm=L.clipmask(q_)
        for j in range(1,5): L.stroke(smooth([Q(c+sg*(.98-e(v)*j/5),v) for v in vs[::3]],False,5),(2.4,1.4)[j%2],C(CU)*.68,clip=cm)
        shp(m_(Q,[(c+sg*.98,1.20),(c+sg*.98,1.10),(c+sg*.72,1.08),(c+sg*.72,1.17)]),'#f3e2c0',1.5,2)
    L.stroke(m_(Q,q),7.5,IK); L.stroke(m_(Q,q),4.4,BRS); [L.shape(ell(*Q(u,rod),6.5,6.5),BRS,line=1.6,ink=IK,bev=2.5) for u in(c-1.03,c+1.03)]; [shp(m_(Q,box(c+sg*.99-.02,c+sg*.99+.02,rod-.02,rod+.07)),BRS,1.3,1) for sg in(-1,1)]
