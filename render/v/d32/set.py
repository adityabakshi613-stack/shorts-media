import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.3,0.35,0.5),strength=0.5); R=math.radians; random.seed(32); T='/home/claude/d32/t/'
TIM=we.mat('timber',(0.9,0.9,0.86),0.5)
ROOF=we.pbr('rooft','clay_roof_tiles',scale=2.5,tint=(0.6,0.35,0.3))
WIN=we.mat('winw',(0,0,0),1,emit=(1,0.72,0.38),es=1.0)
PLs=[we.pbr(f'brk{i}','brick_4',scale=0.6,tint=c) for i,c in enumerate([(0.8,0.45,0.35),(0.9,0.85,0.75),(0.6,0.3,0.2)])]
def house(x,y,w,d,h,rz=0,name='h'):
    g=bpy.data.objects.new(name,None); we.link(g)
    b=we.prim('cube',(0,0,h/2),(d/2,w/2,h/2),m=random.choice(PLs)); b.parent=g
    rf=we.prim('cube',(0,0,h),(d*0.38,w/2+0.15,d*0.38),(0,45,0),m=ROOF); rf.parent=g
    for i in range(2):
        for z in (h*0.3,h*0.7):
            wn=we.prim('plane',(-d/2-0.01,-w/4+i*w/2,z),(0.28,0.35,1),(90,0,-90),m=WIN); wn.parent=g
    g.location=(x,y,0); g.rotation_euler=(0,0,R(rz)); return g
GR=we.pbr('grass','grass_ground',scale=0.3)
# ===== town (origin) =====
we.prim('plane',(0,0,0),(120,120,1),m=GR)
we.prim('plane',(0,0,0.01),(3,120,1),m=we.pbr('rd','asphalt_02',scale=0.5))
for side in (-1,1):
    for k in range(18): we.prim('cyl',(side*1.2,-60+k*7,0.02),(1,1,1),m=we.mat('rail',(0.4,0.4,0.42),0.3,1.0),seg=6,radius=0.04,depth=0.04) if False else None
for r in (0.45,-0.45): we.prim('cube',(r,0,0.03),(0.03,120,0.02),m=we.mat('rail',(0.4,0.4,0.42),0.3,1.0))
homes=[]
for side in (-1,1):
    for k in range(14):
        homes.append(house(side*7.5,-40+k*6,4.2,5,4.5,0 if side<0 else 180,f'hm{side}{k}'))
    for k in range(10):
        homes.append(house(side*15,-40+k*8,4.5,5,4.8,0 if side<0 else 180,f'hn{side}{k}'))
# factory
F=bpy.data.objects.new('factory',None); we.link(F)
for (x,y,sx,sy,h) in ((0,0,12,6,7),(-9,2,5,5,9)):
    b=we.prim('cube',(x,y,h/2),(sx/2*2,sy/2*2,h/2),m=PLs[2]); b.parent=F
    for i in range(int(sx)):
        for z in (2,5):
            w=we.prim('plane',(x-sx+1+i*2,y-sy-0.01,z),(0.5,0.7,1),(90,0,0),m=WIN); w.parent=F
for x in (3,7):
    c=we.prim('cyl',(x,2,12),(1,1,1),m=PLs[2],seg=24,radius=0.8,depth=12); c.parent=F
F.location=(0,60,0)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN')); we.link(sun); sun.data.energy=3; sun.data.color=(1,0.75,0.5); sun.rotation_euler=(R(70),0,R(-40))
# streetcar
sc=bpy.data.objects.new('streetcar',None); we.link(sc)
body=we.prim('cube',(0,0,1.5),(1.1,4,1.1),m=we.mat('tram',(0.55,0.12,0.1),0.4,coat=0.5),bevel=0.15); body.parent=sc
for k in range(6):
    for sx,rz in ((-1.11,-90),(1.11,90)): w=we.prim('plane',(sx,-3+k*1.2,1.8),(0.4,0.35,1),(90,0,rz),m=WIN); w.parent=sc
rf=we.prim('cube',(0,0,2.7),(1.0,3.8,0.12),m=we.mat('tramr',(0.85,0.82,0.7),0.5),bevel=0.05); rf.parent=sc
sc.location=(0,-30,0)
# corn instances (x=200)
CX=200
we.prim('plane',(CX,0,0),(60,60,1),m=we.pbr('soil','forest_ground_04',scale=0.4,tint=(0.6,0.5,0.35)))
cc=bpy.data.collections.new('CORN'); bpy.context.scene.collection.children.link(cc)
st=we.prim('cyl',(0,0,0.9),(1,1,1),m=we.mat('stalk',(0.35,0.5,0.15),0.6),seg=8,radius=0.025,depth=1.8)
ob=[st]
for k in range(6):
    lf=we.prim('sph',(0.18*math.cos(R(k*60)),0.18*math.sin(R(k*60)),0.5+k*0.2),(0.03,0.25,0.012),(30,0,k*60+90),m=we.mat('leafc',(0.3,0.55,0.15),0.5,sss=0.2),seg=10); ob.append(lf)
