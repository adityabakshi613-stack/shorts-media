import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d29/set.blend')
from sh import *
s=bpy.context.scene; random.seed(299); BX,TX=200,300; pr=O['pm_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
SIL=we.mat('silver',(0.85,0.85,0.88),0.2,1.0,bump=(100,0.25)); GOLD=we.mat('gold',(0.95,0.62,0.2),0.22,1.0,bump=(100,0.25))
def coin(loc,m=SIL,r=0.019): return we.prim('cyl',loc,(1,1,1),m=m,seg=28,radius=r,depth=0.0035,bevel=0.0008,smooth=True)
def city(st=0.6): hdri('kloofendal_48d_partly_cloudy_puresky',st)
def shot_A():
    hide(pr); city(0.5)
    cam(26,50,[(1,(25,-60,18),(0,0,8)),(55,(18,-48,12),(0,-5,10))],fs=8)
    return 55
def shot_B1():
    city(1.0); O['sun'].data.color=(1,0.9,0.8); O['sun'].rotation_euler=(R(50),0,R(-30))
    for f in (1,27,54): bone_pose(pr,f,{'upperarm01.R':(40 if f==27 else 25,0,32),'lowerarm01.R':(30,0,0),'upperarm01.L':(0,0,-40),'head':(10,0,-15)})
    cam(28,2.5,[(1,(BX+2.6,-2.6,1.2),(BX,0.4,0.6)),(54,(BX+2.0,-2.2,1.1),(BX+0.2,0.4,0.6))],fs=3)
    return 54
def shot_B2():
    hide(pr); city(1.0)
    st=[]
    for k in range(24):
        c=coin((BX+0.65,-0.15,0.002+0.0036*k)); kf(c,1,scl=0.001); kf(c,18+k,scl=0.001); kf(c,19+k,scl=1)
    cam(45,0.9,[(1,(BX+0.3,-0.9,0.45),(BX+0.2,-0.2,0.05)),(54,(BX+0.65,-0.75,0.35),(BX+0.5,-0.15,0.05))],fs=2.6)
    return 54
def shot_C():
    hide(pr); city(0.5)
    for o in O:
        if o.name.startswith('tw'):
            z=o.location.z; h=o.dimensions.z; f0=random.randint(1,25); kf(o,1,loc=(o.location.x,o.location.y,1.1-h/2)); kf(o,f0,loc=(o.location.x,o.location.y,1.1-h/2)); kf(o,f0+12,loc=(o.location.x,o.location.y,z))
    cam(24,40,[(1,(-20,-55,14),(0,0,6)),(43,(-14,-50,20),(0,0,10))],fs=8)
    return 43
def shot_D1():
    hide(pr)
    for k in range(24): coin((TX-0.1+(k%6)*0.0,0.0,0.002+0.0036*k))
    cam(50,0.85,[(1,(TX+0.25,-0.8,0.22),(TX-0.05,0,0.05)),(40,(TX+0.1,-0.7,0.18),(TX-0.08,0,0.05))],fs=2.6)
    return 40
def shot_D2():
    hide(pr)
    for i in range(8):
        n=int(2*1.75**i)
        for k in range(min(n,90)):
            c=coin((TX-0.35+i*0.09,0.0,0.002+0.0036*k),GOLD); f0=1+i*4+k*0.08; kf(c,1,scl=0.001); kf(c,int(f0),scl=0.001); kf(c,int(f0)+1,scl=1)
    cam(40,0.9,[(1,(TX-0.1,-0.9,0.2),(TX-0.05,0,0.12)),(40,(TX+0.0,-1.1,0.3),(TX,0,0.18))],fs=2.6)
    return 40
def shot_E():
    hide(pr); city(0.5)
    hill=we.prim('sph',(0,0,0),(14,14,1),m=GOLD,seg=64,name='goldhill')
    hill.modifiers.new('d','DISPLACE').strength=0.6; tx=bpy.data.textures.new('cn','VORONOI'); tx.noise_scale=0.3; hill.modifiers['d'].texture=tx
    hill.modifiers.new('s','SUBSURF').levels=2
    kf(hill,1,loc=(30,-10,0),scl=(1,1,0.5)); kf(hill,45,loc=(30,-10,0),scl=(1,1,26))
    cam(24,50,[(1,(10,-70,15),(10,-5,15)),(50,(14,-80,25),(15,-5,25))],fs=8)
    return 50
def shot_F():
    hide(pr); st,sb=O['sandtop'],O['sandbot']
    kf(st,1,scl=(1,1,1)); kf(st,55,scl=(0.5,0.5,0.5)); kf(sb,1,scl=(0.6,0.6,0.5)); kf(sb,55,scl=(1,1,1))
    stream=we.prim('cyl',(TX+0.35,0.25,0.15),(1,1,1),m=O['sandbot'].active_material,seg=8,radius=0.0025,depth=0.14)
    for k in range(30): coin((TX-0.1+random.uniform(-0.12,0.12),0.15+random.uniform(-0.1,0.1),0.002+0.0036*random.randint(0,3)),GOLD)
    cam(45,0.95,[(1,(TX+0.2,-0.6,0.3),(TX+0.3,0.25,0.2)),(55,(TX+0.05,-0.95,0.35),(TX+0.2,0.2,0.2))],fs=2.6)
    return 55
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C':shot_C,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d29/{OUT}/{SH}',SH)
print('DONE',SH,N)
