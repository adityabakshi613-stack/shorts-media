import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
args=sys.argv[sys.argv.index('--')+1:]; SH=args[0]; FR=args[1]; OUT=args[2] if len(args)>2 else 'fr'
bpy.ops.wm.open_mainfile(filepath='/home/claude/d13/set.blend')
from sh import *
s=bpy.context.scene; T='/home/claude/d13/t/'; random.seed(13)
sr=O['sas_rig']; e1=O['ex1_rig']; e2=O['ex2_rig']; PC=O['protocam']; BX=20; FX=-20; BT=0.925
def only(*keep):
    for r in (sr,e1,e2):
        if r not in keep: hide(r)
def lamp_glow(): we.point((0.0,1.0,1.6),power=25,color=(1,0.85,0.65),r=0.05,name='camglow')
def tvscreen(img):
    # flat screen card in front of the TV model's tube
    tv=[o for o in O if o.name.startswith('Television_01') and o.type=='EMPTY'][0]; m=we.imgmat('tvimg',img,0.15,emit=2.2); bpy.context.view_layer.update()
    from mathutils import Vector as Vv
    pts=[o.matrix_world@Vv(c) for o in tv.children_recursive if o.type=='MESH' for c in o.bound_box]
    loc=[sum(p[i] for p in pts)/len(pts) for i in range(3)]
    mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]
    w=(mx[0]-mn[0]); h=(mx[2]-mn[2])
    sc=we.prim('plane',(0,0,0),(w*0.3,h*0.27,1),(90,0,0),m=m,name='tvscreen')
    # front of the set faces -Y rotated by tv yaw
    yaw=tv.rotation_euler[2]; d=(mx[1]-mn[1])/2+0.004
    sc.location=(loc[0]-math.sin(yaw)*0+ (math.sin(yaw)*d), loc[1]-math.cos(yaw)*d, loc[2]+h*0.06); sc.rotation_euler=(R(90),0,yaw)
    return sc
# ---------------- shots ----------------
def shot_A():
    only(); lamp_glow()
    lid=we.prim('cube',(0,0,0),(0.13,0.17,0.005),m=we.mat('caselid',(0.12,0.12,0.13),0.35,0.8),bevel=0.003,name='lid')
    hinge=bpy.data.objects.new('hinge',None); we.link(hinge); hinge.location=(0,1.335,BT+0.25); lid.parent=hinge; lid.location=(0,-0.205,0); lid.scale=(1.66,1.22,1)
    hinge.rotation_euler=(R(-100),0,0); hinge.keyframe_insert('rotation_euler',frame=1); hinge.keyframe_insert('rotation_euler',frame=26)
    hinge.rotation_euler=(0,0,0); hinge.keyframe_insert('rotation_euler',frame=32)
    for side,(x,y,sx,sy) in {'w1':(0.215,1.13,0.005,0.205),'w2':(-0.215,1.13,0.005,0.205),'w3':(0,1.335,0.215,0.005),'w4':(0,0.925,0.215,0.005)}.items():
        we.prim('cube',(x,y,BT+0.125),(sx,sy,0.125),m=bpy.data.materials['caselid'],bevel=0.002)
    c=we.cam((0,0,0),(0,0,0),lens=40,dof=0.7,fstop=2.4)
    camkeys(c,[(1,(0.55,0.35,BT+0.45),(0,1.15,BT+0.12)),(40,(0.3,0.55,BT+0.55),(0,1.15,BT+0.12))]); c.data.dof.focus_object=PC
    return 40
