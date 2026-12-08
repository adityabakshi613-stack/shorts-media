import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars, car
s=we.setup(spp=12,world=(0.01,0.011,0.013)); T='/home/claude/d15/t/'; R=math.radians; random.seed(15)
conc=we.mat('concrete',(0.32,0.31,0.29),0.55,bump=(30,0.25)); steel=we.mat('steel',(0.4,0.42,0.44),0.35,1.0)
brick=we.pbr('brick','brick_moss_001',scale=0.7,tint=(0.8,0.7,0.65))
# ================= TRACTOR FACTORY (origin) =================
we.prim('plane',(0,4,0),(8,10,1),m=conc,name='ffloor')
for (x,y,rz,w) in [(0,12,0,16),(-7,4,90,16),(7,4,-90,16)]: we.prim('plane',(x,y,3),(w/2,3,1),(90,0,rz),m=brick)
for y in range(-4,13,3): we.prim('cube',(0,y,5.6),(7,0.08,0.12),m=steel)
for k,y in enumerate(range(-2,12,3)):
    we.ph('hanging_industrial_lamp',loc=(-1.6,y,5.4)); we.spot((-1.6,y,5.1),(-1.6,y,0),power=520,angle=75,blend=0.6,color=(1,0.82,0.55),r=0.1,name=f'fl{k}')
    we.ph('hanging_industrial_lamp',loc=(2.2,y,5.4)); we.spot((2.2,y,5.1),(2.2,y,0),power=520,angle=75,blend=0.6,color=(1,0.82,0.55),r=0.1,name=f'fr{k}')
for k in range(5): car.build_tractor(f'trac{k}',loc=(-1.6,k*2.6,0),rz=90)
for k in range(3): car.build_tractor(f'tracB{k}',color=(0.85,0.35,0.05),loc=(2.4,1+k*3.2,0),rz=-75)
we.ph('metal_tool_chest',loc=(4.8,-0.5,0),rot=(0,0,-90)); we.ph('portable_welding_cart',loc=(4.6,2.2,0),rot=(0,0,-110))
for k in range(4): we.ph('old_tyre',loc=(5.4,4+k*0.15,0.1+k*0.22),rot=(0,0,k*20))
we.area((0,-6,4),(0,3,1),power=500,size=6,color=(0.75,0.85,1.0),name='fdoor')
# ================= GARAGE BENCH (x=+12): clutch discs =================
GX=12
we.prim('plane',(GX,1,0),(3,3,1),m=conc); we.prim('plane',(GX,3,2),(3,2,1),(90,0,0),m=brick)
bw=we.pbr('benchwood','dark_wood',scale=1.5,tint=(0.6,0.45,0.35))
we.prim('cube',(GX,1.6,0.9),(1.2,0.45,0.04),m=bw,bevel=0.01,name='gbench')
for x in (-1.1,1.1): we.prim('cube',(GX+x,1.6,0.45),(0.05,0.4,0.45),m=steel)
we.ph('adjustable_wrench',loc=(GX-0.5,1.45,0.94),rot=(0,0,30)); we.ph('combination_wrench',loc=(GX+0.55,1.4,0.94),rot=(0,0,-20)); we.ph('oil_tin',loc=(GX+0.8,1.8,0.94))
we.area((GX-0.6,0.6,2.2),(GX,1.6,0.9),power=120,size=1.0,color=(1,0.85,0.65),name='gkey')
we.area((GX+1.2,2.6,1.8),(GX,1.6,0.95),power=50,size=0.8,color=(0.7,0.8,1),name='grim')
# ================= ENZO OFFICE (x=+24) =================
OX=24
we.prim('plane',(OX,1,0),(4,4,1),m=we.pbr('parquet','dark_wood',scale=0.8,tint=(0.7,0.5,0.36)))
pan=we.pbr('opanel','dark_paneled_wood',scale=0.8,tint=(0.65,0.48,0.35))
for (x,y,rz,w) in [(OX,3.5,0,8),(OX-4,1,90,6),(OX+4,1,-90,6)]: we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=pan)
we.prim('plane',(OX,1,3),(4,4,1),(180,0,0),m=we.mat('oceil',(0.5,0.45,0.4),0.8))
we.prim('plane',(OX+1.6,3.48,1.7),(0.7,0.8,1),(90,0,0),m=we.mat('owin',(0,0,0),1,emit=(1.0,0.85,0.65),es=2.2))
dw=we.pbr('deskw','dark_wood',scale=1.2,tint=(0.55,0.35,0.25))
we.prim('cube',(OX,2.3,0.76),(0.9,0.42,0.03),m=dw,bevel=0.01,name='desk'); we.prim('cube',(OX,2.3,0.38),(0.88,0.4,0.37),m=dw)
we.ph('desk_lamp_arm_01',loc=(OX-0.6,2.4,0.79)); we.ph('fancy_picture_frame_01',loc=(OX-1.4,3.47,1.7),rot=(90,0,0),scale=2.0)
we.area((OX+1.6,2.6,2.2),(OX,1.6,1.2),power=150,size=1.2,color=(1,0.82,0.6),name='okey')
we.area((OX-2,-1,1.8),(OX,1.8,1.3),power=50,size=1.2,color=(0.7,0.8,1),name='ofill')
# ================= DRAFTING (x=+36) =================
DX=36
we.prim('plane',(DX,1,0),(3,3,1),m=we.pbr('dparq','dark_wood',scale=0.8,tint=(0.6,0.45,0.35)))
we.prim('plane',(DX,3,1.5),(3,1.5,1),(90,0,0),m=pan)
bp=we.prim('plane',(DX,1.3,1.0),(0.7,0.5,1),(-28,0,0),m=we.imgmat('blueprint',T+'blueprint.png',0.6),name='blueprint')
we.prim('cube',(DX,1.32,0.96),(0.74,0.54,0.02),(-28,0,0),m=dw)
we.ph('desk_lamp_arm_01',loc=(DX+0.7,1.6,0.96),rot=(0,0,-150))
we.area((DX+0.5,0.6,2.0),(DX,1.3,1.0),power=90,size=0.8,color=(1,0.85,0.65),name='dkey')
# ================= SHOWROOM (x=+48): covered car reveal =================
SX=48
we.prim('plane',(SX,0,0),(6,6,1),m=we.mat('gloss',(0.02,0.02,0.022),0.08,coat=1.0),name='showfloor')
cc=we.ph('covered_car',loc=(SX,0.5,0),rot=(0,0,-30))
hl=we.mat('showhl',(1,1,1),0.1,emit=(1,0.95,0.85),es=0.0); hl.use_fake_user=True
for k,(x,y) in enumerate([(-2.5,-1.5),(2.5,-1.5),(0,2.5)]):
    we.spot((SX+x,y,4.5),(SX,0.5,0.4),power=0,angle=30,blend=0.3,color=(1,0.9,0.75),r=0.05,name=f'show{k}')
