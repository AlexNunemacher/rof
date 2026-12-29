# REAL OR FAKE - renders the two effect pictures that have a body: 16 small pictures each (4 x 4), white, the game gives the color.
#   Bricks.png   a stud brick that turns over once (confetti, splinters)       Smoke.png   a small studded cloud that grows and falls apart, piece by piece
#   blender -b --factory-startup -P make_effects_blender.py -- <folder for the single pictures>        then sheet.sh puts them together (see the end of this file)
import bpy, sys, math, os, random
from mathutils import Vector, Matrix
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.device = "CPU"; sc.cycles.max_bounces = 3
sc.render.film_transparent = True; sc.render.resolution_x = sc.render.resolution_y = 256; sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (0.86, 0.88, 1, 1); bg.inputs[1].default_value = 0.5
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sun.data.energy = 1.75; sun.data.angle = 0.3; sun.rotation_euler = (math.radians(38), math.radians(-28), 0); sc.collection.objects.link(sun)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); cam.data.type = "ORTHO"; cam.location = (0, 0, 10); sc.collection.objects.link(cam); sc.camera = cam
mat = bpy.data.materials.new("m"); mat.use_nodes = True; b = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (0.86, 0.86, 0.86, 1); b.inputs["Roughness"].default_value = 0.65

def box(size, at, bevel, parent):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.data.transform(Matrix.Diagonal((*size, 1))); o.data.transform(Matrix.Translation(at))
    m = o.modifiers.new("b", "BEVEL"); m.width = bevel; m.segments = 3; o.data.materials.append(mat); o.parent = parent
    for p in o.data.polygons: p.use_smooth = True
    return o
def empty(): e = bpy.data.objects.new("e", None); sc.collection.objects.link(e); return e
def cube(parent, s=1.0): # one stud on every side, like everything in the game
    box((s, s, s), (0, 0, 0), 0.13 * s, parent)
    for ax in range(3):
        for d in (-1, 1):
            size = [0.52 * s] * 3; size[ax] = 0.2 * s; at = [0, 0, 0]; at[ax] = d * 0.53 * s; box(size, at, 0.06 * s, parent)

# ---- the brick: 2 studs on each of the big sides
e = empty(); box((1.5, 0.95, 0.5), (0, 0, 0), 0.09, e)
for x in (-0.37, 0.37):
    for z in (-0.29, 0.29): box((0.44, 0.44, 0.16), (x, 0, z), 0.05, e)
cam.data.ortho_scale = 2.05
axis = Vector((0.9, 0.42, 0.3)).normalized(); start = Matrix.Rotation(0.5, 4, "Z") @ Matrix.Rotation(0.5, 4, "X")
for f in range(16):
    e.matrix_world = Matrix.Rotation(f / 16 * 2 * math.pi, 4, axis) @ start
    sc.render.filepath = os.path.join(out, "brick_%02d.png" % f); bpy.ops.render.render(write_still=True)
for o in [*e.children, e]: bpy.data.objects.remove(o)

# ---- the smoke: 11 cubes. First they jump apart, then every one gets smaller at another time
rnd = random.Random(7); parts = []
for i in range(11):
    p = empty(); cube(p)
    a = i * 2.4 + rnd.uniform(-.3, .3); r = 0 if i == 0 else 0.62 + 0.42 * (i % 3) / 2
    parts.append(dict(o=p, at=Vector((math.cos(a) * r, math.sin(a) * r, rnd.uniform(-.5, .5))), size=(1.0 if i == 0 else rnd.uniform(.52, .85)), turn=Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized(), a0=rnd.uniform(0, 6), dies=rnd.uniform(.62, 1.1) if i else 1.04))
cam.data.ortho_scale = 4.5
for f in range(16):
    t = f / 15
    for q in parts:
        grow = 1 - (1 - min(t / 0.35, 1)) ** 3; far = 0.45 + 0.85 * grow + 0.25 * t
        left = 1 if t < q["dies"] - .42 else max(0, 1 - (t - (q["dies"] - .42)) / .42) ** .8
        s = q["size"] * (0.55 + 0.45 * grow) * left
        q["o"].hide_render = s < 0.03
        for c in q["o"].children: c.hide_render = s < 0.03
        q["o"].matrix_world = Matrix.Translation(q["at"] * far) @ Matrix.Rotation(q["a0"] + t * 1.4, 4, q["turn"]) @ Matrix.Scale(max(s, .001), 4)
    sc.render.filepath = os.path.join(out, "smoke_%02d.png" % f); bpy.ops.render.render(write_still=True)
# ffmpeg -i brick_%02d.png -vf tile=4x4 -frames:v 1 Bricks.png        ffmpeg -i smoke_%02d.png -vf tile=4x4 -frames:v 1 Smoke.png