def shot_B1():
    only(sr); sr.location=(0.05,1.75,0); sr.rotation_euler=(0,0,0)
    for f in range(1,39,6):
        a=f*0.4; bone_pose(sr,f,{'upperarm01.L':(35,0,-30),'upperarm01.R':(35,0,30),'lowerarm01.L':(55+6*math.sin(a),0,0),'lowerarm01.R':(55+6*math.cos(a),0,0),'spine02':(14,0,0),'head':(26,0,4*math.sin(a))})
    c=we.cam((0,0,0),(0,0,0),lens=26,dof=2.6,fstop=4)
    camkeys(c,[(1,(1.5,-0.6,1.6),(0,1.5,1.2)),(38,(0.9,-0.2,1.5),(0,1.5,1.25))])
    return 38
def shot_B2():
    only(sr); sr.location=(0.05,1.75,0)
    for f in range(1,55,6):
        a=f*0.4; bone_pose(sr,f,{'upperarm01.L':(35,0,-30),'upperarm01.R':(35,0,30),'lowerarm01.L':(55+6*math.sin(a),0,0),'lowerarm01.R':(55+6*math.cos(a),0,0),'spine02':(14,0,0),'head':(26,0,4*math.sin(a))})
    sp=we.prim('cyl',(0.08,1.0,BT+0.22),(1,1,1),m=we.mat('iron',(0.3,0.3,0.3),0.3,1.0),seg=12,radius=0.004,depth=0.16,name='solder')
    c=we.cam((0,0,0),(0,0,0),lens=45,dof=0.75,fstop=2.4)
    camkeys(c,[(1,(-0.45,0.35,BT+0.45),(0,1.2,BT+0.15)),(54,(-0.25,0.55,BT+0.35),(0,1.2,BT+0.14))]); c.data.dof.focus_object=PC
    lamp_glow(); return 54
def shot_C1():
    only(); 
    # platform scale under camera: base + dial with needle swinging to "8"
    sc=bpy.data.objects.new('scale',None); we.link(sc); sc.location=(0,1.15,BT)
    def p(o): o.parent=sc; return o
    p(we.prim('cube',(0,0,0.06),(0.17,0.2,0.06),m=we.mat('scalebody',(0.55,0.12,0.1),0.35,coat=0.6),bevel=0.012))
    p(we.prim('cube',(0,0,0.126),(0.16,0.19,0.006),m=bpy.data.materials['alu']))
    dial=p(we.prim('cyl',(0,-0.205,0.06),(1,1,1),(90,0,0),m=we.imgmat('dial',T+'dial.png',0.3),seg=48,radius=0.052,depth=0.008))
    p(we.prim('torus',(0,-0.21,0.06),(1,1,1),(90,0,0),m=bpy.data.materials['alu'],major_radius=0.053,minor_radius=0.004))
    nd=p(we.prim('cube',(0,-0.211,0.06),(0.0018,0.001,0.04),m=we.mat('needle',(0.8,0.1,0.05),0.3)))
    nd.data.transform(__import__('mathutils').Matrix.Translation((0,0,0.036)))
    nd.location=(0,-0.212,0.06); nd.rotation_euler=(0,R(120),0); nd.keyframe_insert('rotation_euler',frame=1); nd.keyframe_insert('rotation_euler',frame=8)
    nd.rotation_euler=(0,R(-80),0); nd.keyframe_insert('rotation_euler',frame=20); nd.rotation_euler=(0,R(-66),0); nd.keyframe_insert('rotation_euler',frame=25); nd.rotation_euler=(0,R(-72),0); nd.keyframe_insert('rotation_euler',frame=30)
    PC.location=(0,1.15,BT+0.25); PC.keyframe_insert('location',frame=1); PC.location=(0,1.15,BT+0.25); PC.keyframe_insert('location',frame=6)
    PC.location=(0,1.15,BT+0.132); PC.keyframe_insert('location',frame=12)
    c=we.cam((0,0,0),(0,0,0),lens=38,dof=0.55,fstop=2.4)
    camkeys(c,[(1,(0.25,0.45,BT+0.33),(0,1.1,BT+0.17)),(36,(0.1,0.62,BT+0.16),(0,1.0,BT+0.08))]); c.data.dof.focus_object=dial
    lamp_glow(); return 36