# ================= NIGHT ROAD (x=-30) =================
RX=-30
we.prim('plane',(RX,0,0),(4,60,1),m=we.pbr('asphalt','asphalt_02' if False else 'dark_wood',scale=0.2,tint=(0.08,0.08,0.09),rough_mul=1.2),name='road')
for k in range(-28,30,3): we.prim('plane',(RX,k,0.002),(0.06,0.6,1),m=we.mat('lane',(0.9,0.85,0.6),0.5,emit=(0.5,0.45,0.3),es=0.3))
we.prim('plane',(RX-14,0,-0.01),(10,60,1),m=we.mat('field',(0.02,0.03,0.02),0.9)); we.prim('plane',(RX+14,0,-0.01),(10,60,1),m=we.mat('field2',(0.02,0.03,0.02),0.9))
car.build_car('red',(0.55,0.01,0.01),(RX-1.0,-20,0),rz=90,style='gt'); car.build_car('gold',(0.85,0.5,0.04),(RX+1.0,-22,0),rz=90,style='wedge')
# ================= characters =================
fe,fr=chars.build({'name':'fer','macro':{'gender':1.0,'age':0.62,'weight':0.62,'muscle':0.5,'height':0.45,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short02','brows':'eyebrow007','clothes':['male_elegantsuit01','shoes02']})
en,er=chars.build({'name':'enz','macro':{'gender':1.0,'age':0.8,'weight':0.6,'muscle':0.45,'height':0.6,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'old_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['toigo_male_double-breasted_suit','shoes01','kwnet_at_optical_glasses']})
for r in (fr,er): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
fr.location=(0.2,1.5,0); er.location=(OX,2.9,0); er.rotation_euler=(0,0,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d15/set.blend'); print('SET OK')
