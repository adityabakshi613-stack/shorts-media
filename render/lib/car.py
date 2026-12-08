# Generic lofted GT/supercar builder (no brand marks). build_car(name,color,loc,style='gt'|'wedge')
import bpy, bmesh, math
from mathutils import Vector as V
import we
R=math.radians
def _loft(name,stations,mat):
    # stations: (x, half_width, z_bottom, z_belt, z_top, roof_half_width)
    bm=bmesh.new(); rings=[]
    for x,hw,zb,zl,zt,rw in stations:
        pts=[(x,0,zb),(x,hw*0.85,zb),(x,hw,zl*0.55+zb*0.45),(x,hw,zl),(x,rw,zt),(x,0,zt+0.01)]
        full=pts+[(x,-y,z) for (x,y,z) in reversed(pts[1:-1])]
        rings.append([bm.verts.new(p) for p in full])
    n=len(rings[0])
    for a,b in zip(rings,rings[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); we.link(o); me.materials.append(mat)
    o.modifiers.new('sub','SUBSURF').levels=2; o.modifiers['sub'].render_levels=3
    for p in me.polygons: p.use_smooth=True
    return o
def build_car(name,color,loc=(0,0,0),rz=0,style='gt'):
    root=bpy.data.objects.new(name,None); we.link(root)
    paint=we.mat(name+'_paint',color,0.18,0.35,coat=1.0)
    if style=='gt':   # 1960s front-engine GT: long hood, cabin set back
        st=[(-2.2,0.70,0.30,0.62,0.66,0.6),(-1.9,0.86,0.24,0.66,0.72,0.75),(-0.9,0.88,0.22,0.70,0.76,0.70),(-0.3,0.88,0.22,0.70,1.08,0.56),
            (0.6,0.88,0.22,0.70,1.18,0.55),(1.2,0.88,0.22,0.70,1.02,0.58),(1.8,0.86,0.24,0.68,0.78,0.72),(2.2,0.72,0.30,0.64,0.68,0.6)]
    else:             # 1960s mid-engine wedge: low nose, cabin forward
        st=[(-2.2,0.78,0.24,0.42,0.46,0.6),(-1.6,0.90,0.20,0.52,0.60,0.7),(-0.8,0.92,0.20,0.58,0.80,0.62),(-0.2,0.92,0.20,0.60,1.06,0.52),
            (0.6,0.94,0.20,0.62,1.08,0.54),(1.4,0.94,0.22,0.64,0.86,0.70),(2.1,0.88,0.26,0.64,0.72,0.74),(2.3,0.80,0.30,0.62,0.66,0.6)]
    body=_loft(name+'_body',[(x,hw,zb,zl,min(zt,zl+0.1),min(rw,hw*0.8)) for x,hw,zb,zl,zt,rw in st],paint); body.parent=root
    # glass greenhouse: slightly inset loft over the cabin
    gl=we.mat(name+'_glass',(0.01,0.012,0.015),0.03,0.6,coat=1.0)
    cab=[s for s in st if s[4]>0.9]
    if len(cab)>=2:
        g=[(cab[0][0]-0.45,cab[0][1]*0.8,cab[0][3]+0.05,cab[0][3]+0.08,cab[0][3]+0.1,cab[0][5]*0.9)]+[(x,hw*0.82,zl+0.05,zl+0.1,zt,rw) for x,hw,zb,zl,zt,rw in cab]+[(cab[-1][0]+0.4,cab[-1][1]*0.8,cab[-1][3]+0.05,cab[-1][3]+0.08,cab[-1][3]+0.1,cab[-1][5]*0.9)]
        gg=_loft(name+'_glass',g,gl); gg.parent=root
    tire=we.mat('tire',(0.02,0.02,0.02),0.7,bump=(300,0.2)); rim=we.mat('rimchrome',(0.85,0.85,0.88),0.12,1.0)
    for x in (-1.5,1.42):
        for y in (-0.86,0.86):
            t=we.prim('torus',(0,0,0),(1,1,1),(90,0,0),m=tire,major_radius=0.27,minor_radius=0.1); t.parent=root; t.location=(x,y,0.37)
            for p in t.data.polygons: p.use_smooth=True
            r=we.prim('cyl',(0,0,0),(1,1,1),(90,0,0),m=rim,seg=24,radius=0.26,depth=0.16,smooth=True); r.parent=root; r.location=(x,y*0.98,0.37)
            for k in range(8):
                sp=we.prim('cube',(0,0,0),(0.012,0.004,0.2),m=rim); sp.parent=root; sp.location=(x,y*1.07,0.37); sp.rotation_euler=(0,R(k*22.5),0)
    chrome=we.mat('chromeb',(0.9,0.9,0.92),0.08,1.0)
    for x in (st[0][0]-0.02,st[-1][0]+0.02):
        b=we.prim('cyl',(0,0,0),(1,1,1),(90,0,0),m=chrome,seg=16,radius=0.03,depth=1.3,smooth=True); b.parent=root; b.location=(x,0,0.38)
    hl=we.mat(name+'_hl',(1,1,1),0.1,emit=(1,0.95,0.85),es=6)
    for y in (-0.55,0.55):
        h=we.prim('sph',(0,0,0),(1,1,1),m=hl,seg=16,radius=0.085); h.parent=root; h.location=(st[0][0]+0.05,y,st[0][3]-0.05); h.scale=(0.5,1,1)
    tl=we.mat(name+'_tl',(1,0.05,0.02),0.2,emit=(1,0.05,0.02),es=3)
    for y in (-0.6,0.6):
        t=we.prim('cube',(0,0,0),(0.015,0.09,0.03),m=tl); t.parent=root; t.location=(st[-1][0]-0.02,y,st[-1][3]-0.06)
    root.location=loc; root.rotation_euler=(0,0,R(rz))
    return root
def build_tractor(name,color=(0.9,0.38,0.05),loc=(0,0,0),rz=0):
    root=bpy.data.objects.new(name,None); we.link(root)
    paint=we.mat(name+'_p',color,0.35,0.1,coat=0.4); dark=we.mat('tdark',(0.03,0.03,0.03),0.5); tire=we.mat('ttire',(0.02,0.02,0.02),0.8,bump=(80,0.6))
    def p(o): o.parent=root; return o
    p(we.prim('cube',(0.55,0,0.85),(0.75,0.28,0.22),m=paint,bevel=0.04))       # hood
    p(we.prim('cube',(-0.35,0,0.75),(0.3,0.35,0.3),m=paint,bevel=0.03))        # body/transmission
    p(we.prim('cyl',(0.9,0.12,1.25),(0.035,0.035,0.25),m=dark,seg=12))         # exhaust stack
    p(we.prim('cube',(-0.5,0,1.15),(0.18,0.2,0.04),m=dark,bevel=0.02))         # seat
    sw=p(we.prim('torus',(-0.15,0,1.32),(1,1,1),(0,-40,0),m=dark,major_radius=0.14,minor_radius=0.015))
    p(we.prim('cyl',(-0.08,0,1.15),(0.015,0.015,0.2),(0,-40,0),m=dark,seg=8))
    for y in (-0.62,0.62):   # big rear wheels with tread lugs
        t=p(we.prim('cyl',(-0.45,y,0.62),(1,1,1),(90,0,0),m=tire,seg=40,radius=0.62,depth=0.32,smooth=True))
        rim=p(we.prim('cyl',(-0.45,y*1.02,0.62),(1,1,1),(90,0,0),m=paint,seg=32,radius=0.38,depth=0.3))
        for k in range(22):
            a=k*2*math.pi/22; l=p(we.prim('cube',(-0.45+math.cos(a)*0.63,y,0.62+math.sin(a)*0.63),(0.035,0.16,0.03),(0,-math.degrees(a)+45,0),m=tire))
        p(we.prim('cube',(-0.45,y*0.85,1.3),(0.5,0.1,0.03),m=paint,bevel=0.02))   # fender
    for y in (-0.42,0.42):
        p(we.prim('cyl',(1.05,y,0.32),(1,1,1),(90,0,0),m=tire,seg=32,radius=0.32,depth=0.16,smooth=True))
        p(we.prim('cyl',(1.05,y*1.03,0.32),(1,1,1),(90,0,0),m=paint,seg=24,radius=0.18,depth=0.15))
    p(we.prim('cube',(1.33,0,0.85),(0.02,0.24,0.17),m=we.mat('grille',(0.15,0.15,0.15),0.4,1.0,bump=(120,0.6))))
    root.location=loc; root.rotation_euler=(0,0,R(rz)); return root
