import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars
s=we.setup(spp=12,world=(0.05,0.05,0.07),strength=0.3); R=math.radians; random.seed(24); T='/home/claude/d24/t/'
GOLD=we.mat('gold',(0.9,0.62,0.25),0.28,1.0,bump=(150,0.6))
def frame(name,img,loc,w,h,rz=0):
    g=bpy.data.objects.new(name,None); we.link(g)
    p=we.prim('plane',(0,-0.03,0),(w/2,h/2,1),(90,0,0),m=we.imgmat(name+'_img',img,0.55),name=name+'_canvas'); p.parent=g
    for (x,z,sx,sz) in ((0,h/2+0.05,w/2+0.1,0.05),(0,-h/2-0.05,w/2+0.1,0.05),(w/2+0.05,0,0.05,h/2+0.1),(-w/2-0.05,0,0.05,h/2+0.1)):
        f=we.prim('cube',(x,0,z),(sx,0.04,sz),m=GOLD,bevel=0.015); f.parent=g
    g.location=loc; g.rotation_euler=(0,0,R(rz)); return g
# ===== gallery (origin): long room along X, paintings on back wall y=+3 =====
FL=we.pbr('parq','wood_floor_deck',scale=1.5,tint=(0.8,0.6,0.45))
we.prim('plane',(0,0,0),(14,4,1),m=FL)
WL=we.pbr('wall','clay_plaster',scale=1,tint=(0.55,0.12,0.1))
we.prim('cube',(0,3.1,2.5),(14,0.1,2.5),m=WL); we.prim('cube',(0,-3.5,2.5),(14,0.1,2.5),m=WL)
we.prim('cube',(-7,0,2.5),(0.1,4,2.5),m=WL); we.prim('cube',(7,0,2.5),(0.1,4,2.5),m=WL)
we.prim('cube',(0,3.0,0.12),(14,0.06,0.12),m=we.mat('skirt',(0.08,0.06,0.05),0.5))
ML=frame('mona',T+'paint.png',(0,3.0,1.6),0.53,0.77)
glass=we.prim('plane',(0,2.93,1.6),(0.34,0.47,1),(90,0,0),m=we.mat('glass',(1,1,1),0.02,trans=1,ior=1.5),name='mglass')
for k,x in enumerate((-4.5,-2.6,2.6,4.5)): frame(f'oth{k}',T+f'oth{k}.png',(x,3.0,1.7),1.3,0.9)
hooks=[we.prim('cyl',(dx,2.98,1.6+dz),(1,1,1),(90,0,0),m=GOLD,seg=8,radius=0.012,depth=0.06,name=f'hook{i}') for i,(dx,dz) in enumerate(((-0.2,0.38),(0.2,0.38),(-0.2,-0.38),(0.2,-0.38)))]
for h in hooks: h.hide_render=True
we.prim('cube',(0,0.5,0.22),(1.2,0.3,0.22),m=we.pbr('bench','brown_leather',scale=2),bevel=0.02)
we.ph('wooden_display_shelves_01',loc=(-6.2,-2.8,0)) if False else None
# skylight + museum lights
we.area((0,0,5.2),(0,1,0),power=900,size=8,sy=3,color=(0.95,0.95,1),name='sky')
for x in (-4.5,-2.6,0,2.6,4.5): we.spot((x,1.2,4.2),(x,3,1.6),power=300,angle=28,color=(1,0.85,0.65))
# closet door (left wall end, x=-6.9)
we.prim('cube',(-6.88,1.2,1.05),(0.05,0.5,1.05),m=we.pbr('dframe','brown_planks_05',scale=1,tint=(0.5,0.35,0.25)))
door=we.prim('cube',(0,0.48,0),(0.03,0.48,1.0),m=we.pbr('door','brown_planks_05',scale=1),name='door')
dp=bpy.data.objects.new('doorpiv',None); we.link(dp); dp.location=(-6.8,0.72,1.05); door.parent=dp; door.location=(0,0.48,0)
we.point((-7.6,1.2,1.0),power=15,color=(1,0.7,0.4),r=0.05,name='closetglow')
# ===== Florence room (x=100): bed, trunk with painting in false bottom =====
FX=100
we.prim('plane',(FX,0,0),(4,4,1),m=we.pbr('tiles','brown_floor_tiles',scale=2))
we.prim('cube',(FX,2.1,1.6),(4,0.1,1.6),m=we.pbr('fwall','grey_plaster_02',scale=1.5,tint=(0.9,0.8,0.65)))
we.area((FX-2.5,-1,2.5),(FX,0.8,0.3),power=500,size=1.5,color=(1,0.85,0.65),name='fwin')
we.area((FX+2,-2,2),(FX,0.8,0.3),power=120,size=2,color=(0.6,0.7,1),name='ffill')
WD=we.pbr('trunk','brown_planks_05',scale=2,tint=(0.6,0.38,0.22))
tr=we.prim('cube',(FX,0.8,0.25),(0.55,0.35,0.25),m=WD,bevel=0.01)
for x in (-0.45,0,0.45): we.prim('cube',(FX+x,0.8,0.25),(0.03,0.36,0.26),m=we.mat('iron',(0.12,0.1,0.09),0.5,0.8))
lid=we.prim('cube',(0,0.35,0.04),(0.56,0.36,0.04),m=we.mat('lidw',(0.28,0.16,0.08),0.55,bump=(40,0.4)),bevel=0.01); lp=bpy.data.objects.new('lidpiv',None); we.link(lp); lp.location=(FX,1.15,0.5); lid.parent=lp; lid.location=(0,-0.35,0.04); lp.rotation_euler=(R(-105),0,0)
frame('mona2',T+'paint.png',(FX,0.8,0.52),0.53,0.77,0).rotation_euler=(R(-90),0,0)
we.prim('cube',(FX,0.8,0.505),(0.5,0.3,0.004),m=we.mat('cloth',(0.6,0.55,0.45),0.9,bump=(80,0.5)),name='cloth')
we.ph('wicker_basket_01',loc=(FX+1.2,1.2,0))
# ===== newspapers stage (x=200) =====
we.prim('plane',(200,0,0),(5,5,1),m=we.pbr('desk','brown_planks_05',scale=1.5,tint=(0.45,0.3,0.2)))
we.area((198,-2,3),(200,0,0),power=400,size=2,color=(1,0.88,0.7),name='nkey')
# ===== characters =====
v,vr=chars.build({'name':'vin','macro':{'gender':1.0,'age':0.45,'weight':0.45,'muscle':0.5,'height':0.4,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male','hair':'short02','brows':'eyebrow001','clothes':['male_casualsuit01','shoes02']})
chars.beard(v,((0.85,0.2),0.012,25000))
vis=[]
for i,(sk,hr,cl,g) in enumerate((('young_caucasian_female','long01','female_elegantsuit01',0.0),('middleage_caucasian_male','short01','male_elegantsuit01',1.0))):
    try:
        b,r=chars.build({'name':f'vis{i}','macro':{'gender':g,'age':0.5,'weight':0.5,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':sk,'hair':hr,'brows':'eyebrow001','clothes':[cl,'shoes01']})
    except Exception as e:
        print('VISFAIL',e); b,r=chars.build({'name':f'vis{i}','macro':{'gender':1.0,'age':0.5,'weight':0.5,'muscle':0.5,'height':0.5,'race':{'caucasian':1,'asian':0,'african':0}},'skin':'middleage_caucasian_male','hair':'short01','brows':'eyebrow001','clothes':['male_elegantsuit01','shoes01']})
    vis.append(r)
for r in [vr]+vis: chars.pose(r,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)})
vr.location=(-6.4,1.2,0); vis[0].location=(-0.4,1.2,0); vis[0].rotation_euler=(0,0,R(180)); vis[1].location=(0.5,1.0,0); vis[1].rotation_euler=(0,0,R(175))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d24/set.blend'); print('SET OK')
