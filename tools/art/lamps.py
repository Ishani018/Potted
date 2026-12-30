"""The shops' hanging lamp: an enamel bell on a cord, brass cap and rim, the bulb and the lit inside showing, and its light on the air."""
from paint import *
import math
INKL=(58,28,18); BRASS='#dca548'
LEAD='#6e3f1c'
def _lit(L,q,cx,cy,rx,ry,k):
    """lit amber glass: deep honey at the edge, bright gold inside, a white-hot heart where the bulb is"""
    L.shape(q,'#ee9f38',line=0,bev=0,ga=0); cm=L.clipmask(q)
    L.shape(ell(cx,cy,rx*.92,ry*.92),'#fbbd52',line=0,bev=0,ga=0,al=.95,soft=6*k,clip=cm); L.shape(ell(cx,cy+ry*.06,rx*.66,ry*.64),'#ffdc7e',line=0,bev=0,ga=0,al=.95,soft=6*k,clip=cm); L.shape(ell(cx,cy+ry*.10,rx*.34,ry*.36),'#fffbe0',line=0,bev=0,ga=0,al=1,soft=4*k,clip=cm)
    return cm
def light(L,x,y,k,r=1.):
    """the lamp's light on the air and the wall behind it"""
    L.glow(ell(x,y,150*k*r,135*k*r),52,.26,(255,190,96)); L.glow(ell(x,y,82*k*r,76*k*r),26,.36,(255,208,118)); L.glow(ell(x,y,44*k*r,42*k*r),10,.42,(255,232,164))
def chain(L,x,y0,y1,k):
    L.stroke([(x,y0),(x,y1)],1.6*k,(64,36,18)); n=max(2,int((y1-y0)/(6.2*k)))
    for i in range(n):
        y=y0+(i+.5)*(y1-y0)/n
        if i%2: L.stroke([(x,y-3.2*k),(x,y+3.2*k)],3.4*k,(64,36,18)); L.stroke([(x-.3*k,y-2.6*k),(x-.3*k,y+2.4*k)],1.5*k,'#e8b554')
        else: q=ell(x,y,2.7*k,4.0*k,0,14); L.stroke(q,2.9*k,(64,36,18),True); L.stroke(q,1.3*k,'#dba545',True)
def tier(L,x,y,w0,w1,h,k,c=BRASS):
    """one turned brass step: wide lip, light from the left"""
    q=[(x-w0*k,y)]+[(x+w0*k*math.cos(t),y+w0*.20*k*math.sin(t)) for t in np.linspace(math.pi,0,16)]+[(x+w0*k,y),(x+w1*k,y-h*k)]+[(x+w1*k*math.cos(t),y-h*k-w1*.16*k*math.sin(t)) for t in np.linspace(0,math.pi,12)]+[(x-w1*k,y-h*k)]
    L.shape(q,c,line=1.7*k**.5,ink=INKL,bev=2.4*k,bk=.85,g=(1,.1),ga=.34); L.stroke([(x+w0*.74*k*math.cos(t),y-1.2*k+w0*.16*k*math.sin(t)) for t in np.linspace(math.pi*.92,math.pi*.60,8)],1.7*k,'#ffeeb4')
def cap(L,x,y,k,top,w=20):
    """stepped brass cap, ring and chain up to a ceiling rose"""
    chain(L,x,top,y-31*k,k); tier(L,x,y,w,w*.62,9,k); tier(L,x,y-9*k,w*.66,w*.34,8,k,'#e3b052'); tier(L,x,y-17*k,w*.40,w*.20,7,k); q=ell(x,y-28*k,4.4*k,5*k,0,18); L.stroke(q,3.8*k,INKL,True); L.stroke(q,1.9*k,'#e8b554',True)
    if top>0: tier(L,x,top+1*k,11,8,4,k)