def shot_C2():
    only(); sc=tvscreen(T+'face0.png'); n=bpy.data.materials['tvimg'].node_tree.nodes; tex=[x for x in n if x.type=='TEX_IMAGE'][0]
    tex.image=bpy.data.images.load(T+'face0.png'); tex.image.source='SEQUENCE' if False else 'FILE'
    imgs=[bpy.data.images.load(T+f'face{k}.png') for k in range(9)]
    def upd(scene,*_):
        k=min(8,max(0,int((scene.frame_current-4)/3.5))); tex.image=imgs[k]
    bpy.app.handlers.frame_change_pre.append(upd)
    # cassette reels spin: rotate small discs on the deck
    for dx in (-0.025,0.025):
        r=we.prim('cyl',(0,0,0),(1,1,1),m=we.mat('reel',(0.9,0.9,0.9),0.3),seg=6,radius=0.009,depth=0.004,name='reel'); r.parent=PC; r.location=(0.21,dx,0.12); r.rotation_euler=(0,R(90),0)
        r.keyframe_insert('rotation_euler',frame=1); r.rotation_euler=(R(900),R(90),0); r.keyframe_insert('rotation_euler',frame=40); linear(r)
    c=we.cam((0,0,0),(0,0,0),lens=34,dof=0.8,fstop=2.8)
    camkeys(c,[(1,(0.5,0.45,BT+0.3),(0.45,1.25,BT+0.18)),(40,(0.62,0.55,BT+0.27),(0.7,1.3,BT+0.2))]); c.data.dof.focus_object=[o for o in O if o.name.startswith('Television_01') and o.type=='EMPTY'][0]
    lamp_glow(); return 40
def board_setup():
    only(e1,e2); PC.location=(BX,1.25,0.78); PC.rotation_euler=(0,0,R(180))
    sr.location=(BX,0.55,0); sr.rotation_euler=(0,0,R(180)); hide(sr,False)
    bone_pose(sr,1,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(8,0,0)})
def shot_D1():
    board_setup()
    for r,ph in ((e1,0),(e2,1.3)):
        for f in range(1,33,4):
            bone_pose(r,f,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42),'head':(4,0,14*math.sin(f*0.45+ph) if f>8 else 0),'spine02':(-6,0,0)})
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.8,fstop=3.2)
    camkeys(c,[(1,(BX+0.75,0.2,1.5),(BX,1.8,1.25)),(32,(BX+0.55,0.4,1.45),(BX,1.8,1.3))])
    return 32
def film_wall(y=1.6,cols=11,rows=9):
    fb=bpy.data.materials['filmbox']
    for i in range(cols):
        for j in range(rows):
            we.prim('cube',(BX-1.0+i*0.19,y+random.uniform(-0.01,0.01),0.79+0.055+j*0.105),(0.09,0.06,0.05),(0,0,0),m=fb,bevel=0.003)
def shot_D2():
    only(); film_wall()
    bill=we.mat('cash',(0.35,0.45,0.3),0.7,bump=(150,0.1))
    for k in range(6):
        for h in range(12): we.prim('cube',(BX-0.5+k*0.2,1.2,0.79+h*0.004),(0.075,0.034,0.0018),(0,0,random.uniform(-6,6)),m=bill)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.0,fstop=2.8)
    camkeys(c,[(1,(BX+0.3,0.45,0.95),(BX,1.6,1.15)),(28,(BX-0.1,0.6,1.05),(BX,1.6,1.25))])
    return 28
