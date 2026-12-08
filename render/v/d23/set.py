import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars, shoe
s=we.setup(spp=12,world=(0.12,0.14,0.22),strength=0.7); R=math.radians; random.seed(23)
def win(x,y,z,rz,g,es=1.5):
    o=we.prim('plane',(x,y,z),(0.32,0.42,1),(90,0,rz),m=bpy.data.materials.get('winw') or we.mat('winw',(0,0,0),1,emit=(1,0.72,0.38),es=es)); o.parent=g
    for dx,dz,sx,sz in ((0,0.44,0.36,0.03),(0,-0.44,0.36,0.03),(0.34,0,0.03,0.46),(-0.34,0,0.03,0.46),(0,0,0.02,0.42),(0,0.05,0.33,0.015)):
        f=we.prim('cube',(0,0,0),(sx,0.03,sz),m=TIM); f.parent=g; ang=R(rz); f.location=(x+dx*math.cos(ang),y+dx*math.sin(ang),z+dz); f.rotation_euler=(0,0,ang)
TIM=we.mat('timber',(0.07,0.045,0.03),0.6,bump=(60,0.4))
PL=we.pbr('plast','clay_plaster',scale=1.5,tint=(1.0,0.93,0.8)); ROOF=we.pbr('rooft','clay_roof_tiles',scale=2.5)
def house(x,y,w,d,h,face,name='h'):
    # face: +1 -> facade toward +X, -1 -> toward -X
    g=bpy.data.objects.new(name,None); we.link(g); g.location=(x,y,0)
    b=we.prim('cube',(0,0,h/2),(d/2,w/2,h/2),m=PL); b.parent=g
    rf=we.prim('cube',(0,0,h),(d*0.39,w/2+0.2,d*0.39),(0,45,0),m=ROOF); rf.parent=g
    fx=face*(d/2+0.02)
    for z in (0.08,h*0.5,h-0.08): t=we.prim('cube',(fx,0,z),(0.04,w/2,0.06),m=TIM); t.parent=g
    for yy in [-w/2+0.05+i*(w-0.1)/4 for i in range(5)]: t=we.prim('cube',(fx,yy,h/2),(0.04,0.06,h/2),m=TIM); t.parent=g
    for i in range(3):
        for z in (h*0.3,h*0.72): win(fx+face*0.03,-w/2+w*(i+0.5)/3,z,90 if face>0 else -90,g)
    return g
# ===== TOWN street along Y (origin) =====
we.prim('plane',(0,10,0),(14,40,1),m=we.pbr('cob','cobblestone_01',scale=3))
for side in (-1,1):
    yy=-6
    while yy<40:
        w=random.uniform(3.2,4.6); house(side*6.5,yy+w/2,w,5,random.uniform(5,7.5),-side,f'h{side}'); yy+=w+0.05
    for k in range(5): we.ph('street_lamp_01',loc=(side*4.0,k*7-2,0),rot=(0,0,90 if side>0 else -90))
for k in range(5):
    for side in (-1,1): we.point((side*3.6,k*7-2,3.6),power=60,color=(1,0.7,0.35),r=0.15)
ln=we.prim('cube',(0,10,0.005),(0.012,30,0.004),m=we.mat('splitln',(0,0,0),1,emit=(1,0.95,0.85),es=3),name='splitline')
we.area((-8,-10,10),(0,6,0),power=1200,size=10,color=(0.55,0.65,1),name='moon')
# ===== LAUNDRY room (x=100) =====
LX=100
we.prim('plane',(LX,0,0),(4,4,1),m=we.pbr('ltile','brown_floor_tiles',scale=2))
WALL=we.pbr('lwall','grey_plaster_02',scale=1.5,tint=(0.95,0.92,0.85))
we.prim('cube',(LX,2.2,1.6),(4,0.1,1.6),m=WALL); we.prim('cube',(LX-2.2,0,1.6),(0.1,4,1.6),m=WALL)
wn=we.prim('plane',(LX-2.14,0.5,1.7),(0.7,0.55,1),(90,0,90),m=we.mat('lwin',(0,0,0),1,emit=(0.9,0.95,1),es=3))
we.area((LX-3.5,0.5,2.2),(LX,0.6,0.8),power=900,size=1.4,color=(1,0.93,0.82),name='sun')
we.area((LX+2,-2.5,2.4),(LX,0.6,0.8),power=150,size=2,color=(0.7,0.8,1),name='lfill')
WD=we.pbr('bench','brown_planks_05',scale=1.2)
we.prim('cube',(LX,1.2,0.82),(1.2,0.4,0.04),m=WD,bevel=0.005)
for dx in (-1.1,1.1):
    for dy in (1.0,1.45): we.prim('cube',(LX+dx,dy,0.4),(0.04,0.04,0.4),m=WD)
