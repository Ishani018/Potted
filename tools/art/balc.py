"""The balcony at golden hour, as seen through its door in the house: cream stone and a lantern, a timber pergola, a turned railing, and the town's roofs below the castle."""
from house_out import *
import space,os; FG=os.environ.get('FG')
import functools; TB='#a7663a'; window=functools.partial(window,col=TB)
L=Layer(W,H); s=Space(eye=1.7,hor=330,f=1000,sun=(-.46,-.52,-.72)); p,P,k=s.p,s.P,s.k; r=np.random.default_rng(8); IK=(46,26,16); HZ=C('#f6b684')
ZB,XL,XR=5.2,-2.9,2.95; BY=2.86
outside(L,330,(430,1.05) if FG else (930,1.30),5,1.0,'#5f93b8',1.)
O=Layer(W,H)                                                                                           # the town, just under us
for a in((300,424,56,44,'#dfc096','#8a4632',.34,1),(372,410,50,50,'#e8cfa4','#a4533a',.36,2),(560,414,58,44,'#ecd8b0','#8a4632',.36,3),(1130,414,56,46,'#dfc096','#a4533a',.36,8),(336,452,74,50,'#ecd8b0','#b0603c',.20,4),(430,446,60,66,'#e2c79c','#8f4a34',.22,5),(502,462,82,44,'#efdcb8','#a4533a',.18,6),(622,452,70,58,'#e8cfa4','#8f4a34',.20,7),(1064,450,68,60,'#e2c79c','#8f4a34',.20,9),(1160,462,86,46,'#ecd8b0','#b0603c',.18,10)): house(O,*a[:6],a[6]+.15,a[7],HZ=HZ)
for i,x in enumerate(range(230,1310,66)): crown(O,x+r.uniform(-14,14),482+r.uniform(-8,8),50,34,[mix(C(c)*.86,HZ,.08) for c in TL],r)
O.a=cv2.GaussianBlur(O.a,(0,0),1.15*S); L.over(O); L.shape(rect(-5,488,W+5,H),'#24433f',line=0,bev=0,ga=.1,soft=5)
for j,y in enumerate((512,566,618)):
    for i in range(12): crown(L,60+i*118+(j%2)*58,y,96,54,[C('#26473e'),C('#32594a'),C('#476c52')],r)
TW='#e6d2a6' if FG else '#b06d3e'
# ── stone floor and the light across it ──
q=P([(XL,0,ZB),(XR,0,ZB),(XR,0,2.2),(XL,0,2.2)]); L.shape(q,'#8d7558',line=0,bev=0,ga=0); FL=L.clipmask(q); T=.46
for j in range(8):
    for i in range(-8,8):
        z0,z1=ZB-j*T,ZB-(j+1)*T; o=.5 if j%2 else 0; x0,x1=(i+o)*T,(i+1+o)*T; g=.007
        if z1<2.2: continue
        L.shape(rnd(P([(x0+g,0,z0-g),(x1-g,0,z0-g),(x1-g,0,z1+g),(x0+g,0,z1+g)]),4),C(('#e6c898','#dcbc8e','#ecd2a2','#d6b484','#e4c492')[int(r.integers(5))])*r.uniform(.94,1.03),line=1.,ink=(120,88,62),bev=2.2,bk=.35,ga=.05,tex=cloth(1.5,int(r.integers(9999))),clip=FL)
