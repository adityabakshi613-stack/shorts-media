import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d16/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d16/t/'; random.seed(61); TZ=0.41
taxi=O['taxi']; bowl=O['ricebowl']; hotel=O['hotel']; cards=[O[f'card{k}'] for k in range(6)]
def keyed(o,f,loc=None,rot=None,scl=None):
    if loc is not None: o.location=loc; o.keyframe_insert('location',frame=f)
    if rot is not None: o.rotation_euler=[R(a) for a in rot]; o.keyframe_insert('rotation_euler',frame=f)
    if scl is not None: o.scale=(scl,)*3; o.keyframe_insert('scale',frame=f)
def away(*objs):
    for o in objs: o.location.z-=5
def steam(loc,f1):
    st=we.prim('cyl',loc,(1,1,1),seg=16,radius=0.05,depth=0.25,name='steam')
    sm=bpy.data.materials.new('steam'); nt=sm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
    pv=nt.nodes.new('ShaderNodeVolumePrincipled'); nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=14
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],nz.inputs['Vector'])
    cr=nt.nodes.new('ShaderNodeMapRange'); cr.inputs[1].default_value=0.5; cr.inputs[2].default_value=0.8; nt.links.new(nz.outputs[0],cr.inputs[0])
    m2=nt.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY'; m2.inputs[1].default_value=6; nt.links.new(cr.outputs[0],m2.inputs[0]); nt.links.new(m2.outputs[0],pv.inputs['Density'])
    nt.links.new(pv.outputs[0],nt.nodes['Material Output'].inputs['Volume']); st.data.materials.append(sm)
    mp.inputs['Location'].keyframe_insert('default_value',frame=1); mp.inputs['Location'].default_value=(0,0,-0.008*f1); mp.inputs['Location'].keyframe_insert('default_value',frame=f1)
def grabber(base,f0,f1,ext0=0.025,ext1=0.1,n=6):
    # scissor-arm extender toy: crossed bars that open from base along +X
    g=bpy.data.objects.new('grab',None); we.link(g); g.location=base
    bar=we.mat('grabbar',(0.95,0.95,0.92),0.3,coat=0.5); red=we.mat('grabred',(0.85,0.08,0.06),0.3,coat=0.5)
    hd=we.prim('cube',(0,0,0),(0.03,0.015,0.035),m=red,bevel=0.005); hd.parent=g; hd.location=(-0.03,0,0)
    claws=[]
    for i in range(n):
        for sgn in (1,-1):
            b=we.prim('cube',(0,0,0),(0.06,0.004,0.004),m=bar,bevel=0.002); b.parent=g; claws.append((i,sgn,b))
    jaw=[we.prim('cube',(0,0,0),(0.012,0.004,0.02),m=red,bevel=0.003) for _ in range(2)]
    for j in jaw: j.parent=g
    for f in range(f0,f1+1,2):
        t=min(1,max(0,(f-f0)/max(1,(f1-f0)*0.7))); t=t*t*(3-2*t); seg=ext0+(ext1-ext0)*t
        L=0.06; ang=math.acos(min(0.999,seg/(2*L)))
        for i,sgn,b in claws:
            b.location=(seg*(i+0.5),0,0); b.rotation_euler=(sgn*ang,0,0) if False else (0,sgn*ang,0); b.scale=(1,1,1)
            b.keyframe_insert('location',frame=f); b.keyframe_insert('rotation_euler',frame=f)
        for k,j in enumerate(jaw):
            j.location=(seg*n+0.012,0,(0.02 if k==0 else -0.02)*(1-0.6*t)); j.keyframe_insert('location',frame=f)
    return g
# ---------------- shots ----------------
def shot_A():
    keyed(taxi,1,rot=(0,0,0)); keyed(taxi,60,rot=(0,0,25))
    steam((-0.4,1.25,TZ+0.18),60)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.8,fstop=2.8)
    camkeys(c,[(1,(0.65,0.78,TZ+0.16),(0.35,1.18,TZ+0.05)),(60,(-0.6,0.8,TZ+0.2),(-0.3,1.3,TZ+0.07))])
    return 60
