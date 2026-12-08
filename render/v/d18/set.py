import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); s=we.setup(spp=12,world=(0.02,0.02,0.03)); T='/home/claude/d18/t/'; R=math.radians; random.seed(18)
# sunset sky world (Nishita) kept for sea shots
sky=bpy.data.worlds.new('sunset'); sky.use_fake_user=True; nt=sky.node_tree; bg=nt.nodes['Background']; st=nt.nodes.new('ShaderNodeTexSky')
try: st.sky_type='NISHITA'; st.sun_elevation=R(3); st.sun_rotation=R(0); st.air_density=2.5; st.dust_density=3
except Exception: pass
nt.links.new(st.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=0.5
# ===== sea with ocean modifier (origin) =====
sea=we.prim('plane',(0,0,0),(1,1,1),name='sea'); oc=sea.modifiers.new('ocean','OCEAN'); oc.geometry_mode='GENERATE'; oc.size=1; oc.spatial_size=60; oc.resolution=12; oc.wave_scale=0.6; oc.choppiness=0.8; oc.repeat_x=2; oc.repeat_y=2
sea.location=(-60,-60,0)
wm=bpy.data.materials.new('seawater'); n=wm.node_tree; p=n.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(0.01,0.05,0.07,1); p.inputs['Roughness'].default_value=0.04; p.inputs['Transmission Weight'].default_value=0.6; p.inputs['IOR'].default_value=1.33
sea.data.materials.append(wm)
# dhow: lofted hull + mast + lateen sail
import bmesh
def hull(name,L=7,W=1.8,H=1.2,mat=None):
    bm=bmesh.new(); rings=[]
    for i in range(9):
        t=i/8; x=(t-0.5)*L; w=W*(math.sin(math.pi*t)**0.6)*0.5+0.02; z0=0.2*abs(t-0.5)*2
        ring=[(x,0,z0),(x,w*0.7,z0+0.15),(x,w,H*0.6),(x,w*1.02,H+0.3*abs(t-0.5)*2),(x,-w*1.02,H+0.3*abs(t-0.5)*2),(x,-w,H*0.6),(x,-w*0.7,z0+0.15)]
        rings.append([bm.verts.new(v) for v in ring])
    for a,b in zip(rings,rings[1:]):
        for k in range(7): bm.faces.new((a[k],a[(k+1)%7],b[(k+1)%7],b[k]))
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); we.link(o)
    o.modifiers.new('so','SOLIDIFY').thickness=0.06; o.modifiers.new('sub','SUBSURF').levels=2; me.materials.append(mat)
    for pl in me.polygons: pl.use_smooth=True
    return o
teak=we.pbr('teak','brown_planks_05',scale=0.8,tint=(0.6,0.42,0.28))
dhow=bpy.data.objects.new('dhow',None); we.link(dhow)
h=hull('hull',mat=teak); h.parent=dhow; h.location=(0,0,-0.45)
we.prim('cube',(0,0,0.55),(3.2,0.82,0.04),m=teak).parent=dhow
mast=we.prim('cyl',(0.6,0,3.0),(1,1,1),m=teak,seg=12,radius=0.09,depth=5.0); mast.parent=dhow
yard=we.prim('cyl',(0.6,0,4.6),(1,1,1),(0,62,0),m=teak,seg=10,radius=0.05,depth=6.5); yard.parent=dhow
sail=bpy.data.meshes.new('sail'); sail.from_pydata([(0.6-2.9,0,3.05),(0.6+2.9,0,6.1),(0.6+1.6,0,0.9)],[],[(0,1,2)])
so=bpy.data.objects.new('sail',sail); we.link(so); so.parent=dhow; sail.materials.append(we.mat('canvas',(0.85,0.78,0.65),0.8,sss=0.4))
so.modifiers.new('so','SOLIDIFY').thickness=0.01
for k in range(5):
    b=we.prim('cyl',(-2+k*0.9,0.4,0.7),(1,1,1),m=we.mat('basket',(0.5,0.38,0.2),0.9,bump=(80,0.6)),seg=16,radius=0.18,depth=0.22); b.parent=dhow
