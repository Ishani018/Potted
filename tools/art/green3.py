"""The greenhouse, as seen through its door in the house: a timber garden room with three great arched windows, a panelled planting bench, rafters with glass between, pale stone tiles and long bars of low sun."""
from house_out import *
import space,os; FG=os.environ.get('FG')
import functools; TB='#8a5230' if __import__('os').environ.get('FG') else '#ecd5a4'; window=functools.partial(window,col=TB)
L=Layer(W,H); s=Space(eye=1.88,hor=214,f=1100,sun=(-.42,-.46,-.78)); p,P,k=s.p,s.P,s.k; r=np.random.default_rng(6); IK=(46,26,16)
ZB,XW,CL=6.0,2.72,2.86; outside(L,214,((980,.9) if FG else (590,.9)),3)
for x,w,a in((300,60,.16),(382,16,.12),(700,70,.13),(1040,54,.16),(1112,14,.12)): L.shape([(x+150,-10),(x+150+w,-10),(x-60+w,560),(x-60,560)],'#fff2cc',line=0,bev=0,ga=0,al=a,soft=3)
# ── roof: rafters running to the vanishing point, glass and sky between ──
for i,x in enumerate(np.linspace(-2.6,2.6,9)): s.box(L,x-.05,x+.05,CL,CL+.16,2.6,ZB,C(TB)*.95,300+i,90,1.7)
for z in(4.7,): s.box(L,-XW,XW,CL-.02,CL+.10,z,z+.10,C(TB)*.92,320,0,1.7)
# ── back wall: posts, three arches, beam ──
B=lambda u,v:p(u,v,ZB)
for i,c in enumerate((-1.80,0,1.80)): window(L,B,c,.80,.90,1.80,k(ZB),20+i*7,lights=3,hs=(1.38,),wall=(c-.90,c+.90,2.68))
for i,x in enumerate((-.90,.90)): s.box(L,x-.085,x+.085,.6,2.70,ZB-.10,ZB,TB,60+i,90,1.8)
for sg in(-1,1): s.box(L,*sorted((sg*XW,sg*(XW-.12))),0,2.70,ZB-.10,ZB,TB,66+sg,90,1.8)
s.box(L,-XW,XW,2.66,2.86,ZB-.12,ZB,C(TB)*1.02,70,0,1.9)
for x in(-.90,.90):                                                                                    # curved braces from post to beam
    for g in(-1,1): th_=np.linspace(0,math.pi/2,14); L.shape([p(x+g*(.07+.36*(1-math.cos(q_))),2.26+.40*math.sin(q_),ZB-.10) for q_ in th_]+[p(x+g*(.14+.29*(1-math.cos(q_))),2.26+.32*math.sin(q_),ZB-.10) for q_ in th_[::-1]],C(TB)*1.05,line=1.6,ink=IK,bev=2.5,bk=.5,tex=grain(30*g,1,3))
beam(L,[B(-XW,.98),B(XW,.98),B(XW,0),B(-XW,0)],C(TB)*.74,90,80)
# ── left: the house's cream stone with its lantern; right: one more window for the sun ──
ST=('#e0cca4','#d8c299','#e8d6b0','#cfb98f','#dcc69d'); SL=lambda u,v:p(-XW,CL-v,ZB-u); SR=lambda u,v:p(XW,v,ZB-u)
stones(L,SL,3.2,CL,13,ST,5,1.0,(112,86,62)); L.shadow([SL(0,0),SL(.25,0),SL(.25,CL),SL(0,CL)],0,0,10,.4)
s_=lambda u0,u1,v0,v1:[SR(u0,v0),SR(u1,v0),SR(u1,v1),SR(u0,v1)]
window(L,SR,.86,.66,.95,1.80,k(5.2)*.8,40,lights=2,hs=(1.38,),wall=(.10,1.62,2.86)); beam(L,s_(1.62,3.3,0,2.86),C(TB)*.82,90,43); beam(L,s_(0,3.3,0,.95),C(TB)*.74,90,44); beam(L,P([(XW,.95,ZB-.10),(XW,.95,3),(XW-.12,.95,3),(XW-.12,.95,ZB-.40)]),C(TB)*1.35,0,45)
for sg in(-1,1): beam(L,P([(sg*XW,CL,ZB),(sg*XW,CL,2.8),(sg*XW,CL-.20,2.8),(sg*XW,CL-.20,ZB)]),C(TB)*(.98 if sg<0 else .72),0,47+sg)
x,y=p(-XW+.12,1.92,5.0); lantern(L,x,y,1.0)
# ── floor: pale stone tiles ──
q=P([(-XW,0,ZB),(XW,0,ZB),(XW,0,2.4),(-XW,0,2.4)]); L.shape(q,'#8d7558',line=0,bev=0,ga=0); FL=L.clipmask(q); T=.46
for j in range(9):
    for i in range(-7,7):
        z0,z1=ZB-j*T,ZB-(j+1)*T; o=.5 if j%2 else 0; x0,x1=(i+o)*T,(i+1+o)*T; g=.007
        if z1<2.3: continue
        c=C(('#e2c79c','#d8bb90','#ead2a8','#d0b185','#dfc196')[int(r.integers(5))])*r.uniform(.92,1.03); L.shape(rnd(P([(x0+g,0,z0-g),(x1-g,0,z0-g),(x1-g,0,z1+g),(x0+g,0,z1+g)]),4),c*1.0,line=1.,ink=(112,84,60),bev=2.2,bk=.35,ga=.05,tex=cloth(1.5,int(r.integers(9999))),clip=FL)