def shot_B():
    away(taxi,bowl,hotel)
    for k,cd in enumerate(cards):
        x0=-0.75+k*0.06; keyed(cd,1,loc=(0.0,1.6,TZ+0.25),rot=(80,0,0)); keyed(cd,6+k*6,loc=(0.0,1.6,TZ+0.25),rot=(80,0,0))
        keyed(cd,14+k*6,loc=(-0.3+k*0.12,1.15+0.02*math.sin(k),TZ+0.001+k*0.0004),rot=(0,0,(k-2.5)*6))
    brush=we.prim('cyl',(0.45,1.0,TZ+0.012),(1,1,1),(0,90,20),m=we.mat('brush',(0.15,0.08,0.04),0.5),seg=12,radius=0.006,depth=0.2)
    we.prim('cyl',(0.35,1.27,TZ+0.012),(1,1,1),m=we.mat('ink',(0.02,0.02,0.02),0.1,coat=1),seg=24,radius=0.04,depth=0.02)
    c=we.cam((0,0,0),(0,0,0),lens=34,dof=0.65,fstop=2.8)
    camkeys(c,[(1,(0.05,0.85,TZ+0.32),(0,1.17,TZ)),(69,(-0.03,0.92,TZ+0.25),(0,1.16,TZ))])
    return 69
def shot_C1():
    away(bowl,hotel)
    keyed(taxi,1,loc=(1.0,1.1,TZ),rot=(0,0,0)); keyed(taxi,20,loc=(0.15,1.1,TZ)); linear(taxi)
    hl=bpy.data.materials['taxi_hl'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; hl.default_value=10
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.5,fstop=2.4)
    camkeys(c,[(1,(-0.15,0.72,TZ+0.12),(0.35,1.1,TZ+0.05)),(34,(-0.1,0.8,TZ+0.1),(0.1,1.12,TZ+0.04))])
    return 34
def shot_C2():
    steam((-0.4,1.25,TZ+0.18),44)
    hm=bpy.data.materials['hotelf'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; hm.default_value=0; hm.keyframe_insert('default_value',frame=18); hm.default_value=2.0; hm.keyframe_insert('default_value',frame=24)
    c=we.cam((0,0,0),(0,0,0),lens=36,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(-0.6,0.8,TZ+0.18),(-0.35,1.25,TZ+0.06)),(44,(0.15,0.85,TZ+0.25),(-0.1,1.4,TZ+0.12))])
    return 44
def shot_D():
    keyed(taxi,1,loc=tuple(taxi.location),rot=(0,0,0)); keyed(taxi,10,loc=(taxi.location.x,taxi.location.y,TZ+0.03),rot=(0,90,0))
    keyed(hotel,3,rot=(0,0,0)); keyed(hotel,14,rot=(-85,0,0))
    keyed(bowl,2,rot=(0,0,0),loc=tuple(bowl.location)); keyed(bowl,12,rot=(0,75,0),loc=(bowl.location.x,bowl.location.y,TZ+0.05))
    hm=bpy.data.materials['hotelf'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; hm.default_value=2; hm.keyframe_insert('default_value',frame=3); hm.default_value=0; hm.keyframe_insert('default_value',frame=8)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.9,fstop=3.2)
    camkeys(c,[(1,(0.1,0.35,TZ+0.45),(0.0,1.25,TZ+0.05)),(20,(0.05,0.4,TZ+0.52),(0.0,1.25,TZ+0.05))])
    return 20
def shot_E():
    away(taxi,bowl,hotel)
    g=grabber((-0.45,1.15,TZ+0.06),4,50); 
    tgt=cards[3]; tgt.location=(0.2,1.15,TZ+0.001)
    keyed(tgt,46,loc=(0.2,1.15,TZ+0.001),rot=(0,0,0)); keyed(tgt,62,loc=(0.1,1.15,TZ+0.12),rot=(0,-70,0))
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=0.7,fstop=2.8)
    camkeys(c,[(1,(-0.4,0.82,TZ+0.15),(-0.2,1.15,TZ+0.06)),(62,(0.12,0.8,TZ+0.16),(0.12,1.15,TZ+0.06))])
    return 62
