import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
from sh import lathe
s=we.setup(spp=12,world=(0.02,0.02,0.03),strength=0.3); R=math.radians; random.seed(27)
STL=we.mat('steel',(0.55,0.56,0.58),0.28,1.0,bump=(60,0.15)); DK=we.mat('dsteel',(0.2,0.21,0.22),0.35,1.0)
BR=we.mat('brass',(0.85,0.62,0.3),0.25,1.0)
# ===== vault (origin): wall at y=2 with round door; inside room y>2 with deposit boxes =====
CON=we.pbr('vcon','brushed_concrete_03',scale=1.0,tint=(0.6,0.6,0.62))
we.prim('plane',(0,0,0),(6,8,1),m=CON)
wall=we.prim('cube',(0,2,2),(6,0.3,2),m=CON,name='vwall')
c=we.prim('cyl',(0,2,1.4),(1,1,1),(90,0,0),seg=64,radius=1.15,depth=1.0)
bo=wall.modifiers.new('b','BOOLEAN'); bo.object=c; bo.operation='DIFFERENCE'; bpy.context.view_layer.objects.active=wall; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(c)
piv=bpy.data.objects.new('vdoorpiv',None); we.link(piv); piv.location=(1.15,1.7,1.4)
dr=we.prim('cyl',(-1.15,0,0),(1,1,1),(90,0,0),m=STL,seg=64,radius=1.12,depth=0.5,bevel=0.03,name='vdoor'); dr.parent=piv
for k in range(4):
    ring=we.prim('cyl',(-1.15,-0.26-0.01*k,0),(1,1,1),(90,0,0),m=DK if k%2 else STL,seg=64,radius=1.0-k*0.18,depth=0.03,bevel=0.005); ring.parent=piv
for a in range(12):
    t=R(a*30); b=we.prim('cyl',(-1.15+0.85*math.cos(t),-0.27,0.85*math.sin(t)),(1,1,1),(90,0,0),m=BR,seg=16,radius=0.05,depth=0.04); b.parent=piv
dial=we.prim('cyl',(-1.15,-0.32,0),(1,1,1),(90,0,0),m=BR,seg=48,radius=0.16,depth=0.06,bevel=0.01,name='dial'); dial.parent=piv
for k in range(20):
    t=R(k*18); tk=we.prim('cube',(-1.15+0.14*math.cos(t),-0.355,0.14*math.sin(t)),(0.004,0.004,0.012),(0,-k*18+90,0),m=DK); tk.parent=dial if False else piv
for a in range(3):
    t=R(90+a*120); sp=we.prim('cyl',(-1.15+0.3*math.cos(t)/2,-0.4,0.3*math.sin(t)/2),(1,1,1),(0,90-a*120,0),m=STL,seg=12,radius=0.025,depth=0.6); sp.parent=piv
# deposit boxes room
for z in range(9):
    for x in range(14):
        bx=we.prim('cube',(-2.6+x*0.4,5.9,0.3+z*0.36),(0.18,0.1,0.16),m=STL,bevel=0.008,name=f'dep_{x}_{z}')
        h=we.prim('cube',(0,-0.11,0),(0.05,0.01,0.012),m=BR); h.parent=bx
        k=we.prim('cyl',(0.11,-0.105,0.07),(1,1,1),(90,0,0),m=BR,seg=10,radius=0.012,depth=0.01); k.parent=bx
