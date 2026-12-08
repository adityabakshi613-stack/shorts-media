import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars, car
from sh import lathe
s=we.setup(spp=12,world=(0.3,0.35,0.5),strength=0.5); R=math.radians; random.seed(33); T='/home/claude/d33/t/'
# ===== cafe roadside (origin) =====
we.prim('plane',(0,0,0),(80,80,1),m=we.pbr('grs','grass_ground',scale=0.3))
we.prim('plane',(0,-6,0.01),(80,2.6,1),m=we.pbr('road','asphalt_02',scale=0.5))
we.prim('plane',(0,-1,0.008),(8,4,1),m=we.pbr('lot','brushed_concrete_03',scale=0.5,tint=(0.7,0.68,0.62)))
WH=we.pbr('siding','brown_planks_05',scale=1,tint=(1.6,1.6,1.55))
we.prim('cube',(0,3,1.6),(5,2.5,1.6),m=WH)
we.prim('cube',(0,3,3.3),(5.4,2.9,0.12),m=we.mat('roofr',(0.6,0.1,0.08),0.5),bevel=0.03)
for k in range(4): we.prim('plane',(-3.3+k*2.2,0.49,1.6),(0.8,0.6,1),(90,0,0),m=we.mat('cwin',(0,0,0),1,emit=(1,0.85,0.6),es=2.0))
we.prim('plane',(0,0.4,4.4),(2.4,0.9,1),(90,0,0),m=we.imgmat('sign',T+'sign.png',0.5,emit=0.5),name='sign')
for x in (-1.8,1.8): we.prim('cyl',(x,0.45,3.6),(1,1,1),m=we.mat('pole',(0.3,0.3,0.32),0.4,0.8),seg=8,radius=0.05,depth=1.4)
pm=we.mat('pump',(0.75,0.1,0.08),0.35,coat=0.6)
for x in (-6,-4.5): we.prim('cube',(x,-1.5,0.8),(0.35,0.3,0.8),m=pm,bevel=0.05); we.prim('sph',(x,-1.5,1.85),(1,1,1),m=we.mat('globe',(1,1,1),0.2,emit=(1,0.95,0.85),es=1),seg=16,radius=0.25)
fs=we.prim('plane',(2.5,0.45,1.0),(0.5,0.25,1),(90,0,0),m=we.imgmat('sale',T+'sale.png',0.6),name='salesign'); fs.hide_render=True
c1=car.build_car('car1',(0.8,0.75,0.6),(-2,-1.5,0),rz=90,style='gt'); c2=car.build_car('car2',(0.15,0.35,0.5),(2.5,-1.8,0),rz=80,style='gt')
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=3; sun.data.color=(1,0.85,0.65); sun.rotation_euler=(R(60),0,R(-30))
# highway (y=-40)
we.prim('plane',(0,-40,0.012),(80,6,1),m=bpy.data.materials['road'] if 'road' in bpy.data.materials else None)
for k in range(5): car.build_car(f'hw{k}',random.choice([(0.7,0.1,0.1),(0.1,0.2,0.6),(0.9,0.9,0.85)]),(-40+k*18,-38+(k%2)*-3,0),rz=0,style='gt')
# ===== long road (x=200) =====
RX=200
we.prim('plane',(RX,0,0),(100,100,1),m=we.pbr('dsand','clay_plaster',scale=0.3,tint=(0.75,0.6,0.4)))
we.prim('plane',(RX,0,0.01),(100,2.5,1),m=we.pbr('road2','asphalt_02',scale=0.5))
for k in range(30): we.prim('plane',(RX-90+k*6,0,0.02),(1.2,0.06,1),m=we.mat('line',(1,0.85,0.2),0.5))
for k in range(20): we.prim('cyl',(RX-90+k*9,3.5,2.5),(1,1,1),m=we.mat('tpole',(0.3,0.2,0.12),0.7),seg=6,radius=0.08,depth=5)
car.build_car('sandcar',(0.85,0.82,0.75),(RX,-1,0),rz=0,style='gt')
# ===== restaurant counter (x=300) =====
KX=300
we.prim('plane',(KX,0,0),(4,4,1),m=we.pbr('kfl','brown_floor_tiles',scale=2))
we.prim('cube',(KX,2.0,1.6),(4,0.1,1.6),m=we.pbr('kwl','clay_plaster',scale=1,tint=(0.75,0.7,0.6)))
we.prim('cube',(KX,0.5,0.5),(1.6,0.35,0.5),m=we.pbr('kct','brown_planks_05',scale=1.2,tint=(0.5,0.3,0.18)),bevel=0.01)
STL=we.mat('steel',(0.7,0.7,0.72),0.25,1.0)
ck=lathe('cooker',[(0,0),(0.12,0),(0.13,0.02),(0.13,0.2),(0.11,0.22),(0,0.22)],STL); ck.location=(KX-0.4,0.5,1.0)
we.prim('cyl',(KX-0.4,0.5,1.25),(1,1,1),m=we.mat('knob',(0.05,0.05,0.05),0.4),seg=12,radius=0.025,depth=0.06)
we.area((KX-1.5,-2,2.4),(KX,0.5,1),power=350,size=1.5,color=(1,0.85,0.65),name='kkey'); we.area((KX+2,-1.5,2),(KX,0.5,1),power=100,size=2,color=(0.6,0.7,1),name='kfill')
# chicken template
CR=we.mat('crust',(0.75,0.42,0.12),0.6,bump=(600,1.0),sss=0.1)
dk=bpy.data.objects.new('drum_t',None); we.link(dk); dk.location=(0,0,-20)
m1=we.prim('sph',(0,0,-20),(0.035,0.03,0.03),m=CR,seg=16); m1.parent=dk; m1.location=(0,0,0)
bn=we.prim('cyl',(0,0,-20),(1,1,1),(0,90,0),m=we.mat('bone',(0.9,0.85,0.75),0.5),seg=10,radius=0.007,depth=0.05); bn.parent=dk; bn.location=(0.045,0,0); bn.rotation_euler=(0,R(90),0)
# ===== desk (x=400) =====
OX=400
we.prim('plane',(OX,0,0),(3,3,1),m=we.pbr('tb','brown_planks_05',scale=1.2,tint=(0.4,0.25,0.15)))
we.prim('plane',(OX,1.2,1.2),(3,1.2,1),(90,0,0),m=we.mat('obg',(0.06,0.05,0.04),0.7))
we.prim('plane',(OX-0.25,0,0.001),(0.2,0.09,1),(0,0,6),m=we.imgmat('ssck',T+'ss.png',0.6),name='sscheck')
we.prim('plane',(OX+0.25,0.05,0.001),(0.22,0.1,1),(0,0,-8),m=we.imgmat('chq',T+'chq.png',0.6),name='cheque')
we.spot((OX-0.6,-0.8,1.2),(OX,0,0),power=220,angle=45,color=(1,0.85,0.65)); we.area((OX+1,-1,1),(OX,0,0.2),power=50,size=1,color=(0.6,0.7,1),name='ofill')
# ===== characters =====
b,r=chars.build({'name':'hs','macro':{'gender':1.0,'age':0.9,'weight':0.65,'muscle':0.4,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':'old_caucasian_male' ,'hair':'short01','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes01']})
chars.beard(b,((0.05,0.0),0.012,25000))
for o in [c for c in bpy.data.objects if c.type=='MESH' and c.parent==r and 'suit' in c.name.lower()]:
    for sl in o.material_slots:
        if sl.material: m=sl.material.copy(); sl.material=m; bs=m.node_tree.nodes.get('Principled BSDF')
        if sl.material and bs: 
            for l in list(bs.inputs['Base Color'].links): m.node_tree.links.remove(l)
            bs.inputs['Base Color'].default_value=(0.9,0.9,0.86,1)
for o in [x for x in bpy.data.objects if x==b or x.parent in (r,b)]:
    for sl in o.material_slots:
        m=sl.material
        if not m or not m.node_tree: continue
        for n in m.node_tree.nodes:
            if n.type=='BSDF_HAIR_PRINCIPLED':
                n.parametrization='COLOR'; n.inputs['Color'].default_value=(0.82,0.82,0.8,1)
            if n.type=='BSDF_PRINCIPLED' and ('hair' in m.name.lower() or 'brow' in m.name.lower() or 'short' in m.name.lower() or 'short' in o.name.lower()):
                for l in list(n.inputs['Base Color'].links): m.node_tree.links.remove(l)
                n.inputs['Base Color'].default_value=(0.8,0.8,0.78,1)
chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(0.5,-0.5,0)
b2,r2=chars.build({'name':'ow','macro':{'gender':1.0,'age':0.45,'weight':0.6,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':'middleage_caucasian_male','hair':'short02','brows':'eyebrow001','clothes':['male_casualsuit01','shoes01']})
chars.pose(r2,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r2.location=(KX+0.4,1.1,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d33/set.blend'); print('SET OK')