def shot_E():
    only(); st=bpy.data.materials['steel']; dk=we.mat('lockerin',(0.05,0.05,0.05),0.6)
    LX,LY=0.0,1.5
    we.prim('cube',(LX,LY+0.2,BT+0.2),(0.2,0.005,0.2),m=st); 
    for sx in (-1,1): we.prim('cube',(LX+sx*0.2,LY,BT+0.2),(0.005,0.2,0.2),m=st)
    we.prim('cube',(LX,LY,BT+0.402),(0.205,0.205,0.005),m=st); we.prim('cube',(LX,LY,BT+0.005),(0.2,0.2,0.005),m=dk)
    hg=bpy.data.objects.new('dhinge',None); we.link(hg); hg.location=(LX-0.2,LY-0.2,BT)
    door=we.prim('cube',(0,0,0),(0.2,0.004,0.2),m=st,bevel=0.003); door.parent=hg; door.location=(0.2,0,0.2)
    hd=we.prim('cube',(0,0,0),(0.006,0.012,0.03),m=bpy.data.materials['alu']); hd.parent=hg; hd.location=(0.36,-0.012,0.2)
    hg.rotation_euler=(0,0,R(-110)); hg.keyframe_insert('rotation_euler',frame=1); hg.keyframe_insert('rotation_euler',frame=20)
    hg.rotation_euler=(0,0,0); hg.keyframe_insert('rotation_euler',frame=26)
    PC.location=(0,1.0,BT); PC.keyframe_insert('location',frame=1); PC.keyframe_insert('location',frame=4)
    PC.location=(0,1.5,BT+0.012); PC.keyframe_insert('location',frame=17)
    lk=we.prim('cube',(LX+0.16,LY-0.215,BT+0.2),(0.025,0.012,0.028),m=we.mat('brasslock',(0.8,0.6,0.25),0.25,1.0),bevel=0.005,name='lock')
    sh=we.prim('torus',(LX+0.16,LY-0.215,BT+0.235),(1,1,1),(90,0,0),m=bpy.data.materials['alu'],major_radius=0.016,minor_radius=0.004)
    for o in (lk,sh):
        o.scale=(0,0,0); o.keyframe_insert('scale',frame=28); o.scale=(1.15,1.15,1.15); o.keyframe_insert('scale',frame=32); o.scale=(1,1,1); o.keyframe_insert('scale',frame=35)
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=1.0,fstop=2.8)
    camkeys(c,[(1,(0.45,0.25,BT+0.42),(0,1.35,BT+0.15)),(43,(0.28,0.5,BT+0.3),(0.05,1.35,BT+0.18))])
    lamp_glow(); return 43
def shot_F1():
    only(); bx=O['boxes']; bx.location=(0,0,0); bx.keyframe_insert('location',frame=1); bx.location=(0,1.5,0); bx.keyframe_insert('location',frame=25); linear(bx)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.2,fstop=2.8)
    camkeys(c,[(1,(FX+0.45,-0.5,1.05),(FX,1.2,0.9)),(25,(FX+0.35,-0.3,1.0),(FX,1.3,0.9))])
    we.area((FX+2,0,2.2),(FX,0.5,0.9),power=120,size=2,color=(1,0.85,0.65),name='ffill')
    return 25
def shot_F2():
    only(); film_wall(y=1.55,cols=9,rows=3)
    phm=we.imgmat('phonescr',T+'phone.png',0.1,emit=1.2); body=we.mat('phonebody',(0.05,0.05,0.06),0.25,0.8,coat=1.0)
    for k in range(16):
        g=bpy.data.objects.new(f'ph{k}',None); we.link(g)
        b=we.prim('cube',(0,0,0),(0.036,0.075,0.004),m=body,bevel=0.004); b.parent=g
        sc=we.prim('plane',(0,0,0.0042),(0.033,0.071,1),m=phm); sc.parent=g
        x=BX-0.35+random.uniform(0,0.7); y=1.25+random.uniform(-0.12,0.15); f0=1+int(k*1.4)
        g.location=(x,y,2.4); g.rotation_euler=(R(random.uniform(-60,60)),R(random.uniform(-30,30)),R(random.uniform(0,360))); g.keyframe_insert('location',frame=f0); g.keyframe_insert('rotation_euler',frame=f0)
        g.location=(x,y,0.79+0.006+k*0.0002 if y<1.48 else 1.15); g.rotation_euler=(R(random.uniform(-5,5)),0,R(random.uniform(0,360))); g.keyframe_insert('location',frame=f0+8); g.keyframe_insert('rotation_euler',frame=f0+8)
    c=we.cam((0,0,0),(0,0,0),lens=30,dof=1.1,fstop=2.8)
    camkeys(c,[(1,(BX+0.1,0.7,1.15),(BX,1.35,0.85)),(28,(BX-0.05,0.8,1.1),(BX,1.35,0.85))])
    for n in ('bkey',): O[n].data.energy=220
    return 28
