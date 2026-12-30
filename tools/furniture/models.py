from lib import *
import lib
PLANT='/Users/ishani/Desktop/Projects/potted/assets/pplants/'; HPL='/Users/ishani/Desktop/Projects/potted/assets/hplants/'
FLOW={'green':'daisy_2','purple':'hydrangea_2','red':'rose_2','cream':'peony_2'}
def bloom(): return PLANT+FLOW[lib.THEME]+'.png'
def ivy(x,y,z,w=.3): 
    f=HPL+'philodendron_2.png'; im=bpy.data.images.load(f,check_existing=True); h=w*im.size[1]/im.size[0]; sheet(f,w,h,(x,y,z-h*.72))
def shell_legs(w,d,h,mat,r=.032,kind='turn',inx=.05,iny=.05):
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*(w/2-inx),sy*(d/2-iny),h,mat,r,kind)
# ── seating ──
def seat_frame(w,d,top,base=.12,wing=False,arm_h=.6,up=None):
    """rolled-arm sofa or armchair"""
    U=up or C(); wd=W('x'); aw=.17
    for sx in(-1,1):
        for y in(-d/2+.06,d/2-.08): leg(sx*(w/2-.08),y,base,W('z'),.036,'bun')
    box((w-.06,d-.06,.05),(0,0,base-.01),wd,.012)
    soft((w-.1,d-.08,.24),(0,.02,base+.15),U,9)
    # back: a padded camel shape inside a polished rail
    bw=w-.1; pts=[(-bw/2,0),(bw/2,0),(bw/2,top-base-.2)]+arc(bw/2,-bw/2,top-base-.17,.1)+[(-bw/2,top-base-.2)]
    ext([(x*1.02,z*1.035) for x,z in pts],.07,(0,d/2-.045,base+.03),wd,.028)
    ext([(x*.94,z*.985) for x,z in pts],.15,(0,d/2-.13,base+.03),U,.055)
    ext([(x*.90,z*.95+.035) for x,z in pts],.05,(0,d/2-.012,base+.03),U,.022)
    nb=max(1,round(w/.42)); [lathe([(.004,0),(.02,.006),(.006,.016)],((i-(nb-1)/2)*.36,d/2+.012,base+.03+(top-base)*hh),wd,12,(-math.pi/2,0,0)) for i in range(nb) for hh in(.36,.68)]
    # rolled arms with a carved front
    for sx in(-1,1):
        x=sx*(w/2-aw/2-.01)
        soft((aw*.9,d-.1,arm_h-base-.02),(x,-.01,(arm_h+base)/2-.03),U,8)
        lathe([(aw*.5,0),(aw*.62,.02),(aw*.62,d-.2),(aw*.5,d-.17)],(x+sx*.015,d/2-.13,arm_h-.05),U,22,(math.pi/2,0,0))
        lathe([(.03,0),(aw*.6,.0),(aw*.62,.014),(aw*.5,.026),(aw*.2,.03),(.01,.05)],(x+sx*.015,-d/2+.075,arm_h-.05),wd,22,(math.pi/2,0,0))
        ext([(-.03,0),(.03,0),(.036,.2),(.024,arm_h-base-.12),(-.024,arm_h-base-.12),(-.036,.2)],.03,(x,-d/2+.06,base+.0),wd,.01)
def seat_cushions(w,d,z,n,mat):
    iw=w-.36
    for i in range(n): soft((iw/n-.006,d-.2,.17),(-iw/2+iw/n*(i+.5),-.06,z),mat,6)
def pillow(x,y,z,s,mat,rx=-.28,rz=0,sx=1): soft((s*sx,.16,s),(x,y,z),mat,5,(rx,rz,0),.72)
def drape(x,z,r,y,wide,left,right,mat=None):
    # a soft throw lying over a round arm: up one side, over, and down the other, with loose folds and a fringe
    r+=.014; path=[(-r*1.02,-left)]+[(-r*1.05,-left*.5)]+[(math.cos(math.pi-k*math.pi/8)*r,math.sin(k*math.pi/8)*r) for k in range(9)]+[(r*1.05,-right*.5),(r*1.02,-right)]
    n=22; v=[];f=[]
    for i,(a,b) in enumerate(path):
        for j in range(n+1): t=j/n; e=max(0,-b)*.16; q=1+e*math.sin(t*17+i*.3); v.append((x+a*q,y-wide/2+wide*t+b*.12*(t-.5),z+b+.012*math.sin(t*9)*(b<0)))
    for i in range(len(path)-1):
        for j in range(n): f.append((i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j))
    me=bpy.data.meshes.new('dr'); me.from_pydata(v,[],f); o=lib._obj(me,(0,0,0),(0,0,0),mat or CR(),smooth=True); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.014; m.offset=1; u=o.modifiers.new('u','SUBSURF'); u.levels=u.render_levels=1
    for s0 in(0,len(path)-1): tube([v[s0*(n+1)+j] for j in range(n+1)],.011,mat or CR())
def sofa():
    w,d=1.95,.86; seat_frame(w,d,.98); seat_cushions(w,d,.42,3 if False else 2,CL())
    pillow(-.6,.135,.665,.36,FL(.4),-.32,.1); pillow(.58,.135,.665,.36,CR(),-.32,-.08)   # leaning on the back, never adrift on the seat
    drape(-w/2+.095,.56,.118,-.2,.36,.15,.05)
def armchair():
    w,d=.94,.84; seat_frame(w,d,1.08,up=FL(.42)); seat_cushions(w,d,.42,1,FL(.42)); pillow(0,.12,.65,.33,PL(.3),-.32,0,1.25)
def wingback():
    w,d=.86,.84; U=PL(.4); base=.17
    for sx in(-1,1):
        leg(sx*(w/2-.09),-d/2+.09,base,W('z'),.034); leg(sx*(w/2-.1),d/2-.1,base,W('z'),.03,'cone')
    box((w-.08,d-.1,.05),(0,0,base-.02),W('x'),.012); soft((w-.08,d-.08,.22),(0,0,base+.13),U,9)
    ext([(-.36,0),(.36,0),(.37,.7)]+arc(.37,-.37,.72,.13)+[(-.37,.7)],.15,(0,d/2-.13,base+.05),U,.055,rot=(-.1,0,0))
    for sx in(-1,1):
        x=sx*(w/2-.075); soft((.13,d-.16,.3),(x,-.02,base+.3),U,8)
        lathe([(.06,0),(.078,.02),(.078,d-.24),(.06,d-.22)],(x+sx*.01,d/2-.16,.62),U,20,(math.pi/2,0,0)); lathe([(.01,0),(.076,0),(.07,.02),(.01,.03)],(x+sx*.01,-d/2+.085,.62),W(),20,(math.pi/2,0,0))
        ext([(.32,.1),(-.05,.1),(-.08,.2),(-.02,.42),(.1,.56),(.32,.6)],.1,(sx*(w/2-.07),0,.52),U,.04,'yz')
    soft((w-.29,d-.18,.17),(0,-.07,.45),CL(),6); pillow(0,.125,.7,.34,FL(.4),-.3)
    drape(w/2-.085,.62,.088,-.16,.3,.05,.13)
def rocker():
    m=W('x')
    for sx in(-1,1):
        x=sx*.3; tube([(x,-.5,.1),(x,-.25,.03),(x,.1,.03),(x,.45,.1),(x,.62,.2)],.026,m)
        tube([(x,-.27,.04),(x,-.29,.4),(x,-.3,.62)],.024,m); tube([(x,.2,.04),(x,.23,.42),(x,.34,1.02)],.026,m)
        tube([(x,.26,.66),(x,0,.67),(x,-.3,.64),(x,-.38,.6)],.03,m); lathe([(.02,0),(.036,.016),(.02,.032)],(x,.352,1.02),m)
    ext(arc(-.33,.33,0,.1)+[(.33,-.12),(-.33,-.12)],.035,(0,.35,.98),m,.01,rot=(-.18,0,0))
    for i in range(5): x=-.2+i*.1; tube([(x,.235,.42),(x,.29,.7),(x,.335,.94)],.012,m)
    soft((.6,.54,.05),(0,-.03,.41),m,8); soft((.52,.48,.11),(0,-.04,.47),FL(.4),6); soft((.46,.1,.46),(0,.2,.72),FL(.4),6,(-.2,0,0),.4); pillow(0,.08,.62,.27,PL(.3),-.3,0,1.3)
