import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.01,0.012,0.012)); T='/home/claude/d13/t/'; R=math.radians; random.seed(5)
# ================= LAB (origin) =================
lino=bpy.data.materials.new('lino'); nt=lino.node_tree; p=nt.nodes['Principled BSDF']
tc=nt.nodes.new('ShaderNodeTexCoord'); ck=nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value=3.3
nt.links.new(tc.outputs['Object'],ck.inputs[0]); ck.inputs['Color1'].default_value=(0.42,0.38,0.3,1); ck.inputs['Color2'].default_value=(0.3,0.29,0.24,1)
nz=nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=60; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=0.25
nt.links.new(ck.outputs[0],mx.inputs[6]); nt.links.new(nz.outputs[1],mx.inputs[7]); nt.links.new(mx.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=0.3; p.inputs['Coat Weight'].default_value=0.25
we.prim('plane',(0,1,0),(5,5,1),m=lino,name='labfloor')
wall=we.mat('labwall',(0.55,0.6,0.5),0.7,bump=(30,0.08)); base=we.mat('baseboard',(0.12,0.13,0.12),0.5)
for (x,y,rz,w) in [(0,3.5,0,10),(-4,1,90,6),(4,1,-90,6)]:
    we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=wall)
    we.prim('cube',(x,y,0.06),(w/2 if rz==0 else 0.02,0.02 if rz==0 else w/2,0.06),m=base)
ceil=we.mat('tiles',(0.75,0.75,0.72),0.8,bump=(80,0.1)); we.prim('plane',(0,1,3),(5,5,1),(180,0,0),m=ceil)
# fluorescent troffers (emissive)
tube=we.mat('tube',(1,1,1),0.3,emit=(0.92,1.0,0.95),es=9)
for x in (-2,0.3,2.6):
    for y in (-0.5,1.6):
        we.prim('cube',(x,y,2.985),(0.6,0.15,0.01),m=we.mat('troffer',(0.85,0.85,0.85),0.4))
        for dy in (-0.06,0.06): we.prim('cyl',(x,y+dy,2.965),(0.012,0.012,0.56),(0,90,0),m=tube,seg=10)
# calendar + blinds window
we.prim('plane',(-1.8,3.49,1.65),(0.24,0.32,1),(90,0,0),m=we.imgmat('cal',T+'calendar.png',0.7))
win=we.prim('plane',(2.2,3.49,1.7),(0.9,0.7,1),(90,0,0),m=we.mat('winlight',(0,0,0),1,emit=(0.75,0.85,1.0),es=2.0))
slat=we.mat('slat',(0.8,0.78,0.7),0.5)
for k in range(22): we.prim('cube',(2.2,3.45,1.05+k*0.062),(0.92,0.02,0.004),(20,0,0),m=slat)
# benches (steel frame + black laminate top)
steel=we.mat('steel',(0.5,0.52,0.53),0.35,1.0); top=we.mat('benchtop',(0.04,0.04,0.045),0.35,coat=0.4)
def bench(x,y,w=2.2,d=0.75,name='bench'):
    we.prim('cube',(x,y,0.9),(w/2,d/2,0.025),m=top,bevel=0.004,name=name)
    for sx in (-1,1):
        for sy in (-1,1): we.prim('cube',(x+sx*(w/2-0.05),y+sy*(d/2-0.05),0.44),(0.025,0.025,0.44),m=steel)
    we.prim('cube',(x,y,0.15),(w/2-0.05,d/2-0.05,0.01),m=steel)
