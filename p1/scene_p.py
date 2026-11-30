import bpy, bmesh, math, random, json
from mathutils import Vector
D = "/home/claude/p1/tex/"; FPS = 24
T = json.load(open("/home/claude/p1/audio/timing.json"))
def S(k): return T[k]["start"]
def F(t): return t * FPS
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = int(T["_total"] * FPS)
random.seed(7)

# ---------------- helpers
def img(n, nc=False):
    i = bpy.data.images.load(D + n)
    if nc: i.colorspace_settings.name = 'Non-Color'
    return i
def tmat(name, pre, scale=(1, 1, 1), tint=None, rough_mul=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = scale
    nt.links.new(tc.outputs["UV"], mp.inputs[0])
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img(pre + "_d.jpg"); nt.links.new(mp.outputs[0], t.inputs[0]); out = t.outputs[0]
    if tint:
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1
        mx.inputs[7].default_value = (*tint, 1); nt.links.new(out, mx.inputs[6]); out = mx.outputs[2]
    nt.links.new(out, b.inputs["Base Color"])
    t2 = nt.nodes.new("ShaderNodeTexImage"); t2.image = img(pre + "_r.jpg", True); nt.links.new(mp.outputs[0], t2.inputs[0])
    mm = nt.nodes.new("ShaderNodeMath"); mm.operation = 'MULTIPLY'; mm.inputs[1].default_value = rough_mul
    nt.links.new(t2.outputs[0], mm.inputs[0]); nt.links.new(mm.outputs[0], b.inputs["Roughness"])
    t3 = nt.nodes.new("ShaderNodeTexImage"); t3.image = img(pre + "_n.jpg", True); nm = nt.nodes.new("ShaderNodeNormalMap")
    nt.links.new(mp.outputs[0], t3.inputs[0]); nt.links.new(t3.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m
def solid(name, c, rough=0.5, metal=0.0, emit=0.0, ecol=None, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    if emit: b.inputs["Emission Color"].default_value = (*(ecol or c), 1); b.inputs["Emission Strength"].default_value = emit
    return m
def glass(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Transmission Weight"].default_value = 1.0; b.inputs["Roughness"].default_value = 0.02; b.inputs["IOR"].default_value = 1.5
    b.inputs["Base Color"].default_value = (0.93, 0.97, 0.95, 1); return m
def uvbox(o):
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=40); bpy.ops.object.mode_set(mode='OBJECT')
def box(name, size, loc, mat, bevel=0, uvs=40):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name; o.scale = size; bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.cube_project(cube_size=uvs); bpy.ops.object.mode_set(mode='OBJECT')
    o.data.materials.append(mat)
    if bevel: mo = o.modifiers.new("b", "BEVEL"); mo.width = bevel; mo.segments = 3
    if bevel: smooth()
    return o
def cyl(name, r, depth, loc, mat, rot=(0, 0, 0), verts=48, bevel=0):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot); o = bpy.context.object; o.name = name
    o.data.materials.append(mat)
    if bevel: mo = o.modifiers.new("b", "BEVEL"); mo.width = bevel; mo.segments = 2; smooth()
    return o
def smooth():
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    except Exception: bpy.ops.object.shade_smooth()
def key(o, path, t, val):
    setattr(o, path, val); o.keyframe_insert(path, frame=F(t))
def vis(o, t0, t1=None):
    for attr in ("hide_render", "hide_viewport"):
        setattr(o, attr, True); o.keyframe_insert(attr, frame=0)
        setattr(o, attr, False); o.keyframe_insert(attr, frame=max(0, F(t0)))
        if t1 is not None: setattr(o, attr, True); o.keyframe_insert(attr, frame=F(t1))
def light(kind, loc, energy, color=(1, 1, 1), size=1.0, rot=None, target=None, spot=None):
    bpy.ops.object.light_add(type=kind, location=loc); L = bpy.context.object; L.data.energy = energy; L.data.color = color
    if kind == 'AREA': L.data.size = size
    elif kind in ('POINT', 'SPOT'): L.data.shadow_soft_size = size
    if spot: L.data.spot_size = math.radians(spot); L.data.spot_blend = 0.6
    if target is not None:
        d = Vector(target) - Vector(loc); L.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    elif rot: L.rotation_euler = rot
    return L

# ---------------- world: studio HDRI for reflections, near-black to camera
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = img("studio.hdr")
bgn = nt.nodes["Background"]; nt.links.new(env.outputs[0], bgn.inputs[0]); bgn.inputs[1].default_value = 0.35
dark = nt.nodes.new("ShaderNodeBackground"); dark.inputs[0].default_value = (0.004, 0.004, 0.005, 1); dark.inputs[1].default_value = 1
lp = nt.nodes.new("ShaderNodeLightPath"); mixw = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(lp.outputs["Is Camera Ray"], mixw.inputs[0]); nt.links.new(bgn.outputs[0], mixw.inputs[1]); nt.links.new(dark.outputs[0], mixw.inputs[2])
nt.links.new(mixw.outputs[0], nt.nodes["World Output"].inputs[0])

# ---------------- coin meshes + materials
def coin_mat(name, face, base=(0.95, 0.52, 0.33), rough=0.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Metallic"].default_value = 1.0; b.inputs["Base Color"].default_value = (*base, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.5, 0.5, 1); mp.inputs["Location"].default_value = (0.5, 0.5, 0)
    nt.links.new(tc.outputs["Object"], mp.inputs[0])
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img(face, True); t.extension = 'CLIP'; nt.links.new(mp.outputs[0], t.inputs[0])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.9; bp.inputs["Distance"].default_value = 0.03
    nt.links.new(t.outputs[0], bp.inputs["Height"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value = rough * 0.7; mr.inputs[4].default_value = rough * 1.5
    nt.links.new(nz.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    nt.links.new(bp.outputs[0], b.inputs["Normal"])
    # relief tops catch a touch more light
    cr = nt.nodes.new("ShaderNodeMix"); cr.data_type = 'RGBA'; cr.inputs[6].default_value = (base[0] * 0.55, base[1] * 0.5, base[2] * 0.5, 1); cr.inputs[7].default_value = (*base, 1)
    nt.links.new(t.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[2], b.inputs["Base Color"])
    return m
SHINY = (0.97, 0.55, 0.35); WORN = (0.62, 0.34, 0.22)
def make_coin_mesh(name, face, base, rough):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=1.0, depth=0.16, location=(0, 0, -500)); o = bpy.context.object
    me = o.data; me.name = name
    me.materials.append(coin_mat(name + "_f", face, base, rough)); me.materials.append(solid(name + "_e", base, rough + 0.08, metal=1.0))
    for p in me.polygons: p.material_index = 0 if abs(p.normal.z) > 0.9 else 1
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if not e.is_boundary and abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6], offset=0.035, segments=3, affect='EDGES')
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    bpy.data.objects.remove(o); return me
ME_A = make_coin_mesh("coinA", "faceA.png", SHINY, 0.17)
ME_B = make_coin_mesh("coinB", "faceB.png", SHINY, 0.17)
ME_O = make_coin_mesh("coinO", "faceA_omega.png", SHINY, 0.15)
ME_W = make_coin_mesh("coinW", "faceA.png", WORN, 0.38)
ME_WB = make_coin_mesh("coinWB", "faceB.png", WORN, 0.38)
def coin(loc, rot=(0, 0, 0), me=None, scale=1.0):
    o = bpy.data.objects.new("c", me or ME_A); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (scale,) * 3; return o
def rnd_rot(flat=0.25): return (random.uniform(-flat, flat), random.uniform(-flat, flat), random.uniform(0, 6.28))

steel = solid("steel", (0.32, 0.33, 0.35), 0.28, metal=1.0)
darksteel = solid("dsteel", (0.08, 0.085, 0.09), 0.45, metal=0.8)
concrete = tmat("concrete", "cf", (6, 6, 1))
wood = tmat("wood", "wd", (2, 2, 1), rough_mul=0.8)
velvet = tmat("velvet", "fb", (8, 8, 1), tint=(0.12, 0.02, 0.03), rough_mul=1.2)
velvet_blk = tmat("velvetb", "fb", (8, 8, 1), tint=(0.03, 0.03, 0.035), rough_mul=1.2)
fabric = tmat("fabric", "fb", (3, 3, 1), tint=(0.42, 0.36, 0.3))
brass = solid("brass", (0.86, 0.62, 0.3), 0.22, metal=1.0)
CAMS = []
def camera(name, keys, lens, fstop, focus_obj=None, t_start=0):
    """keys: [(t, loc, target)]"""
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = 36; cd.clip_start = 0.05; cd.clip_end = 5000
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    cam = bpy.data.objects.new(name, cd); sc.collection.objects.link(cam)
    tg = bpy.data.objects.new(name + "_t", None); sc.collection.objects.link(tg)
    cam.constraints.new('TRACK_TO').target = tg
    cd.dof.focus_object = focus_obj or tg
    for t, l, tt in keys: key(cam, "location", t, Vector(l)); key(tg, "location", t, Vector(tt))
    m = sc.timeline_markers.new(name, frame=int(round(F(t_start)))); m.camera = cam
    CAMS.append(cam); return cam, tg

# =========================================================== A: the coin press (0 – last)
A = Vector((0, 0, 0)); t_last = 3.9
box("floorA", (60, 60, 0.4), A + Vector((0, 0, -0.2)), concrete)
box("baseA", (9, 9, 0.8), A + Vector((0, 0, 0.4)), darksteel, bevel=0.1)
cyl("anvil", 2.3, 1.0, A + Vector((0, 0, 1.3)), steel, bevel=0.06)
for sx in (-3.6, 3.6): box("col", (1.0, 1.0, 13), A + Vector((sx, 0, 6.5)), darksteel, bevel=0.08)
box("beam", (8.4, 1.6, 1.6), A + Vector((0, 0, 12.6)), darksteel, bevel=0.1)
ram = cyl("ram", 1.6, 5.0, A + Vector((0, 0, 9.0)), steel, bevel=0.05)
die = cyl("die", 1.08, 1.0, A + Vector((0, 0, 6.0)), steel, bevel=0.04)
die.parent = ram; die.location = (0, 0, -3.0)
for i in range(7):  # background machinery
    x = -22 + i * 7.5; h = random.uniform(8, 18)
    box("mach", (5, 4, h), A + Vector((x, 16 + random.uniform(0, 6), h / 2)), darksteel, bevel=0.15)
    box("ind", (0.6, 0.1, 0.3), A + Vector((x + 1.2, 13.9 + random.uniform(0, 6), h * 0.6)), solid("ind", (1, 0.4, 0.1), emit=30))
for i in range(5): cyl("pipe", 0.5, 70, A + Vector((0, 12 + i * 1.6, 15 + i * 1.3)), steel, rot=(0, math.radians(90), 0))
TOP = 1.8 + 0.08
SLAMS = [0.12, 1.45, 2.42, t_last]
rest = A + Vector((0, 0, 9.0)); hit = A + Vector((0, 0, TOP + 0.08 + 0.5 + 3.0 + 2.5 - 0.5 - 0.08))
hit = A + Vector((0, 0, TOP + 0.08 + 3.0 + 0.5))  # die bottom (ram center -3 -0.5) touches the coin top
key(ram, "location", 0, rest)
for s in SLAMS:
    key(ram, "location", s - 0.22, rest); key(ram, "location", s, hit); key(ram, "location", s + 0.1, hit); key(ram, "location", s + 0.45, rest)
pressed = coin(A + Vector((0, 0, TOP)), (0, 0, 0.4), ME_A)
spark_m = solid("spark", (1, 0.55, 0.15), emit=60, ecol=(1, 0.5, 0.12))
for s in SLAMS:
    for k in range(26):
        a = random.uniform(0, 6.28); sp = random.uniform(5, 13); up = random.uniform(1.5, 6)
        o = cyl("spk", 0.018, random.uniform(0.25, 0.6), A + Vector((0, 0, TOP)), spark_m, verts=6)
        p0 = A + Vector((math.cos(a) * 1.05, math.sin(a) * 1.05, TOP + 0.1)); dur = random.uniform(0.25, 0.55)
        key(o, "location", s, p0); key(o, "location", s + dur, p0 + Vector((math.cos(a) * sp * dur, math.sin(a) * sp * dur, up * dur - 9.8 * dur * dur)))
        o.rotation_euler = (random.uniform(0, 3), random.uniform(0, 3), a); vis(o, s - 0.01, s + dur)
light('SPOT', A + Vector((-6, -8, 12)), 9000, (1, 0.78, 0.55), 1.5, target=A + Vector((0, 0, 2)), spot=45)
light('AREA', A + Vector((7, 6, 6)), 2500, (0.55, 0.7, 1.0), 6, target=A + Vector((0, 0, 2)))
light('POINT', A + Vector((0, -2.5, 2.2)), 60, (1, 0.5, 0.2), 0.3)
fl = light('POINT', A + Vector((0, 0, 2.5)), 0, (1, 0.6, 0.25), 0.4)
for s in SLAMS: key(fl.data, "energy", s - 0.01, 0); key(fl.data, "energy", s + 0.02, 4000); key(fl.data, "energy", s + 0.25, 0)
camera("camA", [(0, A + Vector((6.2, -8.2, 2.6)), A + Vector((0, 0, 2.2))),
                (2.4, A + Vector((4.8, -6.6, 2.3)), A + Vector((0, 0, 2.0))),
                (t_last, A + Vector((3.4, -4.6, 2.05)), A + Vector((0, 0, 1.95)))], 55, 2.4, pressed, 0)

# =========================================================== B: the very last penny spins and lands (t_last – cost)
B = Vector((100, 0, 0)); tB0, tB1 = t_last, S("cost") - 0.05; tland = 6.1
box("velvetB", (40, 40, 0.3), B + Vector((0, 0, -0.15)), velvet_blk)
pb = coin(B + Vector((0, 0, 7)), (0, 0, 0), ME_A)
key(pb, "location", tB0, B + Vector((0, 0.3, 6.5))); key(pb, "rotation_euler", tB0, Vector((0.3, 0, 0.2)))
key(pb, "location", tland, B + Vector((0, 0, 0.08))); key(pb, "rotation_euler", tland, Vector((math.radians(360 * 3) + 0.0, 0.2, 1.1)))
for i, (dt, ax) in enumerate([(0.12, 0.10), (0.22, -0.06), (0.32, 0.03), (0.45, 0)]):
    key(pb, "rotation_euler", tland + dt, Vector((math.radians(360 * 3) + ax, 0.2 - ax, 1.1)))
key(pb, "location", tland + 0.12, B + Vector((0, 0, 0.18))); key(pb, "location", tland + 0.24, B + Vector((0, 0, 0.08)))
light('SPOT', B + Vector((-5, -4, 10)), 2500, (1, 0.85, 0.7), 0.6, target=B, spot=30)
light('AREA', B + Vector((6, 5, 3)), 900, (0.6, 0.75, 1.0), 4, target=B + Vector((0, 0, 2)))
light('AREA', B + Vector((-6, 5, 2)), 700, (1, 0.6, 0.35), 4, target=B + Vector((0, 0, 2)))
cb, tgb = camera("camB", [(tB0, B + Vector((0, -9, 4.5)), B + Vector((0, 0.3, 6.0))),
                          (tland, B + Vector((0.8, -5.6, 3.4)), B + Vector((0, 0, 0.2))),
                          (tB1, B + Vector((0.6, -4.6, 3.0)), B + Vector((0, 0, 0.1)))], 75, 2.0, pb, tB0)

# =========================================================== C: the balance (cost)
C = Vector((200, 0, 0)); tC0 = S("cost") - 0.05
box("floorC", (80, 80, 0.4), C + Vector((0, 0, -0.2)), wood)
box("wallC", (80, 1, 60), C + Vector((0, 18, 20)), solid("wallc", (0.05, 0.04, 0.035), 0.8))
cyl("baseC", 3.2, 0.8, C + Vector((0, 0, 0.4)), brass, bevel=0.1)
cyl("pillar", 0.35, 11, C + Vector((0, 0, 6.3)), brass)
PIV = C + Vector((0, 0, 11.8))
beam = bpy.data.objects.new("beam", None); sc.collection.objects.link(beam); beam.location = PIV
bb = box("beamC", (13.0, 0.35, 0.35), PIV, brass, bevel=0.05); bb.parent = beam; bb.location = (0, 0, 0)
ends = []
for sgn in (-1, 1):
    e = bpy.data.objects.new("end", None); sc.collection.objects.link(e); e.location = PIV + Vector((sgn * 6.0, 0, 0)); ends.append(e)
    pan = cyl("pan", 2.6, 0.16, Vector((0, 0, -6.6)), brass, bevel=0.06); pan.parent = e; pan.location = (0, 0, -6.6)
    for k in range(3):
        a = k * 2.094; base = Vector((math.cos(a) * 2.4, math.sin(a) * 2.4, -6.5))
        mid = base / 2; d = -base; r = cyl("rod", 0.03, d.length, mid, brass, verts=8)
        r.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); r.parent = e; r.location = mid
def set_tilt(t, deg):
    a = math.radians(deg); key(beam, "rotation_euler", t, Vector((0, a, 0)))
    for sgn, e in zip((-1, 1), ends): key(e, "location", t, PIV + Vector((sgn * 6.0 * math.cos(a), 0, -sgn * 6.0 * math.sin(a))))
t39 = 8.89
set_tilt(tC0, -9); set_tilt(t39 - 0.05, -9); set_tilt(t39 + 0.3, 2); set_tilt(t39 + 0.6, 6); set_tilt(t39 + 0.9, 11); set_tilt(t39 + 1.25, 13.5); set_tilt(t39 + 1.5, 13)
lc = coin(Vector((0, 0, -6.6 + 0.16)), (0, 0, 0.3), ME_A); lc.parent = ends[0]; lc.location = (0, 0, -6.6 + 0.16)
# right pan: 3 pennies + 69% of a penny
def partial_mesh(frac=0.69):
    me = ME_B.copy(); me.name = "coin69"; bm = bmesh.new(); bm.from_mesh(me)
    lo, hi = -1.0, 1.0
    for _ in range(40):
        d = (lo + hi) / 2; f = 1 - (math.acos(d) - d * math.sqrt(1 - d * d)) / math.pi
        if f > frac: hi = d
        else: lo = d
    res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(d, 0, 0), plane_no=(1, 0, 0), clear_outer=True)
    edges = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
    bmesh.ops.edgenet_fill(bm, edges=edges)
    bm.to_mesh(me); bm.free(); return me
ME_69 = partial_mesh()
rc = []
for i, (tt, me) in enumerate([(t39, ME_B), (t39 + 0.22, ME_A), (t39 + 0.44, ME_B), (t39 + 0.7, ME_69)]):
    o = coin(Vector((0, 0, 0)), (0, 0, 0), me); o.parent = ends[1]
    z = -6.6 + 0.16 + i * 0.17; key(o, "location", tt - 0.32, Vector((random.uniform(-.3, .3), random.uniform(-.3, .3), z + 6)))
    key(o, "rotation_euler", tt - 0.32, Vector((random.uniform(-1, 1), random.uniform(-1, 1), 0)))
    key(o, "location", tt, Vector((0.05 * i, -0.04 * i, z))); key(o, "rotation_euler", tt, Vector((0, 0, 0.4 * i)))
    vis(o, tt - 0.34); rc.append(o)
light('SPOT', C + Vector((-8, -14, 22)), 14000, (1, 0.82, 0.62), 1.5, target=C + Vector((0, 0, 7)), spot=40)
light('AREA', C + Vector((10, -6, 14)), 2500, (0.6, 0.72, 1.0), 8, target=C + Vector((0, 0, 7)))
light('AREA', C + Vector((0, 12, 12)), 1500, (1, 0.6, 0.35), 10, target=C + Vector((0, 0, 7)))
camera("camC", [(tC0, C + Vector((-3, -26, 9)), C + Vector((0, 0, 6.6))),
                (t39, C + Vector((1.5, -21, 7)), C + Vector((3, 0, 5.6))),
                (S("loss") - 0.05, C + Vector((4.5, -16, 6)), C + Vector((5.8, 0, 5.0)))], 48, 4.0, None, tC0)

# =========================================================== D: make one cent, lose 2.5 (loss)
Dl = Vector((300, 0, 0)); tD0 = S("loss") - 0.05; tD1 = S("five") - 0.05
belt = box("belt", (30, 4, 0.5), Dl + Vector((-12, 0, -0.25)), solid("rubber", (0.025, 0.025, 0.028), 0.6))
for i in range(9): cyl("roll", 0.35, 4.4, Dl + Vector((-26 + i * 3.4, 0, -0.75)), steel, rot=(math.radians(90), 0, 0))
box("rail", (30, 0.3, 0.6), Dl + Vector((-12, 2.2, 0.1)), steel); box("rail", (30, 0.3, 0.6), Dl + Vector((-12, -2.2, 0.1)), steel)
box("pitwall", (60, 1, 80), Dl + Vector((0, 20, -30)), solid("pitw", (0.02, 0.02, 0.022), 0.9))
speed = 4.5; tedge = 11.11
hero = None
for j in range(7):
    off = (j - 2) * 3.0  # coins ahead (negative off -> arrives earlier)
    o = coin(Vector((0, 0, 0)), (0, 0, 0), ME_A if j % 2 else ME_B)
    t_e = tedge + off / speed
    key(o, "location", tD0 - 0.2, Dl + Vector((-(t_e - tD0 + 0.2) * speed, 0, 0.08))); key(o, "rotation_euler", tD0 - 0.2, Vector((0, 0, 0.3 * j)))
    key(o, "location", t_e, Dl + Vector((0, 0, 0.08))); key(o, "rotation_euler", t_e, Vector((0, 0, 0.3 * j)))
    for fc in []: pass
    key(o, "location", t_e + 1.6, Dl + Vector((3.2, random.uniform(-1, 1), -14))); key(o, "rotation_euler", t_e + 1.6, Vector((random.uniform(5, 9), random.uniform(2, 5), 0.3 * j)))
    if j == 2: hero = o
light('SPOT', Dl + Vector((-4, -6, 10)), 16000, (1, 0.8, 0.6), 1, target=Dl + Vector((-2, 0, 0)), spot=40)
light('AREA', Dl + Vector((5, -2, -6)), 1500, (1, 0.45, 0.2), 6, target=Dl + Vector((2, 0, -10)))
light('AREA', Dl + Vector((-6, 6, 4)), 3000, (0.55, 0.7, 1.0), 6, target=Dl)
camera("camD", [(tD0, Dl + Vector((-4.5, -3.6, 1.5)), Dl + Vector((-1.5, 0, 0.1))),
                (tedge, Dl + Vector((-2.2, -3.4, 1.6)), Dl + Vector((0.2, 0, 0.0))),
                (tD1, Dl + Vector((-0.6, -3.0, 2.0)), Dl + Vector((2.0, 0, -6.0)))], 35, 2.8, hero, tD0)
for k in range(40):
    a = random.uniform(0, 6.28); rr = random.uniform(0, 5)
    coin(Dl + Vector((3 + math.cos(a) * rr, math.sin(a) * rr, -14)), rnd_rot(0.3), random.choice([ME_W, ME_WB]))
light('SPOT', Dl + Vector((3, 0, -2)), 3000, (1, 0.55, 0.25), 1, target=Dl + Vector((3, 0, -14)), spot=50)

# =========================================================== E: the final five + special mark (five)
E = Vector((400, 0, 0)); tE0 = S("five") - 0.05; tE1 = S("twist") - 0.05; tmark = 15.95
box("tableE", (40, 30, 1), E + Vector((0, 0, -0.9)), wood)
box("tray", (15, 5, 0.5), E + Vector((0, 0, -0.15)), velvet, bevel=0.15)
five = []
for i in range(5):
    o = coin(E + Vector((-5.2 + i * 2.6, 0, 0.18)), (0, 0, 0), ME_O); five.append(o)
light('SPOT', E + Vector((0, -3, 14)), 5000, (1, 0.88, 0.72), 0.8, target=E, spot=34)
light('AREA', E + Vector((-9, -6, 3)), 700, (0.6, 0.75, 1.0), 4, target=E)
light('AREA', E + Vector((8, 6, 4)), 900, (1, 0.6, 0.35), 4, target=E)
mark = E + Vector((0.5, -0.45, 0.27))
camera("camE", [(tE0, E + Vector((-9, -4.5, 2.4)), E + Vector((-3, 0, 0.2))),
                (14.95, E + Vector((-1.5, -5.4, 2.6)), E + Vector((1.5, 0, 0.2))),
                (tmark - 0.1, E + Vector((2.5, -4.2, 2.2)), E + Vector((0.2, 0, 0.2))),
                (tmark, E + Vector((0.9, -2.1, 1.25)), mark),
                (tE1, E + Vector((0.75, -1.75, 1.05)), mark)], 85, 3.5, None, tE0)

# =========================================================== F: 300 billion still out there (twist)
Fv = Vector((500, 0, 0)); tF0 = S("twist") - 0.05; tF1 = S("jars") - 0.05
box("floorF", (300, 300, 0.4), Fv + Vector((0, 0, -0.2)), concrete)
for i in range(6): box("bgF", (16, 6, random.uniform(20, 45)), Fv + Vector((-60 + i * 24, 70, 15)), darksteel)
for i in range(10): box("lampF", (4, 0.2, 1), Fv + Vector((-70 + i * 15, 66, 40)), solid("lf", (1, 0.8, 0.5), emit=12))
pile = bpy.data.objects.new("pile", None); sc.collection.objects.link(pile); pile.location = Fv
RAD, HGT = 16.0, 6.5
for k in range(1500):
    r = RAD * math.sqrt(random.random()); a = random.uniform(0, 6.28)
    z = HGT * (1 - r / RAD) ** 1.3 + random.uniform(-0.15, 0.1)
    o = coin(Vector((math.cos(a) * r, math.sin(a) * r, max(0.08, z))), rnd_rot(0.5), random.choice([ME_A, ME_B, ME_W, ME_WB]))
    o.parent = pile
key(pile, "scale", 0, Vector((1, 1, 1))); key(pile, "scale", tF0, Vector((0.35, 0.35, 0.12)))
key(pile, "scale", 19.0, Vector((0.75, 0.75, 0.6))); key(pile, "scale", tF1, Vector((1.0, 1.0, 1.0)))
for k in range(260):
    a = random.uniform(0, 6.28); r = random.uniform(0, 9)
    tl = random.uniform(tF0 + 0.1, tF1 + 0.1)
    tgt = Fv + Vector((math.cos(a) * r, math.sin(a) * r, HGT * (1 - r / RAD) * 0.9))
    o = coin(tgt, rnd_rot(3), random.choice([ME_A, ME_B]))
    key(o, "location", tl - 0.7, tgt + Vector((random.uniform(-2, 2), random.uniform(-2, 2), 26))); key(o, "rotation_euler", tl - 0.7, Vector((random.uniform(0, 9), random.uniform(0, 9), 0)))
    key(o, "location", tl, tgt); key(o, "rotation_euler", tl, Vector(rnd_rot(0.6)))
    vis(o, tl - 0.72)
light('AREA', Fv + Vector((0, -10, 40)), 60000, (1, 0.82, 0.6), 30, target=Fv)
light('AREA', Fv + Vector((30, 30, 10)), 12000, (0.55, 0.7, 1.0), 20, target=Fv + Vector((0, 0, 4)))
light('AREA', Fv + Vector((-30, 20, 8)), 9000, (1, 0.5, 0.25), 20, target=Fv + Vector((0, 0, 4)))
camera("camF", [(tF0, Fv + Vector((4, -9, 4)), Fv + Vector((0, 0, 3.5))),
                (18.4, Fv + Vector((6, -16, 7)), Fv + Vector((0, 0, 4.0))),
                (tF1, Fv + Vector((10, -44, 24)), Fv + Vector((0, 0, 3.0)))], 32, 6.0, None, tF0)

# =========================================================== G1: jars (jars)  /  G2: couch cushions
G = Vector((700, 0, 0)); tG0 = S("jars") - 0.05; tcouch = 23.6; tG1 = S("auction") - 0.05
box("floorG", (200, 200, 0.4), G + Vector((0, 0, -0.2)), wood)
box("wallG", (200, 1, 120), G + Vector((0, 40, 50)), solid("wallg", (0.33, 0.29, 0.24), 0.85))
box("side", (34, 20, 1.6), G + Vector((0, 4, 18)), wood, bevel=0.3)
for lx in (-15, 15):
    for ly in (-4, 12): box("leg", (1.4, 1.4, 18), G + Vector((lx, ly, 9)), wood)
JAR_M = glass("jarglass")
def jar(c, r, h, fill, me_list, n):
    j = cyl("jar", r, h, c + Vector((0, 0, h / 2)), JAR_M, verts=64)
    bm = bmesh.new(); bm.from_mesh(j.data); bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z > 0.9], context='FACES_ONLY'); bm.to_mesh(j.data); bm.free()
    so = j.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.28; j.modifiers.new("ss", "SUBSURF").levels = 1
    bpy.ops.object.shade_smooth()
    for k in range(n):
        rr = (r - 1.25) * math.sqrt(random.random()); a = random.uniform(0, 6.28); z = 0.35 + (h * fill) * (k / n) + random.uniform(-0.3, 0.3)
        coin(c + Vector((math.cos(a) * rr, math.sin(a) * rr, max(0.3, z))), rnd_rot(0.4), random.choice(me_list))
    return j
