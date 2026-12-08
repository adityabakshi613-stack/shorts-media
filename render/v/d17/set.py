import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.006,0.008,0.016)); T='/home/claude/d17/t/'; R=math.radians; random.seed(17)
plank=we.pbr('plank','brown_planks_05',scale=0.7,tint=(0.55,0.42,0.3)); dark=we.pbr('dplank','dark_planks',scale=0.8)
ground=we.pbr('ground','forest_ground_04',scale=0.4)
# ===== backyard at night + shed (origin) =====
we.prim('plane',(0,0,0),(12,12,1),m=ground,name='yard')
SH=(0,2.5)
we.prim('cube',(0,4.5,1.1),(1.6,0.04,1.1),m=plank,name='shedback')
for sx in (-1,1): we.prim('cube',(sx*1.6,2.5,1.1),(0.04,2.0,1.1),m=plank)
we.prim('cube',(0,0.5,1.1),(1.6,0.04,1.1),m=plank,name='shedfront')
rf=we.prim('cube',(0,2.5,2.35),(1.8,2.2,0.06),(0,6,0),m=dark,name='shedroof')
door=we.prim('cube',(0.6,0.47,0.95),(0.38,0.02,0.92),m=dark,name='door'); door.rotation_euler=(0,0,R(-60))
we.prim('plane',(-0.7,0.455,1.35),(0.42,0.32,1),(90,0,0),m=we.mat('shedwin',(0,0,0),1,emit=(1,0.72,0.35),es=6),name='shedwin')
for k in range(14): we.prim('cube',(-5+k*0.75,-2.5,0.55),(0.05,0.03,0.55),m=plank)
we.prim('cube',(0,-2.5,0.8),(5.3,0.02,0.04),m=plank); we.prim('cube',(0,-2.5,0.3),(5.3,0.02,0.04),m=plank)
fir=we.ph('fern_02',loc=(-1.8,0.3,0),scale=1.5); we.ph('fern_02',loc=(2.0,0.0,0),scale=1.2,rot=(0,0,90))
we.area((6,-6,8),(0,2,0),power=250,size=6,color=(0.35,0.45,1.0),name='moon')
# shed interior
we.prim('cube',(0,2.9,0.9),(1.2,0.35,0.03),m=dark,bevel=0.006,name='bench')
for x in (-1.1,1.1): we.prim('cube',(x,2.9,0.45),(0.04,0.3,0.45),m=dark)
for z in (1.35,1.75): we.prim('cube',(0,4.3,z),(1.4,0.15,0.02),m=dark,name='shelf')
bulb=we.prim('sph',(0.1,2.6,2.0),(1,1,1),m=we.mat('bulbm',(1,1,1),0.2,emit=(1,0.7,0.35),es=40),seg=16,radius=0.04,name='bulb')
we.prim('cyl',(0.1,2.6,2.15),(1,1,1),m=we.mat('cord',(0.05,0.05,0.05),0.5),seg=8,radius=0.004,depth=0.3)
we.point((0.1,2.6,1.97),power=90,color=(1,0.7,0.38),r=0.04,name='bulbL'); we.area((0.8,1.2,1.9),(0,3.2,1.3),power=35,size=1,color=(1,0.75,0.45),name='shedfill')
pot=we.prim('cyl',(0.6,2.9,1.0),(1,1,1),m=we.mat('alpot',(0.7,0.7,0.72),0.3,1.0),seg=32,radius=0.11,depth=0.16,smooth=True)
we.ph('vintage_oil_lamp',loc=(-0.9,3.0,0.93))
# ===== kitchen (x=+15) =====
KX=15
we.prim('plane',(KX,1,0),(3,3,1),m=we.pbr('kfloor','dark_wood',scale=0.8,tint=(0.6,0.45,0.35)))
we.prim('plane',(KX,2.4,1.5),(3,1.5,1),(90,0,0),m=we.mat('kwall',(0.7,0.65,0.55),0.7,bump=(20,0.1)))
we.prim('cube',(KX,2.0,0.42),(0.9,0.35,0.42),m=we.pbr('stove','dark_planks',scale=1.0))
we.prim('cube',(KX,2.0,0.86),(0.92,0.37,0.02),m=we.mat('stovetop',(0.15,0.15,0.16),0.4,0.8))
prof=[(0.0,0.0),(0.08,0.004),(0.16,0.03),(0.21,0.07),(0.225,0.09)]
me=bpy.data.meshes.new('wok'); me.from_pydata([(r,0,z) for r,z in prof],[(i,i+1) for i in range(len(prof)-1)],[])
wok=bpy.data.objects.new('wok',me); we.link(wok); sc=wok.modifiers.new('sc','SCREW'); sc.steps=48; sc.render_steps=48; wok.modifiers.new('so','SOLIDIFY').thickness=0.005; wok.modifiers.new('sub','SUBSURF').levels=1
me.materials.append(we.mat('wokm',(0.08,0.08,0.09),0.35,1.0)); wok.location=(KX,1.9,0.89)
oil=we.prim('cyl',(KX,1.9,0.95),(1,1,1),m=we.mat('oil',(0.55,0.35,0.05),0.05,coat=1.0,bump=(60,0.3)),seg=40,radius=0.175,depth=0.004,name='oil')
we.area((KX-1,0.6,2.0),(KX,1.9,1.0),power=90,size=1,color=(1,0.82,0.6),name='kkey'); we.point((KX,1.9,0.93),power=8,color=(0.4,0.5,1),r=0.05,name='flame')
# ===== supermarket aisle (x=-20) =====
AX=-20
we.prim('plane',(AX,10,0),(3,14,1),m=we.mat('shopfloor',(0.8,0.8,0.78),0.15,coat=0.6),name='shopfloor')
cups=[we.imgmat(f'cupm{k}',T+f'cup{"" if k==0 else k+1}.png',0.4,box=False) for k in range(3)]
proto=[]
for k in range(3):
    c=we.prim('cone',(0,0,0),(1,1,1),m=cups[k],seg=24,radius1=0.045,radius2=0.055,depth=0.11,name=f'cupproto{k}'); bpy.ops.object.shade_smooth()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.cylinder_project(); bpy.ops.object.mode_set(mode='OBJECT')
    proto.append(c); c.location=(0,0,-10)
