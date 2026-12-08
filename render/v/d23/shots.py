import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d23/set.blend')
from sh import *
import shoe
s=bpy.context.scene; random.seed(233); LX,SX,FX,RX=100,200,300,400
ar,rr=O['adi_rig'],O['rud_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def hideall(*rigs):
    for r in rigs: hide(r)
def motes(c,n=120,sz=(2,2,2),f1=60):
    m=we.mat('mote',(1,1,1),0.5,emit=(1,0.9,0.7),es=2)
    for i in range(n):
        p=(c[0]+random.uniform(-sz[0],sz[0]),c[1]+random.uniform(-sz[1],sz[1]),c[2]+random.uniform(-sz[2],sz[2]))
        o=we.prim('sph',p,(1,1,1),m=m,seg=6,radius=0.003); kf(o,1,loc=p); kf(o,f1,loc=(p[0]+random.uniform(-.2,.2),p[1]+random.uniform(-.2,.2),p[2]+random.uniform(-.1,.2))); linear(o)
def shot_A():
    ln=O['splitline']; kf(ln,1,scl=(1,0.0,1)); kf(ln,8,scl=(1,0.0,1)); kf(ln,40,scl=(1,1,1))
    for f in range(1,68,8):
        bone_pose(ar,f,{'head':(0,0,8+4*math.sin(f*.2)),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
        bone_pose(rr,f,{'head':(0,0,-8-4*math.sin(f*.2)),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(0,-6,0.6),(0,6,1.3)),(67,(0,-2.3,1.2),(0,3,1.2))])
    return 67
def shot_B1():
    ar.location=(LX-0.35,1.75,0); ar.rotation_euler=(0,0,0); rr.location=(LX+0.45,1.75,0); rr.rotation_euler=(0,0,0)
    hm=O[[n for n in O.keys() if n.startswith('cross_pein_hammer')][0]] if any(n.startswith('cross_pein') for n in O.keys()) else None
    for f in range(1,43,3):
        up=(f//3)%2
        bone_pose(ar,f,{'upperarm01.R':(45 if up else 25,0,36),'lowerarm01.R':(45 if up else 20,0,0),'upperarm01.L':(25,0,-38),'lowerarm01.L':(30,0,0),'head':(25,0,0),'spine02':(10,0,0)})
    for f in range(1,43,6): bone_pose(rr,f,{'upperarm01.L':(25,0,-38),'upperarm01.R':(25,0,38),'lowerarm01.L':(30+8*math.sin(f),0,0),'lowerarm01.R':(32,0,0),'head':(22,0,-5),'spine02':(8,0,0)})
    motes((LX,1,1.5),150,(1.5,1,1),42)
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=2.4,fstop=3.2)
    camkeys(c,[(1,(LX+0.9,-0.9,1.45),(LX,1.4,1.1)),(42,(LX+0.5,-0.6,1.4),(LX-0.1,1.4,1.1))])
    return 42
def shot_B2():
    hideall(ar,rr); sh=O['benchshoe']; p=sh.location.copy()
    hm=we.prim('cube',(0,0,0),(0.012,0.012,0.09),m=we.mat('handle',(0.35,0.22,0.12),0.5)); hd=we.prim('cube',(0,0,0.09),(0.04,0.012,0.012),m=we.mat('hsteel',(0.5,0.5,0.52),0.3,1)); hd.parent=hm
    for f in range(1,43,7):
        kf(hm,f,loc=(p.x-0.09,p.y-0.03,p.z+0.25),rot=(0,-60,-25)); kf(hm,f+3,loc=(p.x-0.06,p.y-0.03,p.z+0.13),rot=(0,-10,-25))
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.6,fstop=2.4)
    camkeys(c,[(1,(p.x+0.35,p.y-0.5,p.z+0.2),(p.x,p.y,p.z+0.04)),(42,(p.x+0.15,p.y-0.58,p.z+0.17),(p.x,p.y,p.z+0.04))])
    return 42
def medal(loc):
    g=we.mat('gold',(1.0,0.72,0.28),0.18,1.0,bump=(80,0.2)); m=we.prim('cyl',(0,0,0),(1,1,1),m=g,seg=40,radius=0.06,depth=0.008,bevel=0.002,smooth=True)
    rb=we.prim('cube',(0,0,0),(0.022,0.002,0.12),m=we.mat('ribbon',(0.1,0.25,0.7),0.6)); rb.parent=m; rb.location=(0,0.0,0.15); rb.rotation_euler=(R(90),0,0)
    return m
def shot_C1():
    hideall(ar,rr)
    for i in range(4):
        m=medal(0); x=SX+1.2+i*0.35; y=-0.6+i*0.15
        kf(m,1,loc=(x,y,3),rot=(90,0,0)); kf(m,2+i*7,loc=(x,y,3),rot=(90,0,0)); kf(m,9+i*7,loc=(x,y,0.006),rot=(0,0,random.uniform(-30,30))); kf(m,11+i*7,loc=(x,y,0.05),rot=(8,0,10)); kf(m,13+i*7,loc=(x,y,0.006),rot=(0,0,random.uniform(-30,30)))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.6,fstop=2.8)
    camkeys(c,[(1,(SX+2.1,0.9,0.35),(SX+1.7,-0.3,0.03)),(42,(SX+2.0,0.7,0.45),(SX+1.7,-0.3,0.03))])
    return 42
