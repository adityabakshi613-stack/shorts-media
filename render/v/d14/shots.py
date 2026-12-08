import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d14/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d14/t/'; random.seed(41); TZ=0.86; EX=30
_kp={}
def kp_phone(loc,rot=(0,0,0),lit=False,name='kp'):
    # generic candy-bar keypad phone: bevelled body + printed face
    key='lit' if lit else 'off'
    if key not in _kp:
        _kp[key]=(we.mat('kpbody',(0.08,0.1,0.16),0.3,0.5,coat=0.8), we.imgmat('kpface'+key,T+('kp_lit.png' if lit else 'kp.png'),0.25,emit=0.4 if lit else 0.0))
    body,face=_kp[key]
    g=bpy.data.objects.new(name,None); we.link(g)
    b=we.prim('cube',(0,0,0),(0.024,0.055,0.009),m=body,bevel=0.007); b.parent=g
    f=we.prim('plane',(0,0,0.0092),(0.021,0.052,1),m=face); f.parent=g
    g.location=loc; g.rotation_euler=[R(a) for a in rot]; return g
def touch_phone(loc,rot=(0,0,0)):
    g=bpy.data.objects.new('touch',None); we.link(g)
    b=we.prim('cube',(0,0,0),(0.03,0.058,0.0055),m=we.mat('tbody',(0.03,0.03,0.035),0.2,0.9,coat=1.0),bevel=0.008); b.parent=g
    sc=we.prim('plane',(0,0,0.0057),(0.027,0.052,1),m=we.imgmat('tscreen',T+'phone.png',0.05,emit=1.6)); sc.parent=g
    g.location=loc; g.rotation_euler=[R(a) for a in rot]; return g
def paper(loc,rot=(0,0,0),name='paper'):
    return we.prim('plane',loc,(0.105,0.148,1),rot,m=we.imgmat('papr',T+'paper.png',0.8),name=name)
def pyramid(cx,cy,levels=6,lit=False):
    ps=[]
    for lv in range(levels):
        n=levels-lv
        for i in range(n):
            x=cx+(i-(n-1)/2)*0.052; z=TZ+0.055+lv*0.112
            ps.append(kp_phone((x,cy,z),(90,0,0),lit=lit and (lv+i)%3==0))
    return ps
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3; o.keyframe_insert('scale',frame=f)
# ---------------- shots ----------------
def shot_A():
    ps=pyramid(0,1.2,7,lit=True)
    pp=paper((0.0,1.0,TZ+1.1),(70,10,0)); keyed(pp,1,rot=(70,10,0),loc=(0.0,1.0,TZ+1.1)); keyed(pp,30,loc=(0.0,1.0,TZ+1.1))
    keyed(pp,44,loc=(0.03,0.95,TZ+0.45),rot=(85,-20,15))
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=1.0,fstop=2.8)
    camkeys(c,[(1,(0.25,0.15,TZ+0.25),(0,1.2,TZ+0.35)),(44,(0.12,0.45,TZ+0.32),(0,1.2,TZ+0.38))])
    return 44
def shot_B():
    s.world=bpy.data.worlds['skyw']
    for n in ('winlight','key','fill','lampflame'): O[n].hide_render=True
    sun=bpy.data.lights.new('sun','SUN'); sun.energy=2.2; sun.color=(1,0.78,0.55); so=bpy.data.objects.new('sun',sun); we.link(so); so.rotation_euler=(R(80),0,R(200))
    w=O['wheel']; w.rotation_euler=(0,R(90),0); keyed(w,1,rot=(0,90,0)); keyed(w,51,rot=(0,90,-75)); linear(w)
    rv=bpy.data.materials['water'].node_tree.nodes; tex=[n for n in rv if n.type=='TEX_NOISE'][0]
    try:
        tex.noise_dimensions='4D'; tex.inputs['W'].default_value=0; tex.inputs['W'].keyframe_insert('default_value',frame=1); tex.inputs['W'].default_value=2; tex.inputs['W'].keyframe_insert('default_value',frame=51); linear(bpy.data.materials['water'].node_tree)
    except Exception: pass
    c=we.cam((0,0,0),(0,0,0),lens=26)
    camkeys(c,[(1,(EX+6.5,-3.2,1.1),(EX,1.8,1.7)),(51,(EX+5.2,-2.4,1.0),(EX,1.8,1.7))])
    return 51