TOPG = G + Vector((0, 4, 18.8))
jar(TOPG + Vector((-9, 0, 0)), 4.2, 12, 0.85, [ME_W, ME_WB, ME_A], 420)
jar(TOPG + Vector((0.5, 2, 0)), 5.0, 15, 0.92, [ME_W, ME_WB], 620)
jar(TOPG + Vector((9.5, -1, 0)), 3.6, 9, 0.7, [ME_W, ME_WB, ME_B], 240)
for k in range(30):
    a = random.uniform(0, 6.28); r = random.uniform(3, 14)
    coin(TOPG + Vector((math.cos(a) * r, math.sin(a) * r * 0.5 - 2, 0.1)), (random.uniform(-.05, .05), random.uniform(-.05, .05), random.uniform(0, 6)), random.choice([ME_W, ME_WB]))
lamp = light('POINT', G + Vector((-22, -6, 40)), 60000, (1, 0.72, 0.45), 4)
light('AREA', G + Vector((25, -30, 35)), 8000, (0.6, 0.72, 1.0), 25, target=TOPG)
light('AREA', G + Vector((0, 30, 30)), 4000, (1, 0.65, 0.4), 30, target=TOPG)
camera("camG1", [(tG0, G + Vector((-6, -42, 30)), TOPG + Vector((0, 0, 6))),
                 (tcouch, G + Vector((3, -32, 26)), TOPG + Vector((0.5, 0, 6.5)))], 50, 5.0, None, tG0)
