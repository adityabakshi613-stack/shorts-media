import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d17/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d17/t/'; random.seed(71)
ar=O['ando_rig']; wr=O['wife_rig']; KX,AX=15,-20; BZ=0.93
def only(*keep):
    for r in (ar,wr):
        if r not in keep: hide(r)
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def vol(loc,r,d,f1,dens=5,scale=12,col=(0.95,0.95,0.95),rise=0.01):
    st=we.prim('cyl',loc,(1,1,1),seg=16,radius=r,depth=d,name='vol')
    sm=bpy.data.materials.new('vol'); nt=sm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv=nt.nodes.new('ShaderNodeVolumePrincipled'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=scale
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs['Vector'])
    gr=nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; nt.links.new(tc.outputs['Object'],gr.inputs[0])
    cr=nt.nodes.new('ShaderNodeMapRange'); cr.inputs[1].default_value=0.5; cr.inputs[2].default_value=0.8; nt.links.new(nz.outputs[0],cr.inputs[0])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(cr.outputs[0],mu.inputs[0]); nt.links.new(gr.outputs[0],mu.inputs[1])
    m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=dens; nt.links.new(mu.outputs[0],m2.inputs[0]); nt.links.new(m2.outputs[0],pv.inputs['Density'])
    pv.inputs['Color'].default_value=(*col,1); nt.links.new(pv.outputs[0],nt.nodes['Material Output'].inputs['Volume']); st.data.materials.append(sm)
    mp.inputs['Location'].keyframe_insert('default_value',frame=1); mp.inputs['Location'].default_value=(0,0,-rise*f1); mp.inputs['Location'].keyframe_insert('default_value',frame=f1)
    return st
def nblock(loc,name='nb'):
    m=bpy.data.materials.get('noodle') or we.imgmat('noodle',T+'noodle.png',0.55,box=True,scale=9)
    if not any(n.type=='BUMP' for n in m.node_tree.nodes):
        nt=m.node_tree; t=[n for n in nt.nodes if n.type=='TEX_IMAGE'][0]; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=0.9
        nt.links.new(t.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
    nb=we.prim('cube',loc,(0.06,0.06,0.025),m=m,bevel=0.012,name=name)
    d=nb.modifiers.new('d','DISPLACE'); tx=bpy.data.textures.new('nz','CLOUDS'); tx.noise_scale=0.01; d.texture=tx; d.strength=0.004
    nb.modifiers.new('sub','SUBSURF').levels=2; nb.modifiers.move(2,1) if len(nb.modifiers)>2 else None
    return nb
def bowl(loc):
    prof=[(0.0,0.0),(0.04,0.0),(0.06,0.015),(0.085,0.06),(0.088,0.07)]
    me=bpy.data.meshes.new('bowl'); me.from_pydata([(r,0,z) for r,z in prof],[(i,i+1) for i in range(len(prof)-1)],[])
    b=bpy.data.objects.new('bowl',me); we.link(b); sc=b.modifiers.new('sc','SCREW'); sc.steps=48; sc.render_steps=48; b.modifiers.new('so','SOLIDIFY').thickness=0.004; b.modifiers.new('sub','SUBSURF').levels=1
    me.materials.append(we.mat('porcelain',(0.92,0.9,0.86),0.15,coat=1.0)); b.location=loc
    soup=we.prim('cyl',(loc[0],loc[1],loc[2]+0.055),(1,1,1),m=we.mat('broth',(0.55,0.32,0.1),0.05,coat=1.0),seg=40,radius=0.08,depth=0.004)
    return b
# ---------------- shots ----------------
def shot_A():
    only()
    c=we.cam((0,0,0),(0,0,0),lens=28)
    camkeys(c,[(1,(-0.3,-5.5,1.4),(-0.3,1.5,1.2)),(65,(-0.55,-1.6,1.35),(-0.6,1.5,1.3))])
    return 65
def shot_B():
    only(ar); ar.location=(0.0,3.45,0); ar.rotation_euler=(0,0,0)
    for f in range(1,64,6): bone_pose(ar,f,{'upperarm01.L':(30,0,-34),'upperarm01.R':(30,0,34),'lowerarm01.L':(50+5*math.sin(f*0.3),0,0),'lowerarm01.R':(50+5*math.cos(f*0.3),0,0),'spine02':(14,0,0),'head':(24,0,3*math.sin(f*0.2))})
    nblock((0.0,2.85,BZ+0.03)); bowl((-0.35,2.85,BZ))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.2,fstop=2.8)
    camkeys(c,[(1,(0.65,1.3,1.45),(0,3.2,1.25)),(63,(0.4,1.65,1.4),(0,3.25,1.3))])
    return 63
