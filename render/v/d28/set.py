import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.5,0.6,0.8),strength=0.6); R=math.radians; random.seed(28)
def coll(n):
    c=bpy.data.collections.new(n); bpy.context.scene.collection.children.link(c); return c
def tomv(objs,c):
    for o in objs:
        for u in list(o.users_collection): u.objects.unlink(o)
        c.objects.link(o)
STEM=we.mat('stem',(0.18,0.4,0.12),0.5,sss=0.2)
def tulip(n,col,stripe=None):
    c=coll(n); ob=[]
    ob.append(we.prim('cyl',(0,0,0.2),(1,1,1),m=STEM,seg=8,radius=0.006,depth=0.4))
    for a in (0,140): l=we.prim('sph',(0.025*math.cos(R(a)),0.025*math.sin(R(a)),0.1),(0.012,0.03,0.12),(15,0,a),m=STEM,seg=12); ob.append(l)
    pm=we.mat(n+'_p',col,0.45,sss=0.3) if not stripe else we.mat(n+'_p',col,0.45,sss=0.3)
    for k in range(6):
        a=R(k*60); r=0.018 if k%2 else 0.014
        p=we.prim('sph',(r*math.cos(a),r*math.sin(a),0.43),(0.018,0.008,0.04),(0,-12 if k%2 else -6,k*60+90),m=pm if not (stripe and k%2) else we.mat(n+'_s',stripe,0.45,sss=0.3),seg=14); ob.append(p)
    tomv(ob,c); c.hide_render=False; return c
TR=tulip('TUL_r',(0.75,0.04,0.05)); TY=tulip('TUL_y',(0.95,0.7,0.05)); TS=tulip('TUL_s',(0.95,0.92,0.9),stripe=(0.6,0.03,0.08))
for c in (TR,TY,TS): bpy.context.view_layer.layer_collection.children[c.name].exclude=True
def inst(c,loc,sc=1,rz=0):
    e=bpy.data.objects.new('i_'+c.name,None); e.instance_type='COLLECTION'; e.instance_collection=c; we.link(e); e.location=loc; e.scale=(sc,)*3; e.rotation_euler=(0,0,R(rz)); return e