def shot_F():
    away(taxi,bowl,hotel)
    hh=bpy.data.objects.new('handheld',None); we.link(hh)
    body=we.prim('cube',(0,0,0),(0.075,0.045,0.006),m=we.mat('hhbody',(0.75,0.7,0.6),0.35,coat=0.3),bevel=0.006); body.parent=hh
    scr=we.prim('plane',(0,0.002,0.0062),(0.04,0.028,1),m=we.imgmat('lcd',T+'lcd.png',0.3,emit=0.0),name='lcdscr'); scr.parent=hh
    for x in (-0.058,0.058): b=we.prim('cyl',(x,0,0.0065),(1,1,1),m=we.mat('hhbtn',(0.8,0.1,0.08),0.3),seg=16,radius=0.008,depth=0.004); b.parent=hh
    hh.location=(-0.2,1.1,TZ+0.006); hh.rotation_euler=(0,0,R(-8))
    em=bpy.data.materials['lcd'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; em.default_value=0; em.keyframe_insert('default_value',frame=4); em.default_value=0.8; em.keyframe_insert('default_value',frame=8)
    tv=we.ph('Television_01',loc=(0.35,1.42,TZ),rot=(0,0,-20),scale=0.8)
    bpy.context.view_layer.update()
    from mathutils import Vector as Vv
    pts=[o.matrix_world@Vv(cc) for o in tv.children_recursive if o.type=='MESH' for cc in o.bound_box]
    mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]; ctr=[(a+b)/2 for a,b in zip(mn,mx)]
    w=mx[0]-mn[0]; h=mx[2]-mn[2]; yaw=R(-20); d=(mx[1]-mn[1])/2+0.004
    sc=we.prim('plane',(ctr[0]+math.sin(yaw)*d,ctr[1]-math.cos(yaw)*d,ctr[2]+h*0.06),(w*0.3,h*0.27,1),(90,0,-20),m=we.imgmat('tvgame',T+'tvgame.png',0.2,emit=0.0))
    te=bpy.data.materials['tvgame'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; te.default_value=0; te.keyframe_insert('default_value',frame=26); te.default_value=0.9; te.keyframe_insert('default_value',frame=30)
    con=we.prim('cube',(0.15,1.12,TZ+0.02),(0.07,0.05,0.02),m=we.mat('console',(0.85,0.85,0.85),0.35,coat=0.4),bevel=0.006)
    c=we.cam((0,0,0),(0,0,0),lens=34,dof=0.6,fstop=2.8)
    camkeys(c,[(1,(-0.3,0.78,TZ+0.18),(-0.2,1.1,TZ+0.01)),(22,(-0.25,0.75,TZ+0.2),(-0.15,1.12,TZ+0.02)),(48,(0.05,0.6,TZ+0.28),(0.3,1.35,TZ+0.15))])
    return 48
def shot_G():
    for o in (taxi,bowl,hotel): o.location.z=TZ
    taxi.location.x=0.55; bowl.location.x=-0.55; hotel.location=(-0.15,1.55,TZ)
    c=we.cam((0,0,0),(0,0,0),lens=26,dof=2.2,fstop=4)
    camkeys(c,[(1,(0.2,0.3,0.9),(0,1.3,0.45)),(53,(0.4,-1.2,1.5),(0,1.4,0.6))])
    return 53
def shot_H():
    away(taxi,bowl,hotel)
    g=grabber((-0.35,1.15,TZ+0.08),1,1,ext0=0.1,ext1=0.1)
    cd=cards[1]; cd.location=(0.28,1.15,TZ+0.08); cd.rotation_euler=(0,R(-90),0)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.55,fstop=2.8)
    camkeys(c,[(1,(0.05,0.72,TZ+0.17),(0.12,1.15,TZ+0.08)),(39,(0.12,0.78,TZ+0.14),(0.15,1.15,TZ+0.08))])
    return 39
N={'A':shot_A,'B':shot_B,'C1':shot_C1,'C2':shot_C2,'D':shot_D,'E':shot_E,'F':shot_F,'G':shot_G,'H':shot_H}[SH]()
flat_ease()
if os.environ.get('SPP'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d16/{OUT}/{SH}',SH)
print('DONE',SH,N)