def globe(L,x,y,k,top):
    """a globe lantern of amber glass panes in brass"""
    light(L,x,y,k); R=32*k; q=ell(x,y,R,R*.98,0,60); cm=_lit(L,q,x,y,R,R,k)
    for t in(-.92,-.38,.38,.92): pts=[(x+t*R*math.cos(a),y+R*.98*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,22)]; L.stroke(pts,3.0*k,LEAD,clip=cm); L.stroke([(a-.7*k,b) for a,b in pts],1.0*k,'#c98a3c',clip=cm)
    b_=[(x+R*math.cos(t),y+1.5*k+R*.17*math.sin(t)) for t in np.linspace(math.pi,0,30)]; L.stroke(b_,3.6*k,LEAD,clip=cm); L.stroke([(a,b-.6*k) for a,b in b_],1.5*k,'#e0a748',clip=cm)
    L.shape(ell(x-R*.50,y-R*.46,R*.13,R*.22,.6),'#fff6d8',line=0,bev=0,ga=0,al=.75,soft=1.2,clip=cm); L.stroke(q,2.1*k**.5,INKL,True); cap(L,x,y-R*.80,k,top,19)
    tier(L,x,y+R*1.02,13,17,6,k); tier(L,x,y+R*1.02+6*k,5,9,5,k,'#e3b052'); L.shape(ell(x,y+R*1.02+11*k,3.4*k,4.2*k),BRASS,line=1.5*k**.5,ink=INKL,bev=1.6*k,bk=.8)
def pendant(L,x,y,k,top,col='#b5523c',cord=True):
    """the shops' lamp: a bell of amber glass panes with a scalloped skirt of coloured glass, on a chain. x,y = middle of its mouth, k = 1 is 120 px wide"""
    light(L,x,y-12*k,k,1.05); q=lambda u,v:(x+u*k,y+v*k); W_=60; prof=[(18,-52),(33,-46),(47,-34),(56,-18),(60,-3)]
    side=smooth([q(u,v) for u,v in prof],False,8).tolist(); lft=[(2*x-a,b) for a,b in side]; n=6
    L.shape(ell(x,y-2*k,W_*k*.96,10*k),'#fff0b8',line=1.6,ink=INKL,bev=0); L.shape(ell(x,y+1*k,11*k,9*k),'#fffdf0',line=1.3,ink=(190,120,40),bev=0); L.glow(ell(x,y+3*k,26*k,14*k),7,.6,(255,244,196))
    hem=[]                                                                           # the lower edge: a row of scallops that follows the round mouth
    for i in range(n):
        a0,a1=[math.pi*(1-(i+j)/n) for j in(0,1)]
        for t in np.linspace(0,1,9)[:-1] if i<n-1 else np.linspace(0,1,9): a=a0+(a1-a0)*t; hem.append((x+W_*k*math.cos(a),y-3*k+11*k*math.sin(a)+5.5*k*math.sin(math.pi*t)))
    body=lft+hem+side[::-1]; cm=_lit(L,body,x,y-22*k,W_*k,34*k,k)
    band=[(x+W_*k*1.02*math.cos(a),y-15*k+11*k*math.sin(a)) for a in np.linspace(math.pi,0,40)]; L.shape(band+[(x+70*k,y+30*k),(x-70*k,y+30*k)],mix(col,'#ffb35c',.22),line=0,bev=0,ga=0,al=.93,clip=cm); L.shape(ell(x,y+2*k,26*k,14*k),'#ffb765',line=0,bev=0,ga=0,al=.75,soft=6*k,clip=cm)
    for i in range(1,n): a=math.pi*(1-i/n); pts=smooth([(x+18*k*math.cos(a)*1.0,y-54*k+4*k*math.sin(a)),(x+36*k*math.cos(a),y-42*k+7*k*math.sin(a)),(x+53*k*math.cos(a),y-22*k+10*k*math.sin(a)),(x+W_*k*math.cos(a),y-2*k+12*k*math.sin(a))],False,6); L.stroke(pts,2.8*k,LEAD,clip=cm); L.stroke([(a_-.6*k,b_) for a_,b_ in pts],.9*k,'#c98a3c',clip=cm)
    L.stroke(band,3.0*k,LEAD,clip=cm); L.stroke([(a,b-.5*k) for a,b in band],1.1*k,'#e0a748',clip=cm); L.shape(ell(x-37*k,y-29*k,4*k,9*k,.72),'#fff6d8',line=0,bev=0,ga=0,al=.7,soft=1,clip=cm); L.stroke(body,2.2*k**.5,INKL,True)
    cap(L,x,y-50*k,k,top,21)
