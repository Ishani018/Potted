"""Wallpapers. Each is printed on the wall in the room's own perspective: draw(L,M,u0,u1,v0,v1,clip,light,seed). M(u,v) = metres on the wall -> picture. Eight designs, each with its own colours."""
from paint import *
import math
IDS=['sprig','stripe','peony','damask','gingham','swallow','lemon','night']
class Pr:
    """a little printing kit: shapes given in metres on the wall, turned and scaled, no outlines, slightly uneven ink"""
    def __init__(s,L,M,clip,light): s.L,s.M,s.c,s.k=L,M,clip,light
    def sh(s,q,col,al=1.): s.L.shape([s.M(*a) for a in q],C(col)*s.k,line=0,bev=0,ga=0,clip=s.c,al=al)
    def ln(s,q,w,col,al=1.): s.L.stroke([s.M(*a) for a in q],w,C(col)*s.k,clip=s.c,al=al)
    def leaf(s,u,v,a,n,w,col,vein=None):
        ca,sa=math.cos(a),math.sin(a); T=lambda x,y:(u+x*ca-y*sa,v+x*sa+y*ca); t=np.linspace(0,1,9); up=[T(n*x,w*math.sin(math.pi*x**.8)) for x in t]; dn=[T(n*x,-w*math.sin(math.pi*x**.8)) for x in t[::-1]]; s.sh(up+dn[1:-1],col)
        if vein is not None: s.ln([T(n*.08,0),T(n*.85,0)],1.1,vein,.8)
    def disc(s,u,v,r,col,ry=None,m=14): s.sh([(u+r*math.cos(t),v+(ry or r)*math.sin(t)) for t in np.linspace(0,2*math.pi,m,endpoint=False)],col)
    def bloom(s,u,v,r,cols,eye,n=5,a0=.3):
        """layers of rounded petals from the outside in"""
        for j,c in enumerate(cols):
            R=r*(1-.27*j)
            for i in range(n): a=a0+j*.6+i*2*math.pi/n; s.sh([(u+R*.55*math.cos(a)+R*.52*math.cos(t),v+R*.55*math.sin(a)+R*.52*math.sin(t)) for t in np.linspace(0,2*math.pi,11,endpoint=False)],c if i%2 else mix(c,'#ffffff',.10))
        s.disc(u,v,r*.16,eye,m=9)
def ground(L,M,u0,u1,v0,v1,clip,light,col,seed): L.shape([M(u0,v1),M(u1,v1),M(u1,v0),M(u0,v0)],C(col)*light,line=0,bev=0,ga=.10,g=(-.4,1),tex=cloth(.30,seed),clip=clip)
def cells(u0,u1,v0,v1,dx,dy):
    """half-drop repeat, like a printed roll"""
    for i in range(int(math.floor(u0/dx))-1,int(u1/dx)+2):
        for j in range(int(math.floor(v0/dy))-1,int(v1/dy)+2): yield i,j,(i+.5)*dx,(j+.5+(i%2)*.5)*dy
