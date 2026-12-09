# Red Sea Diving Resort: Blender scenes (SCRIPT.md B-A and B-C). Toy-diorama look (low-poly, Entebbe reference), labels added in HTML.
# blender.exe -b -P blender_resort.py -- <shot> <out_dir> [res=100]
#   shot: arrive (high 3/4 dolly-in, 4 s, golden hour) | row (arc along bungalows, 3 s) | shore (night, low dolly to the boat, 3 s)
#         | top (overhead drift, truck passing, 3 s) | planes (34 planes light up gold in sequence, 6 s)
import bpy, sys, math, random
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, OUT = argv[0], argv[1]
RES = int(argv[2]) if len(argv) > 2 else 100
SECS = {"arrive": 4.0, "row": 3.0, "shore": 3.0, "top": 3.0, "planes": 6.0}[SHOT]
FPS = 30; N = int(SECS * FPS)
random.seed(4)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in eng else "BLENDER_EEVEE"
try: sc.eevee.taa_render_samples = 32
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, RES
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, N
sc.render.image_settings.file_format = "PNG"; sc.render.filepath = OUT.rstrip("/\\") + "/f_"
NIGHT = SHOT == "shore"


def mat(name, rgb, rough=0.7, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m


def box(loc, scale, m, rot=(0, 0, 0), bevel=0.04):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object; o.scale = scale; o.data.materials.append(m)
    if bevel: bv = o.modifiers.new("b", "BEVEL"); bv.width = bevel; bv.segments = 2
    return o


def prism(loc, w, d, h, m):                 # a pitched roof
    bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=w * 0.62, depth=d, location=loc, rotation=(math.radians(90), 0, math.radians(90)))
    o = bpy.context.object; o.scale.z = 1; o.scale.y = h / (w * 0.62); o.data.materials.append(m); return o


w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.02, 0.04, 0.10, 1) if NIGHT else (0.25, 0.42, 0.7, 1)
bg.inputs["Strength"].default_value = 1.2 if NIGHT else 0.45
try:
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
except Exception:
    pass

SAND, SEA, WHITE, TERRA, WOOD, GREY = (mat("sand", (0.78, 0.66, 0.45)), mat("sea", (0.05, 0.42, 0.52), 0.15), mat("white", (0.92, 0.9, 0.85)),
                                       mat("terra", (0.72, 0.34, 0.2)), mat("wood", (0.45, 0.3, 0.18)), mat("grey", (0.45, 0.47, 0.5)))
GOLD = mat("gold", (1.0, 0.78, 0.2), 0.3, emit=4.0)

