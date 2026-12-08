import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d19/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d19/t/'; random.seed(91); TZ=0.78; OX=20; BC=(0,1.2)
lr=O['lizzie_rig']; dr=O['darrow_rig']
def only(*keep):
    for r in (lr,dr):
        if r not in keep: hide(r)
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
HM=None
def house(loc,hotel=False):
    m=bpy.data.materials.get('hotelr' if hotel else 'houseg') or we.mat('hotelr' if hotel else 'houseg',(0.75,0.06,0.05) if hotel else (0.05,0.5,0.15),0.3,coat=0.6)
    g=bpy.data.objects.new('h',None); we.link(g); w=0.012 if hotel else 0.007
    b=we.prim('cube',(0,0,w*0.8),(w*1.6 if hotel else w,w,w*0.8),m=m,bevel=0.001); b.parent=g
    r=we.prim('cube',(0,0,w*1.5),(w*1.6 if hotel else w,w*0.72,w*0.72),(45,0,0),m=m,bevel=0.001); r.parent=g
    g.location=loc; return g
def token(loc,col):
    t=we.prim('cyl',loc,(1,1,1),m=we.mat('tok'+str(col),col,0.25,0.8,coat=0.5),seg=24,radius=0.01,depth=0.02,smooth=True,bevel=0.002); return t
def dice(loc):
    d=we.prim('cube',loc,(0.008,0.008,0.008),m=we.mat('die',(0.95,0.95,0.92),0.3),bevel=0.002); return d
def note(loc,rot,img='cash'):
    m=bpy.data.materials.get('n'+img) or we.imgmat('n'+img,T+img+'.png',0.6)
    return we.prim('plane',loc,(0.03,0.014,1),(0,0,rot),m=m)
def edge_spots(n):
    pts=[]; S=0.25; c=S*2/11
    for i in range(1,10): pts+= [(BC[0]-S+c*(i+0.5),BC[1]-S+c*0.35),(BC[0]+S-c*0.35,BC[1]-S+c*(i+0.5)),(BC[0]+S-c*(i+0.5),BC[1]+S-c*0.35),(BC[0]-S+c*0.35,BC[1]+S-c*(i+0.5))]
    random.shuffle(pts); return pts[:n]
# ---------------- shots ----------------
def shot_A():
    only()
    for k,(x,y) in enumerate(edge_spots(18)): house((x,y,TZ+0.012),hotel=k%5==0)
    for k,col in enumerate([(0.8,0.7,0.2),(0.7,0.7,0.75),(0.6,0.3,0.1)]): token((BC[0]-0.2+0.05*k,BC[1]-0.21,TZ+0.022),col)
    dice((0.05,1.05,TZ+0.02)); dice((0.08,1.07,TZ+0.02))
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(0.35,0.75,TZ+0.32),(0,1.2,TZ)),(44,(-0.15,0.68,TZ+0.25),(0,1.2,TZ))])
    return 44
def shot_B():
    only(lr); lr.location=(0,2.05,0); lr.rotation_euler=(0,0,0)
    for f in range(1,67,6): bone_pose(lr,f,{'upperarm01.L':(30,0,-34),'upperarm01.R':(35,0,34),'lowerarm01.L':(45,0,0),'lowerarm01.R':(50+6*math.sin(f*0.3),0,0),'spine02':(14,0,0),'head':(24,0,0)})
    pat=we.prim('plane',(0.32,1.0,TZ+0.002),(0.09,0.125,1),(0,0,-15),m=we.imgmat('patent',T+'patent.png',0.7))
    pen=we.prim('cyl',(0.38,0.95,TZ+0.006),(1,1,1),(0,85,30),m=we.mat('pen',(0.05,0.05,0.05),0.2,coat=1.0),seg=12,radius=0.004,depth=0.13)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.4,fstop=2.8)
    camkeys(c,[(1,(0.9,0.0,1.45),(0,1.6,1.15)),(66,(0.65,0.25,1.38),(0.05,1.6,1.15))])
    return 66
def shot_C1():
    only(); toks=[(0.8,0.7,0.2),(0.7,0.7,0.75),(0.6,0.3,0.1),(0.2,0.4,0.8)]
    for k,col in enumerate(toks):
        a=k*math.pi/2+math.pi/4; tx,ty=BC[0]+math.cos(a)*0.16,BC[1]+math.sin(a)*0.16
        token((tx,ty,TZ+0.022),col)
        for j in range(4):
            n=note((BC[0],BC[1],TZ+0.02+j*0.001),random.uniform(0,90)); keyed(n,1,loc=(BC[0],BC[1],TZ+0.02+0.001*(k*4+j))); keyed(n,6+k*3+j,loc=(BC[0],BC[1],TZ+0.02+0.001*(k*4+j)))
            keyed(n,16+k*3+j,loc=(tx+0.04*math.cos(a),ty+0.04*math.sin(a),TZ+0.014+0.0008*j))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.6,fstop=3.2)
    camkeys(c,[(1,(0.05,0.8,TZ+0.45),(0,1.2,TZ)),(39,(-0.05,0.85,TZ+0.38),(0,1.2,TZ))])
    return 39
