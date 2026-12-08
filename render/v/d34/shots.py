import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d34/set.blend')
from sh import *
s=bpy.context.scene; random.seed(344); NX,SX=100,200; k0,k1,tc=O['kid0_rig'],O['kid1_rig'],O['tch_rig']; Z=0.525
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def nok(): hide(k0); hide(k1); hide(tc)
def blob(loc,k,sc=(0.05,0.05,0.04)): return we.prim('sph',loc,sc,m=bpy.data.materials[f'dough{k}'],seg=20)
def shapes(cx,cy,n=10):
    for i in range(n):
        k=i%4; x,y=cx+random.uniform(-0.45,0.45),cy+random.uniform(-0.25,0.25)
        t=random.choice(['ball','snake','flat'])
        if t=='ball': blob((x,y,Z+0.03),k,(0.035,0.035,0.03))
        elif t=='snake': we.prim('cyl',(x,y,Z+0.012),(1,1,1),(90,0,random.uniform(0,180)),m=bpy.data.materials[f'dough{k}'],seg=12,radius=0.012,depth=0.16)
        else: we.prim('cyl',(x,y,Z+0.006),(1,1,1),m=bpy.data.materials[f'dough{k}'],seg=24,radius=0.05,depth=0.012,bevel=0.004)
def can(n,loc,k):
    c=we.prim('cyl',loc,(1,1,1),m=bpy.data.materials[f'can{k}'],seg=24,radius=0.045,depth=0.11); 
    l=we.prim('cyl',(loc[0],loc[1],loc[2]+0.06),(1,1,1),m=we.mat(f'lid{k}',[(0.85,0.1,0.1),(0.95,0.75,0.05),(0.1,0.35,0.85),(0.7,0.7,0.7)][k],0.3,coat=0.5),seg=24,radius=0.047,depth=0.012); l.parent=c; l.location=(0,0,0.06)
    return c
def shot_A():
    nok(); shapes(NX,0.4,16)
    for k in range(4): can('a',(NX-0.5+k*0.12,0.6,Z+0.055),k)
    cam(40,0.7,[(1,(NX+0.15,-0.45,0.85),(NX,0.4,0.55)),(33,(NX+0.05,-0.3,0.75),(NX,0.4,0.54))],fs=2.4)
    return 33
def shot_B():
    nok(); p=O['puttyball']; c=O['wallc']
    kf(p,1,loc=(-1.6,1.9,1.3),rot=(0,0,0)); kf(p,74,loc=(1.0,1.9,1.3),rot=(0,720,0)); linear(p)
    c.scale=(1,1,1); 
    kf(c,1,loc=(-1.6,1.995,1.6),scl=(0.0005,0.14,1)); kf(c,74,loc=(-0.3,1.995,1.6),scl=(0.33,0.14,1)); linear(c)
    c.location.z=1.3
    for f in (1,74): c.location=( -1.6 if f==1 else -0.3,1.995,1.3); c.keyframe_insert('location',frame=f)
    cam(35,1.3,[(1,(-1.2,0.6,1.4),(-1.3,2,1.3)),(74,(0.3,0.6,1.4),(0.2,2,1.3))],fs=2.8)
    return 74