# couch
CO = Vector((900, 0, 0))
box("floorCo", (300, 300, 0.4), CO + Vector((0, 0, -0.2)), wood)
box("wallCo", (300, 1, 160), CO + Vector((0, 70, 70)), solid("wallco", (0.28, 0.3, 0.33), 0.85))
box("couchbase", (130, 60, 22), CO + Vector((0, 10, 11)), fabric, bevel=3)
box("couchback", (130, 16, 46), CO + Vector((0, 36, 34)), fabric, bevel=5)
for sx in (-70, 70): box("arm", (14, 64, 40), CO + Vector((sx, 10, 20)), fabric, bevel=5)
hinge = bpy.data.objects.new("hinge", None); sc.collection.objects.link(hinge); hinge.location = CO + Vector((-32, 30, 22))
cush = box("cushion", (62, 52, 14), CO + Vector((-32, 6, 29)), fabric, bevel=5); cush.parent = hinge; cush.location = (0, -24, 7)
box("cushion2", (62, 52, 14), CO + Vector((32, 6, 29)), fabric, bevel=5)
key(hinge, "rotation_euler", tcouch, Vector((0, 0, 0))); key(hinge, "rotation_euler", tcouch + 0.45, Vector((math.radians(-28), 0, 0)))
for k in range(70):
    p = CO + Vector((-32 + random.uniform(-28, 28), random.uniform(-14, 26), 22.3 + random.uniform(0, 0.4)))
    coin(p, (random.uniform(-.2, .2), random.uniform(-.2, .2), random.uniform(0, 6)), random.choice([ME_W, ME_WB, ME_A]))
