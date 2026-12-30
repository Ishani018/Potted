"""Furniture kit for Potted: small parts and materials. Metres; x right, y back, z up; front faces -y."""
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); TEX=HERE+'/tex/'
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
TH={ # wood, wood dark, painted wood, painted dark, cloth
 'green':dict(w='#96603a',wd='#6f4529',p='#8aa06c',pd='#6a8052',c='#7d9a62',cl='#91ab76'),
 'purple':dict(w='#875435',wd='#643d27',p='#a08ab8',pd='#7f6a98',c='#9a83b8',cl='#b09bca'),
 'red':dict(w='#8f5534',wd='#693d25',p='#b4544a',pd='#8f3b35',c='#bb5148',cl='#cd6a5e'),
 'cream':dict(w='#c08a56',wd='#96643a',p='#f1e3c8',pd='#d8c29c',c='#e3aea2',cl='#efc4b8'),
}
CREAM='#f3e6cb'; BRASS='#e0ae4e'; IRON='#4a4440'
_m={}; ROOT=None; THEME='green'
def _new(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.72; b.inputs['Specular IOR Level'].default_value=.18; return m,nt,b
def plain(col,rough=.72,spec=.18,metal=0,emit=0):
    k=('plain',col,rough,metal,emit)
    if k in _m: return _m[k]
    m,nt,b=_new(str(k)); b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=emit
    _m[k]=m; return m
def grain(col,dark,ax='x',amt=.55):
    k=('grain',col,dark,ax)
    if k in _m: return _m[k]
    m,nt,b=_new(str(k)); N=nt.nodes; L=nt.links
    t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); s={'x':(1.3,16,16),'y':(16,1.3,16),'z':(16,16,1.3)}[ax]; mp.inputs['Scale'].default_value=s
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.6; n.inputs['Detail'].default_value=2; n.inputs['Distortion'].default_value=.6
    r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.36; e[0].color=lin(dark); e[1].position=.56; e[1].color=lin(col)
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=amt; mx.inputs[6].default_value=lin(col)
    L.new(t.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector']); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs['Base Color'])
    _m[k]=m; return m
def tex(file,size=.5,rough=.85,emit=0,flat=False):
    """picture wrapped over an object by box projection (size = metres per repeat), or by its own UVs when flat"""
    k=('tex',file,size,flat)
    if k in _m: return _m[k]
    m,nt,b=_new(str(k)); N=nt.nodes; L=nt.links; im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(file if file[0]=='/' else TEX+file,check_existing=True)
    t=N.new('ShaderNodeTexCoord')
    if flat: L.new(t.outputs['UV'],im.inputs[0]); im.extension='CLIP'; L.new(im.outputs['Alpha'],b.inputs['Alpha'])
    else:
        mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/size,)*3; im.projection='BOX'; im.projection_blend=.15; L.new(t.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],im.inputs[0])
    L.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=.08
    if emit: L.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    _m[k]=m; return m
