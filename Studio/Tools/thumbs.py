"""REAL OR FAKE - the thumbnails for the Roblox page: real 3D scenes in Blender, out of the finished collectibles (Art/Blender Models).

    blender -b --factory-startup -P thumbs.py -- SCENE OUT.png [draft|final] [key=value ...]          the scenes stand in thumb_scenes.py
    draft = 960 x 540 in about 20 seconds, final = 1920 x 1080 in some minutes. Then thumbs.sh gives it a little glow and writes the .png and .jpg for Roblox

THE RULES (style since 2026-12-30, after the owner's screenshot of Roblox Home; more in Roblox Page.md)
    One glance, one verb: the picture shows what you DO in the game. One hero as big as 40 to 50 % of the picture. The player is always the bacon.
    Strong colors, a white line around the heroes, one big number or one or two words, one arrow. The words are not in Blender: thumb_text.ps1 draws them, thumb_look.py puts all together.
    Nothing important at the bottom (the player count covers it) and nothing that never happens in the game: every price is the real one of the Guidebook.

SPACE   x = right, y = away from the viewer, z = up. 1 unit = 1 stud. Everybody looks towards the viewer (-y) and stands on z = 0.
"""
import bpy, bmesh, math, os, random, sys
import numpy as np
from math import sin, cos, pi, radians, atan2, sqrt
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.geometry import tessellate_polygon

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.dirname(os.path.dirname(HERE))
MODELS = os.path.join(GAME, "Art", "Blender Models")
WORK = os.path.join(GAME, "Studio", "Export", "thumbs")
rnd = random.Random(7)


# ------------------------------------------------------------------ small helpers
def lin(v): v /= 255; return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
def rgb(c): return (*[lin(v) for v in c], 1)
def T(x=0, y=0, z=0): return Matrix.Translation((x, y, z))
def R(x=0, y=0, z=0): return Euler((radians(x), radians(y), radians(z)), "XYZ").to_matrix().to_4x4()
def S(k): return Matrix.Diagonal((k, k, k, 1))
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def mixc(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))

SKIN = (240, 190, 150)
RED, WOOD, GOLD, NAVY, CREAM = (214, 30, 34), (196, 128, 66), (238, 176, 58), (30, 44, 96), (246, 238, 220)


# ------------------------------------------------------------------ materials
def picture(name, a):
    """an image out of numbers, 0 to 1, rows from the bottom"""
    h, w = a.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=True, float_buffer=False)
    im.colorspace_settings.name = "Non-Color"
    if a.ndim == 2: a = np.dstack([a, a, a, np.ones_like(a)])
    im.pixels.foreach_set(a.astype(np.float32).ravel())
    im.update()
    return im
_stud = None
def stud_height():
    """one stud on one tile: the rounded square of the game, as a height"""
    global _stud
    if _stud: return _stud
    n = 256
    y, x = np.mgrid[0:n, 0:n] / n - 0.5
    d = np.hypot(np.maximum(np.abs(x) - 0.22, 0), np.maximum(np.abs(y) - 0.22, 0)) - 0.09 # 0 = the edge of the stud
    t = np.clip(0.5 - d / 0.07, 0, 1)
    _stud = picture("stud", t * t * (3 - 2 * t))
    return _stud
_mats = {}
def mat(color, rough=0.45, studs=0, metal=0.0, glow=0.0, clear=0.0, coat=0.0, name=None, soft=0.0, deep=0.075):
    """studs = how many units lie between two studs, 0 = none. glow = it shines, soft = light goes into it (skin)"""
    key = (tuple(color), rough, studs, metal, glow, clear, coat, soft, deep)
    if key in _mats: return _mats[key]
    M = bpy.data.materials.new(name or "m %d %d %d" % tuple(int(v) for v in color))
    M.use_nodes = True
    nt = M.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = rgb(color)
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = rough, metal
    if coat: b.inputs["Coat Weight"].default_value, b.inputs["Coat Roughness"].default_value = coat, 0.12
    if glow: b.inputs["Emission Color"].default_value, b.inputs["Emission Strength"].default_value = rgb(color), glow
    if clear: b.inputs["Alpha"].default_value = 1 - clear
    if soft: b.inputs["Subsurface Weight"].default_value = soft; b.inputs["Subsurface Scale"].default_value = 0.25; b.inputs["Subsurface Radius"].default_value = (1, 0.35, 0.2)
    if studs:
        tex, co, mp, bump = (nt.nodes.new("ShaderNode" + k) for k in ("TexImage", "TexCoord", "Mapping", "Bump"))
        tex.image = stud_height(); tex.projection, tex.projection_blend = "BOX", 0.02
        mp.inputs["Scale"].default_value = (1 / studs,) * 3
        mp.inputs["Location"].default_value = (0.5,) * 3
        nt.links.new(co.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
        bump.inputs["Distance"].default_value = deep * studs * 2
        bump.inputs["Strength"].default_value = 1
        nt.links.new(tex.outputs["Color"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
        mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA" # the ground between the studs is a little darker
        p, q = [s for s in mx.inputs if s.type == "RGBA"][:2]
        p.default_value, q.default_value = rgb(mixc(color, (0, 0, 0), 0.12)), rgb(mixc(color, (255, 255, 255), 0.05))
        nt.links.new(tex.outputs["Color"], mx.inputs["Factor"])
        nt.links.new(next(s for s in mx.outputs if s.type == "RGBA"), b.inputs["Base Color"])
    _mats[key] = M
    return M


# ------------------------------------------------------------------ shapes. Every one of them takes at = a matrix
def put(me, at, material, name="part", flat=False, parent=None):
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    if material: me.materials.append(material)
    for q in me.polygons: q.use_smooth = not flat
    o.matrix_world = at if parent is None else parent @ at
    return o
def from_bm(bm, name="part"):
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free(); return me
def box(x, y, z, at, material, r=0.12, n=4):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x * x, v.co.y * y, v.co.z * z))
    r = min(r, x / 2.01, y / 2.01, z / 2.01)
    if r > 0: bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=r, segments=n, profile=0.5, affect="EDGES", clamp_overlap=True)
    o = put(from_bm(bm), at, material)
    m = o.modifiers.new("w", "WEIGHTED_NORMAL"); m.keep_sharp = False
    return o
def lathe(points, at, material, n=48):
    """points = (radius, height) from the bottom to the top"""
    bm = bmesh.new(); rings = []
    for r, z in points:
        if r < 1e-4: rings.append([bm.verts.new((0, 0, z))])
        else: rings.append([bm.verts.new((r * cos(2 * pi * i / n), r * sin(2 * pi * i / n), z)) for i in range(n)])
    for a, b in zip(rings, rings[1:]):
        for i in range(n):
            q = [a[i % len(a)], a[(i + 1) % len(a)], b[(i + 1) % len(b)], b[i % len(b)]]
            q = [v for k, v in enumerate(q) if v not in q[:k]]
            if len(q) > 2: bm.faces.new(q)
    for ring, turn in ((rings[0], True), (rings[-1], False)):
        if len(ring) > 1: bm.faces.new(ring[::-1] if turn else ring)
    me = from_bm(bm); o = put(me, at, material)
    me.set_sharp_from_angle(angle=radians(50))
    return o