for k in range(12):
    p0 = CO + Vector((-32 + random.uniform(-25, 25), -18, 23)); p1 = p0 + Vector((random.uniform(-3, 3), -random.uniform(4, 9), -22))
    o = coin(p0, (0, 0, 0), random.choice([ME_W, ME_A])); t0 = tcouch + 0.3 + k * 0.05
    key(o, "location", t0, p0); key(o, "rotation_euler", t0, Vector((0, 0, 0)))
    key(o, "location", t0 + 0.5, p1); key(o, "rotation_euler", t0 + 0.5, Vector((random.uniform(4, 8), random.uniform(1, 3), 0)))
light('AREA', CO + Vector((-40, -60, 70)), 40000, (1, 0.78, 0.55), 40, target=CO + Vector((-32, 0, 22)))
light('AREA', CO + Vector((60, -30, 40)), 9000, (0.6, 0.72, 1.0), 30, target=CO + Vector((-32, 0, 22)))
camera("camG2", [(tcouch, CO + Vector((-20, -44, 46)), CO + Vector((-32, 2, 22))),
                 (tG1, CO + Vector((-24, -36, 40)), CO + Vector((-33, 0, 21)))], 40, 6.0, None, tcouch)

# =========================================================== H: auction (auction)
H = Vector((1100, 0, 0)); tH0 = S("auction") - 0.05; tH1 = S("cta") - 0.05; tgav = 26.5
box("floorH", (200, 200, 0.4), H + Vector((0, 0, -0.2)), wood)
box("wallH", (200, 1, 120), H + Vector((0, 30, 50)), wood)
box("podium", (40, 20, 12), H + Vector((0, 2, 6)), wood, bevel=0.5)
TOPH = H + Vector((0, 2, 12))
cyl("block", 3.2, 1.1, TOPH + Vector((4, 0, 0.55)), wood, bevel=0.15)
gpiv = bpy.data.objects.new("gpiv", None); sc.collection.objects.link(gpiv); gpiv.location = TOPH + Vector((4, 10, 2.35))
hd = cyl("ghead", 1.25, 4.4, Vector((0, 0, 0)), wood, rot=(0, math.radians(90), 0), bevel=0.2); hd.parent = gpiv; hd.location = (0, -10, 0)
hn = cyl("ghandle", 0.32, 9.0, Vector((0, 0, 0)), wood, rot=(math.radians(90), 0, 0), bevel=0.05); hn.parent = gpiv; hn.location = (0, -5.0, 0.3)
for bx in (-1.6, 1.6):
    b_ = cyl("gband", 1.3, 0.35, Vector((0, 0, 0)), brass, rot=(0, math.radians(90), 0)); b_.parent = gpiv; b_.location = (bx, -10, 0)
