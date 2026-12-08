import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); s=we.setup(spp=12,world=(0.012,0.014,0.018)); T='/home/claude/d14/t/'; R=math.radians; random.seed(14)
# ================= MILL HALL (origin): brick, beams, river window, long table =================
def brick_mat(name,c1,c2,mortar,scale=4.5):
    m=bpy.data.materials.new(name); nt=m.node_tree; p=nt.nodes['Principled BSDF']
    tc=nt.nodes.new('ShaderNodeTexCoord'); b=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(tc.outputs['Object'],b.inputs['Vector'])
    b.inputs['Scale'].default_value=scale; b.inputs['Color1'].default_value=(*c1,1); b.inputs['Color2'].default_value=(*c2,1); b.inputs['Mortar'].default_value=(*mortar,1)
    b.inputs['Mortar Size'].default_value=0.018; nt.links.new(b.outputs['Color'],p.inputs['Base Color'])
    bm=nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=0.35; nt.links.new(b.outputs['Fac'],bm.inputs['Height']); nt.links.new(bm.outputs[0],p.inputs['Normal'])
    p.inputs['Roughness'].default_value=0.85; return m
brick=brick_mat('brick',(0.32,0.12,0.07),(0.22,0.08,0.05),(0.35,0.32,0.28))
we.prim('plane',(0,1,0),(6,6,1),m=we.pbr('boards','dark_wood',scale=0.6,tint=(0.55,0.42,0.32)),name='floor')
for (x,y,rz,w) in [(0,4,0,12),(-5,1,90,8),(5,1,-90,8)]: we.prim('plane',(x,y,2.5),(w/2,2.5,1),(90,0,rz),m=brick)
we.prim('plane',(0,1,5),(6,6,1),(180,0,0),m=we.mat('roof',(0.08,0.06,0.05),0.8))
timber=we.pbr('timber','dark_wood',scale=1.5,tint=(0.45,0.33,0.24))
for x in (-3,-1,1,3): we.prim('cube',(x,1,4.6),(0.15,5,0.15),m=timber)
for x in (-4.2,4.2):
    for y in (-0.5,2.5): we.prim('cube',(x,y,2.3),(0.15,0.15,2.3),m=timber)
# arched window with river light behind table
win=we.prim('plane',(0,3.98,2.6),(1.4,1.6,1),(90,0,0),m=we.mat('winsky',(0,0,0),1,emit=(0.55,0.68,0.9),es=1.3),name='window')
for x in (-0.47,0.47): we.prim('cube',(x,3.95,2.6),(0.04,0.04,1.6),m=timber)
for z in (1.6,2.6,3.6): we.prim('cube',(0,3.95,z),(1.4,0.04,0.04),m=timber)
# long table
tw=we.pbr('tablewood','dark_wood',scale=1.2,tint=(0.7,0.52,0.38))
we.prim('cube',(0,1.2,0.82),(2.6,0.55,0.04),m=tw,bevel=0.008,name='table')
for x in (-2.4,2.4):
    for y in (0.75,1.65): we.prim('cube',(x,y,0.39),(0.06,0.06,0.39),m=tw)
