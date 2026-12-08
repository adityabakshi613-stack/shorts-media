import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d15/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d15/t/'; random.seed(51)
fr=O['fer_rig']; er=O['enz_rig']; GX,OX,DX,SX,RX=12,24,36,48,-30
def only(*keep):
    for r in (fr,er):
        if r not in keep: hide(r)
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def night():
    w=s.world.node_tree.nodes['Background']; w.inputs[0].default_value=(0.01,0.014,0.03,1); w.inputs[1].default_value=1.0
    pole=we.mat('pole',(0.2,0.2,0.22),0.4,0.8); bulb=we.mat('slb',(1,1,1),0.3,emit=(1,0.75,0.45),es=40)
    for y in range(-30,31,10):
        for sx in (-1,1):
            x=RX+sx*3.2; we.prim('cyl',(x,y,2.6),(1,1,1),m=pole,seg=10,radius=0.05,depth=5.2); we.prim('cube',(x-sx*0.5,y,5.2),(0.5,0.04,0.04),m=pole)
            we.prim('sph',(x-sx*0.9,y,5.12),(1,1,1),m=bulb,seg=12,radius=0.08); we.spot((x-sx*0.9,y,5.0),(x-sx*1.6,y,0),power=1400,angle=95,blend=0.7,color=(1,0.75,0.45),r=0.08,name='street')
    rd=bpy.data.materials.get('asphalt')
    if rd: rd.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=0.6
def drive(car,y0,y1,f0,f1,x=None):
    keyed(car,f0,loc=(car.location.x if x is None else x,y0,0)); keyed(car,f1,loc=(car.location.x if x is None else x,y1,0)); linear(car)
    for c in car.children:
        if c.name.endswith(tuple('0123456789')) or True: pass
def car_lights(car,on=True):
    for n in ('hl','tl'):
        m=bpy.data.materials.get(car.name+'_'+n)
        if m: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(14 if n=='hl' else 5) if on else 0
    for dy in (-0.55,0.55):
        L=we.spot((0,0,0),(0,0,0),power=300,angle=40,blend=0.5,color=(1,0.93,0.8),r=0.04,name=car.name+'_beam'); L.parent=car; L.location=(-2.3,dy,0.6); L.rotation_euler=(0,R(-95),0)
def clutch(loc,big=1.0,dusty=False):
    g=bpy.data.objects.new('clutch',None); we.link(g)
    met=we.mat('cl_met',(0.55,0.56,0.58),0.35,1.0,bump=(200,0.15)); fric=we.mat('cl_fric'+('d' if dusty else ''),(0.22,0.17,0.13) if not dusty else (0.3,0.22,0.14),0.85,bump=(400,0.5))
    a=we.prim('cyl',(0,0,0),(1,1,1),m=met,seg=64,radius=0.12*big,depth=0.006,smooth=True); a.parent=g
    for z in (-0.005,0.005): r=we.prim('cyl',(0,0,z),(1,1,1),m=fric,seg=64,radius=0.115*big,depth=0.004); r.parent=g
    hb=we.prim('cyl',(0,0,0.006),(1,1,1),m=met,seg=32,radius=0.035*big,depth=0.025,smooth=True); hb.parent=g
    sp=we.mat('cl_spline',(0.05,0.05,0.05),0.4,0.8); hole=we.prim('cyl',(0,0,0.012),(1,1,1),m=sp,seg=20,radius=0.015*big,depth=0.03); hole.parent=g
    for k in range(6):
        aa=k*math.pi/3; sp2=we.prim('cyl',(0,0,0),(1,1,1),(0,90,math.degrees(aa)),m=we.mat('spring',(0.15,0.15,0.17),0.3,1.0),seg=12,radius=0.008*big,depth=0.03*big); sp2.parent=g; sp2.location=(math.cos(aa)*0.06*big,math.sin(aa)*0.06*big,0.01)
    for k in range(18):
        aa=k*math.pi/9; rv=we.prim('cyl',(0,0,0),(1,1,1),m=met,seg=8,radius=0.004*big,depth=0.016); rv.parent=g; rv.location=(math.cos(aa)*0.1*big,math.sin(aa)*0.1*big,0)
    g.location=loc; return g