def shot_C():
    boot=bpy.data.objects.new('boot',None); we.link(boot)
    rub=we.mat('rubber',(0.02,0.02,0.02),0.35,coat=0.4)
    leg=we.prim('cyl',(0,0,0.11),(1,1,1),m=rub,seg=24,radius=0.045,depth=0.22,smooth=True); leg.parent=boot
    ft=we.prim('cube',(0,-0.045,0.025),(0.045,0.085,0.025),m=rub,bevel=0.02); ft.parent=boot
    sole=we.prim('cube',(0,-0.045,0.004),(0.048,0.09,0.006),m=we.mat('sole',(0.5,0.08,0.05),0.6),bevel=0.004); sole.parent=boot
    keyed(boot,1,loc=(-0.35,1.2,TZ+0.6),rot=(10,0,30)); keyed(boot,4,loc=(-0.35,1.2,TZ+0.6)); keyed(boot,9,loc=(-0.35,1.2,TZ),rot=(0,0,20)); keyed(boot,11,loc=(-0.35,1.2,TZ+0.012)); keyed(boot,13,loc=(-0.35,1.2,TZ))
    sp=bpy.data.objects.new('spool',None); we.link(sp)
    for z in (-0.04,0.04): d=we.prim('cyl',(0,0,z),(1,1,1),m=we.pbr('spoolw','dark_wood',scale=4,tint=(0.8,0.6,0.4)),seg=32,radius=0.08,depth=0.01); d.parent=sp
    core=we.prim('cyl',(0,0,0),(1,1,1),m=we.mat('cable',(0.75,0.35,0.1),0.35,0.9,bump=(60,0.4)),seg=32,radius=0.06,depth=0.075,smooth=True); core.parent=sp
    keyed(sp,1,loc=(0.6,1.2,TZ+0.08),rot=(90,0,90)); keyed(sp,12,loc=(0.6,1.2,TZ+0.08),rot=(90,0,90)); keyed(sp,22,loc=(0.02,1.2,TZ+0.08),rot=(90,-360,90))
    ph=kp_phone((0.32,1.15,TZ+0.6),(0,0,-20),lit=True); keyed(ph,1,loc=(0.32,1.15,TZ+0.6)); keyed(ph,24,loc=(0.32,1.15,TZ+0.6),rot=(30,0,-20)); keyed(ph,30,loc=(0.32,1.15,TZ+0.009),rot=(0,0,-20)); keyed(ph,32,loc=(0.32,1.15,TZ+0.016)); keyed(ph,34,loc=(0.32,1.15,TZ+0.009))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.9,fstop=2.8)
    camkeys(c,[(1,(-0.45,0.45,TZ+0.32),(-0.3,1.2,TZ+0.08)),(36,(0.4,0.45,TZ+0.3),(0.2,1.2,TZ+0.06))])
    return 36
def shot_D():
    gx,gy,gz=0.0,1.2,TZ+0.32; bm=we.mat('brass',(0.78,0.56,0.25),0.22,1.0)
    we.prim('cyl',(gx,gy,TZ+0.015),(1,1,1),m=bm,seg=40,radius=0.09,depth=0.03,smooth=True); we.prim('cyl',(gx,gy,TZ+0.12),(1,1,1),m=bm,seg=16,radius=0.008,depth=0.2)
    ring=we.prim('torus',(gx,gy,gz),(1,1,1),m=bm,major_radius=0.235,minor_radius=0.006); ring.rotation_euler=(0,R(90),R(20))
    em=we.imgmat('earth',T+'antique_earth.jpg',0.35)
    gl=we.prim('sph',(gx,gy,gz),(1,1,1),m=em,seg=96,radius=0.22,smooth=True)
    keyed(gl,1,rot=(23,0,-150)); keyed(gl,62,rot=(23,0,-30)); linear(gl)
    from PIL import Image
    import numpy as np
    land=np.asarray(Image.open(T+'land.png').convert('L'))>128; H,W=land.shape
    dm=we.mat('dot',(0.2,1,0.5),0.3,emit=(0.15,1.0,0.45),es=16); pts=[]
    while len(pts)<170:
        u,v=random.random(),random.random()
        if land[int(v*(H-1)),int(u*(W-1))] and 0.12<v<0.82: pts.append((u,v))
    for i,(u,v) in enumerate(pts):
        lon=(u-0.5)*2*math.pi; lat=(0.5-v)*math.pi; r=0.2215
        d=we.prim('sph',(0,0,0),(1,1,1),m=dm,seg=8,radius=0.0035); d.parent=gl
        d.location=(r*math.cos(lat)*math.cos(lon+math.pi),r*math.cos(lat)*math.sin(lon+math.pi),r*math.sin(lat))
        f0=4+int(i*0.25); keyed(d,f0,scl=0); keyed(d,f0+3,scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.75,fstop=2.4)
    camkeys(c,[(1,(0.4,0.5,gz+0.12),(gx,gy,gz)),(62,(-0.25,0.45,gz+0.06),(gx,gy,gz))])
    we.area((0.7,0.7,gz+0.6),(gx,gy,gz),power=40,size=0.5,color=(1,0.85,0.65),name='gkey')
    return 62
def shot_E():
    for n in ('winlight','key','fill'): O[n].data.energy*=0.2
    tp=touch_phone((0,1.6,TZ+0.006)); keyed(tp,1,loc=(0,1.6,TZ+0.006),rot=(0,0,25)); keyed(tp,18,loc=(0,1.2,TZ+0.006),rot=(0,0,0))
    we.spot((0,1.2,TZ+1.4),(0,1.2,TZ),power=180,angle=18,blend=0.4,color=(1,0.95,0.9),r=0.02,name='hero')
    kp_phone((-0.16,1.25,TZ+0.009),(0,0,15)); kp_phone((0.17,1.18,TZ+0.009),(0,0,-12))
    c=we.cam((0,0,0),(0,0,0),lens=45,dof=0.5,fstop=2.0)
    camkeys(c,[(1,(0.05,0.88,TZ+0.25),(0,1.25,TZ)),(35,(0.02,0.95,TZ+0.18),(0,1.2,TZ))]); c.data.dof.focus_object=tp
    return 35
