import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d21/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d21/t/'; random.seed(211); TZ=0.79
pr=O['ponzi_rig']
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3 if not isinstance(scl,tuple) else scl; o.keyframe_insert('scale',frame=f)
def gold(): return bpy.data.materials.get('gcoin') or we.mat('gcoin',(0.75,0.5,0.15),0.35,1.0,bump=(140,0.6))
def coin(loc): return we.prim('cyl',loc,(1,1,1),m=gold(),seg=32,radius=0.016,depth=0.004,bevel=0.0007,smooth=True)
def stackm():
    m=bpy.data.materials.get('stackm')
    if m: return m
    m=we.mat('stackm',(0.75,0.5,0.15),0.35,1.0); nt=m.node_tree; w=nt.nodes.new('ShaderNodeTexWave'); w.wave_type='BANDS'; w.bands_direction='Z'; w.inputs['Scale'].default_value=60
    tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],w.inputs['Vector']); b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=0.6
    nt.links.new(w.outputs['Fac'],b.inputs['Height']); nt.links.new(b.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal']); return m
def pyramid(cx,cy,levels=6):
    out=[]
    for lv in range(levels):
        n=levels-lv
        for i in range(n):
            for j in range(n):
                st=we.prim('cyl',(cx+(i-(n-1)/2)*0.034,cy+(j-(n-1)/2)*0.034,TZ+0.011+lv*0.022),(1,1,1),m=stackm(),seg=32,radius=0.016,depth=0.021,bevel=0.0007,smooth=True)
                out.append((lv,st))
    return out
def bills(loc,n,spread=0.05):
    m=bpy.data.materials.get('bill') or we.mat('bill',(0.26,0.34,0.24),0.7,bump=(150,0.1))
    return [we.prim('cube',(loc[0]+random.uniform(-spread,spread),loc[1]+random.uniform(-spread,spread),loc[2]+k*0.0012),(0.075,0.033,0.0005),(0,0,random.uniform(0,180)),m=m) for k in range(n)]
def card(img,loc,sz,rot=(0,0,0),name='c'):
    return we.prim('plane',loc,sz,rot,m=bpy.data.materials.get(img) or we.imgmat(img,T+img+'.png',0.6),name=name)
def hide_ponzi(): hide(pr)
# ---------------- shots ----------------
def shot_A():
    hide_ponzi(); py=pyramid(0,1.7,6)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.45,fstop=2.4)
    camkeys(c,[(1,(0.12,1.3,TZ+0.12),(0,1.7,TZ+0.02)),(27,(0.05,1.38,TZ+0.1),(0,1.7,TZ+0.02))])
    return 27
def shot_B1():
    pr.location=(0,2.45,0); pr.rotation_euler=(0,0,0)
    for f in range(1,38,6): bone_pose(pr,f,{'upperarm01.L':(25,0,-36),'upperarm01.R':(30,0,36),'lowerarm01.L':(40,0,0),'lowerarm01.R':(45+10*math.sin(f*0.4),0,0),'head':(4,0,6*math.sin(f*0.25)),'spine02':(-4,0,0)})
    bills((0.3,1.65,TZ),20)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.4,fstop=2.8)
    camkeys(c,[(1,(0.75,0.5,1.45),(0,2.3,1.25)),(37,(0.55,0.7,1.42),(0,2.3,1.3))])
    return 37
def shot_B2():
    hide_ponzi(); a=bills((-0.12,1.7,TZ),10,0.0); b=[]
    for k in range(15):
        n=we.prim('cube',(0.12,1.7,TZ+k*0.0012),(0.075,0.033,0.0005),(0,0,random.uniform(-4,4)),m=bpy.data.materials['bill'])
        keyed(n,1,scl=0); keyed(n,8+k,scl=0); keyed(n,10+k,scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.5,fstop=2.8)
    camkeys(c,[(1,(0.0,1.3,TZ+0.2),(0,1.7,TZ)),(38,(0.0,1.36,TZ+0.16),(0,1.7,TZ))])
    return 38
def shot_C1():
    hide_ponzi()
    for k in range(6):
        cp=card('coupon',(0,1.7,TZ+0.002),(0.06,0.036,1)); keyed(cp,1,loc=(0.4,1.4,TZ+0.25),rot=(40,0,80)); keyed(cp,4+k*3,loc=(0.4,1.4,TZ+0.25)); keyed(cp,12+k*3,loc=(-0.1+k*0.04,1.7+0.01*k,TZ+0.002+k*0.0005),rot=(0,0,random.uniform(-15,15)))
    we.ph('Globe_01' if False else 'mantel_clock_01',loc=(0.45,1.95,TZ),rot=(0,0,200)) if False else None
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.5,fstop=2.8)
    camkeys(c,[(1,(0.1,1.3,TZ+0.25),(0.0,1.7,TZ)),(39,(0.05,1.35,TZ+0.2),(0.0,1.7,TZ))])
    return 39