def shot_G():
    only()
    for k in range(6):
        L=O[f'flamp{k}']; b=O[f'fbulb{k}'].data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        f=8+k*4
        L.data.keyframe_insert('energy',frame=f-1); b.keyframe_insert('default_value',frame=f-1)
        L.data.energy=0; b.default_value=0; L.data.keyframe_insert('energy',frame=f); b.keyframe_insert('default_value',frame=f)
        for idb in (L.data, O[f'fbulb{k}'].data.materials[0].node_tree):
            for fc in fcs(idb.animation_data.action):
                for kp in fc.keyframe_points: kp.interpolation='CONSTANT'
    we.area((FX+3,6,2.5),(FX,0,0.8),power=40,size=2,color=(0.4,0.55,1.0),name='coldwin')
    c=we.cam((0,0,0),(0,0,0),lens=24,dof=4,fstop=4)
    camkeys(c,[(1,(FX+1.2,-3.5,1.7),(FX,5,1.0)),(34,(FX+0.9,-2.8,1.6),(FX,5,1.0))])
    return 34
def shot_H():
    only()
    for n in ('labtop','labkey'): O[n].data.energy*=0.25
    sp=we.spot((0,1.15,2.4),(0,1.15,BT),power=260,angle=22,blend=0.3,color=(1,0.85,0.6),r=0.03,name='hero')
    c=we.cam((0,0,0),(0,0,0),lens=50,dof=0.8,fstop=2.0)
    camkeys(c,[(1,(-0.55,0.3,BT+0.3),(0,1.15,BT+0.12)),(38,(-0.3,0.55,BT+0.22),(0,1.15,BT+0.12))]); c.data.dof.focus_object=PC
    return 38
def shot_I():
    only(); tvscreen(T+'face8.png'); lamp_glow()
    c=we.cam((0,0,0),(0,0,0),lens=32,dof=0.9,fstop=2.8)
    camkeys(c,[(1,(-0.35,0.4,BT+0.32),(0.35,1.2,BT+0.15)),(44,(0.1,0.25,BT+0.4),(0.35,1.2,BT+0.15))]); c.data.dof.focus_object=PC
    return 44
N={'A':shot_A,'B1':shot_B1,'B2':shot_B2,'C1':shot_C1,'C2':shot_C2,'D1':shot_D1,'D2':shot_D2,'E':shot_E,'F1':shot_F1,'F2':shot_F2,'G':shot_G,'H':shot_H,'I':shot_I}[SH]()
flat_ease()
if os.environ.get('GPU'):
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type=os.environ.get('DEV','OPTIX'); pr.get_devices()
    for d in pr.devices: d.use=(d.type!='CPU')
    s.cycles.device='GPU'; s.cycles.samples=int(os.environ.get('SPP','48')); s.render.resolution_x=720; s.render.resolution_y=1280
if os.environ.get('SPP') and not os.environ.get('GPU'): s.cycles.samples=int(os.environ['SPP'])
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480
frames=list(range(1,N+1)) if FR=='all' else [int(x) for x in FR.split(',')]
we.render_frames(frames,f'/home/claude/d13/{OUT}/{SH}',SH)
print('DONE',SH,N)