key(gpiv, "rotation_euler", tH0, Vector((math.radians(-34), 0, 0))); key(gpiv, "rotation_euler", tgav - 0.16, Vector((math.radians(-40), 0, 0)))
key(gpiv, "rotation_euler", tgav, Vector((0, 0, 0))); key(gpiv, "rotation_euler", tgav + 0.12, Vector((math.radians(-6), 0, 0))); key(gpiv, "rotation_euler", tgav + 0.3, Vector((math.radians(-1), 0, 0)))
box("trayH", (13, 4.4, 0.5), TOPH + Vector((-8, -1, 0.25)), velvet, bevel=0.15)
for i in range(5): coin(TOPH + Vector((-13.2 + i * 2.6, -1, 0.6)), (0, 0, 0.2 * i), ME_O)
light('SPOT', H + Vector((-6, -18, 34)), 45000, (1, 0.82, 0.6), 1.2, target=TOPH, spot=32)
light('AREA', H + Vector((20, -10, 20)), 9000, (0.6, 0.72, 1.0), 12, target=TOPH)
light('AREA', H + Vector((-25, 10, 20)), 2500, (1, 0.55, 0.3), 14, target=TOPH)
camera("camH", [(tH0, H + Vector((-6, -20, 17)), TOPH + Vector((-2, 0, 1.5))),
                (tgav, H + Vector((-2, -16, 15.5)), TOPH + Vector((0, 0, 1.5))),
                (tH1, H + Vector((-1, -15, 15)), TOPH + Vector((0, 0, 1.5)))], 30, 4.5, None, tH0)