lan=we.prim('sph',(-2.8,0,1.1),(1,1,1),m=we.mat('lanternd',(1,0.7,0.3),0.3,emit=(1,0.6,0.25),es=8),seg=16,radius=0.08,name='lanternd'); lan.parent=dhow
L=we.point((-2.8,0,1.1),power=20,color=(1,0.6,0.25),r=0.05,name='lanternL'); L.parent=dhow
dhow.location=(0,0,0.15)
# ===== underwater (x=+60) =====
UX=600
we.prim('plane',(UX,0,-6),(10,10,1),m=we.pbr('seabed','forest_ground_04',scale=0.3,tint=(0.85,0.8,0.65)),name='seabed')
wv=we.prim('cube',(UX,0,-3),(10,10,3),name='watervol'); vm=bpy.data.materials.new('watervol'); vn=vm.node_tree; vn.nodes.remove(vn.nodes['Principled BSDF'])
sc=vn.nodes.new('ShaderNodeVolumePrincipled'); sc.inputs['Color'].default_value=(0.2,0.6,0.7,1); sc.inputs['Density'].default_value=0.08; sc.inputs['Absorption Color'].default_value=(0.1,0.5,0.6,1)
vn.links.new(sc.outputs[0],vn.nodes['Material Output'].inputs['Volume']); wv.data.materials.append(vm)
sun=bpy.data.lights.new('usun','SUN'); sun.energy=3; sun.color=(0.7,0.95,1.0); uo=bpy.data.objects.new('usun',sun); we.link(uo); uo.rotation_euler=(R(10),R(5),0); uo.hide_render=True
shell=we.mat('oyster',(0.35,0.32,0.28),0.7,bump=(60,0.8))
for k in range(26):
    o=we.prim('sph',(UX+random.uniform(-2,2),random.uniform(-1.5,1.5),-5.95),(0.12,0.1,0.035),(0,0,random.uniform(0,180)),m=shell,seg=16,smooth=True)
for k in range(12): we.ph('coast_rocks_01',loc=(UX+random.uniform(-4,4),random.uniform(-3,3),-6.05),rot=(0,0,random.uniform(0,360)),scale=random.uniform(0.2,0.5)) if k<4 else None
rope=we.prim('cyl',(UX+0.2,0.1,-2.5),(1,1,1),m=we.mat('rope',(0.55,0.45,0.3),0.9,bump=(200,0.6)),seg=8,radius=0.012,depth=7,name='rope')
# ===== oil rig at night (x=-60) =====
OX=-600
rig=bpy.data.objects.new('rig',None); we.link(rig); steel=we.mat('rigsteel',(0.35,0.33,0.3),0.5,0.7)
for x in (-3,3):
    for y in (-3,3):
        lg=we.prim('cyl',(x,y,4),(1,1,1),m=steel,seg=12,radius=0.35,depth=12); lg.parent=rig
for z in (6,9,10.5): we.prim('cube',(0,0,z),(4,4,0.25),m=steel).parent=rig
der=we.prim('cone',(0,0,15),(1,1,1),m=steel,seg=4,radius1=2.2,radius2=0.4,depth=9); der.parent=rig; der.modifiers.new('w','WIREFRAME').thickness=0.08
fl=we.prim('cyl',(5,0,12),(1,1,1),(0,-40,0),m=steel,seg=8,radius=0.15,depth=7); fl.parent=rig
flame=we.prim('sph',(7.4,0,14.8),(0.6,0.6,1.1),m=we.mat('flare',(1,0.5,0.1),0.5,emit=(1,0.45,0.1),es=30),seg=16,name='flare'); flame.parent=rig
fL=we.point((7.4,0,14.8),power=3000,color=(1,0.5,0.15),r=0.6,name='flareL'); fL.parent=rig
for k in range(30): we.prim('sph',(random.uniform(-4,4),random.uniform(-4,4),random.uniform(6,11)),(1,1,1),m=we.mat('riglamp',(1,0.9,0.7),0.3,emit=(1,0.85,0.6),es=20),seg=6,radius=0.06).parent=rig
rig.location=(OX,30,0)
# ===== skyline (x=-150) =====
KX=-1500
towers=[we.imgmat(f'tw{k}',T+f'tower{k}.png',0.25,emit=1.2,box=True,scale=0.12) for k in range(2)]
glass=we.mat('towerglass',(0.2,0.28,0.35),0.08,0.9,coat=1.0)
for k in range(70):
    x=KX+random.uniform(-40,40); y=random.uniform(40,110); h=random.uniform(30,140)*(1.4 if abs(x-KX)<15 else 1)
    w=random.uniform(6,14); t=we.prim('cube',(x,y,h/2),(w/2,w/2,h/2),m=towers[k%2] if k%3 else glass,bevel=0.3)
sp=we.prim('cone',(KX,70,140),(1,1,1),m=glass,seg=6,radius1=10,radius2=1.0,depth=280,name='supertall')
we.prim('cyl',(KX,70,300),(1,1,1),m=glass,seg=6,radius=0.6,depth=60)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d18/set.blend'); print('SET OK')