def shot_C2():
    hideall(ar,rr); x,y=SX-2,0.6
    sh=shoe.build_shoe('trackshoe',(0.08,0.06,0.05),(x,y,0.017),rz=150)
    c=we.cam((0,0,0),(0,0,0),lens=45,dof=0.6,fstop=2.0)
    camkeys(c,[(1,(x-0.3,y+0.45,0.16),(x,y,0.05)),(41,(x+0.3,y+0.5,0.2),(x,y,0.05))])
    return 41
def shot_D1():
    hideall(ar,rr); L,Rr=O['facL'],O['facR']
    kf(L,1,loc=(FX,0,0)); kf(L,8,loc=(FX,0,0)); kf(L,28,loc=(FX-3.5,0,0),rot=(0,0,-6)); kf(Rr,1,loc=(FX,0,0)); kf(Rr,8,loc=(FX,0,0)); kf(Rr,28,loc=(FX+3.5,0,0),rot=(0,0,6))
    gl=we.prim('cube',(FX,6,3),(0.05,4,3),m=we.mat('crack',(0,0,0),1,emit=(1,0.85,0.6),es=10)); kf(gl,1,scl=(0,1,0)); kf(gl,6,scl=(1,1,1)); kf(gl,30,scl=(1,1,1))
    c=we.cam((0,0,0),(0,0,0),lens=24)
    camkeys(c,[(1,(FX,-12,1.5),(FX,6,3.2)),(33,(FX,-15,2.0),(FX,6,3.2))])
    return 33
def shot_D2():
    hideall(ar,rr)
    for side,col,nm in ((-1,(0.08,0.22,0.55),'bxL'),(1,(0.6,0.08,0.06),'bxR')):
        b=we.prim('cube',(0,0,0),(0.18,0.11,0.06),m=we.mat(nm,col,0.5),bevel=0.003); lid=we.prim('cube',(0,0,0.065),(0.185,0.115,0.012),m=we.mat(nm+'l',[c*0.8 for c in col],0.45),bevel=0.002); lid.parent=b
        sh=shoe.build_shoe(nm+'s',(0.3,0.16,0.07) if side<0 else (0.12,0.07,0.05),(0,0,0.09),rz=90*side,s=1.0); sh.parent=b
        kf(b,1,loc=(FX+side*0.1,-2,0.06),rot=(0,0,0)); kf(b,6,loc=(FX+side*0.1,-2,0.06)); kf(b,24,loc=(FX+side*0.42,-2,0.06),rot=(0,0,side*-20))
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=1.3,fstop=3.0)
    camkeys(c,[(1,(FX,-3.6,0.7),(FX,-2,0.08)),(32,(FX,-3.9,0.85),(FX,-2,0.08))])
    return 32
def shot_E1():
    hideall(ar,rr); s.world.node_tree.nodes['Background'].inputs[1].default_value=0.4
    c=we.cam((0,0,0),(0,0,0),lens=22)
    camkeys(c,[(1,(RX,-8,5),(RX,14,0.5)),(37,(RX,0,3.5),(RX,20,1))]); linear(c)
    return 37
def shot_E2():
    hide(ar); rr.location=(0.6,3,0); rr.rotation_euler=(0,0,0)
    for f in (1,18,37): bone_pose(rr,f,{'head':(0 if f<18 else 28,0,0),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=1.6,fstop=2.8)
    camkeys(c,[(1,(0.75,1.5,1.6),(0.6,3,1.65)),(14,(0.75,1.5,1.6),(0.6,3,1.6)),(37,(0.72,2.2,0.5),(0.6,3,0.05))])
    return 37
def shot_F():
    hideall(ar,rr)
    shoe.build_shoe('fL',(0.3,0.16,0.07),(-0.16,3,0.012),rz=-90,spikes=False); shoe.build_shoe('fR',(0.1,0.06,0.045),(0.16,3,0.012),rz=90,spikes=False)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.9,fstop=2.8)
    camkeys(c,[(1,(0,2.35,0.12),(0,3,0.05)),(20,(0,2.1,0.35),(0,3,0.05)),(47,(0,-1.0,4.5),(0,8,0))])
    return 47
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d23/{OUT}/{SH}',SH)
print('DONE',SH,N)
