import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
from sh import lathe
s=we.setup(spp=12,world=(0.5,0.55,0.7),strength=0.6); R=math.radians; random.seed(29); T='/home/claude/d29/t/'
WAT=we.mat('water',(0.03,0.08,0.12),0.04,coat=1,bump=(3,0.3))
# ===== city (origin): island along Y =====
we.prim('plane',(0,0,0),(120,120,1),m=WAT)
isl=we.prim('cube',(0,0,0.5),(7,30,0.6),m=we.pbr('isl','brushed_concrete_03',scale=0.3,tint=(0.45,0.45,0.45)),bevel=1.0,name='island')
WIN=we.imgmat('win',T+'win.png',0.3,emit=1.2,box=True,gen=False) if False else None
win=bpy.data.materials.new('win'); win.use_nodes=True; nt=win.node_tree; bs=nt.nodes['Principled BSDF']
tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load(T+'win.png'); tx.projection='BOX'; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(0.05,0.05,0.03)
nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],tx.inputs[0]); nt.links.new(tx.outputs[0],bs.inputs['Base Color']); nt.links.new(tx.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=0.8; bs.inputs['Roughness'].default_value=0.25; bs.inputs['Metallic'].default_value=0.4
towers=[]
for k in range(260):
    x=random.uniform(-6,6); y=random.uniform(-28,28); dist=min(abs(y-14),abs(y+18))
    h=random.uniform(4,10)+max(0,26-dist*1.6)*random.uniform(0.5,1.2)
    w=random.uniform(0.6,1.4); t=we.prim('cube',(x,y,1.1+h/2),(w,w*random.uniform(0.8,1.3),h/2),m=win,name=f'tw{k}'); towers.append(t)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=2.5; sun.data.color=(1,0.65,0.4); sun.rotation_euler=(R(80),0,R(-50))
# ===== 1626 beach (x=200) =====
BX=200
we.prim('plane',(BX,0,0),(30,30,1),m=we.pbr('sand','clay_plaster',scale=0.4,tint=(0.85,0.75,0.55)))
we.prim('plane',(BX,-18,0.05),(60,10,1),m=WAT)
we.ph('fir_tree_01',loc=(BX-6,10,0))
for o in [o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)>1000000]: bpy.data.objects.remove(o)
src=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('NurbsPath')][:1]
for k in range(40):
    x,y=random.uniform(-16,16),random.uniform(5,24)
    for o in src:
        c=o.copy(); bpy.context.collection.objects.link(c); c.parent=None; c.matrix_world=o.matrix_world.copy(); c.location=(BX+x,y,0); c.scale=[v*random.uniform(0.8,1.3) for v in o.matrix_world.to_scale()]
cr=we.ph('wooden_crate_01',loc=(BX+0.4,0.3,0))
KET=we.mat('copper',(0.9,0.45,0.28),0.25,1.0); 
k1=lathe('kettle',[(0,0),(0.12,0.0),(0.15,0.08),(0.13,0.16),(0.09,0.19),(0,0.19)],KET) if True else None
k1.location=(BX-0.5,0.0,0)
CL=we.mat('cloth',(0.15,0.2,0.5),0.9,bump=(200,0.4)); we.prim('cube',(BX-0.2,-0.4,0.06),(0.25,0.18,0.06),(0,0,15),m=CL,bevel=0.03)
CL2=we.mat('cloth2',(0.6,0.1,0.08),0.9,bump=(200,0.4)); we.prim('cube',(BX-0.15,-0.35,0.15),(0.22,0.16,0.03),(0,0,-10),m=CL2,bevel=0.02)
for i in range(60):
    a=random.uniform(0,6.28); r=random.uniform(0,0.12); we.prim('sph',(BX+0.25+r*math.cos(a),-0.55+r*math.sin(a),0.012),(1,1,1),m=we.mat(f'bd{i%5}',[(0.9,0.9,0.95),(0.1,0.3,0.8),(0.8,0.1,0.1),(0.1,0.6,0.3),(0.9,0.7,0.1)][i%5],0.15,coat=0.5),seg=10,radius=0.012)
we.prim('plane',(BX+0.4,0.3,0.0),(0.2,0.14,1),m=we.imgmat('deed',T+'deed.png',0.8),name='deed')
b,r=chars.build({'name':'pm','macro':{'gender':1.0,'age':0.45,'weight':0.55,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['toigo_male_double-breasted_suit','shoes01']})
chars.beard(b,((0.5,0.4),0.012,25000)); chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(BX+1.0,1.2,0); r.rotation_euler=(0,0,R(30))
# ===== table (x=300) =====
TX=300
we.prim('plane',(TX,0,0),(3,3,1),m=we.pbr('tbl','brown_planks_05',scale=1.2,tint=(0.35,0.22,0.14)))
we.prim('plane',(TX,1.4,1.4),(3,1.4,1),(90,0,0),m=we.mat('bgd',(0.03,0.04,0.05),0.8))
we.spot((TX-0.8,-1.2,1.4),(TX,0,0),power=300,angle=40,color=(1,0.85,0.65)); we.area((TX+1,-1,1),(TX,0,0.2),power=60,size=1,color=(0.6,0.7,1),name='tfill')
GL=we.mat('hglass',(1,1,1),0.02,trans=1,ior=1.45)
lathe('hourglass',[(0.0,0.0),(0.09,0.0),(0.1,0.04),(0.09,0.12),(0.02,0.2),(0.09,0.28),(0.1,0.36),(0.09,0.4),(0,0.4)],GL,thick=0.003).location=(TX+0.35,0.25,0.012)
for z in (0.0,0.41): we.prim('cyl',(TX+0.35,0.25,z+0.006),(1,1,1),m=we.mat('hwood',(0.25,0.13,0.06),0.5),seg=32,radius=0.12,depth=0.012)
SND=we.mat('sandg',(0.9,0.7,0.35),0.9)
we.prim('cone',(TX+0.35,0.25,0.06),(1,1,1),m=SND,seg=24,radius1=0.075,radius2=0.005,depth=0.09,name='sandbot')
we.prim('cone',(TX+0.35,0.25,0.29),(1,1,1),(180,0,0),m=SND,seg=24,radius1=0.07,radius2=0.005,depth=0.09,name='sandtop')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d29/set.blend'); print('SET OK')