def table(L,x,y,k):
    """a table lamp: turned brass and wood foot, half-round amber glass shade. x,y = its foot"""
    light(L,x,y-66*k,k,.95); L.shadow(ell(x+3*k,y,24*k,6*k),0,1,3,.45,(44,24,18)); tier(L,x,y,20,15,5,k); tier(L,x,y-5*k,13,8,4,k,'#e3b052')
    L.shape(smooth([(x-5*k,y-9*k),(x-9*k,y-22*k),(x-7*k,y-34*k),(x-4*k,y-40*k),(x+4*k,y-40*k),(x+7*k,y-34*k),(x+9*k,y-22*k),(x+5*k,y-9*k)],True,5),'#a8582e',line=1.8*k**.5,ink=INKL,bev=3*k,bk=.9,g=(1,0),ga=.35); tier(L,x,y-39*k,7,5,4,k); L.shape(rect(x-2.5*k,y-52*k,x+2.5*k,y-42*k),BRASS,line=1.4,ink=INKL,bev=1)
    R=31*k; Y=y-50*k; body=[(x-R*1.03,Y)]+[(x+R*math.cos(t),Y-6*k-R*.98*math.sin(t)) for t in np.linspace(math.pi,0,40)]+[(x+R*1.03,Y)]+[(x+R*1.03*math.cos(t),Y+5*k*math.sin(t)) for t in np.linspace(0,math.pi,24)]; cm=_lit(L,body,x,Y-14*k,R,R*.8,k)
    for t in(-.62,-.0,.62): pts=[(x+t*R*math.cos(a),Y-6*k-R*.98*math.sin(a)) for a in np.linspace(math.pi/2,0,12)]+[(x+t*R*1.03,Y+5*k)]; t and (L.stroke(pts,2.6*k,LEAD,clip=cm),L.stroke([(a-.5*k,b) for a,b in pts],.9*k,'#c98a3c',clip=cm))
    L.shape(ell(x-R*.62,Y-R*.52,3*k,7*k,.6),'#fff6d8',line=0,bev=0,ga=0,al=.7,soft=1,clip=cm); L.stroke(body,2*k**.5,INKL,True); tier(L,x,y-83*k*1.0-2*k,8,5,4,k); L.shape(ell(x,y-92*k,3*k,3.6*k),'#e3b052',line=1.4*k**.5,ink=INKL,bev=1.4*k)
def stool(L,s,x,z,h,r,wood,clip=None):
    """a low round three-legged stool, where the watering can stands. Everything is turned about one centre line, so top, legs and shadow agree"""
    p,k=s.p,s.k(z); W_=C(wood); T=.045; SH_=(44,24,18); X,Y=p(x,h,z); ry=lambda y,rr:max(3.,abs(p(x,y,z-rr)[1]-p(x,y,z+rr)[1])/2); FX,FY=p(x,0,z); R=r*k
    L.shadow(ell(FX+R*.22,FY+2,R*1.12,ry(0,r)*1.05),0,0,7,.34,SH_,clip=clip); u=T*k
    def leg(dx,dz,c,sd):
        a=p(x+dx*.62,h-T,z+dz*.62); b=p(x+dx*.92,0,z+dz*.92); w0,w1=.024*k,.018*k; L.shadow(ell(b[0]+3,b[1],w1*2.0,w1*.9),0,0,2.5,.55,SH_,clip=clip)
        L.shape([(a[0]-w0,a[1]),(a[0]+w0,a[1]),(b[0]+w1,b[1]),(b[0]-w1,b[1])],W_*c,line=1.8,ink=INKL,bev=2.6,bk=.7,g=(1,0),ga=.18,tex=grain(88,.6,sd))
    leg(0,r,.70,1); leg(-r*.95,-r*.35,1.0,2); leg(r*.95,-r*.35,.92,3)
    side=[(X+R*math.cos(t),Y+u+ry(h,r)*math.sin(t)) for t in np.linspace(0,math.pi,40)]+[(X+R*math.cos(t),Y+ry(h,r)*math.sin(t)) for t in np.linspace(math.pi,0,40)]; L.shape(side,W_*.98,line=2,ink=INKL,bev=2.5,bk=.6,g=(1,0),ga=.20,tex=grain(0,.6,4))
    top=ell(X,Y,R,ry(h,r),0,60); L.shape(top,W_*1.42,line=2,ink=INKL,bev=2,bk=.5,tex=grain(0,.7,6)); tm=L.clipmask(top); L.stroke(ell(X,Y,R*.90,ry(h,r)*.88),1.1,W_*.95,True,clip=tm)
    return X,Y