we.ph('bench_vice_01',loc=(LX+0.8,1.25,0.86)); we.ph('wooden_bucket_01',loc=(LX-1.6,1.6,0)); we.ph('wooden_bucket_02',loc=(LX-1.7,0.9,0))
we.ph('wicker_basket_01',loc=(LX+1.7,1.7,0)); we.ph('hanging_industrial_lamp',loc=(LX-1.0,1.6,2.9),scale=0.6)
LEA=we.pbr('hide','brown_leather',scale=1); we.prim('plane',(LX-0.6,1.25,0.865),(0.3,0.22,1),(0,0,12),m=LEA)
shoe.build_shoe('benchshoe',(0.32,0.17,0.07),(LX-0.05,1.15,0.87),rz=-25)
we.point((LX,1.1,2.1),power=40,color=(1,0.75,0.45),r=0.1)
# ===== STADIUM (x=200) =====
SX=200
we.prim('plane',(SX,0,0),(30,5,1),m=we.pbr('trk','rubberized_track',scale=3))
we.prim('plane',(SX,15,0),(30,10,1),m=we.pbr('grs','grass_ground',scale=6))
LW=we.mat('lane',(0.95,0.95,0.95),0.5)
for k in range(9): we.prim('cube',(SX,-4.5+k*1.22,0.003),(30,0.025,0.002),m=LW)
we.prim('cube',(SX+2,0,0.003),(0.04,5,0.002),m=LW,name='finish')
CON=we.pbr('stand','brushed_concrete',scale=4)
crowd=[we.mat(f'cr{i}',c,0.8) for i,c in enumerate([(0.6,0.1,0.08),(0.1,0.15,0.4),(0.8,0.75,0.65),(0.15,0.15,0.15),(0.5,0.4,0.25)])]
for r in range(8):
    we.prim('cube',(SX,-7-r*0.9,0.25+r*0.5),(30,0.45,0.25+r*0.5),m=CON)
    for k in range(70):
        we.prim('cube',(SX-28+k*0.8+random.uniform(-0.2,0.2),-7-r*0.9,0.5+r*1.0+0.25),(0.13,0.1,0.22),m=random.choice(crowd))
for x in (-20,0,20):
    we.prim('cube',(SX+x,-16,8),(0.25,0.25,8),m=we.mat('steel',(0.3,0.3,0.32),0.4,0.8))
    we.prim('cube',(SX+x,-15.8,16),(2,0.1,1),(20,0,0),m=we.mat('flood',(0,0,0),1,emit=(1,0.97,0.9),es=8))
    we.spot((SX+x,-15,16),(SX+x*0.5,0,0),power=60000,angle=50,color=(1,0.96,0.88))
we.ph('wooden_crate_02',loc=(SX+6,3.2,0),scale=0.8)
# ===== FACTORY (x=300) =====
FX=300
we.prim('plane',(FX,0,0),(30,30,1),m=we.pbr('asph','asphalt_02',scale=5))
BR=we.pbr('brick','brick_4',scale=0.5)
for side,nm in ((-1,'facL'),(1,'facR')):
    g=bpy.data.objects.new(nm,None); we.link(g)
    b=we.prim('cube',(side*3,6,3),(3,4,3),m=BR); b.parent=g
    r=we.prim('cube',(side*3,6,6.05),(3.1,4.1,0.06),m=we.mat('fcap',(0.2,0.2,0.2),0.6)); r.parent=g
    for i in range(3):
        for z in (1.5,4.0):
            w=we.prim('plane',(side*3-2+i*2,1.97,z),(0.6,0.7,1),(90,0,0),m=we.mat('fwin',(0,0,0),1,emit=(1,0.7,0.35),es=0.7)); w.parent=g
    if side>0:
        c=we.prim('cyl',(FX and 4.5,8,8),(1,1,1),m=BR,seg=24,radius=0.5,depth=4); c.parent=g
    g.location=(FX,0,0)
we.area((FX-10,-12,14),(FX,6,2),power=8000,size=10,color=(1,0.8,0.6),name='fkey')
we.area((FX+10,-10,10),(FX,6,2),power=3000,size=10,color=(0.5,0.6,1),name='ffill')
# ===== RIVER town (x=400) =====
RX=400
we.prim('plane',(RX,10,-0.4),(3,40,1),m=we.mat('water',(0.02,0.05,0.08),0.04,coat=1,bump=(6,0.3)))
for side in (-1,1):
    we.prim('plane',(RX+side*9,10,0),(6,40,1),m=bpy.data.materials['cob'])
    we.prim('cube',(RX+side*3.1,10,-0.2),(0.12,40,0.25),m=CON)
    yy=-4
    while yy<34:
        w=random.uniform(3.2,4.4); h=house(RX+side*7,yy+w/2,w,5,random.uniform(5,7),-side,f'r{side}'); yy+=w+0.05
        aw=we.prim('cube',(RX+side*4.2,yy-w/2,2.6),(0.5,w/2-0.3,0.04),(0,side*-20,0),m=we.mat(f'awn{side}',(0.08,0.2,0.5) if side<0 else (0.55,0.07,0.06),0.7))
    for k in range(6): we.point((RX+side*3.4,k*6,3.2),power=80,color=(1,0.7,0.35),r=0.15)
we.prim('cube',(RX,12,0.4),(3.4,1.2,0.15),m=CON); 
we.area((RX-10,-15,15),(RX,10,0),power=2500,size=15,color=(0.5,0.6,1),name='rmoon')
# ===== characters =====
ad,ar=chars.build({'name':'adi','macro':{'gender':1.0,'age':0.5,'weight':0.45,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male','hair':'short02','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes02']})
ru,rr=chars.build({'name':'rud','macro':{'gender':1.0,'age':0.55,'weight':0.6,'muscle':0.5,'height':0.6,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow007','clothes':['toigo_male_double-breasted_suit','shoes01']})
for r in (ar,rr): chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
ar.location=(-0.3,2,0); ar.rotation_euler=(0,0,R(-90)); rr.location=(0.3,2,0); rr.rotation_euler=(0,0,R(90))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d23/set.blend'); print('SET OK')
