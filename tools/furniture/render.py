"""blender -b --factory-startup -t 5 -P render.py -- OUT theme types(or all) views"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, math, json, time
import lib, models
from mathutils import Vector
out,theme,types,views=sys.argv[sys.argv.index('--')+1:][:4]; os.makedirs(out,exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='GPU'; P=bpy.context.preferences.addons['cycles'].preferences; P.compute_device_type='METAL'; P.get_devices(); [setattr(d,'use',d.type=='METAL') for d in P.devices]; print('DONE devices',[(d.name,d.use) for d in P.devices]); S.render.film_transparent=True; S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.use_persistent_data=True
S.cycles.max_bounces=4; S.cycles.diffuse_bounces=2; S.cycles.transparent_max_bounces=12; S.cycles.use_denoising=True
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.93,.87,.86,1); w.node_tree.nodes['Background'].inputs[1].default_value=.5
def sun(e,col,az,el,ang):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=col; l.angle=ang; o=bpy.data.objects.new('s',l); S.collection.objects.link(o); d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
sun(2.9,(1,.89,.72),-.6,1.02,.3); sun(.5,(.8,.84,1),1.1,.35,.6)
EL=math.radians(20); cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co; co.rotation_euler=(math.pi/2-EL,0,0)
PX=120; SS=3; PAD=.45
idm=bpy.data.materials.new('id'); idm.use_nodes=True; nt=idm.node_tree; nt.nodes.clear(); g=nt.nodes.new('ShaderNodeNewGeometry'); oi=nt.nodes.new('ShaderNodeObjectInfo'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cb=nt.nodes.new('ShaderNodeCombineColor'); em=nt.nodes.new('ShaderNodeEmission'); mo=nt.nodes.new('ShaderNodeOutputMaterial'); 
def half(i,j):
    m=nt.nodes.new('ShaderNodeMath'); m.operation='MULTIPLY_ADD'; m.inputs[1].default_value=.5; m.inputs[2].default_value=.5; nt.links.new(sp.outputs[i],m.inputs[0]); nt.links.new(m.outputs[0],cb.inputs[j])
nt.links.new(g.outputs['Normal'],sp.inputs[0]); half(0,0); half(2,1); nt.links.new(oi.outputs['Random'],cb.inputs[2]); nt.links.new(cb.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],mo.inputs[0])
pl=bpy.data.meshes.new('f'); pl.from_pydata([(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[],[(0,1,2,3)]); fl=bpy.data.objects.new('f',pl); S.collection.objects.link(fl); fl.is_shadow_catcher=True; fl.hide_render=True
AZ={f'r{k}':math.radians({2:64,6:296}.get(k,45*k)) for k in range(8)}      # full circle; the two side views stay a little open, dead side-on reads as a board
meta={}
names=list(models.MODELS) if types=='all' else types.split(',')
for n in names:
    t0=time.time(); lib.THEME=theme; root=bpy.data.objects.new('root',None); S.collection.objects.link(root); lib.ROOT=root; before=set(bpy.data.objects); models.MODELS[n](); objs=[o for o in bpy.data.objects if o not in before]
    for v in (['r0'] if n in models.WALL else views.split(',')):
        root.rotation_euler=(0,0,AZ[v]); bpy.context.view_layer.update(); 
        for o in objs:
            if o.get('face')==1: o.rotation_euler=(0,0,-AZ[v])
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); X=[];Y=[]; ce,se=math.cos(EL),math.sin(EL)
        for o in objs:
            e=o.evaluated_get(dg)
            for c in e.bound_box: p=o.matrix_world@Vector(c); X.append(p.x); Y.append(p.z*ce+p.y*se)
        x0,x1,y0,y1=min(X)-PAD*.5,max(X)+PAD,min(Y)-PAD*.5,max(Y)+PAD*.2; gw,gh=math.ceil((x1-x0)*PX),math.ceil((y1-y0)*PX); cx,cy=x0+gw/PX/2,y0+gh/PX/2
        co.location=Vector((cx,0,0))+Vector((0,se,ce))*cy+Vector((0,-ce,se))*8; cam.ortho_scale=max(gw,gh)/PX; cam.clip_end=40
        k=f'{theme}_{n}_{v}'; S.render.resolution_x,S.render.resolution_y=gw*SS,gh*SS; S.render.resolution_percentage=100
        S.cycles.samples=16; S.cycles.pixel_filter_type='BLACKMAN_HARRIS'; S.render.filepath=f'{out}/{k}_c.png'; bpy.ops.render.render(write_still=True)
        # ids: the flower pictures are left out, they carry their own lines
        fc=[o for o in objs if o.get('face')]; [setattr(o,'hide_render',True) for o in fc]; bpy.context.view_layer.material_override=idm; S.cycles.samples=1; S.cycles.use_denoising=False; S.cycles.pixel_filter_type='BOX'; S.cycles.filter_width=.01; S.view_settings.view_transform='Raw'; S.render.filepath=f'{out}/{k}_i.png'; bpy.ops.render.render(write_still=True)
        bpy.context.view_layer.material_override=None; S.view_settings.view_transform='Standard'; S.cycles.use_denoising=True; S.cycles.filter_width=1.5; [setattr(o,'hide_render',False) for o in fc]
        if n not in models.WALL:
            fl.hide_render=False; [setattr(o,'visible_camera',False) for o in objs]; S.render.resolution_x,S.render.resolution_y=gw,gh; S.cycles.samples=24; S.render.filepath=f'{out}/{k}_s.png'; bpy.ops.render.render(write_still=True); fl.hide_render=True; [setattr(o,'visible_camera',True) for o in objs]; print('DONE  view',k,round(time.time()-t0,1),flush=True)
        meta[k]=dict(w=gw,h=gh,cx=(0-x0)*PX,cy=gh-(0-y0)*PX)
    for o in objs+[root]: bpy.data.objects.remove(o)
    print('DONE',n,round(time.time()-t0,1),flush=True)
f=f'{out}/meta_{theme}_{names[0]}.json'; json.dump(meta,open(f,'w'))
