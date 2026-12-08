import bpy, math, mathutils, os, sys
V=mathutils.Vector
def clean():
    bpy.ops.wm.read_homefile(use_empty=True)
    import addon_utils; addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
def setup(w=540,h=960,spp=16,fps=12,world=(0.02,0.02,0.025),strength=1.0,hdri=None,hdri_str=0.6,hdri_rot=0):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles
    c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=6; c.volume_bounces=1
    c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=1.0
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.fps=fps
    s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.render.use_persistent_data=True
    wd=bpy.data.worlds.new('w'); s.world=wd; nt=wd.node_tree; bg=nt.nodes['Background']
    if hdri:
        e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(hdri)
        m=nt.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value[2]=math.radians(hdri_rot)
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],m.inputs[0]); nt.links.new(m.outputs[0],e.inputs[0])
        nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=hdri_str
    else:
        bg.inputs[0].default_value=(*world,1); bg.inputs[1].default_value=strength
    return s
def cam(loc,tgt,lens=35,dof=None,fstop=2.8,name='cam'):
    cd=bpy.data.cameras.new(name); cd.lens=lens; cd.sensor_fit='HORIZONTAL'; cd.sensor_width=24
    o=bpy.data.objects.new(name,cd); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o
    o.location=loc; look(o,tgt)
    if dof: cd.dof.use_dof=True; cd.dof.focus_distance=dof; cd.dof.aperture_fstop=fstop
    return o
def look(o,tgt):
    d=V(tgt)-V(o.location); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
def area(loc,tgt,power=200,size=1.0,color=(1,1,1),name='L',shape='RECTANGLE',sy=None,cam_vis=False):
    ld=bpy.data.lights.new(name,'AREA'); ld.energy=power; ld.size=size; ld.color=color; ld.shape=shape
    if sy: ld.size_y=sy
    o=bpy.data.objects.new(name,ld); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,tgt); return o
def point(loc,power=50,color=(1,1,1),r=0.05,name='P'):
    ld=bpy.data.lights.new(name,'POINT'); ld.energy=power; ld.color=color; ld.shadow_soft_size=r
    o=bpy.data.objects.new(name,ld); bpy.context.scene.collection.objects.link(o); o.location=loc; return o
def spot(loc,tgt,power=500,angle=40,blend=0.5,color=(1,1,1),r=0.05,name='S'):
    ld=bpy.data.lights.new(name,'SPOT'); ld.energy=power; ld.color=color; ld.spot_size=math.radians(angle); ld.spot_blend=blend; ld.shadow_soft_size=r
    o=bpy.data.objects.new(name,ld); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,tgt); return o
