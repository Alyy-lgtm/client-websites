"""Shots for this episode. make.py runs this inside Blender, once per shot.
N = frames in this shot. at(word number) = the frame where that word is spoken."""
import bpy, sys, json, math, random
job_file, lib_dir = sys.argv[sys.argv.index("--") + 1:][:2]
sys.path.insert(0, lib_dir)
import lib
from lib import character, text, street, world, sun, area, camera, setup, walk, idle, linear

J = json.load(open(job_file))
SHOT, N = J["shot"], J["frames"]
at = lambda word: J["words"][word]
PI = math.pi
WHITE, RED = (1, 1, 1), (1, 0.06, 0.04)
lib.reset()


def number(body, x, y, z, color=WHITE, size=0.42, emit=5):
    t = text("num_" + body, body, (x, y, z), size, color, emit)
    t.rotation_euler = (math.radians(90), 0, PI)  # face the camera on +Y
    t.visible_shadow = False
    o = text("edge_" + body, body, (0, 0, -0.05), size, (0.01, 0.01, 0.02), 0, parent=t)  # dark outline
    o.rotation_euler = (0, 0, 0)
    o.data.offset = size * 0.05
    o.visible_shadow = False
    return t


def dusk():
    world((0.32, 0.36, 0.62), 0.7)
    sun((72, 0, 130), 3.2, (1, 0.72, 0.48))
    street(night=0.35)


HERO = dict(shirt=(0.15, 0.45, 0.9), pants=(0.15, 0.17, 0.25), hair=(0.18, 0.1, 0.05))

if SHOT == "s1":  # wide street, everyone has a number
    dusk()
    a = character("a", (-1.2, 0.5, 0.1), (0.9, 0.3, 0.3), (0.2, 0.2, 0.3), rot_z=PI, hair=(0.1, 0.1, 0.1))
    b = character("b", (1.2, 0.5, 0.1), (0.4, 0.8, 0.4), (0.3, 0.2, 0.15), rot_z=PI, hair=(0.9, 0.7, 0.2))
    c = character("c", (0, 0.2, 0.1), (0.95, 0.75, 0.2), (0.25, 0.3, 0.5), rot_z=PI, hair=(0.4, 0.2, 0.1))
    idle(a, 1, N, 1); idle(b, 1, N, 2); idle(c, 1, N, 6)
    for f in range(1, N + 1, 5):  # the middle one waves
        c["shR"].rotation_euler.y = -2.85 + 0.2 * math.sin(f * 0.35)
        c["shR"].keyframe_insert("rotation_euler", frame=f)
    number("12,043", -1.2, 0.5, 2.5, size=0.3); number("5,210", 1.2, 0.5, 2.5, size=0.3); number("87", 0, 0.2, 2.75, size=0.42)
    area((3, 6, 4), (0, 0.5, 1.5), 250, (1, 0.85, 0.7), 4)
    camera(1, N, (0, 6.6, 1.5), (0, 6.2, 1.5), (0, 0.5, 1.45), lens=30)

elif SHOT == "s2":  # medium: 12,043 vs 2
    dusk()
    m = character("m", (-0.62, 0.5, 0.1), (0.4, 0.8, 0.4), (0.3, 0.2, 0.15), rot_z=PI, hair=(0.9, 0.7, 0.2))
    g = character("g", (0.62, 0.5, 0.1), (0.85, 0.4, 0.75), (0.25, 0.25, 0.35), rot_z=PI + 0.15, expr="worried", hair=(0.25, 0.12, 0.05))
    idle(m, 1, N, 3); idle(g, 1, N, 4)
    number("12,043", -0.62, 0.5, 2.48, size=0.3)
    two = number("2", 0.62, 0.5, 2.48, (1, 0.45, 0.05), size=0.4, emit=2.5)
    area((1.5, 4, 2.6), (0, 0.5, 1.6), 180, (1, 0.88, 0.75), 3)
    area((-3, -1, 3), (0, 0.5, 1.8), 200, (0.5, 0.6, 1), 2)  # rim
    camera(1, N, (0, 4.5, 1.6), (0, 4.2, 1.6), (0, 0.5, 1.6), lens=35)