def chair():     # spindle back
    m=W('z'); 
    for sx in(-1,1):
        tube([(sx*.17,-.16,.44),(sx*.21,-.21,0)],.019,m); tube([(sx*.16,.16,.44),(sx*.2,.22,0)],.018,m)
    for sx in(-1,1): tube([(sx*.189,-.187,.2),(sx*.183,.193,.2)],.012,m)
    tube([(-.186,0,.2),(.186,0,.2)],.012,m); lathe([(.19,0),(.215,.012),(.215,.03),(.19,.04)],(0,0,.43),m,24); soft((.38,.38,.07),(0,-.005,.49),C(),3.2)
    tube([(-.19,.15,.46),(-.2,.2,.75),(-.13,.24,.94),(0,.25,1.0),(.13,.24,.94),(.2,.2,.75),(.19,.15,.46)],.017,m)
    for i in range(5): x=-.11+i*.055; tube([(x,.17,.46),(x*1.12,.235,.96-abs(i-2)*.016)],.009,m)
def chair2():    # cross back
    m=W('z')
    for sx in(-1,1): box((.042,.042,.45),(sx*.19,-.17,0),m); tube([(sx*.18,.2,0),(sx*.18,.19,.45),(sx*.19,.25,.98)],.022,m)
    for y in(-.17,.19): box((.36,.026,.03),(0,y,.17),W('x'))
    box((.44,.42,.04),(0,0,.43),W('x'),.014); soft((.38,.36,.075),(0,-.005,.49),C(),5)
    ext(arc(-.21,.21,0,.045)+[(.21,-.1),(-.21,-.1)],.032,(0,.25,.97),W('x'),.008,rot=(-.1,0,0)); box((.36,.024,.045),(0,.2,.54),W('x'))
    tube([(-.17,.21,.58),(.17,.24,.87)],.015,m); tube([(.17,.21,.58),(-.17,.24,.87)],.015,m)
def ottoman():
    for a in range(4): leg(math.cos(a*1.571+.785)*.24,math.sin(a*1.571+.785)*.2,.13,W('z'),.034,'bun')
    lathe([(.3,0),(.36,.03),(.375,.12),(.36,.22),(.3,.285),(.12,.305),(.01,.3)],(0,0,.12),C(),30,sy=.86)
    for a in range(12): t=a*math.pi/6; tube([(math.cos(t)*.05,math.sin(t)*.043,.425),(math.cos(t)*.3,math.sin(t)*.258,.405),(math.cos(t)*.373,math.sin(t)*.32,.25),(math.cos(t)*.345,math.sin(t)*.297,.14)],.006,plain(TH[lib.THEME]['pd'],.9,.05))
    lathe([(.01,0),(.03,.008),(.01,.02)],(0,0,.42),BR())
def bench():
    box((1.25,.44,.05),(0,0,.0),W(),.012); box((1.2,.4,.34),(0,0,.05),P('x'),.01); [panel(.53,.24,(x,-.205,.1),P('x')) for x in(-.29,.29)]; [knob(x,-.225,.24) for x in(-.29,.29)]
    soft((1.22,.42,.13),(0,0,.45),FL(.4),8); pillow(-.4,0,.565,.34,PL(.3),-1.5,.12,1.1)   # no back to lean on, so it lies flat at one end
# ── tables ──
def round_top(r,h,m=None,sy=1,t=.04): return lathe([(r*.95,0),(r,.008),(r*1.005,t*.6),(r*.985,t)],(0,0,h-t),m or W(),40,sy=sy)
def pedestal(h,r,m=None):
    m=m or W('z'); lathe([(r*.9,0),(r*.9,h*.05),(r*.45,h*.12),(r*.7,h*.3),(r*.8,h*.4),(r*.35,h*.55),(r*.5,h*.6),(r*.35,h*.68),(r*.45,h*.9),(r*1.3,h)],(0,0,.13),m)
    for a in range(4):
        t=a*math.pi/2+math.pi/4; c,s=math.cos(t),math.sin(t); tube([(c*.03,s*.03,.22),(c*r*2.2,s*r*2.2,.2),(c*r*4,s*r*4,.07),(c*r*5,s*r*5,.025)],.024,m)
def coffeetable():
    m=W('z'); round_top(.56,.46,W(),.66,.045); lathe([(.49,0),(.49,.06)],(0,0,.36),W(),40,sy=.64)
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.34,sy*.2,.4,m,.036)
    tube([(-.33,-.19,.13),(0,0,.16),(.33,.19,.13)],.016,m); tube([(.33,-.19,.13),(0,0,.16),(-.33,.19,.13)],.016,m); lathe([(.03,0),(.045,.02),(.02,.05),(.005,.07)],(0,0,.15),m)
    lathe([(.19,0),(.2,.003)],(-.02,0,.461),CR(),24); vase(-.02,.03,.464,.17,'#f3e6cb',bloom(),.32); pile(-.33,-.03,.462,2,2,.18); cup(.32,-.08,.462)
def roundtable():
    round_top(.45,.75); lathe([(.4,0),(.4,.045)],(0,0,.665),W(),36); pedestal(.54,.06); vase(0,0,.75,.17,'#f3e6cb',bloom(),.3); cup(.24,-.12,.75)
def diningtable():
    pedestal(.5,.075); r=.56; n=72; v=[];f=[]                     # a checked cloth falling in soft folds
    rings=[(0,.785),(.3,.785),(.53,.783),(.56,.77)]+[(.565+.045*k,.77-.085*k) for k in range(1,4)]
    for j,(rr,z) in enumerate(rings):
        for i in range(n): a=2*math.pi*i/n; q=rr+max(0,j-3)*.011*math.sin(a*11); v.append((q*math.cos(a),q*math.sin(a),z+(.012*math.sin(a*11+1.5) if j==len(rings)-1 else 0)))
    for j in range(len(rings)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('c'); me.from_pydata(v,[],f); o=lib._obj(me,(0,0,0),(0,0,0),CK(.3),smooth=True); me.shade_smooth(); sl=o.modifiers.new('s','SOLIDIFY'); sl.thickness=.006
def console():
    box((1.3,.38,.04),(0,0,.76),W(),.012); box((1.2,.33,.14),(0,0,.62),W(),.008); [drawer(.53,.105,(x,-.17,.638),W(),1) for x in(-.29,.29)]
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.56,sy*.13,.63,W('z'),.034)
    box((1.16,.3,.025),(0,0,.16),W()); basket(.34,.26,.2,(-.33,0,.185)); basket(.34,.26,.2,(.05,0,.185)); pile(.4,0,.185,3,3,.22)
    vase(-.38,0,.8,.19,'#f3e6cb',bloom(),.34); pile(.0,0,.8,1,2,.2); candle(.32,.0,.8); candle(.42,-.04,.8,.1)
def desk():
    box((1.3,.62,.04),(0,0,.74),W(),.012); box((1.24,.56,.13),(0,0,.61),W(),.008); drawer(.42,.1,(0,-.285,.625),W(),1)
    for sx in(-1,1): box((.36,.56,.5),(sx*.44,0,.11),W('x'),.008); [drawer(.31,.2,(sx*.44,-.285,.15+k*.235),W(),1) for k in range(2)]; [leg(sx*.44+dx,dy,.12,W('z'),.028,'bun') for dx in(-.13,.13) for dy in(-.22,.22)]
    box((.42,.28,.006),(0,-.08,.78),plain(TH[lib.THEME]['c'],.8),.002); box((.2,.14,.008),(.02,-.09,.786),plain('#f8efdc'),.002,(0,0,.12));
    lathe([(.07,0),(.075,.012),(.02,.03),(.014,.22)],(.48,.12,.78),BR(),18); shade(.48,.12,.96,.12,.06,.14,lampshade(CREAM))
def sidetable():
    round_top(.29,.6,P('x')); lathe([(.25,0),(.25,.12)],(0,0,.44),P('x'),30); drawer(.2,.085,(0,-.25,.46),P('x'),1)
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.17,sy*.17,.46,P('z'),.028)
    lathe([(.2,0),(.2,.02)],(0,0,.16),P('x'),30); vase(-.04,.03,.6,.17,'#f3e6cb',bloom(),.28); cup(.14,-.1,.6)
def nightstand():
    casegoods(.46,.4,.6,[('d',.15),('door',.33)],1); table_lamp(0,.03,.62)