def draw(name,L,M,u0,u1,v0,v1,clip,light=1.,seed=0):
    q=Pr(L,M,clip,light); g=lambda c:ground(L,M,u0,u1,v0,v1,clip,light,c,seed)
    if name=='sprig':                                                                 # cream fern fronds and small white flowers on terracotta
        g('#c9785a'); dx,dy=.34,.56; c,c2='#f3d9b4','#e8bd92'
        for i,j,u,v in cells(u0,u1,v0,v1,dx,dy):
            f=1 if (i+j)%2 else -1; B=lambda t:(u+f*(.07*math.sin(t*2.6)-.03),v-.23+.42*t); q.ln([B(t) for t in np.linspace(0,1,16)],2.0,c2)
            for n in range(9):
                t=.10+n*.10; x,y=B(t); l_=.105*(1-t*.78); [q.leaf(x,y,math.pi/2+sg*(1.02-.25*t),l_,.0145*(1.2-t*.5),c if sg>0 else c2) for sg in(-1,1)]
            q.leaf(*B(.98),math.pi/2-f*.25,.045,.009,c); q.bloom(u-f*.135,v+.10,.027,('#fdf1dc','#fff8ea'),'#e9a93f',5); q.bloom(u-f*.105,v+.03,.017,('#fdf1dc',),'#e9a93f',5)
            for a,b in((-.14,-.13),(.15,-.20)): q.disc(u+f*a,v+b,.0075,c2,m=8)
    elif name=='stripe':                                                                # broad cream and rose stripes, with a thread of tiny buds down the pale ones
        g('#fbeedd'); w=.17
        for i in range(int(u0/w/2)-2,int(u1/w/2)+2):
            a=i*2*w; q.sh([(a,v0),(a+w,v0),(a+w,v1),(a,v1)],'#eeb7a6'); [q.ln([(a+e,v0),(a+e,v1)],1.6,'#d98d7c') for e in(.016,w-.016)]
            for j in range(int(v0/.15)-1,int(v1/.15)+1): v=(j+(i%2)*.5)*.15; q.leaf(a+1.5*w,v-.010,2.5,.034,.009,'#8fa57c'); q.leaf(a+1.5*w,v-.010,.64,.034,.009,'#8fa57c'); q.disc(a+1.5*w,v+.008,.0135,'#d9705f',m=9)
    elif name=='peony':                                                               # large peonies on deep blue, leaves woven between them
        g('#3f6479'); dx,dy=.50,.62; lf,l2='#7fa08c','#5f8a83'
        cs=list(cells(u0,u1,v0,v1,dx,dy))
        for i,j,u,v in cs:
            sg=1 if (i+j)%2 else -1; q.ln([(u+sg*.085*math.sin(t*math.pi),v+dy*t) for t in np.linspace(-.5,.5,18)],2.2,l2)
            for a,n in((.5,.17),(1.35,.15),(2.5,.17),(3.7,.16),(4.6,.15),(5.7,.16)): q.leaf(u+.07*math.cos(a),v+.07*math.sin(a),a,n,.034,lf if n>.155 else l2,'#a9c2a6')
        for i,j,u,v in cs:
            co=(['#d9786e','#ec9c8c','#f8c9b4'],['#e9c9a6','#f6e2c2','#fdf3de'])[(i+j)%2]; q.bloom(u,v,.115,co,'#e2a94a',6,.3+i); sg=1 if (i+j)%2 else -1; b=(u+sg*.20,v+dy*.25); q.leaf(*b,2.0,.06,.016,lf); q.leaf(*b,.9,.06,.016,lf); q.bloom(*b,.036,(co[1],co[2]),'#e2a94a',5)
    elif name=='damask':                                                              # tone on tone: a leafy medallion in warm gold on cream
        g('#f3e0b4'); dx,dy=.36,.62; c,c2='#e0bd7c','#d2a75f'
        for i,j,u,v in cells(u0,u1,v0,v1,dx,dy):
            for sg in(-1,1):
                q.ln([(u+sg*.155*math.sin(t),v+.27*math.cos(t)) for t in np.linspace(.12,math.pi-.12,22)],2.4,c)
                for a,b,ang,n in((.05,-.10,.95,.12),(.05,-.02,.75,.11),(.04,.06,.95,.10)): q.leaf(u+sg*a*.3,v+b,ang if sg>0 else math.pi-ang,n,.022,c)
                q.leaf(u,v-.13,-.45 if sg>0 else math.pi+.45,.10,.020,c); q.disc(u+sg*.155,v,.013,c2,m=9)
            q.leaf(u,v+.02,math.pi/2,.19,.034,c); q.leaf(u,v+.05,math.pi/2,.12,.016,'#f3e0b4'); q.leaf(u,v-.02,-math.pi/2,.17,.026,c); q.bloom(u,v,.034,(c2,'#ecd097'),'#f8e9c4',5); q.disc(u,v+.27,.016,c2,m=9); q.disc(u,v+.305,.010,c,m=8)
    elif name=='gingham':                                                             # soft yellow kitchen check with a small daisy on every other crossing
        g('#fdf2d2'); w=.085
        for i in range(int(u0/w/2)-1,int(u1/w/2)+2): a=i*2*w; q.sh([(a,v0),(a+w,v0),(a+w,v1),(a,v1)],'#f0c766',.50)
        for j in range(int(v0/w/2)-1,int(v1/w/2)+2): b=j*2*w; q.sh([(u0,b),(u1,b),(u1,b+w),(u0,b+w)],'#f0c766',.50)
        for i in range(int(u0/w/4)-1,int(u1/w/4)+2):
            for j in range(int(v0/w/4)-1,int(v1/w/4)+2):
                for k in(0,1): u,v=(4*i+2*k+1.5)*w,(4*j+2*k+1.5)*w; [q.leaf(u,v,a,.030,.0085,'#ffffff') for a in np.linspace(0,2*math.pi,8)[:7]]; q.disc(u,v,.0095,'#e59a3c',m=9)
    elif name=='swallow':                                                             # swallows among blossom twigs, on powder blue
        g('#c3dbe0'); dx,dy=.52,.50; tw='#9a7a62'
        def bird(u,v,f,sc):
            T=lambda P_:[(u+f*x*sc,v+y*sc) for x,y in smooth(P_,True,4)]
            q.sh(T([(-.10,.0),(-.19,.055),(-.12,.028),(-.18,-.005),(-.09,-.022)]),'#34566e'); q.sh(T([(.0,.02),(-.05,.10),(-.13,.155),(-.075,.05),(-.03,-.005)]),'#41687f'); q.sh(T([(-.10,-.012),(-.02,-.036),(.06,-.018),(.105,.012),(.075,.040),(.0,.034),(-.08,.010)]),'#41687f'); q.sh(T([(-.06,-.016),(.0,-.034),(.055,-.018),(.06,.002),(.0,.002)]),'#fbf1df'); q.sh(T([(.055,-.012),(.09,.004),(.082,.018),(.058,.010)]),'#d9785f'); q.sh(T([(.03,.02),(.025,.10),(-.02,.165),(-.015,.08),(-.012,.02)]),'#34566e'); q.sh([(u+f*.102*sc,v+.018*sc),(u+f*.128*sc,v+.010*sc),(u+f*.102*sc,v+.004*sc)],'#4a3a30'); q.disc(u+f*.082*sc,v+.024*sc,.0055*sc,'#fffaf0',m=7)
        for i,j,u,v in cells(u0,u1,v0,v1,dx,dy):
            f=1 if (i+j)%2 else -1; bird(u-f*.03,v+.07,f,.92); t_=[(u-f*(.20-.40*t),v-.14+.05*math.sin(t*3.0)) for t in np.linspace(0,1,14)]; q.ln(t_,2.2,tw)
            for n,a,l_ in((3,1.9,.055),(6,-1.1,.05),(9,1.6,.055),(12,-.7,.05)): x,y=t_[n]; e=(x+f*l_*math.cos(a)*-1,y+l_*math.sin(a)); q.ln([(x,y),e],1.5,tw); q.bloom(*e,.021,('#f3b7ac','#fde3d8'),'#d9785f',5)
            for n,a in((1,2.4),(5,2.0),(8,-2.0),(11,1.0),(13,.2)): q.leaf(*t_[n],a if f>0 else math.pi-a,.042,.011,'#8fae92')
    elif name=='lemon':                                                               # lemons on the branch, on pale mint
        g('#dbe8cf'); dx,dy=.40,.46
        for i,j,u,v in cells(u0,u1,v0,v1,dx,dy):
            f=1 if (i+j)%2 else -1; st=[(u+f*(.10-.19*t),v+.17-.10*t+.04*math.sin(t*3)) for t in np.linspace(0,1,10)]; q.ln(st,2.2,'#9a7a4c')
            for n,a,l_ in((1,2.2,.12),(3,.7,.12),(6,2.0,.11),(9,2.9,.12),(5,-.2,.10)): q.leaf(*st[n],a if f>0 else math.pi-a,l_,.027,('#6d9a68','#86ad78')[n%2],'#b6cf9c')
            for (x,y),sc,rot in((st[4],1.,-.25),(st[9],.82,.35)):
                x,y=x,y-.075*sc; ca,sa=math.cos(rot*f),math.sin(rot*f); T=lambda P_:[(x+(a*ca-b*sa)*sc,y+(a*sa+b*ca)*sc) for a,b in smooth(P_,True,5)]; q.sh(T([(0,.072),(.040,.048),(.050,0),(.036,-.044),(.010,-.062),(0,-.076),(-.010,-.062),(-.036,-.044),(-.050,0),(-.040,.048)]),'#f3c53c'); q.sh(T([(-.012,.05),(.022,.034),(.030,-.004),(.014,-.036),(-.010,-.03),(-.024,.01)]),'#fbdc6e'); q.sh(T([(-.004,.036),(.010,.030),(.012,.016),(-.002,.022)]),'#fff3bf')
            q.bloom(u+f*.12,v-.03,.024,('#ffffff',),'#f3c53c',5)
    elif name=='night':                                                               # little gold moons and stars on plum
        g('#5c4a6e'); dx,dy=.30,.34
        star=lambda u,v,r,c,a0=math.pi/2:q.sh([(u+(r if t%2==0 else r*.45)*math.cos(a0+t*math.pi/5),v+(r if t%2==0 else r*.45)*math.sin(a0+t*math.pi/5)) for t in range(10)],c)
        for i,j,u,v in cells(u0,u1,v0,v1,dx,dy):
            if (i+2*j)%4==0:
                r=.050; o=[(u+r*math.cos(t),v+r*math.sin(t)) for t in np.linspace(.9,2*math.pi-.9,24)]; a,b=o[0],o[-1]; inn=[(u+r*.42+r*.80*math.cos(t),v+r*.80*math.sin(t)) for t in np.linspace(2*math.pi-1.42,1.42,20)]; q.sh(o+inn,'#f0cf7c')
            else: star(u,v,.034,'#f0cf7c' if (i+j)%2 else '#f7e6b4',math.pi/2+(i%3-1)*.2)
            for a,b in((.10,.09),(-.11,-.07),(.04,-.13)): q.disc(u+a,v+b,.0065,'#cbb3d6',m=7)
