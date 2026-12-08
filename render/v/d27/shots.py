import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d27/set.blend')
from sh import *
s=bpy.context.scene; random.seed(277); FX,PX=100,200; nr=O['nb_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def dia(loc,rot=None,sc=1):
    t=O['dia_t']; o=t.copy(); bpy.context.collection.objects.link(o)
    for ch in t.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=o
    o.location=loc; o.rotation_euler=rot or (R(random.uniform(0,90)),R(random.uniform(0,90)),0); o.scale=(sc,)*3; return o
def forest(): hdri('dark_autumn_forest',0.5)
def shot_A():
    hide(nr); forest(); sw=O['sandwich']
    fl=we.spot((FX+0.6,-0.7,0.6),(FX-0.2,0.2,0),power=40,angle=25,color=(1,0.95,0.85),name='torch')
    for f,dx in ((1,0),(20,0.15),(45,-0.05)): fl.location=(FX+0.6+dx,-0.7,0.6); fl.keyframe_insert('location',frame=f)
    cam(50,0.35,[(1,(FX+0.1,-0.25,0.12),(FX-0.2,0.2,0.02)),(45,(FX-0.05,-0.12,0.09),(FX-0.2,0.2,0.02))],fs=2.0)
    return 45
def shot_B1():
    hide(nr); hdri('bank_vault',0.6)
    cam(24,3,[(1,(0.3,-3.6,1.2),(0,2,1.4)),(40,(-0.2,-2.4,1.35),(0,2,1.4))],fs=4)
    return 40
def shot_B2():
    hide(nr)
    lm=we.mat('laser',(0,0,0),1,emit=(1,0.05,0.03),es=30)
    for k in range(7):
        z=0.25+k*0.25; l=we.prim('cyl',(0,0.4,z),(1,1,1),(0,90,random.uniform(-8,8)),m=lm,seg=8,radius=0.004,depth=5.6)
    for k in range(6): l=we.prim('cyl',(-2.4+k*0.9,0.4,1.0),(1,1,1),(0,0,0),m=lm,seg=8,radius=0.004,depth=2.0)
    s.world.node_tree.nodes['Background'].inputs[1].default_value=0.05
    for o in O:
        if o.type=='LIGHT': o.data.energy*=0.15
    cam(28,2.5,[(1,(2.4,-1.2,0.9),(0,0.4,0.9)),(38,(1.4,-1.5,1.1),(-1,0.4,0.9))],fs=2.2)
    return 38
def shot_B3():
    hide(nr); d=O['dial']; kf(d,1,rot=(90,0,0)); kf(d,14,rot=(90,200,0)); kf(d,26,rot=(90,-80,0)); kf(d,38,rot=(90,300,0))
    w=we.mat('glove',(0.05,0.05,0.06),0.6)
    p=d.matrix_world.translation
    cam(60,1.1,[(1,(p.x+0.35,p.y-1.2,p.z+0.2),(p.x,p.y,p.z)),(38,(p.x+0.2,p.y-1.0,p.z+0.1),(p.x,p.y,p.z))],fs=2.4)
    return 38
def shot_C1():
    hide(nr); hdri('bank_vault',0.4); pv=O['vdoorpiv']; kf(pv,1,rot=(0,0,0)); kf(pv,8,rot=(0,0,0)); kf(pv,42,rot=(0,0,-100))
    cam(26,3.5,[(1,(0,-2.8,1.4),(0,2,1.4)),(50,(0,0.4,1.4),(0,5.9,1.5))],fs=4)
    return 50
def shot_C2():
    hide(nr)
    for i,(x,z) in enumerate(((5,3),(6,4),(7,2),(8,5),(4,5),(9,3))):
        b=O[f'dep_{x}_{z}']; p=tuple(b.location); kf(b,1,loc=p); kf(b,2+i*5,loc=p); kf(b,8+i*5,loc=(p[0],p[1]-0.35,p[2]))
    for k in range(70):
        x=random.uniform(-0.6,0.8); y=random.uniform(4.9,5.5); d=dia((x,y,1.6))
        f0=random.randint(8,40); kf(d,1,loc=(x,5.5,1.6),scl=0.001); kf(d,f0,loc=(x,5.5,random.uniform(0.6,2.0)),scl=1); kf(d,f0+8,loc=(x,y,0.01),rot=(random.uniform(0,90),0,random.uniform(0,180)))
    cam(30,1.6,[(1,(0.3,3.3,0.6),(0.2,5.6,1.2)),(50,(0.5,3.6,0.35),(0.1,5.2,0.3))],fs=2.4)
    return 50
def shot_D1():
    hide(nr); forest(); b=O['bag']; p=tuple(b.location)
    kf(b,1,loc=(p[0]-0.5,p[1]-0.6,1.4),rot=(0,30,0)); kf(b,14,loc=p,rot=(0,0,0)); kf(b,18,loc=(p[0],p[1],p[2]+0.03)); kf(b,22,loc=p)
    cam(24,3,[(1,(FX+2.5,-3,1.2),(FX+0.3,0.6,0.4)),(40,(FX+2.0,-2.6,1.0),(FX+0.3,0.6,0.3))],fs=3)
    return 40
def shot_D2():
    hide(nr); forest()
    we.spot((FX+0.3,-0.4,0.8),(FX-0.2,0.2,0),power=60,angle=30,color=(1,0.97,0.9))
    cam(60,0.3,[(1,(FX-0.05,-0.15,0.25),(FX-0.15,0.15,0.02)),(41,(FX-0.12,-0.05,0.14),(FX-0.18,0.18,0.02))],fs=1.8)
    return 41
def shot_E():
    for f in (1,23,46): bone_pose(nr,f,{'head':(15 if f!=23 else 5,0,0),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    cam(32,2.0,[(1,(PX+0.6,-2.6,1.55),(PX,0.6,1.5)),(46,(PX+0.2,-1.9,1.6),(PX,0.6,1.55))],fs=2.4)
    return 46
def shot_F():
    hide(nr); hdri('bank_vault',0.15)
    for o in O:
        if o.type=='LIGHT': o.data.energy*=0.3
    for k in range(120):
        x,z=random.uniform(-0.6,0.6),random.uniform(0.3,2.4); d=dia((x,0,z),sc=2)
        kf(d,1,loc=(x,-0.5,z+0.4),rot=(0,0,0)); kf(d,32,loc=(x,-0.5,z-0.6),rot=(random.uniform(90,360),random.uniform(90,360),0)); linear(d)
    we.spot((0,-3,3),(0,-0.5,1.4),power=1200,angle=25,color=(1,1,1))
    cam(40,2.2,[(1,(0,-2.6,1.4),(0,-0.5,1.4)),(32,(0,-3.4,1.4),(0,-0.5,1.3))],fs=2.0)
    return 32
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'B3':shot_B3,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d27/{OUT}/{SH}',SH)
print('DONE',SH,N)
