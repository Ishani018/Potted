"""The decorative plants of the whole game, one family: a big-leaved floor plant and trailing hanging baskets like those in the original pet shop,
a peace lily, a snake plant, ivy. Every leaf is one clear shape with a midrib and a light and a shaded half; few leaves, no mesh."""
from paint import *
INKG=(38,44,24); DG,MG,LG=C('#3f6f3c'),C('#5c924a'),C('#83b45c')
def lf(L,x,y,a,ln,wd,c,bend=0.,veins=4,kind='oval',line=1.7):
    """x,y = where the leaf joins its stalk; a = the way it points; bend curves it"""
    n=22; t=np.linspace(0,1,n+1); an=a+bend*t**1.3; d=np.stack([np.cos(an),np.sin(an)],1); q=np.array([(x,y)])+np.vstack([[0,0],np.cumsum((d[1:]+d[:-1])/2,0)*ln/n]); N=np.stack([-d[:,1],d[:,0]],1)
    w={'oval':np.sin(np.pi*t**.70)**1.05,'heart':np.where(t<.16,np.sqrt(np.clip(t/.16,0,1))*.92,1)*np.clip(1-((t-.16).clip(0)/.84)**1.9,0,1),'sword':np.minimum(1,.55+t*1.2)*np.clip(1-t**5,0,1),'lance':np.sin(np.pi*t**.7)**.95}[kind]*wd/2; w[-1]=0
    A,B=q+N*w[:,None],q-N*w[:,None]; out=np.vstack([A,B[::-1]]); up=A if N[n//2,1]<0 else B; c=C(c); L.shape(out,c*.86,line=0,bev=0,ga=.10); m=L.clipmask(out)
    L.shape(np.vstack([up,q[::-1]]),np.minimum(c*[1.12,1.10,1.0],255),line=0,bev=0,ga=.08,clip=m); 
    for j in range(1,veins+1):
        i=int(n*(j/(veins+1.2)*.86+.06)); k=min(n,i+3)
        for V,s in((N,1),(-N,1)): e=q[k]+V[k]*w[k]*.80; L.stroke(smooth([q[i],(q[i]+e)/2+d[i]*1.4,e],False,4),max(.9,wd*.022),c*.70,clip=m,al=.8)
    L.stroke(q[:-1],max(1.3,wd*.05),np.minimum(c*1.34+8,255),clip=m,taper=True); L.stroke(out,line,INKG,True)
def stalk(L,p,w,c=MG): p=smooth(p,False,10); L.stroke(p,w+2.4,INKG); L.stroke(p,w,C(c)*.92)
def weave(L,cx,cy,rx,h,taper=.80,col='#b57a44',rows=5,cols=9,ry=None):
    """a woven basket: big calm bricks of willow, a rolled rim"""
    ry=ry or rx*.24; c=C(col); bw=lambda t:rx*(1-(1-taper)*t); body=[(cx-rx,cy)]+[(cx-bw(1)*math.cos(t),cy+h+ry*taper*.8*math.sin(t)) for t in np.linspace(0,math.pi,20)]+[(cx+rx,cy)]; L.shape(body,c*.62,line=0,bev=0,ga=0); m=L.clipmask(body)
    for j in range(rows):
        t0,t1=j/rows,(j+1)/rows
        for i in range(-1,cols+1):
            a0=math.pi*(i+(.5 if j%2 else 0))/cols; a1=a0+math.pi/cols; a0,a1=max(a0,.02),min(a1,math.pi-.02)
            if a1-a0<.05: continue
            f=lambda a,t:(cx-math.cos(a)*bw(t),cy+h*t+math.sin(a)*ry*(1-.2*t)); g=.16*(a1-a0); lit=1.16-.34*((a0+a1)/2/math.pi); L.shape(rnd([f(a0+g*.5,t0+.02),f((a0+a1)/2,t0+.02),f(a1-g*.5,t0+.02),f(a1-g*.5,t1-.02),f((a0+a1)/2,t1-.02),f(a0+g*.5,t1-.02)],3),c*lit,line=.9,ink=c*.42,bev=2,bk=.5,ga=.08,clip=m)
    L.stroke(body,2,INK,False); L.shape(ell(cx,cy,rx*1.05,ry*1.12),c*1.05,line=2,bev=3,bk=.6,ga=.05); L.shape(ell(cx,cy,rx*.86,ry*.80),'#4a2f20',line=1.5,bev=0)
    for i in range(14): a=math.pi*(i+.5)/14; x,y=cx-math.cos(a)*rx*.96,cy+math.sin(a)*ry*.98; L.stroke([(x-3,y-3.4),(x+2,y+4)],1.1,c*.5)
def _arch(L,x,y,a,ln,wd,c,droop,line=1.25):
    """one long slim leaf that rises and bows over under its own weight"""
    n=30; t=np.linspace(0,1,n+1); an=a+droop*t**1.6; d=np.stack([np.cos(an),np.sin(an)],1); q=np.array([(x,y)])+np.vstack([[0,0],np.cumsum((d[1:]+d[:-1])/2,0)*ln/n]); N=np.stack([-d[:,1],d[:,0]],1)
    w=np.where(t<.30,.10+.05*t,np.sin(np.pi*((t-.30).clip(0)/.70)**.80)**.9)*wd/2; w=np.maximum(w,wd*.045*(1-t)); w[-1]=0; A,B=q+N*w[:,None],q-N*w[:,None]; out=np.vstack([A,B[::-1]]); up=A if N[int(n*.65),1]<0 else B; c=C(c)
    L.shape(out,c*.84,line=0,bev=0,ga=.10); m=L.clipmask(out); L.shape(np.vstack([up,q[::-1]]),np.minimum(c*[1.10,1.10,1.0],255),line=0,bev=0,ga=.06,clip=m)
    for j in range(5):
        i=int(n*(.40+.105*j)); k=min(n,i+4)
        for V in(N,-N): e=q[k]+V[k]*w[k]*.8; L.stroke(smooth([q[i],(q[i]+e)/2+d[i]*1.2,e],False,4),.8,c*.72,clip=m,al=.6)
    L.stroke(q[int(n*.2):-1],max(1.,wd*.05),np.minimum(c*1.3+6,255),clip=m,taper=True); L.stroke(out,line,INKG,True)
def floor_plant(L,x,y,s,seed=0,basket=True,sh=True,flowers=True):
    """a peace lily in a basket: slim leaves arching out on all sides, two or three white blooms. x,y = the middle of its foot, s = whole height"""
    h=s*.30; rx=s*.175; ty=y-h; r=np.random.default_rng(seed+3); sh and L.shadow(ell(x+s*.03,y+s*.01,rx*1.15,s*.045),0,0,s*.022,.5); weave(L,x,ty,rx,h*.93,rows=5,cols=8)
    lay=((9,1.05,.60,DG*.96),(8,.80,.56,MG*.92),(6,.62,.44,LG*.94))
    for k,(n,sp,ln,c) in enumerate(lay):
        if k==1 and flowers:
            for a,l in((-.20,.66),(.26,.60),(.02,.72)): e=(x+math.sin(a)*s*l*.95,ty-math.cos(a)*s*l*.93); stalk(L,[(x+a*rx,ty),((x+a*rx+e[0])/2+a*6,(ty+e[1])/2),e],s*.007,MG*1.05); lf(L,e[0],e[1]+s*.03,-math.pi/2+a*1.4,s*.15,s*.075,'#f8f3e4',.25*np.sign(a+.01),0,'oval',1.25); L.stroke([(e[0]+a*4,e[1]+s*.018),(e[0]+a*8,e[1]-s*.045)],s*.017,INKG); L.stroke([(e[0]+a*4,e[1]+s*.018),(e[0]+a*8,e[1]-s*.045)],s*.010,'#efcf6e')
        A=np.linspace(-sp,sp,n); 
        for a in sorted(A,key=lambda v:-abs(v)): a_=a+r.normal(0,.05); L_=s*ln*(1.05-.10*abs(a_))*r.uniform(.92,1.06); _arch(L,x+a_*rx*.62,ty+s*.008,-math.pi/2+a_*.72,L_,s*(.115,.108,.092)[k],c*r.uniform(.95,1.06),a_*1.05+.12*np.sign(a_+1e-6))
def vine_(L,x,y,h,k,seed,sway=1):
    r=np.random.default_rng(seed); t=np.linspace(0,1,8); p=smooth([(x+math.sin(v*4.4+seed)*k*7*sway*v,y+v*h) for v in t],False,10); stalk(L,p,1.1*k,MG*.8); n=max(3,int(h/(15*k)))
    for j in range(n): i=int((j+.5)/n*(len(p)-1)); s=(-1)**j; z=(1-.42*j/n)*k*r.uniform(.9,1.1); lf(L,*p[i],math.pi/2-s*r.uniform(.7,1.05),20*z,10.5*z,(MG,LG*.96,DG*1.12)[j%3],s*.5,2,'oval',1.05)
    lf(L,*p[-1],math.pi/2,14*k,7*k,LG,0,0,'oval',1.05)
def hang_plant(L,x,y,k=1.,seed=0,top=None,trails=((-.95,120),(-.55,62),(.30,48),(.92,98)),sh=True,rope_='#b98a54'):
    """a trailing plant in a hanging basket: fine vines with small slim leaves. x,y = the middle of its rim; top = where the cords are tied"""
    rx,h=46*k,42*k; top=top if top is not None else y-104*k; T=(x,top); r=np.random.default_rng(seed+11)
    if sh: L.shadow(ell(x+12*k,y+30*k,rx*1.2,h*1.05),0,0,11*k,.24)
    cord=lambda a:(L.stroke([T,(x+a*rx,y)],3.4*k,INK),L.stroke([T,(x+a*rx,y)],1.9*k,C(rope_)))
    cord(.12); A=lambda n,sp,l,w,c,dr:[_arch(L,x+a*rx*.55,y+1,-math.pi/2+a*.8+r.normal(0,.05),l*k*r.uniform(.9,1.08),w*k,c*r.uniform(.95,1.06),a*1.25,1.1) for a in sorted(np.linspace(-sp,sp,n),key=lambda v:-abs(v))]
    A(9,1.35,56,14,DG*.98,1); weave(L,x,y,rx,h,.52,rows=4,cols=8); cord(-.96); cord(.96); L.shape(ell(*T,4.4*k,4.4*k),'#7a6a5c',line=1.5,bev=2); A(8,1.30,48,13,MG*.94,1)
    for a,q in trails: vine_(L,x+a*rx,y+1,q*k,k,seed*7+int(a*10)+20)
    A(7,1.45,38,11.5,LG*.95,1)
def clay(L,x,y,w,h,col='#c4714a',band=None):
    c=C(col); ry=w*.13; L.shape([(x-w*.42,y-h*.72)]+[(x-w*.31*math.cos(t),y-ry*.4+ry*.8*math.sin(t)) for t in np.linspace(0,math.pi,16)]+[(x+w*.42,y-h*.72)],c*.94,line=2,bev=4,g=(1,.1),ga=.24,tex=cloth(.5,3)); band and L.stroke([(x-w*.36,y-h*.42),(x,y-h*.42+ry*.8),(x+w*.36,y-h*.42)],w*.05,band)
    L.shape([(x-w/2,y-h)]+[(x-w/2*math.cos(t),y-h*.76+ry*math.sin(t)) for t in np.linspace(0,math.pi,18)]+[(x+w/2,y-h)],c,line=2,bev=3.5,g=(1,.1),ga=.22); L.shape(ell(x,y-h,w/2,ry),c*1.08,line=1.8,bev=0); L.shape(ell(x,y-h+1,w*.41,ry*.74),'#4a2f20',line=1.4,bev=0); return y-h
def snake(L,x,y,s,col='#7e97a6',seed=0):
    """a snake plant: a few upright swords"""
    L.shadow(ell(x+4,y,s*.2,s*.04),0,0,s*.03,.45); ty=clay(L,x,y,s*.38,s*.34,col)
    for a,l,c,o in((-.26,.60,DG,-.09),(.24,.56,DG,.09),(-.10,.70,MG*.92,-.04),(.12,.66,MG,.05),(-.30,.40,LG*.9,-.10),(.30,.38,LG*.9,.11),(.02,.46,LG*.96,.01)): lf(L,x+o*s,ty+s*.02,a-math.pi/2,s*l,s*.062,c,a*.55,0,'sword',1.25)
    L.shape([(x-s*.19,ty)]+[(x-s*.19*math.cos(t),ty+s*.05*math.sin(t)) for t in np.linspace(0,math.pi,18)],C(col)*1.02,line=1.8,bev=1.5)
def ivy(L,path,k=1.,seed=0,gap=11.5,trails=()):
    """a climber along a path: one stem, ivy leaves left and right with air between them"""
    p=smooth(path,False,16); d=np.gradient(p,axis=0); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; stalk(L,p,1.5*k,'#7a6a42'); r=np.random.default_rng(seed); n=int(s[-1]/(gap*k))
    for x,y,h in trails: vine_(L,x,y,h,k*.95,int(x))
    for lay in(0,1):
        for j in range(n):
            if j%2!=lay: continue
            i=int(np.searchsorted(s,(j+.5)/n*s[-1])); i=min(i,len(p)-1); t=math.atan2(d[i,1],d[i,0]); sd=(-1)**(j//2); a=t+sd*1.15; a=math.atan2(math.sin(a)+.45,math.cos(a)); z=k*r.uniform(.88,1.12); lf(L,p[i,0],p[i,1],a,21*z,12.5*z,(MG*.94,LG*.96)[lay] if j%3 else (DG*1.08,MG)[lay],sd*.35,2,'oval',1.05)
if __name__=='__main__':
    L=Layer(1100,560); L.shape(rect(-5,-5,1105,565),'#f3e2ba',line=0,bev=0); L.shape(rect(-5,470,1105,565),'#b9744a',line=0,bev=0)
    floor_plant(L,170,520,330); hang_plant(L,430,170,1.35,2,top=0); hang_plant(L,620,140,1.,5,top=0,trails=((-.9,50),(.2,90),(.92,140))); snake(L,470,520,230); snake(L,330,530,110,'#d9a184'); ivy(L,[(760,40),(850,70),(940,45),(1050,60)],1.,3,trails=((820,64,80),(1000,56,60))); ivy(L,[(1060,120),(1040,240),(1066,360),(1046,480)],1.,4); floor_plant(L,760,510,170)
    cv2.imwrite('cut/decor.png',L.image()[...,:3])