def smoke(loc,f0,f1,dens=3.0):
    st=we.prim('cyl',loc,(1,1,1),seg=24,radius=0.5,depth=1.2,name='smoke')
    sm=bpy.data.materials.new('smoke'); nt=sm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv=nt.nodes.new('ShaderNodeVolumePrincipled'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; nz.inputs['Detail'].default_value=4
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs['Vector'])
    gr=nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; nt.links.new(tc.outputs['Object'],gr.inputs[0])
    cr=nt.nodes.new('ShaderNodeMapRange'); cr.inputs[1].default_value=0.45; cr.inputs[2].default_value=0.75; nt.links.new(nz.outputs[0],cr.inputs[0])
    mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; nt.links.new(cr.outputs[0],mu.inputs[0]); nt.links.new(gr.outputs[0],mu.inputs[1])
    m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; nt.links.new(mu.outputs[0],m2.inputs[0]); nt.links.new(m2.outputs[0],pv.inputs['Density'])
    pv.inputs['Color'].default_value=(0.75,0.75,0.78,1); nt.links.new(pv.outputs[0],nt.nodes['Material Output'].inputs['Volume']); st.data.materials.append(sm)
    m2.inputs[1].default_value=0; m2.inputs[1].keyframe_insert('default_value',frame=f0); m2.inputs[1].default_value=dens; m2.inputs[1].keyframe_insert('default_value',frame=f0+10)
    mp.inputs['Location'].default_value=(0,0,0); mp.inputs['Location'].keyframe_insert('default_value',frame=f0); mp.inputs['Location'].default_value=(0,0,-0.03*(f1-f0)); mp.inputs['Location'].keyframe_insert('default_value',frame=f1)
    return st
# ---------------- shots ----------------
def shot_A():
    only()
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=3,fstop=3.5)
    camkeys(c,[(1,(0.4,-1.6,0.9),(-1.6,0.5,0.9)),(40,(0.9,-2.8,2.4),(-1.0,4,0.8))])
    return 40
def shot_B1():
    only(fr); fr.location=(0.4,2.0,0); fr.rotation_euler=(0,0,R(-30))
    for f in range(1,44,6): bone_pose(fr,f,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(4,0,-14+f*0.6),'spine02':(-3,0,0)})
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=2.2,fstop=2.8)
    camkeys(c,[(1,(1.6,-0.6,1.55),(0.2,2.2,1.4)),(43,(1.25,-0.15,1.5),(0.3,2.2,1.45))])
    return 43
def shot_B2():
    only(); night(); rc=O['red']; car_lights(rc); drive(rc,-24,6,1,45)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    for f in (1,45):
        y=-24+(f-1)/44*30; c.location=(RX+3.2,y-3.0,0.7); we.look(c,(RX-1.0,y,0.5)); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
    linear(c); we.area((RX+6,0,8),(RX,0,0),power=200,size=8,color=(0.4,0.5,1),name='moonr')
    return 45
def shot_C1():
    only(); night(); rc=O['red']; car_lights(rc); keyed(rc,1,loc=(RX-1.0,6,0)); keyed(rc,12,loc=(RX-1.0,8.5,0))
    m=bpy.data.materials['red_tl']; p=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; p.default_value=3; p.keyframe_insert('default_value',frame=8); p.default_value=12; p.keyframe_insert('default_value',frame=12)
    smoke((RX-1.0,8.2,0.5),8,35,dens=2.5)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=5,fstop=4)
    camkeys(c,[(1,(RX+2.2,14,0.9),(RX-1.0,8.5,0.5)),(35,(RX+1.8,12.8,0.8),(RX-1.0,8.5,0.5))])
    we.area((RX+3,10,5),(RX,8,0),power=200,size=5,color=(0.4,0.5,1),name='moonc')
    return 35
def shot_C2():
    only(); a=clutch((GX-0.25,1.55,0.95)); b=clutch((GX+0.27,1.6,0.95),big=1.0,dusty=True)
    for o,d in ((a,1),(b,-1)): keyed(o,1,rot=(0,0,0)); keyed(o,43,rot=(0,0,d*25))
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=0.9,fstop=4)
    camkeys(c,[(1,(GX-0.12,0.95,1.75),(GX,1.58,0.95)),(43,(GX+0.12,1.02,1.68),(GX,1.58,0.95))])
    return 43
