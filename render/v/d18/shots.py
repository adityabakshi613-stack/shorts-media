import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d18/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d18/t/'; random.seed(81); UX,OX,KX=600,-600,-1500
dhow=O['dhow']; sea=O['sea']
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def sunset(strength=0.5,elev=3):
    s.world=bpy.data.worlds['sunset']; st=[n for n in s.world.node_tree.nodes if n.type=='TEX_SKY'][0]
    try: st.sun_elevation=R(elev)
    except Exception: pass
    s.world.node_tree.nodes['Background'].inputs[1].default_value=strength
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=1.5; sun.color=(1,0.6,0.35); so=bpy.data.objects.new('sun',sun); we.link(so); so.rotation_euler=(R(88),0,R(90))
def ocean_anim(f1):
    oc=sea.modifiers['ocean']; oc.time=0; oc.keyframe_insert('time',frame=1); oc.time=f1/12*1.0; oc.keyframe_insert('time',frame=f1); linear(sea)
def rock(f1):
    for f in range(1,f1+1,6): dhow.rotation_euler=(R(2*math.sin(f*0.2)),R(1.2*math.sin(f*0.15)),0); dhow.keyframe_insert('rotation_euler',frame=f)
def pearl(loc,r=0.012):
    m=bpy.data.materials.get('pearl')
    if not m:
        m=we.mat('pearl',(0.95,0.92,0.88),0.12,0.0,coat=1.0,sss=0.3); p=m.node_tree.nodes['Principled BSDF']
        try: p.inputs['Thin Film Thickness'].default_value=350
        except Exception: pass
    return we.prim('sph',loc,(1,1,1),m=m,seg=32,radius=r,smooth=True)
def oyster(loc,open_f=None,f1=50):
    g=bpy.data.objects.new('oys',None); we.link(g); g.location=loc
    out=we.mat('oyout',(0.32,0.3,0.26),0.75,bump=(60,1.0)); inn=we.mat('nacre',(0.85,0.85,0.9),0.15,coat=1.0)
    bt=we.prim('sph',(0,0,0),(0.09,0.075,0.025),m=out,seg=32,smooth=True); bt.parent=g
    ins=we.prim('sph',(0,0,0.012),(0.08,0.066,0.012),m=inn,seg=32,smooth=True); ins.parent=g
    hg=bpy.data.objects.new('hinge',None); we.link(hg); hg.parent=g; hg.location=(-0.085,0,0.01)
    tp=we.prim('sph',(0,0,0),(0.09,0.075,0.022),m=out,seg=32,smooth=True); tp.parent=hg; tp.location=(0.085,0,0.01)
    pl=pearl((0.0,0,0.03),0.016); pl.parent=g
    if open_f: keyed(hg,1,rot=(0,0,0)); keyed(hg,open_f,rot=(0,0,0)); keyed(hg,open_f+14,rot=(0,-55,0))
    return g
# ---------------- shots ----------------
def shot_A():
    sunset(0.6,3); ocean_anim(53); rock(53)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(9,-7,1.5),(0,0,2.2)),(53,(6.5,-5.2,1.2),(0,0,2.4))])
    return 53
def shot_B():
    sunset(0.4,2); ocean_anim(58); rock(58)
    P=(300,0,0); we.prim('cube',(P[0],P[1],-0.05),(0.6,0.4,0.05),m=bpy.data.materials['teak'])
    oy=oyster((P[0],P[1],0.025),open_f=14,f1=58)
    for k in range(4): we.prim('sph',(P[0]+0.18+0.05*k,P[1]+0.12,0.02),(0.06,0.05,0.02),(0,0,k*40),m=bpy.data.materials['oyout'],seg=16,smooth=True)
    c=we.cam((0,0,0),(0,0,0),lens=55,dof=0.35,fstop=2.4)
    camkeys(c,[(1,(P[0]+0.05,P[1]-0.32,0.24),(P[0],P[1],0.03)),(58,(P[0]+0.02,P[1]-0.28,0.2),(P[0],P[1],0.03))]); c.data.dof.focus_object=oy
    we.area((P[0]+0.5,P[1]-0.5,0.8),(P[0],P[1],0),power=7,size=0.6,color=(1,0.75,0.5),name='okey')
    return 58