elif SHOT == "s3":  # hero, 1 -> 0 on "zero" (word 23)
    world((0.5, 0.55, 0.75), 0.8)
    sun((60, 0, 150), 2.4, (1, 0.85, 0.65))
    street(night=0.0)
    h = character("h", (0, 0.5, 0.1), rot_z=PI, expr="worried", **HERO)
    idle(h, 1, N, 5)
    Z = at(23)
    one = number("1", 0, 0.5, 2.42, size=0.42)
    zero = number("0", 0, 0.5, 2.42, RED, size=0.5, emit=2.2)
    for o, show in [(x, (1, Z)) for x in (one, *one.children)] + [(x, (Z, N + 1)) for x in (zero, *zero.children)]:
        o.hide_render = True; o.keyframe_insert("hide_render", frame=1)
        o.hide_render = False; o.keyframe_insert("hide_render", frame=show[0])
        o.hide_render = True; o.keyframe_insert("hide_render", frame=show[1])
    for f, s in ((Z, 0.6), (Z + 3, 1.15), (Z + 6, 1.0)):  # pop
        zero.scale = (s, s, s); zero.keyframe_insert("scale", frame=f)
    bpy.ops.object.light_add(type="POINT", location=(0, 0.9, 2.5))
    rl = bpy.context.object; rl.data.color = RED
    rl.data.energy = 0; rl.data.keyframe_insert("energy", frame=Z - 1)
    rl.data.energy = 120; rl.data.keyframe_insert("energy", frame=Z + 2)
    area((1.4, 3.5, 2.4), (0, 0.5, 1.7), 160, (1, 0.9, 0.8), 2)
    camera(1, N, (0, 3.15, 1.62), (0, 2.95, 1.62), (0, 0.5, 1.62), lens=40)

elif SHOT == "s4":  # dark: robot "Respawning in three" — hero derezzes into cubes
    world((0.02, 0.03, 0.07), 0.5)
    street(night=0.0)
    h = character("h", (0, 0.5, 0.1), rot_z=PI, expr="shocked", **HERO)
    zero = number("0", 0, 0.5, 2.42, RED, size=0.5, emit=2.2)
    area((-1.5, 2.5, 0.4), (0, 0.5, 1.6), 120, RED, 1.5)       # red under/side key
    area((1.8, -1.5, 3), (0, 0.5, 1.7), 500, (0.4, 0.6, 1), 1.5)  # cold rim
    parts = [o for o in bpy.data.objects if o.name.startswith("h_") and o.type == "MESH"]
    rnd = random.Random(7)
    bpy.context.view_layer.update()
    for p in parts:
        mw = p.matrix_world.copy(); p.parent = None; p.matrix_world = mw
        p.keyframe_insert("location", frame=14); p.keyframe_insert("rotation_euler", frame=14); p.keyframe_insert("scale", frame=14)
        for f in (1, 6, 8, 10, 12):  # glitch flicker before breaking
            p.hide_render = f in (6, 10); p.keyframe_insert("hide_render", frame=f)
        p.hide_render = False; p.keyframe_insert("hide_render", frame=13)
        d = rnd.uniform(0.3, 1.0)
        p.location.z += rnd.uniform(0.6, 1.6); p.location.x += rnd.uniform(-0.5, 0.5) * d; p.location.y += rnd.uniform(-0.3, 0.3)
        p.rotation_euler = (rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))
        p.scale = (0.02, 0.02, 0.02)
        f1 = rnd.randint(40, 54)
        p.keyframe_insert("location", frame=f1); p.keyframe_insert("rotation_euler", frame=f1); p.keyframe_insert("scale", frame=f1)
    glow = lib.mat("bit", (0.4, 0.8, 1.0), emit=8)
    for i in range(70):  # bits flying up
        x, z = rnd.uniform(-0.35, 0.35), rnd.uniform(0.2, 2.0)
        c = lib.box("bit", (0.07, 0.07, 0.07), (x, 0.5 + rnd.uniform(-0.15, 0.15), z), glow, bevel=0)
        f0 = rnd.randint(14, 40)
        c.scale = (0, 0, 0); c.keyframe_insert("scale", frame=f0 - 1)
        c.scale = (1, 1, 1); c.keyframe_insert("scale", frame=f0)
        c.keyframe_insert("location", frame=f0)
        c.location.z += rnd.uniform(1.2, 2.5); c.location.x *= 2.5
        c.scale = (0, 0, 0)
        c.keyframe_insert("location", frame=f0 + 18); c.keyframe_insert("scale", frame=f0 + 18)
    camera(1, N, (0, 3.6, 1.7), (0, 3.4, 1.7), (0, 0.5, 1.7), lens=36)

setup(N, J["out"], J["pct"])
bpy.ops.render.render(animation=True)