def table_lamp(x,y,z):
    lathe([(.06,0),(.065,.012),(.035,.03),(.055,.07),(.062,.11),(.03,.17),(.016,.19),(.014,.25)],(x,y,z),plain(TH[lib.THEME]['p'],.4,.4),20); shade(x,y,z+.21,.16,.085,.17,lampshade(CREAM)); lathe([(.162,0),(.166,.004),(.162,.012)],(x,y,z+.208),C(),28)
def lamp():
    lathe([(.15,0),(.155,.018),(.13,.03),(.05,.05),(.022,.08),(.03,.12),(.017,.16),(.015,.5),(.026,.54),(.026,.58),(.015,.62),(.014,1.05),(.028,1.09),(.012,1.13),(.01,1.4)],(0,0,0),BR(),22)
    shade(0,0,1.28,.255,.12,.3,lampshade(CREAM)); lathe([(.257,0),(.263,.006),(.257,.028)],(0,0,1.268),C(),30); lathe([(.121,0),(.125,.012),(.12,.02)],(0,0,1.565),C(),24); lathe([(.008,0),(.018,.02),(.004,.045)],(0,0,1.58),BR(),12)
    for i in range(26): a=i*math.pi/13; tube([(math.cos(a)*.258,math.sin(a)*.258,1.27),(math.cos(a)*.258,math.sin(a)*.258,1.238)],.005,CR())
    tube([(.07,-.03,1.32),(.07,-.03,1.2)],.003,BR()); lathe([(.002,0),(.012,.01),(.002,.03)],(.07,-.03,1.175),BR(),10)
# ── cupboards ──
def casegoods(w,d,h,rows,cols=1,mat='P',top=None,feet=.1,pulls=False):
    """a cabinet standing on bun feet. rows from the top: ('d',height) drawers or ('door',height)"""
    M=P if mat=='P' else W; [leg(sx*(w/2-.06),sy*(d/2-.06),feet,W('z') if mat!='P' else M('z'),.036,'bun') for sx in(-1,1) for sy in(-1,1)]
    box((w+.02,d+.02,.045),(0,0,feet-.01),M('x'),.012); box((w,d,h-feet-.04),(0,0,feet+.02),M('x' if w>h else 'z'),.008); box((w+.05,d+.05,.035),(0,-.005,h-.018),top or M('x'),.012)
    z=h-.045
    for k,rh in rows:
        z-=rh; cw=(w-.05)/cols
        for c in range(cols):
            x=-w/2+.025+cw*(c+.5)
            if k=='d': drawer(cw-.045,rh-.045,(x,-d/2-.012,z+.02),M('x'),1 if cw<.5 else 2,pulls)
            else: panel(cw-.02,rh-.025,(x,-d/2-.004,z+.012),M('z')); knob(x+(cw*.5-.05)*(1 if (c%2==0) else -1)*(1 if cols>1 else 1),-d/2-.02,z+rh*.55)
def dresser():
    casegoods(.95,.46,1.05,[('d',.2),('d',.26),('d',.26)],1,pulls=True); ext([(-.4,0),(.4,0)]+arc(.4,-.4,.03,.06,kind='bell'),.03,(0,.2,1.05),P('x'),.008)
def bigdresser():
    casegoods(1.4,.48,.88,[('d',.2),('d',.26),('d',.26)],2,'W',pulls=True)
def tvstand():
    casegoods(1.5,.42,.58,[('door',.4)],3); box((.44,.03,.35),(0,-.205,.135),plain('#4a2c1a',.9),.004); box((.44,.05,.018),(0,-.2,.31),P('x'),.004); basket(.36,.3,.13,(0,-.18,.14)); books(-.19,.08,-.17,.33,.14,4); 
def shelves(w,d,z0,z1,n,mat,back='#5a3520'):
    t=.035; box((w,.02,z1-z0),(0,d/2-.02,z0),plain(back,.95),.002); [box((t,d,z1-z0),(sx*(w/2-t/2),0,z0),mat('z'),.006) for sx in(-1,1)]
    zs=[z0+(z1-z0-.03)*k/n for k in range(n+1)]; [box((w-.02,d-.015,.028),(0,.0,z),mat('x'),.004) for z in zs]; return zs
def bookshelf():
    w,d=.95,.32; [leg(sx*.4,sy*.1,.08,W('z'),.034,'bun') for sx in(-1,1) for sy in(-1,1)]; box((w+.04,d+.04,.06),(0,0,.07),W(),.014)
    box((w,d,.24),(0,0,.13),W(),.006); [drawer(.43,.19,(x,-.165,.155),W(),1) for x in(-.23,.23)]; zs=shelves(w,d,.37,1.86,4,W); box((w+.05,d+.05,.05),(0,0,1.85),W(),.016); ext([(-.42,0),(.42,0)]+arc(.42,-.42,.02,.08,kind='bell'),.03,(0,-.12,1.9),W(),.008)
    y=-.03; g=zs
    books(-.43,.06,y,g[0]+.03,.27,1); basket(.3,.24,.2,(.25,-.02,g[0]+.03)); books(-.05,.43,y,g[1]+.03,.27,5); vase(-.28,-.02,g[1]+.03,.13,'#f3e6cb')
    books(-.43,-.05,y,g[2]+.03,.26,8); pile(.1,-.02,g[2]+.03,3,3,.2); frame(.33,-.02,g[2]+.03,.13,.17); books(-.02,.43,y,g[3]+.03,.25,11); vase(-.27,-.02,g[3]+.03,.14,TH[lib.THEME]['p'])