def W(ax='x'): t=TH[THEME]; return grain(t['w'],t['wd'],ax)
def P(ax='z'): t=TH[THEME]; return grain(t['p'],t['pd'],ax,.28)
def C(): return plain(TH[THEME]['c'],.9,.05)
def CL(): return plain(TH[THEME]['cl'],.9,.05)
def FL(s=.5): return tex(f'{THEME}_floral.png',s)
def PL(s=.42): return tex(f'{THEME}_plaid.png',s)
def CK(s=.32): return tex(f'{THEME}_check.png',s)
def CR(): return plain(CREAM,.9,.05)
def BR(): return plain(BRASS,.35,.5)
def _obj(me,loc,rot,mat,bevel=0,smooth=False,seg=2,sub=0):
    o=bpy.data.objects.new('p',me); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=ROOT
    me.materials.append(mat)
    if smooth: me.shade_smooth()
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    return o
def box(size,loc,mat,bevel=.008,rot=(0,0,0)):
    """loc = centre of the base"""
    x,y,z=[s/2 for s in size]; me=bpy.data.meshes.new('b'); v=[(a*x,b*y,c*z+z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); return _obj(me,loc,rot,mat,min(bevel,min(size)*.3))
def soft(size,loc,mat,e=4.5,rot=(0,0,0),puff=0,n=14):
    """an upholstered block or a cushion. e: squareness; puff: thinner at the rim (for loose cushions). loc = centre"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=n,use_grid_fill=True)
    for v in bm.verts:
        p=v.co; d=(abs(p.x)**e+abs(p.y)**e+abs(p.z)**e)**(1/e); q=p/d
        if puff: r=max(abs(q.x),abs(q.z)); q=Vector((q.x*(1+.05*abs(q.z)**4),q.y*(1-puff*r**2.4),q.z*(1+.05*abs(q.x)**4)))
        v.co=Vector((q.x*size[0]/2,q.y*size[1]/2,q.z*size[2]/2))
    me=bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free(); return _obj(me,loc,rot,mat,smooth=True)
def ext(pts,thick,loc,mat,bevel=.008,plane='xz',rot=(0,0,0),smooth=False):
    """a flat outline (list of 2D points) with thickness. plane xz: seen from the front; yz: from the side; xy: from above"""
    bm=bmesh.new(); f={'xz':lambda a,b,t:(a,t,b),'yz':lambda a,b,t:(t,a,b),'xy':lambda a,b,t:(a,b,t)}[plane]
    lo=[bm.verts.new(f(a,b,-thick/2)) for a,b in pts]; hi=[bm.verts.new(f(a,b,thick/2)) for a,b in pts]; n=len(pts)
    bm.faces.new(lo); bm.faces.new(hi[::-1])
    for i in range(n): bm.faces.new((lo[i],hi[i],hi[(i+1)%n],lo[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); me=bpy.data.meshes.new('e'); bm.to_mesh(me); bm.free(); return _obj(me,loc,rot,mat,bevel)
def lathe(prof,loc,mat,n=20,rot=(0,0,0),sy=1):
    """prof = [(radius, height)...] from bottom to top"""
    v=[];f=[]
    for r,z in prof:
        for i in range(n): a=2*math.pi*i/n; v.append((math.cos(a)*r,math.sin(a)*r*sy,z))
    for j in range(len(prof)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    f.append(tuple(range(n-1,-1,-1))); f.append(tuple((len(prof)-1)*n+i for i in range(n)))
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); o=_obj(me,loc,rot,mat); me.shade_smooth()
    try: me.set_sharp_from_angle(angle=.75)
    except Exception: pass
    return o
def tube(pts,r,mat,loc=(0,0,0),closed=False,rs=None):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.resolution_u=6; cu.use_fill_caps=True
    s=cu.splines.new('NURBS' if len(pts)>2 else 'POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1); s.points[i].radius=rs[i] if rs else 1
    if len(pts)>2: s.use_endpoint_u=not closed; s.use_cyclic_u=closed; s.order_u=min(4,len(pts))
    o=bpy.data.objects.new('t',cu); bpy.context.collection.objects.link(o); o.parent=ROOT; o.location=loc; cu.materials.append(mat); return o
def sheet(file,w,h,loc,rz=0,emit=.35):
    """a drawn picture standing up and always facing us: flowers in a vase, trailing leaves"""
    me=bpy.data.meshes.new('q'); me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]); u=me.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    o=_obj(me,loc,(0,0,rz),tex(file,emit=emit,flat=True)); o['face']=1; return o
# ── shapes used again and again ──
def arc(x0,x1,z,rise,n=14,kind='arch'):
    out=[]
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; s=math.sin(t*math.pi) if kind=='arch' else (0.5-0.5*math.cos(2*math.pi*t))**.8 if kind=='bell' else math.sin(t*math.pi)**.5
        out.append((x,z+rise*s))
    return out
def leg(x,y,h,mat,r=.03,kind='turn'):
    if kind=='turn': return lathe([(r*.62,0),(r*.8,h*.05),(r*.55,h*.12),(r*.9,h*.3),(r*1.05,h*.45),(r*.7,h*.62),(r*1.1,h*.68),(r*1.1,h*.74),(r,h*.76),(r,h)],(x,y,0),mat,14)
    if kind=='bun': return lathe([(r*.55,0),(r*1.05,h*.3),(r*1.1,h*.55),(r*.7,h*.85),(r*.9,h)],(x,y,0),mat,14)
    return lathe([(r*.6,0),(r,h)],(x,y,0),mat,12)
def knob(x,y,z,r=.016,mat=None): return lathe([(r*.5,0),(r*.6,r*.5),(r,r*.9),(r*.9,r*1.6),(r*.2,r*2)],(x,y,z),mat or BR(),12,(math.pi/2,0,0))
def pull(x,y,z,w=.09): return tube([(x-w/2,y,z),(x-w/2,y-.018,z-.004),(x-w*.2,y-.03,z-.022),(x+w*.2,y-.03,z-.022),(x+w/2,y-.018,z-.004),(x+w/2,y,z)],.006,BR())
def panel(w,h,loc,mat,arch=0,inset=None,t=.02,fr=.05):
    """a cupboard door seen from the front: frame plus sunk panel. loc = middle of its bottom edge, on the front face"""
    x,y,z=loc; o=[(-w/2,0),(w/2,0)]+(arc(w/2,-w/2,h-arch,arch) if arch else [(w/2,h),(-w/2,h)]); ext(o,t,(x,y,z),mat,.006)
    a=max(0,arch*.9); i=[(-w/2+fr,fr),(w/2-fr,fr)]+(arc(w/2-fr,-w/2+fr,h-arch-fr*.6,a) if arch else [(w/2-fr,h-fr),(-w/2+fr,h-fr)])
    ext(i,.012,(x,y-t/2-.002,z),inset or mat,.005)
def drawer(w,h,loc,mat,knobs=2,pulls=False):
    x,y,z=loc; box((w,.034,h),(x,y,z),mat,.005); y-=.018
    if w>.25 and h>.12: box((w-.07,.01,h-.065),(x,y,z+.032),mat,.003); y-=.004
    for k in range(knobs): kx=x+(0 if knobs==1 else (-w*.27+k*w*.54)); (pull(kx,y-.012,z+h*.56) if pulls else knob(kx,y-.01,z+h*.5))
def books(x0,x1,y,z,h,seed,lean=True):
    r=random.Random(seed); x=x0; cols=['#a9543f','#6f8a58','#c99a4a','#7c6a9a','#4f7280','#e4d2ae','#8a5a3a','#b98078']
    while x<x1-.02:
        w=r.uniform(.022,.042); H=h*r.uniform(.72,1); D=r.uniform(.12,.16)
        if x+w>x1: break
        box((w,D,H),(x+w/2,y,z),plain(r.choice(cols),.8),.004); x+=w+.001
        if r.random()<.13: x+=.03
def pile(x,y,z,seed=1,n=3,w=.2):
    r=random.Random(seed); cols=['#a9543f','#6f8a58','#c99a4a','#7c6a9a','#4f7280']
    for i in range(n): box((w*r.uniform(.8,1),w*.7,.032),(x+r.uniform(-.01,.01),y,z+i*.033),plain(cols[(i*2+seed)%5],.8),.005,(0,0,r.uniform(-.2,.2)))
def basket(w,d,h,loc):
    m=tex('wicker.png',.2); lathe([(w*.42,0),(w*.47,h*.3),(w*.5,h*.85),(w*.53,h*.88),(w*.53,h),(w*.46,h),(w*.44,h*.8)],loc,m,20,(0,0,0),d/w)
def vase(x,y,z,h=.2,col=CREAM,flowers=None,fw=.34):
    r=h*.32; lathe([(r*.6,0),(r*1.0,h*.18),(r*1.12,h*.42),(r*.72,h*.78),(r*.62,h*.88),(r*.8,h),(r*.6,h)],(x,y,z),plain(col,.4,.4),20)
    if flowers: 
        im=bpy.data.images.load(flowers,check_existing=True); a=im.size[1]/im.size[0]; sheet(flowers,fw,fw*a,(x,y,z+h*.82))
def cup(x,y,z): lathe([(.05,0),(.082,.006),(.086,.012),(.03,.012)],(x,y,z),plain('#f8efdc',.4,.4),24); lathe([(.026,0),(.046,.02),(.056,.062),(.049,.062)],(x,y,z+.012),plain('#fdf6e8',.4,.4),20); lathe([(.048,0),(.048,.003)],(x,y,z+.066),plain('#8a5a36',.8),20); tube([(x+.05,y,z+.062),(x+.082,y,z+.058),(x+.076,y,z+.032),(x+.042,y,z+.03)],.007,plain('#fdf6e8',.4,.4))
def candle(x,y,z,h=.14): lathe([(.035,0),(.035,.008),(.012,.02),(.012,.05),(.02,.055),(.014,.06),(.013,.06+h*.6),(.004,.062+h*.6)],(x,y,z),plain('#f5ead2',.6),12); lathe([(.002,0),(.011,.015),(.001,.045)],(x,y,z+.062+h*.6),plain('#ffd36a',.5,0,0,3),8)
def frame(x,y,z,w=.12,h=.15): box((w,.014,h),(x,y,z),BR(),.004,(-.16,0,0)); box((w*.72,.006,h*.76),(x,y-.012,z+h*.11),plain('#cfe0d8',.6),.001,(-.16,0,0))
def shade(x,y,z,r0,r1,h,mat,lit=1.0):
    n=28; prof=[(r0,0),(r0*.985,h*.06),(r0+(r1-r0)*.45-.012,h*.5),(r1,h*.94),(r1,h)]; o=lathe(prof,(x,y,z),mat,n); return o
def lampshade(col): return plain('#f6dfae',.9,.05,0,.16)
def throw(x,y,z,w,front,back,mat,t=.02):
    """a folded blanket laid over a rail: front drop, back drop"""
    pts=[(-.0,0)]; 
    prof=[(-.055,-front),(-.06,-front*.4),(-.045,.0),(0,.022),(.045,.0),(.06,-back)]
    out=prof+[(a*.62,b-(0 if i in(0,5) else .018)) for i,(a,b) in reversed(list(enumerate(prof)))]
    ext(out,w,(x,y,z),mat,.006,'yz')
    for i in range(int(w/.03)): box((.012,.006,.035),(x-w/2+.015+i*.03,y-.05,z-front-.033),plain('#e9d9b8',.9),.002)
