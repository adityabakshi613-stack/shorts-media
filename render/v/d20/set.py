import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.02,0.02,0.03)); T='/home/claude/d20/t/'; R=math.radians; random.seed(20)
sky=bpy.data.worlds.new('dusk'); sky.use_fake_user=True; nt=sky.node_tree; bg=nt.nodes['Background']; st=nt.nodes.new('ShaderNodeTexSky')
try: st.sky_type='NISHITA'; st.sun_elevation=R(2); st.sun_rotation=R(250)
except Exception: pass
nt.links.new(st.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=0.45
# ===== tank farm (origin) =====
we.prim('plane',(0,0,0),(60,60,1),m=we.mat('gravel',(0.25,0.24,0.22),0.85,bump=(40,0.6)),name='ground')
tankm=we.mat('tankpaint',(0.82,0.8,0.74),0.45,0.2,bump=(8,0.05)); rust=we.mat('rail',(0.35,0.22,0.12),0.6,0.6)
TANKS=[]
for i in range(4):
    for j in range(3):
        x,y=-15+i*10,-5+j*11; t=we.prim('cyl',(x,y,4),(1,1,1),m=tankm,seg=64,radius=4,depth=8,smooth=True,name=f'tank{i}{j}')
        we.prim('cyl',(x,y,8.15),(1,1,1),m=tankm,seg=64,radius=4.05,depth=0.3,smooth=True)
        rail=we.prim('torus',(x,y,9.0),(1,1,1),m=rust,major_radius=3.9,minor_radius=0.03)
        for k in range(16):
            a=k*math.pi/8; we.prim('cyl',(x+math.cos(a)*3.9,y+math.sin(a)*3.9,8.6),(1,1,1),m=rust,seg=6,radius=0.025,depth=0.8)
        for z in range(1,9): we.prim('cube',(x+4.02,y,z),(0.02,0.3,0.02),m=rust)
        for sy in (-1,1): we.prim('cube',(x+4.05,y+sy*0.3,4.5),(0.02,0.02,4.5),m=rust)
        TANKS.append(t)
for k in range(8):
    we.prim('cyl',(-20+k*6,-12,0.5),(1,1,1),(0,90,0),m=rust,seg=12,radius=0.2,depth=6)
for k in range(10): we.spot((-18+k*4,-14,7),(-18+k*4,-5,0),power=1200,angle=60,blend=0.5,color=(1,0.8,0.5),r=0.1,name=f'yard{k}')
# ===== office (x=+80) =====
OX=80
we.prim('plane',(OX,1,0),(4,4,1),m=we.pbr('ofl','dark_wood',scale=0.7,tint=(0.5,0.36,0.26)))
for (x,y,rz,w) in [(OX,3.5,0,8),(OX-4,1,90,6),(OX+4,1,-90,6)]: we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=we.pbr('owall','dark_paneled_wood',scale=0.8,tint=(0.6,0.45,0.32)))
we.prim('plane',(OX+1.2,3.48,1.7),(0.9,0.7,1),(90,0,0),m=we.mat('owin',(0,0,0),1,emit=(1,0.7,0.45),es=2.0))
tw=we.pbr('desk','dark_wood',scale=1.2,tint=(0.45,0.3,0.2))
we.prim('cube',(OX,1.8,0.76),(0.85,0.42,0.03),m=tw,bevel=0.01,name='desk'); we.prim('cube',(OX,1.8,0.38),(0.83,0.4,0.37),m=tw)
we.ph('desk_lamp_arm_01',loc=(OX-0.6,1.95,0.79)); we.ph('metal_office_desk',loc=(OX-3,2.5,0),rot=(0,0,90)) if False else None
we.area((OX+1.2,2.8,2.2),(OX,1.8,1.0),power=140,size=1.2,color=(1,0.8,0.55),name='okey'); we.area((OX-2,0,1.8),(OX,1.6,1.2),power=50,size=1.2,color=(0.75,0.85,1),name='ofill')
# ===== cutaway tank (x=-80) =====
CX=-80
we.prim('plane',(CX,0,0),(8,8,1),m=we.mat('cfloor',(0.06,0.06,0.07),0.4,coat=0.4))
bm=we.prim('cyl',(CX,0,2),(1,1,1),m=tankm,seg=64,radius=1.5,depth=4,smooth=True,name='cut')
bo=we.prim('cube',(CX,-1.6,2),(1.7,1.6,2.2),name='cutter'); bo.hide_render=True
b=bm.modifiers.new('b','BOOLEAN'); b.object=bo; b.operation='DIFFERENCE'; sol=bm.modifiers.new('s','SOLIDIFY'); sol.thickness=0.05
wat=we.prim('cyl',(CX,0.0,1.6),(1,1,1),m=we.mat('water',(0.05,0.2,0.35),0.05,trans=0.6,ior=1.33,coat=0.5),seg=64,radius=1.44,depth=3.1,name='water')
wb=wat.modifiers.new('b','BOOLEAN'); wb.object=bo; wb.operation='DIFFERENCE'
oil=we.prim('cyl',(CX,0.0,3.2),(1,1,1),m=we.mat('goldoil',(0.85,0.55,0.08),0.05,trans=0.3,coat=1.0,emit=(0.8,0.45,0.05),es=0.3),seg=64,radius=1.44,depth=0.1,name='oillayer')
ob=oil.modifiers.new('b','BOOLEAN'); ob.object=bo; ob.operation='DIFFERENCE'
we.area((CX+3,-4,5),(CX,0,2),power=500,size=3,color=(1,0.9,0.8),name='ckey'); we.area((CX-3,-2,3),(CX,0,2),power=200,size=2,color=(0.5,0.7,1),name='cfill')
# ===== characters =====
de,dr=chars.build({'name':'tino','macro':{'gender':1.0,'age':0.6,'weight':0.85,'muscle':0.45,'height':0.4,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short03','brows':'eyebrow007','clothes':['toigo_male_double-breasted_suit','shoes01']})
ins,ir=chars.build({'name':'insp','macro':{'gender':1.0,'age':0.4,'weight':0.5,'muscle':0.55,'height':0.6,'race':{'caucasian':0.3,'asian':0,'african':0.7}},
 'skin':'young_african_male','hair':'short01','brows':'eyebrow001','clothes':['male_casualsuit04','shoes02']})
for r in (dr,ir): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
dr.location=(OX,2.4,0); ir.location=(-15+1.2,-5,8.3)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d20/set.blend'); print('SET OK')
