# Blender STUDIO kit (2026-11-24): the LEGATUS "Drakon" explainer look, measured in assets/references/ai-stories-2026-11-24.
# Grey clay object, dark studio, radial wire grid floor, soft key light, slow camera orbit or push. Text/labels are added
# afterwards in HyperFrames (engine.py), never inside Blender.
#
# Run:  blender.exe -b -P system/tools/blender/studio.py -- <object> <out_dir> [seconds=4] [move=orbit|push|rise] [res=100]
# Objects: pill, usb, drip, phone, bandage, boat, plane, synagogue, milkbottle, globe
# Output: <out_dir>/f_0001.png ... at 1080x1920 (res % of that); encode with ffmpeg afterwards.
import bpy, bmesh, sys, math
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OBJ = argv[0] if argv else "pill"
OUT = argv[1] if len(argv) > 1 else "//studio_out"
SECS = float(argv[2]) if len(argv) > 2 else 4.0
MOVE = argv[3] if len(argv) > 3 else "orbit"
RES = int(argv[4]) if len(argv) > 4 else 100
FPS = 30
N = int(round(SECS * FPS))

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in eng else "BLENDER_EEVEE"
try:
    sc.eevee.taa_render_samples = 32
except Exception:
    pass
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, RES
sc.render.fps = FPS
sc.frame_start, sc.frame_end = 1, N
sc.render.image_settings.file_format = "PNG"
sc.render.filepath = OUT.rstrip("/\\") + "/f_"
sc.view_settings.view_transform = "AgX" if "AgX" in [v.identifier for v in bpy.types.ColorManagedViewSettings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
sc.view_settings.look = "None"


# ---------- materials ----------
def mat(name, rgb, rough=0.55, metal=0.0, emit=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = emit
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            m.blend_method = "BLEND"
    return m

CLAY = mat("clay", (0.62, 0.64, 0.66), 0.5)
CLAY_D = mat("clay_dark", (0.20, 0.21, 0.23), 0.45)
GOLD = mat("gold", (0.98, 0.80, 0.16), 0.35, 0.0, emit=0.6)
GLOW = mat("glow", (0.55, 0.85, 1.0), 0.2, emit=3.0)
WATER = mat("water", (0.35, 0.65, 0.95), 0.05, 0.0, emit=0.4, alpha=0.75)
GLASS = mat("glass", (0.85, 0.92, 1.0), 0.05, 0.0, alpha=0.35)
GRID = mat("grid", (0.30, 0.32, 0.35), 0.8, emit=0.12)


def finish(o, m=CLAY, bevel=0.0, smooth=True, sub=0):
    o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new("bv", "BEVEL"); bv.width = bevel; bv.segments = 3
    if sub:
        sd = o.modifiers.new("sd", "SUBSURF"); sd.levels = sd.render_levels = sub
    if smooth:
        try:
            bpy.ops.object.shade_smooth()
        except Exception:
            pass
    return o


def add(kind, **kw):
    getattr(bpy.ops.mesh, "primitive_" + kind + "_add")(**kw)
    return bpy.context.object


def group(name, parts, loc=(0, 0, 0)):
    root = bpy.data.objects.new(name, None); sc.collection.objects.link(root); root.location = loc
    for p in parts:
        p.parent = root
    return root


# ---------- studio: dark gradient world, radial wire grid floor, soft key + rim ----------
w = bpy.data.worlds.new("studio"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.012, 0.014, 0.018, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0

floor = add("plane", size=60, location=(0, 0, 0)); finish(floor, mat("floor", (0.03, 0.035, 0.04), 0.9), smooth=False)
for r in (1.5, 3, 4.5, 6, 7.5, 9, 10.5, 12):                       # rings
    bpy.ops.curve.primitive_bezier_circle_add(radius=r, location=(0, 0, 0.002))
    c = bpy.context.object; c.data.bevel_depth = 0.003; c.data.materials.append(GRID)
for k in range(24):                                                  # spokes
    a = k * math.pi / 12
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0.002))
    c = bpy.context.object; sp = c.data.splines[0].bezier_points
    sp[0].co = Vector((0, 0, 0)); sp[1].co = Vector((12 * math.cos(a), 12 * math.sin(a), 0))
    for p in sp:
        p.handle_left_type = p.handle_right_type = "VECTOR"
    c.data.bevel_depth = 0.003; c.data.materials.append(GRID)


def light(name, kind, energy, loc, rot, size=4, color=(1, 1, 1)):
    L = bpy.data.lights.new(name, kind); L.energy = energy; L.color = color
    if kind == "AREA":
        L.size = size
    o = bpy.data.objects.new(name, L); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = [math.radians(v) for v in rot]
    return o

light("key", "AREA", 900, (4, -5, 7), (50, 0, 35), 5)
light("rim", "AREA", 700, (-5, 5, 4), (-60, 0, 210), 4, (0.75, 0.85, 1.0))
light("fill", "AREA", 150, (-6, -4, 2), (75, 0, -50), 6)


# ---------- the object library ----------
def obj_pill():
    a = add("cylinder", radius=0.55, depth=1.6, location=(0, 0, 0), vertices=64); finish(a, CLAY)
    b = add("uv_sphere", radius=0.55, location=(0, 0, 0.8), segments=64, ring_count=32); finish(b, CLAY)
    c = add("uv_sphere", radius=0.55, location=(0, 0, -0.8), segments=64, ring_count=32); finish(c, GOLD)
    d = add("cylinder", radius=0.552, depth=0.8, location=(0, 0, -0.4), vertices=64); finish(d, GOLD)
    lens = add("uv_sphere", radius=0.3, location=(0, 0, 1.18), segments=48, ring_count=24); finish(lens, GLOW)
    g = group("pill", [a, b, c, d, lens], (0, 0, 1.6)); g.rotation_euler = (math.radians(70), 0, math.radians(20)); return g, 3.0


def obj_usb():
    body = add("cube", location=(0, 0, 0)); body.scale = (0.45, 1.6, 0.18); finish(body, CLAY_D, 0.06)
    plug = add("cube", location=(0, 1.95, 0)); plug.scale = (0.33, 0.42, 0.11); finish(plug, mat("steel", (0.8, 0.8, 0.82), 0.25, 1.0), 0.02)
    led = add("cube", location=(0.2, -1.2, 0.18)); led.scale = (0.05, 0.12, 0.02); finish(led, GLOW)
    g = group("usb", [body, plug, led], (0, 0, 1.2)); g.rotation_euler = (0, math.radians(-12), math.radians(30)); return g, 3.2


def obj_drip():
    parts = []
    pipe = add("cylinder", radius=0.12, depth=10, location=(0, 0, 0.3), vertices=32); pipe.rotation_euler = (0, math.radians(90), 0); finish(pipe, CLAY_D); parts.append(pipe)
    for x in (-3.6, -1.2, 1.2, 3.6):
        e = add("cylinder", radius=0.16, depth=0.22, location=(x, 0, 0.3), vertices=24); e.rotation_euler = (0, math.radians(90), 0); finish(e, GOLD); parts.append(e)
        dr = add("uv_sphere", radius=0.09, location=(x, 0, 0.08)); finish(dr, WATER); parts.append(dr)
        dr.keyframe_insert("location", frame=1); dr.location.z = -0.0; dr.keyframe_insert("location", frame=N)
        for k in range(3):                                              # seedlings
            s = add("cone", radius1=0.12, depth=0.5, location=(x + (k - 1) * 0.35, 0.45, 0.25), vertices=12); finish(s, mat("leaf", (0.25, 0.6, 0.3), 0.6)); parts.append(s)
    return group("drip", parts), 6.0


def obj_phone():
    b = add("cube"); b.scale = (0.75, 1.55, 0.08); finish(b, CLAY_D, 0.1)
    s = add("cube", location=(0, 0, 0.081)); s.scale = (0.68, 1.45, 0.005); finish(s, mat("screen", (0.15, 0.55, 0.95), 0.2, emit=1.5), 0.01)
    g = group("phone", [b, s], (0, 0, 1.6)); g.rotation_euler = (math.radians(65), 0, math.radians(15)); return g, 3.4


def obj_bandage():
    roll = add("cylinder", radius=0.7, depth=0.9, vertices=64); roll.rotation_euler = (math.radians(90), 0, 0); finish(roll, mat("cloth", (0.86, 0.84, 0.78), 0.9))
    pad = add("cube", location=(1.6, 0, -0.62)); pad.scale = (0.9, 0.45, 0.06); finish(pad, mat("pad", (0.92, 0.92, 0.9), 0.9), 0.03)
    bar = add("cube", location=(1.6, 0, -0.52)); bar.scale = (0.18, 0.5, 0.08); finish(bar, GOLD, 0.03)
    return group("bandage", [roll, pad, bar], (0, 0, 1.3)), 3.6


def obj_boat():
    bpy.ops.mesh.primitive_cube_add(); h = bpy.context.object; h.scale = (0.9, 3.0, 0.45)
    bm = bmesh.new(); bm.from_mesh(h.data)
    for v in bm.verts:                                                  # taper the bow, round the hull bottom
        if v.co.y > 0.5:
            v.co.x *= max(0.05, 1 - (v.co.y - 0.5) * 1.6)
        if v.co.z < 0:
            v.co.x *= 0.7
    bm.to_mesh(h.data); bm.free(); finish(h, CLAY, 0.05, sub=1)
    cab = add("cube", location=(0, -0.6, 0.75)); cab.scale = (0.6, 0.9, 0.35); finish(cab, CLAY_D, 0.05)
    sea = add("plane", size=40, location=(0, 0, 0.15)); finish(sea, mat("sea", (0.05, 0.18, 0.28), 0.15, alpha=0.85), smooth=False)
    return group("boat", [h, cab], (0, 0, 0.45)), 5.0


def obj_plane():
    parts = []
    f = add("cylinder", radius=0.45, depth=6, vertices=48); f.rotation_euler = (math.radians(90), 0, 0); finish(f, CLAY, 0.05); parts.append(f)
    n = add("uv_sphere", radius=0.45, location=(0, 3, 0)); n.scale = (1, 1.4, 1); finish(n, CLAY); parts.append(n)
    w_ = add("cube", location=(0, 0.4, 0.38)); w_.scale = (5.2, 0.55, 0.06); finish(w_, CLAY, 0.04); parts.append(w_)
    for x in (-3.2, -1.6, 1.6, 3.2):
        e = add("cylinder", radius=0.22, depth=0.9, location=(x, 0.9, 0.25), vertices=24); e.rotation_euler = (math.radians(90), 0, 0); finish(e, CLAY_D); parts.append(e)
    t = add("cube", location=(0, -2.8, 1.0)); t.scale = (0.06, 0.6, 0.8); finish(t, CLAY, 0.03); parts.append(t)
    s = add("cube", location=(0, -2.8, 0.35)); s.scale = (1.8, 0.4, 0.05); finish(s, CLAY, 0.03); parts.append(s)
    g = group("plane", parts, (0, 0, 2.2)); g.rotation_euler = (0, math.radians(-8), math.radians(25)); return g, 7.0


def obj_synagogue():
    parts = []
    base = add("cube", location=(0, 0, 1.0)); base.scale = (2.0, 1.4, 1.0); finish(base, CLAY, 0.03); parts.append(base)
    roof = add("cube", location=(0, 0, 2.05)); roof.scale = (2.1, 1.5, 0.06); finish(roof, CLAY_D, 0.02); parts.append(roof)
    door = add("cube", location=(0, -1.41, 0.6)); door.scale = (0.35, 0.02, 0.6); finish(door, CLAY_D); parts.append(door)
    for x in (-1.3, -0.65, 0.65, 1.3):
        win = add("cube", location=(x, -1.41, 1.3)); win.scale = (0.18, 0.02, 0.3); finish(win, GLOW); parts.append(win)
    star = add("cylinder", radius=0.32, depth=0.04, location=(0, -1.43, 1.65), vertices=6); star.rotation_euler = (math.radians(90), 0, 0); finish(star, GOLD); parts.append(star)
    return group("synagogue", parts), 6.0


def obj_milkbottle():
    parts = []
    for i, x in enumerate((-1.1, 0, 1.1)):
        b = add("cylinder", radius=0.38, depth=1.4, location=(x, 0, 0.7), vertices=48); finish(b, GLASS); parts.append(b)
        m = add("cylinder", radius=0.35, depth=1.1, location=(x, 0, 0.58), vertices=48); finish(m, mat("milk", (0.96, 0.95, 0.9), 0.4)); parts.append(m)
        n = add("cylinder", radius=0.2, depth=0.4, location=(x, 0, 1.55), vertices=32); finish(n, GLASS); parts.append(n)
        c = add("cylinder", radius=0.22, depth=0.06, location=(x, 0, 1.76), vertices=32); finish(c, GOLD); parts.append(c)
    return group("milk", parts), 4.0


def obj_globe():
    g = add("uv_sphere", radius=1.5, location=(0, 0, 1.8), segments=64, ring_count=32); finish(g, CLAY)
    w2 = add("uv_sphere", radius=1.52, location=(0, 0, 1.8), segments=24, ring_count=12); finish(w2, GRID, smooth=False)
    w2.modifiers.new("wf", "WIREFRAME").thickness = 0.01
    root = group("globe", [g, w2]); root.keyframe_insert("rotation_euler", frame=1); root.rotation_euler.z = math.radians(60); root.keyframe_insert("rotation_euler", frame=N)
    return root, 4.0


target, R = {"pill": obj_pill, "usb": obj_usb, "drip": obj_drip, "phone": obj_phone, "bandage": obj_bandage, "boat": obj_boat,
             "plane": obj_plane, "synagogue": obj_synagogue, "milkbottle": obj_milkbottle, "globe": obj_globe}[OBJ]()

# ---------- camera: slow orbit / push / rise, always looking at the object ----------
cam = bpy.data.cameras.new("cam"); cam.lens = 42; cam.dof.use_dof = True; cam.dof.aperture_fstop = 4.0
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
tz = max(0.8, target.location.z); tgt.location = (0, 0, tz)
cam.dof.focus_object = tgt
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
D = R * 2.15
for f, t in ((1, 0.0), (N, 1.0)):
    if MOVE == "orbit":
        a = math.radians(-60 + 50 * t); d = D; h = tz + R * 0.55
    elif MOVE == "push":
        a = math.radians(-40); d = D * (1.15 - 0.35 * t); h = tz + R * (1.0 - 0.3 * t)
    else:                                                              # rise
        a = math.radians(-35 + 10 * t); d = D; h = tz + R * (0.2 + 1.2 * t)
    co.location = (d * math.sin(a), -d * math.cos(a), h)
    co.keyframe_insert("location", frame=f)
for fc in (co.animation_data.action.fcurves if hasattr(co.animation_data.action, "fcurves") else []):
    for kp in fc.keyframe_points:
        kp.interpolation = "BEZIER"

bpy.ops.render.render(animation=True)
print("STUDIO RENDERED", OBJ, N, "frames ->", OUT)
