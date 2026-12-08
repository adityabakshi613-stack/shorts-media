import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars, car
s=we.setup(spp=12,world=(0.25,0.3,0.45),strength=0.5); R=math.radians; random.seed(31); T='/home/claude/d31/t/'
def stand(name,loc,sc=1.0):
    g=bpy.data.objects.new(name,None); we.link(g)
    ST=bpy.data.materials.get('stripe') or we.imgmat('stripe',T+'stripe.png',0.5,box=True,scale=0.6)
    parts=[we.prim('cube',(0,0,1.4),(3,2,1.4),m=ST)]
    parts.append(we.prim('plane',(0,-2.01,1.5),(2.6,0.9,1),(90,0,0),m=bpy.data.materials.get('glow') or we.mat('glow',(0,0,0),1,emit=(1,0.85,0.6),es=3)))
    parts.append(we.prim('cube',(0,-0.6,3.0),(3.6,2.9,0.08),(-10,0,0),m=bpy.data.materials.get('roofw') or we.mat('roofw',(0.9,0.9,0.88),0.4),bevel=0.02))
    Y=bpy.data.materials.get('arch') or we.mat('arch',(1.0,0.72,0.05),0.3,emit=(1,0.7,0.1),es=0.6)
    parts.append(we.prim('cube',(0,-2.3,0.5),(3,0.25,0.5),m=bpy.data.materials.get('ctr') or we.mat('ctr',(0.75,0.75,0.78),0.25,1.0)))
    for p in parts: p.parent=g
    g.location=loc; g.scale=(sc,)*3; return g
# ===== hero stand (origin) =====
we.prim('plane',(0,0,0),(40,40,1),m=we.pbr('lot','asphalt_02',scale=0.6))
stand('hero',(0,3,0))
sg=we.prim('plane',(4.5,-1,5.2),(1.6,0.6,1),(90,0,0),m=we.imgmat('sign',T+'sign.png',0.5,emit=0.6),name='sign')
we.prim('cyl',(4.5,-0.95,2.3),(1,1,1),m=we.mat('pole',(0.6,0.6,0.62),0.3,1.0),seg=12,radius=0.08,depth=4.6)
c=car.build_car('car1',(0.75,0.15,0.12),(-4,-2.5,0),rz=20,style='gt'); car.build_car('car2',(0.15,0.4,0.6),(5,-4,0),rz=-60,style='gt')
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=2; sun.data.color=(1,0.6,0.35); sun.rotation_euler=(R(78),0,R(-40))
we.point((0,0.2,2.4),power=400,color=(1,0.8,0.5),r=0.3,name='standglow')
# ===== kitchen (x=100) =====
KX=100
we.prim('plane',(KX,0,0),(4,4,1),m=we.pbr('ktile','brown_floor_tiles',scale=2))
we.prim('cube',(KX,1.6,1.6),(4,0.1,1.6),m=we.imgmat('kw',T+'stripe.png',0.4,box=True,scale=0.3))
STL=we.mat('steel',(0.7,0.7,0.72),0.25,1.0)
we.prim('cube',(KX,0.6,0.45),(1.8,0.45,0.45),m=STL,bevel=0.01); we.prim('cube',(KX-0.6,0.6,0.92),(0.6,0.4,0.02),m=we.mat('grill',(0.08,0.08,0.08),0.4,0.8))
we.area((KX-1.5,-1.5,2.5),(KX,0.6,0.9),power=220,size=2,color=(1,0.92,0.8),name='kkey'); we.area((KX+2,-1,2),(KX,0.6,1),power=80,size=2,color=(0.7,0.8,1),name='kfill')
# burger template
BUN=we.mat('bun',(0.8,0.5,0.2),0.5,bump=(300,0.3),sss=0.1); PAT=we.mat('patty',(0.22,0.11,0.06),0.7,bump=(500,0.9))
bg=bpy.data.objects.new('burger_t',None); we.link(bg); bg.location=(0,0,-20)
for (k,z,sx,sz,m) in (('b',0.01,0.05,0.012,BUN),('p',0.028,0.052,0.008,PAT),('c',0.037,0.05,0.002,we.mat('cheese',(1,0.7,0.1),0.4,sss=0.2)),('l',0.041,0.054,0.003,we.mat('lettuce',(0.3,0.6,0.15),0.5))):
    o=we.prim('cyl',(0,0,z-20),(sx,sx,sz),m=m,seg=24,radius=1,depth=2,bevel=0.3 if k in 'bp' else 0); o.parent=bg; o.location=(0,0,z)