def bowl(L,x,y,k,col,kind='food'):
    """a glazed pet bowl standing at x,y (its foot): wide foot, a paw on the front, a real rim, and something in it"""
    c=C(col); w,h=46*k,31*k; ry=10*k; L.shadow(ell(x+4*k,y+1*k,w*1.10,9*k),0,1,4,.5,(44,24,18)); top=y-h
    body=[(x-w*.86,top)]+[(x+w*1.0*math.cos(t),y-6*k+7.5*k*math.sin(t)) for t in np.linspace(math.pi,0,30)]+[(x+w*.86,top)]; L.shape(body,c,line=2,ink=INKL,bev=5*k,bk=.7,g=(1,.1),ga=.24)
    cm=L.clipmask(body); L.stroke([(x-w*1.2+i,y-7*k+7*k*math.sin(math.acos(max(-1,min(1,(i-w*1.2)/(w*1.1)))))) for i in np.linspace(0,w*2.4,40)],3*k,mix(col,'#fff4dc',.75),clip=cm)
    L.shape(ell(x-w*.62,top+11*k,3.4*k,7*k,.25),mix(col,'#fff8ea',.75),line=0,bev=0,ga=0,al=.8,soft=.7,clip=cm)
    paw(L,x,y-12.5*k,8.2*k,'#fff4dc')
    L.shape(ell(x,top,w*.88,ry),mix(col,'#fff4dc',.42),line=2,ink=INKL,bev=2,bk=.5); L.shape(ell(x,top+.6*k,w*.74,ry*.74),c*.62,line=1.4,ink=INKL,bev=0,ga=.2,g=(0,1)); im=L.clipmask(ell(x,top+.6*k,w*.74,ry*.74))
    if kind=='water':
        L.shape(ell(x,top+3*k,w*.70,ry*.62),'#8cc4d2',line=1.1,ink=(60,100,120),bev=0,ga=.2,g=(0,-1),clip=im); L.stroke([(x+w*.44*math.cos(t),top+2.6*k+ry*.34*math.sin(t)) for t in np.linspace(3.5,5.6,14)],2*k,'#eefaff',clip=im); L.stroke([(x+w*.30*math.cos(t),top+4*k+ry*.22*math.sin(t)) for t in np.linspace(.3,1.6,8)],1.5*k,'#d6eff5',clip=im)
    else:
        r=np.random.default_rng(3)                                                    # a low heap of biscuits, back ones first
        for row,(yy,n,sp) in enumerate(((-1.5,6,.50),(-5.0,5,.40),(1.6,7,.56),(-3.2,4,.30))):
            for i in range(n): u=(i/(n-1)-.5)*2*sp; bx,by=x+u*w+r.uniform(-1,1)*k,top+yy*k+abs(u)*3*k; L.shape(ell(bx,by,5.4*k,3.9*k,r.uniform(-.5,.5)),('#b5743e','#c98a4c','#a46434')[(i+row)%3],line=1.2,ink=(84,44,22),bev=1.4*k,bk=.6)
if __name__=='__main__':
    L=Layer(700,300); L.shape(rect(0,0,700,300),'#e9d3a6',line=0,bev=0,ga=0); globe(L,90,150,1.,4); pendant(L,250,150,1.,4); pendant(L,410,150,1.,4,'#5f8f9c'); table(L,550,230,1.15); bowl(L,650,220,.8,'#c4574a'); cv2.imwrite('lamps.png',L.image()[...,:3] if 0 else cv2.cvtColor((L.a[...,:3]).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