# =========================================================== I: check your jar (cta)
I = Vector((1300, 0, 0)); tI0 = S("cta") - 0.05; TEND = T["_total"]
box("floorI", (200, 200, 0.4), I + Vector((0, 0, -0.2)), concrete)
box("tableI", (80, 50, 2), I + Vector((0, 0, 18)), wood, bevel=0.4)
box("wallI", (200, 1, 120), I + Vector((0, 40, 50)), solid("walli", (0.55, 0.52, 0.47), 0.85))
box("window", (30, 0.4, 36), I + Vector((-22, 39.3, 46)), solid("win", (1, 0.95, 0.85), emit=6))
TOPI = I + Vector((0, 4, 19))
jar(TOPI, 5.5, 16, 0.75, [ME_W, ME_WB, ME_A, ME_B], 820)
for k, td in enumerate([27.55, 27.95, 28.4]):
    tgt = TOPI + Vector((random.uniform(-2, 2), random.uniform(-2, 2), 12.2 + k * 0.17))
    o = coin(tgt, (0, 0, 0), ME_A if k != 1 else ME_B)
    key(o, "location", td - 0.5, tgt + Vector((0, 0, 14))); key(o, "rotation_euler", td - 0.5, Vector((random.uniform(2, 6), random.uniform(1, 3), 0)))
    key(o, "location", td, tgt); key(o, "rotation_euler", td, Vector(rnd_rot(0.4))); vis(o, td - 0.52)
