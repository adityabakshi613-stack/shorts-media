import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean()
s=we.setup(spp=12,world=(0.02,0.02,0.04),strength=0.3); R=math.radians; random.seed(30); T='/home/claude/d30/t/'
we.prim('plane',(0,0,0),(12,12,1),m=we.mat('floor',(0.05,0.05,0.06),0.2,coat=0.8))
we.prim('plane',(0,6,4),(12,4,1),(90,0,0),m=we.mat('bg',(0.04,0.06,0.1),0.6))
PED=we.mat('ped',(0.08,0.08,0.09),0.3,0.6)
for x in (-0.8,0.8): we.prim('cyl',(x,0,0.4),(1,1,1),m=PED,seg=48,radius=0.4,depth=0.8,bevel=0.02)
# bill brick template
bill=we.imgmat('bill',T+'bill.png',0.6,box=True,gen=True)
we.prim('cube',(0,0,-5),(0.078,0.033,0.012),m=bill,bevel=0.002,name='brick_t')
CU=we.mat('copper',(0.85,0.42,0.22),0.25,1.0,bump=(120,0.3))
we.prim('cyl',(0,0,-5),(1,1,1),m=CU,seg=32,radius=0.0095,depth=0.0015,bevel=0.0003,smooth=True,name='penny_t')
# briefcase on left pedestal
case=we.prim('cube',(-0.8,0,0.82),(0.24,0.16,0.02),m=we.mat('case',(0.05,0.05,0.05),0.4),bevel=0.01)
for i in range(4):
    for j in range(3):
        for z in range(2): 
            o=bpy.data.objects['brick_t'].copy(); bpy.context.collection.objects.link(o); o.location=(-0.8-0.165+i*0.11,-0.08+j*0.075,0.852+z*0.025); o.name=f'case_b{i}{j}{z}'
we.spot((-0.8,-1.0,2.0),(-0.8,0,0.8),power=1500,angle=35,color=(0.9,1,0.9)); we.spot((0.8,-1.0,2.0),(0.8,0,0.8),power=1500,angle=35,color=(1,0.8,0.55))
we.area((0,-3,2),(0,0,0.8),power=600,size=4,color=(0.6,0.7,1),name='fill')
we.area((0,4,3),(0,0,0.8),power=500,size=4,color=(1,0.7,0.4),name='rim')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d30/set.blend'); print('SET OK')
