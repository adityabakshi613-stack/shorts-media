import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d33/set.blend')
from sh import *
s=bpy.context.scene; random.seed(333); RX,KX,OX=200,300,400; hr,ow=O['hs_rig'],O['ow_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def cpy(n,loc,rot=(0,0,0),sc=1):
    t=O[n]; o=t.copy(); bpy.context.collection.objects.link(o)
    for ch in t.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=o
    o.location=loc; o.rotation_euler=[R(a) for a in rot]; o.scale=(sc,)*3; return o
def sky(st=0.5): hdri('kloofendal_48d_partly_cloudy_puresky',st)
def stand(f,ex={}):
    for k in range(1,f+1,12): bone_pose(hr,k,dict({'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40),'head':(4,0,3*math.sin(k*0.2))},**ex))
def noow(): hide(ow)
def shot_A():
    noow(); sky(0.3); O['sun'].data.color=(1,0.55,0.3); O['sun'].rotation_euler=(R(82),0,R(-60))
    hr.location=(0.5,-2.5,0); hr.rotation_euler=(0,0,R(15)); stand(48)
    cam(40,2.4,[(1,(1.1,-4.8,1.5),(0.5,-2.5,1.5)),(48,(0.9,-4.2,1.6),(0.5,-2.5,1.6))],fs=2.4)
    return 48
def shot_B():
    noow(); sky(0.6); hr.location=(-1,0.2,0); hr.rotation_euler=(0,0,R(10)); stand(65,{'upperarm01.R':(20,0,30),'lowerarm01.R':(40,0,0)})
    cam(26,9,[(1,(6,-10,2.0),(0,2,1.8)),(65,(3,-8,1.8),(0,2,1.8))],fs=5)
    return 65
def shot_C1():
    noow(); hide(hr); sky(0.6)
    for k in range(5):
        c=O[f'hw{k}']; p=tuple(c.location); kf(c,1,loc=p); kf(c,40,loc=(p[0]+30*(1 if k%2 else -1),p[1],0)); linear(c)
    cam(24,20,[(1,(0,-1,2.5),(0,-38,1)),(40,(0,-3,2.2),(0,-38,1))],fs=6)
    return 40
def shot_C2():
    noow(); sky(0.35); O['salesign'].hide_render=False
    for n in ('car1','car2'): hide(O[n])
    for m in ('cwin',): bpy.data.materials[m].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0.05
    hr.location=(2.0,-0.3,0); hr.rotation_euler=(0,0,R(170)); stand(39,{'head':(18,0,0)})
    cam(30,4.5,[(1,(4.5,-4.5,1.6),(1.5,1,1.4)),(39,(3.8,-4.0,1.5),(1.8,1,1.3))],fs=3.2)
    return 39
def shot_C3():
    noow(); hide(hr); hide(O['cheque'])
    cq=O['sscheck']; p=tuple(cq.location); kf(cq,1,loc=(p[0],p[1]+0.3,0.2),rot=(0,0,30)); kf(cq,14,loc=p,rot=(0,0,6))
    cam(40,0.6,[(1,(OX-0.2,-0.5,0.4),(OX-0.25,0,0)),(39,(OX-0.25,-0.42,0.33),(OX-0.25,0,0))],fs=2.4)
    return 39
def shot_D1():
    noow(); hide(hr); sky(0.3); O['sun'].data.color=(1,0.5,0.25); O['sun'].rotation_euler=(R(84),0,R(80))
    c=O['sandcar']; kf(c,1,loc=(RX-20,-1,0)); kf(c,58,loc=(RX+14,-1,0)); linear(c)
    ck=bpy.data.objects['cooker'].copy(); bpy.context.collection.objects.link(ck); ck.scale=(0.9,0.9,0.9); ck.parent=c; ck.location=(0.2,-0.3,0.7)
    cam(30,8,[(1,(RX-10,-8,1.2),(RX-16,-1,0.8)),(58,(RX+8,-8,1.6),(RX+12,-1,0.8))],fs=4)
    return 58
def shot_D2():
    hr.location=(KX-0.2,-0.4,0); hr.rotation_euler=(0,0,R(180)); ow.rotation_euler=(0,0,0)
    for f in range(1,59,10):
        bone_pose(hr,f,{'upperarm01.R':(35,0,30),'lowerarm01.R':(40+10*math.sin(f*0.4),0,0),'upperarm01.L':(0,0,-40),'head':(5,0,0)})
        bone_pose(ow,f,{'head':(5,0,18*math.sin(f*0.7)),'upperarm01.L':(10,0,-38),'upperarm01.R':(10,0,38),'lowerarm01.L':(30,0,0),'lowerarm01.R':(30,0,0)})
    for k in range(5): cpy('drum_t',(KX+0.1+k*0.07,0.4,1.03),(0,0,random.uniform(0,180)))
    cam(30,1.6,[(1,(KX+1.2,-1.6,1.55),(KX+0.1,0.5,1.3)),(58,(KX+0.8,-1.4,1.5),(KX+0.2,0.6,1.3))],fs=2.8)
    return 58
def shot_E1():
    noow(); hide(hr); sky(0.6)
    for k in range(70):
        x,y=random.uniform(-25,25),random.uniform(-38,-6)
        g=bpy.data.objects.new('rs',None); we.link(g)
        b=we.prim('cube',(0,0,0.6),(0.7,0.5,0.6),m=bpy.data.materials.get('rsm') or we.imgmat('rsm','/home/claude/d31/t/stripe.png',0.5,box=True,scale=0.5)); b.parent=g
        rf=we.prim('cube',(0,0,1.25),(0.85,0.65,0.06),m=bpy.data.materials['roofr']); rf.parent=g
        g.location=(x+RX*0+0,y,0); kf(g,1,scl=0.001); kf(g,2+int(k*0.4),scl=0.001); kf(g,5+int(k*0.4),scl=1)
    cam(24,30,[(1,(0,-2,8),(0,-25,0)),(40,(0,4,14),(0,-25,0))],fs=8)
    return 40
def shot_E2():
    noow(); hide(hr); hide(O['sscheck']); cq=O['cheque']; p=tuple(cq.location); kf(cq,1,loc=(p[0]+0.3,p[1],0.25),rot=(0,0,30)); kf(cq,14,loc=p,rot=(0,0,-8))
    for k in range(9): cpy('drum_t',(OX-0.15+random.uniform(-0.15,0.1),random.uniform(-0.15,0.15),0.03),(0,0,random.uniform(0,180)),1.6)
    cam(40,0.6,[(1,(OX+0.3,-0.5,0.4),(OX+0.2,0,0)),(37,(OX+0.25,-0.42,0.33),(OX+0.22,0.02,0))],fs=2.4)
    return 37
def shot_F():
    noow(); sky(0.4); O['sun'].data.color=(1,0.7,0.45); hr.location=(0.5,-2.5,0); hr.rotation_euler=(0,0,R(5)); stand(41,{'head':(-4,0,0)})
    cam(45,2.0,[(1,(0.7,-4.9,1.6),(0.5,-2.5,1.45)),(41,(0.8,-4.4,1.65),(0.5,-2.5,1.5))],fs=2.4)
    return 41
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'C3':shot_C3,'D1':shot_D1,'D2':shot_D2,'E1':shot_E1,'E2':shot_E2,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d33/{OUT}/{SH}',SH)
print('DONE',SH,N)
