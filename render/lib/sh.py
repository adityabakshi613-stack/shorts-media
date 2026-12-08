import bpy,sys,math,random,os
sys.path.insert(0,'/home/claude/lib')
from mathutils import Vector as V, Euler
import we
R=math.radians
O=bpy.data.objects
def obj(n): return O[n]
def hide(o,flag=True):
    for c in [o]+list(o.children_recursive): c.hide_render=flag; c.hide_viewport=flag
def bone_pose(rig,f,d):
    for n,(x,y,z) in d.items():
        pb=rig.pose.bones[n]; pb.rotation_mode='XYZ'; pb.rotation_euler=(R(x),R(y),R(z)); pb.keyframe_insert('rotation_euler',frame=f)
def attach(o,rig,bone,off=(0,0,0),rot=(0,0,0)):
    c=o.constraints.new('CHILD_OF'); c.target=rig; c.subtarget=bone
    bpy.context.view_layer.update(); c.inverse_matrix=(rig.matrix_world@rig.pose.bones[bone].matrix).inverted()
    o.location=V(o.location)+V(off); o.rotation_euler=[R(a) for a in rot]
def camkeys(c,keys):
    prev=None
    for f,loc,tgt in keys:
        c.location=loc; we.look(c,tgt)
        if prev is not None: e=c.rotation_euler.copy(); e.make_compatible(prev); c.rotation_euler=e  # avoid 360-degree spins across +-180
        prev=c.rotation_euler.copy(); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
def fcs(a):
    if hasattr(a,'fcurves'): return list(a.fcurves)
    out=[]
    for l in a.layers:
        for st in l.strips:
            for cb in st.channelbags: out+=list(cb.fcurves)
    return out
def linear(idb):
    for fc in fcs(idb.animation_data.action):
        for k in fc.keyframe_points: k.interpolation='LINEAR'
def flat_ease():
    for o in bpy.data.objects:
        ad=o.animation_data
        if ad and ad.action:
            for fc in getattr(ad.action,'fcurves',[]):
                for k in fc.keyframe_points: k.interpolation='BEZIER'; k.easing='AUTO'
def lathe(name,prof,m,seg=48,**kw):
    me=bpy.data.meshes.new(name); vs=[(r,0,z) for r,z in prof]; me.from_pydata(vs,[(i,i+1) for i in range(len(vs)-1)],[])
    o=bpy.data.objects.new(name,me); we.link(o); sc=o.modifiers.new('sc','SCREW'); sc.steps=seg; sc.render_steps=seg; sc.use_merge_vertices=True
    sl=o.modifiers.new('sol','SOLIDIFY'); sl.thickness=kw.get('thick',0.002); o.modifiers.new('sub','SUBSURF').levels=1
    me.materials.append(m)
    bpy.context.view_layer.objects.active=o; o.select_set(True)
    for md in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=md.name)
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    for pl in o.data.polygons: pl.use_smooth=True
    o.select_set(False)
    return o
def coin(loc,rot=(0,0,0),silver=False,r=0.014):
    m=we.mat('silver' if silver else 'gold',(0.5,0.5,0.52) if silver else (0.72,0.42,0.1),0.42,1.0,bump=(140,0.6))
    c=we.prim('cyl',loc,(1,1,1),rot,m=m,seg=40,radius=r,depth=0.002,bevel=0.0005,smooth=True); return c
def paper(name,img,w,h,loc,rot=(0,0,0)):
    o=we.prim('plane',loc,(w/2,h/2,1),rot,m=we.imgmat(name,img,0.75,alpha=True),name=name)
    o.data.materials[0].blend_method='HASHED' if hasattr(o.data.materials[0],'blend_method') else None
    return o
def hdri(name,strength=1.0,rot=0):
    s=bpy.context.scene; nt=s.world.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(we.phdri(name))
    mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],e.inputs[0]); mp.inputs['Rotation'].default_value[2]=R(rot)
    bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=strength