def shot_C1():
    nok(); g=bpy.data.materials['coal'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for f,v in ((1,6),(12,6),(34,0.05)): g.default_value=v; g.keyframe_insert('default_value',frame=f)
    l=O['coallight'].data
    for f,v in ((1,60),(12,60),(34,0)): l.energy=v; l.keyframe_insert('energy',frame=f)
    cam(35,1.2,[(1,(1.0,0.2,0.9),(1.4,1.4,0.5)),(37,(0.9,0.35,0.8),(1.4,1.4,0.45))],fs=2.4)
    return 37
def shot_C2():
    nok()
    for k in range(16):
        c=O[f'clean{k}']; p=tuple(c.location); lvl=k//4
        kf(c,1,loc=p,rot=(0,0,0)); kf(c,6+(3-lvl)*3,loc=p,rot=(0,0,0)); kf(c,18+(3-lvl)*3,loc=(p[0]+random.uniform(-0.3,0.3),p[1]-random.uniform(0.2,0.6),0.045),rot=(90,0,random.uniform(0,180)))
    cam(35,1.4,[(1,(-0.6,-0.6,0.7),(-0.8,1.0,0.35)),(36,(-0.5,-0.8,0.6),(-0.8,0.9,0.25))],fs=2.6)
    return 36
def shot_D():
    for i,r in enumerate((k0,k1)):
        for f in range(1,62,6): bone_pose(r,f,{'upperarm01.L':(28,0,-30),'upperarm01.R':(28+8*math.sin(f*0.5+i),0,30),'lowerarm01.L':(45,0,0),'lowerarm01.R':(45+12*math.sin(f*0.5+i),0,0),'head':(25,0,(-1)**i*6)})
    for f in (1,30,61): bone_pose(tc,f,{'head':(15,0,-20 if f!=30 else -12),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    for k in range(4): we.prim('sph',(NX-0.2+k*0.13,0.45,Z+0.03),(0.04,0.04,0.035),m=bpy.data.materials['putty'],seg=20)
    for o in O:
        if o.name.startswith('Sphere') and False: pass
    bpy.data.materials['dough0'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.85,0.82,0.72,1)
    cam(30,2.0,[(1,(NX+0.3,-1.5,1.3),(NX,0.6,0.8)),(61,(NX-0.1,-1.2,1.2),(NX,0.6,0.75))],fs=2.8)
    return 61
def shot_E1():
    nok()
    for k in range(4):
        m=we.mat(f'morph{k}',(0.85,0.82,0.72),0.6,bump=(300,0.3),sss=0.15); bc=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
        bc.default_value=(0.85,0.82,0.72,1); bc.keyframe_insert('default_value',frame=1); bc.keyframe_insert('default_value',frame=6+k*6)
        bc.default_value=(*[(0.85,0.08,0.08),(0.95,0.75,0.05),(0.1,0.35,0.85),(0.1,0.65,0.25)][k],1); bc.keyframe_insert('default_value',frame=14+k*6)
        b=we.prim('sph',(SX-0.27+k*0.18,0,0.06),(0.07,0.07,0.06),m=m,seg=24); kf(b,1,scl=(1,1,1)); kf(b,6+k*6,scl=(1,1,1)); kf(b,10+k*6,scl=(1.2,1.2,0.8)); kf(b,14+k*6,scl=(1,1,1))
    cam(45,0.9,[(1,(SX,-0.9,0.3),(SX,0,0.06)),(41,(SX,-0.75,0.25),(SX,0,0.06))],fs=2.4)
    return 41
def shot_E2():
    nok()
    for i in range(7):
        for j in range(6):
            c=can('e',(SX-0.33+i*0.11,0.1,0.056+j*0.125),(i+j)%3); kf(c,1,scl=0.001); kf(c,1+i*2+j*3,scl=0.001); kf(c,4+i*2+j*3,scl=1)
    cam(35,1.1,[(1,(SX+0.2,-1.0,0.35),(SX,0.1,0.35)),(41,(SX,-1.25,0.5),(SX,0.1,0.42))],fs=2.8)
    return 41
def shot_F():
    for i,r in enumerate((k0,k1)):
        for f in range(1,59,6): bone_pose(r,f,{'upperarm01.L':(28,0,-30),'upperarm01.R':(28+8*math.sin(f*0.5+i),0,30),'lowerarm01.L':(45,0,0),'lowerarm01.R':(45+12*math.sin(f*0.5+i),0,0),'head':(22,0,(-1)**i*8)})
    for f in (1,58): bone_pose(tc,f,{'head':(12,0,-15),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    shapes(NX,0.4,22)
    for k in range(3): can('f',(NX-0.55+k*0.11,0.65,Z+0.055),k)
    cam(30,1.8,[(1,(NX+0.15,-0.7,1.0),(NX,0.45,0.6)),(58,(NX+0.4,-1.9,1.4),(NX,0.6,0.85))],fs=2.8)
    return 58
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d34/{OUT}/{SH}',SH)
print('DONE',SH,N)
