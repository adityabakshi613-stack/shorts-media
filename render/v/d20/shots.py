import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d20/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d20/t/'; random.seed(21); OX,CX=80,-80
dr=O['tino_rig']; ir=O['insp_rig']
def only(*keep):
    for r in (dr,ir):
        if r not in keep: hide(r)
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def dusk(st=0.45):
    s.world=bpy.data.worlds['dusk']; s.world.node_tree.nodes['Background'].inputs[1].default_value=st*0.3
    bpy.data.materials['tankpaint'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.5,0.49,0.45,1)
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=0.5; sun.color=(1,0.6,0.35); so=bpy.data.objects.new('sun',sun); we.link(so); so.rotation_euler=(R(86),0,R(250))
def cash(loc,n=12):
    m=bpy.data.materials.get('bill') or we.mat('bill',(0.45,0.55,0.4),0.7,bump=(150,0.1))
    out=[]
    for k in range(n): out.append(we.prim('cube',(loc[0],loc[1],loc[2]+k*0.012),(0.078,0.034,0.005),(0,0,random.uniform(-6,6)),m=m))
    return out
def dipstick(loc):
    g=bpy.data.objects.new('dip',None); we.link(g); g.location=loc
    rod=we.prim('cyl',(0,0,0.9),(1,1,1),m=we.mat('rod',(0.7,0.7,0.72),0.25,1.0),seg=12,radius=0.012,depth=1.8); rod.parent=g
    tip=we.prim('cyl',(0,0,0.12),(1,1,1),m=bpy.data.materials['goldoil'],seg=12,radius=0.0135,depth=0.24); tip.parent=g
    return g
# ---------------- shots ----------------
def shot_A():
    only(); dusk(0.15)
    c=we.cam((0,0,0),(0,0,0),lens=24)
    camkeys(c,[(1,(18,-30,6),(0,5,4)),(53,(12,-22,14),(-2,6,4))])
    return 53
def shot_B1():
    only(dr); dr.location=(OX,2.4,0); dr.rotation_euler=(0,0,0)
    for f in range(1,38,6): bone_pose(dr,f,{'upperarm01.L':(30,0,-36),'upperarm01.R':(30,0,36),'lowerarm01.L':(40,0,0),'lowerarm01.R':(40+8*math.sin(f*0.4),0,0),'head':(6,0,8*math.sin(f*0.2)),'spine02':(-4,0,0)})
    cash((OX+0.3,1.7,0.79),14); cash((OX+0.5,1.75,0.79),10)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.4,fstop=2.8)
    camkeys(c,[(1,(OX+0.8,0.4,1.45),(OX,2.2,1.2)),(37,(OX+0.55,0.6,1.42),(OX,2.2,1.25))])
    return 37
def shot_B2():
    only(); dusk(0.15)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(-22,-12,2),(-5,6,6)),(37,(-16,-14,2.4),(0,6,6))])
    return 37
def shot_C1():
    only(); st=cash((OX,1.7,0.79),24)
    for k,b in enumerate(st):
        p0=tuple(b.location); keyed(b,1,loc=(p0[0]+0.9,p0[1],p0[2])); keyed(b,3+k//3,loc=(p0[0]+0.9,p0[1],p0[2])); keyed(b,9+k//3,loc=p0)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(OX+0.3,1.15,1.3),(OX,1.7,0.82)),(29,(OX+0.15,1.2,1.25),(OX,1.7,0.82))])
    return 29
def shot_C2():
    only(ir); dusk(0.15); ir.location=(-15+1.0,-5-2.2,8.3); ir.rotation_euler=(0,0,R(10))
    for f in range(1,32,5): bone_pose(ir,f,{'upperarm01.L':(55,0,-20),'upperarm01.R':(55,0,20),'lowerarm01.L':(30,0,0),'lowerarm01.R':(30,0,0),'spine02':(12,0,0),'head':(30,0,0)})
    d=dipstick((-15+1.05,-5-1.7,8.3)); keyed(d,1,loc=(-15+1.05,-5-1.7,6.6)); keyed(d,16,loc=(-15+1.05,-5-1.7,8.6)); keyed(d,31,loc=(-15+1.05,-5-1.7,8.9))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=2.2,fstop=2.8)
    camkeys(c,[(1,(-11.5,-9.8,9.6),(-14,-6.5,9.1)),(31,(-12,-10.2,9.4),(-14,-6.6,9.2))])
    return 31
def shot_D():
    only(); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.01,0.01,0.015,1)
    o=O['oillayer']; keyed(o,1,scl=(1,1,0.01)); keyed(o,8,scl=(1,1,1))
    w=O['water']; wm=w.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; w.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(0.1,0.4,0.8,1)
    wm.default_value=0; wm.keyframe_insert('default_value',frame=14); wm.default_value=0.6; wm.keyframe_insert('default_value',frame=22)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(CX+3.2,-4.0,5.8),(CX,0,2.2)),(41,(CX+2.4,-4.2,3.6),(CX,0,1.9))])
    return 41
def shot_E1():
    only(); dusk(0.15)
    for k in range(10):
        L=O[f'yard{k}'].data; L.keyframe_insert('energy',frame=4+k*2); L.energy=0; L.keyframe_insert('energy',frame=5+k*2)
        for fc in fcs(L.animation_data.action):
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    c=we.cam((0,0,0),(0,0,0),lens=26)
    camkeys(c,[(1,(-2,-26,3),(-2,3,5)),(43,(-2,-21,2.4),(-2,3,5))])
    return 43
def shot_E2():
    only(); np=we.prim('plane',(OX,1.75,0.795),(0.13,0.175,1),(0,0,-8),m=we.imgmat('paper',T+'paper.png',0.75))
    keyed(np,1,loc=(OX,1.75,1.25),rot=(60,0,200),scl=0.3); keyed(np,14,loc=(OX,1.75,0.795),rot=(0,0,-8),scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(OX+0.05,1.25,1.3),(OX,1.75,0.8)),(45,(OX+0.03,1.35,1.18),(OX,1.75,0.8))])
    return 45
def shot_F():
    only(); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.01,0.01,0.015,1)
    d=dipstick((CX+0.4,0,0.2)); d.scale=(1.6,1.6,1.9); keyed(d,1,loc=(CX+0.4,0,3.8)); keyed(d,24,loc=(CX+0.4,0,0.25))
    wm=O['water'].data.materials[0].node_tree.nodes['Principled BSDF']; wm.inputs['Emission Color'].default_value=(0.1,0.4,0.8,1); wm.inputs['Emission Strength'].default_value=0.6
    rm=bpy.data.materials['rod'].node_tree.nodes['Principled BSDF']; rm.inputs['Base Color'].default_value=(0.55,0.65,0.75,1)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(CX+2.4,-4.2,2.6),(CX+0.3,0,1.8)),(31,(CX+1.8,-3.6,1.4),(CX+0.3,0,1.0))])
    return 31
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d20/{OUT}/{SH}',SH)
print('DONE',SH,N)