light('AREA', I + Vector((-22, 30, 46)), 30000, (1, 0.85, 0.65), 30, target=TOPI + Vector((0, 0, 6)))
light('AREA', I + Vector((25, -30, 30)), 6000, (0.6, 0.72, 1.0), 25, target=TOPI + Vector((0, 0, 6)))
camera("camI", [(tI0, I + Vector((6, -36, 30)), TOPI + Vector((0, 0, 8))),
                (TEND, I + Vector((3, -25, 26)), TOPI + Vector((0, 0, 9)))], 50, 5.0, None, tI0)

# ---------------- render settings
sc.camera = CAMS[0]
r = sc.render; r.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 16; sc.cycles.use_denoising = True; sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 3; sc.cycles.transmission_bounces = 6; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
r.resolution_x = 1080; r.resolution_y = 1920; r.resolution_percentage = 50; r.use_motion_blur = True; r.motion_blur_shutter = 0.5
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = 0.0
r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
cuts = sorted(set(m.frame for m in sc.timeline_markers if m.frame > 0))
open("/home/claude/p1/cuts.txt", "w").write(" ".join(str(c) for c in cuts))
bpy.ops.wm.save_as_mainfile(filepath="/home/claude/p1/shot.blend"); print("SHOT SAVED cuts", cuts, "objects", len(bpy.data.objects))