def lit(q,al,c='#ffd596'): L.shape(P([s.floor(a) for a in q]),c,line=0,bev=0,ga=0,al=al,soft=1.5,clip=FL)
for c in(-1.80,0,1.80):
    for i in range(3):
        a=c-.80+1.6*i/3
        for v0,v1 in((1.0,1.36),(1.41,1.77)): lit([(a+.03,v0,ZB),(a+.50,v0,ZB),(a+.50,v1,ZB),(a+.03,v1,ZB)],.62)
for u in((.24,.84),(.90,1.50)):
    for v0,v1 in((1.0,1.36),(1.41,1.77)): lit([(XW,v0,ZB-u[0]),(XW,v0,ZB-u[1]),(XW,v1,ZB-u[1]),(XW,v1,ZB-u[0])],.55)
L.shadow(P([(-XW,0,ZB),(-XW,0,2.6),(-XW+.25,0,2.6),(-XW+.25,0,ZB)]),0,0,8,.42,clip=FL); L.shadow(P([(XW,0,ZB),(XW,0,2.6),(XW-.4,0,2.6),(XW-.4,0,ZB)]),0,0,10,.40,clip=FL)
SH=(40,20,14); th=lambda q,al,b=5:L.shadow(P([s.floor(a) for a in q]),0,0,b,al,SH,clip=FL)
space.setback(L,.50,.05)
# ── the long planting bench under the windows ──
WD='#bb7640'; X0,X1,Z0,Z1,BH=-2.56,2.56,5.02,5.60,.94
O=Layer(W,H); L.shadow(P([(X0,0,Z0-.02),(X1,0,Z0-.02),(X1-.3,0,Z0-.42),(X0-.3,0,Z0-.42)]),0,0,8,.50,SH,clip=FL)
def under(x0,x1,y,z,h,al=.45,b=4): O.shadow(P([(x0,y,z),(x1,y,z),(x1,y-h,z),(x0,y-h,z)]),0,0,b,al,(30,14,8),clip=O.alpha().clip(0,1))
F=lambda x0,x1,v0,v1:P([(x0,v1,Z0),(x1,v1,Z0),(x1,v0,Z0),(x0,v0,Z0)])
PT_=C('#b4604f' if FG else '#9dbab8'); beam(O,F(X0+.04,X1-.04,0,BH-.05),PT_*.92,90,90); n=8; pw=(X1-X0-.08)/n
for i in range(n):
    a=X0+.04+i*pw; 
    if i in(0,1,6,7):
        beam(O,F(a+.07,a+pw-.07,.16,.74),PT_*.80,90,100+i,1.4,3,-.5); beam(O,F(a+.125,a+pw-.125,.23,.67),PT_*1.03,90,110+i,1.3,3,.7); kx,ky=p(a+(pw-.10 if i%2==0 else .10),.50,Z0); O.shape(ell(kx,ky,4.2,4.2),'#c2904a',line=1.3,ink=IK,bev=1.8)
