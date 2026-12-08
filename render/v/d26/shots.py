import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d26/set.blend')
from sh import *
s=bpy.context.scene; random.seed(266); wr=O['wj_rig']; Z=1.05
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cp(n,loc,rz=0):
    t=O[n+'_t']; o=t.copy(); bpy.context.collection.objects.link(o)
    for ch in t.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=o
    o.location=loc; o.rotation_euler=(0,0,R(rz)); return o
H={'soap':0.025,'gum':0.006,'powder':0.055}
def drop(n,x,y,f0,f1,z0=Z,rz=None):
    o=cp(n,(x,y,z0+H[n]),rz if rz is not None else random.uniform(-25,25)); p=tuple(o.location)
    kf(o,1,loc=(p[0],p[1],p[2]+0.5),scl=0.001); kf(o,f0,loc=(p[0],p[1],p[2]+0.5),scl=0.001); kf(o,f0+1,scl=1); kf(o,f1,loc=p); return o
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def idle(f1,extra={}):
    for f in range(1,f1+1,12): bone_pose(wr,f,dict({'upperarm01.L':(12,0,-38),'upperarm01.R':(12,0,38),'lowerarm01.L':(30,0,0),'lowerarm01.R':(30,0,0),'head':(8,0,3*math.sin(f*0.2))},**extra))
def shot_A():
    hide(wr); g=cp('gum',(0,0,Z+0.006),20); g.scale=(1,1,1)
    for k in range(4): cp('gum',(0.07+k*0.03,0.03-k*0.012,Z+0.006+0.012*(k%2)),random.uniform(-30,30))
    st=we.prim('cube',(0,0,0),(0.035,0.008,0.0015),m=we.mat('foil',(0.85,0.85,0.88),0.15,1.0))
    kf(st,1,loc=(0,0,Z+0.012),rot=(0,0,20)); kf(st,6,loc=(0,0,Z+0.012),rot=(0,0,20)); kf(st,28,loc=(-0.02,-0.05,Z+0.09),rot=(0,-30,40))
    cam(55,0.3,[(1,(0.18,-0.26,Z+0.12),(0.03,0,Z+0.02)),(32,(0.12,-0.2,Z+0.1),(0.0,-0.02,Z+0.04))])
    return 32
def shot_B1():
    idle(38)
    for k in range(14): cp('soap',(-0.9+(k%7)*0.16,-0.15+(k//7)*0.16,Z+0.025+0.0),random.uniform(-6,6))
    for k in range(5): cp('soap',(-0.85+k*0.16,-0.07,Z+0.075),random.uniform(-6,6))
    cam(30,1.6,[(1,(0.9,-1.7,1.55),(0,0.5,1.25)),(38,(0.6,-1.4,1.5),(0,0.5,1.25))])
    return 38
def shot_B2():
    hide(wr); cp('soap',(0,0,Z+0.025),5); drop('powder',0.14,0.0,8,16,rz=0)
    fr=cp('free',(0.14,-0.05,Z+0.115),0); fr.rotation_euler=(R(80),0,0); kf(fr,1,scl=0.001); kf(fr,18,scl=0.001); kf(fr,24,scl=1)
    cam(50,0.45,[(1,(0.35,-0.45,Z+0.18),(0.07,0,Z+0.05)),(37,(0.28,-0.4,Z+0.15),(0.07,0,Z+0.05))])
    return 37
def shot_C1():
    hide(wr); s0=cp('soap',(0,0,Z+0.025),5); kf(s0,1,loc=(0,0,Z+0.025)); kf(s0,10,loc=(0,0,Z+0.025)); kf(s0,22,loc=(-0.35,0.05,Z+0.025))
    for k in range(9): drop('powder',0.05+(k%3)*0.1,-0.06+(k//3)*0.1,2+k*3,8+k*3,rz=0)
    cam(40,0.7,[(1,(0.5,-0.6,Z+0.3),(0.12,0.04,Z+0.05)),(35,(0.4,-0.5,Z+0.35),(0.12,0.04,Z+0.05))])
    return 35
def shot_C2():
    hide(wr); cp('powder',(0,0,Z+0.055),0)
    for k in range(3): drop('gum',0.1,-0.04+k*0.03,6+k*7,12+k*7,rz=90)
    cam(55,0.35,[(1,(0.25,-0.32,Z+0.16),(0.05,0,Z+0.04)),(35,(0.2,-0.28,Z+0.13),(0.07,0,Z+0.03))])
    return 35
def shot_D():
    hide(wr)
    for k in range(40): drop('gum',random.uniform(-0.25,0.25),random.uniform(-0.15,0.15),1+k//3,4+k//3,z0=Z+0.012*(k//8))
    cam(35,0.7,[(1,(0.4,-0.6,Z+0.4),(0,0,Z+0.03)),(22,(0.35,-0.5,Z+0.32),(0,0,Z+0.03))])
    return 22
def shot_E1():
    idle(35,{'upperarm01.R':(30,0,20),'lowerarm01.R':(20,0,0)})
    objs=[cp('soap',(-0.6+k*0.14,-0.1,Z+0.025),random.uniform(-8,8)) for k in range(5)]+[cp('powder',(0.15+k*0.12,-0.1,Z+0.055),0) for k in range(4)]
    for i,o in enumerate(objs):
        p=tuple(o.location); kf(o,1,loc=p,rot=(0,0,0)); kf(o,6+i,loc=p,rot=(0,0,0)); kf(o,16+i,loc=(p[0]+random.uniform(-0.2,0.2),p[1]-0.55,0.05),rot=(random.uniform(-180,180),random.uniform(-90,90),0))
    for k in range(10): cp('gum',(-0.2+k*0.045,0.12,Z+0.006),90)
    cam(30,1.6,[(1,(0.4,-1.7,1.45),(0,0.3,1.15)),(35,(0.2,-1.5,1.4),(0,0.3,1.15))])
    return 35
def shot_E2():
    hide(wr); 
    for z in range(6):
        for k in range(60):
            o=cp('gum',(-1.2+(k%20)*0.12,2.25,1.2+0.55*(z%3)+0.013*(k//20)+0.03),90) if z<3 else None
    for k in range(120): cp('gum',(random.uniform(-0.6,0.6),random.uniform(-0.3,0.3),Z+0.006+0.012*random.randint(0,6)),random.uniform(0,180))
    cam(28,2.0,[(1,(0,-1.6,1.3),(0,0.5,1.25)),(36,(0.35,-1.2,1.35),(0,1.0,1.4))])
    return 36
def shot_F():
    for f in (1,20,40,59): bone_pose(wr,f,{'upperarm01.R':(45,0,30),'lowerarm01.R':(60,0,0),'upperarm01.L':(12,0,-38),'lowerarm01.L':(30,0,0),'head':(4,0,0)})
    s.frame_set(1); bpy.context.view_layer.update(); hb=wr.matrix_world@wr.pose.bones['wrist.R'].tail; g=cp('gum',tuple(hb),0); g.scale=(2,2,2); attach(g,wr,'wrist.R')
    for k in range(60): cp('gum',(random.uniform(-0.8,0.8),random.uniform(-0.35,0.3),Z+0.006+0.012*random.randint(0,4)),random.uniform(0,180))
    cam(32,1.4,[(1,(0.25,-0.75,1.6),(0,0.6,1.5)),(59,(0.4,-1.9,1.5),(0,0.5,1.3))])
    return 59
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d26/{OUT}/{SH}',SH)
print('DONE',SH,N)
