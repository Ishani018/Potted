"""The leaves of the shelf plants: every species has its own leaf and its own way of standing in the pot.
back(): drawn behind the stems. front(): in front of them, rolling over the rim in a curve that follows the pot's mouth. Nothing ends in a straight line."""
from foliage import *
#           palette                                leaf    length width
GR=dict(daisy=('#2f6238','#5d9a40','#a4c652'),marigold=('#35603a','#5f913c','#a0bb4e'),rose=('#2f6243','#52935a','#98c26c'),peony=('#2d5c38','#558f42','#9abf56'),poppy=('#3c6844','#6c9c54','#a9c66c'),hydrangea=('#285a3e','#4c924e','#92c266'),
 snapdragon=('#2f6234','#5a983c','#a2c44c'),moonbell=('#2a5e40','#4d9550','#93c464'),midnightlily=('#2b5a36','#4f8c40','#93b954'),frostrose=('#326358','#58967a','#a0c89a'),goldenrose=('#36643a','#5f974a','#a8c660'),dreamhydrangea=('#2b5c44','#529658','#9ac872'),bleedingheart=('#3a6a46','#6fa35a','#b2cf78'),ivoryhibiscus=('#23513a','#3f8448','#82b65a'))
def mouth(u): return math.sqrt(max(0,1-u*u))            # the curve of the rim, 0 at the sides, 1 in the middle
class Cast:
    def __init__(s,L,ox,oy,key,k,dry): s.L,s.ox,s.oy,s.key,s.k,s.dry,s.G=L,ox,oy,key,k,dry,GR[key]; s.i=0
    def put(s,x,y,a,ln,wd,t,kind,bend=.4,mode='leaf',n=5,fat=.5,small=.42):
        """x -1..1 across the mouth, y above the soil"""
        k=s.k; g=grav(a); X=s.ox+x*46*(k*.75+.25); Y=s.oy-(y+5)*k; ln*=.90 if math.sin(a)>.2 else .96; r=np.random.default_rng(sum(map(ord,s.key))+s.i*41); s.i+=1; a+=r.normal(0,.05); ln*=(.42+.58*k)*r.uniform(.96,1.04); up=max(0,-math.sin(a))
        if s.dry: a+=g*(.25+.55*up); bend=bend*1.3+.45*up; wd*=.78; fat*=.78
        if mode=='leaf': leaf(s.L,X,Y,a,ln,ln*wd,s.G,t,kind,g*bend)
        else: spray(s.L,X,Y,a,ln,s.G,t,n,kind,fat,g*bend,small)
    def soil(s,h=.5): k=s.k; w=40*(k*.75+.25); s.L.shape(smooth([(s.ox-w,s.oy-3),(s.ox-w*.62,s.oy-22*h*k-3),(s.ox,s.oy-30*h*k-3),(s.ox+w*.62,s.oy-22*h*k-3),(s.ox+w,s.oy-3),(s.ox+w*.6,s.oy+5),(s.ox,s.oy+8),(s.ox-w*.6,s.oy+5)],True,6),C(s.G[0])*.82,line=0,bev=0,ga=0)
# each entry: x, y, angle, length, tone. back, then front (lower leaves first, light ones last)
def lay(c,D,wd,kind,bend=.4,mode='leaf',**q):
    for j,(x,y,a,ln,t) in enumerate(D): c.put(x,y,a,ln,wd,t,kind,bend,mode,**q)
MID=dict(daisy=('spoon',.46,34,'leaf'),marigold=('lance',.40,40,'spray',5,.46,.52),rose=('oval',.6,42,'spray',3,.70,.62),peony=('lance',.4,42,'spray',3,.42,.68),poppy=('poppy',.50,42,'leaf'),snapdragon=('lance',.28,36,'leaf'),moonbell=('strap',.20,38,'leaf'),midnightlily=('lance',.29,40,'leaf'),bleedingheart=('trefoil',.92,36,'leaf'),ivoryhibiscus=('hibi',.72,38,'leaf'))
MID['goldenrose']=MID['frostrose']=MID['rose']
def middle(c,key,k):
    """three upright leaves in front of the stems, so the plant has a body and not a fan of bare sticks"""
    if key not in MID: return
    kd,wd,ln,mode,*z=MID[key]; q=dict(zip(('n','fat','small'),z)); D=[(-.30,14,-2.25,ln,.55),(.32,15,-.86,ln*1.05,1.25),(.0,9,-1.68,ln*.98,.9)]
    lay(c,D if k>.6 else D[1:],wd,kd,.30,mode,**q)