for o in ob:
    for u in list(o.users_collection): u.objects.unlink(o)
    cc.objects.link(o)
bpy.context.view_layer.layer_collection.children['CORN'].exclude=True
for i in range(30):
    for j in range(30):
        if abs(i-15)<6 and j>8: continue
        e=bpy.data.objects.new('corn',None); e.instance_type='COLLECTION'; e.instance_collection=cc; we.link(e); e.location=(CX-15+i*1.0+random.uniform(-.1,.1),-10+j*1.0,0); e.rotation_euler=(0,0,R(random.uniform(0,360))); e.scale=(1,1,random.uniform(0.9,1.2))
F2=F.copy(); bpy.context.collection.objects.link(F2); F2.name='factory2'
for ch in F.children: c=ch.copy(); bpy.context.collection.objects.link(c); c.parent=F2
F2.location=(CX,14,0)
# ===== shop (x=300) =====
SX=300
we.prim('plane',(SX,0,0),(4,4,1),m=we.pbr('sfl','wood_floor_deck',scale=1.5,tint=(0.5,0.35,0.25)))
we.prim('cube',(SX,2.0,1.6),(4,0.1,1.6),m=we.pbr('swl','clay_plaster',scale=1,tint=(0.5,0.42,0.35)))
WD=we.pbr('sct','brown_planks_05',scale=1.2,tint=(0.5,0.3,0.18))
we.prim('cube',(SX,0.4,0.5),(1.4,0.35,0.5),m=WD,bevel=0.01)
JAR=we.mat('jar',(1,1,1),0.03,trans=1,ior=1.5)
cols=[(0.8,0.1,0.15),(0.95,0.7,0.1),(0.2,0.5,0.9),(0.95,0.95,0.9)]
for k in range(5):
    x=SX-0.8+k*0.4; we.prim('cyl',(x,0.4,1.15),(1,1,1),m=JAR,seg=24,radius=0.1,depth=0.3)
    for j in range(15): we.prim('sph',(x+random.uniform(-0.06,0.06),0.4+random.uniform(-0.06,0.06),1.03+random.uniform(0,0.15)),(1,1,1),m=we.mat(f'cd{k}',cols[k%4],0.2,coat=0.6),seg=8,radius=0.018)
dp=bpy.data.objects.new('signpiv',None); we.link(dp); dp.location=(SX+0.9,-0.6,1.6)
sg=we.prim('plane',(0,0,-0.15),(0.3,0.15,1),(90,0,0),m=we.imgmat('closed',T+'closed.png',0.6),name='closedsign'); sg.parent=dp
we.area((SX-1.5,-2,2.2),(SX,0.4,1),power=300,size=1.5,color=(1,0.85,0.65),name='skey'); we.area((SX+2,-1.5,2),(SX,0.4,1),power=80,size=2,color=(0.6,0.7,1),name='sfill')
# caramel tray + cheque (x=400)
OX=400
we.prim('plane',(OX,0,0),(3,3,1),m=we.pbr('tb','brown_planks_05',scale=1.2,tint=(0.4,0.25,0.15)))
we.prim('plane',(OX,1.2,1.2),(3,1.2,1),(90,0,0),m=we.mat('obg',(0.06,0.05,0.04),0.7))
we.prim('cube',(OX-0.15,0,0.006),(0.25,0.18,0.006),m=we.mat('tray',(0.7,0.7,0.72),0.3,1.0),bevel=0.004)
CAR=we.mat('caramel',(0.42,0.18,0.04),0.2,coat=0.8,sss=0.2)
for i in range(8):
    for j in range(6): we.prim('cube',(OX-0.36+i*0.06,-0.15+j*0.06,0.024),(0.022,0.022,0.012),m=CAR,bevel=0.004,name=f'car{i}{j}')
we.prim('plane',(OX+0.3,0.05,0.001),(0.22,0.1,1),(0,0,-8),m=we.imgmat('chq',T+'cheque.png',0.6),name='cheque')
we.spot((OX-0.6,-0.8,1.2),(OX,0,0),power=220,angle=40,color=(1,0.85,0.65)); we.area((OX+1,-1,1),(OX,0,0.2),power=50,size=1,color=(0.6,0.7,1),name='ofill')
CHO=we.mat('choc',(0.16,0.07,0.03),0.25,coat=0.6,bump=(60,0.15))
for i in range(4):
    for j in range(8): we.prim('cube',(OX+0.4+i*0.032,-0.25+j*0.032,0.008),(0.0145,0.0145,0.006),m=CHO,bevel=0.003,name=f'cb{i}{j}')
b,r=chars.build({'name':'mh','macro':{'gender':1.0,'age':0.5,'weight':0.55,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes01']})
chars.beard(b,((0.55,0.3),0.008,20000)); chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(SX,0.95,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d32/set.blend'); print('SET OK')