def mug(x,y,z,c): lathe([(.040,0),(.050,.008),(.052,.085),(.045,.085)],(x,y,z),plain(c,.4,.4),18); lathe([(.045,0),(.045,.003)],(x,y,z+.078),plain('#6b4630',.8),18); tube([(x+.048,y,z+.07),(x+.082,y,z+.066),(x+.082,y,z+.026),(x+.048,y,z+.02)],.008,plain(c,.4,.4))
def dishes(w,d,z):
    for i,x in enumerate((-.3,-.08,.14,.32)):
        x*=w; 
        if i%2==0:
            for rr,yy,cc in((.105,.062,'#fdf6e8'),(.086,.049,TH[lib.THEME]['c'] if lib.THEME!='cream' else '#8fb0b8'),(.070,.043,'#fdf6e8')): lathe([(rr,0),(rr,.006)],(x,yy,z+.108),plain(cc,.6,.18,0,.28),28,(1.40,0,0))
        else: mug(x,-.03,z,('#7fa6b8','#f0c766')[(i//2)%2])
def glassdoor(w,h,x,y,z,M):
    f=.045
    for sx in(-1,1): box((f,.022,h),(x+sx*(w/2-f/2),y,z),M('z'),.005)
    for zz in(z,z+h-f,z+h*.5-f*.3): box((w,.022,f if zz!=z+h*.5-f*.3 else f*.5),(x,y,zz),M('x'),.005)
    box((f*.45,.02,h),(x,y,z),M('z'),.004)
def cabinet():
    w,d=.95,.4; [leg(sx*.4,sy*.13,.08,W('z'),.036,'bun') for sx in(-1,1) for sy in(-1,1)]; box((w+.04,d+.04,.05),(0,0,.07),P('x'),.014); box((w,d,.6),(0,0,.11),P('x'),.006); [panel(.44,.52,(x,-d/2-.004,.15),P('z')) for x in(-.23,.23)]; [knob(x,-d/2-.02,.42) for x in(-.05,.05)]
    box((w+.05,d+.04,.035),(0,0,.71),P('x'),.012); zs=shelves(w,d,.74,1.78,3,P,TH[lib.THEME]['pd']); [dishes(w,d,z+.03) for z in zs[:3]]; [glassdoor(.45,.98,x,-d/2-.005,.77,P) for x in(-.23,.23)]; [knob(x,-d/2-.02,1.22) for x in(-.03,.03)]
    ext([(-.5,0),(.5,0)]+arc(.5,-.5,.05,.13),d+.05,(0,0,1.77),P('x'),.014)
def hutch():
    w,d=1.1,.44; casegoods(w,d,.86,[('d',.17),('door',.5)],2); zs=shelves(w-.06,.28,.86,1.8,2,P,TH[lib.THEME]['pd'])
    for o in bpy.data.objects: pass
    dishes(w,.3,zs[0]+.03); dishes(w,.3,zs[1]+.03); ext([(-.55,0),(.55,0)]+arc(.55,-.55,.05,.09,kind='bell'),.34,(0,0,1.79),P('x'),.014); [tube([(x,-.12,1.31),(x,-.15,1.26)],.006,BR()) for x in(-.3,-.1,.1,.3)]
def wardrobe():
    w,d=1.15,.55; [leg(sx*.5,sy*.2,.1,P('z'),.045,'bun') for sx in(-1,1) for sy in(-1,1)]; box((w+.05,d+.05,.07),(0,0,.09),P('x'),.016); box((w,d,1.68),(0,0,.14),P('z'),.008)
    drawer(w-.08,.2,(0,-d/2-.004,.2),P('x'),2); [panel(.52,1.32,(x,-d/2-.004,.43),P('z'),.12,FL(.46) if lib.THEME in('red','cream') else None,.024,.065) for x in(-.272,.272)]; [pull(x,-d/2-.02,1.05,.05) for x in(-.05,.05)]
    box((w+.08,d+.07,.05),(0,0,1.81),P('x'),.018); ext([(-.6,0),(.6,0)]+arc(.6,-.6,.03,.16),.1,(0,-d/2+.03,1.85),P('x'),.016); lathe([(.01,0),(.06,.004),(.05,.014),(.02,.02)],(0,-d/2-.02,1.94),P('x'),18,(math.pi/2,0,0))
def oval_mirror(x,y,z,rx,rz,M):
    pts=[(math.cos(i*math.pi/16)*rx,math.sin(i*math.pi/16)*rz) for i in range(32)]; ext(pts,.035,(x,y,z),M,.012); ext([(a*.84,b*.88) for a,b in pts],.01,(x,y-.02,z),mirror_mat(rx,rz),.002)
def mirror_mat(rx,rz): 
    k='mir'
    if k in lib._m: return lib._m[k]
    m,nt,b=lib._new('mirror'); N=nt.nodes; t=N.new('ShaderNodeTexCoord'); im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(TEX+'mirror.png'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(math.pi/2,0,0)
    s=N.new('ShaderNodeSeparateXYZ'); c=N.new('ShaderNodeCombineXYZ'); nt.links.new(t.outputs['Generated'],s.inputs[0]); nt.links.new(s.outputs[0],c.inputs[0]); nt.links.new(s.outputs[2],c.inputs[1]); nt.links.new(c.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],b.inputs['Base Color']); nt.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.35; b.inputs['Roughness'].default_value=.4
    lib._m[k]=m; return m
def vanity():
    box((1.05,.44,.035),(0,0,.73),P('x'),.012); box((1.0,.4,.15),(0,0,.585),P('x'),.008); [drawer(.3,.11,(x,-.205,.605),P('x'),1) for x in(-.33,0,.33)]; [leg(sx*.45,sy*.16,.6,P('z'),.032) for sx in(-1,1) for sy in(-1,1)]
    [box((.04,.05,.42),(sx*.29,.12,.765),P('z'),.01) for sx in(-1,1)]; [lathe([(.01,0),(.028,.02),(.008,.05)],(sx*.29,.12,1.18),P('z'),12) for sx in(-1,1)]; oval_mirror(0,.11,1.12,.25,.32,P('x')); lathe([(.03,0),(.035,.05),(.012,.07),(.02,.095)],(.3,-.03,.765),plain('#e8b7a8',.3,.5),14); lathe([(.045,0),(.05,.04),(.045,.05)],(.4,.02,.765),BR(),16)
    [leg(sx*.17,-.42+sy*.1,.36,P('z'),.025) for sx in(-1,1) for sy in(-1,1)]; box((.42,.3,.04),(0,-.42,.34),P('x'),.01); soft((.42,.31,.12),(0,-.42,.42),FL(.4),6)
def mirror():
    w,h=.56,1.7; o=[(-w/2,0),(w/2,0)]+arc(w/2,-w/2,h-.28,.28,18); ext(o,.05,(0,.05,.04),W('z'),.016,rot=(-.06,0,0)); s=.82; ext([(-w/2*s,.09),(w/2*s,.09)]+arc(w/2*s,-w/2*s,h-.32,.24,18),.012,(0,.02,.04),mirror_mat(1,1),.002,rot=(-.06,0,0))
    for sx in(-1,1): box((.06,.42,.05),(sx*(w/2-.02),0,0),W('y'),.014)
    ivy(-.2,-.06,1.78,.34)
def bed():
    w,l=1.5,1.95; Wd=W('x')
    for sx in(-1,1):
        lathe([(.04,0),(.05,.06),(.035,.12),(.045,.3),(.045,1.0),(.055,1.04),(.03,1.08),(.052,1.14),(.03,1.19),(.005,1.22)],(sx*(w/2),l/2,0),W('z')); lathe([(.04,0),(.05,.06),(.035,.12),(.045,.28),(.045,.5),(.055,.53),(.03,.56),(.05,.61),(.01,.66)],(sx*(w/2),-l/2,0),W('z')); box((.045,l-.06,.17),(sx*(w/2-.01),0,.2),W('y'),.01)
    ext([(-w/2,0),(w/2,0),(w/2,.52)]+arc(w/2,-w/2,.54,.24,18,'bell')+[(-w/2,.52)],.05,(0,l/2,.38),Wd,.016); ext([(-w/2+.12,.1),(w/2-.12,.1)]+arc(w/2-.12,-w/2+.12,.44,.2,18,'bell'),.02,(0,l/2-.03,.38),W('z'),.01)
    ext([(-w/2,0),(w/2,0),(w/2,.24)]+arc(w/2,-w/2,.25,.09,18,'bell')+[(-w/2,.24)],.045,(0,-l/2,.2),Wd,.014)
    soft((w-.08,l-.06,.3),(0,0,.4),CR(),9); soft((w+.0,l*.74,.3),(0,-l*.115,.455),FL(.5),8); soft((w+.03,.3,.31),(0,l*.17,.462),C(),7); soft((w+.02,.46,.3),(0,-l*.33,.468),PL(.44),8)
    [soft((.6,.36,.2),(sx*.35,l/2-.24,.64),CR(),4,(-.5,0,0)) for sx in(-1,1)]; [pillow(sx*.33,l/2-.42,.7,.36,FL(.38),-.45,0,1.2) for sx in(-1,1)]; pillow(0,l/2-.56,.68,.27,C(),-.5,0,1.5)
def bed2():
    w,l=1.5,1.95; M=P
    [leg(sx*(w/2-.06),sy*(l/2-.05),.16,M('z'),.045,'bun') for sx in(-1,1) for sy in(-1,1)]; box((w,l-.02,.16),(0,0,.14),M('x'),.02)
    ext([(-w/2,0),(w/2,0),(w/2,.62)]+arc(w/2,-w/2,.64,.2,18)+[(-w/2,.62)],.06,(0,l/2,.16),M('x'),.02); ext([(-w/2+.09,.1),(w/2-.09,.1),(w/2-.09,.56)]+arc(w/2-.09,-w/2+.09,.58,.17,18),.08,(0,l/2-.03,.16),C(),.03)
    [lathe([(.004,0),(.016,.006),(.004,.012)],(x,l/2-.075,z),BR(),10,(math.pi/2,0,0)) for x,z in((-.4,.7),(-.13,.76),(.13,.76),(.4,.7),(-.27,.56),(0,.6),(.27,.56))]
    soft((w-.06,l-.08,.32),(0,0,.44),CR(),9); soft((w+.02,l*.72,.32),(0,-l*.13,.49),CL(),8); soft((w+.04,.24,.33),(0,l*.17,.495),FL(.4),7); soft((w+.05,.44,.32),(0,-l*.31,.505),PL(.4),8); [soft((w+.055,.035,.325),(0,-l*.31+s*.215,.506),CR(),8) for s in(-1,1)]; [soft((.6,.36,.2),(sx*.35,l/2-.26,.68),CR(),4,(-.5,0,0)) for sx in(-1,1)]; [pillow(sx*.33,l/2-.44,.74,.36,CK(.26),-.45,0,1.2) for sx in(-1,1)]; pillow(0,l/2-.58,.71,.28,FL(.34),-.5,0,1.4)
# ── hall, kitchen, hearth ──
def coatrack():
    m=W('z'); lathe([(.03,0),(.035,.3),(.025,.34),(.036,.4),(.026,.46),(.024,1.4),(.036,1.44),(.022,1.5),(.03,1.66),(.045,1.7),(.02,1.76),(.004,1.8)],(0,0,.1),m)
    for a in range(4): t=a*math.pi/2+.5; c,s=math.cos(t),math.sin(t); tube([(0,0,.3),(c*.12,s*.12,.24),(c*.24,s*.24,.06),(c*.3,s*.3,.02)],.022,m); tube([(0,0,1.54),(c*.1,s*.1,1.54),(c*.19,s*.19,1.62),(c*.2,s*.2,1.73)],.014,m); lathe([(.004,0),(.022,.014),(.004,.03)],(c*.2,s*.2,1.72),m,12)
    K=C(); cx,cz=.15,1.60; soft((.27,.10,.12),(cx,.03,cz-.055),K,4); ext([(-.12,0),(.12,0),(.135,-.30),(.17,-.72),(-.17,-.72),(-.135,-.30)],.085,(cx,.03,cz-.04),K,.03)
    [ext([(0,0),(s*.075,-.01),(s*.115,-.44),(s*.04,-.46)],.075,(cx+s*.095,.015,cz-.05),K,.024) for s in(-1,1)]; [ext([(0,.0),(s*.085,-.01),(s*.05,-.13)],.03,(cx,-.028,cz+.0),plain(TH[lib.THEME]['pd'],.9,.05),.008) for s in(-1,1)]; [knob(cx,-.012,cz-z_,.016) for z_ in(.22,.36,.50)]
    lathe([(.17,0),(.175,.012),(.09,.02),(.085,.08),(.05,.1),(.01,.1)],(-.17,-.09,1.62),plain('#d9b877',.9),24,(.35,-.25,0))
def potrack():
    tube([(-.55,0,.5),(.55,0,.5)],.016,BR()); [box((.05,.03,.1),(x,.02,.46),W('z')) for x in(-.5,.5)]
    for i,(x,r) in enumerate(((-.36,.1),(-.14,.085),(.05,.07))):
        tube([(x,-.02,.5),(x,-.03,.47),(x,-.03,.45)],.006,plain(IRON)); box((.022,.012,.17),(x,-.03,.28),plain('#8a4a2a',.4,.5),.004); lathe([(r*.9,0),(r,.012),(r,.05),(r*.9,.05)],(x,-.01,.28-r*.9),plain('#c9743f',.35,.6),24,(math.pi/2,0,0))
    box((.16,.02,.3),(.24,-.03,.21),CK(.16),.006); ivy(.44,-.04,.5,.24)
def sink():
    casegoods(1.35,.56,.9,[('door',.68)],3,top=plain('#e4cfa4',.6)); box((.56,.16,.24),(-.3,-.26,.66),plain('#fbf4e6',.35,.45),.03); box((.48,.34,.02),(-.3,-.05,.896),plain('#c9bda6',.5),.01); tube([(-.3,.17,.9),(-.3,.17,1.14),(-.3,.1,1.2),(-.3,.02,1.14),(-.3,.02,1.1)],.014,BR()); [lathe([(.012,0),(.02,.02),(.028,.04),(.01,.05)],(-.3+s*.09,.18,.9),BR(),12) for s in(-1,1)]
    lathe([(.03,0),(.034,.09),(.012,.11),(.02,.14)],(-.02,.1,.9),plain('#9fb98a',.3,.5),14); vase(.45,.08,.9,.14,'#f3e6cb',bloom(),.28); [lathe([(.05,0),(.1,.01),(.104,.02)],(.2,-.02,.9+i*.014),plain('#f8efdc',.4,.4),24) for i in range(4)]
def stove():
    w,d=.92,.6; [leg(sx*.38,sy*.22,.1,BR(),.03,'bun') for sx in(-1,1) for sy in(-1,1)]; box((w,d,.74),(0,0,.1),plain(TH[lib.THEME]['p'],.45,.4),.02); box((w+.04,d+.04,.035),(0,0,.84),plain('#5a524c',.5,.4),.01); box((w,.06,.13),(0,d/2-.03,.87),plain(TH[lib.THEME]['p'],.45,.4),.014)
    box((.52,.02,.36),(-.14,-d/2-.006,.26),plain(TH[lib.THEME]['pd'],.45,.4),.02); box((.36,.012,.2),(-.14,-d/2-.02,.33),plain('#3a2a22',.3,.6),.01); tube([(-.36,-d/2-.05,.585),(.08,-d/2-.05,.585)],.011,BR()); panel(.24,.44,(.29,-d/2-.006,.2),plain(TH[lib.THEME]['pd'],.45,.4)); [knob(-.34+i*.135,-d/2-.0,.72,.022) for i in range(6)]; box((.15,.014,.22),(-.02,-d/2-.064,.38),CK(.16),.004)
    for x in(-.24,.22):
        for y in(-.12,.14): lathe([(.1,0),(.105,.008),(.08,.014)],(x,y,.875),plain('#332d2a',.6),20)
    lathe([(.09,0),(.12,.03),(.125,.09),(.1,.14),(.05,.16),(.01,.165)],(.22,.1,.89),plain(TH[lib.THEME]['c'],.3,.6),24); knob(.22,.1,1.05,.016); tube([(.11,.1,.96),(.06,.1,.99),(.03,.1,1.05)],.016,plain(TH[lib.THEME]['c'],.3,.6)); tube([(.11,.1,1.02),(.14,.1,1.16),(.3,.1,1.16),(.33,.1,1.02)],.01,W())
def fridge():
    c=plain(TH[lib.THEME]['p'] if lib.THEME!='cream' else '#f6ead2',.4,.4); [leg(sx*.26,sy*.22,.08,BR(),.03,'bun') for sx in(-1,1) for sy in(-1,1)]; soft((.72,.66,1.62),(0,0,.88),c,14,n=20); soft((.7,.1,1.06),(0,-.31,.63),c,14,n=18); soft((.7,.1,.46),(0,-.31,1.42),c,12,n=18); tube([(-.27,-.36,.98),(-.27,-.4,.95),(-.27,-.4,.8),(-.27,-.36,.77)],.014,BR()); tube([(-.27,-.36,1.4),(-.27,-.4,1.38),(-.27,-.4,1.28),(-.27,-.36,1.26)],.014,BR()); box((.16,.012,.03),(.16,-.365,1.5),BR(),.004)
    box((.1,.006,.13),(.1,-.366,.86),plain('#f8efdc'),.002,(0,.08,0)); basket(.4,.32,.18,(.05,.05,1.69))
def fireplace():
    st=lambda i:plain(('#c9b79c','#bba88c','#d4c4aa','#b09c82')[i%4],.95,.05); D=.36
    box((1.6,.55,.06),(0,-.08,0),st(1),.012); r=random.Random(2)
    for sx in(-1,1):
        for k in range(6): h=.135; box((.34 if k%2 else .3,D,h-.008),(sx*(.55 if k%2 else .565),0,.06+k*h),st(k+(sx>0)),.018)
    for k in range(5): box((.2,D+.03,.18),(-.4+k*.2,0,.72),st(k+1),.02)
    box((.86,.02,.72),(0,.12,.06),plain('#3a2620',.95),.002); box((.8,.3,.02),(0,0,.06),plain('#4a342a',.95),.002)
    box((1.34,D+.02,.12),(0,0,.89),W(),.01); box((1.56,D+.12,.06),(0,-.02,1.0),W(),.018); [ext([(-.17,0),(.1,0),(.1,-.2),(-.02,-.17)],.09,(x,-.06,1.0),W('z'),.012,'yz') for x in(-.56,.56)]
    for x,a in((-.1,.1),(.1,-.14),(0,.02)): lathe([(.045,0),(.05,.4),(.04,.42)],(x-.18,-.04+abs(x)*.4,.14+(.07 if x==0 else 0)),plain('#7a4a2c',.95),12,(0,math.pi/2,a))
    sheet(TEX+'fire.png',.5,.46,(0,-.08,.14),emit=1.6)['face']=2;   # 2: stays in the grate, does not turn to the viewer
    [tube([(x,-.17,.07),(x,-.17,.26)],.012,plain(IRON)) for x in(-.3,-.15,0,.15,.3)]; tube([(-.34,-.17,.22),(.34,-.17,.22)],.012,plain(IRON))
    vase(-.52,0,1.06,.2,TH[lib.THEME]['c'],bloom(),.36); frame(-.1,.03,1.06,.2,.24); candle(.34,0,1.06,.16); candle(.47,-.02,1.06,.12); ivy(.62,-.1,1.16,.3)
def window():
    w,h=1.0,1.1; box((w,.03,h),(0,.03,.15),plain('#bfe0ea',.6,.1,0,.5),.002); sheet(PLANT+'hydrangea_3.png',.6,.55,(.12,.0,.16),emit=.2)
    for x in(-w/2,0,w/2): box((.055,.06,h+.05),(x,0,.13),W('z'),.01)
    for z in(.12,.15+h*.55,.15+h): box((w+.05,.06,.055),(0,0,z),W('x'),.01)
    box((w+.2,.16,.045),(0,-.04,.09),W('x'),.014); tube([(-w/2-.22,-.08,1.38),(w/2+.22,-.08,1.38)],.017,BR()); [lathe([(.01,0),(.035,.03),(.01,.06)],(s*(w/2+.2)-.03,-.08,1.38),BR(),14,(0,math.pi/2,0)) for s in(-1,1)]
    for s in(-1,1):   # gathered curtains, tied back
        n=26; v=[];f=[]; lev=[(1.37,.36,0),(1.0,.33,.02),(.66,.2,.09),(.55,.13,.12),(.44,.2,.1),(.1,.26,.08)]
        for z,cw,off in lev:
            for i in range(n): t=i/(n-1); v.append((s*(w/2+.2-off*.3-t*cw),-.1+.022*math.sin(t*math.pi*9),z))
        for j in range(len(lev)-1):
            for i in range(n-1): f.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
        me=bpy.data.meshes.new('cu'); me.from_pydata(v,[],f); o=lib._obj(me,(0,0,0),(0,0,0),FL(.4),smooth=True); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.008; box((.16,.06,.05),(s*(w/2+.1),-.1,.53),C(),.014)
    soft((w+.42,.1,.2),(0,-.1,1.34),C(),7); vase(-.28,-.04,.135,.14,'#f3e6cb',bloom(),.28)
def rugm(kind):
    def f():
        sz={'rect':(1.9,1.19),'oval':(1.9,1.19),'round':(1.4,1.4)}[kind]; fl=f'{lib.THEME}_rug_{kind}.png'; n=48; w,h=sz
        pts=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)] if kind=='rect' else [(math.cos(2*math.pi*i/n)*w/2,math.sin(2*math.pi*i/n)*h/2) for i in range(n)]
        ext(pts,.018,(0,0,.009),plain(TH[lib.THEME]['c'],.95,.02),.004,'xy'); me=bpy.data.meshes.new('r'); me.from_pydata([(a*.996,b*.996,.02) for a,b in pts],[],[tuple(range(len(pts)))]); u=me.uv_layers.new()
        for i,(a,b) in enumerate(pts): u.data[i].uv=(a/w+.5,b/h+.5)
        lib._obj(me,(0,0,0),(0,0,0),tex(fl,flat=True))
        if kind=='rect': [box((.05,.014,.01),(s*(w/2+.02),-h/2+.02+i*.036,.002),CR(),.002) for s in(-1,1) for i in range(33)]
    return f
def plant():
    lathe([(.13,0),(.17,.02),(.21,.14),(.2,.25),(.22,.3),(.225,.33),(.19,.33),(.18,.28)],(0,0,0),plain(TH[lib.THEME]['p'],.4,.4),28); lathe([(.18,0),(.02,.03)],(0,0,.27),plain('#4a3022'),20)
    for i in range(15):   # broad arching leaves
        a=i*2.4; L=.34+.16*((i*7)%5)/5; up=.5-.025*i+.1*(i%3); c,s=math.cos(a),math.sin(a); col=('#6f9a52','#5c8544','#83ad62')[i%3]; n=8; v=[];f=[]
        for k in range(n+1):
            t=k/n; r=L*t; z=.3+up*1.1*math.sin(t*2.1)*.62; ww=.075*math.sin(math.pi*min(1,t*.94+.06))**.8
            for q in(-1,0,1): v.append((c*r-s*ww*q,s*r+c*ww*q,z+(.018 if q else 0)))
        for k in range(n):
            for q in(0,1): f.append((k*3+q,k*3+q+1,k*3+q+4,k*3+q+3))
        me=bpy.data.meshes.new('lf'); me.from_pydata(v,[],f); lib._obj(me,(0,0,0),(0,0,0),plain(col,.6,.2),smooth=True)
# ── bathroom, and what the kitchen and library were missing ──
def ENAM(): return plain('#fdf6e8',.32,.5)
def sup(rx,ry,e=.62,n=40):
    import math as m
    return [(m.copysign(abs(m.cos(t))**e,m.cos(t))*rx,m.copysign(abs(m.sin(t))**e,m.sin(t))*ry) for t in [2*m.pi*i/n for i in range(n)]]
def loft(rings,mat,loc=(0,0,0),cap=(True,False)):
    """rings = [(rx, ry, z, x shift), ...] joined from first to last"""
    n=40; v=[]; f=[]
    for rx,ry,z,dx in rings: v+=[(x+dx,y,z) for x,y in sup(rx,ry,.72,n)]
    for j in range(len(rings)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    if cap[0]: f.append(tuple(range(n-1,-1,-1)))
    if cap[1]: f.append(tuple((len(rings)-1)*n+i for i in range(n)))
    me=bpy.data.meshes.new('lo'); me.from_pydata(v,[],f); o=lib._obj(me,loc,(0,0,0),mat); me.shade_smooth()
    try: me.set_sharp_from_angle(angle=.75)
    except Exception: pass
    return o
def tap(x,y,z,h=.17,out=.11,d=-1,ax='y'):
    a=(lambda t,u:(x,y+d*t,z+u)) if ax=='y' else (lambda t,u:(x+d*t,y,z+u))
    lathe([(.026,0),(.026,.012),(.014,.02),(.014,.04)],(x,y,z),BR(),14); tube([a(0,.02),a(0,h*.8),a(out*.25,h*1.1),a(out*.8,h*1.08),a(out,h*.72)],.013,BR())
    for s in(-1,1):
        p=(x+s*.075,y) if ax=='y' else (x,y+s*.075); lathe([(.018,0),(.012,.012),(.012,.03),(.026,.036),(.026,.05),(.01,.056)],(p[0],p[1],z),BR(),14)
def bath():
    body=plain(TH[lib.THEME]['p'],.4,.4); w,d,h=.82,.38,.58
    for sx in(-1,1):
        for sy in(-1,1): lathe([(.028,0),(.045,.012),(.042,.04),(.022,.07),(.03,.11),(.05,.16)],(sx*.5,sy*.19,0),BR(),14)
    loft([(w*.66,d*.60,.13,0),(w*.78,d*.76,.17,0),(w*.87,d*.88,.30,0),(w*.93,d*.95,.44,0),(w*.965,d*.975,h-.03,0)],body)
    loft([(w*.985,d*1.0,h-.034,0),(w*1.03,d*1.06,h-.012,0),(w*1.05,d*1.09,h+.008,0),(w*1.03,d*1.06,h+.026,0),(w*.95,d*.95,h+.022,0),(w*.90,d*.88,h-.03,0),(w*.88,d*.85,h-.07,0)],ENAM(),cap=(False,False))
    loft([(w*.89,d*.87,h-.075,0),(w*.89,d*.87,h-.052,0)],plain('#a9d3de',.3,.4),cap=(True,True))
    r=random.Random(5)
    for i in range(20): q=r.uniform(.045,.085); lathe([(q*.75,0),(q,q*.35),(q*.8,q*.75),(q*.3,q*.98)],(-.60+r.uniform(0,.62),r.uniform(-.20,.20),h-.062),plain('#fffdf6',.7,.1),12)
    tap(.80,0,h+.02,.19,.16,-1,'x')
def toilet():
    E=ENAM(); loft([(.13,.17,0,0),(.13,.17,.03,0),(.095,.135,.07,0),(.10,.14,.20,0)],E,(0,-.02,0)); loft([(.10,.14,.17,0),(.16,.20,.26,0),(.195,.245,.36,0),(.20,.25,.40,0)],E,(0,-.07,0)); box((.24,.2,.24),(0,.14,.14),E,.03)
    seat=W(); loft([(.205,.255,.398,0),(.215,.265,.408,0),(.212,.262,.43,0),(.15,.19,.434,0),(.142,.18,.42,0)],seat,(0,-.07,0),cap=(False,False)); loft([(.148,.188,.395,0),(.146,.186,.408,0)],plain('#a9d3de',.3,.4),(0,-.07,0),cap=(True,True))
    ext([(x,z*1.08) for x,z in sup(.20,.235,.72)],.028,(0,.165,.67),seat,.01,rot=(-.10,0,0)); box((.44,.17,.38),(0,.285,.43),E,.03); box((.48,.21,.045),(0,.285,.81),E,.016); lathe([(.034,0),(.034,.014),(.02,.022)],(0,.285,.855),BR(),16)
def basin():
    w,d=.86,.5; casegoods(w,d,.76,[('door',.54)],2); M=ENAM(); box((w+.08,d+.06,.035),(0,0,.762),M,.012); box((w+.04,.03,.12),(0,d/2+.0,.797),M,.012)
    loft([(.13,.10,.80,0),(.21,.15,.84,0),(.24,.175,.90,0),(.25,.182,.915,0),(.235,.168,.918,0),(.205,.142,.885,0)],M,(0,-.03,0),cap=(True,False)); loft([(.212,.148,.884,0),(.212,.148,.892,0)],plain('#a9d3de',.3,.4),(0,-.03,0),cap=(True,True))
    tap(0,.18,.797,.24,.15); lathe([(.036,0),(.04,.10),(.036,.10)],(.35,.05,.797),C(),16); [tube([(.35+a*.02,.05,.82),(.35+a*.045,.05,.985)],.008,plain(c,.6)) for a,c in((-1,'#e8b25a'),(1,'#d98a72'))]; box((.10,.07,.03),(-.36,-.02,.797),plain('#f2c9b4',.6),.012)
def towelrail():
    m=W('z')
    for sx in(-1,1): box((.05,.05,.92),(sx*.36,0,.02),m,.012); box((.06,.40,.04),(sx*.36,0,0),W('y'),.012); lathe([(.012,0),(.03,.02),(.026,.045),(.006,.06)],(sx*.36,0,.94),m,14)
    [tube([(-.36,0,z),(.36,0,z)],.016,W('x')) for z in(.86,.55,.18)]
    for x,w,a,b,c in((-.13,.34,.50,.40,C()),(.20,.24,.36,.30,CR())): throw(x,0,.86,w,a,b,c)
    [box((.345,.012,.03),(-.13,-.066,z),CR(),.003) for z in(.42,.47)]
def bathmirror():
    oval_mirror(0,0,.42,.30,.40,BR())
def hood():
    M=plain(TH[lib.THEME]['p'],.45,.4); box((1.0,.46,.09),(0,0,0),W('x'),.014); v=[(-.48,-.21,.09),(.48,-.21,.09),(.48,.22,.09),(-.48,.22,.09),(-.17,-.05,.50),(.17,-.05,.50),(.17,.22,.50),(-.17,.22,.50)]; me=bpy.data.meshes.new('h'); me.from_pydata(v,[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)]); lib._obj(me,(0,0,0),(0,0,0),M,.01); box((.34,.27,.34),(0,.085,.50),M,.01); box((.40,.33,.045),(0,.085,.50),W('x'),.01)
    tube([(-.46,-.25,.045),(.46,-.25,.045)],.011,BR()); [box((.03,.05,.03),(x,-.235,.03),BR(),.005) for x in(-.40,.40)]
def wallshelf():
    for z in(0,.40): box((1.10,.22,.035),(0,0,z),W('x'),.008); [ext([(0,0),(.17,0),(.13,-.035),(.03,-.12),(0,-.14)],.035,(x,.11,z),W('z'),.006,'yz',rot=(0,0,math.pi)) for x in(-.42,.42)]
    for i,c in enumerate(('#7fa6b8','#e8a08a','#f0c766','#8fae8f')):
        x=-.39+i*.26; lathe([(.02,0),(.115,.006),(.12,.016),(.09,.018)],(x,.06,.155),ENAM(),28,(1.40,0,0)); lathe([(.092,0),(.092,.004)],(x,.040,.157),plain(c,.6),28,(1.40,0,0)); lathe([(.074,0),(.074,.004)],(x,.034,.158),ENAM(),28,(1.40,0,0))
        x=-.36+i*.24; lathe([(.045,0),(.052,.01),(.052,.10),(.046,.10)],(x,-.01,.435),plain(c,.4,.4),18); tube([(x+.05,-.01,.515),(x+.09,-.01,.51),(x+.09,-.01,.465),(x+.05,-.01,.455)],.009,plain(c,.4,.4))
def ladder():
    m=W('z'); a=.17
    for sx in(-1,1): box((.045,.06,1.62),(sx*.21,-.16,0),m,.012,(-a,0,0)); box((.04,.045,1.60),(sx*.20,.36,0),m,.01,(a,0,0))
    for i in range(5): z=.24+i*.29; box((.42,.14,.035),(0,-.16+math.tan(a)*z,z),W('x'),.01)
    box((.50,.30,.045),(0,.10,1.57),W('x'),.014); tube([(-.19,.30,.42),(.19,.30,.42)],.012,BR())
def worktop():
    casegoods(1.0,.56,.9,[('d',.17),('door',.5)],2,top=plain('#e4cfa4',.6));
MODELS={k:v for k,v in globals().items() if k in 'sofa armchair wingback rocker chair chair2 ottoman bench coffeetable roundtable diningtable console desk sidetable nightstand lamp dresser bigdresser tvstand bookshelf cabinet hutch wardrobe vanity mirror bed bed2 coatrack potrack sink stove fridge fireplace window plant'.split()}
MODELS.update(rug=rugm('rect'),rugoval=rugm('oval'),runner=rugm('round'))
MODELS.update(bath=bath,toilet=toilet,basin=basin,towelrail=towelrail,bathmirror=bathmirror,hood=hood,wallshelf=wallshelf,ladder=ladder,worktop=worktop)
WALL={'potrack','window','bathmirror','hood','wallshelf'}
# ── bare tables, to set yourself (the dressed ones above stay) ──
def coffeebare():
    m=W('z'); round_top(.56,.46,W(),.66,.045); lathe([(.49,0),(.49,.06)],(0,0,.36),W(),40,sy=.64)
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.34,sy*.2,.4,m,.036)
    tube([(-.33,-.19,.13),(0,0,.16),(.33,.19,.13)],.016,m); tube([(.33,-.19,.13),(0,0,.16),(-.33,.19,.13)],.016,m); lathe([(.03,0),(.045,.02),(.02,.05),(.005,.07)],(0,0,.15),m)
