import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import chars, car
s=we.setup(spp=12,world=(0.35,0.4,0.48),strength=0.6); T='/home/claude/d22/t/'; R=math.radians; random.seed(22)
snow=we.mat('snow',(0.85,0.88,0.92),0.55,sss=0.2,bump=(6,0.4))
we.prim('plane',(0,0,0),(40,40,1),m=snow,name='snowground')
red=we.pbr('falured','brown_planks_05',scale=0.6,tint=(0.75,0.18,0.12)); white=we.mat('trimw',(0.85,0.85,0.82),0.5)
def house(x,y,w=4,d=3,h=2.6,rz=0):
    g=bpy.data.objects.new('house',None); we.link(g)
    b=we.prim('cube',(0,0,h/2),(w/2,d/2,h/2),m=red); b.parent=g
    rf=we.prim('cube',(0,0,h),(w/2+0.25,d*0.38,d*0.38),(45,0,0),m=we.mat('roofblk',(0.08,0.08,0.09),0.6)); rf.parent=g
    sr=we.prim('cube',(0,0,h+0.03),(w/2+0.27,d*0.385,d*0.385),(45,0,0),m=snow); sr.parent=g; sr.scale=(1,1,1)
    for k in range(3):
        wn=we.prim('plane',(-w/2+0.8+k*1.2,-d/2-0.01,h*0.55),(0.3,0.35,1),(90,0,0),m=we.mat('winw',(0,0,0),1,emit=(1,0.7,0.35),es=1.2)); wn.parent=g
        for (sx,sz) in ((0.34,0.02),(0.02,0.36)):
            mu=we.prim('cube',(-w/2+0.8+k*1.2,-d/2-0.03,h*0.55),(sx,0.015,sz) if sx>0.1 else (sx,0.015,sz),m=white); mu.parent=g
        for (x0,z0,sx,sz) in ((0,0.37,0.36,0.03),(0,-0.37,0.36,0.03),(0.34,0,0.03,0.39),(-0.34,0,0.03,0.39)):
            fr=we.prim('cube',(-w/2+0.8+k*1.2+x0,-d/2-0.03,h*0.55+z0),(sx,0.03,sz),m=white); fr.parent=g
    g.location=(x,y,0); g.rotation_euler=(0,0,R(rz)); return g
house(0,6); house(-9,9,3,2.5,2.2,20); house(8,10,3.2,2.6,2.3,-15); house(-4,16,3,2.4,2.2,5); house(5,18,3,2.4,2.2,-8)
fir=we.ph('fir_tree_01',loc=(-6,2,0)); we.ph('fir_tree_01',loc=(6.5,3.5,0),scale=0.8)
for o in [o for o in bpy.data.objects if o.type=='MESH' and len(o.data.vertices)>1000000]: bpy.data.objects.remove(o)  # fir LODs: keep lowest only
src=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('NurbsPath')][:1]
for k in range(16):
    x,y=random.uniform(-16,16),random.uniform(9,24)
    if abs(x)<5: x+=10*(1 if x>=0 else -1)
    for o in src:
        c=o.copy(); bpy.context.collection.objects.link(c); c.parent=None; c.matrix_world=o.matrix_world.copy(); c.location=(x,y,0); c.scale=[v*random.uniform(0.7,1.2) for v in o.matrix_world.to_scale()]
# crate table in the yard
crate=we.ph('wooden_crate_01',loc=(0.3,1.5,0))
we.area((-6,-6,6),(0,3,0),power=600,size=6,color=(1,0.85,0.7),name='sunkey'); we.area((6,-4,5),(0,3,0),power=250,size=6,color=(0.6,0.75,1),name='skyfill')
# ===== warehouse (x=+80) =====
WX=80
we.prim('plane',(WX,10,0),(10,20,1),m=we.mat('wfloor',(0.4,0.4,0.42),0.35,coat=0.3))
bx=we.imgmat('flatbox',T+'box.png',0.6,box=True,gen=True)
for side in (-1,1):
    for k in range(18):
        for z in range(6):
            for q in range(random.randint(3,5)): we.prim('cube',(WX+side*3+random.uniform(-0.03,0.03),-4+k*1.6,0.24+z*1.0+q*0.125),(0.95,0.65,0.06),(0,0,random.uniform(-2,2)),m=bx)
        we.prim('cube',(WX+side*3.9,-4+k*1.6,3),(0.05,0.05,3),m=we.mat('rack',(0.2,0.35,0.6),0.4,0.6))
        for z in range(6): we.prim('cube',(WX+side*3,-4+k*1.6,0.15+z*1.0),(1.1,0.8,0.03),m=we.mat('rackb',(0.9,0.5,0.1),0.4,0.4))
we.area((WX,10,7),(WX,10,0),power=1500,size=6,sy=30,color=(1,0.98,0.95),name='wlight')
# ===== garage/street for flat pack (x=+40) =====
GX=40
we.prim('plane',(GX,0,0),(6,6,1),m=we.mat('cobble',(0.3,0.3,0.32),0.6,bump=(20,0.6)))
c=car.build_car('oldcar',(0.18,0.32,0.45),(GX,1.2,0),rz=90,style='gt')
we.area((GX-3,-3,4),(GX,1,0.5),power=400,size=3,color=(1,0.9,0.75),name='gkey')
# ===== characters =====
bo,br=chars.build({'name':'boy','macro':{'gender':1.0,'age':0.17,'weight':0.45,'muscle':0.4,'race':{'caucasian':1,'asian':0,'african':0}},
 'skin':'young_caucasian_male','hair':'short04','brows':'eyebrow001','clothes':['male_casualsuit01','shoes01']})
chars.pose(br,{'upperarm01.L':(0,0,-42),'upperarm01.R':(0,0,42)}); br.location=(-0.6,2.2,0)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d22/set.blend'); print('SET OK')
