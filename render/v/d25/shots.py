import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d25/set.blend')
from sh import *
s=bpy.context.scene; random.seed(255); LX,OX,YX=1000,2000,3000
mr=O['mcc_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def sky():
    nt=s.world.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(we.phdri('kloofendal_48d_partly_cloudy_puresky'))
    bg=nt.nodes['Background']; nt.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0
def only(*keep):
    for n in ('sun','glight'):
        if n not in keep: O[n].hide_render=True
def boat(x,y,f1,dx):
    h=we.prim('cube',(0,0,0),(2.2,0.7,0.35),m=we.mat('boat',(0.9,0.9,0.92),0.3),bevel=0.2); c=we.prim('cube',(0.3,0,0.5),(0.8,0.55,0.3),m=we.mat('cab',(0.1,0.12,0.15),0.1),bevel=0.1); c.parent=h
    kf(h,1,loc=(x,y,0.7)); kf(h,f1,loc=(x+dx,y,0.7)); linear(h)
def shot_A():
    sky()
    hide(mr); only('sun'); boat(-40,-25,42,25); boat(30,30,42,-20)
    c=we.cam((0,0,0),(0,0,0),lens=24)
    camkeys(c,[(1,(-70,-55,14),(0,0,5)),(42,(-45,-48,9),(5,0,5))])
    return 42
def shot_B1():
    hide(mr); only('glight'); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.58,0.62,1)
    c=we.cam((0,0,0),(0,0,0),lens=26)
    camkeys(c,[(1,(LX-60,-50,6),(LX,0,5)),(38,(LX-50,-42,8),(LX,0,5))])
    return 38
def shot_B2():
    hide(mr); only('glight'); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.55,0.58,0.62,1)
    sg=O['sale']; p=tuple(sg.location); kf(sg,1,rot=(90,0,0)); 
    for f in range(1,39,6): kf(sg,f,rot=(90+3*math.sin(f*0.5),0,2*math.sin(f*0.3)))
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=4,fstop=2.8)
    camkeys(c,[(1,(LX-4,-10,9.2),(LX-2,-5,8.9)),(38,(LX-3,-8,9.0),(LX-2,-5,8.9))])
    return 38
def shot_C():
    only(); 
    for f in (1,20,40,60): bone_pose(mr,f,{'head':(18,0,0),'upperarm01.R':(18,0,36),'lowerarm01.R':(35 if f%40 else 42,0,0),'upperarm01.L':(15,0,-38),'lowerarm01.L':(30,0,0),'spine02':(8,0,0)})
    pen=we.prim('cyl',(0,0,0),(1,1,1),(0,70,0),m=we.mat('pen',(0.05,0.05,0.06),0.2,0.6),seg=12,radius=0.006,depth=0.14)
    kf(pen,1,loc=(OX-0.05,0.47,0.83)); 
    for f in range(4,60,6): kf(pen,f,loc=(OX-0.05+0.04*math.sin(f*0.7),0.46,0.81+0.01*math.sin(f)))
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.4,fstop=2.6)
    camkeys(c,[(1,(OX+0.5,-0.8,1.2),(OX-0.05,0.5,0.85)),(30,(OX+0.35,-0.55,1.1),(OX-0.05,0.5,0.85)),(60,(OX+0.9,-1.3,1.5),(OX,0.9,1.1))])
    return 60
def shot_D1():
    hide(mr); only()
    for k in range(30):
        b=O[f'blk{k}']; p=tuple(b.location)
        kf(b,1,loc=(p[0],p[1],p[2]+3+k*0.12)); kf(b,2+k,loc=(p[0],p[1],p[2]+3+k*0.12)); kf(b,6+k,loc=p)
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=3,fstop=3)
    camkeys(c,[(1,(YX+3,-4,2.2),(YX+0.5,0.3,0.3)),(34,(YX+2,-3.5,1.6),(YX+0.5,0.3,0.3))])
    return 34
def shot_D2():
    sky()
    hide(mr); only('sun'); d=O['azb']
    kf(d,1,loc=(0,0,-9),scl=(1,1,1)); kf(d,30,loc=(0,0,0))
    c=we.cam((0,0,0),(0,0,0),lens=22)
    camkeys(c,[(1,(25,-48,6),(0,0,4)),(34,(20,-42,7),(0,0,4))])
    return 34
def shot_E():
    hide(mr); only(); s.world.node_tree.nodes['Background'].inputs[0].default_value=(0.05,0.06,0.12,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=0.6
    lm=we.mat('lampg',(0,0,0),1,emit=(1,0.75,0.4),es=40)
    for y in (-4.8,4.8):
        for k in range(17): we.prim('sph',(-38+k*4.75,y,10.9),(1,1,1),m=lm,seg=10,radius=0.25)
    for k in range(6):
        cr=we.prim('cube',(0,0,0),(1.0,0.45,0.35),m=we.mat(f'car{k}',random.choice([(0.6,0.05,0.04),(0.1,0.2,0.5),(0.8,0.8,0.82),(0.1,0.1,0.1)]),0.25,0.5),bevel=0.15)
        y=-1.8 if k%2 else 1.8; x0=-40+k*14; kf(cr,1,loc=(x0,y,8.0)); kf(cr,59,loc=(x0+(18 if k%2 else -18),y,8.0)); linear(cr)
    for i in range(5): boat(random.uniform(-60,40),random.choice((-1,1))*random.uniform(12,40),59,random.uniform(10,25))
    we.area((0,0,30),(0,0,0),power=60000,size=80,color=(0.4,0.5,1),name='nite')
    for x in (-30,-15,0,15,30): we.point((x,-6,2),power=3000,color=(1,0.7,0.4),r=0.5)
    c=we.cam((0,0,0),(0,0,0),lens=24)
    camkeys(c,[(1,(50,-50,25),(0,0,6)),(59,(10,-62,18),(-5,0,6))])
    return 59
def shot_F():
    sky()
    only('sun'); mr.location=(-5,-3.2,7.65); mr.rotation_euler=(0,0,R(-20))
    for f in (1,18,37): bone_pose(mr,f,{'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40),'head':(0,0,8 if f==18 else -4)})
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=3,fstop=2.8)
    camkeys(c,[(1,(-4.2,-6.0,9.2),(-5,-3.2,8.9)),(37,(-2,-14,12),(-5,-2,8.5))])
    return 37
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C':shot_C,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d25/{OUT}/{SH}',SH)
print('DONE',SH,N)