def roundbare(): round_top(.45,.75); lathe([(.4,0),(.4,.045)],(0,0,.665),W(),36); pedestal(.54,.06)
def sidebare():
    round_top(.29,.6,P('x')); lathe([(.25,0),(.25,.12)],(0,0,.44),P('x'),30); drawer(.2,.085,(0,-.25,.46),P('x'),1)
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.17,sy*.17,.46,P('z'),.028)
    lathe([(.2,0),(.2,.02)],(0,0,.16),P('x'),30)
def consolebare():
    box((1.3,.38,.04),(0,0,.76),W(),.012); box((1.2,.33,.14),(0,0,.62),W(),.008); [drawer(.53,.105,(x,-.17,.638),W(),1) for x in(-.29,.29)]
    for sx in(-1,1):
        for sy in(-1,1): leg(sx*.56,sy*.13,.63,W('z'),.034)
    box((1.16,.3,.025),(0,0,.16),W()); basket(.34,.26,.2,(-.33,0,.185)); basket(.34,.26,.2,(.33,0,.185))
def sideboard():
    casegoods(1.4,.48,.82,[('d',.2),('door',.44)],3,pulls=False)
# ── little things that stand on tables ──
def tablelamp(): table_lamp(0,0,0)
def teaset():
    lathe([(.25,0),(.265,.006),(.27,.022),(.25,.02)],(0,0,0),W(),32,sy=.68); c=plain(TH[lib.THEME]['c'],.35,.5)
    lathe([(.05,0),(.09,.02),(.105,.07),(.085,.12),(.05,.14),(.045,.145)],(-.07,.03,.022),c,24); lathe([(.05,0),(.045,.02),(.012,.03),(.018,.045),(.004,.055)],(-.07,.03,.165),c,18)
    tube([(.02,.03,.08),(.06,.03,.1),(.085,.03,.15)],.013,c,rs=[1.3,1,.7]); tube([(-.165,.03,.13),(-.225,.03,.13),(-.225,.03,.07),(-.165,.03,.06)],.009,c); cup(.12,-.07,.02); cup(.14,.08,.02)
