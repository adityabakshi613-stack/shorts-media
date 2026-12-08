import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d30/set.blend')
from sh import *
s=bpy.context.scene; random.seed(300); PZ=0.8
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cp(n,loc,rz=0):
    o=O[n+'_t'].copy(); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(0,0,R(rz)); return o
def pop(o,f): kf(o,1,scl=0.001); kf(o,max(1,int(f)),scl=0.001); kf(o,int(f)+2,scl=1)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def shot_A():
    p=cp('penny',(0.8,0,PZ+0.001)); kf(p,1,rot=(0,0,0)); kf(p,62,rot=(0,0,90))
    gl=we.point((0.8,-0.05,PZ+0.08),power=3,color=(1,0.6,0.3),r=0.02)
    cam(35,3.0,[(1,(0,-3.2,1.7),(0,0,0.85)),(62,(0.45,-1.4,1.25),(0.7,0,0.82))],fs=4)
    return 62
def shot_B():
    n=0
    for day in range(10):
        cnt=2**day if day<8 else 0
        pass
    pts=[]
    for k in range(256): pts.append((0.8+((k%16)-7.5)*0.021,((k//16)-7.5)*0.021))
    for k,(x,y) in enumerate(pts):
        lvl=int(math.log2(k)) if k>0 else 0; p=cp('penny',(x,y,PZ+0.001),random.uniform(0,90)); pop(p,2+lvl*6+random.uniform(0,2))
    cam(40,0.6,[(1,(0.8,-0.35,PZ+0.35),(0.8,0,PZ)),(61,(0.8,-0.6,PZ+0.65),(0.8,0,PZ))],fs=4)
    return 61
def stackcol(x,y,n,f0,f1,z0=PZ):
    for k in range(n):
        b=cp('brick',(x,y,z0+0.012+k*0.025),random.uniform(-3,3)); pop(b,f0+(f1-f0)*k/max(1,n))
def shot_C():
    for k in range(120):
        p=cp('penny',(0.8+random.uniform(-0.12,0.12),random.uniform(-0.12,0.12),PZ+0.001+0.0016*random.randint(0,3)),random.uniform(0,90))
    stackcol(0.8,0.0,6,4,30,PZ+0.008)
    cam(35,3.0,[(1,(0,-3.0,1.6),(0,0,0.85)),(42,(0.2,-2.7,1.5),(0.1,0,0.85))],fs=4)
    return 42
def shot_D():
    for i in range(3):
        for j in range(3): stackcol(0.8-0.16+i*0.16,-0.07+j*0.07,14,1+i*3+j,34)
    cam(35,3.0,[(1,(0.2,-3.0,1.5),(0.2,0,1.0)),(41,(0.0,-3.3,1.6),(0,0,1.05))],fs=4)
    return 41
def shot_E():
    for i in range(7):
        for j in range(5):
            n=random.randint(30,60); x=0.8-0.48+i*0.16; y=-0.14+j*0.07
            for k in range(n):
                b=cp('brick',(x,y,PZ+0.012+k*0.025),random.uniform(-3,3)); pop(b,1+k*0.45+random.uniform(0,4))
    cam(28,3.5,[(1,(0,-3.0,1.4),(0.2,0,1.1)),(37,(-0.6,-4.2,2.6),(0.4,0,1.5))],fs=5)
    return 37
def shot_F():
    for i in range(7):
        for j in range(5):
            n=random.randint(30,60); x=0.8-0.48+i*0.16; y=-0.14+j*0.07
            for k in range(n): cp('brick',(x,y,PZ+0.012+k*0.025),random.uniform(-3,3))
    cols=[(1,0.75,0.3),(0.4,1,0.6),(1,0.3,0.4),(0.5,0.7,1),(1,1,1)]
    for b in range(7):
        cx,cz=random.uniform(-2.5,3),random.uniform(3,5); f0=random.randint(1,50); col=random.choice(cols)
        m=we.mat(f'fw{b}',(0,0,0),1,emit=col,es=0); e=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        for ff,v in ((f0,0),(f0+1,60),(f0+12,20),(f0+22,0)): e.default_value=v; e.keyframe_insert('default_value',frame=ff)
        for k in range(50):
            th,ph=random.uniform(0,6.28),random.uniform(-1.2,1.2); d=(math.cos(th)*math.cos(ph),0.3*math.sin(th)*math.cos(ph),math.sin(ph)); r=random.uniform(0.8,1.4)
            sp=we.prim('sph',(cx,4,cz),(1,1,1),m=m,seg=6,radius=0.03)
            kf(sp,f0,loc=(cx,4,cz)); kf(sp,f0+18,loc=(cx+d[0]*r,4+d[1]*r,cz+d[2]*r-0.3))
    for k in range(150):
        c=we.prim('plane',(0,0,0),(0.012,0.02,1),m=we.mat(f'cf{k%5}',random.choice(cols),0.4,emit=random.choice(cols),es=0.6))
        x=random.uniform(-1.2,2.4); kf(c,1,loc=(x,random.uniform(-1,1),3.2),rot=(0,0,0)); kf(c,75,loc=(x+random.uniform(-0.3,0.3),random.uniform(-1,1),random.uniform(0.0,1.2)),rot=(random.uniform(200,900),random.uniform(200,900),0)); linear(c)
    cam(26,4,[(1,(-0.4,-3.0,1.2),(0.6,0,1.6)),(75,(-0.9,-4.2,1.5),(0.6,2,2.6))],fs=5)
    return 75
N={'A':shot_A,'B':shot_B,'C':shot_C,'D':shot_D,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d30/{OUT}/{SH}',SH)
print('DONE',SH,N)