# ===== tulip field (origin) =====
we.prim('plane',(0,20,0),(40,40,1),m=we.pbr('soil','forest_ground_04',scale=0.5,tint=(0.6,0.5,0.4)))
for row in range(26):
    c=[TR,TY,TS,TR,TY][row//6 % 5]
    for k in range(70):
        inst(c,(-7+k*0.2+random.uniform(-0.04,0.04),row*0.35+random.uniform(-0.04,0.04),0),random.uniform(0.85,1.15),random.uniform(0,360))
# windmill
WM=bpy.data.objects.new('mill',None); we.link(WM)
t=we.prim('cone',(0,0,3),(1,1,1),m=we.pbr('millw','brown_planks_05',scale=1,tint=(0.35,0.25,0.2)),seg=8,radius1=1.8,radius2=1.0,depth=6); t.parent=WM
cap=we.prim('cone',(0,0,6.6),(1,1,1),m=we.mat('millroof',(0.15,0.12,0.1),0.7),seg=8,radius1=1.25,radius2=0.2,depth=1.4); cap.parent=WM
hub=bpy.data.objects.new('blades',None); we.link(hub); hub.parent=WM; hub.location=(0,-1.3,5.8)
for k in range(4):
    b=we.prim('cube',(0,0,2.4),(0.35,0.03,2.3),m=we.mat('sail',(0.85,0.82,0.75),0.8),bevel=0.02); b.parent=hub; b.rotation_euler=(0,R(k*90),0)
    b.location=(2.4*math.sin(R(k*90)),0,2.4*math.cos(R(k*90)))
WM.location=(4,16,0)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=3.5; sun.data.color=(1,0.85,0.65); sun.rotation_euler=(R(65),0,R(-35))
# ===== canal (x=100) =====
CX=100
we.prim('plane',(CX,0,0.0),(4,60,1),m=we.mat('canal',(0.04,0.08,0.07),0.05,coat=1,bump=(4,0.3)))
cols=[(0.35,0.15,0.1),(0.45,0.25,0.15),(0.2,0.18,0.16),(0.55,0.35,0.22),(0.3,0.1,0.08)]
for side in (-1,1):
    we.prim('cube',(CX+side*6,0,0.4),(2,60,0.4),m=we.pbr('quay','brushed_concrete_03',scale=1,tint=(0.6,0.55,0.5)))
    y=-40
    while y<40:
        w=random.uniform(4.5,6.5); h=random.uniform(10,14); col=random.choice(cols)
        m=we.pbr(f'br{side}{int(y)}','brick_4',scale=0.6,tint=col)
        we.prim('cube',(CX+side*11,y+w/2,h/2+0.8),(3,w/2-0.05,h/2),m=m)
        for st in range(3): we.prim('cube',(CX+side*8.05,y+w/2,h+0.8+0.6*st+0.3),(0.05,w/2*(0.8-0.22*st),0.3),m=m)
        for fl in range(4):
            for k in range(2):
                we.prim('plane',(CX+side*7.98,y+w/2+(-0.9 if k else 0.9),2.2+fl*2.6),(0.45,0.7,1),(90,0,90),m=bpy.data.materials.get('cwin') or we.mat('cwin',(0,0,0),1,emit=(1,0.78,0.45),es=1.0))
        y+=w
we.area((CX,0,30),(CX,0,0),power=20000,size=40,color=(0.8,0.85,1),name='csky')
# ===== tavern (x=200) =====
TX=200
we.prim('plane',(TX,0,0),(4,4,1),m=we.pbr('tfl','wood_floor_deck',scale=1.5,tint=(0.5,0.35,0.25)))
we.prim('cube',(TX,2.0,1.6),(4,0.1,1.6),m=we.pbr('twl','clay_plaster',scale=1,tint=(0.6,0.5,0.38)))
TB=we.pbr('ttb','brown_planks_05',scale=1,tint=(0.4,0.25,0.15))
we.prim('cube',(TX,0.4,0.76),(0.9,0.5,0.03),m=TB,bevel=0.01)
for x in (-0.8,0.8):
    for y in (0,0.8): we.prim('cyl',(TX+x,y,0.38),(1,1,1),m=TB,seg=10,radius=0.04,depth=0.76)
we.ph('wooden_bucket_01',loc=(TX+1.6,1.4,0)); we.point((TX,0.4,2.2),power=80,color=(1,0.65,0.35),r=0.1)
we.area((TX-2,-2,2.5),(TX,0.4,0.9),power=400,size=1.5,color=(1,0.8,0.55),name='tkey'); we.area((TX+2,-2,2),(TX,0.4,1),power=100,size=2,color=(0.5,0.6,1),name='tfill')
for i,(x,yy) in enumerate(((-0.55,1.0),(0.55,1.0))):
    b,r=chars.build({'name':f'tr{i}','macro':{'gender':1.0,'age':0.4+0.2*i,'weight':0.5,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},
     'skin':['young_caucasian_male','middleage_caucasian_male'][i],'hair':['short02','short01'][i],'brows':'eyebrow001','clothes':[['male_casualsuit01','male_elegantsuit01'][i],'shoes01']})
    chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(TX+x,yy,0); r.rotation_euler=(0,0,R(-20 if i==0 else 20))
# ===== scale stage (x=300) =====
SX=300
we.prim('plane',(SX,0,0),(3,3,1),m=we.mat('velvet',(0.25,0.03,0.05),0.9,bump=(200,0.3)))
we.prim('plane',(SX,1.5,1.5),(3,1.5,1),(90,0,0),m=we.mat('bgv',(0.12,0.02,0.03),0.9))
BRS=we.mat('brass',(0.85,0.62,0.3),0.25,1.0)
we.prim('cyl',(SX,0,0.02),(1,1,1),m=BRS,seg=32,radius=0.12,depth=0.04,bevel=0.005); we.prim('cyl',(SX,0,0.3),(1,1,1),m=BRS,seg=16,radius=0.012,depth=0.56)
beam=bpy.data.objects.new('beam',None); we.link(beam); beam.location=(SX,0,0.58)
bb=we.prim('cube',(0,0,0),(0.3,0.008,0.008),m=BRS,bevel=0.002); bb.parent=beam
for side,nm in ((-1,'panL'),(1,'panR')):
    pn=bpy.data.objects.new(nm,None); we.link(pn); pn.location=(SX+side*0.3,0,0.58)
    p=we.prim('cyl',(0,0,-0.32),(1,1,1),m=BRS,seg=32,radius=0.1,depth=0.008,bevel=0.003); p.parent=pn
    for a in (0,120,240): ch=we.prim('cyl',(0.08*math.cos(R(a))/2,0.08*math.sin(R(a))/2,-0.16),(1,1,1),m=BRS,seg=6,radius=0.0015,depth=0.32); ch.parent=pn
    pn['side']=side
bulb=we.prim('sph',(0,0,0),(0.035,0.035,0.04),m=we.mat('bulb',(0.32,0.17,0.08),0.75,bump=(150,0.6)),seg=24,name='bulb')
tip=we.prim('cone',(0,0,0.045),(1,1,1),m=bulb.active_material,seg=16,radius1=0.02,radius2=0.001,depth=0.03); tip.parent=bulb
bulb.parent=O_=bpy.data.objects['panL']; bulb.location=(0,0,-0.28)
hs=bpy.data.objects.new('minihouse',None); we.link(hs)
hb=we.prim('cube',(0,0,0.04),(0.045,0.035,0.04),m=we.pbr('mh','brick_4',scale=0.06,tint=(0.45,0.2,0.12)),bevel=0.002); hb.parent=hs
for st in range(3): g=we.prim('cube',(0,-0.0,0.085+st*0.01),(0.045*(0.8-0.22*st),0.036,0.005),m=hb.active_material); g.parent=hs
hs.parent=bpy.data.objects['panR']; hs.location=(0,0,-0.316)
we.spot((SX-0.8,-1.2,1.4),(SX,0,0.4),power=250,angle=35,color=(1,0.85,0.65)); we.area((SX+1,-1,1),(SX,0,0.3),power=60,size=1,color=(0.6,0.7,1),name='sfill')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d28/set.blend'); print('SET OK')
