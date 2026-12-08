import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d31/set.blend')
from sh import *
s=bpy.context.scene; random.seed(311); KX,MX,DX,OX=100,200,300,400; b0,b1=O['br0_rig'],O['br1_rig']
def kf(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=scl if isinstance(scl,tuple) else (scl,)*3; o.keyframe_insert('scale',frame=f)
def cam(lens,dof,keys,fs=2.4):
    c=we.cam((0,0,0),(0,0,0),lens=lens,dof=dof,fstop=fs); camkeys(c,keys); return c
def cpy(n,loc,rz=0):
    t=O[n]; o=t.copy(); bpy.context.collection.objects.link(o)
    for ch in t.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=o
    o.location=loc; o.rotation_euler=(0,0,R(rz)); return o
def sky(st=0.5): hdri('kloofendal_48d_partly_cloudy_puresky',st)
def nob(): hide(b0); hide(b1)
def shot_A():
    nob(); sky(0.35)
    cam(26,8,[(1,(-3,-12,1.2),(0,3,2.4)),(56,(-1.2,-8,1.6),(0,3,2.4))],fs=5)
    return 56
def shot_B1():
    for i,r in enumerate((b0,b1)):
        r.location=(KX-0.5+1.0*i,1.15,0); r.rotation_euler=(0,0,0)
        for f in range(1,53,6): bone_pose(r,f,{'upperarm01.L':(25,0,-34),'upperarm01.R':(30+10*math.sin(f*0.6+i),0,34),'lowerarm01.L':(35,0,0),'lowerarm01.R':(40+15*math.sin(f*0.6+i),0,0),'head':(20,0,(-1)**i*8),'spine02':(6,0,0)})
    for k in range(4): cpy('burger_t',(KX-0.3+k*0.2,0.45,0.9+0.0),random.uniform(-20,20))
    cam(30,1.8,[(1,(KX+0.8,-1.5,1.5),(KX,0.9,1.2)),(52,(KX+0.4,-1.2,1.45),(KX,0.9,1.2))],fs=2.8)
    return 52
def shot_B2():
    nob(); Z=0.9
    for k in range(6):
        x=KX-0.75+k*0.3; parts=[c for c in O['burger_t'].children]
        g=cpy('burger_t',(x,0.45,Z),0); f0=2+k*7
        for ch in [c for c in bpy.data.objects if c.parent==g]:
            p=tuple(ch.location); kf(ch,1,loc=(p[0],p[1],p[2]+0.4),scl=0.001); kf(ch,f0,loc=(p[0],p[1],p[2]+0.4),scl=0.001); kf(ch,f0+1,scl=1); kf(ch,f0+5,loc=p)
    cam(35,1.1,[(1,(KX-0.9,-0.6,1.15),(KX-0.5,0.45,0.95)),(53,(KX+0.4,-0.6,1.15),(KX+0.3,0.45,0.95))],fs=2.6)
    return 53
def shot_C1():
    nob()
    for k in range(8):
        cup=[o for o in O if o.type=='MESH' and abs(o.location.x-(MX-1.05+k*0.3))<0.01 and abs(o.location.z-0.17)<0.01]
        for c in cup: kf(c,1,rot=(0,0,0)); kf(c,41,rot=(0,0,720*(1 if k%2 else -1))); linear(c)
    cam(30,1.8,[(1,(MX-1.5,-1.3,0.75),(MX-0.4,0.3,0.2)),(41,(MX+0.6,-1.4,0.8),(MX+0.2,0.3,0.2))],fs=3.2)
    return 41
def shot_C2():
    nob(); sky(0.8); c=O['kroc']; kf(c,1,loc=(DX-12,-1,0)); kf(c,41,loc=(DX+10,-1,0)); linear(c)
    cam(30,6,[(1,(DX-5,-7,1.0),(DX-8,-1,0.6)),(41,(DX+4,-7,1.2),(DX+7,-1,0.6))],fs=5)
    return 41
def shot_D1():
    nob(); sky(0.6)
    for o in O:
        if o.name.startswith('car') or o.name in ('sign',): pass
    st=[]
    for k in range(40):
        x,y=random.uniform(-80,80),random.uniform(20,140); src=O['hero']
        g=bpy.data.objects.new('st',None); we.link(g); g.instance_type='NONE'
        cp=cpy('hero',(x,y,0)); kf(cp,1,scl=0.001); kf(cp,2+k,scl=0.001); kf(cp,6+k,scl=1)
    cam(24,40,[(1,(0,-14,6),(0,40,0)),(50,(0,-20,16),(0,50,0))],fs=8)
    return 50
def shot_D2():
    nob(); cq=O['cheque']; p=tuple(cq.location); kf(cq,1,loc=(p[0]-0.4,p[1],0.3),rot=(0,0,30)); kf(cq,18,loc=p,rot=(0,0,-6))
    cash=we.imgmat('cashb','/home/claude/d31/t/bill.png',0.6,box=True,gen=True)
    for k in range(18):
        b=we.prim('cube',(OX+0.25+(k%3)*0.17,0.08+(k//9)*0.08,0.012+0.025*((k//3)%3)),(0.078,0.033,0.012),m=cash,bevel=0.002); kf(b,1,scl=0.001); kf(b,18+k,scl=0.001); kf(b,20+k,scl=1)
    cam(40,0.8,[(1,(OX+0.1,-0.7,0.45),(OX+0.1,0,0.02)),(49,(OX+0.2,-0.55,0.35),(OX+0.2,0.02,0.02))],fs=2.6)
    return 49
def shot_E():
    for i,r in enumerate((b0,b1)):
        r.location=(OX-0.6+1.2*i if False else -0.7+1.4*i,-3.0,0); r.rotation_euler=(0,0,R(180))
        for f in (1,36,73): bone_pose(r,f,{'head':(-15 if f>30 else 0,0,0),'upperarm01.L':(0,0,-40),'upperarm01.R':(0,0,40)})
    sky(0.25)
    for k in range(260):
        a=random.uniform(0,6.28); rr=random.uniform(0,1.4); h=max(0,(1.4-rr))*1.4
        g=cpy('burger_t',(rr*math.cos(a),3+rr*math.sin(a)-2.6,random.uniform(0,h)),random.uniform(0,360)); g.scale=(4,4,4)
        g.rotation_euler=(R(random.uniform(-40,40)),R(random.uniform(-40,40)),R(random.uniform(0,360)))
        kf(g,1,scl=0.001); kf(g,int(1+k*0.2),scl=0.001); kf(g,int(4+k*0.2),scl=4)
    cam(30,4,[(1,(2.5,-7.5,1.5),(0,0.4,1.0)),(73,(3.5,-9.5,2.6),(0,1,1.6))],fs=4)
    return 73
def shot_F():
    nob(); sky(0.05); O['sun'].hide_render=True
    g=bpy.data.materials['glow'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; a=g
    for f,v in ((1,3),(14,3),(15,0.2),(17,3),(22,3),(23,0)): g.default_value=v; g.keyframe_insert('default_value',frame=f)
    l=O['standglow'].data; 
    for f,v in ((1,400),(22,400),(23,0)): l.energy=v; l.keyframe_insert('energy',frame=f)
    cam(28,10,[(1,(2,-9,1.4),(0,3,2.2)),(36,(3,-13,2.0),(0,3,2.4))],fs=5)
    return 36
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F':shot_F}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d31/{OUT}/{SH}',SH)
print('DONE',SH,N)