def mat(name,col=(0.8,0.8,0.8),rough=0.5,metal=0.0,emit=None,es=0,trans=0,ior=1.45,alpha=1,coat=0,sss=0,bump=None):
    m=bpy.data.materials.new(name); p=m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value=(*col,1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    p.inputs['Transmission Weight'].default_value=trans; p.inputs['IOR'].default_value=ior; p.inputs['Alpha'].default_value=alpha
    p.inputs['Coat Weight'].default_value=coat
    if sss: p.inputs['Subsurface Weight'].default_value=sss
    if emit: p.inputs['Emission Color'].default_value=(*emit,1); p.inputs['Emission Strength'].default_value=es
    if bump:
        nt=m.node_tree; n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bump[0]; n.inputs['Detail'].default_value=8
        b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump[1]; nt.links.new(n.outputs[0],b.inputs['Height']); nt.links.new(b.outputs[0],p.inputs['Normal'])
    return m
def imgmat(name,path,rough=0.5,emit=0,alpha=False,box=False,scale=1.0,gen=False):
    m=bpy.data.materials.new(name); nt=m.node_tree; p=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(path)
    if box:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,scale,scale)
        nt.links.new(tc.outputs['Generated' if gen else 'Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); t.projection='BOX'; t.projection_blend=0.2
    nt.links.new(t.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rough
    if alpha: nt.links.new(t.outputs['Alpha'],p.inputs['Alpha'])
    if emit: nt.links.new(t.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=emit
    return m
def link(o): bpy.context.scene.collection.objects.link(o); return o
def prim(kind,loc=(0,0,0),scale=(1,1,1),rot=(0,0,0),m=None,name=None,bevel=0,seg=None,smooth=False,**kw):
    f={'cube':bpy.ops.mesh.primitive_cube_add,'cyl':bpy.ops.mesh.primitive_cylinder_add,'sph':bpy.ops.mesh.primitive_uv_sphere_add,
       'plane':bpy.ops.mesh.primitive_plane_add,'cone':bpy.ops.mesh.primitive_cone_add,'torus':bpy.ops.mesh.primitive_torus_add}[kind]
    if seg and kind in('cyl','cone'): kw['vertices']=seg
    if seg and kind=='sph': kw['segments']=seg; kw['ring_count']=seg//2
    f(location=loc,rotation=[math.radians(a) for a in rot],**kw); o=bpy.context.object; o.scale=scale
    if tuple(scale)!=(1,1,1): bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if name: o.name=name
    if m: o.data.materials.append(m)
    if bevel:
        b=o.modifiers.new('bv','BEVEL'); b.width=bevel; b.segments=3; b.limit_method='ANGLE'
    if smooth: bpy.ops.object.shade_smooth()
    return o
def key(o,attr,frame,val):
    setattr(o,attr,val); o.keyframe_insert(attr,frame=frame)
def ease_all(kind='BEZIER'):
    for a in bpy.data.actions:
        try:
            for fc in a.fcurves:
                for k in fc.keyframe_points: k.interpolation=kind
        except Exception: pass
def render_frames(frames,outdir,prefix='f'):
    s=bpy.context.scene; os.makedirs(outdir,exist_ok=True)
    for f in frames:
        p=f'{outdir}/{prefix}_{f:04d}.jpg'
        if os.path.exists(p): continue
        s.frame_set(f); s.render.filepath=p; bpy.ops.render.render(write_still=True)
def text(body,loc,size=0.2,m=None,extrude=0.01,font=None,rot=(90,0,0),align='CENTER',bevel=0.002):
    c=bpy.data.curves.new('t','FONT'); c.body=body; c.size=size; c.extrude=extrude; c.align_x=align; c.bevel_depth=bevel
    if font: c.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new('t',c); link(o); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]
    if m: c.materials.append(m)
    return o
import json, urllib.request
_op=urllib.request.build_opener(); _op.addheaders=[('User-Agent','Mozilla/5.0 WEstudio')]; urllib.request.install_opener(_op)
CACHE=os.environ.get('PH_CACHE','/home/claude/assets')
def _get(url,p):
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p),exist_ok=True); urllib.request.urlretrieve(url,p)
    return p
def ph(name,res='1k',loc=(0,0,0),rot=(0,0,0),scale=1.0):
    """Poly Haven model -> empty parent holding all imported objects"""
    d=f'{CACHE}/{name}'; g=f'{d}/{name}.gltf'
    if not os.path.exists(g):
        info=json.load(urllib.request.urlopen(f'https://api.polyhaven.com/files/{name}'))
        gl=info['gltf'][res]['gltf']; _get(gl['url'],g)
        for rel,v in gl['include'].items(): _get(v['url'],f'{d}/{rel}')
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g)
    new=[o for o in bpy.data.objects if o not in before]
    e=bpy.data.objects.new(name,None); link(e)
    for o in new:
        if o.parent is None: o.parent=e
    e.location=loc; e.rotation_euler=[math.radians(a) for a in rot]; e.scale=(scale,)*3
    return e
def phdri(name,res='2k'):
    p=f'{CACHE}/hdri/{name}_{res}.hdr'
    return _get(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/{res}/{name}_{res}.hdr',p)
def phtex(name,res='1k'):
    """Poly Haven texture set -> dict of map paths (diff, rough, nor_gl, disp)"""
    info=json.load(urllib.request.urlopen(f'https://api.polyhaven.com/files/{name}')); out={}
    for k,m in [('Diffuse','diff'),('Rough','rough'),('nor_gl','nor'),('Displacement','disp'),('arm','arm')]:
        if k in info and res in info[k]:
            f=info[k][res].get('jpg') or info[k][res].get('png'); out[m]=_get(f['url'],f'{CACHE}/tex/{name}_{m}_{res}.jpg')
    return out
def pbr(name,texname,scale=1.0,res='1k',tint=None,rough_mul=1.0,box=True):
    t=phtex(texname,res); m=bpy.data.materials.new(name); nt=m.node_tree; p=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3
    nt.links.new(tc.outputs['Object' if box else 'UV'],mp.inputs[0])
    def tex(path,non_color=False):
        n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(path)
        if non_color: n.image.colorspace_settings.name='Non-Color'
        if box: n.projection='BOX'; n.projection_blend=0.25
        nt.links.new(mp.outputs[0],n.inputs[0]); return n
    if 'diff' in t:
        d=tex(t['diff'])
        if tint:
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
            nt.links.new(d.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*tint,1); nt.links.new(mx.outputs[2],p.inputs['Base Color'])
        else: nt.links.new(d.outputs[0],p.inputs['Base Color'])
    if 'rough' in t:
        r=tex(t['rough'],True); mm=nt.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=rough_mul
        nt.links.new(r.outputs[0],mm.inputs[0]); nt.links.new(mm.outputs[0],p.inputs['Roughness'])
    if 'nor' in t:
        n=tex(t['nor'],True); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(n.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],p.inputs['Normal'])
    return m