OPEN=(X0+.04+2*pw+.05,X0+.04+6*pw-.05); q=F(*OPEN,.13,.76); O.shape(q,'#6b3630' if FG else '#4c666a',line=1.8,ink=IK,bev=0,ga=.22,g=(0,-1)); qm=O.clipmask(q)      # one wide open shelf between the doors: the pots standing in it are real ones, placed by the game
for i in range(12): x=OPEN[0]+i*(OPEN[1]-OPEN[0])/12; O.stroke(P([(x,.76,Z0),(x,.13,Z0)]),1.1,(40,56,60),clip=qm,al=.6)
O.shape(F(*OPEN,.13,.185),C(WD)*1.12,line=1.4,ink=IK,bev=0,ga=.1,tex=grain(0,1,8)); O.shadow(F(*OPEN,.62,.76),0,0,6,.55,(20,8,4),clip=qm); O.shadow(F(OPEN[0],OPEN[0]+.05,.13,.76),0,0,5,.45,(20,8,4),clip=qm); O.shadow(F(OPEN[1]-.05,OPEN[1],.13,.76),0,0,5,.45,(20,8,4),clip=qm); print('open',[tuple(round(v) for v in a) for a in q])
beam(O,F(X0+.02,X1-.02,0,.09),PT_*.74,0,130)
for i in range(3)[::-1]: d=(Z1-Z0+.05)/3; s.box(O,X0,X1,BH-.05,BH,Z0-.05+i*d+.004,Z0-.05+(i+1)*d-.004,C(WD)*(1.0,1.08,.96)[i],140+i*7,0,1.8,top=1.55)
under(X0+.03,X1-.03,BH-.05,Z0,.05,.6); O.shape(P([(X0+.1,BH,Z1),(X1-.1,BH,Z1),(X1-.7,BH,Z0),(X0-.4,BH,Z0)]),'#ffcf80',line=0,bev=0,ga=0,al=.16,soft=5,clip=O.clipmask(P([(X0,BH,Z1),(X1,BH,Z1),(X1,BH,Z0),(X0,BH,Z0)]))); L.over(O)
# ── two low benches in front ──
for sg in(-1,1):
    x0,x1=(-2.42,-.86) if sg<0 else(.86,2.42); O=Layer(W,H); a,b,h=4.50,4.88,.42; th([(x0,h,a),(x1,h,a),(x1,h,b),(x0,h,b)],.55); L.shadow(P([(x0,0,a),(x1,0,a),(x1,0,b),(x0,0,b)]),0,2,6,.45,SH,clip=FL)
    for x in(x0+.08,x1-.16): s.box(O,x,x+.08,0,h-.04,b-.10,b-.03,WD,200+sg,90,1.6,front=.66)
    s.box(O,x0+.16,x1-.16,.12,.17,b-.09,b-.05,WD,203+sg,0,1.6,front=.80)
    s.box(O,x0+.13,x1-.13,h-.13,h-.045,a+.04,a+.06,WD,220+sg,0,1.6,front=.86)
    for x in(x0+.05,x1-.13): s.box(O,x,x+.08,0,h-.045,a+.02,a+.09,WD,224+sg,90,1.8)
    for i in range(3)[::-1]: d=(b-a)/3; s.box(O,x0,x1,h-.045,h,a+i*d+.005,a+(i+1)*d-.005,C(WD)*(1.04,.95,1.0)[i],210+i*5+sg,0,1.8,top=1.58)
    under(x0+.03,x1-.03,h-.045,a+.02,.04,.5)
    L.over(O)
# ── the hanging lamp ──
O=Layer(W,H); x,y=p(0,2.44,4.9); import lamps as LP; LP.pendant(O,x,y+14,.92,-6,'#5f8f9c')
L.over(O)
# ── a white-flowering bush in clay, like the one by the balcony door; a climber on the beam ──
vine(L,[p(-2.72,2.80,5.7),p(-2.3,2.72,5.88),p(-1.75,2.80,5.88),p(-1.25,2.70,5.88)],.17,17,15,5,.07); trail(L,*p(-2.25,2.72,5.86),70,7,14,3); trail(L,*p(-1.62,2.74,5.86),46,6,13,4)
import lamps as LP; print('can stands at',LP.stool(L,s,0,4.05,.20,.21,'#b06d3e',FL))
finish(L,(1180,-40),warm=.18,bloom=.34,vig=.13,sat=1.07); im=L.image()[...,:3]; cv2.imwrite('rooms/green3_flat.png' if FG else 'rooms/green3.png',im); g=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); print('L %.0f a %.0f b %.0f'%(g[...,0].mean(),g[...,1].mean()-128,g[...,2].mean()-128))