def shot_C():
    only(ar); ar.location=(0.0,3.45,0); ar.rotation_euler=(0,0,0)
    bl=O['bulbL'].data
    for f,e in ((1,60),(12,20),(13,60),(30,15),(31,60),(44,25),(45,60)): bl.energy=e; bl.keyframe_insert('energy',frame=f)
    for k in range(18):
        b=bowl((-1.25+(k%9)*0.28,4.3,1.37+0.4*(k//9))); keyed(b,1,scl=0); keyed(b,3+k*2,scl=0); keyed(b,6+k*2,scl=1)
    bone_pose(ar,1,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(10,0,0)}); bone_pose(ar,54,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(-6,0,10),'spine02':(-4,0,0)})
    c=we.cam((0,0,0),(0,0,0),lens=26,dof=1.4,fstop=3.2)
    camkeys(c,[(1,(-1.0,1.6,1.6),(-0.4,3.2,1.5)),(54,(0.9,1.6,1.55),(0.3,3.2,1.45))])
    return 54
def shot_D1():
    only(wr); wr.location=(KX-0.05,1.45,0); wr.rotation_euler=(0,0,R(180))
    for f in range(1,33,4): bone_pose(wr,f,{'upperarm01.L':(25,0,-35),'upperarm01.R':(40,0,30),'lowerarm01.R':(55+8*math.sin(f*0.5),0,0),'head':(22,0,0),'spine02':(10,0,0)})
    for k in range(5): we.prim('sph',(KX-0.08+k*0.04,1.9+0.03*math.sin(k),0.995),(0.025,0.015,0.01),m=we.mat('tempura',(0.85,0.6,0.25),0.6,bump=(200,0.8)),seg=12,smooth=True)
    vol((KX,1.9,1.15),0.18,0.3,32,dens=2,rise=0.012)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.0,fstop=2.8)
    camkeys(c,[(1,(KX+0.9,1.0,1.45),(KX,1.75,1.1)),(32,(KX+0.75,1.15,1.4),(KX,1.75,1.1))])
    return 32
def shot_D2():
    only(); nb=nblock((KX,1.9,1.25),'drop'); keyed(nb,1,loc=(KX,1.9,1.25),rot=(10,0,0)); keyed(nb,8,loc=(KX,1.9,0.965),rot=(0,0,8))
    bub=we.mat('bub',(1,0.9,0.6),0.1,trans=0.8)
    for i in range(40):
        b=we.prim('sph',(0,0,0),(1,1,1),m=bub,seg=8,radius=random.uniform(0.003,0.007)); x=KX+random.uniform(-0.1,0.1); y=1.9+random.uniform(-0.1,0.1)
        keyed(b,1,scl=0,loc=(x,y,0.955)); keyed(b,8+random.randint(0,6),scl=0); keyed(b,12+random.randint(0,10),scl=1)
    vol((KX,1.9,1.12),0.15,0.2,31,dens=3,rise=0.012)
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.4,fstop=2.0)
    camkeys(c,[(1,(KX+0.22,1.6,1.2),(KX,1.9,0.96)),(31,(KX+0.18,1.66,1.16),(KX,1.9,0.96))])
    return 31
def shot_E1():
    only(); nb=nblock((0.0,2.85,BZ+0.03)); keyed(nb,1,rot=(0,0,0)); keyed(nb,31,rot=(0,0,40))
    c=we.cam((0,0,0),(0,0,0),lens=60,dof=0.3,fstop=2.0)
    camkeys(c,[(1,(0.12,2.55,BZ+0.16),(0,2.85,BZ+0.03)),(31,(0.05,2.6,BZ+0.12),(0,2.85,BZ+0.03))])
    return 31
def shot_E2():
    only(); b=bowl((0,2.85,BZ)); nb=nblock((0,2.85,BZ+0.04),'soft'); nb.scale=(1.1,1.1,0.9)
    keyed(nb,8,scl=(1.1,1.1,0.9)); keyed(nb,30,scl=(1.25,1.25,0.6))
    kt=we.prim('cyl',(0.2,2.8,BZ+0.35),(1,1,1),(0,-50,0),m=we.mat('kettle',(0.75,0.75,0.78),0.25,1.0),seg=24,radius=0.06,depth=0.14,smooth=True)
    st=we.prim('cyl',(0.1,2.83,BZ+0.2),(1,1,1),m=we.mat('water',(0.9,0.95,1),0.02,trans=1.0,ior=1.33),seg=12,radius=0.008,depth=0.22,name='stream')
    st.rotation_euler=(0,R(-18),0); keyed(st,1,scl=(1,1,0)); keyed(st,4,scl=(1,1,1)); keyed(st,24,scl=(1,1,1)); keyed(st,28,scl=(1,1,0))
    vol((0,2.85,BZ+0.18),0.1,0.25,33,dens=4,rise=0.012)
    c=we.cam((0,0,0),(0,0,0),lens=45,dof=0.45,fstop=2.4)
    camkeys(c,[(1,(-0.15,2.4,BZ+0.28),(0.02,2.85,BZ+0.08)),(33,(-0.05,2.42,BZ+0.24),(0.02,2.85,BZ+0.08))])
    return 33
def shot_F():
    only(); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.05,0.05,1)
    c=we.cam((0,0,0),(0,0,0),lens=24,dof=6,fstop=5.6)
    camkeys(c,[(1,(AX+0.55,-3,0.85),(AX+1.0,6,0.8)),(46,(AX+0.55,9,0.85),(AX+1.0,18,0.8))]); linear(c)
    return 46
def shot_G():
    only(ar); ar.location=(0.0,3.45,0); ar.rotation_euler=(0,0,0)
    bone_pose(ar,1,{'upperarm01.L':(30,0,-34),'upperarm01.R':(30,0,34),'lowerarm01.L':(55,0,0),'lowerarm01.R':(55,0,0),'spine02':(8,0,0),'head':(14,0,0)})
    bowl((0,2.85,BZ)); vol((0,2.85,BZ+0.18),0.1,0.25,41,dens=4,rise=0.012)
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=1.1,fstop=2.8)
    camkeys(c,[(1,(-0.5,1.45,1.35),(0,3.1,1.2)),(41,(-0.3,1.75,1.3),(0,3.15,1.22))])
    return 41
N={'A':shot_A,'B':shot_B,'C':shot_C,'D1':shot_D1,'D2':shot_D2,'E1':shot_E1,'E2':shot_E2,'F':shot_F,'G':shot_G}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d17/{OUT}/{SH}',SH)
print('DONE',SH,N)
