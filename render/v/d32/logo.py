import bpy,sys,math,os; sys.path.insert(0,'/home/claude/lib')
import we
R=math.radians; we.clean(); s=we.setup(spp=24,world=(0,0,0))
if os.environ.get('HALF'): s.render.resolution_x=270; s.render.resolution_y=480; s.cycles.samples=8
OUT=sys.argv[sys.argv.index('--')+1]
FB='/home/claude/assets/fonts/Montserrat-ExtraBold.ttf'
green=we.mat('lg',(0.0,0.32,0.09),0.22,0.3,coat=0.6); silver=we.mat('ls',(0.85,0.87,0.9),0.12,1.0,coat=0.5)
ring=we.prim('torus',(0,0,0),(1,1,1),(90,0,0),m=green,major_radius=0.62,minor_radius=0.06); 
for p in ring.data.polygons: p.use_smooth=True
w=we.text('W',(-0.2,0,0),size=0.62,m=silver,extrude=0.06,font=FB,bevel=0.012); w.data.align_y='CENTER'
e=we.text('E',(0.26,0,0),size=0.62,m=green,extrude=0.06,font=FB,bevel=0.012); e.data.align_y='CENTER'
g=bpy.data.objects.new('logo',None); we.link(g)
for o in (ring,w,e): o.parent=g
# animation: spin in + scale
g.rotation_euler=(0,0,R(-100)); g.scale=(0.3,)*3; g.keyframe_insert('rotation_euler',frame=1); g.keyframe_insert('scale',frame=1)
g.rotation_euler=(0,0,R(8)); g.scale=(1.04,)*3; g.keyframe_insert('rotation_euler',frame=16); g.keyframe_insert('scale',frame=16)
g.rotation_euler=(0,0,0); g.scale=(1,)*3; g.keyframe_insert('rotation_euler',frame=22); g.keyframe_insert('scale',frame=22)
g.rotation_euler=(0,0,R(-4)); g.keyframe_insert('rotation_euler',frame=38)
c=we.cam((0,-3.4,0.05),(0,0,0),lens=50)
we.area((-1.5,-2,1.5),(0,0,0),power=160,size=1.2,name='k')
sb=we.prim('plane',(0,-2.2,1.6),(1.8,0.5,1),(60,0,0),m=we.mat('sb',(0,0,0),1,emit=(1,1,1),es=6)); sb.visible_camera=False
sb2=we.prim('plane',(0,-2.2,-1.4),(1.8,0.4,1),(-60,0,0),m=we.mat('sb2',(0,0,0),1,emit=(0.7,1,0.8),es=2.5)); sb2.visible_camera=False
bk=we.prim('plane',(0,-6,0.3),(3,2,1),(90,0,0),m=we.mat('bk',(0,0,0),1,emit=(1,1,1),es=1.6)); bk.visible_camera=False; bk.rotation_euler=(R(-90),0,0)
we.area((1.8,-1.2,-0.5),(0,0,0),power=90,size=1.0,color=(0.6,1,0.75),name='f')
# sweeping strip light (specular glint)
st=we.area((-3,-1.6,0.4),(0,0,0),power=500,size=0.08,sy=3.0,name='strip'); st.data.shape='RECTANGLE'
st.location=(-3,-1.6,0.4); st.keyframe_insert('location',frame=12); st.location=(3,-1.6,0.4); st.keyframe_insert('location',frame=34)
# subtle green floor glow
fl=we.prim('plane',(0,0,-0.95),(4,4,1),m=we.mat('fl',(0.01,0.02,0.015),0.25,0.0))
gl=we.prim('plane',(0,0.8,0),(3,3,1),(90,0,0),m=we.mat('bg',(0,0,0),1,emit=(0.0,0.12,0.05),es=0.12))
if os.environ.get('GPU'):
    pr=bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type=os.environ.get('DEV','OPTIX'); pr.get_devices()
    for d in pr.devices: d.use=(d.type!='CPU')
    s.cycles.device='GPU'; s.cycles.samples=64; s.render.resolution_x=1080; s.render.resolution_y=1920
FR=os.environ.get('FRAMES') or os.environ.get('FR'); we.render_frames([int(x) for x in FR.split(',')] if FR else range(1,39),OUT,'L')
print('DONE L')
