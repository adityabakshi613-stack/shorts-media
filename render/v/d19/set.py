import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.012,0.01,0.008)); T='/home/claude/d19/t/'; R=math.radians; random.seed(19)
# ===== Victorian parlor (origin) =====
we.prim('plane',(0,1,0),(5,5,1),m=we.pbr('pfloor','dark_wood',scale=0.7,tint=(0.6,0.42,0.3)))
wall=bpy.data.materials.new('wallpaper'); nt=wall.node_tree; p=nt.nodes['Principled BSDF']
tc=nt.nodes.new('ShaderNodeTexCoord'); wv=nt.nodes.new('ShaderNodeTexWave'); wv.wave_type='RINGS'; wv.inputs['Scale'].default_value=6; nt.links.new(tc.outputs['Object'],wv.inputs['Vector'])
cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(0.12,0.22,0.15,1); cr.color_ramp.elements[1].color=(0.2,0.32,0.22,1); nt.links.new(wv.outputs['Fac'],cr.inputs[0]); nt.links.new(cr.outputs[0],p.inputs['Base Color']); p.inputs['Roughness'].default_value=0.75
pan=we.pbr('wains','dark_paneled_wood',scale=0.8,tint=(0.6,0.42,0.3))
for (x,y,rz,w) in [(0,3.5,0,10),(-4,1,90,6),(4,1,-90,6)]:
    we.prim('plane',(x,y,1.95),(w/2,1.05,1),(90,0,rz),m=wall); we.prim('plane',(x,y,0.45),(w/2,0.45,1),(90,0,rz),m=pan)
we.prim('plane',(0,1,3),(5,5,1),(180,0,0),m=we.mat('pceil',(0.55,0.5,0.42),0.8))
tw=we.pbr('ptable','dark_wood',scale=1.2,tint=(0.5,0.3,0.2),rough_mul=0.6)
we.prim('cyl',(0,1.2,0.76),(1,1,1),m=tw,seg=64,radius=0.75,depth=0.04,name='table',smooth=True); we.prim('cyl',(0,1.2,0.38),(1,1,1),m=tw,seg=24,radius=0.08,depth=0.74)
we.ph('vintage_oil_lamp',loc=(0.5,1.55,0.78)); we.ph('fancy_picture_frame_01',loc=(-1.2,3.48,1.9),rot=(90,0,0),scale=2.4); we.ph('mantel_clock_01',loc=(1.6,3.3,1.2),rot=(0,0,180))
we.prim('cube',(1.6,3.3,0.58),(0.7,0.18,0.6),m=pan)
we.point((0.5,1.55,1.1),power=30,color=(1,0.65,0.3),r=0.04,name='lampL')
we.area((-1.5,-1.0,2.3),(0,1.2,0.8),power=120,size=1.5,color=(1,0.82,0.6),name='key')
we.area((2.0,2.8,1.8),(0,1.2,0.8),power=40,size=1,color=(0.7,0.8,1),name='rim')
TZ=0.78
board=we.prim('cube',(0,1.2,TZ+0.006),(0.25,0.25,0.006),m=we.imgmat('b1904',T+'board1904.png',0.5,box=True,gen=True),bevel=0.002,name='board')
# ===== 1930s office (x=+20) for Darrow =====
OX=20
we.prim('plane',(OX,1,0),(4,4,1),m=we.pbr('ofl','dark_wood',scale=0.7,tint=(0.5,0.36,0.26)))
for (x,y,rz,w) in [(OX,3.5,0,8),(OX-4,1,90,6),(OX+4,1,-90,6)]: we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=we.mat('owall',(0.55,0.5,0.4),0.7,bump=(30,0.05)))
we.prim('plane',(OX,3.48,1.7),(0.9,0.8,1),(90,0,0),m=we.mat('owin',(0,0,0),1,emit=(0.9,0.85,0.7),es=2.0))
dk=we.prim('cube',(OX,1.8,0.76),(0.8,0.4,0.03),m=tw,bevel=0.01,name='odesk'); we.prim('cube',(OX,1.8,0.38),(0.78,0.38,0.37),m=tw)
b2=we.prim('cube',(OX,1.75,0.79+0.006),(0.25,0.25,0.006),m=we.imgmat('b1935',T+'board1935.png',0.5,box=True,gen=True),bevel=0.002,name='board2')
we.area((OX+1.5,2.8,2.2),(OX,1.8,1.0),power=130,size=1.2,color=(1,0.9,0.75),name='okey'); we.area((OX-2,0,1.8),(OX,1.6,1.2),power=50,size=1.2,color=(0.75,0.85,1),name='ofill')
# ===== characters =====
li,lr=chars.build({'name':'lizzie','macro':{'gender':0.0,'age':0.55,'weight':0.45,'muscle':0.4,'height':0.45,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_female','hair':'rehmanpolanski_hair_bun_brown','brows':'eyebrow001','clothes':['toigo_female_double-breasted_suit','toigo_ankle_boots_female']})
da,dr=chars.build({'name':'darrow','macro':{'gender':1.0,'age':0.55,'weight':0.5,'muscle':0.5,'height':0.55,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short02','brows':'eyebrow007','clothes':['male_elegantsuit01','shoes02']})
for r in (lr,dr): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
lr.location=(0,2.05,0); dr.location=(OX,2.35,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d19/set.blend'); print('SET OK')
