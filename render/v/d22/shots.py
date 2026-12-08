import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d22/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d22/t/'; random.seed(222); WX,GX=80,40
br=O['boy_rig']; CZ=0.62   # crate top approx
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def crate_top():
    cr=[o for o in O if o.name.startswith('wooden_crate_01') and o.type=='EMPTY'][0]; bpy.context.view_layer.update()
    from mathutils import Vector as Vv
    pts=[o.matrix_world@Vv(c) for o in cr.children_recursive if o.type=='MESH' for c in o.bound_box]
    return max(p[2] for p in pts), cr.location
def pack(k,loc,rot=0,sz=(0.04,0.026,0.008)):
    m=bpy.data.materials.get(f'pk{k}') or we.imgmat(f'pk{k}',T+f'pack{k}.png',0.5,box=True,gen=True)
    return we.prim('cube',loc,sz,(0,0,rot),m=m,bevel=0.002)
def snowfall(n=160,f1=60,area=(-3,3,-1,6)):
    sm=we.mat('flake',(1,1,1),0.4,emit=(1,1,1),es=0.5)
    for i in range(n):
        x,y=random.uniform(area[0],area[1]),random.uniform(area[2],area[3]); z0=random.uniform(1,4); f=we.prim('sph',(x,y,z0),(1,1,1),m=sm,seg=6,radius=0.008)
        keyed(f,1,loc=(x,y,z0)); keyed(f,f1,loc=(x+random.uniform(-0.3,0.3),y,z0-random.uniform(1.2,2.0))); linear(f)
# ---------------- shots ----------------
def shot_A():
    hide(br); top,cl=crate_top(); snowfall(200,54)
    for k in range(6): pack(0,(cl.x-0.1+k*0.05,cl.y-0.05+0.02*(k%2),top+0.008+0.016*(k%3)),random.uniform(-15,15))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.9,fstop=2.8)
    camkeys(c,[(1,(cl.x+0.9,cl.y-1.2,top+0.35),(cl.x,cl.y,top+0.05)),(54,(cl.x+0.4,cl.y-0.75,top+0.25),(cl.x,cl.y,top+0.04))])
    return 54
def shot_B1():
    top,cl=crate_top(); br.location=(cl.x-0.15,cl.y+0.65,0); br.rotation_euler=(0,0,0); snowfall(150,36)
    for f in range(1,37,6): bone_pose(br,f,{'upperarm01.L':(30,0,-36),'upperarm01.R':(40,0,36),'lowerarm01.L':(40,0,0),'lowerarm01.R':(50,0,0),'head':(16,0,4*math.sin(f*0.3)),'spine02':(6,0,0)})
    for k in range(8): pack(0,(cl.x-0.12+k*0.035,cl.y-0.02,top+0.008+0.016*(k%2)),random.uniform(-10,10))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.3,fstop=2.8)
    camkeys(c,[(1,(cl.x+0.8,cl.y-1.1,1.05),(cl.x-0.1,cl.y+0.4,0.8)),(36,(cl.x+0.6,cl.y-0.9,1.0),(cl.x-0.1,cl.y+0.4,0.8))])
    return 36
def shot_B2():
    hide(br); top,cl=crate_top()
    for k in range(6): pack(0,(cl.x-0.1+k*0.04,cl.y,top+0.008),random.uniform(-10,10))
    cm=we.mat('ore',(0.72,0.45,0.25),0.3,1.0,bump=(120,0.5))
    for k in range(9):
        co=we.prim('cyl',(0,0,0),(1,1,1),m=cm,seg=24,radius=0.011,depth=0.0025,bevel=0.0006,smooth=True); x,y=cl.x+0.1+random.uniform(-0.03,0.03),cl.y-0.06+random.uniform(-0.03,0.03)
        keyed(co,1,loc=(x,y,top+0.5)); keyed(co,4+k*3,loc=(x,y,top+0.5)); keyed(co,9+k*3,loc=(x,y,top+0.002+0.0026*k),rot=(random.uniform(-5,5),0,random.uniform(0,90)))
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.35,fstop=2.4)
    camkeys(c,[(1,(cl.x+0.25,cl.y-0.4,top+0.2),(cl.x+0.05,cl.y-0.03,top+0.01)),(38,(cl.x+0.2,cl.y-0.35,top+0.16),(cl.x+0.05,cl.y-0.03,top+0.01))])
    return 38