if SHOT != "planes":
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -4, 0)); g = bpy.context.object; g.scale = (60, 34, 1); g.data.materials.append(SAND)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 28, -0.15)); s = bpy.context.object; s.scale = (120, 40, 1); s.data.materials.append(SEA)
    for i in range(8):                                    # bungalows, front row
        x = -14 + i * 4
        box((x, 4, 1.2), (1.5, 1.5, 1.2), WHITE); prism((x, 4, 2.9), 3.4, 3.4, 1.1, TERRA)
    for i in range(7):                                    # back row
        x = -12 + i * 4
        box((x, -3, 1.2), (1.5, 1.5, 1.2), WHITE); prism((x, -3, 2.9), 3.4, 3.4, 1.1, TERRA)
    box((18, 2, 1.4), (4, 2, 1.4), WHITE); prism((18, 2, 3.3), 8.4, 4.4, 1.2, TERRA)     # dive centre
    bpy.ops.mesh.primitive_cylinder_add(radius=3.2, depth=0.4, location=(-20, 8, 0.2)); bpy.context.object.data.materials.append(WOOD)     # bar terrace
    for k in range(6):
        a = k * math.pi / 3
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.35, location=(-20 + 2.2 * math.cos(a), 8 + 2.2 * math.sin(a), 0.9)); bpy.context.object.data.materials.append(mat("guest%d" % k, (random.random(), 0.5, 0.6)))
    for k in range(14):                                   # palms: trunk + flattened crown
        x, y = random.uniform(-26, 26), random.uniform(-9, 9)
        if abs(y - 4) < 2 or abs(y + 3) < 2: y += 2.5
        bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=4, location=(x, y, 2)); bpy.context.object.data.materials.append(WOOD)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1.4, location=(x, y, 4.2)); c = bpy.context.object; c.scale.z = 0.35; c.data.materials.append(mat("leaf", (0.2, 0.45, 0.18)))
    box((0, -12, 0.02), (40, 1.4, 0.02), mat("road", (0.6, 0.5, 0.35)), bevel=0)                                   # the road
    truck = [box((0, 0, 0), (1.0, 2.2, 0.9), mat("canvas", (0.4, 0.42, 0.3))), box((0, 2.6, -0.2), (1.0, 0.8, 0.7), GREY)]
    tr = bpy.data.objects.new("truck", None); sc.collection.objects.link(tr)
    for p in truck: p.parent = tr
    tr.rotation_euler.z = math.radians(-90); tr.location = (-34, -12, 1.2)
    tr.keyframe_insert("location", frame=1); tr.location.x = 34 if SHOT == "top" else -20; tr.keyframe_insert("location", frame=N)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.35, location=(-4, 13, 0.2)); b_ = bpy.context.object; b_.scale.y = 1.8; b_.data.materials.append(mat("boat", (0.85, 0.35, 0.1)))
    box((6, 40, 1.5), (3, 12, 1.5), GREY); box((6, 38, 4), (2, 3, 1.2), WHITE)                                  # the ship offshore
    if NIGHT:
        for x in (4.5, 7.5):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(x, 36, 3.2)); bpy.context.object.data.materials.append(GOLD)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(-4, 11, 2)); bpy.context.object.data.materials.append(GOLD)
else:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0)); g = bpy.context.object; g.scale = (80, 80, 1); g.data.materials.append(mat("tarmac", (0.08, 0.085, 0.1)))
    for k in range(34):                                   # 2 rows of 17 planes; each turns gold in turn
        x, y = -28 + (k % 9) * 7, -12 + (k // 9) * 9
        m = mat("pl%d" % k, (0.75, 0.77, 0.8), 0.5)
        for part in (box((x, y, 1), (0.45, 2.6, 0.45), m), box((x, y + 0.3, 1.2), (2.4, 0.5, 0.06), m), box((x, y - 2.3, 1.8), (0.06, 0.35, 0.6), m)):
            pass
        bsdf = m.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Emission Color"].default_value = (1.0, 0.78, 0.2, 1)
        f_on = int(1 + (k / 33) * (N - 30))
        bsdf.inputs["Emission Strength"].default_value = 0.0; bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=f_on - 1)
        bsdf.inputs["Emission Strength"].default_value = 3.0; bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=f_on + 3)

sun = bpy.data.lights.new("sun", "SUN")
sun.energy = 0.8 if NIGHT else (2.5 if SHOT == "planes" else 4.5); sun.color = (0.6, 0.7, 1.0) if NIGHT or SHOT == "planes" else (1.0, 0.82, 0.6)
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(55 if not NIGHT else 40), 0, math.radians(-40))

cam = bpy.data.cameras.new("cam"); cam.lens = 32
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
MOVES = {"arrive": [((-30, -40, 32), (0, 2, 0)), ((-18, -26, 20), (0, 2, 1))],
         "row":    [((-24, -22, 11), (-10, 2, 1)), ((6, -22, 11), (10, 2, 1))],
         "shore":  [((-4, -2, 6), (-4, 14, 0.5)), ((-2, 6, 3.5), (3, 34, 1.5))],
         "top":    [((-6, -10, 46), (0, -2, 0)), ((6, -8, 46), (4, -2, 0))],
         "planes": [((-22, -30, 34), (-16, 0, 0)), ((4, -26, 52), (0, 2, 0))]}[SHOT]
for f, (cl, tl) in ((1, MOVES[0]), (N, MOVES[1])):
    co.location = cl; tgt.location = tl; co.keyframe_insert("location", frame=f); tgt.keyframe_insert("location", frame=f)

if len(argv) > 3 and argv[3] == "still":
    sc.frame_set(N // 2); sc.render.filepath = OUT.rstrip("/\\") + "/still.png"; bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
print("RESORT RENDERED", SHOT, N)
