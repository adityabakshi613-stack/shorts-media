import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
from sh import lathe
s=we.setup(spp=12,world=(0.06,0.05,0.04),strength=0.4); R=math.radians; random.seed(26); T='/home/claude/d26/t/'
FL=we.pbr('fl','wood_floor_deck',scale=1.5,tint=(0.6,0.42,0.3)); we.prim('plane',(0,0,0),(5,5,1),m=FL)
WL=we.pbr('wl','clay_plaster',scale=1,tint=(0.45,0.38,0.3)); we.prim('cube',(0,2.6,1.8),(5,0.1,1.8),m=WL)
WD=we.pbr('ctr','brown_planks_05',scale=1.2,tint=(0.55,0.32,0.18))
we.prim('cube',(0,0,0.5),(1.6,0.4,0.5),m=WD,bevel=0.01); we.prim('cube',(0,0,1.02),(1.7,0.45,0.03),m=we.pbr('ctop','brown_planks_05',scale=1,tint=(0.45,0.26,0.14)),bevel=0.01)
JAR=we.mat('jar',(1,1,1),0.03,trans=1,ior=1.5)
for z in (1.2,1.75,2.3):
    we.prim('cube',(0,2.35,z),(1.8,0.22,0.025),m=WD)
    for k in range(9):
        x=-1.6+k*0.4+random.uniform(-0.05,0.05)
        if random.random()<0.5: we.prim('cyl',(x,2.35,z+0.13),(1,1,1),m=JAR,seg=20,radius=0.08,depth=0.22)
        else: we.prim('cube',(x,2.35,z+0.1),(0.12,0.08,0.1),m=we.mat(f'box{k%4}',[(0.5,0.2,0.15),(0.2,0.3,0.45),(0.7,0.6,0.4),(0.25,0.4,0.25)][k%4],0.6))
for x in (-0.9,0.9): we.point((x,0.3,2.6),power=60,color=(1,0.7,0.4),r=0.08)
we.ph('hanging_industrial_lamp',loc=(0,0.2,3.1),scale=0.5)
we.area((-2.5,-2.5,2.5),(0,0,1),power=500,size=2,color=(1,0.85,0.65),name='key'); we.area((2.5,-2,2),(0,0,1),power=150,size=2,color=(0.6,0.7,1),name='fill')
# products (templates, hidden; shots instance copies)
def prod(name,img,size):
    m=we.imgmat(name,img,0.5,box=True,gen=True); o=we.prim('cube',(0,0,-5),size,m=m,bevel=0.003,name=name+'_t'); return o
prod('soap',T+'soap.png',(0.07,0.045,0.025)); prod('gum',T+'gum.png',(0.04,0.012,0.006))
tin=we.prim('cyl',(0,0,-5),(1,1,1),m=we.imgmat('powder',T+'powder.png',0.35,gen=True),seg=32,radius=0.045,depth=0.11,name='powder_t')
we.prim('cyl',(0,0,0.058),(1,1,1),m=we.mat('tinlid',(0.75,0.75,0.78),0.25,1),seg=32,radius=0.047,depth=0.008).parent=tin
we.prim('plane',(0,0,-5),(0.04,0.02,1),m=we.imgmat('free',T+'free.png',0.6),name='free_t')
b,r=chars.build({'name':'wj','macro':{'gender':1.0,'age':0.38,'weight':0.45,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male','hair':'short02','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes01']})
chars.beard(b,((0.6,0.3),0.01,20000))
chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); r.location=(0,0.7,0); r.rotation_euler=(0,0,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d26/set.blend'); print('SET OK')
