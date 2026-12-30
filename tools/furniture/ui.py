"""buttons, popups, icons and signs, made like the furniture. 1 unit = 100 room pixels. blender -b -P ui.py -- OUT [names]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, json, random
import lib, models
from lib import *
from models import vase,ivy
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=a[1].split(',') if len(a)>1 else None; os.makedirs(out,exist_ok=True)
SAGE='#7f9470'; SAGED='#66795a'; SHOP='#4d6350'; SHOPD='#3d5142'; CRM='#f4e8cf'; CRMD='#dfcda9'; ROSE='#c07a70'; ROSED='#a05f58'; WAL='#8a5c3c'; WALD='#67432b'; INKB='#5b3a26'; GILT='#e6c98c'
FONT=bpy.data.fonts.load(HERE+'/fonts/YoungSerif-Regular.ttf')
def rr(w,h,r,n=7,cx=0,cz=0):
    p=[]
    for sx,sz,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for k in range(n+1): t=math.radians(a0+90*k/n); p.append((cx+sx*(w/2-r)+math.cos(t)*r,cz+sz*(h/2-r)+math.sin(t)*r))
    return p
def slab(w,h,r,y,t,mat,bev=.012,cx=0,cz=0): return ext(rr(w,h,r,7,cx,cz),t,(0,y,0),mat,bev)
def ring(w,h,r,th,y,t,mat,bev=.01):
    o=rr(w,h,r); i=rr(w-2*th,h-2*th,max(.01,r-th*.8)); n=len(o); v=[(x,s,z) for s in(-t/2,t/2) for L in(o,i) for x,z in L]; f=[]
    for k in range(n):
        q=(k+1)%n; f+=[(k,q,n+q,n+k),(2*n+k,3*n+k,3*n+q,2*n+q),(k,2*n+k,2*n+q,q),(n+k,n+q,3*n+q,3*n+k)]
    me=bpy.data.meshes.new('r'); me.from_pydata(v,[],f); me.validate(); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return lib._obj(me,(0,y,0),(0,0,0),mat,bev)
def text(s,size,x,y,z,mat,ex=.02,bev=.006,sp=1):
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=FONT; c.size=size; c.extrude=ex; c.bevel_depth=bev; c.align_x='CENTER'; c.align_y='CENTER'; c.space_character=sp; o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); o.parent=lib.ROOT; o.location=(x,y,z); o.rotation_euler=(math.pi/2,0,0); c.materials.append(mat); return o
def wood(ax='x'): return grain(WAL,WALD,ax,.5)
def tone(k): return {'green':(SAGE,SAGED),'cream':(CRM,CRMD),'rose':(ROSE,ROSED),'wood':('#b98d5f','#96704a')}[k]
# ── plates (stretched by their middles in the game) ──
def btn(k):
    def f():
        c,d=tone(k); slab(1.4,.5,.13,.05,.1,wood(),.02,0,-.03); slab(1.4,.5,.13,-.03,.08,wood(),.02,0,.0); slab(1.32,.42,.1,-.085,.06,grain(c,d,'x',.16),.028)
    return f
def panel_():
    slab(2.4,1.8,.17,.06,.1,wood(),.02); ring(2.4,1.8,.17,.075,-.0,.07,wood(),.022); slab(2.26,1.66,.1,.0,.04,plain('#f6ecd8',.95,.02),.004); ring(2.14,1.54,.07,.01,-.026,.012,plain('#d9c49b',.9),.002)
def inner():    # a quiet inset for rows and lists inside a popup
    slab(1.2,.9,.1,.02,.04,plain('#ecdcbc',.95,.02),.01); ring(1.2,.9,.1,.02,-.005,.02,plain('#d3bb8e',.9,.03),.006)
def innerOn():
    slab(1.2,.9,.1,.02,.04,plain('#dfe4c4',.95,.02),.01); ring(1.2,.9,.1,.034,-.012,.03,plain(SAGE,.8,.1),.01)
def title():
    slab(1.8,.5,.12,.04,.1,wood(),.024); slab(1.71,.41,.09,-.03,.07,grain(SHOP,SHOPD,'x',.2),.022); ring(1.62,.33,.065,.012,-.066,.01,plain(GILT,.5,.4),.003); [lathe([(.004,0),(.026,.006),(.02,.02),(.004,.026)],(s*.76,-.062,0),BR(),14,(math.pi/2,0,0)) for s in(-1,1)]
def pill():
    slab(1.3,.4,.19,.03,.08,wood(),.02); slab(1.23,.33,.16,-.02,.06,plain('#f6ecd8',.9,.04),.014)
def tag():      # a little hanging name board for the map
    slab(1.3,.38,.09,.03,.08,wood(),.02); slab(1.22,.3,.065,-.02,.06,plain('#f6ecd8',.9,.04),.012)
def bubble():
    slab(1.4,.7,.15,.03,.06,plain(INKB,.9),.01); ext([(-.4,-.3),(-.12,-.3),(-.34,-.52)],.06,(0,.03,0),plain(INKB,.9),.004); slab(1.35,.65,.13,-.01,.05,plain('#f9f0de',.95,.02),.006); ext([(-.375,-.28),(-.155,-.28),(-.32,-.46)],.05,(0,-.011,0),plain('#f9f0de',.95,.02),.003)
# ── icon tiles ──
def tile(k='green',s=.62):
    c,d=tone(k); slab(s,s,.15,.05,.1,wood(),.02,0,-.03); slab(s,s,.15,-.03,.08,wood(),.02); slab(s-.075,s-.075,.12,-.085,.06,grain(c,d,'x',.14),.026)
G=lambda: plain('#fbf1dc',.7,.15)
Y=-.135
_n=[0]
def bar(x0,z0,x1,z1,w,m=None):
    _n[0]+=1; dy=-.0035*(_n[0]%4)
    L=math.hypot(x1-x0,z1-z0); an=math.atan2(z1-z0,x1-x0); o=ext(rr(L+w,w,w*.48,5),.05,((x0+x1)/2,Y+dy,(z0+z1)/2),m or G(),.012); o.rotation_euler=(0,-an,0); return o
def disc(x,z,r,m=None,y=Y,t=.05): return ext([(math.cos(i*math.pi/14)*r,math.sin(i*math.pi/14)*r) for i in range(28)],t,(x,y,z),m or G(),.01)
def poly(p,m=None,y=Y,t=.05): return ext(p,t,(0,y,0),m or G(),.012)
def face(k='green'): return plain(tone(k)[1],.85,.05)
def i_gear():
    p=[]
    for k in range(8):
        for da,r in((-.27,.125),(-.17,.182),(.17,.182),(.27,.125)): t=k*math.pi/4+da; p.append((math.cos(t)*r,math.sin(t)*r))
    poly(p); disc(0,0,.055,face(),Y-.03)
def i_map():
    for i,(x,s) in enumerate(((-.13,1),(0,-1),(.13,1))): poly([(x-.062,-.125-.018*s),(x+.062,-.125+.018*s),(x+.062,.145+.018*s),(x-.062,.145-.018*s)],G() if i!=1 else plain('#e6d5b2',.8))
    [bar(a,b,c,d,.022,face('rose')) for a,b,c,d in((-.14,-.06,-.09,.0),(-.03,.02,.03,.01),(.1,.06,.13,.08))]
def i_bag():
    tube([(-.07,Y,.1),(-.06,Y,.19),(.06,Y,.19),(.07,Y,.1)],.018,G()); ext(rr(.32,.27,.06,5,0,-.04),.06,(0,Y,0),G(),.02); ext([(-.165,.1),(.165,.1),(.165,.0),(.06,-.055),(-.06,-.055),(-.165,.0)],.05,(0,Y-.035,0),plain('#ead9b6',.75),.016); disc(0,-.055,.03,BR(),Y-.07)
def i_book():
    ext(rr(.28,.35,.03,4,.01,0),.06,(0,Y,0),G(),.012); ext(rr(.05,.35,.015,3,-.115,0),.06,(0,Y-.02,0),plain('#e0cda6',.8),.008)
    for k in range(5): t=k*1.2566+.31; disc(.035+math.cos(t)*.048,.015+math.sin(t)*.048,.034,face('rose'),Y-.035,.02)
    disc(.035,.015,.026,BR(),Y-.05,.02)
def i_info(): disc(0,.125,.04); ext(rr(.075,.2,.03,5,0,-.055),.05,(0,Y,0),G(),.012)
def i_sound(m=False):
    poly([(-.18,-.05),(-.11,-.05),(-.02,-.13),(-.02,.13),(-.11,.05),(-.18,.05)])
    if m: bar(.06,-.05,.16,.05,.036); bar(.06,.05,.16,-.05,.036)
    else: [tube([(.0+r*math.cos(t*.2),Y,r*math.sin(t*.2)) for t in range(-4,5)],.017,G()) for r in(.085,.16)]
def i_music(): bar(-.075,-.09,-.075,.12,.03); bar(.105,-.06,.105,.15,.03); poly([(-.09,.09),(.12,.125),(.12,.185),(-.09,.15)]); disc(-.115,-.1,.058); disc(.065,-.07,.058)
def i_close(): bar(-.095,-.095,.095,.095,.055); bar(-.095,.095,.095,-.095,.055)
def i_left(s=1): poly([(-.17*s,0),(-.01*s,.15),(-.01*s,.06),(.16*s,.06),(.16*s,-.06),(-.01*s,-.06),(-.01*s,-.15)][::s])
def i_play(): poly([(-.1,-.14),(.16,0),(-.1,.14)])
def i_home(): poly([(-.19,.0),(0,.18),(.19,.0),(.13,.0),(.13,-.15),(-.13,-.15),(-.13,.0)]); ext(rr(.075,.13,.02,4,0,-.085),.03,(0,Y-.03,0),face(),.004)
def i_turn():
    r=.125; tube([(r*math.cos(t),Y,r*math.sin(t)) for t in [math.radians(a) for a in range(-200,61,20)]],.026,G()); poly([(.0,.055),(.15,.055),(.105,.185)])
def i_flip(): poly([(-.03,-.14),(-.03,.14),(-.18,-.14)]); poly([(.03,-.14),(.18,-.14),(.03,.14)],plain('#dcc79d',.8))
def i_plus(m=True): bar(-.11,0,.11,0,.055); m and bar(0,-.11,0,.11,.055)
def i_trash(): poly([(-.11,.08),(.11,.08),(.09,-.17),(-.09,-.17)]); bar(-.13,.115,.13,.115,.035); bar(-.03,.155,.03,.155,.03); [bar(x,-.1,x,.02,.018,face('rose')) for x in(-.04,.04)]
def i_check(): bar(-.12,-.01,-.04,-.09,.05); bar(-.04,-.09,.13,.1,.05)
def i_cart():
    poly([(-.17,.03),(.17,.03),(.12,-.14),(-.12,-.14)]); bar(-.19,.045,.19,.045,.035); tube([(-.11,Y,.05),(-.07,Y,.17),(.07,Y,.17),(.11,Y,.05)],.016,G()); [bar(x,-.1,x*1.15,-.01,.016,face()) for x in(-.06,0,.06)]
def heart(m):
    p=[]; 
    for i in range(36): t=i*math.pi/18; p.append((.0102*16*math.sin(t)**3,.0102*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))+.02))
    ext(p,.09,(0,0,0),m,.035)
def coin(x=0,y=0,z=0,r=.17):
    lathe([(r*.96,0),(r,.012),(r,.03),(r*.96,.042),(r*.8,.042),(r*.77,.034),(.004,.034)],(x,y,z),plain('#dfb45c',.45,.4),30,(math.pi/2,0,0))
    for k in range(5): t=k*1.2566+.31; disc(x+math.cos(t)*r*.36,z+math.sin(t)*r*.36,r*.24,plain('#f0d48e',.5,.3),y-.045,.02)
    disc(x,z,r*.17,plain('#c08f3a',.5,.3),y-.055,.02)
def toggle(on):
    def f(): slab(.7,.36,.17,.04,.08,wood(),.02); slab(.63,.29,.14,-.01,.05,plain(SAGE if on else '#b7a68a',.8,.05),.01); disc((.165 if on else -.165),0,.125,plain('#fbf1dc',.6,.2),-.06,.08)
    return f
def ic(fn,k='green'): return lambda:(tile(k),fn())
def flowers(x,z,s,rot,seed,n=6,y=-.16):
    r=random.Random(seed); cols=(('#f7efdf','#dba94c'),('#d9a199','#b8695f'),('#f7efdf','#dba94c'),('#a9a1c4','#e2c777'))
    for i in range(n*2):       # leaves first
        a=rot+(r.random()-.5)*3.2; L=s*(.55+r.random()*.5); cx,cz=x+math.cos(a)*L*.45,z+math.sin(a)*L*.45; q=[]
        for k in range(9): t=k/8; q.append((t*L-L/2,math.sin(math.pi*t)**.8*L*.2))
        for k in range(7,0,-1): t=k/8; q.append((t*L-L/2,-math.sin(math.pi*t)**.8*L*.2))
        o=ext(q,.012,(cx,y+.03+r.random()*.03,cz),plain(('#6f8a58','#5c774a','#86a06a')[i%3],.8,.08),.003); o.rotation_euler=(0,-a,0)
    for i in range(n):
        a=rot+(r.random()-.5)*2.6; d=s*(.12+.62*r.random()); fx,fz=x+math.cos(a)*d,z+math.sin(a)*d; c,m=cols[i%4]; R=s*(.17+.07*r.random()); a0=r.random()*2
        for k in range(6):
            t=a0+k*math.pi/3; p=[(math.cos(j*math.pi/6)*R*.52,math.sin(j*math.pi/6)*R*.33) for j in range(12)]; o=ext(p,.014,(fx+math.cos(t)*R*.55,y-.03-i*.004,fz+math.sin(t)*R*.55),plain(c,.85,.05),.004); o.rotation_euler=(0,-t,0)
        lathe([(R*.3,0),(R*.26,.02),(.003,.03)],(fx,y-.036-i*.004,fz),plain(m,.8,.1),12,(math.pi/2,0,0))
def chain(x,z0,z1):
    n=round((z1-z0)/.062)
    for i in range(n):
        z=z0+(i+.5)*(z1-z0)/n
        if i%2: box((.012,.012,.066),(x,0,z-.033),plain('#6a5a4a',.5,.4),.004)
        else: ring_at(x,z)
def ring_at(x,z): tube([(x+math.cos(t*math.pi/6)*.022,0,z+math.sin(t*math.pi/6)*.04) for t in range(13)],.009,plain('#7d6b58',.5,.4))
def sign():
    w,h=2.9,.98; top=[(x,z) for x,z in arc(w/2,-w/2,h/2-.02,.24,18)]; o=[(-w/2,-h/2+.1),(-w/2+.1,-h/2),(w/2-.1,-h/2),(w/2,-h/2+.1)]+top
    sc=lambda s,t:[(x*s,(z-.05)*t+.05) for x,z in o]
    ext(o,.12,(0,.03,0),wood(),.03); ext(sc(.958,.89),.08,(0,-.045,0),grain(SHOP,SHOPD,'x',.16),.03); 
    tube([(x,-.088,z) for x,z in sc(.915,.785)+sc(.915,.785)[:1]],.0085,plain(GILT,.5,.4)); text('Potted',.76,0,-.1,.14,plain('#f8ecd2',.6,.2),.035,.012,1.03); text('a little flower shop',.15,0,-.095,-.262,plain(GILT,.6,.3),.008,.002,1.06)
    for s in(-1,1): lathe([(.004,0),(.04,.01),(.03,.03),(.004,.04)],(s*1.12,-.08,.33),BR(),16,(math.pi/2,0,0)); chain(s*1.12,.5,1.25)
    flowers(-1.4,-.36,.42,.75,3,7); flowers(1.42,-.38,.36,2.4,8,6)
def board():    # the sandwich board on the street
    t=math.radians(9)
    for s,yy in((1,-.17),(-1,.17)):
        R=(-s*t,0,0); f=lambda x,z:(x,yy+s*z*math.sin(t),z*math.cos(t))
        for x in(-.47,.47): box((.085,.055,1.28),f(x,0),wood('z'),.012,R)
        box((.94,.05,.08),f(0,1.13),wood('x'),.012,R); box((.94,.05,.08),f(0,.24),wood('x'),.012,R); box((.9,.03,.88),f(0,.28),plain('#3f5145',.9,.05),.004,R)
    ext(arc(-.42,.42,0,.13)[::-1]+[(.42,-.01)][:0]+[(-.42,-.02),(.42,-.02)][:0],.05,(0,0.03,1.2),wood('x'),.012)
    q=text('Play',.5,0,-.17+.78*math.sin(t)-.035,.78,plain('#fbf1dc',.8,.05),.008,.003); q.rotation_euler=(math.pi/2-t,0,0)
    e=ext([(-.11,-.13),(.15,0),(-.11,.13)],.02,(0,-.17+.44*math.sin(t)-.03,.46),plain('#e3b7a4',.8,.05),.005); e.rotation_euler=(-t,0,0)
    flowers(-.45,.08,.3,1.2,5,6,-.27); flowers(.47,.06,.24,1.9,6,4,-.27)
KIT=dict(btn_green=btn('green'),btn_cream=btn('cream'),btn_rose=btn('rose'),btn_wood=btn('wood'),panel=panel_,inner=inner,inner_on=innerOn,title=title,pill=pill,tag=tag,bubble=bubble,
 i_gear=ic(i_gear),i_map=ic(i_map),i_bag=ic(i_bag),i_book=ic(i_book),i_info=ic(i_info),i_sound=ic(i_sound),i_mute=ic(lambda:i_sound(True)),i_music=ic(i_music),i_close=ic(i_close,'rose'),i_left=ic(i_left),i_right=ic(lambda:i_left(-1)),i_play=ic(i_play),i_home=ic(i_home),i_turn=ic(i_turn),i_flip=ic(i_flip),i_plus=ic(i_plus),i_minus=ic(lambda:i_plus(False)),i_trash=ic(i_trash,'rose'),i_check=ic(i_check),i_cart=ic(i_cart),
 heart=lambda:heart(plain('#c4675f',.5,.35)),heart_off=lambda:heart(plain('#cdb992',.8,.1)),coin=lambda:coin(),toggle_on=toggle(True),toggle_off=toggle(False),sign=sign,board=board)
sys.argv=['x','--',out,'cream','none','r0']; src=open(HERE+'/render.py').read(); src=src.split("meta={}")[0]; exec(src)     # same camera, light and passes as the furniture
co.rotation_euler=(math.pi/2,0,0); PX=100
for n,fn in KIT.items():
    if only and n not in only: continue
    lib.THEME='cream'; st=n=='board'; el=math.radians(16) if st else 0; co.rotation_euler=(math.pi/2-el,0,0)
    root=bpy.data.objects.new('root',None); S.collection.objects.link(root); lib.ROOT=root; b4=set(bpy.data.objects); fn(); objs=[o for o in bpy.data.objects if o not in b4]; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); X=[];Yy=[]; ce,se=math.cos(el),math.sin(el)
    for o in objs:
        for c in o.evaluated_get(dg).bound_box: p=o.matrix_world@Vector(c); X.append(p.x); Yy.append(p.z*ce+p.y*se)
    pad=.5 if st else .06; x0,x1,y0,y1=min(X)-pad,max(X)+pad,min(Yy)-pad,max(Yy)+pad; gw,gh=math.ceil((x1-x0)*PX),math.ceil((y1-y0)*PX); cx,cy=x0+gw/PX/2,y0+gh/PX/2
    co.location=Vector((cx,0,0))+Vector((0,se,ce))*cy+Vector((0,-ce,se))*8; cam.ortho_scale=max(gw,gh)/PX; S.render.resolution_x,S.render.resolution_y=gw*SS,gh*SS
    S.cycles.samples=32; S.cycles.pixel_filter_type='BLACKMAN_HARRIS'; S.render.filepath=f'{out}/{n}_c.png'; bpy.ops.render.render(write_still=True)
    bpy.context.view_layer.material_override=idm; S.cycles.samples=1; S.cycles.use_denoising=False; S.cycles.pixel_filter_type='BOX'; S.cycles.filter_width=.01; S.view_settings.view_transform='Raw'; S.render.filepath=f'{out}/{n}_i.png'; bpy.ops.render.render(write_still=True)
    bpy.context.view_layer.material_override=None; S.view_settings.view_transform='Standard'; S.cycles.use_denoising=True; S.cycles.filter_width=1.5
    if st:
        fl.hide_render=False; [setattr(o,'visible_camera',False) for o in objs]; S.render.resolution_x,S.render.resolution_y=gw,gh; S.cycles.samples=24; S.render.filepath=f'{out}/{n}_s.png'; bpy.ops.render.render(write_still=True); fl.hide_render=True
    for o in objs+[root]: bpy.data.objects.remove(o)
    print('DONE',n,flush=True)