bench(0,1.2,name='mainbench'); bench(-2.6,2.9,2.4,0.6); bench(2.6,2.9,2.4,0.6)
# instrument racks on back benches
scope=[we.imgmat(f'scope{k}',T+f'scope{k}.png',0.4,emit=1.6) for k in range(2)]
case=we.mat('instcase',(0.55,0.5,0.42),0.45); knob=we.mat('knob',(0.05,0.05,0.05),0.3)
for i,x in enumerate([-3.3,-2.4,-1.6,1.8,2.7,3.4]):
    we.prim('cube',(x,2.95,1.1),(0.3,0.22,0.18),m=case,bevel=0.01)
    we.prim('plane',(x-0.08,2.725,1.12),(0.11,0.08,1),(90,0,0),m=scope[i%2])
    for k in range(4): we.prim('cyl',(x+0.12+0.05*(k%2),2.72,1.05+0.07*(k//2)),(0.012,0.012,0.01),(90,0,0),m=knob,seg=12)
we.ph('vintage_radio_transceiver',loc=(-2.0,2.95,0.925)); we.ph('desk_lamp_arm_01',loc=(-0.8,1.45,0.925),rot=(0,0,-30))
we.ph('metal_toolbox',loc=(0.9,1.4,0.925),rot=(0,0,10)); we.ph('wall_clock',loc=(0.3,3.48,2.35),rot=(90,0,0))
we.ph('potted_plant_01',loc=(3.5,0.0,0))
tv=we.ph('Television_01',loc=(0.75,1.3,0.925),rot=(0,0,-15),scale=0.85)
we.ph('SchoolChair_01',loc=(-0.3,0.55,0),rot=(0,0,170))
# ---- the prototype camera (toaster-size) ----
alu=we.mat('alu',(0.62,0.62,0.6),0.3,1.0,bump=(300,0.05)); blk=we.mat('blackpaint',(0.02,0.02,0.02),0.45)
pcb=we.mat('pcb',(0.05,0.25,0.12),0.4); chip=we.mat('chip',(0.02,0.02,0.02),0.25); gold=we.mat('pins',(0.8,0.6,0.25),0.25,1.0)
cam=bpy.data.objects.new('protocam',None); we.link(cam)
def part(o): o.parent=cam; return o
part(we.prim('cube',(0,0,0.11),(0.11,0.15,0.1),m=alu,bevel=0.006))
part(we.prim('cube',(0,0,0.215),(0.112,0.152,0.006),m=blk,bevel=0.002))
for k in range(3): part(we.prim('cube',(0.0,-0.1+k*0.1,0.205),(0.09,0.004,0.012),m=pcb))
for k in range(9): part(we.prim('cube',(-0.07+0.035*(k%5),-0.1+0.1*(k//5)+0.003,0.222),(0.012,0.006,0.004),m=chip))
lb=part(we.prim('cyl',(0,-0.17,0.12),(0.035,0.035,0.035),(90,0,0),m=blk,seg=32,smooth=True))
part(we.prim('cyl',(0,-0.206,0.12),(0.028,0.028,0.004),(90,0,0),m=we.mat('lens',(0.02,0.03,0.05),0.0,coat=1.0,trans=0.3),seg=32,smooth=True))
part(we.prim('torus',(0,-0.205,0.12),(1,1,1),(90,0,0),m=alu,major_radius=0.031,minor_radius=0.003))
cp=we.ph('cassette_player',loc=(0.13,0.0,0.06),rot=(0,0,90),scale=0.9); cp.parent=cam
for k in range(4):
    c=part(we.prim('cyl',(-0.06+0.04*k,0.152,0.14),(0.004,0.004,0.05),(80,0,0),m=we.mat(f'wire{k}',[(0.8,0.1,0.1),(0.1,0.2,0.8),(0.9,0.8,0.1),(0.1,0.1,0.1)][k],0.4),seg=8))
part(we.prim('cube',(-0.07,-0.15,0.205),(0.012,0.004,0.008),m=we.mat('led',(0,0,0),0.3,emit=(1,0.1,0.05),es=8)))
cam.location=(0.0,1.15,0.925)
# ---- lights (lab) ----
we.area((0,0.5,2.9),(0,1.2,0.9),power=280,size=2.5,color=(0.92,1.0,0.94),name='labtop')
we.area((-2.5,-1.5,1.8),(0,1.2,1.0),power=90,size=1.5,color=(1.0,0.82,0.6),name='labkey')
we.area((2.5,3.3,1.8),(0,1.2,1.0),power=60,size=1.0,color=(0.7,0.85,1.0),name='labrim')
# ================= BOARDROOM (x=+20) =================
BX=20
panel=we.pbr('bpanel','dark_paneled_wood',scale=0.8,tint=(0.7,0.5,0.35))
we.prim('plane',(BX,1,0),(4,4,1),m=we.mat('carpet',(0.25,0.08,0.05),0.95,bump=(200,0.2)))
for (x,y,rz,w) in [(BX,3.5,0,8),(BX-4,1,90,6),(BX+4,1,-90,6)]: we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=panel)
we.prim('plane',(BX,1,2.8),(4,4,1),(180,0,0),m=we.mat('bceil',(0.6,0.55,0.48),0.8))
walnut=we.pbr('bwalnut','dark_wood',scale=1.0,tint=(0.7,0.5,0.4))
we.prim('cube',(BX,1.4,0.75),(1.4,0.55,0.03),m=walnut,bevel=0.01,name='boardtable')
for sx in (-1,1): we.prim('cube',(BX+sx*1.2,1.4,0.37),(0.06,0.4,0.37),m=walnut)
for i,x in enumerate([-0.8,0.8]): we.ph('dining_chair_02',loc=(BX+x,2.15,0),rot=(0,0,180))
we.prim('plane',(BX,3.48,1.6),(0.6,0.42,1),(90,0,0),m=we.mat('painting',(0.15,0.12,0.08),0.6,bump=(20,0.3)))
we.ph('fancy_picture_frame_01',loc=(BX,3.47,1.6),rot=(90,0,0),scale=2.2)
we.area((BX,0.6,2.7),(BX,1.4,0.8),power=160,size=1.2,color=(1,0.82,0.6),name='bkey')
we.area((BX-2.5,-1.2,1.7),(BX,1.6,1.2),power=60,size=1.2,color=(1,0.85,0.7),name='bfill')
we.area((BX+2,3.2,2.0),(BX,1.8,1.3),power=70,size=0.8,color=(0.8,0.85,1),name='brim')
# ================= FACTORY (x=-20) =================
FX=-20
we.prim('plane',(FX,0,0),(6,12,1),m=we.mat('concrete',(0.35,0.35,0.34),0.6,bump=(25,0.3)))
we.prim('plane',(FX,12,3),(6,0.1,3),(90,0,0),m=we.mat('fwall',(0.25,0.27,0.27),0.7))
belt=we.mat('belt',(0.03,0.03,0.03),0.75,bump=(150,0.2))
we.prim('cube',(FX,0,0.8),(0.35,12,0.03),m=belt,name='conveyor')
for y in range(-12,13,1):
    we.prim('cyl',(FX,y,0.76),(0.025,0.025,0.36),(0,90,0),m=steel,seg=12)
    for sx in (-1,1): we.prim('cube',(FX+sx*0.38,y,0.4),(0.02,0.02,0.4),m=steel)
for sx in (-1,1): we.prim('cube',(FX+sx*0.38,0,0.82),(0.015,12,0.04),m=steel)
fb=we.imgmat('filmbox',T+'filmbox.png',0.45,box=True,scale=1.0,gen=True)
boxes=bpy.data.objects.new('boxes',None); we.link(boxes)
for k in range(48):
    b=we.prim('cube',(FX,-11.5+k*0.5,0.88),(0.09,0.06,0.05),(0,0,90),m=fb,bevel=0.003); b.parent=boxes
LAMP=[]
for k,y in enumerate(range(-8,10,3)):
    sh=we.ph('hanging_industrial_lamp',loc=(FX,y,2.8)); L=we.spot((FX,y,2.55),(FX,y,0),power=1500,angle=70,blend=0.6,color=(1,0.85,0.6),r=0.1,name=f'flamp{k}')
    bulb=we.prim('sph',(FX,y,2.6),(1,1,1),m=we.mat(f'bulb{k}',(1,1,1),0.3,emit=(1,0.85,0.6),es=30),seg=16,radius=0.05,name=f'fbulb{k}')
# ================= characters =================
sas,sr=chars.build({'name':'sas','macro':{'gender':1.0,'age':0.32,'weight':0.45,'muscle':0.5,'height':0.55,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male','hair':'short03','brows':'eyebrow011','clothes':['namuhekam_male_polo_shirt','toigo_wool_pants','shoes03','kwnet_at_optical_glasses']})
e1,e1r=chars.build({'name':'ex1','macro':{'gender':1.0,'age':0.85,'weight':0.7,'muscle':0.4,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'old_caucasian_male','hair':'short02','brows':'eyebrow007','clothes':['toigo_male_double-breasted_suit','shoes01']})
e2,e2r=chars.build({'name':'ex2','macro':{'gender':1.0,'age':0.7,'weight':0.55,'muscle':0.45,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes02']})
for r in (sr,e1r,e2r): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
sr.location=(0,1.9,0); sr.rotation_euler=(0,0,0)
e1r.location=(BX-0.6,2.05,0); e2r.location=(BX+0.55,2.05,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d13/set.blend'); print('SET OK')