def bookpile(): pile(0,0,0,4,4,.24); cup(.0,0,.132)
def candleset():
    lathe([(.17,0),(.175,.008),(.16,.012)],(0,0,0),BR(),28,sy=.7); candle(-.07,.02,.01,.2); candle(.05,.03,.01,.15); candle(.0,-.05,.01,.1)
def mantelclock():
    box((.3,.13,.035),(0,0,0),W(),.01); ext([(-.12,0),(.12,0),(.12,.12)]+arc(.12,-.12,.12,.13,16),.1,(0,0,.033),W('z'),.012); lathe([(.085,0),(.09,.006),(.082,.012)],(0,-.052,.17),BR(),28,(math.pi/2,0,0)); lathe([(.075,0),(.075,.004)],(0,-.062,.17),plain('#fdf6e6',.5),28,(math.pi/2,0,0))
    tube([(0,-.069,.17),(0,-.069,.222)],.005,plain('#3a2a20')); tube([(0,-.069,.17),(.036,-.069,.155)],.006,plain('#3a2a20')); [knob(sx*.12,-.03,.02,.012) for sx in(-1,1)]
def fruitbowl():
    c=plain(TH[lib.THEME]['c'],.4,.4); lathe([(.07,0),(.075,.012),(.05,.025),(.13,.07),(.175,.11),(.165,.112),(.12,.08)],(0,0,0),c,28)
    for x,y,z,r,k in((-.07,-.03,.105,.055,'#c9493c'),(.05,-.05,.108,.055,'#e39a3a'),(.0,.05,.115,.055,'#d8b13c'),(.09,.03,.105,.05,'#8fae4e'),(-.02,-.02,.16,.052,'#d2603f')): lathe([(.01,-r),(r*.7,-r*.75),(r,0),(r*.72,r*.7),(r*.15,r*.9),(.004,r*.78)],(x,y,z),plain(k,.5,.25),18); tube([(x,y,z+r*.75),(x+.006,y,z+r*1.25)],.004,plain('#5a3a20'))