def shot_C2():
    only(); win=(BC[0]+0.12,BC[1]-0.12); token((win[0],win[1],TZ+0.022),(0.8,0.7,0.2))
    for k,(x,y) in enumerate(edge_spots(14)):
        h=house((x,y,TZ+0.012),hotel=k%4==0); keyed(h,1,loc=(x,y,TZ+0.012)); keyed(h,4+k,loc=(x,y,TZ+0.012))
        keyed(h,14+k,loc=(win[0]+random.uniform(-0.04,0.04),win[1]+random.uniform(-0.04,0.04),TZ+0.012+0.012*(k//5)))
    for k,col in enumerate([(0.7,0.7,0.75),(0.6,0.3,0.1),(0.2,0.4,0.8)]):
        t=token((BC[0]-0.15+0.12*k,BC[1]+0.15,TZ+0.022),col); keyed(t,20+k*3,rot=(0,0,0)); keyed(t,30+k*3,rot=(90,0,0),loc=(t.location.x,t.location.y,TZ+0.023))
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.6,fstop=3.2)
    camkeys(c,[(1,(0.4,0.8,TZ+0.28),(0.05,1.15,TZ)),(39,(0.32,0.88,TZ+0.2),(0.1,1.1,TZ+0.01))])
    return 39
def shot_D():
    only(); bm=bpy.data.materials['b1904']
    for k in range(9):
        b=we.prim('cube',(0,0,0),(0.25,0.25,0.006),m=bm,bevel=0.002); keyed(b,1,loc=(0,1.2,TZ+0.6+k*0.1),scl=0); keyed(b,2+k*2,scl=0); keyed(b,4+k*2,loc=(0,1.2,TZ+0.02+k*0.013),scl=1,rot=(0,0,random.uniform(-8,8)))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.9,fstop=3.2)
    camkeys(c,[(1,(0.55,0.65,TZ+0.25),(0,1.2,TZ+0.08)),(24,(0.45,0.7,TZ+0.28),(0,1.2,TZ+0.1))])
    return 24
def shot_E():
    only(dr); dr.location=(OX,2.35,0); dr.rotation_euler=(0,0,0)
    for f in range(1,57,6): bone_pose(dr,f,{'upperarm01.L':(25,0,-36),'upperarm01.R':(30,0,36),'lowerarm01.L':(45,0,0),'lowerarm01.R':(48,0,0),'spine02':(10,0,0),'head':(14,0,4*math.sin(f*0.2))})
    for k,(x,y) in enumerate(edge_spots(10)): house((x-BC[0]+OX,y-BC[1]+1.75,0.79+0.012),hotel=k%3==0)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.4,fstop=2.8)
    camkeys(c,[(1,(OX-0.9,0.4,1.45),(OX,2.0,1.15)),(56,(OX-0.55,0.65,1.4),(OX,2.0,1.15))])
    return 56
def shot_F1():
    only(); s.world.node_tree.nodes['Background'].inputs[1].default_value=1.0
    for k in range(160):
        n=note((OX+random.uniform(-0.35,0.35),1.75+random.uniform(-0.3,0.25),0.8+random.uniform(0,0.06)),random.uniform(0,180)); n.rotation_euler[0]=R(random.uniform(-15,15))
        z=n.location.z; keyed(n,1,loc=(n.location.x,n.location.y,z+1.2)); keyed(n,4+k//8,loc=(n.location.x,n.location.y,z+1.2)); keyed(n,10+k//8,loc=(n.location.x,n.location.y,z))
    c=we.cam((0,0,0),(0,0,0),lens=28,dof=1.0,fstop=3.2)
    camkeys(c,[(1,(OX+0.6,0.95,1.25),(OX,1.75,0.85)),(26,(OX+0.45,1.05,1.2),(OX,1.75,0.85))])
    return 26
def shot_F2():
    only(); O['board'].location.z-=5; n=note((0,1.2,TZ+0.001),-10,'note500'); n.scale=(2,2,1)
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.35,fstop=2.0)
    camkeys(c,[(1,(0.05,0.95,TZ+0.2),(0,1.2,TZ)),(28,(0.02,1.0,TZ+0.16),(0,1.2,TZ))])
    for nm in ('key','rim'): O[nm].data.energy*=0.4
    return 28
def shot_G():
    only(); h=house((BC[0]+0.1,BC[1]-0.05,TZ+0.012),hotel=True); h.scale=(1.3,1.3,1.3)
    token((BC[0]-0.05,BC[1]-0.08,TZ+0.022),(0.8,0.7,0.2))
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.3,fstop=2.0)
    camkeys(c,[(1,(0.25,0.95,TZ+0.12),(0.1,1.15,TZ+0.02)),(33,(0.2,1.0,TZ+0.09),(0.1,1.15,TZ+0.02))]); c.data.dof.focus_object=h
    return 33
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E':shot_E,'F1':shot_F1,'F2':shot_F2,'G':shot_G}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d19/{OUT}/{SH}',SH)
print('DONE',SH,N)
