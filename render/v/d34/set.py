import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.3,0.3,0.35),strength=0.4); R=math.radians; random.seed(34); T='/home/claude/d34/t/'
# ===== 1930s room (origin) =====
we.prim('plane',(0,0,0),(4,4,1),m=we.pbr('fl','wood_floor_deck',scale=1.5,tint=(0.55,0.4,0.3)))
we.prim('plane',(0,2,1.6),(4,1.6,1),(90,0,0),m=we.imgmat('wd',T+'wall_dirty.png',0.8,box=False,scale=14),name='walld')
cl=we.prim('plane',(0,1.995,1.6),(0.001,1.6,1),(90,0,0),m=we.imgmat('wc',T+'wall_clean.png',0.8,scale=14),name='wallc')
we.prim('cube',(1.4,1.6,0.5),(0.45,0.3,0.5),m=we.mat('stove',(0.08,0.08,0.09),0.4,0.7),bevel=0.02,name='stove')
we.prim('plane',(1.4,1.29,0.45),(0.25,0.15,1),(90,0,0),m=we.mat('coal',(0,0,0),1,emit=(1,0.35,0.08),es=6),name='coalglow')
we.prim('cyl',(1.4,1.7,2.1),(1,1,1),m=we.mat('pipe',(0.1,0.1,0.1),0.4,0.7),seg=16,radius=0.1,depth=2.2)
we.point((1.4,1.0,0.5),power=60,color=(1,0.45,0.15),r=0.1,name='coallight')
we.area((-2,-2,2.4),(0,1.8,1.3),power=350,size=1.5,color=(1,0.88,0.7),name='rkey'); we.area((2,-2,2),(0,1.8,1.3),power=80,size=2,color=(0.6,0.7,1),name='rfill')
PUT=we.mat('putty',(0.85,0.82,0.72),0.7,bump=(300,0.4),sss=0.2)
we.prim('sph',(0,1.9,1.3),(0.07,0.06,0.07),m=PUT,seg=24,name='puttyball')
for i in range(4):
    for k in range(5 if i==3 else 0): pass
cans=[]
for k in range(16):
    c=we.prim('cyl',(-1.0+(k%4)*0.14,1.0+(k//4)*0.0,0.08+0.16*(k//4)),(1,1,1),m=bpy.data.materials.get('can3') or we.imgmat('can3',T+'can3.png',0.5,gen=True),seg=24,radius=0.06,depth=0.15,name=f'clean{k}'); cans.append(c)
# ===== nursery (x=100) =====
NX=100
we.prim('plane',(NX,0,0),(4,4,1),m=we.pbr('nfl','wood_floor_deck',scale=1.5,tint=(0.75,0.6,0.45)))
we.prim('plane',(NX,2,1.6),(4,1.6,1),(90,0,0),m=we.pbr('nwl','clay_plaster',scale=1,tint=(0.75,0.85,0.75)))
TB=we.mat('kt',(0.75,0.5,0.2),0.4,coat=0.5)
we.prim('cube',(NX,0.4,0.5),(0.7,0.4,0.025),m=TB,bevel=0.01)
for x in (-0.6,0.6):
    for y in (0.1,0.7): we.prim('cyl',(NX+x,y,0.25),(1,1,1),m=TB,seg=10,radius=0.03,depth=0.5)
we.area((NX-1.5,-2,2.2),(NX,0.4,0.6),power=170,size=2,color=(1,0.92,0.8),name='nkey'); we.area((NX+2,-1.5,2),(NX,0.4,0.6),power=50,size=2,color=(0.7,0.8,1),name='nfill')
we.prim('plane',(NX-1.2,1.99,1.5),(0.6,0.5,1),(90,0,0),m=we.mat('nwin',(0,0,0),1,emit=(1,0.95,0.85),es=1.2))
for i,(x,a) in enumerate(((-0.35,0.12),(0.35,0.12))):
    b,r=chars.build({'name':f'kid{i}','macro':{'gender':1.0 if i==0 else 0.0,'age':0.12,'weight':0.5,'muscle':0.4,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}} if i==0 else {'gender':0.0,'age':0.12,'weight':0.5,'muscle':0.4,'height':0.5,'race':{'caucasian':0,'asian':0,'african':1}},'skin':'young_caucasian_male' if i==0 else 'young_african_female','hair':'short02','brows':'eyebrow001','clothes':['male_casualsuit01','shoes01']})
    chars.pose(r,{'upperarm01.L':(25,0,-30),'upperarm01.R':(25,0,30),'lowerarm01.L':(40,0,0),'lowerarm01.R':(40,0,0)}); r.location=(NX+x,0.95,0); r.rotation_euler=(0,0,0)
bt,rt=chars.build({'name':'tch','macro':{'gender':0.0,'age':0.4,'weight':0.5,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':'young_caucasian_female','hair':'long01','brows':'eyebrow001','clothes':['female_elegantsuit01','shoes01']})
chars.pose(rt,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); rt.location=(NX+1.1,0.6,0); rt.rotation_euler=(0,0,R(60))
COL=[(0.85,0.08,0.08),(0.95,0.75,0.05),(0.1,0.35,0.85),(0.1,0.65,0.25)]
for k,c in enumerate(COL): we.mat(f'dough{k}',c,0.6,bump=(300,0.3),sss=0.15).use_fake_user=True
# shelf stage (x=200)
SX=200
we.prim('plane',(SX,0,0),(3,3,1),m=we.mat('shf',(0.6,0.58,0.55),0.4))
we.prim('plane',(SX,1.2,1.2),(3,1.2,1),(90,0,0),m=we.mat('sbg',(0.55,0.4,0.15),0.6))
we.area((SX-1,-1.5,1.6),(SX,0,0.3),power=90,size=1.5,color=(1,0.95,0.85),name='skey'); we.area((SX+1.5,-1,1.2),(SX,0,0.3),power=35,size=1.5,color=(0.8,0.85,1),name='sfill')
for k in range(4): we.imgmat(f'can{k}',T+f'can{k}.png',0.5,gen=True).use_fake_user=True
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d34/set.blend'); print('SET OK')