def rounded(radius, height, r, k=8):
    """the outline of a cylinder with round edges, standing on 0"""
    a = [(0, 0)] + [(radius - r + r * sin(t), r - r * cos(t)) for t in (pi / 2 * i / k for i in range(k + 1))]
    return a + [(radius - r + r * cos(t), height - r + r * sin(t)) for t in (pi / 2 * i / k for i in range(k + 1))] + [(0, height)]
def ball(r, at, material, sub=4):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    return put(from_bm(bm), at, material)
def curve(pts, n):
    """a smooth way through these points (Catmull-Rom)"""
    p = [Vector(q) for q in pts]; p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for i in range(n + 1):
        s = i / n * (len(p) - 3); k = min(int(s), len(p) - 4); t = s - k; a, b, c, d = p[k:k + 4]
        out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out
def sweep(path, size, at, material, up=(0, 0, 1), r=0.3, end=None, m=5, name="sweep"):
    """a rounded rectangle along a way. size(t) -> width, thickness (thickness looks to `up`). r = roundness 0 to 1, end = how round the ends are"""
    n = len(path); bm = bmesh.new(); rings = []
    if not callable(up): up = Vector(up)
    L = [0]
    for a, b in zip(path, path[1:]): L.append(L[-1] + (b - a).length)
    for i, p in enumerate(path):
        d = (path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized()
        u = up(i / (n - 1)) if callable(up) else up
        side = d.cross(u); side = side.normalized() if side.length > 1e-5 else Vector((1, 0, 0))
        u = side.cross(d).normalized()
        w, h = size(L[i] / L[-1])
        k = 1
        if end:
            away = min(L[i], L[-1] - L[i])
            if away < end: k = None; cut = end - sqrt(max(end * end - (end - away) ** 2, 0))
        w2, h2 = (w / 2, h / 2) if k else (max(w / 2 - cut, 0.004), max(h / 2 - cut, 0.004))
        q = r * min(w2, h2); ring = []
        for cx, cy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
            for j in range(m + 1):
                a = radians(a0 + 90 * j / m)
                ring.append(bm.verts.new(p + side * (cx * (w2 - q) + q * cos(a)) + u * (cy * (h2 - q) + q * sin(a))))
        rings.append(ring)
    N = len(rings[0])
    for a, b in zip(rings, rings[1:]):
        for i in range(N): bm.faces.new((a[i], a[(i + 1) % N], b[(i + 1) % N], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = from_bm(bm, name); o = put(me, at, material)
    me.set_sharp_from_angle(angle=radians(60))
    return o


# ------------------------------------------------------------------ faces: flat shapes, wrapped around the head
def oval(cx, cz, rx, rz, turn=0, n=48, a0=0, a1=360):
    c, s = cos(radians(turn)), sin(radians(turn)); out = []
    for i in range(n if a1 - a0 >= 360 else n + 1):
        a = radians(a0 + (a1 - a0) * i / n); x, z = rx * cos(a), rz * sin(a)
        out.append((cx + x * c - z * s, cz + x * s + z * c))
    return out
def band(pts, width, n=24):
    """a line with a thickness, thinner at the ends. width(t) or a number"""
    p = curve([(x, 0, z) for x, z in pts], n); a, b = [], []
    for i, q in enumerate(p):
        d = (p[min(i + 1, n)] - p[max(i - 1, 0)]).normalized(); side = Vector((-d.z, 0, d.x))
        w = (width(i / n) if callable(width) else width * (0.35 + 0.65 * min(1, 4 * min(i, n - i) / n))) / 2
        a.append((q.x + side.x * w, q.z + side.z * w)); b.append((q.x - side.x * w, q.z - side.z * w))
    return a + b[::-1]
def decal(outline, at, material, wrap=None, lift=0.01, clip=None):
    """a flat shape in front of something: wrap = radius of a round head (its middle axis is at y = 0), None = flat at y = 0"""
    bm = bmesh.new()
    vs = [bm.verts.new((x, 0, z)) for x, z in outline]
    for t in tessellate_polygon([[Vector((x, z, 0)) for x, z in outline]]):
        try: bm.faces.new([vs[i] for i in t])
        except ValueError: pass
    if clip: # only what lies inside this other shape (convex)
        c = [Vector((x, 0, z)) for x, z in clip]; mid = sum(c, Vector()) / len(c)
        for a, b in zip(c, c[1:] + c[:1]):
            d = b - a; no = Vector((-d.z, 0, d.x)).normalized()
            if no.dot(mid - a) > 0: no = -no
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=a, plane_no=no, clear_outer=True, dist=1e-6)
    if wrap:
        lo, hi = min(v.co.x for v in bm.verts), max(v.co.x for v in bm.verts); step = wrap * 0.05
        x = math.ceil(lo / step) * step
        while x < hi:
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x, 0, 0), plane_no=(1, 0, 0), dist=1e-6); x += step
        for v in bm.verts:
            a = v.co.x / wrap; v.co = Vector((sin(a) * (wrap + lift), -cos(a) * (wrap + lift), v.co.z))
    else:
        for v in bm.verts: v.co.y = -lift
    bm.normal_update()
    for f in bm.faces:
        if f.normal.y > 0: f.normal_flip()
    return put(from_bm(bm, "face"), at, material)
INK = (24, 18, 26)
def eyes(at, wrap, x=0.24, z=0.66, rx=0.15, rz=0.21, look=(0, 0), pupil=0.55, lid=(0, 0), rim=0.028, turn=0, k=1.0):
    """two big eyes. look = where the pupils are, -1 to 1. lid = how far the lids are closed from above, left and right as the viewer sees it. Negative = one for both"""
    white, black = mat((252, 252, 255), 0.25, name="eye"), mat(INK, 0.3, name="ink")
    for i, s in enumerate((-1, 1)):
        o = oval(s * x, z, rx, rz, turn * s)
        decal(oval(s * x, z, rx + rim, rz + rim, turn * s), at, black, wrap, 0.006)
        L = lid[i]
        if L: # the upper part is skin
            cut = z + rz - 2 * rz * L
            shape = [(a, min(b, cut)) for a, b in o]
        else: shape = o
        decal(shape, at, white, wrap, 0.012)
        px, pz = s * x + look[0] * rx * 0.42, z + look[1] * rz * 0.42
        p = oval(px, pz, rx * pupil, rz * pupil * 1.05)
        if L: p = [(a, min(b, z + rz - 2 * rz * L)) for a, b in p]
        decal(p, at, black, wrap, 0.018, clip=o)
        decal(oval(px - rx * 0.18, pz + rz * 0.24 - (rz * 0.3 if L else 0), rx * 0.17, rz * 0.16), at, mat((255, 255, 255), 0.2, glow=0.6, name="glint"), wrap, 0.024, clip=o)
def brows(at, wrap, x=0.25, z=0.98, wide=0.17, tilt=(0, 0), up=(0, 0), thick=0.085, color=(70, 42, 26), bow=0.03):
    """tilt in degrees: + = the inner end goes down (angry), - = up (worried)"""
    for i, s in enumerate((-1, 1)):
        t = radians(tilt[i]); c, zz = s * x, z + up[i]; pts = []
        for q in (-1, 0, 1): # -1 = the inner end
            pts.append((c + s * q * wide * cos(t), zz + q * wide * sin(t) + (bow if q == 0 else 0)))
        decal(band(pts, thick), at, mat(color, 0.6), wrap, 0.02)
