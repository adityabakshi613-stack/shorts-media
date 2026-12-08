import bpy,sys,math,random,os; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.012,0.01,0.008)); T='/home/claude/d21/t/'; R=math.radians; random.seed(21)
we.prim('plane',(0,1,0),(5,5,1),m=we.pbr('ofl','dark_wood',scale=0.7,tint=(0.55,0.38,0.27)))
pan=we.pbr('wall','dark_paneled_wood',scale=0.8,tint=(0.62,0.45,0.32))
for (x,y,rz,w) in [(0,3.5,0,10),(-4,1,90,6),(4,1,-90,6)]: we.prim('plane',(x,y,1.5),(w/2,1.5,1),(90,0,rz),m=pan)
we.prim('plane',(0,1,3),(5,5,1),(180,0,0),m=we.mat('ceil',(0.5,0.45,0.38),0.8))
# windows with street light and crowd silhouettes behind
for x in (-1.6,1.6):
    we.prim('plane',(x,3.49,1.65),(0.7,0.85,1),(90,0,0),m=we.mat('streetlight',(0,0,0),1,emit=(0.85,0.85,0.8),es=2.5))
    cr=we.prim('plane',(x,3.47,1.35),(0.7,0.95,1),(90,0,0),m=we.imgmat('crowd',T+'crowd.png',0.9,alpha=True),name=f'crowd{x}')
    for z in (1.65,):
        we.prim('cube',(x,3.46,z),(0.72,0.02,0.02),m=pan); we.prim('cube',(x,3.46,1.65),(0.02,0.02,0.87),m=pan)
tw=we.pbr('desk','dark_wood',scale=1.2,tint=(0.42,0.27,0.18),rough_mul=0.6)
we.prim('cube',(0,1.8,0.76),(0.9,0.45,0.03),m=tw,bevel=0.01,name='desk'); we.prim('cube',(0,1.8,0.38),(0.88,0.43,0.37),m=tw)
we.prim('plane',(0,1.75,0.791),(0.4,0.25,1),m=we.mat('blotter',(0.025,0.06,0.035),0.8))
we.ph('desk_lamp_arm_01',loc=(-0.65,1.95,0.79)); we.ph('mantel_clock_01',loc=(0.7,2.05,0.79),rot=(0,0,180))
bask=we.prim('cyl',(0.95,1.25,0.2),(1,1,1),m=we.mat('wicker',(0.5,0.35,0.18),0.9,bump=(120,0.8)),seg=24,radius=0.17,depth=0.4,name='basket')
we.prim('cyl',(0.95,1.25,0.395),(1,1,1),m=we.mat('wickin',(0.15,0.1,0.06),0.9),seg=24,radius=0.16,depth=0.01)
we.point((-0.55,1.8,1.25),power=35,color=(1,0.75,0.45),r=0.05,name='lampL')
we.area((-1.5,-0.8,2.3),(0,1.8,0.9),power=130,size=1.5,color=(1,0.82,0.6),name='key')
we.area((1.8,3.0,1.9),(0,1.8,1.0),power=50,size=1,color=(0.7,0.8,1),name='rim')
po,pr=chars.build({'name':'ponzi','macro':{'gender':1.0,'age':0.5,'weight':0.42,'muscle':0.45,'height':0.35,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male2','hair':'short01','brows':'eyebrow007','clothes':['toigo_male_suit_tie_and_jacket' if os.path.isdir('/home/claude/mpfb/data/clothes/toigo_male_suit_tie_and_jacket') else 'male_elegantsuit01','shoes01']})
chars.pose(pr,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); pr.location=(0,2.45,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d21/set.blend'); print('SET OK')
