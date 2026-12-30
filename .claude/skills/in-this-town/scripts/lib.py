"""Blocky character + set library for In This Town reels (Blender 4.2+/5.x, EEVEE)."""
import bpy, math, os, random
from mathutils import Vector

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "ArchivoBlack-Regular.ttf")
_mats = {}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()


def mat(name, color, rough=0.6, emit=0.0, metal=0.0):
    key = (name, tuple(color), emit)
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = emit
    _mats[key] = m
    return m


def box(name, size, loc, material, parent=None, bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        mod = o.modifiers.new("bev", "BEVEL")
        mod.width = bevel
        mod.segments = 3
    o.data.materials.append(material)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        bpy.context.view_layer.update()
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o


def empty(name, loc, parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.location = loc
    if parent:
        o.parent = parent
    return o


def text(name, body, loc, size, color, emit=4.0, parent=None):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.size = size
    cu.extrude = 0.02
    if os.path.exists(FONT):
        cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (math.radians(90), 0, 0)
    o.data.materials.append(mat(name + "_m", color, emit=emit))
    if parent:
        o.parent = parent
    return o


SKIN = (1.0, 0.78, 0.25)  # classic toy yellow


def character(name, loc, shirt, pants, skin=SKIN, expr="smile", rot_z=0.0, hair=None):
    """Returns dict of parts. Origin at feet. Height ~2.0 units. Faces -Y."""
    root = empty(name, loc)
    P = {"root": root}
    ms, mp, mk = mat(name + "_shirt", shirt), mat(name + "_pants", pants), mat(name + "_skin", skin, 0.5)
    dark = mat("face_dark", (0.03, 0.03, 0.03), 0.4)
    for side, x in (("L", -0.16), ("R", 0.16)):
        hip = empty(f"{name}_hip{side}", (x, 0, 0.8), root)
        box(f"{name}_leg{side}", (0.3, 0.3, 0.8), (loc[0] + x, loc[1], loc[2] + 0.4), mp, hip)
        P["hip" + side] = hip
    torso = box(f"{name}_torso", (0.64, 0.34, 0.66), (loc[0], loc[1], loc[2] + 1.13), ms, root)
    P["torso"] = torso
    for side, x in (("L", -0.47), ("R", 0.47)):
        sh = empty(f"{name}_sh{side}", (x, 0, 1.42), root)
        box(f"{name}_arm{side}", (0.28, 0.3, 0.66), (loc[0] + x, loc[1], loc[2] + 1.11), mk, sh)
        P["sh" + side] = sh
    neck = empty(f"{name}_neck", (0, 0, 1.46), root)
    P["neck"] = neck
    hz = loc[2] + 1.72
    head = box(f"{name}_head", (0.52, 0.5, 0.52), (loc[0], loc[1], hz), mk, neck, bevel=0.09)
    P["head"] = head
    fy = loc[1] - 0.26
    for x in (-0.1, 0.1):  # eyes
        box(f"{name}_eye", (0.06, 0.02, 0.1), (loc[0] + x, fy, hz + 0.06), dark, head, bevel=0.01)
    if expr == "smile":
        box(f"{name}_mouth", (0.18, 0.02, 0.035), (loc[0], fy, hz - 0.1), dark, head, bevel=0.01)
        for x in (-0.1, 0.1):
            box(f"{name}_mc", (0.035, 0.02, 0.05), (loc[0] + x, fy, hz - 0.075), dark, head, bevel=0.005)
    elif expr == "worried":
        box(f"{name}_mouth", (0.1, 0.02, 0.06), (loc[0], fy, hz - 0.11), dark, head, bevel=0.01)
        for x, dz in ((-0.13, 0.0), (-0.07, 0.025), (0.07, 0.025), (0.13, 0.0)):
            box(f"{name}_brow", (0.065, 0.02, 0.025), (loc[0] + x, fy, hz + 0.15 + dz), dark, head, bevel=0.005)
    else:  # blank / shocked
        box(f"{name}_mouth", (0.09, 0.02, 0.09), (loc[0], fy, hz - 0.11), dark, head, bevel=0.02)
    if hair:
        box(f"{name}_hair", (0.56, 0.54, 0.14), (loc[0], loc[1] + 0.01, hz + 0.27), mat(name + "_hair", hair), head, bevel=0.05)
    root.rotation_euler.z = rot_z
    return P


def walk(P, f0, f1, speed=1.0, swing=28):
    """Arm/leg swing cycle in place (root moves separately)."""
    for f in range(f0, f1 + 1, 4):
        a = math.radians(swing) * math.sin((f - f0) * 0.28 * speed)
        for k, s in (("hipL", 1), ("hipR", -1), ("shL", -1), ("shR", 1)):
            P[k].rotation_euler.x = a * s
            P[k].keyframe_insert("rotation_euler", frame=f)


def idle(P, f0, f1, seed=0):
    rnd = random.Random(seed)
    ph = rnd.random() * 6
    for f in range(f0, f1 + 1, 6):
        P["neck"].rotation_euler.z = math.radians(4) * math.sin(f * 0.07 + ph)
        P["neck"].keyframe_insert("rotation_euler", frame=f)
        P["shL"].rotation_euler.x = math.radians(3) * math.sin(f * 0.09 + ph)
        P["shL"].keyframe_insert("rotation_euler", frame=f)


def street(night=0.0):
    """Suburban street along X. Sidewalk at y=0..2, road y=2..8, houses behind at y<-1."""
    box("road", (60, 7, 0.1), (0, 5, -0.05), mat("road", (0.12, 0.12, 0.13), 0.9), bevel=0)
    for y in (5,):
        for x in range(-28, 30, 4):
            box("lane", (1.6, 0.18, 0.02), (x, y, 0.01), mat("lane", (0.9, 0.85, 0.5), 0.6), bevel=0)
    box("walk", (60, 3.4, 0.2), (0, 0, 0.0), mat("walk", (0.62, 0.6, 0.57), 0.85), bevel=0.02)
    box("grass", (60, 10, 0.1), (0, -6.6, -0.03), mat("grass", (0.25, 0.55, 0.2), 0.9), bevel=0)
    cols = [(0.85, 0.35, 0.3), (0.35, 0.55, 0.85), (0.95, 0.8, 0.45), (0.5, 0.75, 0.55), (0.8, 0.55, 0.8)]
    win = mat("win", (0.75, 0.3, 0.06), 0.4, emit=0.15 + night)
    roof = mat("roof", (0.35, 0.18, 0.15), 0.8)
    for i, x in enumerate(range(-20, 24, 8)):
        c = cols[i % len(cols)]
        h = 4.5 + (i % 3) * 0.8
        box(f"house{i}", (6, 5, h), (x, -7, h / 2), mat(f"wall{i}", c, 0.85), bevel=0.05)
        box(f"roof{i}", (6.6, 5.6, 0.5), (x, -7, h + 0.25), roof, bevel=0.05)
        box(f"door{i}", (1.1, 0.1, 2.4), (x, -4.47, 1.2), mat("door", (0.3, 0.18, 0.1), 0.6), bevel=0.02)
        for wx in (-1.8, 1.8):
            box(f"w{i}", (1.2, 0.1, 1.1), (x + wx, -4.47, h - 1.5), win, bevel=0.02)
    for x in range(-24, 26, 10):  # lamp posts
        box("pole", (0.14, 0.14, 4.2), (x, 1.4, 2.1), mat("pole", (0.15, 0.15, 0.17), 0.4, metal=0.6), bevel=0.02)
        box("lamp", (0.5, 0.5, 0.25), (x, 1.4, 4.25), mat("lamp", (1, 0.85, 0.6), 0.3, emit=3 + 15 * night), bevel=0.03)
        if night:
            bpy.ops.object.light_add(type="POINT", location=(x, 1.4, 3.9))
            l = bpy.context.object
            l.data.energy = 600 * night
            l.data.color = (1, 0.8, 0.55)
    for x in range(-26, 28, 7):  # blocky trees
        box("trunk", (0.35, 0.35, 1.6), (x + 3.5, -2.4, 0.8), mat("trunk", (0.35, 0.22, 0.12), 0.9), bevel=0.02)
        box("leaves", (1.8, 1.8, 1.8), (x + 3.5, -2.4, 2.3), mat("leaf", (0.2, 0.5, 0.2), 0.9), bevel=0.1)


def world(color, strength=1.0):
    w = bpy.data.worlds.new("W")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (*color, 1)
    bg.inputs[1].default_value = strength


def sun(rot, energy, color):
    bpy.ops.object.light_add(type="SUN", rotation=[math.radians(a) for a in rot])
    s = bpy.context.object
    s.data.energy = energy
    s.data.color = color
    s.data.angle = math.radians(3)
    return s


def area(loc, target, energy, color, size=3):
    bpy.ops.object.light_add(type="AREA", location=loc)
    l = bpy.context.object
    l.data.energy = energy
    l.data.color = color
    l.data.size = size
    look(l, target)
    return l


def look(o, target):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def camera(f0, f1, loc0, loc1, target0, target1=None, lens=35):
    bpy.ops.object.camera_add(location=loc0)
    c = bpy.context.object
    c.data.lens = lens
    bpy.context.scene.camera = c
    target1 = target1 or target0
    for f, l, t in ((f0, loc0, target0), (f1, loc1, target1)):
        c.location = l
        look(c, t)
        c.keyframe_insert("location", frame=f)
        c.keyframe_insert("rotation_euler", frame=f)
    return c


def setup(frames, out_dir, pct=100, samples=24):
    sc = bpy.context.scene
    for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            sc.render.engine = eng
            break
        except TypeError:
            pass
    try:
        sc.eevee.taa_render_samples = samples
    except AttributeError:
        pass
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = pct
    sc.render.fps = 30
    sc.frame_start, sc.frame_end = 1, frames
    sc.render.image_settings.file_format = "JPEG"
    sc.render.image_settings.quality = 95
    sc.render.filepath = os.path.join(out_dir, "f_")
    try:
        sc.view_settings.view_transform = "Standard"
        sc.view_settings.exposure = -0.35
    except TypeError:
        pass


def linear(o):
    """Constant-speed keys (walks, camera drifts). Works on the old and the Blender 5 animation API."""
    act = o.animation_data.action
    curves = getattr(act, "fcurves", None)
    if curves is None:
        curves = [fc for l in act.layers for st in l.strips for bag in st.channelbags for fc in bag.fcurves]
    for fc in curves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
