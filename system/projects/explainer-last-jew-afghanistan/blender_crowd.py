# The vanishing crowd (SCRIPT.md B-B): Afghanistan's Jews 1948 5,000+ -> 1969 ~300 -> 1996 10 -> 2005 ONE.
# 400 clay figures on the dark radial-grid studio floor (studio.py look). Each stage removes figures (they sink and shrink);
# the last one turns gold. Camera pushes in slowly. 4 stages x 3 s = 12 s. Years/numbers are added as titles in HTML.
# blender.exe -b -P blender_crowd.py -- <out_dir> [res=100] [still]
import bpy, sys, math, random
argv = sys.argv[sys.argv.index("--") + 1:]
OUT = argv[0]; RES = int(argv[1]) if len(argv) > 1 else 100; STILL = len(argv) > 2
FPS, N = 30, 360
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in eng else "BLENDER_EEVEE"
try: sc.eevee.taa_render_samples = 24
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, RES
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, N
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = OUT.rstrip("/\\") + "/f_"


def mat(name, rgb, rough=0.55, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m


w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.012, 0.014, 0.018, 1)
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(mat("floor", (0.03, 0.035, 0.04), 0.9))
GRID = mat("grid", (0.30, 0.32, 0.35), 0.8, emit=0.12)
for r in (3, 6, 9, 12, 15, 18):
    bpy.ops.curve.primitive_bezier_circle_add(radius=r, location=(0, 0, 0.003)); c = bpy.context.object; c.data.bevel_depth = 0.008; c.data.materials.append(GRID)

CLAY, GOLD = mat("clay", (0.62, 0.64, 0.66)), mat("gold", (1.0, 0.62, 0.05), 0.35, emit=5.0)
# one figure mesh (body capsule + head sphere), instanced
bpy.ops.mesh.primitive_cylinder_add(radius=0.22, depth=0.9, location=(0, 0, 0.45), vertices=16); body = bpy.context.object
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0, 0, 1.08), segments=16, ring_count=8); head = bpy.context.object
body.select_set(True); head.select_set(True); bpy.context.view_layer.objects.active = body; bpy.ops.object.join()
proto = bpy.context.object; proto.data.materials.append(CLAY); bpy.ops.object.shade_smooth()
proto.location = (0, 0, -50)

pts = []
while len(pts) < 400:
    r, a = 16 * math.sqrt(random.random()), random.random() * 2 * math.pi
    p = (r * math.cos(a), r * math.sin(a))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.55 for q in pts):
        pts.append(p)
pts.sort(key=lambda p: p[0] ** 2 + p[1] ** 2)          # the centre one survives longest
KEEP = {1: 400, 2: 24, 3: 10, 4: 1}                     # figures still standing in stages 1..4 (1969 ~300 of 5,000 -> 24 of 400)
STAGE_F = {2: 90, 3: 180, 4: 270}
for i, (x, y) in enumerate(pts):
    o = bpy.data.objects.new("p%d" % i, proto.data); sc.collection.objects.link(o); o.location = (x, y, 0)
    o.rotation_euler.z = random.random() * 6.28
    gone = next((s for s in (2, 3, 4) if i >= KEEP[s]), None)
    if gone:
        f = STAGE_F[gone] + random.randint(0, 18)
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=f); o.keyframe_insert("location", frame=f)
        o.scale = (0.01, 0.01, 0.01); o.location.z = -1.2; o.keyframe_insert("scale", frame=f + 12); o.keyframe_insert("location", frame=f + 12)
    if i == 0:
        o.data = proto.data.copy(); o.data.materials[0] = GOLD

def light(kind, energy, loc, rot, size=6, color=(1, 1, 1)):
    L = bpy.data.lights.new(kind + str(energy), kind); L.energy = energy; L.color = color
    if kind == "AREA": L.size = size
    ob = bpy.data.objects.new(L.name, L); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = [math.radians(v) for v in rot]
light("AREA", 2500, (8, -10, 14), (45, 0, 35), 10)
light("AREA", 1200, (-10, 10, 8), (-60, 0, 210), 8, (0.75, 0.85, 1.0))

cam = bpy.data.cameras.new("cam"); cam.lens = 35
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
for f, cl, tl in ((1, (0, -30, 22), (0, 0, 0)), (270, (0, -16, 10), (0, 0, 0.5)), (N, (0, -6, 3.2), (0, 0, 0.8))):
    co.location = cl; tgt.location = tl; co.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f)

if STILL:
    for f in (45, 135, 225, 330):
        sc.frame_set(f); sc.render.filepath = OUT.rstrip("/\\") + "/still_%d.png" % f; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
print("CROWD RENDERED")