def shot_C():
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.25,0.3,1)
    O['usun'].hide_render=False
    bk=we.prim('cyl',(UX+0.2,0.1,-1),(1,1,1),m=we.mat('basket2',(0.5,0.38,0.2),0.9,bump=(80,0.6)),seg=16,radius=0.18,depth=0.22)
    keyed(bk,1,loc=(UX+0.2,0.1,-1.5)); keyed(bk,51,loc=(UX+0.2,0.1,-5.7)); linear(bk)
    bm=we.mat('bubble',(1,1,1),0.0,trans=1.0,ior=1.33)
    for i in range(50):
        b=we.prim('sph',(0,0,0),(1,1,1),m=bm,seg=8,radius=random.uniform(0.01,0.03)); x,y=UX+random.uniform(-0.4,0.6),random.uniform(-0.3,0.4); z0=random.uniform(-6,-3)
        keyed(b,1,loc=(x,y,z0)); keyed(b,51,loc=(x+random.uniform(-0.2,0.2),y,z0+random.uniform(2,4))); linear(b)
    for k in range(3): oyster((UX-0.3+k*0.3,0.2+0.1*k,-5.97))
    c=we.cam((0,0,0),(0,0,0),lens=24,dof=3,fstop=4)
    camkeys(c,[(1,(UX+2.2,-2.8,-4.2),(UX+0.2,0.1,-3.5)),(51,(UX+1.6,-2.0,-5.0),(UX+0.1,0.1,-5.4))])
    return 51
def shot_D1():
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.25,0.3,1); O['usun'].hide_render=False
    cage=we.mat('cage',(0.15,0.15,0.16),0.5,0.6)
    for r in range(4):
        for k in range(10):
            cg=we.prim('cube',(UX-2.5+k*0.55,-1+r*0.8,-4.5+0.15*r),(0.2,0.25,0.06),m=cage); cg.modifiers.new('w','WIREFRAME').thickness=0.01
            for j in range(3): pearl((UX-2.6+k*0.55+j*0.06,-1+r*0.8,-4.48+0.15*r),0.01)
    for r in range(4): we.prim('cyl',(UX,-1+r*0.8,-3.5),(1,1,1),(0,90,0),m=O['rope'].data.materials[0],seg=8,radius=0.01,depth=7)
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=2.5,fstop=4)
    camkeys(c,[(1,(UX+3,-3,-3.6),(UX,0,-4.3)),(33,(UX+1.5,-3.2,-3.8),(UX-1,0,-4.3))])
    return 33
def shot_D2():
    sunset(0.15,-2); ocean_anim(36); rock(36)
    L=O['lanternL'].data; L.energy=20; L.keyframe_insert('energy',frame=1); L.keyframe_insert('energy',frame=20); L.energy=0; L.keyframe_insert('energy',frame=30)
    em=bpy.data.materials['lanternd'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; em.default_value=8; em.keyframe_insert('default_value',frame=20); em.default_value=0; em.keyframe_insert('default_value',frame=30)
    c=we.cam((0,0,0),(0,0,0),lens=35)
    camkeys(c,[(1,(-7,-6,1.2),(-1,0,1.0)),(36,(-6,-5,1.0),(-1.5,0,1.0))])
    return 36
def shot_E():
    s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.004,0.006,0.015,1)
    ocean_anim(44)
    we.prim('plane',(OX,30,0),(80,80,1),m=we.mat('nightsea',(0.005,0.01,0.015),0.05,coat=1.0,bump=(3,0.3)))
    em=bpy.data.materials['flare'].node_tree.nodes['Principled BSDF']; em.inputs['Emission Strength'].default_value=6
    fl=O['flare']; keyed(fl,1,scl=(0.6,0.6,1.1)); keyed(fl,12,scl=(0.7,0.7,1.35)); keyed(fl,24,scl=(0.6,0.6,1.1)); keyed(fl,36,scl=(0.72,0.72,1.4)); keyed(fl,44,scl=(0.6,0.6,1.15))
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(OX+16,10,5),(OX+1,30,10)),(44,(OX+12,14,6),(OX+2,30,11))])
    return 44
def shot_F():
    sunset(0.9,4)
    c=we.cam((0,0,0),(0,0,0),lens=28)
    camkeys(c,[(1,(KX+20,-30,8),(KX,70,60)),(39,(KX+12,-22,40),(KX,70,110))])
    return 39
def shot_G():
    sunset(0.6,2)
    sand=we.prim('plane',(KX,-40,0.02),(6,6,1),m=we.pbr('sand','forest_ground_04',scale=0.6,tint=(1.0,0.85,0.6)))
    p=pearl((KX,-40,0.032),0.012)
    c=we.cam((0,0,0),(0,0,0),lens=60,dof=0.3,fstop=2.0)
    camkeys(c,[(1,(KX,-40.25,0.07),(KX,-40,0.03)),(32,(KX,-40.3,0.1),(KX,-38,0.4))]); c.data.dof.focus_object=p
    return 32
N={'A':shot_A,'B':shot_B,'C':shot_C,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F,'G':shot_G}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d18/{OUT}/{SH}',SH)
print('DONE',SH,N)
