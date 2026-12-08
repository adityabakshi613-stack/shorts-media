import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d28/set.blend')
from sh import *
s=bpy.context.scene; random.seed(288); CX,TX,SX=100,200,300; r0,r1=O['tr0_rig'],O['tr1_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
GOLD=we.mat('coin',(0.95,0.6,0.18),0.25,1.0,bump=(100,0.3))
def coin(loc): return we.prim('cyl',loc,(1,1,1),m=GOLD,seg=24,radius=0.017,depth=0.003,bevel=0.0008,smooth=True)
def tilt(f,a):
    b=O['beam']; b.rotation_euler=(0,R(a),0); b.keyframe_insert('rotation_euler',frame=f)
    for n,sd in (('panL',-1),('panR',1)):
        p=O[n]; p.location=(SX+sd*0.3*math.cos(R(a)),0,0.58-sd*0.3*math.sin(R(a))); p.keyframe_insert('location',frame=f)
def bulb(loc):
    t=O['bulb']; o=t.copy(); o.parent=None; bpy.context.collection.objects.link(o)
    for ch in t.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=o
    o.location=loc; return o
def shot_A():
    hide(r0); hide(r1); hdri('brown_photostudio_02',0.3)
    tilt(1,-12); tilt(10,-12); tilt(24,1); tilt(30,-1); tilt(37,0)
    cam(45,1.9,[(1,(SX+0.35,-1.9,0.6),(SX,0,0.36)),(37,(SX+0.12,-1.6,0.55),(SX,0,0.36))],fs=3.2)
    return 37
def shot_B():
    hide(r0); hide(r1); hdri('kloofendal_48d_partly_cloudy_puresky',1.0)
    bl=O['blades']; kf(bl,1,rot=(0,0,0)); kf(bl,59,rot=(0,40,0)); linear(bl)
    cam(28,3,[(1,(-1,-1.5,0.5),(1,8,1.2)),(59,(0.5,1.0,1.0),(3,12,2.5))],fs=4)
    return 59
def shot_C1():
    for r,sg in ((r0,1),(r1,-1)):
        for f in (1,15,30): bone_pose(r,f,{'upperarm01.L':(25,0,-34),'upperarm01.R':(30 if f==15 else 20,0,34),'lowerarm01.L':(35,0,0),'lowerarm01.R':(45 if f==15 else 30,0,0),'head':(18,0,sg*8),'spine02':(6,0,0)})
    for k in range(3): bulb((TX-0.15+k*0.12,0.35,0.83))
    for k in range(14): coin((TX+0.25+random.uniform(-0.06,0.06),0.3+random.uniform(-0.06,0.06),0.79+0.003*(k%5)))
    cam(30,1.7,[(1,(TX+0.4,-1.3,1.35),(TX,0.6,1.0)),(30,(TX+0.25,-1.1,1.3),(TX,0.6,1.0))],fs=2.6)
    return 30
def shot_C2():
    hide(r0); hide(r1); bulb((TX-0.2,0.3,0.83))
    for i,n in enumerate((2,4,8,16,32)):
        for k in range(n):
            c=coin((TX-0.1+i*0.06,0.3,0.79+0.0032*k)); f0=2+i*5+k*0.3
            kf(c,1,scl=0.001); kf(c,int(f0),scl=0.001); kf(c,int(f0)+1,scl=1)
    cam(60,0.5,[(1,(TX+0.05,-0.3,0.9),(TX+0.02,0.3,0.84)),(30,(TX+0.1,-0.27,0.92),(TX+0.04,0.3,0.86))],fs=2.4)
    return 30
def shot_D():
    hide(r0); hide(r1); hdri('kloofendal_48d_partly_cloudy_puresky',0.6)
    cam(22,10,[(1,(CX+0.5,-30,2.5),(CX,10,5)),(54,(CX+0.3,-10,3.5),(CX,30,6))],fs=5)
    return 54
def shot_E1():
    hide(r0); hide(r1); 
    for k in range(3):
        b=bulb((TX-0.15+k*0.12,0.35,0.83)); kf(b,1,loc=(TX-0.15+k*0.12,0.35,0.83)); kf(b,8+k*3,loc=(TX-0.15+k*0.12,0.35,0.83)); kf(b,18+k*3,loc=(TX-0.15+k*0.12+random.uniform(-0.2,0.2),-0.2,0.04),rot=(90,0,random.uniform(0,90)))
    O['tkey'].data.energy*=0.4
    cam(30,1.7,[(1,(TX+0.4,-1.3,1.35),(TX,0.4,0.9)),(35,(TX+0.6,-1.6,1.2),(TX,0.2,0.6))],fs=2.6)
    return 35
def shot_E2():
    hide(r0); hide(r1)
    for i,n in enumerate((32,24,12,4,2)):
        for k in range(n):
            x=TX-0.1+i*0.06; z=0.79+0.0032*k; c=coin((x,0.3,z)); kf(c,1,loc=(x,0.3,z)); kf(c,4+i*3,loc=(x,0.3,z))
            if k>=max(0,n-(16 if i==0 else 10)): kf(c,12+i*3,loc=(x+random.uniform(-0.12,0.12),0.3+random.uniform(-0.12,0.08),0.7915),rot=(random.uniform(-20,20),random.uniform(-20,20),0))
    cam(60,0.5,[(1,(TX+0.1,-0.27,0.92),(TX+0.04,0.3,0.84)),(36,(TX+0.15,-0.33,0.88),(TX+0.06,0.3,0.8))],fs=2.4)
    return 36
def shot_F():
    hide(r0); hide(r1); hdri('kloofendal_48d_partly_cloudy_puresky',0.3); O['sun'].data.color=(1,0.55,0.3); O['sun'].rotation_euler=(R(84),0,R(-80))
    cam(50,0.9,[(1,(0.25,2.0,0.45),(0.4,2.8,0.42)),(40,(0.2,1.4,0.9),(0.5,3.4,0.3))],fs=2.0)
    return 40
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d28/{OUT}/{SH}',SH)
print('DONE',SH,N)