def shot_F():
    ps=pyramid(0,1.2,7)
    for i,p in enumerate(ps):
        lv=round((p.location.z-TZ-0.055)/0.112); f0=4+(6-lv)*2+random.randint(0,3)
        keyed(p,f0,loc=tuple(p.location),rot=(90,0,0))
        x=p.location.x*2.4+random.uniform(-0.25,0.25); y=1.2+random.uniform(-0.35,0.25)
        keyed(p,f0+12,loc=(x,y,TZ+0.009),rot=(random.choice([0,180]),0,random.uniform(0,360)))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.1,fstop=2.8)
    camkeys(c,[(1,(0.15,0.25,TZ+0.45),(0,1.2,TZ+0.32)),(35,(0.3,0.15,TZ+0.6),(0,1.2,TZ+0.1))])
    return 35
def shot_G():
    cb=we.mat('cardboard',(0.55,0.4,0.24),0.8,bump=(40,0.2)); BX,BY=0.0,1.2; w,d,h=0.22,0.16,0.14
    we.prim('cube',(BX,BY,TZ+0.004),(w,d,0.004),m=cb)
    for sx in (-1,1): we.prim('cube',(BX+sx*w,BY,TZ+h/2),(0.004,d,h/2),m=cb)
    for sy in (-1,1): we.prim('cube',(BX,BY+sy*d,TZ+h/2),(w,0.004,h/2),m=cb)
    for k in range(8):
        ph=kp_phone((0,0,0)); x=BX-0.15+(k%4)*0.1; y=BY+(-0.05 if k<4 else 0.06)
        f0=1+k*2; keyed(ph,f0,loc=(x,BY-0.5,TZ+0.35),rot=(40,0,0)); keyed(ph,f0+8,loc=(x,y,TZ+0.02+0.004*(k//4)),rot=(0,0,0))
    for sy in (-1,1):
        hg=bpy.data.objects.new('flap',None); we.link(hg); hg.location=(BX,BY+sy*d,TZ+h)
        fl=we.prim('cube',(0,0,0),(w,d/2,0.004),m=cb); fl.parent=hg; fl.location=(0,-sy*d/2,0)
        a=110 if sy<0 else -110
        keyed(hg,1,rot=(a,0,0)); keyed(hg,24+(sy>0)*3,rot=(a,0,0)); keyed(hg,32+(sy>0)*3,rot=(0,0,0))
    tape=we.prim('cube',(BX,BY,TZ+h+0.006),(0.03,d+0.01,0.001),m=we.mat('tape',(0.75,0.6,0.35),0.25,trans=0.3)); keyed(tape,38,scl=0); keyed(tape,42,scl=1)
    c=we.cam((0,0,0),(0,0,0),lens=34,dof=0.8,fstop=2.8)
    camkeys(c,[(1,(0.35,0.55,TZ+0.5),(0,1.2,TZ+0.05)),(44,(0.2,0.68,TZ+0.42),(0,1.2,TZ+0.08))])
    return 44
def shot_H():
    ph=kp_phone((0,1.2,TZ+0.009),(0,0,8))
    pp=paper((0,1.2,TZ+0.6),(30,0,40)); keyed(pp,1,loc=(0.05,1.15,TZ+0.6),rot=(30,0,40)); keyed(pp,24,loc=(0.0,1.22,TZ+0.03),rot=(5,0,20)); keyed(pp,30,loc=(0.0,1.2,TZ+0.02),rot=(0,0,15))
    for n in ('key','fill'): O[n].data.energy*=0.4
    c=we.cam((0,0,0),(0,0,0),lens=35,dof=0.8,fstop=2.8)
    camkeys(c,[(1,(0.05,0.85,TZ+0.32),(0,1.2,TZ)),(30,(0.05,0.85,TZ+0.32),(0,1.2,TZ)),(52,(0.3,-1.2,TZ+1.2),(0,1.6,TZ+0.6))])
    return 52
def shot_I():
    ph=kp_phone((0,1.2,TZ+0.009),(0,0,-10),lit=True)
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.45,fstop=2.0)
    camkeys(c,[(1,(0.12,0.9,TZ+0.22),(0,1.2,TZ)),(26,(0.05,0.98,TZ+0.16),(0,1.2,TZ))]); c.data.dof.focus_object=ph
    we.point((0,1.18,TZ+0.08),power=1.5,color=(0.5,1,0.6),r=0.02,name='lcdglow')
    return 26
N={'A':shot_A,'B':shot_B,'C':shot_C,'D':shot_D,'E':shot_E,'F':shot_F,'G':shot_G,'H':shot_H,'I':shot_I}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d14/{OUT}/{SH}',SH)
print('DONE',SH,N)