def shot_C():
    hide(br); top,cl=crate_top()
    for j,k in enumerate((1,2,3)):
        for i in range(4):
            p=pack(k,(cl.x-0.15+j*0.15,cl.y-0.05+i*0.0,top+0.008+i*0.017),random.uniform(-12,12)); keyed(p,1,scl=0); keyed(p,4+j*10+i*2,scl=0); keyed(p,7+j*10+i*2,scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.5,fstop=2.8)
    camkeys(c,[(1,(cl.x-0.25,cl.y-0.55,top+0.25),(cl.x,cl.y-0.05,top+0.02)),(36,(cl.x+0.25,cl.y-0.55,top+0.22),(cl.x,cl.y-0.05,top+0.02))])
    return 36
def shot_D1():
    hide(br); top,cl=crate_top()
    for k,ch in enumerate('IKEA'):
        b=we.prim('cube',(0,0,0),(0.04,0.04,0.04),m=bpy.data.materials.get('L'+ch) or we.imgmat('L'+ch,T+f'L{ch}.png',0.6,box=True,gen=True),bevel=0.004)
        x=cl.x-0.135+k*0.09; keyed(b,1,loc=(x,cl.y-0.05,top+0.6),rot=(random.uniform(-90,90),random.uniform(-90,90),0)); keyed(b,4+k*5,loc=(x,cl.y-0.05,top+0.6)); keyed(b,12+k*5,loc=(x,cl.y-0.05,top+0.04),rot=(0,0,0))
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.5,fstop=2.8)
    camkeys(c,[(1,(cl.x,cl.y-0.65,top+0.12),(cl.x,cl.y-0.05,top+0.06)),(35,(cl.x,cl.y-0.55,top+0.1),(cl.x,cl.y-0.05,top+0.06))])
    return 35
def shot_D2():
    hide(br); snowfall(250,36,(-6,6,-3,12))
    c=we.cam((0,0,0),(0,0,0),lens=26)
    camkeys(c,[(1,(4,-6,1.8),(0,8,2)),(36,(2.5,-7,3.2),(0,9,2))])
    return 36
def shot_E1():
    hide(br); wd=we.pbr('pine','brown_planks_05',scale=1.5,tint=(0.95,0.8,0.6)); X,Y=GX+1.2,-1.0
    top=we.prim('cube',(X,Y,0.75),(0.5,0.32,0.02),m=wd,bevel=0.004)
    legs=[]
    for sx in (-1,1):
        for sy in (-1,1):
            l=we.prim('cube',(X+sx*0.44,Y+sy*0.26,0.37),(0.025,0.025,0.36),m=wd); legs.append(l)
    for i,l in enumerate(legs):
        p0=tuple(l.location); keyed(l,1,loc=p0,rot=(0,0,0)); keyed(l,4+i*4,loc=p0,rot=(0,0,0)); keyed(l,8+i*4,loc=(p0[0],p0[1],p0[2]-0.05),rot=(0,0,720))
        keyed(l,14+i*4,loc=(X-0.3+i*0.2,Y-0.45,0.03),rot=(90,0,0))
    keyed(top,1,loc=(X,Y,0.75),rot=(0,0,0)); keyed(top,26,loc=(X,Y,0.75)); keyed(top,36,loc=(X,Y,0.05),rot=(0,0,0))
    bxo=we.prim('cube',(X,Y,0.06),(0.53,0.35,0.06),m=bpy.data.materials['flatbox']); keyed(bxo,1,scl=0); keyed(bxo,36,scl=0); keyed(bxo,40,scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.4,fstop=3.2)
    camkeys(c,[(1,(X+1.2,Y-1.3,1.3),(X,Y,0.5)),(41,(X+1.0,Y-1.1,1.0),(X,Y-0.1,0.3))])
    return 41
def shot_E2():
    hide(br); X,Y=GX,1.2
    bxo=we.prim('cube',(0,0,0),(0.53,0.35,0.06),m=bpy.data.materials['flatbox'])
    keyed(bxo,1,loc=(GX+0.5,-1.4,0.06),rot=(0,0,0)); keyed(bxo,14,loc=(GX+0.5,-0.4,0.8),rot=(0,0,90)); keyed(bxo,26,loc=(GX,0.3,0.78),rot=(0,0,90))
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=2.0,fstop=3.2)
    camkeys(c,[(1,(GX+2.2,-2.4,1.5),(GX+0.2,0.4,0.7)),(38,(GX+1.7,-2.0,1.3),(GX,0.5,0.7))])
    return 38
def shot_F():
    hide(br); s.world.node_tree.nodes['Background'].inputs[1].default_value=0.2
    c=we.cam((0,0,0),(0,0,0),lens=22)
    camkeys(c,[(1,(WX,-6,1.0),(WX,10,2.5)),(53,(WX,14,4.0),(WX,30,3))]); linear(c)
    return 53
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C':shot_C,'D1':shot_D1,'D2':shot_D2,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d22/{OUT}/{SH}',SH)
print('DONE',SH,N)
