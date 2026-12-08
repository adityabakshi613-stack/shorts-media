# MPFB character builder: build(spec) -> (body, rig)
import bpy, os, math, mathutils, random
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
D='/home/claude/mpfb/data'
def _f(kind,name,ext):
    p=f'{D}/{kind}/{name}'
    for r,_,fs in os.walk(p):
        for f in fs:
            if f.endswith(ext): return os.path.join(r,f)
    raise FileNotFoundError(p)
def build(spec):
    m=TargetService.get_default_macro_info_dict()
    for k,v in spec.get('macro',{}).items(): m[k]=v
    b=HumanService.create_human(macro_detail_dict=m, scale=0.1)
    for t,v in spec.get('targets',{}).items():
        try: TargetService.set_target_value(b,t,v)
        except Exception as e: print('target fail',t,e)
    rig=HumanService.add_builtin_rig(b,'default')
    HumanService.set_character_skin(_f('skins',spec['skin'],'.mhmat'),b)
    for kind,name,typ in [('eyes','high-poly','Eyes'),('eyebrows',spec.get('brows','eyebrow001'),'Eyebrows'),('eyelashes','eyelashes01','Eyelashes')]+\
        ([('hair',spec['hair'],'Hair')] if spec.get('hair') else [])+[('clothes',c,'Clothes') for c in spec.get('clothes',[])]:
        HumanService.add_mhclo_asset(_f(kind,name,'.mhclo'),b,asset_type=typ,subdiv_levels=1)
    b.name=spec['name']; rig.name=spec['name']+'_rig'
    if spec.get('beard'): beard(b,spec['beard'])
    return b,rig
def beard(b,c):
    # particle beard on lower face; c=(color, length_m, density)
    col,ln,n=c
    me=b.data; bpy.context.view_layer.update()
    bg=b.vertex_groups['body'].index
    body=set(v.index for v in me.vertices if any(g.group==bg and g.weight>0.5 for g in v.groups))
    vs=[me.vertices[i].co for i in body]
    head=[v for v in vs if v.z>max(x.z for x in vs)*0.86]
    top=max(v.z for v in head); fy=min(v.y for v in head)  # MPFB faces -Y
    vg=b.vertex_groups.new(name='beard'); H=top-min(v.z for v in head)
    import math as _m
    for i in body:
        v=me.vertices[i]; z=(top-v.co.z)/max(H,1e-6); fr=(v.co.y-fy); ax=abs(v.co.x)
        if not (0.40<z<1.05 and fr<0.11 and ax<0.085): continue
        # jaw/chin full; cheeks fade upward; sideburns at the sides reach to ear level
        side=_m.smoothstep(0.045,0.07,ax) if hasattr(_m,'smoothstep') else min(1,max(0,(ax-0.045)/0.025))
        ztop=0.62-0.20*side                     # sideburn band starts higher at sides
        w=min(1,max(0,(z-ztop)/0.13))**1.5
        w*=min(1,max(0,(0.11-fr)/0.03))          # fade toward the back of the jaw
        w*=min(1,max(0,(1.05-z)/0.06))           # soft lower edge on neck
        if 0.69<z<0.75 and ax<0.026: w=0.1       # lips visible
        if z<0.62 and ax<0.045: w=0              # no hair on cheeks/nose
        if w>0.02: vg.add([i],w,'REPLACE')
    ps=b.modifiers.new('beard','PARTICLE_SYSTEM').particle_system; s=ps.settings
    s.type='HAIR'; s.count=n; s.child_type='INTERPOLATED'; s.rendered_child_count=6; s.child_percent=4; s.child_radius=0.003; s.clump_factor=0.35; s.clump_shape=-0.3
    s.root_radius=0.0016; s.tip_radius=0.0003; s.radius_scale=0.1
    s.roughness_1=0.0015; s.roughness_1_size=0.02; s.roughness_2=0.001; s.roughness_endpoint=0.002
    ps.vertex_group_density='beard'; ps.vertex_group_length='beard'
    s.normal_factor=1.0; s.brownian_factor=0.0; s.hair_length=ln
    mat=bpy.data.materials.new('beardhair'); nt=mat.node_tree; nt.nodes.clear()
    h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='MELANIN'
    h.inputs['Melanin'].default_value=col[0]; h.inputs['Melanin Redness'].default_value=col[1]; h.inputs['Roughness'].default_value=0.32
    try: h.inputs['Random Roughness'].default_value=0.3
    except: pass
    try: h.inputs['Random Color'].default_value=0.2
    except: pass
    o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0],o.inputs[0])
    b.data.materials.append(mat); s.material=len(b.data.materials)
def pose(rig,bones):
    # bones: {name:(x,y,z) degrees euler}
    for n,(x,y,z) in bones.items():
        pb=rig.pose.bones.get(n)
        if pb: pb.rotation_mode='XYZ'; pb.rotation_euler=(math.radians(x),math.radians(y),math.radians(z))