we.prim('cube',(0,6.1,2),(3,0.1,2),m=CON); 
for x in (-3,3): we.prim('cube',(x,4,2),(0.1,2,2),m=CON)
we.prim('cube',(0,4,4.0),(3,2,0.05),m=CON)
for x in (-1.5,0,1.5): we.area((x,4,3.9),(x,4,0),power=150,size=0.8,color=(0.85,0.92,1),name=f'vl{x}')
we.area((2,-3,3),(0,2,1.4),power=800,size=3,color=(0.85,0.9,1),name='vkey'); we.spot((-2.5,-1.5,3.5),(0,1.8,1.4),power=1500,angle=40,color=(1,0.85,0.7))
# ===== forest (x=100) =====
FX=100
we.prim('plane',(FX,0,0),(30,30,1),m=we.pbr('ffloor','forest_leaves_02',scale=0.6))
BK=we.pbr('bark','bark_brown_02',scale=1.5)
for k in range(40):
    x,y=random.uniform(-15,15),random.uniform(-4,25)
    if abs(x)<1.5 and y<4: continue
    r=random.uniform(0.15,0.35); we.prim('cyl',(FX+x,y,6),(1,1,1),(random.uniform(-3,3),random.uniform(-3,3),0),m=BK,seg=12,radius=r,depth=12)
bag=we.prim('sph',(FX+0.6,0.8,0.28),(0.45,0.35,0.3),m=we.mat('bag',(0.02,0.02,0.025),0.25,coat=0.6,bump=(8,0.8)),seg=24,name='bag')
# sandwich
BREAD=we.mat('bread',(0.78,0.55,0.3),0.85,bump=(500,0.9),sss=0.1); CRUST=we.mat('crust',(0.5,0.3,0.12),0.7)
sw=bpy.data.objects.new('sandwich',None); we.link(sw)
for z in (0.008,0.034):
    b=we.prim('cube',(0,0,z),(0.06,0.055,0.008),m=BREAD,bevel=0.006); b.parent=sw
for k in range(5):
    sl=we.prim('cyl',(random.choice((-1,1))*random.uniform(0.03,0.045),random.uniform(-0.04,0.04),0.019+k*0.0012),(1,1,1),m=we.mat('salami',(0.6,0.09,0.08),0.4,bump=(400,0.5)),seg=24,radius=0.03,depth=0.0025); sl.parent=sw
bite=we.prim('sph',(0.07,0.03,0.02),(1,1,1),seg=24,radius=0.04)
for o in [c for c in sw.children]:
    bo=o.modifiers.new('bite','BOOLEAN'); bo.object=bite; bo.operation='DIFFERENCE'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='bite')
bpy.data.objects.remove(bite)
sw.location=(FX-0.2,0.2,0.0); sw.rotation_euler=(0,0,R(25))
tag=we.prim('cube',(FX-0.05,0.05,0.04),(0.02,0.004,0.035),(0,0,10),m=we.mat('tag',(0.95,0.8,0.1),0.5),name='evtag')
# ===== prison (x=200) =====
PX=200
we.prim('plane',(PX,0,0),(3,3,1),m=CON); we.prim('cube',(PX,1.6,1.5),(3,0.1,1.5),m=we.pbr('cell','brushed_concrete_04',scale=1,tint=(0.7,0.68,0.62)))
for k in range(16): we.prim('cyl',(PX-1.5+k*0.2,-0.4,1.3),(1,1,1),m=DK,seg=12,radius=0.022,depth=2.6)
for z in (0.1,2.5): we.prim('cube',(PX,-0.4,z),(1.6,0.04,0.04),m=DK)
we.spot((PX+0.5,-3,3),(PX,1,1),power=900,angle=35,color=(0.8,0.88,1),name='pspot')
b,r=chars.build({'name':'nb','macro':{'gender':1.0,'age':0.6,'weight':0.55,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['male_casualsuit01','shoes01']})
chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(PX,0.6,0)
# diamond template
D=we.mat('diamond',(1,1,1),0.0,trans=1,ior=2.42,emit=(0.85,0.92,1),es=1.2)
top=we.prim('cone',(0,0,-10),(1,1,1),m=D,seg=8,radius1=0.012,radius2=0.008,depth=0.004,name='dia_t')
bot=we.prim('cone',(0,0,-0.0045),(1,1,1),(180,0,0),m=D,seg=8,radius1=0.012,radius2=0,depth=0.005); bot.parent=top
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d27/set.blend'); print('SET OK')