def radio():
    soft((.4,.17,.25),(0,0,.14),W(),9); [lathe([(.012,0),(.02,.012),(.014,.02)],(sx*.14,sy*.05,0),BR(),10) for sx in(-1,1) for sy in(-1,1)]
    lathe([(.085,0),(.088,.006),(.08,.01)],(-.085,-.083,.145),BR(),28,(math.pi/2,0,0)); lathe([(.074,0),(.074,.006)],(-.085,-.088,.145),plain(TH[lib.THEME]['c'],.95),28,(math.pi/2,0,0)); [box((.13-abs(i)*.022,.004,.006),(-.085,-.098,.142+i*.022),plain('#5a3a24'),.001) for i in(-2,-1,0,1,2)]
    box((.13,.008,.055),(.095,-.088,.17),plain('#fdf0d0',.5),.004); box((.004,.006,.045),(.11,-.095,.175),plain('#b4402f'),.001); knob(.06,-.09,.09,.018); knob(.13,-.09,.09,.018); tube([(-.15,0,.26),(-.13,0,.33),(.13,0,.33),(.15,0,.26)],.01,plain('#7a4a2c'))
# ── for the pets ──
def petbed():
    m=tex('wicker.png',.2); lathe([(.36,0),(.42,.03),(.45,.13),(.455,.17),(.43,.175),(.4,.12)],(0,0,0),m,36,sy=.78); soft((.78,.6,.14),(0,0,.11),FL(.4),3.2,n=16); r=.405
    tube([(math.cos(-math.pi/2+.5+a*(2*math.pi-1)/16)*r,math.sin(-math.pi/2+.5+a*(2*math.pi-1)/16)*r*.78,.2) for a in range(17)],.062,C())