def shot_C2():
    hide_ponzi(); cp=card('coupon',(0,1.7,TZ+0.002),(0.06,0.036,1))
    keyed(cp,1,rot=(0,0,0),loc=(0,1.7,TZ+0.002)); keyed(cp,10,rot=(0,0,0)); keyed(cp,16,rot=(0,180,0),loc=(0,1.7,TZ+0.05)); keyed(cp,17,scl=1); keyed(cp,18,scl=0)
    for k in range(6):
        st=card('stamp',(0,1.7,TZ+0.003),(0.02,0.024,1)); keyed(st,1,scl=0); keyed(st,17,scl=0,loc=(0,1.7,TZ+0.05)); keyed(st,24+k,scl=1,loc=(-0.08+k*0.032,1.7+0.01*math.sin(k),TZ+0.002+k*0.0003),rot=(0,0,random.uniform(-10,10)))
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.35,fstop=2.4)
    camkeys(c,[(1,(0.05,1.42,TZ+0.16),(0,1.7,TZ+0.01)),(40,(0.02,1.46,TZ+0.13),(0,1.7,TZ+0.01))])
    return 40
def shot_D():
    pr.location=(0,2.45,0)
    bone_pose(pr,1,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(-6,0,-20)})
    for k in range(40):
        n=we.prim('cube',(0,0,0),(0.075,0.033,0.0005),m=bpy.data.materials.get('bill') or we.mat('bill',(0.26,0.34,0.24),0.7,bump=(150,0.1)))
        f0=1+k; x=0.95+random.uniform(-0.1,0.1); y=1.25+random.uniform(-0.1,0.1)
        keyed(n,f0,loc=(0.95,1.25,1.4),rot=(random.uniform(0,180),random.uniform(0,180),0)); keyed(n,f0+8,loc=(x,y,0.4+k*0.004),rot=(random.uniform(-20,20),0,random.uniform(0,180)))
    for x in (-1.6,1.6):
        cr=O[f'crowd{x}']; keyed(cr,1,loc=(x,3.47,1.35)); keyed(cr,44,loc=(x+0.15,3.47,1.35))
    c=we.cam((0,0,0),(0,0,0),lens=26,dof=2.4,fstop=3.5)
    camkeys(c,[(1,(1.9,-0.2,1.3),(0.6,2.6,1.1)),(44,(1.6,0.2,1.25),(0.3,2.8,1.2))])
    return 44
def shot_E():
    hide_ponzi(); py=pyramid(0,1.7,6)
    for lv,cn in py:
        if lv==0: keyed(cn,1,scl=1); keyed(cn,6+random.randint(0,30),scl=1)
        if lv==5: keyed(cn,1,loc=tuple(cn.location)); keyed(cn,30,loc=tuple(cn.location)); keyed(cn,44,loc=(0.35,1.5,TZ+0.011))
    new=[coin((-0.4+random.uniform(-0.05,0.05),1.5+random.uniform(-0.05,0.05),TZ+0.002+k*0.0045)) for k in range(10)]
    for k,cn in enumerate(new): keyed(cn,1,loc=(-0.4,1.4,TZ+0.25)); keyed(cn,6+k*2,loc=(-0.4,1.4,TZ+0.25)); keyed(cn,12+k*2,loc=(-0.0+random.uniform(-0.08,0.08),1.7+random.uniform(-0.08,0.08),TZ+0.002))
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(-0.1,1.18,TZ+0.28),(0,1.65,TZ+0.02)),(49,(0.15,1.2,TZ+0.25),(0.05,1.65,TZ+0.02))])
    return 49
def shot_F1():
    hide_ponzi(); np=card('paper',(0,1.7,TZ+0.004),(0.13,0.175,1),(0,0,-6))
    keyed(np,1,loc=(0,1.6,TZ+0.45),rot=(70,0,150),scl=0.4); keyed(np,9,loc=(0,1.7,TZ+0.004),rot=(0,0,-6),scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(0.05,1.22,1.32),(0,1.72,TZ)),(26,(0.03,1.3,1.22),(0,1.72,TZ))])
    return 26
def shot_F2():
    hide_ponzi(); py=pyramid(0,1.7,6)
    for lv,cn in py:
        p0=tuple(cn.location); keyed(cn,1,loc=p0,rot=(0,0,0)); keyed(cn,3+(5-lv),loc=p0)
        ang=random.uniform(0,6.28); r=random.uniform(0.05,0.3)
        keyed(cn,12+(5-lv),loc=(p0[0]+math.cos(ang)*r,p0[1]+math.sin(ang)*r,TZ+0.016),rot=(90,0,random.uniform(0,360)))
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(0.1,1.2,TZ+0.3),(0,1.7,TZ+0.02)),(20,(0.12,1.15,TZ+0.36),(0,1.7,TZ+0.0))])
    return 20
def shot_G():
    hide_ponzi(); cp=card('coupon',(0,1.7,TZ+0.002),(0.06,0.036,1),(0,0,-8))
    for k in range(3): coin((0.09+k*0.01,1.66,TZ+0.002+k*0.0045))
    c=we.cam((0,0,0),(0,0,0),lens=60,dof=0.28,fstop=2.0)
    camkeys(c,[(1,(0.02,1.48,TZ+0.11),(0.02,1.7,TZ)),(32,(0.0,1.5,TZ+0.09),(0.02,1.7,TZ))]); c.data.dof.focus_object=cp
    for nm in ('key',): O[nm].data.energy*=0.6
    return 32
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E':shot_E,'F1':shot_F1,'F2':shot_F2,'G':shot_G}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d21/{OUT}/{SH}',SH)
print('DONE',SH,N)
