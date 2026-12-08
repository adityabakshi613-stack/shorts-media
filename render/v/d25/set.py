import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.9,0.6,0.4),strength=0.8); R=math.radians; random.seed(25); T='/home/claude/d25/t/'
ST=we.imgmat('stone',T+'stone.png',0.75,box=True,scale=0.5)
def bridge(name,loc):
    deck=we.prim('cube',(0,0,3.8),(40,5,3.8),m=ST,name=name)
    for i,x in enumerate((-30,-15,0,15,30)):
        r=7.6 if x==0 else 6.8
        c=we.prim('cyl',(x,0,6.0-r),(1,1,1),(90,0,0),seg=48,radius=r,depth=12)
        bo=deck.modifiers.new('b%d'%i,'BOOLEAN'); bo.object=c; bo.operation='DIFFERENCE'
        bpy.context.view_layer.objects.active=deck; bpy.ops.object.modifier_apply(modifier=bo.name); bpy.data.objects.remove(c)
    for y in (-4.8,4.8):
        p=we.prim('cube',(0,y,8.1),(40,0.25,0.5),m=ST); p.parent=deck
        for k in range(17): l=we.prim('cyl',(-38+k*4.75,y,9.6),(1,1,1),m=we.mat('lamp',(0.05,0.06,0.05),0.4,0.6),seg=8,radius=0.08,depth=2.4); l.parent=deck
    rd=we.prim('cube',(0,0,7.65),(40,4.5,0.04),m=we.mat('road',(0.1,0.1,0.11),0.7,bump=(30,0.3))); rd.parent=deck
    deck.location=loc; return deck
WAT=we.mat('water',(0.02,0.12,0.18),0.04,coat=1,bump=(3,0.25))
# ===== Arizona (origin) =====
bridge('azb',(0,0,0))
we.prim('plane',(0,0,0.5),(300,60,1),m=WAT,name='lake')
SAND=we.pbr('sand','clay_plaster',scale=0.3,tint=(0.9,0.62,0.38))
for y in (-80,80): we.prim('cube',(0,y,0.2),(300,22,1.5),m=SAND)
for k in range(14):
    x=random.uniform(-260,260); y=random.choice((-1,1))*random.uniform(130,220)
    we.prim('sph',(x,y,-10),(random.uniform(30,60),random.uniform(20,40),random.uniform(20,40)),m=SAND,seg=24)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=4; sun.data.color=(1,0.7,0.45); sun.rotation_euler=(R(78),0,R(-60))
# ===== London (x=1000) =====
LX=1000
bridge('lnb',(LX,0,0))
we.prim('plane',(LX,0,0.5),(300,60,1),m=we.mat('thames',(0.05,0.07,0.07),0.08,coat=0.6,bump=(3,0.2)))
BW=we.mat('bldg',(0.25,0.24,0.24),0.8)
for side in (-1,1):
    for k in range(30): we.prim('cube',(LX-150+k*10+random.uniform(-2,2),side*random.uniform(80,120),0),(4,4,random.uniform(10,30)),m=BW)
gl=bpy.data.objects.new('glight',bpy.data.lights.new('gl','SUN')); we.link(gl); gl.data.energy=1.2; gl.data.color=(0.75,0.8,0.9); gl.rotation_euler=(R(60),0,R(30)); gl.location=(LX,0,0)
sg=we.prim('plane',(LX-2,-5.06,8.9),(1.0,0.5,1),(90,0,0),m=we.imgmat('sale',T+'sale.png',0.6),name='sale')
# ===== office (x=2000) =====
OX=2000
we.prim('plane',(OX,0,0),(4,4,1),m=we.pbr('ofl','wood_floor_deck',scale=1.5,tint=(0.6,0.45,0.35)))
we.prim('cube',(OX,2.0,1.6),(4,0.1,1.6),m=we.pbr('owall','grey_plaster_02',scale=1.5,tint=(0.8,0.75,0.65)))
we.prim('plane',(OX-1.2,1.89,1.7),(0.8,0.6,1),(90,0,0),m=we.mat('owin',(0,0,0),1,emit=(1,0.9,0.75),es=3))
DK=we.pbr('desk','brown_planks_05',scale=1,tint=(0.45,0.25,0.15))
we.prim('cube',(OX,0.6,0.76),(0.9,0.45,0.03),m=DK,bevel=0.01)
for x in (-0.85,0.85): we.prim('cube',(OX+x,0.6,0.38),(0.04,0.42,0.38),m=DK)
we.prim('plane',(OX-0.1,0.45,0.795),(0.22,0.1,1),(0,0,-6),m=we.imgmat('chq',T+'cheque.png',0.6),name='cheque')
we.ph('fountain_pen' if False else 'wooden_crate_01',loc=(OX+1.6,1.3,0),scale=0.6)
we.area((OX-1.5,-1.5,2.4),(OX,0.6,0.8),power=500,size=1.5,color=(1,0.88,0.72),name='okey'); we.area((OX+2,-1,2),(OX,0.6,1),power=150,size=2,color=(0.7,0.8,1),name='ofill')
# ===== stone yard (x=3000) =====
YX=3000
we.prim('plane',(YX,0,0),(20,20,1),m=we.pbr('dock','brushed_concrete',scale=0.5,tint=(0.7,0.68,0.62)))
for k in range(30):
    i=k%6; b=we.prim('cube',(YX-2+(k%6)*0.75,-1+(k//6)*0.55,0.2+0.0),(0.35,0.25,0.2),(0,0,random.uniform(-4,4)),m=bpy.data.materials.get(f'num{i}') or we.imgmat(f'num{i}',T+f'num{i}.png',0.8,box=True,gen=True),name=f'blk{k}')
we.area((YX-4,-5,6),(YX,0,0),power=1500,size=5,color=(1,0.85,0.65),name='ykey')
# ===== character =====
b,r=chars.build({'name':'mcc','macro':{'gender':1.0,'age':0.6,'weight':0.6,'muscle':0.5,'height':0.6,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes01']})
chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(OX,1.25,0); r.rotation_euler=(0,0,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d25/set.blend'); print('SET OK')