def few(D,k,must=0): return D if k>.9 else D[-max(3,int(round(len(D)*(.55 if k<.6 else .8)))):]
def back(L,ox,oy,key,k,dry):
    c=Cast(L,ox,oy,key,k,dry); c.i=100
    if k>.6: c.soil(.5 if not dry else .3)
    if key=='daisy': lay(c,few([(-.6,6,-2.75,48,.3),(.6,6,-.42,48,1.),(-.4,12,-2.3,44,.5),(.4,12,-.85,46,1.2),(0,12,-1.7,38,.7)],k),.44,'spoon',.6)
    elif key=='marigold': lay(c,few([(-.5,4,-2.75,46,.3),(.5,4,-.40,46,1.),(-.4,10,-2.25,48,.5),(.4,10,-.90,48,1.2),(0,14,-1.6,44,.8)],k),.4,'lance',.35,'spray',n=5,fat=.46,small=.50)
    elif key in('rose','goldenrose','frostrose'): lay(c,few([(-.5,4,-2.62,47,.3),(.55,4,-.52,47,1.),(-.4,12,-2.2,54,.5),(.4,12,-.88,54,1.2)],k),.6,'oval',.4,'spray',n=3,fat=.70,small=.58)
    elif key=='peony': lay(c,few([(-.5,4,-2.62,48,.3),(.55,4,-.52,48,1.),(-.4,12,-2.2,54,.5),(.4,12,-.92,54,1.2)],k),.4,'lance',.35,'spray',n=3,fat=.40,small=.66)
    elif key=='poppy': lay(c,few([(-.5,4,-2.85,54,.4),(.5,4,-.30,54,1.),(-.45,10,-2.4,56,.5),(.45,10,-.78,56,1.2),(-.1,14,-1.95,50,.7),(.15,14,-1.25,48,1.)],k),.46,'poppy',.65)
    elif key in('hydrangea','dreamhydrangea'): lay(c,[(-.5,6,-2.85,56,.3),(.5,6,-.30,56,1.),(-.4,16,-2.35,50,.5),(.4,16,-.82,50,1.1)],.70,'broad',.35)
    elif key=='snapdragon': lay(c,few([(-.6,2,-2.85,44,.3),(.6,2,-.30,44,1.),(-.5,8,-2.45,46,.5),(.5,8,-.72,46,1.2),(-.25,10,-2.05,42,.7),(.25,10,-1.1,42,1.)],k),.26,'lance',.25)
    elif key=='moonbell': lay(c,[(-.4,4,-2.75,70,.3),(.4,4,-.42,70,1.),(-.35,8,-2.35,66,.5),(.35,8,-.82,66,1.2),(-.1,8,-1.95,52,.7),(.1,8,-1.2,50,1.)],.17,'strap',1.05)
    elif key=='midnightlily': lay(c,[(-.4,4,-2.8,54,.3),(.4,4,-.36,54,1.),(-.35,10,-2.35,52,.5),(.35,10,-.80,52,1.2),(0,12,-1.6,44,.8)],.27,'lance',.45)
    elif key=='bleedingheart': lay(c,[(-.5,4,-2.75,58,.3),(.5,4,-.40,58,1.),(-.4,10,-2.2,54,.5),(.4,10,-.92,54,1.2)],.90,'trefoil',.3)
    elif key=='ivoryhibiscus': lay(c,[(-.55,6,-2.7,46,.3),(.55,6,-.45,46,1.),(-.45,24,-2.5,42,.5),(.45,24,-.62,42,1.2),(0,30,-1.6,40,.8)],.66,'hibi',.3)