def mouth(kind, at, wrap, z=0.3, k=1.0, x=0):
    black, white, tongue = mat(INK, 0.4, name="ink"), mat((250, 250, 250), 0.3, name="teeth"), mat((236, 96, 110), 0.5, name="tongue")
    inside = mat((92, 18, 30), 0.6, name="mouth")
    if kind in ("grin", "laugh"): # wide open, teeth above, tongue below
        w, up, down = 0.33 * k, 0.05 * k, (0.27 if kind == "grin" else 0.36) * k
        top = [(x - w + 2 * w * i / 20, z + up * 1.6 * (2 * i / 20 - 1) ** 2) for i in range(21)]
        low = [(x + w * cos(a), z + up * 1.6 * abs(cos(a)) ** 2 - down * sin(a) ** 0.8) for a in (pi * i / 20 for i in range(1, 20))]
        shape = top + low
        out = [((a - x) * 1.1 + x, (b - z + 0.04 * k) * 1.13 + z - 0.045 * k) for a, b in shape]
        decal(out, at, black, wrap, 0.006); decal(shape, at, inside, wrap, 0.012)
        decal(top + [(a, b - 0.085 * k * (1 - 0.55 * abs((a - x) / w) ** 2.2)) for a, b in top[::-1]], at, white, wrap, 0.018)
        decal(oval(x, z - down * 0.93, w * 0.5, down * 0.36), at, tongue, wrap, 0.016, clip=[(a, b) for a, b in low][::-1] + [(x + w, z + 0.02)] if False else oval(x, z - down * 0.42, w * 0.8, down * 0.52))
    elif kind == "shock":
        decal(oval(x, z - 0.04, 0.16 * k + 0.03, 0.21 * k + 0.03), at, black, wrap, 0.006); o = oval(x, z - 0.04, 0.16 * k, 0.21 * k); decal(o, at, inside, wrap, 0.012)
        decal(oval(x, z - 0.19 * k, 0.12 * k, 0.1 * k), at, tongue, wrap, 0.018, clip=o)
        decal([(a, max(b, z + 0.08 * k)) for a, b in o], at, white, wrap, 0.018)
    elif kind == "grit": # teeth together, afraid
        w, h = 0.27 * k, 0.095 * k
        def pill(w, h, b): return [(x + sx * (w - h) + h * cos(a), z + b * (1 - 0) + h * sin(a)) for sx, a0 in ((1, -90), (-1, 90)) for a in (radians(a0 + 15 * i) for i in range(13))]
        def bend(p): return [(a, b - 0.06 * k * ((a - x) / w) ** 2) for a, b in p]
        decal(bend([q for i, q in enumerate(pill(w + 0.03, h + 0.03, 0))]), at, black, wrap, 0.006); decal(bend(pill(w, h, 0)), at, white, wrap, 0.012)
        for i in range(-3, 4):
            q = x + i * w * 0.27; c = z - 0.06 * k * ((q - x) / w) ** 2; decal([(q - 0.007, c - h), (q + 0.007, c - h), (q + 0.007, c + h), (q - 0.007, c + h)], at, black, wrap, 0.018)
        decal(band([(x - w * 0.95, z - 0.055 * k), (x, z), (x + w * 0.95, z - 0.055 * k)], 0.016), at, black, wrap, 0.018)
    elif kind == "smirk": # one corner higher
        decal(band([(x - 0.24 * k, z + 0.0 * k), (x - 0.05 * k, z - 0.075 * k), (x + 0.17 * k, z - 0.02 * k), (x + 0.3 * k, z + 0.13 * k)], 0.062 * k), at, black, wrap, 0.012)
    elif kind == "wobble":
        decal(band([(x - 0.24 * k, z - 0.05 * k), (x - 0.12 * k, z + 0.03 * k), (x, z - 0.03 * k), (x + 0.12 * k, z + 0.03 * k), (x + 0.24 * k, z - 0.05 * k)], 0.055 * k), at, black, wrap, 0.012)
    elif kind == "smile":
        decal(band([(x - 0.25 * k, z + 0.06 * k), (x, z - 0.07 * k), (x + 0.25 * k, z + 0.06 * k)], 0.055 * k), at, black, wrap, 0.012)


# ------------------------------------------------------------------ people
def limb(root, joint, target, hint, material, thick=0.94, long=2.0, cuff=None, cuffed=0.46, r=0.24):
    """an arm or a leg from the joint to a target, bent towards `hint`. -> matrix at its end, z = on along the limb"""
    a, b = Vector(joint), Vector(target); d = b - a; far = min(d.length, long * 0.985); b = a + d.normalized() * far
    half = long / 2; h = sqrt(max(half * half - far * far / 4, 0)); side = Vector(hint); side = side - d.normalized() * side.dot(d.normalized())
    side = side.normalized() if side.length > 1e-4 else Vector((0, 0, -1))
    mid = (a + b) / 2 + side * h
    e1, e2 = (mid - a).normalized(), (b - mid).normalized(); q = 0.3 * long
    way = [a + e1 * (half - q) * i / 10 for i in range(10)]
    p0, p2 = a + e1 * (half - q), mid + e2 * q
    way += [(1 - t) ** 2 * p0 + 2 * t * (1 - t) * mid + t * t * p2 for t in (i / 14 for i in range(15))]
    way += [p2 + (b - p2) * i / 12 for i in range(1, 13)]
    up = e1.cross(e2); up = up if up.length > 0.05 else side.cross(d)
    fine = [way[0] + (way[1] - way[0]) * i / 6 for i in range(6)] + way[1:-1] + [way[-2] + (way[-1] - way[-2]) * i / 8 for i in range(1, 9)]
    sweep(fine, lambda t: (thick, thick), root, material, up=up, r=r, end=0.13)
    if cuff: # a sleeve, a bit wider
        n = max(int(len(way) * cuffed), 3)
        sweep([way[0] - e1 * 0.07] + way[:n], lambda t: (thick + 0.09, thick + 0.09), root, cuff, up=up, r=r + 0.02, end=0.06)
    z = (way[-1] - way[-2]).normalized(); x = z.cross(Vector((0, 0, 1)) if abs(z.z) < 0.95 else Vector((0, 1, 0))).normalized(); y = z.cross(x)
    M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = way[-1]
    return root @ M
