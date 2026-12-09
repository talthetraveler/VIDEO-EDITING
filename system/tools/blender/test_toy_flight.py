# Blender proof render, 2026-11-24: the "toy 3D" story look (Marshall G Entebbe reference), built from primitives only.
# Night sea, moon, four low-poly cargo planes flying in formation, slow camera push. 9:16, Eevee, PNG frames.
# Run:  blender -b -P system/tools/blender/test_toy_flight.py -- <out_dir> [frames]
import bpy, sys, math

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "//toy_flight/"
FRAMES = int(argv[1]) if len(argv) > 1 else 90

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 50
sc.render.fps = 30
sc.frame_start, sc.frame_end = 1, FRAMES
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT.rstrip("/\\") + "/f_"

def mat(name, rgb, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = 0.8
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m

def box(name, loc, scale, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = scale; o.data.materials.append(m); return o

# world: deep night blue
w = bpy.data.worlds.new("night"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.04, 0.12, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0

sea, hull, wing, moonm = mat("sea", (0.03, 0.10, 0.30)), mat("hull", (0.35, 0.38, 0.30)), mat("wing", (0.28, 0.30, 0.24)), mat("moon", (1, 0.97, 0.85), emit=6)
bpy.ops.mesh.primitive_plane_add(size=400, location=(0, 0, 0)); bpy.context.object.data.materials.append(sea)
bpy.ops.mesh.primitive_uv_sphere_add(radius=3, location=(18, 90, 30)); bpy.context.object.data.materials.append(moonm)

def plane(name, loc):
    root = bpy.data.objects.new(name, None); sc.collection.objects.link(root); root.location = loc
    parts = [box(name + "_body", (0, 0, 0), (0.6, 4.0, 0.6), hull),
             box(name + "_wing", (0, 0.4, 0.45), (6.0, 0.9, 0.08), wing),
             box(name + "_tail", (0, -3.7, 1.0), (0.08, 0.6, 0.9), wing),
             box(name + "_stab", (0, -3.7, 0.4), (2.0, 0.45, 0.06), wing)]
    for x in (-2.6, -1.3, 1.3, 2.6):
        parts.append(box(name + "_eng", (x, 0.9, 0.3), (0.25, 0.7, 0.25), hull))
    for p in parts: p.parent = root
    return root

planes = [plane("P%d" % i, l) for i, l in enumerate([(0, 0, 6), (-9, -9, 6.5), (9, -9, 6.5), (0, -18, 7)])]
for p in planes:                       # fly forward along +Y, a slight bob
    p.keyframe_insert("location", frame=1)
    p.location.y += 30; p.location.z += 0.4
    p.keyframe_insert("location", frame=FRAMES)
    p.location.y -= 30; p.location.z -= 0.4

sun = bpy.data.lights.new("moonlight", "SUN"); sun.energy = 2.5; sun.color = (0.75, 0.82, 1.0)
so = bpy.data.objects.new("moonlight", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), 0, math.radians(30))

cam = bpy.data.cameras.new("cam"); cam.lens = 35
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt); tgt.location = (0, 0, 6)
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
co.location = (14, -40, 14); co.keyframe_insert("location", frame=1)
tgt.keyframe_insert("location", frame=1)
co.location = (8, -6, 11); co.keyframe_insert("location", frame=FRAMES)
tgt.location = (0, 30, 6); tgt.keyframe_insert("location", frame=FRAMES)

bpy.ops.render.render(animation=True)
print("RENDERED", FRAMES, "frames ->", OUT)
