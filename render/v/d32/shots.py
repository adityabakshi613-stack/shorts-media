import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d32/set.blend')
from sh import *
s=bpy.context.scene; random.seed(322); CX,SX,OX=200,300,400; mr=O['mh_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def sky(st=0.5): hdri('kloofendal_48d_partly_cloudy_puresky',st)
def smoke(x,y,z,f1):
    m=we.mat('smoke',(0.85,0.85,0.88),1.0,alpha=0.35) if 'smoke' not in bpy.data.materials else bpy.data.materials['smoke']
    for k in range(10):
        p=we.prim('sph',(x,y,z),(1,1,1),m=m,seg=12,radius=0.8); f0=random.randint(1,20)
        kf(p,1,loc=(x,y,z),scl=0.3); kf(p,f0,loc=(x,y,z),scl=0.3); kf(p,f1,loc=(x+random.uniform(2,6),y+random.uniform(-1,1),z+random.uniform(4,9)),scl=random.uniform(1.5,3))
def shot_A():
    hide(mr); sky(0.5)
    for x in (3,7): smoke(x,62,18,61)
    cam(30,30,[(1,(14,-25,14),(0,40,4)),(61,(8,-12,10),(0,50,6))],fs=8)
    return 61
def shot_B1():
    for f in (1,17,33): bone_pose(mr,f,{'head':(25,0,0),'upperarm01.L':(15,0,-38),'upperarm01.R':(15,0,38),'lowerarm01.L':(30,0,0),'lowerarm01.R':(30,0,0),'spine02':(10,0,0)})
    cam(30,1.8,[(1,(SX+0.9,-1.4,1.5),(SX,0.6,1.25)),(33,(SX+0.6,-1.2,1.45),(SX,0.6,1.25))],fs=2.8)
    return 33
def shot_B2():
    hide(mr); p=O['signpiv']; kf(p,1,rot=(0,0,180)); kf(p,4,rot=(0,0,180)); kf(p,14,rot=(0,0,360)); kf(p,18,rot=(0,0,350)); kf(p,22,rot=(0,0,360))
    O['skey'].data.energy*=0.5
    cam(45,1.0,[(1,(SX+0.9,-1.6,1.45),(SX+0.9,-0.6,1.45)),(32,(SX+0.85,-1.45,1.45),(SX+0.9,-0.6,1.45))],fs=2.4)
    return 32
def shot_C1():
    hide(mr)
    for o in O:
        if o.name.startswith('car') and len(o.name)==5:
            p=tuple(o.location); f0=random.randint(2,30); kf(o,1,loc=(p[0],p[1],p[2]+0.3),scl=0.001); kf(o,f0,loc=(p[0],p[1],p[2]+0.3),scl=0.001); kf(o,f0+6,loc=p,scl=1)
    cam(45,0.65,[(1,(OX-0.1,-0.55,0.35),(OX-0.15,0,0.02)),(47,(OX-0.2,-0.45,0.28),(OX-0.15,0,0.02))],fs=2.4)
    return 47
def shot_C2():
    hide(mr); cq=O['cheque']; p=tuple(cq.location); kf(cq,1,loc=(p[0]+0.4,p[1],0.25),rot=(0,0,25)); kf(cq,16,loc=p,rot=(0,0,-8))
    cam(42,0.6,[(1,(OX+0.35,-0.5,0.35),(OX+0.3,0.05,0.0)),(47,(OX+0.3,-0.42,0.3),(OX+0.3,0.05,0.0))],fs=2.4)
    return 47
def shot_D():
    hide(mr); sky(0.7); F=O['factory2']; kf(F,1,scl=(1,1,0.01)); kf(F,8,scl=(1,1,0.01)); kf(F,48,scl=(1,1,1))
    cam(26,14,[(1,(CX+12,-14,3),(CX,10,3)),(64,(CX+6,-10,6),(CX,14,5))],fs=5)
    return 64
def shot_E1():
    hide(mr); sky(0.5)
    hs=[o for o in O if o.name.startswith('hm') or o.name.startswith('hn')]
    for o in hs:
        p=tuple(o.location); f0=int(2+abs(p[1]+40)/80*28); kf(o,1,scl=(1,1,0.001)); kf(o,f0,scl=(1,1,0.001)); kf(o,f0+8,scl=(1,1,1))
    cam(28,30,[(1,(22,-50,20),(0,0,0)),(40,(18,-55,28),(0,5,0))],fs=8)
    return 40
def shot_E2():
    hide(mr); sky(0.5); sc=O['streetcar']; kf(sc,1,loc=(0,-25,0)); kf(sc,40,loc=(0,-5,0)); linear(sc)
    cam(28,10,[(1,(4,-2,2.2),(0,-20,1.5)),(40,(3.5,0,2.4),(0,-8,1.6))],fs=4)
    return 40
def shot_F():
    hide(mr)
    for o in O:
        if o.name.startswith('cb'):
            p=tuple(o.location); i,j=int(o.name[2]),int(o.name[3])
            if j>=5: kf(o,1,loc=p,rot=(0,0,0)); kf(o,8,loc=p,rot=(0,0,0)); kf(o,18,loc=(p[0],p[1]+0.03,p[2]+0.02),rot=(0,0,0)); kf(o,26,loc=(p[0],p[1]+0.06,p[2]+0.05),rot=(25,0,0))
    cam(55,0.5,[(1,(OX+0.55,-0.4,0.18),(OX+0.45,-0.12,0.01)),(35,(OX+0.6,-0.35,0.15),(OX+0.45,-0.05,0.02))],fs=2.2)
    return 35
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d32/{OUT}/{SH}',SH)
print('DONE',SH,N)
