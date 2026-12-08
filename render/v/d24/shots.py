import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d24/set.blend')
from sh import *
s=bpy.context.scene; random.seed(244); T='/home/claude/d24/t/'
vr,v0,v1=O['vin_rig'],O['vis0_rig'],O['vis1_rig']; ML=O['mona']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def night():
    for n in ('sky',): O[n].data.energy*=0.08
    for o in O:
        if o.type=='LIGHT' and o.data.type=='SPOT': o.data.energy*=0.15
    we.area((0,-3,3),(0,3,1.5),power=120,size=4,color=(0.4,0.5,1),name='moon')
def shot_A():
    hide(vr); hide(v0); hide(v1)
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=1.2,fstop=2.0)
    camkeys(c,[(1,(0.9,-2.6,1.5),(0,3,1.6)),(49,(0.12,1.95,1.6),(0,3,1.6))]); 
    c.data.dof.focus_object=ML
    return 49
def shot_B():
    night(); hide(v0); hide(v1); dp=O['doorpiv']; kf(dp,1,rot=(0,0,0)); kf(dp,14,rot=(0,0,0)); kf(dp,40,rot=(0,0,-70))
    vr.location=(-6.4,1.2,0); vr.rotation_euler=(0,0,R(-90))
    for f in (1,20,59): bone_pose(vr,f,{'head':(0,0,0 if f<20 else -25),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    kf(vr,1,loc=(-6.4,1.2,0)); kf(vr,30,loc=(-6.4,1.2,0)); kf(vr,59,loc=(-5.9,1.2,0))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=2.2,fstop=2.4)
    camkeys(c,[(1,(-4.6,-0.6,1.3),(-6.6,1.0,1.1)),(59,(-4.9,-0.3,1.4),(-6.3,1.1,1.2))])
    return 59
def shot_C1():
    hide(v0); hide(v1); hide(vr); g=O['mglass']; g.parent=ML; g.location=(0,-0.07,0) if False else g.location
    p0=tuple(ML.location); kf(ML,1,loc=p0); kf(ML,8,loc=p0); kf(ML,20,loc=(p0[0],p0[1]-0.25,p0[2]+0.08),rot=(0,0,0)); kf(ML,32,loc=(p0[0]-0.3,p0[1]-0.6,p0[2]-0.25),rot=(10,0,8))
    gp=tuple(g.location); kf(g,1,loc=gp); kf(g,8,loc=gp); kf(g,20,loc=(gp[0],gp[1]-0.25,gp[2]+0.08)); kf(g,32,loc=(gp[0]-0.3,gp[1]-0.6,gp[2]-0.25),rot=(100,0,8))
    for h in [o for o in O if o.name.startswith('hook')]: h.hide_render=False
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=1.4,fstop=2.4)
    camkeys(c,[(1,(1.2,0.4,1.5),(0,3,1.55)),(32,(1.3,0.2,1.45),(-0.1,2.8,1.4))])
    return 32
def shot_C2():
    hide(v0); hide(v1); hide(ML); hide(O['mglass']); dp=O['doorpiv']; dp.rotation_euler=(0,0,R(-80))
    for h in [o for o in O if o.name.startswith('hook')]: h.hide_render=False
    vr.location=(-3,1.0,0); vr.rotation_euler=(0,0,R(90))
    pk=we.prim('cube',(0,0,0),(0.06,0.3,0.4),m=we.mat('smockbulge',(0.28,0.26,0.24),0.8)); attach(pk,vr,'spine03') if 'attach' in dir() else None
    for f in range(1,33,4): bone_pose(vr,f,{'upperarm01.L':(10,0,-36),'upperarm01.R':(10,0,36),'lowerarm01.L':(40,0,0),'lowerarm01.R':(40,0,0),'upperleg01.L':(20*math.sin(f*0.8),0,0),'upperleg01.R':(-20*math.sin(f*0.8),0,0)})
    kf(vr,1,loc=(-1,1.0,0)); kf(vr,32,loc=(-4.2,1.0,0)); linear(vr)
    hide(pk)
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=3,fstop=3.2)
    camkeys(c,[(1,(1.5,-1.0,1.4),(-1,1.2,1.1)),(32,(0.5,-1.2,1.3),(-4,1.2,1.0))])
    return 32
def shot_D1():
    hide(vr); hide(v0); hide(v1)
    for k in range(3):
        m=bpy.data.materials.get(f'news{k}') or we.imgmat(f'news{k}',T+f'news{k}.png',0.8)
        p=we.prim('plane',(0,0,0),(0.35,0.49,1),m=m)
        x,y=200-0.25+k*0.25,-0.1+0.1*k; kf(p,1,loc=(x,y,1.5),rot=(0,0,0),scl=0.01); kf(p,2+k*10,loc=(x,y,1.5),rot=(0,0,0),scl=0.01); kf(p,12+k*10,loc=(x,y,0.003+0.002*k),rot=(0,0,720+random.uniform(-20,20)),scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=30)
    camkeys(c,[(1,(200,-0.4,1.6),(200,0,0)),(42,(200.05,-0.3,1.3),(200,0,0))])
    return 42
def shot_D2():
    hide(vr); hide(ML); hide(O['mglass'])
    for h in [o for o in O if o.name.startswith('hook')]: h.hide_render=False
    for r,f0 in ((v0,0),(v1,5)):
        for f in (1,22,43): bone_pose(r,f,{'head':(-6 if f!=22 else -2,0,(-8 if f<22 else 8)),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=3.0,fstop=3.0)
    camkeys(c,[(1,(0.2,-2.2,1.6),(0,3,1.5)),(43,(-0.3,-1.6,1.55),(0,3,1.5))])
    return 43
def shot_E():
    hide(vr); hide(v0); hide(v1); cl=O['cloth']; p=tuple(cl.location); kf(cl,1,loc=p,rot=(0,0,0)); kf(cl,8,loc=p); kf(cl,22,loc=(p[0]+0.7,p[1]-0.2,0.6),rot=(0,40,0))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.4,fstop=2.6)
    camkeys(c,[(1,(100.9,-0.6,1.4),(100,0.8,0.45)),(34,(100.6,-0.3,1.3),(100,0.8,0.5))])
    return 34
def shot_F():
    hide(vr)
    fl=we.mat('flash',(0,0,0),1,emit=(1,1,1),es=0)
    for k in range(6):
        b=we.prim('sph',(random.uniform(-2.5,2.5),random.uniform(-2.8,-1.5),random.uniform(1.2,2.0)),(1,1,1),m=we.mat(f'fl{k}',(0,0,0),1,emit=(1,1,1),es=0),seg=10,radius=0.03)
        e=b.active_material.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; f=random.randint(8,60)
        for ff,val in ((f-1,0),(f,400),(f+1,0)): e.default_value=val; e.keyframe_insert('default_value',frame=ff)
    for f in (1,33,66): bone_pose(v0,f,{'head':(-4,0,0),'upperarm01.L':(0,0,-40),'upperarm01.R':(40 if f>20 else 0,0,30),'lowerarm01.R':(80 if f>20 else 0,0,0)})
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=2.5,fstop=2.4)
    camkeys(c,[(1,(0,1.95,1.6),(0,3,1.6)),(66,(0.6,-2.4,1.7),(0,3,1.55))])
    c.data.dof.focus_object=ML
    return 66
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d24/{OUT}/{SH}',SH)
print('DONE',SH,N)