# props from Poly Haven for life
we.ph('wooden_crate_01',loc=(-3.6,2.6,0),rot=(0,0,20)) if True else None
we.ph('wooden_barrels_01',loc=(3.7,2.9,0)) if True else None
we.ph('vintage_oil_lamp',loc=(-2.0,1.45,0.86))
we.area((0,3.0,3.2),(0,1.2,0.9),power=180,size=2.5,color=(0.8,0.88,1.0),name='winlight')
we.area((-2.5,-1.5,2.2),(0,1.2,0.9),power=160,size=1.5,color=(1.0,0.8,0.55),name='key')
we.area((2.8,-0.8,1.6),(0,1.2,0.9),power=40,size=1.5,color=(0.7,0.85,1.0),name='fill')
we.point((-2.0,1.45,1.15),power=15,color=(1,0.65,0.3),r=0.03,name='lampflame')
# ================= RIVER MILL EXTERIOR (x=+30) =================
EX=30
sky=bpy.data.worlds.new('skyw'); sky.use_fake_user=True
nt=sky.node_tree; bg=nt.nodes['Background']; st=nt.nodes.new('ShaderNodeTexSky')
try: st.sky_type='NISHITA'; st.sun_elevation=R(6); st.sun_rotation=R(200); st.altitude=200
except Exception: pass
nt.links.new(st.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=0.35
water=bpy.data.materials.new('water'); wn=water.node_tree; wp=wn.nodes['Principled BSDF']; wp.inputs['Base Color'].default_value=(0.02,0.05,0.06,1); wp.inputs['Roughness'].default_value=0.05
wz=wn.nodes.new('ShaderNodeTexNoise'); wz.inputs['Scale'].default_value=6; wz.inputs['Detail'].default_value=6; wb=wn.nodes.new('ShaderNodeBump'); wb.inputs['Strength'].default_value=0.25
wn.links.new(wz.outputs[0],wb.inputs['Height']); wn.links.new(wb.outputs[0],wp.inputs['Normal'])
we.prim('plane',(EX,6,0.0),(12,4,1),m=water,name='river')
grass=we.pbr('bank','forest_ground_04',scale=0.35)
we.prim('cube',(EX,-2,-0.2),(12,4,0.4),m=grass); we.prim('cube',(EX,14,-0.2),(12,4,0.4),m=grass)
mill=we.pbr('millwood','brown_planks_05',scale=0.6,tint=(0.55,0.4,0.3))
we.prim('cube',(EX-1.5,0.8,1.6),(2.2,1.4,1.6),m=mill,name='millhouse')
roofm=we.pbr('rooft','clay_roof_tiles',scale=0.8,tint=(0.6,0.45,0.4))
rf=we.prim('cube',(EX-1.5,0.8,3.2),(2.12,1.12,1.12),(45,0,0),m=roofm,name='roof'); rf.scale=(1,1,0.7)
for x in (-2.8,-0.6):
    we.prim('plane',(EX+x+0.6,2.21,1.8),(0.35,0.45,1),(90,0,0),m=we.mat('millwin',(0,0,0),1,emit=(1,0.7,0.35),es=4))
we.prim('plane',(EX-1.5,-0.61,1.0),(0.45,0.8,1),(90,0,0),m=we.pbr('door','dark_planks',scale=1.2))
# water wheel at the river edge
wheel=bpy.data.objects.new('wheel',None); we.link(wheel); wheel.location=(EX+1.6,2.6,1.2); wheel.rotation_euler=(0,R(90),0)
for side in (-0.3,0.3):
    rim=we.prim('torus',(0,0,0),(1,1,1),m=timber,major_radius=1.3,minor_radius=0.06); rim.parent=wheel; rim.location=(0,0,side)
for k in range(12):
    a=k*math.pi/6
    sp=we.prim('cube',(0,0,0),(0.04,0.65,0.04),m=timber); sp.parent=wheel; sp.location=(math.cos(a)*0.65,math.sin(a)*0.65,0.3); sp.rotation_euler=(0,0,a-math.pi/2)
    sp2=sp.copy(); we.link(sp2); sp2.location.z=-0.3
    pd=we.prim('cube',(0,0,0),(0.03,0.18,0.34),m=timber); pd.parent=wheel; pd.location=(math.cos(a)*1.32,math.sin(a)*1.32,0); pd.rotation_euler=(0,0,a)
hub=we.prim('cyl',(0,0,0),(1,1,1),m=we.mat('iron',(0.12,0.12,0.12),0.4,0.8),seg=24,radius=0.14,depth=0.8); hub.parent=wheel
# real fir trees (linked copies), ferns, river rocks
fir=we.ph('fir_tree_01',loc=(EX-6,-3.5,0)); fern=we.ph('fern_02',loc=(EX+0.8,0.9,0.2),scale=1.5)
def inst(src,loc,rz,sc):
    e=bpy.data.objects.new(src.name+'_i',None); we.link(e); e.instance_type='COLLECTION'
    return e
fir_objs=[fir]+list(fir.children_recursive)
col=bpy.data.collections.new('firc'); bpy.context.scene.collection.children.link(col)
for o in fir_objs:
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o)
fir.location=(0,0,0); col.hide_render=False
lc=bpy.context.view_layer.layer_collection.children['firc']; lc.exclude=True
for k in range(40):
    x=EX+random.uniform(-12,12); y=random.choice([random.uniform(-6,-2.5),random.uniform(11,18)])
    if (-4.2<x-EX<1 and y>-3) or (y<0 and x-EX>1.5): continue
    e=bpy.data.objects.new('fir_i',None); we.link(e); e.instance_type='COLLECTION'; e.instance_collection=col
    e.location=(x,y,0.2); e.rotation_euler=(0,0,random.uniform(0,6.28)); sc=random.uniform(0.7,1.3); e.scale=(sc,sc,sc)
rk=we.ph('coast_rocks_01',loc=(EX+3,2.3,0.05),scale=0.6); we.ph('coast_rocks_02',loc=(EX-4.5,2.4,0.05),scale=0.5)
we.ph('wooden_crate_01',loc=(EX+0.5,-0.4,0),rot=(0,0,30))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d14/set.blend'); print('SET OK')