L.shape(q,'#ffd08a',line=0,bev=0,ga=0,al=.10)
SH=(58,34,40); th=lambda q,al,b=2.5:L.shadow(P([s.floor(a) for a in q]),0,0,b,al,SH,clip=FL)
RH,xs=.98,np.arange(XL+.30,XR-.1,.27)
th([(XL,RH-.10,ZB),(XR,RH-.10,ZB),(XR,RH,ZB),(XL,RH,ZB)],.50); th([(XL,.02,ZB),(XR,.02,ZB),(XR,.16,ZB),(XL,.16,ZB)],.5)
for x in xs: th([(x-.035,.14,ZB),(x+.035,.14,ZB),(x+.05,.42,ZB),(x+.03,.88,ZB),(x-.03,.88,ZB),(x-.05,.42,ZB)],.44,2)
space.setback(L,.50,.04)
# ── railing: across the back, and coming towards us on the right ──
O=Layer(W,H); kb=k(ZB)
for i,x in enumerate(xs): X,_=p(x,0,ZB); baluster(O,X,p(x,RH-.09,ZB)[1],p(x,.15,ZB)[1],.062*kb,C(TW)*.96,i)
s.box(O,XL,XR,.0,.16,ZB-.06,ZB+.06,TW,10,0,1.8,top=1.5); s.box(O,XL,XR,RH-.10,RH-.03,ZB-.05,ZB+.05,C(TW)*.86,11,0,1.7); s.box(O,XL,XR,RH-.03,RH+.03,ZB-.10,ZB+.10,C(TW)*1.05,12,0,1.9,top=1.7); L.over(O)
# ── the house wall ──
ST=('#cf8a6c','#c67f63','#d8977a','#bf775c','#cc8768') if FG else ('#e6d4ac','#decaa0','#ecdcb6','#d8c298','#e4d0a6'); SL=lambda u,v:p(XL,3.4-v,ZB+.02-u); stones(L,SL,3.2,3.4,15,ST,5,1.0,(120,92,68)); L.shadow([SL(0,0),SL(.10,0),SL(.10,3.4),SL(0,3.4)],0,0,8,.35)
SR=lambda u,v:p(XR,3.4-v,ZB+.02-u); stones(L,SR,3.2,3.4,15,ST,23,.90,(120,92,68)); L.shadow([SR(0,0),SR(.10,0),SR(.10,3.4),SR(0,3.4)],0,0,8,.40)      # the house folds round the balcony on both sides
for F_ in(SL,SR): L.shadow([F_(0,3.36),F_(3.2,3.36),F_(3.2,3.42),F_(0,3.42)],0,0,9,.40)
# ── pergola: slats against the sky, two cross beams, posts and braces ──
for i,x in enumerate(np.arange(-2.7,3.0,.42)): s.box(L,x-.032,x+.032,BY+.18,BY+.34,2.5,ZB+.35,C(TW)*(.96,1.03,.9)[i%3],60+i,90,1.5)
for x0,sd in((XR-.02,1),): s.box(L,x0-.16,x0,0,BY,ZB-.09,ZB+.07,TW,80,90,2.0)
s.box(L,XL,XL+.15,.0,BY,ZB-.09,ZB+.07,TW,81,90,2.0)
s.box(L,XL,XR,BY,BY+.18,ZB-.09,ZB+.05,C(TW)*1.02,82,0,2.0)
for x,g in((XL+.15,1),(XR-.18,-1)): z=ZB-.09; th_=np.linspace(0,math.pi/2,16); L.shape([p(x,BY,z),p(x+g*.74,BY,z),p(x+g*.74,BY-.09,z)]+[p(x+g*(.10+.60*(1-math.cos(q_))),BY-.80+.68*math.sin(q_),z) for q_ in th_[::-1]]+[p(x+g*.09,BY-.88,z),p(x,BY-.88,z)],C(TW)*1.04,line=1.8,ink=IK,bev=3,bk=.5,tex=grain(35*g,1,3))
ZF=4.15; s.box(L,XL,XR,BY+.02,BY+.18,ZF-.07,ZF+.07,C(TW)*1.04,83,0,2.0)
H1,H2=p(0,BY,ZB-.09)[1],p(0,BY+.02,ZF-.07)[1]; HK=[]
for i in range(8):
    z,y=(ZF-.07,H2) if i%2 else(ZB-.09,H1); x=(258+i*129) if i else 326; L.shape(ell(x,y-1,6,4),'#3a3230',line=1.4,ink=(24,18,16),bev=1.5); L.stroke(smooth([(x,y+1),(x,y+8),(x+5,y+12),(x+1,y+17),(x-4,y+13)],False,5),2.6,(40,32,30)); HK.append((x,y+14))
print('hooks',[(x,round(y)) for x,y in HK])
x,y=p(XL+.14,2.12,4.62); lantern(L,x+6,y,1.10)
x,y=p(XR-.14,1.80,4.35); lantern(L,x-6,y,1.25)
vine(L,[p(XR-.04,.02,ZB-.1),p(XR-.12,.8,ZB-.1),p(XR-.10,1.5,ZB-.1),p(XR-.05,2.1,ZB-.1),p(XR-.16,2.6,ZB-.1),p(XR-.6,2.95,ZB-.1),p(XR-1.2,2.98,ZB-.1)],.17,18,16,5,.08)
import lamps as LP; print('can stands at',LP.stool(L,s,-1.30,4.45,.36,.20,'#a7663a',FL))
finish(L,(1000,250),warm=.12,bloom=.20,vig=.17,sat=1.06); im=L.image()[...,:3]; cv2.imwrite('rooms/balc_flat.png' if FG else 'rooms/balc.png',im); g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); print('L %.0f a %.0f b %.0f'%(g[...,0].mean(),g[...,1].mean()-128,g[...,2].mean()-128))