tb=we.prim('sph',(0,0,-20),(0.05,0.05,0.032),m=BUN,seg=24); tb.parent=bg; tb.location=(0,0,0.045)
for i in range(14):
    a=random.uniform(0,6.28); r=random.uniform(0,0.035); se=we.prim('sph',(0,0,-20),(0.003,0.0018,0.0012),m=we.mat('sesame',(0.95,0.9,0.75),0.5),seg=6); se.parent=bg; se.location=(r*math.cos(a),r*math.sin(a),0.045+math.sqrt(max(0,1-(r/0.05)**2))*0.032)
# ===== mixers (x=200) =====
MX=200
we.prim('plane',(MX,0,0),(3,3,1),m=we.mat('ctrtop',(0.8,0.78,0.72),0.3,coat=0.5))
we.prim('plane',(MX,1.0,1.0),(3,1.0,1),(90,0,0),m=we.imgmat('mw',T+'stripe.png',0.5,box=True,scale=0.4))
GRN=we.mat('mixg',(0.55,0.75,0.65),0.3,0.2,coat=0.6)
for k in range(8):
    x=MX-1.05+k*0.3; we.prim('cube',(x,0.3,0.04),(0.08,0.1,0.04),m=GRN,bevel=0.01); we.prim('cyl',(x,0.36,0.25),(1,1,1),m=GRN,seg=16,radius=0.03,depth=0.42)
    we.prim('cube',(x,0.3,0.48),(0.06,0.12,0.05),m=GRN,bevel=0.02)
    for j in (-0.06,0,0.06): pass
    we.prim('cyl',(x,0.22,0.3),(1,1,1),m=STL,seg=8,radius=0.004,depth=0.3); we.prim('cyl',(x,0.22,0.17),(1,1,1),m=STL,seg=24,radius=0.04,depth=0.16)
we.area((MX-1,-1.5,1.6),(MX,0.3,0.25),power=150,size=1.5,color=(1,0.9,0.75),name='mkey')
# ===== desert road (x=300) =====
DX=300
we.prim('plane',(DX,0,0),(80,80,1),m=we.pbr('sand','clay_plaster',scale=0.3,tint=(0.9,0.68,0.45)))
we.prim('plane',(DX,0,0.01),(80,2.5,1),m=we.pbr('road','asphalt_02',scale=0.5))
for k in range(20): we.prim('plane',(DX-60+k*6,0,0.02),(1.2,0.06,1),m=we.mat('line',(1,0.85,0.2),0.5))
car.build_car('kroc',(0.85,0.85,0.8),(DX,-1,0),rz=0,style='gt')
# ===== office (x=400) =====
OX=400
we.prim('plane',(OX,0,0),(3,3,1),m=we.pbr('ofl','brown_planks_05',scale=1.2,tint=(0.4,0.25,0.15)))
we.prim('plane',(OX,1.2,1.2),(3,1.2,1),(90,0,0),m=we.mat('obg',(0.05,0.05,0.06),0.7))
we.prim('plane',(OX,0,0.001),(0.25,0.11,1),(0,0,-6),m=we.imgmat('chq',T+'cheque.png',0.6),name='cheque')
we.spot((OX-0.6,-0.8,1.2),(OX,0,0),power=200,angle=40,color=(1,0.85,0.65)); we.area((OX+1,-1,1),(OX,0,0.2),power=50,size=1,color=(0.6,0.7,1),name='ofill')
# ===== brothers =====
for i,(sk,hr) in enumerate((('young_caucasian_male','short02'),('middleage_caucasian_male','short01'))):
    b,r=chars.build({'name':f'br{i}','macro':{'gender':1.0,'age':0.45+0.05*i,'weight':0.5+0.08*i,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':sk,'hair':hr,'brows':'eyebrow001','clothes':['male_casualsuit01','shoes01']})
    chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(-0.6+1.2*i,3.4,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d31/set.blend'); print('SET OK')