for side in (-1,1):
    for z in (0.3,0.75,1.2,1.65):
        we.prim('cube',(AX+side*1.3,10,z-0.02),(0.25,14,0.015),m=we.mat('shelfw',(0.9,0.9,0.92),0.3,0.3))
        for k in range(110):
            p=proto[(k+int(z*10))%3]; o=p.copy(); o.data=p.data; we.link(o)
            o.location=(AX+side*1.3+random.uniform(-0.08,0.08),-3.5+k*0.25,z+0.055); o.rotation_euler=(0,0,R(random.uniform(-20,20)))
for y in range(-2,24,4): we.prim('cube',(AX,y,2.9),(0.6,0.08,0.02),m=we.mat('tube2',(1,1,1),0.3,emit=(1,1,0.95),es=6))
we.area((AX,10,2.85),(AX,10,0),power=350,size=4,sy=28,color=(1,0.98,0.95),name='shoplight')
# ===== characters =====
an,ar=chars.build({'name':'ando','macro':{'gender':1.0,'age':0.68,'weight':0.45,'muscle':0.45,'height':0.35,'race':{'caucasian':0,'asian':1,'african':0}},
 'skin':'middleage_asian_male','hair':'short02','brows':'eyebrow001','clothes':['male_casualsuit02','shoes01','kwnet_at_optical_glasses']})
wi,wr=chars.build({'name':'wife','macro':{'gender':0.0,'age':0.6,'weight':0.45,'muscle':0.4,'height':0.3,'race':{'caucasian':0,'asian':1,'african':0}},
 'skin':'middleage_asian_female','hair':'rehmanpolanski_hair_bun_brown','brows':'eyebrow001','clothes':['female_casualsuit01','toigo_ankle_boots_female']})
for r in (ar,wr): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
ar.location=(0.0,3.55,0); ar.rotation_euler=(0,0,R(180)); wr.location=(KX,2.6,0); wr.rotation_euler=(0,0,R(180))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d17/set.blend'); print('SET OK')