JACKET, BLUE = (40, 42, 52), (24, 122, 236)
def bacon_hair(at, up=0.11):
    """the real Pal Hair of Roblox. Studio exports it: a character out of CreateHumanoidModelFromDescription (hair 63690008, shirt 144076358, pants 144076760, R6, head at 0, 3, 0)
    alone in an empty place, File, Export as .obj -> Export/bacon/bacon.obj. hair.png = its part of the picture, four times as big. Both belong to Roblox, so they are not in the repository"""
    home = os.path.join(GAME, "Studio", "Export", "bacon"); V, U, F, on = [], [], [], False
    for l in open(os.path.join(home, "bacon.obj")):
        p = l.split()
        if not p: continue
        if p[0] == "v": V.append(tuple(map(float, p[1:4])))
        elif p[0] == "vt": U.append(tuple(map(float, p[1:3])))
        elif p[0] == "g": on = p[1].startswith("Handle")
        elif p[0] == "f" and on: F.append([tuple(int(x or 0) - 1 for x in q.split("/")[:2]) for q in p[1:]])
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("uv"); new = {}
    k = 0.62 / 0.6
    for f in F:
        vs = []
        for v, _ in f:
            key = tuple(round(c, 4) for c in V[v])
            if key not in new: x, y, z = V[v]; new[key] = bm.verts.new((-x * k * 1.02, z * k * 1.02, (y - 2.4) * k + up))
            vs.append(new[key])
        if len(set(vs)) < 3: continue
        try: g = bm.faces.new(vs)
        except ValueError: continue
        for loop, (_, u) in zip(g.loops, f): loop[uv].uv = ((U[u][0] - 0.75) * 4, U[u][1] * 2)
    crease = bm.edges.layers.float.new("crease_edge"); bm.normal_update()
    for e in bm.edges: e[crease] = 0.0 if len(e.link_faces) != 2 else (0.55 if e.calc_face_angle(0) > radians(48) else 0.0)
    M = _mats.get("bacon")
    if not M:
        M = _mats["bacon"] = bpy.data.materials.new("bacon hair"); M.use_nodes = True; nt = M.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        tex, hsv = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeHueSaturation"); tex.image = bpy.data.images.load(os.path.join(home, "hair.png")); tex.interpolation = "Cubic"
        hsv.inputs["Saturation"].default_value, hsv.inputs["Value"].default_value = 1.02, 1.45
        nt.links.new(tex.outputs["Color"], hsv.inputs["Color"]); nt.links.new(hsv.outputs["Color"], b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = 0.4; b.inputs["Coat Weight"].default_value, b.inputs["Coat Roughness"].default_value = 0.25, 0.2
    o = put(from_bm(bm, "bacon hair"), at, M)
    s = o.modifiers.new("round", "SUBSURF"); s.levels = s.render_levels = 2
    return o
def motorbike(at, k=1.0):
    """the print on the blue shirt"""
    ink, blue = mat((14, 20, 38), 0.7, name="print"), mat(BLUE, 0.7); p = lambda *q: [(x * k, z * k) for x, z in q]
    for x in (-0.2, 0.2): decal(oval(x * k, -0.09 * k, 0.115 * k, 0.115 * k), at, ink, None, 0.004); decal(oval(x * k, -0.09 * k, 0.066 * k, 0.066 * k), at, blue, None, 0.008); decal(oval(x * k, -0.09 * k, 0.026 * k, 0.026 * k), at, ink, None, 0.012)
    decal(p((-0.24, 0.06), (-0.05, 0.05), (0.02, 0.12), (0.14, 0.13), (0.19, 0.04), (0.08, -0.1), (-0.1, -0.12), (-0.14, -0.01)), at, ink, None, 0.006)
    decal(p((0.12, 0.2), (0.15, 0.2), (0.225, -0.08), (0.185, -0.08)), at, ink, None, 0.007); decal(p((0.02, 0.19), (0.17, 0.215), (0.17, 0.185), (0.02, 0.16)), at, ink, None, 0.007)
def bacon(at, hands=((-1.6, -0.6, 2.2), (1.6, -0.6, 2.2)), hints=((-0.6, 0.6, -1), (0.6, 0.6, -1)), feet=((-0.5, 0, 0), (0.5, 0, 0)), lean=0, turn=0, head=(0, 0, 0), big=1.18, face=None, reach=(2.0, 2.0)):
    """the player: the classic bacon hair of Roblox, black jacket over the blue motorcycle shirt, dark green jeans. hands, feet = where they are, in studs from the feet: first the one at the left of the picture. -> matrices of the two hands"""
    skin, black, blue, jeans = mat(SKIN, 0.42, soft=0.12), mat(JACKET, 0.5, studs=0.5, deep=0.045, coat=0.12), mat(BLUE, 0.65), mat((38, 72, 62), 0.75, studs=0.5, deep=0.03)
    hip = at @ T(0, 0, 2) @ R(lean, 0, turn)
    box(1.86, 0.9, 1.97, hip @ T(0, 0, 0.99), blue, 0.1); box(1.2, 0.2, 2, hip @ T(0, 0.42, 1), black, 0.08)
    for s in (-1, 1):
        box(0.64, 1.06, 2.02, hip @ T(s * 0.7, 0, 1.01), black, 0.13)
        box(0.13, 0.07, 1.98, hip @ T(s * 0.4, -0.5, 1.0), mat((26, 27, 35), 0.45, coat=0.2), 0.03); box(0.2, 0.09, 0.62, hip @ T(s * 0.43, -0.53, 1.66) @ R(0, s * 14, 0), mat((54, 57, 70), 0.45, coat=0.2), 0.035)
    lathe([(0.4, 0), (0.4, 0.12), (0.36, 0.16), (0, 0.16)], hip @ T(0, 0, 1.9), skin, 32); decal([(0.3 * cos(a), 1.99 - 0.24 * sin(a)) for a in (pi * i / 20 for i in range(21))], hip @ T(0, -0.45, 0), skin, None, 0.006)
    motorbike(hip @ T(0, -0.45, 1.18), 0.98)
    out = []
    for s, h, hint, far in zip((-1, 1), hands, hints, reach): out.append(limb(at, at.inverted() @ (hip @ T(s * 1.46, 0, 1.55)).translation, h, hint, skin, cuff=black, long=far))
    for s, f in zip((-1, 1), feet):
        limb(at, at.inverted() @ (hip @ T(s * 0.5, 0, -0.05)).translation, f, (0, -1, 0), jeans, thick=0.97, long=2.02)
        box(1.0, 1.06, 0.3, at @ T(*f) @ T(0, -0.02, 0.15), mat((22, 22, 26), 0.5), 0.08); box(0.72, 0.2, 0.2, at @ T(*f) @ T(0, -0.5, 0.14), mat((250, 250, 250), 0.4), 0.08)
    H = hip @ T(0, 0, 1.98) @ R(*head) @ S(big)
    lathe(rounded(0.62, 1.2, 0.26), H, skin, 64)
    bacon_hair(H)
    if face: face(H, 0.62)
    return out
def dots(at, wrap, x=0.2, z=0.62, rx=0.1, rz=0.165, look=(0, 0), lid=(0, 0), wide=(1, 1)):
    """the eyes of the classic smile: tall, black, only bigger and with a glint. lid = closed from above, 0 to 1"""
    black, shine = mat(INK, 0.25, coat=0.5, name="ink"), mat((255, 255, 255), 0.2, glow=0.8, name="glint")
    for i, s in enumerate((-1, 1)):
        cx, cz, h = s * x + look[0] * 0.05, z + look[1] * 0.05, rz * wide[i]; cut = cz + h - 2 * h * lid[i]
        o = [(a, min(b, cut)) for a, b in oval(cx, cz, rx, h)]; decal(o, at, black, wrap, 0.012)
        decal(oval(cx - rx * 0.28, min(cz + h * 0.42, cut - h * 0.36), rx * 0.34, h * 0.27), at, shine, wrap, 0.018, clip=o); decal(oval(cx + rx * 0.36, cz - h * 0.45, rx * 0.16, h * 0.13), at, shine, wrap, 0.018, clip=o)
ANIMALS = { # head, belly, inside of the ears, ears
    "cat": ((246, 160, 60), (255, 226, 178), (240, 130, 130), "point"), "panda": ((248, 248, 250), (248, 248, 250), (40, 42, 54), "round"),
    "dog": ((222, 184, 130), (250, 236, 206), (140, 88, 52), "hang"), "bear": ((150, 96, 56), (232, 196, 146), (206, 150, 100), "round"), "fox": ((238, 108, 40), (255, 244, 230), (60, 40, 40), "point"),
}
def animal(kind, at, hands=((-1.6, -0.6, 2.2), (1.6, -0.6, 2.2)), hints=((-0.6, 0.6, -1), (0.6, 0.6, -1)), feet=((-0.55, 0, 0), (0.55, 0, 0)), lean=0, turn=0, head=(0, 0, 0), big=1.0, face=None, shirt=(52, 142, 220), scarf=None):
    """a customer of the game: studs everywhere, a head like a brick, big eyes"""
    fur, belly, ear, ears = ANIMALS[kind]; k = 0.62
    f, b, e, c = mat(fur, 0.6, studs=k), mat(belly, 0.6, studs=k), mat(ear, 0.6), mat(shirt, 0.65, studs=k)
    dark = mat((40, 42, 54), 0.6, studs=k)
    hip = at @ T(0, 0, 1.75) @ R(lean, 0, turn)
    box(2.1, 1.3, 2, hip @ T(0, 0, 1), c, 0.16)
    if scarf: box(2.2, 1.45, 0.42, hip @ T(0, 0, 1.92), mat(scarf, 0.7, studs=0.4), 0.16); box(0.5, 0.3, 1.0, hip @ T(0.45, -0.72, 1.4) @ R(0, 8, 0), mat(scarf, 0.7, studs=0.4), 0.1)
    out = [limb(at, at.inverted() @ (hip @ T(s * 1.45, 0, 1.55)).translation, h, hint, dark if kind == "panda" else f, thick=0.9, cuff=c, cuffed=0.4) for s, h, hint in zip((-1, 1), hands, hints)]
    for s, q in zip((-1, 1), feet): limb(at, at.inverted() @ (hip @ T(s * 0.55, 0, -0.05)).translation, q, (0, -1, 0), dark if kind == "panda" else f, thick=0.98, long=1.78)
    H = hip @ T(0, 0, 1.98) @ R(*head) @ S(big)
    box(2.3, 1.7, 1.9, H @ T(0, 0, 0.95), f, 0.2)
    if ears == "point":
        for s in (-1, 1):
            for i, (w, z) in enumerate(((0.8, 0.0), (0.56, 0.3), (0.3, 0.58))): box(w, 0.42, 0.34, H @ T(s * (0.74 + 0.06 * i), 0.05, 2.0 + z), f, 0.07)
            box(0.4, 0.08, 0.4, H @ T(s * 0.76, -0.18, 2.12), e, 0.05)
    elif ears == "round":
        for s in (-1, 1): box(0.78, 0.45, 0.72, H @ T(s * 0.92, 0.1, 2.05), dark if kind == "panda" else f, 0.2); box(0.42, 0.1, 0.4, H @ T(s * 0.92, -0.14, 2.06), e, 0.08)
    else:
        for s in (-1, 1): box(0.4, 0.9, 1.35, H @ T(s * 1.28, 0, 1.2) @ R(0, s * -9, 0), mat(ear, 0.6, studs=k), 0.16)
    F = H @ T(0, -0.86, 0)
    if kind == "panda":
        for s in (-1, 1): decal(oval(s * 0.52, 1.3, 0.47, 0.52, s * -18), F, mat((40, 42, 54), 0.6), None, 0.004)
    if kind != "panda" or True: box(0.86, 0.24, 0.44, F @ T(0, -0.02, 0.78), b, 0.12)
    box(0.3, 0.16, 0.18, F @ T(0, -0.15, 0.93), mat((250, 130, 150) if kind == "cat" else (40, 34, 40), 0.35), 0.07)
    if face: face(F, None)
    return out


# ------------------------------------------------------------------ things
def item(name, at, high=None, long=None, which="Real", gold=False, shiny=0.0):
    """a finished collectible. It stands on the origin of `at`. high / long = how big it is, in studs. -> its objects, its size"""
    path = os.path.join(MODELS, name + ".blend")
    with bpy.data.libraries.load(path, link=False) as (a, b): b.collections = [which]
    c = b.collections[0]; objs = list(c.objects)
    for o in objs: bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    lo, hi = Vector((9e9,) * 3), Vector((-9e9,) * 3)
    for o in objs:
        for q in o.bound_box:
            w = o.matrix_world @ Vector(q)
            for i in range(3): lo[i], hi[i] = min(lo[i], w[i]), max(hi[i], w[i])
    k = high / (hi.z - lo.z) if high else long / (hi.x - lo.x)
    M = at @ S(k) @ T(-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)
    ms = set()
    for o in objs:
        o.matrix_world = M @ o.matrix_world
        for s in o.material_slots: ms.add(s.material)
    for m in ms:
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not b: continue
        if m.name.startswith("Chrome"): b.inputs["Metallic"].default_value, b.inputs["Roughness"].default_value = (0.75, 0.24) if gold else (0.6, 0.25)
        elif m.name.startswith(("Gloss", "Paint")): b.inputs["Coat Weight"].default_value = 0.4; b.inputs["Coat Roughness"].default_value = 0.1
        if shiny: b.inputs["Roughness"].default_value *= 1 - shiny
    return objs, (hi - lo) * k
def print_on(objs, image, frame, wide, high, deep=9):
    """the print of the stamp on everything of an item: `frame` = matrix in front of it, its -z looks at the item, x = right, y = up"""
    e = bpy.data.objects.new("print", None); bpy.context.scene.collection.objects.link(e); e.matrix_world = frame
    im = bpy.data.images.load(image, check_existing=True)
    done = {}
    for o in objs:
        for s in o.material_slots:
            m = s.material
            if m.name in done: continue
            done[m.name] = 1; nt = m.node_tree; b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
            if not b: continue
            co, mp, tx, mx, geo = (nt.nodes.new("ShaderNode" + k) for k in ("TexCoord", "Mapping", "TexImage", "Mix", "SeparateXYZ"))
            co.object = e; mp.inputs["Scale"].default_value = (1 / wide, 1 / high, 1); mp.inputs["Location"].default_value = (0.5, 0.5, 0)
            tx.image, tx.extension = im, "CLIP"
            nt.links.new(co.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
            mx.data_type = "RGBA"; p, q = [t for t in mx.inputs if t.type == "RGBA"][:2]
            bc = b.inputs["Base Color"]
            if bc.links: nt.links.new(bc.links[0].from_socket, p)
            else: p.default_value = bc.default_value
            nt.links.new(tx.outputs["Color"], q)
            ok = nt.nodes.new("ShaderNodeMath"); ok.operation = "GREATER_THAN"; ok.inputs[1].default_value = -deep; nt.links.new(co.outputs["Object"], geo.inputs[0]); nt.links.new(geo.outputs["Z"], ok.inputs[0])
            mu = nt.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; nt.links.new(tx.outputs["Alpha"], mu.inputs[0]); nt.links.new(ok.outputs[0], mu.inputs[1])
            nt.links.new(mu.outputs[0], mx.inputs["Factor"]); nt.links.new(next(t for t in mx.outputs if t.type == "RGBA"), bc)
            for key, v in (("Metallic", 0.0), ("Roughness", 0.6)): # ink is not metal
                f = nt.nodes.new("ShaderNodeMix"); f.inputs["A"].default_value, f.inputs["B"].default_value = b.inputs[key].default_value, v
                nt.links.new(mu.outputs[0], f.inputs["Factor"]); nt.links.new(f.outputs["Result"], b.inputs[key])
def sticker(at, image, wide, high, bend=0, glow=0.0):
    """the stamp print on a piece of paper. bend = the radius of what it sticks to. It looks to -y"""
    n = 40; vs, fs, uv = [], [], []
    for j in range(2):
        for i in range(n + 1):
            u = i / n; x = (u - 0.5) * wide; a = x / bend if bend else 0
            vs.append((sin(a) * bend, bend - cos(a) * bend, (j - 0.5) * high) if bend else (x, 0, (j - 0.5) * high)); uv.append((u, j))
    for i in range(n): fs.append((i, i + 1, i + n + 2, i + n + 1))
    me = bpy.data.meshes.new("sticker"); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name="uv")
    for q in me.loops: l.data[q.index].uv = uv[q.vertex_index]
    M = bpy.data.materials.new("sticker"); M.use_nodes = True; nt = M.node_tree; b = next(q for q in nt.nodes if q.type == "BSDF_PRINCIPLED"); t = nt.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(image, check_existing=True); nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = 0.6
    if glow: nt.links.new(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = glow
    o = put(me, at, M); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = 0.02; return o
def hand(points, thick, sleeve=JACKET, part=0.46):
    """your own arm in the picture: from outside to the hand"""
    w = curve(points, 34); sweep(w, lambda t: (thick, thick), T(), mat(SKIN, 0.42, soft=0.12), r=0.3, end=0.2 * thick)
    sweep(w[:int(35 * part)], lambda t: (thick * 1.13, thick * 1.13), T(), mat(sleeve, 0.65, studs=0.5), r=0.3, end=0.08)
def held(p, handle, roll=0):
    """a stamp in the air: p = the middle of its rubber, handle = where the handle points. -> its matrix, the matrix of a picture on the rubber"""
    h = Vector(handle).normalized(); x = Vector((0, 0, 1)).cross(h); x = -x.normalized() if x.length > 1e-3 else Vector((1, 0, 0))
    if x.x < 0: x = -x
    x = Matrix.Rotation(radians(roll), 3, h) @ x
    def m(a, b, c): q = Matrix((a, b, c)).transposed().to_4x4(); q.translation = p; return q
    return m(x, h.cross(x), h), m(x, h, x.cross(h))
def stamp(at, wide=3.2, deep=1.7, k=1.0):
    """the big stamp of the game. It stands on its rubber, the handle goes up. -> where the hand holds it"""
    M = at @ S(k)
    red, dark, wood, band_ = mat(RED, 0.35, studs=0.5, coat=0.3), mat((150, 12, 20), 0.5), mat(WOOD, 0.4, studs=0.5, coat=0.3), mat(GOLD, 0.28, metal=0.7)
    box(wide, deep, 0.22, M @ T(0, 0, 0.11), dark, 0.05); box(wide + 0.24, deep + 0.24, 0.72, M @ T(0, 0, 0.56), red, 0.14); box(wide * 0.8, deep * 0.72, 0.3, M @ T(0, 0, 1.05), wood, 0.1)
    lathe([(0.46, 1.15), (0.5, 1.25), (0.34, 1.45), (0.27, 1.8), (0.27, 2.3), (0.36, 2.6)], M, wood); lathe([(0.4, 1.36), (0.44, 1.42), (0.4, 1.5)], M, band_)
    ball(0.62, M @ T(0, 0, 3.0), wood)
    return M @ T(0, 0, 2.2)
def glass(at, r=2.2, handle=2.6, turn=-38):
    """a magnifying glass, seen from the front. Only the frame: what it makes bigger is a thing of its own behind it"""
    M = at @ R(90, 0, 0); g, w = mat(GOLD, 0.25, metal=0.6, studs=0.5), mat((40, 62, 150), 0.35, studs=0.5, coat=0.3)
    ring = [Vector((cos(a) * r, sin(a) * r, 0)) for a in (2 * pi * i / 96 for i in range(97))]
    n = len(ring); bm = bmesh.new(); loops = []
    for i in range(96):
        a = 2 * pi * i / 96; d = Vector((cos(a), sin(a), 0)); loop = []
        for j in range(16):
            b = 2 * pi * j / 16; q = 0.24
            loop.append(bm.verts.new(d * (r + q * 1.15 * math.copysign(abs(cos(b)) ** 0.5, cos(b))) + Vector((0, 0, 0.26 * math.copysign(abs(sin(b)) ** 0.5, sin(b))))))
        loops.append(loop)
    for i in range(96):
        for j in range(16): bm.faces.new((loops[i][j], loops[(i + 1) % 96][j], loops[(i + 1) % 96][(j + 1) % 16], loops[i][(j + 1) % 16]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); put(from_bm(bm), M, w)
    H = M @ R(0, 0, turn - 90 + 90); d = Vector((cos(radians(turn)), sin(radians(turn)), 0))
    a, b = d * (r + 0.2), d * (r + 0.2 + handle)
    sweep([a + (b - a) * i / 20 for i in range(21)], lambda t: (0.62 - 0.12 * sin(t * pi), 0.62 - 0.12 * sin(t * pi)), M, mat(WOOD, 0.4, studs=0.5, coat=0.3), r=0.5, end=0.12)
    sweep([d * (r + 0.1) + d * 0.5 * i / 6 for i in range(7)], lambda t: (0.74, 0.74), M, g, r=0.4, end=0.06)
    return M @ T(*(d * (r + 0.2 + handle * 0.75)))
def cloud(at, k=1.0, seed=1):
    q = random.Random(seed); m = mat((226, 236, 255), 0.95, glow=0.7, name="cloud")
    for x, z, r in ((0, 0.3, 1.5), (-1.5, 0, 1.05), (1.6, 0, 1.15), (-0.7, 0.75, 1.0), (0.9, 0.7, 0.95), (2.6, -0.25, 0.7), (-2.5, -0.25, 0.65)): ball(r * k, at @ T(x * k, q.uniform(-0.3, 0.3) * k, z * k), m, 4)
def drops(at, n, color, spread, size=(0.05, 0.2), cone=70, near=0.6):
    """ink that flies away from a point. at: -y of it = to the viewer"""
    m = mat(color, 0.18, coat=0.5, name="ink drop")
    for i in range(n):
        a, e = rnd.uniform(0, 2 * pi), radians(rnd.uniform(90 - cone, 90))
        d = Vector((cos(a) * sin(e), -cos(e) * 0.8, sin(a) * sin(e))); f = rnd.uniform(near, 1) ** 0.8 * spread
        r = rnd.uniform(*size) * (1.2 - 0.5 * f / spread); z = d.normalized(); x = z.orthogonal().normalized(); y = z.cross(x)
        M = Matrix((x, y, z)).transposed().to_4x4(); M.translation = d * f
        ball(r, at @ M @ Matrix.Diagonal((0.8, 0.8, rnd.uniform(1.1, 2.0), 1)), m, 3)
def bricks(at, n, colors, spread, size=(0.1, 0.24), cone=80, near=0.6):
    """little studded bricks that fly away from a hit, as in the game (red drops would look like blood: not allowed on Roblox)"""
    ms = [mat(c, 0.35, studs=0, coat=0.35, name="bit") for c in colors]
    for i in range(n):
        a, e = 2 * pi * (i + rnd.uniform(-0.3, 0.3)) / n, radians(rnd.uniform(90 - cone, 90))
        d = Vector((cos(a) * sin(e), -cos(e) * 0.8, sin(a) * sin(e))) * (rnd.uniform(near, 1) * spread); k = rnd.uniform(*size)
        M = at @ T(*d) @ R(rnd.uniform(0, 360), rnd.uniform(0, 360), rnd.uniform(0, 360)); m = ms[i % len(ms)]
        box(k, k, k * 0.62, M, m, k * 0.1); lathe(rounded(k * 0.32, k * 0.2, k * 0.05), M @ T(0, 0, k * 0.31), m, 24)
def halo(at, r, color, power=2.0):
    """a soft round shine behind a thing. It looks to -y"""
    M = bpy.data.materials.new("halo"); M.use_nodes = True; nt = M.node_tree; N = nt.nodes.new
    for q in list(nt.nodes): nt.nodes.remove(q)
    co, le, ma, mx, em, tr, out = N("ShaderNodeTexCoord"), N("ShaderNodeVectorMath"), N("ShaderNodeMapRange"), N("ShaderNodeMixShader"), N("ShaderNodeEmission"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeOutputMaterial")
    le.operation = "LENGTH"; ma.interpolation_type = "SMOOTHERSTEP"; ma.inputs[1].default_value, ma.inputs[2].default_value, ma.inputs[3].default_value, ma.inputs[4].default_value = r * 0.12, r, 0.92, 0
    em.inputs[0].default_value, em.inputs[1].default_value = rgb(color), power
    nt.links.new(co.outputs["Object"], le.inputs[0]); nt.links.new(le.outputs["Value"], ma.inputs[0]); nt.links.new(ma.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    me = bpy.data.meshes.new("halo"); me.from_pydata([(-r, 0, -r), (r, 0, -r), (r, 0, r), (-r, 0, r)], [], [(0, 1, 2, 3)]); o = put(me, at, M); o.visible_shadow = False; return o
def rays(at, n, r0, r1, color=(255, 255, 255), wide=0.1, a0=0, a1=360, glow=1.0):
    """short lines around a hit, as in a comic. at: they lie flat in x and z"""
    m = mat(color, 0.5, glow=glow, name="ray")
    for i in range(n):
        a = radians(lerp(a0, a1, (i + rnd.uniform(-0.2, 0.2)) / max(n - (a1 - a0 < 360), 1))); d = Vector((cos(a), 0, sin(a))); s = Vector((-d.z, 0, d.x)); p, q = r0 * rnd.uniform(0.95, 1.1), r1 * rnd.uniform(0.75, 1.1); w = wide * rnd.uniform(0.7, 1.2)
        decal([(v.x, v.z) for v in (d * p + s * w * 0.15, d * q + s * w, d * (q + w * 0.6), d * q - s * w, d * p - s * w * 0.15)], at, m)
def words(text, at, high, material, deep=0.05, font=None):
    cu = bpy.data.curves.new("words", "FONT"); cu.body, cu.align_x, cu.align_y, cu.size, cu.extrude = text, "CENTER", "CENTER", high * 1.42, deep
    cu.font = bpy.data.fonts.load(font or FONT(), check_existing=True); o = bpy.data.objects.new("words", cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(material)
    o.matrix_world = at @ R(90, 0, 0); return o
def FONT():
    import glob
    f = sorted(glob.glob(os.path.join(os.environ["LOCALAPPDATA"], "Roblox", "Versions", "*", "content", "fonts", "Montserrat-Black.ttf")))
    return f[-1] if f else "C:/Windows/Fonts/arialbd.ttf"


# ------------------------------------------------------------------ light, camera, picture
def sun(d, energy, color=(255, 255, 255), angle=3):
    l = bpy.data.lights.new("sun", "SUN"); l.energy, l.angle, l.color = energy, radians(angle), rgb(color)[:3]
    o = bpy.data.objects.new("sun", l); bpy.context.scene.collection.objects.link(o); o.matrix_world = Vector(d).to_track_quat("-Z", "Y").to_matrix().to_4x4()
def lamp(pos, to, energy, size=3, color=(255, 255, 255)):
    l = bpy.data.lights.new("lamp", "AREA"); l.energy, l.size, l.color = energy, size, rgb(color)[:3]
    o = bpy.data.objects.new("lamp", l); bpy.context.scene.collection.objects.link(o)
    M = (Vector(to) - Vector(pos)).to_track_quat("-Z", "Y").to_matrix().to_4x4(); M.translation = pos; o.matrix_world = M
    o.visible_camera = False
def sky(top=(96, 178, 246), low=(206, 236, 255), power=0.75, seen=1.0):
    """a soft sky: the light of it, and what the camera sees of it"""
    w = bpy.data.worlds.new("Sky"); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND"); out = next(n for n in nt.nodes if n.type == "OUTPUT_WORLD")
    co, sep, ramp = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(co.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs[0])
    e = ramp.color_ramp.elements; e[0].position, e[0].color, e[1].position, e[1].color = 0.0, rgb(low), 0.42, rgb(top)
    nt.links.new(ramp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = power
    b2, ray, mx = nt.nodes.new("ShaderNodeBackground"), nt.nodes.new("ShaderNodeLightPath"), nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(ramp.outputs[0], b2.inputs[0]); b2.inputs[1].default_value = seen
    nt.links.new(ray.outputs["Is Camera Ray"], mx.inputs[0]); nt.links.new(bg.outputs[0], mx.inputs[1]); nt.links.new(b2.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
def camera(eye, to, fov, focus=None, blur=None, roll=0):
    """fov = how wide the picture is, in degrees. focus = a point that is sharp, blur = the f-number (small = soft background)"""
    c = bpy.data.cameras.new("cam"); c.angle = radians(fov); c.clip_start, c.clip_end = 0.02, 3000
    o = bpy.data.objects.new("cam", c); s = bpy.context.scene; s.collection.objects.link(o); s.camera = o
    M = (Vector(to) - Vector(eye)).to_track_quat("-Z", "Y").to_matrix().to_4x4() @ R(0, 0, roll); M.translation = eye; o.matrix_world = M
    if blur: c.dof.use_dof = True; c.dof.focus_distance = -(M.inverted() @ Vector(focus or to)).z; c.dof.aperture_fstop = blur
    return M
def seen(cam, fov, u, v, dist):
    """the place at u, v of the picture (0 to 1, from the left and from the top), so far away from the camera"""
    w = math.tan(radians(fov) / 2) * dist
    return cam @ Vector(((u - 0.5) * 2 * w, (0.5 - v) * 2 * w * 9 / 16, -dist))
def render(out, final, look="Khronos PBR Neutral", exposure=0.0, samples=None, size=(1920, 1080)):
    s = bpy.context.scene; r = s.render; r.engine = "CYCLES"; c = s.cycles
    c.device = "CPU"; c.samples = samples or (int(os.environ.get("THUMB_SAMPLES", 80)) if final else 24); c.use_adaptive_sampling = True; c.adaptive_threshold = 0.03 if final else 0.08
    c.use_denoising = True; c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transparent_max_bounces = 5, 3, 3, 12; c.caustics_reflective = c.caustics_refractive = False
    r.threads_mode, r.threads = "FIXED", int(os.environ.get("THUMB_THREADS", 9)) # this PC does not like full load
    r.resolution_x, r.resolution_y, r.resolution_percentage = *size, 100 if final else 50
    try: s.view_settings.view_transform = look
    except TypeError: s.view_settings.view_transform = "Standard"
    s.view_settings.exposure = exposure; r.film_transparent = False
    r.image_settings.file_format = "PNG"; r.image_settings.color_depth = "8"; r.image_settings.color_mode = "RGB"; r.filepath = os.path.abspath(out)
    bpy.ops.render.render(write_still=True)


# ------------------------------------------------------------------ the sets
def lawn(color=(104, 204, 70), size=400, studs=1.0): box(size, size, 1, T(0, size / 2 - 40, -0.5), mat(color, 0.75, studs=studs), 0).visible_diffuse = False # or its color shines on every chin
def stall(at, a=(236, 62, 54), b=CREAM, wide=9, deep=4, high=7.5):
    """a market stall: two posts, a striped awning, a counter"""
    w = mat(WOOD, 0.5, studs=0.8)
    for s in (-1, 1): box(0.6, 0.6, high, at @ T(s * wide / 2, 0, high / 2), w, 0.08); box(0.6, 0.6, high + 1.2, at @ T(s * wide / 2, deep, high / 2 + 0.6), w, 0.08)
    n = 9
    for i in range(n):
        x = (i - (n - 1) / 2) * (wide + 1.4) / n; m = mat(a if i % 2 == 0 else b, 0.6, studs=0.8)
        box((wide + 1.4) / n, deep + 2.2, 0.3, at @ T(x, deep / 2 - 0.3, high + 0.55) @ R(14, 0, 0), m, 0.05); box((wide + 1.4) / n, 0.26, 0.95, at @ T(x, -1.33, high - 0.35), m, 0.1)
    box(wide + 0.8, 1.6, 0.4, at @ T(0, -0.1, 3.1), w, 0.08); box(wide, 1.1, 3, at @ T(0, 0, 1.5), mat((40, 120, 190), 0.55, studs=0.8), 0.08)
def shop_wall(y=16, wall=(70, 176, 190), wide=46, high=22, shelf=((-11, 0), (11, 0)), goods=True):
    """the inside of a bright shop, far behind the hero: shelves with goods, a window. Meant to be out of focus"""
    box(wide, 1, high, T(0, y, high / 2), mat(wall, 0.7, studs=1), 0); box(wide, 60, 1, T(0, y - 30, -0.5), mat((222, 160, 92), 0.6, studs=1), 0)
    w = mat((186, 116, 58), 0.55, studs=1)
    colors = ((236, 72, 60), (250, 196, 50), (70, 180, 90), (60, 120, 220), (240, 240, 236), (160, 90, 200), (250, 140, 60))
    for x0, z0 in shelf:
        for z in (3, 7, 11, 15): box(11, 2.4, 0.5, T(x0, y - 1.7, z0 + z), w, 0.08)
        for s in (-1, 1): box(0.6, 2.4, 16, T(x0 + s * 5.5, y - 1.7, z0 + 8), w, 0.08)
        if goods:
            for z in (3, 7, 11):
                for i in range(4):
                    c = mat(colors[rnd.randrange(7)], 0.4, studs=0.6); x = x0 - 4 + i * 2.7; k = rnd.uniform(0.8, 1.15)
                    if rnd.random() < 0.5: box(1.7 * k, 1.2, 2.4 * k, T(x, y - 1.8, z0 + z + 0.25 + 1.2 * k), c, 0.2)
                    else: ball(0.75 * k, T(x, y - 1.8, z0 + z + 0.2 + 0.8 * k), c); box(1.2 * k, 1, 1.2 * k, T(x, y - 1.8, z0 + z + 0.25 + 1.9 * k), c, 0.2)


class hero:
    """with hero(): everything that is made in here gets the white line. More than one group: hero(2), hero(3)"""
    def __init__(self, n=1): self.n = n
    def __enter__(self): self.old = set(bpy.data.objects)
    def __exit__(self, *e):
        for o in set(bpy.data.objects) - self.old: o["hero"] = self.n
def mask(out):
    """a second, very fast picture: heroes red, green or blue, all other things black. thumb_look.py makes the white line out of it"""
    s = bpy.context.scene; c = s.cycles; ms = []
    for i, k in enumerate(((0, 0, 0), (255, 0, 0), (0, 255, 0), (0, 0, 255))):
        m = bpy.data.materials.new("mask %d" % i); m.use_nodes = True; nt = m.node_tree
        for q in list(nt.nodes): nt.nodes.remove(q)
        e, q = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial"); e.inputs[0].default_value = rgb(k); nt.links.new(e.outputs[0], q.inputs[0]); ms.append(m)
    for o in list(s.objects):
        if o.type == "LIGHT" or o.name.startswith(("halo", "lens", "ray")): o.hide_render = True; continue
        if o.type not in ("MESH", "CURVE", "FONT"): continue
        m = ms[o.get("hero", 0)]
        if not o.material_slots: o.data.materials.append(m)
        for q in o.material_slots: q.link = "OBJECT"; q.material = m
    s.world = bpy.data.worlds.new("black"); s.world.use_nodes = True
    next(n for n in s.world.node_tree.nodes if n.type == "BACKGROUND").inputs[1].default_value = 0
    s.camera.data.dof.use_dof = False; s.view_settings.view_transform = "Standard"; s.view_settings.exposure = 0
    c.samples, c.use_adaptive_sampling, c.use_denoising, c.max_bounces = 12, False, False, 0; s.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)


SCENES = {}
def scene(fn): SCENES[fn.__name__] = fn; return fn
exec(compile(open(os.path.join(HERE, "thumb_scenes.py"), encoding="utf-8").read(), "thumb_scenes.py", "exec"))

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1:]
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    o = dict(q.split("=", 1) for q in a[3:] if "=" in q)
    os.makedirs(WORK, exist_ok=True)
    more = SCENES[a[0]](o) or {}
    render(a[1], len(a) > 2 and a[2] == "final", **more)
    mask(a[1].replace(".raw.png", ".mask.png"))