def petbowl():
    box((.5,.24,.012),(0,0,0),C(),.004)
    for x,k in((-.12,'#8a5230'),(.12,'#8fc0d0')): lathe([(.1,0),(.105,.01),(.088,.06),(.092,.068),(.08,.066),(.074,.045)],(x,0,.012),plain('#fdf0dc' if lib.THEME!='cream' else '#e3aea2',.35,.4),26); lathe([(.074,0),(.05,.012 if x<0 else .001),(.004,.02 if x<0 else .001)],(x,0,.058),plain(k,.8 if x<0 else .2,.5),22)
def littertray():
    c=plain(TH[lib.THEME]['p'],.5,.3); box((.62,.44,.05),(0,0,0),c,.02)
    for sx in(-1,1): box((.035,.46,.13),(sx*.3,0,.02),c,.012)
    box((.62,.035,.13),(0,.215,.02),c,.012); box((.62,.035,.085),(0,-.215,.02),c,.012); soft((.57,.4,.05),(0,0,.075),plain('#e4d5b4',.95),5); tube([(.12,.0,.11),(.2,.06,.19),(.25,.1,.27)],.011,W('z')); box((.09,.07,.012),(.1,-.03,.095),BR(),.004,(0,.2,.6))
def scratchpost():
    box((.52,.44,.05),(0,0,0),C(),.015); lathe([(.065,0),(.065,.72)],(0,.03,.05),plain('#d9b98a',.95),20)
    for i in range(20): tube([(math.cos(a*math.pi/5)*.067,.03+math.sin(a*math.pi/5)*.067,.075+i*.034) for a in range(10)],.012,plain('#cfa972',.95),closed=True)
    box((.44,.38,.04),(0,.03,.77),W(),.012); soft((.42,.36,.08),(0,.03,.84),FL(.4),4); tube([(-.18,-.12,.77),(-.18,-.13,.62),(-.18,-.12,.52)],.005,CR()); lathe([(.004,-.045),(.032,-.03),(.045,0),(.032,.03),(.004,.045)],(-.18,-.12,.48),CL(),16)
NEW='coffeebare roundbare sidebare consolebare sideboard tablelamp teaset bookpile candleset mantelclock fruitbowl radio petbed petbowl littertray scratchpost'.split()
MODELS.update({k:globals()[k] for k in NEW})
# ── bare shelves to hang and fill, and the things you decorate and play with ──
def plank(L=1.10):
    box((L,.24,.04),(0,0,0),W('x'),.01); box((L,.02,.05),(0,.115,.04),W('x'),.006)
    for sx in(-1,1): ext([(0,0),(.18,0),(.14,-.035),(.035,-.13),(0,-.15)],.035,(sx*(L/2-.13),.12,0),W('z'),.006,'yz',rot=(0,0,math.pi))
def planklet(): plank(.62)
def ball():
    R=.15; pr=lambda a,b,n=9:[(R*math.sin(a+(b-a)*i/n)+.0005,R-R*math.cos(a+(b-a)*i/n)) for i in range(n+1)]
    for a,b,c in((0,.95,'#c9584c'),(.95,1.25,'#fdf0dc'),(1.25,1.9,'#e8b04a'),(1.9,2.2,'#fdf0dc'),(2.2,math.pi,'#5f94a6')): lathe(pr(a,b),(-.02,0,0),plain(c,.45,.4),40,(.0,.42,0))
def brush():
    r=(0,.62,0); lathe([(.006,0),(.03,.01),(.036,.12),(.022,.24),(.03,.36),(.022,.42),(.004,.43)],(.10,0,.30),W('z'),20,r); lathe([(.05,0),(.052,.10),(.034,.12)],(.035,0,.20),BR(),24,r)
    lathe([(.004,0),(.03,.02),(.052,.09),(.056,.16),(.048,.18)],(-.065,0,.055),plain('#f0dfc0',.9),24,r); lathe([(.004,-.004),(.033,.016),(.056,.08)],(-.068,0,.05),plain(TH[lib.THEME]['p'],.4,.3),24,r)
def roller():
    lathe([(.004,0),(.082,.0),(.088,.012),(.088,.388),(.082,.40),(.004,.40)],(-.2,0,.50),plain(TH[lib.THEME]['p'],.85),30,(0,math.pi/2,0)); tube([(.2,0,.50),(.27,0,.50),(.27,0,.36),(.02,0,.32),(.02,0,.24)],.013,BR()); lathe([(.006,0),(.034,.012),(.036,.09),(.027,.15),(.036,.23),(.02,.25)],(.02,0,0),W('z'),22)
def hammer():
    r=(0,.5,0); lathe([(.006,0),(.034,.01),(.036,.12),(.024,.24),(.022,.46)],(-.12,0,.02),W('z'),20,r); lathe([(.004,0),(.06,.0),(.066,.012),(.066,.12),(.05,.13),(.05,.19),(.062,.20),(.062,.27),(.004,.28)],(-.005,0,.505),plain("#8b97a3",.35,.6),26,(0,math.pi/2+.5,0))
EXTRA='plank planklet ball brush roller hammer'.split(); MODELS.update({k:globals()[k] for k in EXTRA}); WALL|={'plank','planklet','brush','roller','hammer'}
