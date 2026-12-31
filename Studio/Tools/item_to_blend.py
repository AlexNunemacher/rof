"""REAL OR FAKE - the second half of ItemToBlend.luau: points from Studio -> Art/Blender Models/<Name>.blend, built like the files of rof.py (collections Real and Fake, upright, front = -y).

    blender -b --factory-startup -P item_to_blend.py -- ID
"""
import bpy, glob, json, os, sys
from math import cos, pi, sin
from mathutils import Matrix, Vector
TOOLS = os.path.dirname(os.path.abspath(__file__)); STUDIO = os.path.dirname(TOOLS); GAME = os.path.dirname(STUDIO)
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(STUDIO, "Blender"))
import rof

id = sys.argv[sys.argv.index("--") + 1]
rows = [r for f in sorted(glob.glob(os.path.join(STUDIO, "Export", "toblend", id + "_[0-9][0-9].json"))) for r in json.load(open(f, encoding="utf8"))]
head = rows.pop(0); assert head["kind"] == "item"
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
bpy.context.scene.unit_settings.system = "NONE"
UP = Matrix.Rotation(pi / 2, 4, "X")

def frame(c): return Matrix(((c[3], c[4], c[5], c[0]), (c[6], c[7], c[8], c[1]), (c[9], c[10], c[11], c[2]), (0, 0, 0, 1)))
def simple(kind, s):
    """the shapes that Roblox has itself, as large as they are. -> points, faces"""
    x, y, z = (q / 2 for q in s)
    if kind == "Block": return [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    if kind == "Wedge": return [(-x, -y, -z), (x, -y, -z), (x, -y, z), (-x, -y, z), (-x, y, z), (x, y, z)], [(0, 1, 2, 3), (3, 2, 5, 4), (0, 4, 5, 1), (0, 3, 4), (1, 5, 2)]
    if kind == "Cylinder":
        n = 40; r = min(y, z); p = [(e * x, r * cos(2 * pi * i / n), r * sin(2 * pi * i / n)) for e in (-1, 1) for i in range(n)]
        return p, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
    if kind == "Ball":
        n, m, r = 32, 16, min(x, y, z); p = [(r * sin(pi * j / m) * cos(2 * pi * i / n), r * cos(pi * j / m), r * sin(pi * j / m) * sin(2 * pi * i / n)) for j in range(m + 1) for i in range(n)]
        return p, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
    raise Exception("shape " + kind)

xs = [q for r in rows if r.get("v") for q in r["v"][0::3]] + [r["cf"][0] * 1e4 for r in rows if r.get("shape")]
wide = (max(xs) - min(xs)) / 1e4; bump = wide / head["row"]
made = {}
for label, fake in (("Real", False), ("Fake", True)):
    C = bpy.data.collections.new(label); bpy.context.scene.collection.children.link(C); made[label] = 0; move = Matrix.Translation((wide * 1.3 if fake else 0, 0, 0)) @ UP
    for r in rows:
        if r["fake"] != fake: continue
        if r["kind"] == "text":
            cu = bpy.data.curves.new("words " + r["str"], "FONT"); f = "C:/Windows/Fonts/arialbd.ttf"
            cu.font = bpy.data.fonts.load(f, check_existing=True); cu.body, cu.align_x, cu.align_y, cu.size = r["str"], "CENTER", "CENTER", 1
            o = bpy.data.objects.new("words", cu); C.objects.link(o); bpy.context.view_layer.update()
            k = min(r["w"] / max(o.dimensions.x, 0.01), r["h"] / 1.05); o.matrix_world = move @ frame(r["cf"]) @ Matrix.Diagonal((k, k, k, 1)); cu.materials.append(rof._material(r["color"], "Flat", 0, bump)); continue
        me = bpy.data.meshes.new(r["name"])
        if "v" in r:
            v, f, n = r["v"], r["f"], r["n"]
            me.from_pydata([(v[i] / 1e4, v[i + 1] / 1e4, v[i + 2] / 1e4) for i in range(0, len(v), 3)], [], [f[i:i + 3] for i in range(0, len(f), 3)])
        else:
            p, f = simple(r["shape"], r["size"]); F = frame(r["cf"]); me.from_pydata([F @ Vector(q) for q in p], [], f); n = None
        if r.get("c"):
            slot = {}
            for q, c in zip(me.polygons, r["c"]):
                if c not in slot: slot[c] = len(slot); me.materials.append(rof._material((c >> 16, c >> 8 & 255, c & 255), r["mat"], r["t"], bump))
                q.material_index = slot[c]
        else: me.materials.append(rof._material(r["color"], r["mat"], r["t"], bump))
        for q in me.polygons: q.use_smooth = True
        if n: assert len(me.loops) == len(n) // 3; me.normals_split_custom_set([Vector(n[i:i + 3]).normalized() for i in range(0, len(n), 3)])
        else: me.set_sharp_from_angle(angle=0.6)
        o = bpy.data.objects.new(r["name"], me); C.objects.link(o); o.matrix_world = move; made[label] += len(me.polygons)
bpy.ops.outliner.orphans_purge(do_recursive=True); bpy.context.preferences.filepaths.save_version = 0
path = os.path.join(GAME, "Art", "Blender Models", head["name"] + ".blend"); bpy.ops.wm.save_as_mainfile(filepath=path, compress=True); rof.nameless(path)
print("SAVED %s: %.1f long, one stud = %.2f, triangles %s" % (head["name"], wide, bump, made))