def front(L,ox,oy,key,k,dry):
    c=Cast(L,ox,oy,key,k,dry); c.i=60; middle(c,key,k); c.i=1
    if key=='daisy': lay(c,few([(-.80,4,2.75,28,.2),(.80,4,.42,28,.9),(-.34,2,2.15,24,.4),(.40,2,1.05,24,.8),(.02,2,1.62,20,.5),(-.55,12,2.90,34,.8),(.55,13,.22,36,1.6),(-.12,12,2.35,28,1.),(.20,13,.80,30,1.8)],k),.50,'spoon',.5)
    elif key=='marigold': lay(c,few([(-.7,3,2.75,36,.25),(.7,3,.42,36,.9),(.02,3,1.6,28,.5),(-.42,13,2.92,42,.9),(.45,14,.20,44,1.6)],k),.4,'lance',.45,'spray',n=5,fat=.48,small=.52)
    elif key in('rose','goldenrose','frostrose'): lay(c,few([(-.62,3,2.72,40,.25),(.62,3,.44,40,.9),(.02,3,1.62,30,.4),(-.32,16,2.92,46,.95),(.34,17,.22,48,1.65)],k),.6,'oval',.45,'spray',n=3,fat=.72,small=.62)
    elif key=='peony': lay(c,few([(-.62,3,2.70,42,.25),(.62,3,.46,42,.9),(-.10,3,1.85,34,.5),(.34,4,1.10,34,1.),(-.34,15,2.90,46,.85),(.36,16,.24,48,1.6)],k),.4,'lance',.45,'spray',n=3,fat=.42,small=.66)
    elif key=='poppy': lay(c,few([(-.7,3,2.75,38,.25),(.7,3,.42,38,.9),(-.24,3,2.05,30,.5),(.30,3,1.12,30,.9),(-.42,13,2.95,44,.9),(.44,14,.18,46,1.6),(.02,12,1.45,32,1.2)],k),.52,'poppy',.55)
    elif key in('hydrangea','dreamhydrangea'): lay(c,few([(-.55,5,2.75,42,.2),(.58,5,.42,42,.85),(-.02,5,1.70,34,.45),(-.32,18,2.62,48,.9),(.32,19,.58,50,1.55)],k),.76,'broad',.35)
    elif key=='snapdragon': lay(c,few([(-.75,2,2.75,30,.2),(.75,2,.40,30,.8),(-.35,2,2.2,26,.45),(.38,2,.98,26,.9),(0,2,1.6,24,.6),(-.5,10,2.98,36,.9),(.5,10,.16,38,1.6),(-.14,10,2.5,30,1.1),(.2,11,.66,32,1.8)],k),.28,'lance',.35)
    elif key=='moonbell': lay(c,few([(-.5,2,2.9,46,.25),(.5,2,.26,46,.9),(-.2,2,2.4,34,.5),(.26,2,.78,34,1.),(-.3,9,-2.95,56,.9),(.3,9,-.20,58,1.6),(.02,6,1.4,28,1.2)],k),.20,'strap',.85)
    elif key=='midnightlily': lay(c,few([(-.62,3,2.8,38,.25),(.62,3,.36,38,.9),(-.2,3,2.15,30,.5),(.26,3,1.0,30,.9),(-.36,11,3.0,44,.9),(.38,12,.12,46,1.6),(.02,9,1.5,28,1.2)],k),.29,'lance',.45)
    elif key=='bleedingheart': lay(c,few([(-.6,3,2.75,40,.25),(.6,3,.42,40,.9),(-.26,3,2.0,34,.45),(.24,3,1.15,34,.8),(-.32,14,2.88,46,.9),(.36,15,.26,48,1.55)],k),.92,'trefoil',.35)
    elif key=='ivoryhibiscus': lay(c,few([(-.62,4,2.7,36,.2),(.64,4,.46,36,.85),(-.20,4,2.0,30,.45),(.24,4,1.15,30,.8),(-.36,17,2.85,40,.9),(.38,18,.30,42,1.6),(.02,15,1.55,30,1.2)],k),.74,'hibi',.35)
