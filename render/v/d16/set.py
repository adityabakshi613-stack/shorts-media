import bpy,sys,math,random; sys.path.insert(0,'/home/claude/lib')
import we
we.clean(); import car
s=we.setup(spp=12,world=(0.01,0.009,0.008)); T='/home/claude/d16/t/'; R=math.radians; random.seed(16)
# ===== traditional Kyoto room: tatami, shoji, timber =====
tat=bpy.data.materials.new('tatami'); nt=tat.node_tree; p=nt.nodes['Principled BSDF']
w=nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=60; w.inputs['Distortion'].default_value=1.5; tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],w.inputs['Vector'])
cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(0.42,0.38,0.2,1); cr.color_ramp.elements[1].color=(0.55,0.5,0.3,1); nt.links.new(w.outputs['Fac'],cr.inputs[0]); nt.links.new(cr.outputs[0],p.inputs['Base Color'])
bm=nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=0.3; nt.links.new(w.outputs['Fac'],bm.inputs['Height']); nt.links.new(bm.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=0.7
we.prim('plane',(0,1,0),(5,5,1),m=tat,name='tatami')
edge=we.mat('tatedge',(0.05,0.06,0.04),0.6)
for x in (-1.8,0,1.8): we.prim('cube',(x,1,0.003),(0.02,5,0.003),m=edge)
timber=we.pbr('hinoki','dark_wood',scale=1.5,tint=(0.65,0.48,0.32))
washi=we.imgmat('washi',T+'washi.png',0.6,emit=0.55)
for (x,y,rz) in [(0,3.2,0),(-3.2,1,90),(3.2,1,-90)]:
    for k in range(-2,3):
        off=k*1.0
        cx,cy=(x+off,y) if rz==0 else (x,y+off)
        pl=we.prim('plane',(cx,cy,1.25),(0.48,1.2,1),(90,0,rz),m=washi)
        for gz in (0.4,0.85,1.3,1.75,2.2): we.prim('cube',(cx,cy+(-0.01 if rz==0 else 0),gz) if rz==0 else (cx+(0.01 if x<0 else -0.01),cy,gz),(0.48,0.012,0.012) if rz==0 else (0.012,0.48,0.012),m=timber)
        for gx in (-0.24,0,0.24):
            we.prim('cube',(cx+gx,cy-0.01,1.25) if rz==0 else (cx+(0.01 if x<0 else -0.01),cy+gx,1.25),(0.012,0.012,1.2),m=timber)
we.prim('cube',(0,1,2.5),(3.3,3.3,0.04),m=timber); we.prim('plane',(0,1,2.9),(4,4,1),(180,0,0),m=we.mat('ceil',(0.25,0.18,0.12),0.8))
# low table (chabudai-style)
tw=we.pbr('lacq','dark_wood',scale=1.2,tint=(0.45,0.2,0.12),rough_mul=0.5)
we.prim('cube',(0,1.2,0.38),(1.1,0.6,0.03),m=tw,bevel=0.01,name='table')
for x in (-1.0,1.0):
    for y in (0.7,1.7): we.prim('cube',(x,y,0.18),(0.04,0.04,0.18),m=tw)
# paper lantern
lan=we.prim('sph',(-1.6,1.9,1.9),(0.22,0.22,0.3),m=we.mat('lantern',(0.9,0.5,0.25),0.6,emit=(1,0.55,0.25),es=5),seg=24,smooth=True)
we.point((-1.6,1.9,1.9),power=40,color=(1,0.6,0.3),r=0.2,name='lanternL')
we.area((0,-1.5,2.2),(0,1.2,0.4),power=110,size=2,color=(1,0.85,0.65),name='key')
we.area((2.2,2.5,1.5),(0,1.2,0.5),power=40,size=1,color=(0.7,0.8,1),name='rim')
# ===== props on the table =====
TZ=0.41
taxi=car.build_car('taxi',(0.9,0.6,0.05),(0,0,0),style='gt'); taxi.scale=(0.06,)*3
sign=we.prim('cube',(0,0,1.25),(0.18,0.08,0.06),m=we.mat('taxisign',(1,0.9,0.6),0.3,emit=(1,0.85,0.5),es=4)); sign.parent=taxi
taxi.location=(0.45,1.15,TZ)
bowl=bpy.data.objects.new('ricebowl',None); we.link(bowl)
bmesh_prof=[(0.0,0.0),(0.035,0.0),(0.05,0.012),(0.07,0.05),(0.072,0.06)]
me=bpy.data.meshes.new('bowl'); me.from_pydata([(r,0,z) for r,z in bmesh_prof],[(i,i+1) for i in range(len(bmesh_prof)-1)],[])
bo=bpy.data.objects.new('bowl',me); we.link(bo); sc=bo.modifiers.new('sc','SCREW'); sc.steps=48; sc.render_steps=48; sl=bo.modifiers.new('so','SOLIDIFY'); sl.thickness=0.004; bo.modifiers.new('sub','SUBSURF').levels=1
me.materials.append(we.mat('ceramic',(0.85,0.15,0.1),0.15,coat=1.0)); bo.parent=bowl
rice=we.prim('sph',(0,0,0.055),(0.066,0.066,0.022),m=we.mat('rice',(0.95,0.94,0.9),0.5,sss=0.3,bump=(400,0.5)),seg=24,smooth=True); rice.parent=bowl
bowl.location=(-0.4,1.25,TZ)
hotel=bpy.data.objects.new('hotel',None); we.link(hotel)
hb=we.prim('cube',(0,0,0.15),(0.06,0.04,0.15),m=we.imgmat('hotelf',T+'hotel.png',0.5,emit=1.2,box=True,gen=True)); hb.parent=hotel
hr=we.prim('cube',(0,0,0.305),(0.065,0.045,0.006),m=we.mat('hroof',(0.15,0.12,0.1),0.5)); hr.parent=hotel
hotel.location=(-0.05,1.45,TZ)
for k in range(6):
    c=we.prim('plane',(-0.75+k*0.06,0.95+0.01*k,TZ+0.001+k*0.0004),(0.026,0.042,1),(0,0,random.uniform(-15,15)),m=we.imgmat(f'card{k}',T+f'card{k}.png',0.5),name=f'card{k}')
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/d16/set.blend'); print('SET OK')