def office(f1,close=False):
    only(fr,er); fr.location=(OX-0.2,1.25,0); fr.rotation_euler=(0,0,R(180)); er.location=(OX,2.95,0)
    for f in range(1,f1+1,4):
        t=f/f1
        bone_pose(er,f,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(6,0,(16*math.sin(f*0.55) if (close and f>6) else 0)),'spine02':(-4,0,0)})
        bone_pose(fr,f,{'upperarm01.L':(28,0,-36),'upperarm01.R':(10,0,40),'lowerarm01.L':(40,0,0),'head':(-4,0,0)})
def shot_D1():
    office(34); c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.8,fstop=2.8)
    camkeys(c,[(1,(OX+0.65,0.35,1.6),(OX,2.9,1.45)),(34,(OX+0.45,0.6,1.58),(OX,2.9,1.5))])
    return 34
def shot_D2():
    office(35,close=True); c=we.cam((0,0,0),(0,0,0),lens=55,dof=1.6,fstop=2.0)
    camkeys(c,[(1,(OX-0.4,1.35,1.62),(OX,2.95,1.6)),(35,(OX-0.3,1.5,1.62),(OX,2.95,1.62))])
    return 35
def shot_E():
    only(); pen=we.prim('cyl',(DX+0.2,1.25,1.03),(1,1,1),(0,62,30),m=we.mat('pencil',(0.9,0.7,0.1),0.4),seg=6,radius=0.005,depth=0.17)
    keyed(pen,1,loc=(DX+0.3,1.2,1.05)); keyed(pen,28,loc=(DX-0.05,1.3,1.02))
    c=we.cam((0,0,0),(0,0,0),lens=36,dof=0.8,fstop=2.8)
    camkeys(c,[(1,(DX+0.3,0.75,1.75),(DX,1.3,1.0)),(28,(DX-0.1,0.8,1.68),(DX,1.3,1.0))])
    return 28
def shot_F():
    only(); s.world.node_tree.nodes['Background'].inputs[1].default_value=0.2
    for k in range(3):
        L=O[f'show{k}'].data; L.energy=0; L.keyframe_insert('energy',frame=4+k*8); L.energy=1600; L.keyframe_insert('energy',frame=5+k*8)
        for fc in fcs(L.animation_data.action):
            for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    hm=bpy.data.materials['showhl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; hm.default_value=0; hm.keyframe_insert('default_value',frame=27); hm.default_value=25; hm.keyframe_insert('default_value',frame=30)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=4,fstop=4)
    camkeys(c,[(1,(SX+3.6,-3.4,0.6),(SX,0.4,0.6)),(36,(SX+3.0,-2.8,0.8),(SX,0.4,0.6))])
    return 36
def shot_G():
    only(); night(); rc=O['red']; gc=O['gold']; car_lights(rc); car_lights(gc)
    drive(rc,-20,10,1,36,x=RX-1.0); drive(gc,-21,10.5,1,36,x=RX+1.0)
    c=we.cam((0,0,0),(0,0,0),lens=28)
    for f in (1,36):
        y=-20+(f-1)/35*30.3; c.location=(RX+0.2,y+7.5,1.2); we.look(c,(RX,y,0.5)); c.keyframe_insert('location',frame=f); c.keyframe_insert('rotation_euler',frame=f)
    linear(c); we.area((RX+6,0,8),(RX,0,0),power=200,size=8,color=(0.4,0.5,1),name='moong')
    return 36
def shot_H():
    only(); s.world.node_tree.nodes['Background'].inputs[1].default_value=0.2
    for k in range(3): O[f'show{k}'].data.energy=1600
    bpy.data.materials['showhl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=25
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=2.5,fstop=2.8)
    camkeys(c,[(1,(SX+2.8,-3.0,1.1),(SX,0.4,0.55)),(30,(SX+2.2,-3.3,0.95),(SX,0.4,0.55))])
    return 30
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F,'G':shot_G,'H':shot_H}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d15/{OUT}/{SH}',SH)
print('DONE',SH,N)
