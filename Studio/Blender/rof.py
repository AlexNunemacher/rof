"""REAL OR FAKE - collectibles made in Blender.

How to work with it: HOW TO MODEL.md in this folder. An item is one Python function in items/<family>.py. run.sh builds it in Blender, checks it, takes
pictures and writes
    shapes/<id>.txt                     the points and triangles of every object
    parts/<id>.json                     what the item is made of: objects, colors, words, moving pieces, mistakes
    ../Builder/Blender<Family>.luau     the parts of a whole family for our kit (made from parts/*.json, never edit it by hand)
    ../../Art/Blender Models/<Name>.blend   the model itself, to open in Blender
Our kit (Builder/BlenderKit.luau) then lays the studs on it like on every other collectible.

SPACE   the same as in the kit: x = right, y = UP, z = towards the viewer. The item stands on y = 0, middle x = 0, z = 0. 14 to 24 units tall or long.
        So in the script everything lies on its back for Blender. The saved .blend stands upright.
"""
import warnings; warnings.filterwarnings("ignore")
import bpy, bmesh, math, json, os, sys, struct, base64, subprocess
from math import sin, cos, pi, sqrt, radians, degrees, atan2
from mathutils import Vector, Matrix, Euler, noise
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.dirname(HERE)
GAME = os.path.dirname(STUDIO)
KINDS = ("count", "color", "label", "seams")
MATS = ("Stud", "Smooth", "Paint", "Gloss", "Chrome", "Neon", "Flat", "Glossy")
WORDS = ("name", "title", "word", "letter", "number", "oneof", "hundred", "sign", "hit", "power")
ITEMS = {}


# ------------------------------------------------------------------ small helpers
def V(x, y=0, z=0): return Vector((x, y, z))
def rot(x=0, y=0, z=0):
    """turn in degrees: first around x, then y, then z"""
    return Euler((radians(x), radians(y), radians(z)), "XYZ").to_matrix().to_4x4()
def at(x=0, y=0, z=0, rx=0, ry=0, rz=0): return Matrix.Translation((x, y, z)) @ rot(rx, ry, rz)
def lerp(a, b, t): return a + (b - a) * t
def mix(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))
def shade(c, k): return tuple(max(0, min(255, v * k)) for v in c)

def _obj(me, name="part"):
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    return o
def _from_bm(bm, name="part"):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    return _obj(me, name)
def mesh(points, faces, name="part"):
    """own points and faces (faces = lists of numbers, seen from outside counter-clockwise; the export turns them outwards anyway)"""
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(p) for p in points], [], [tuple(f) for f in faces])
    me.update()
    o = _obj(me, name)
    outwards(o)
    return o
def bake(o):
    """applies modifiers and the place of the object: afterwards the points stand where one sees them"""
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    me.transform(o.matrix_world)
    new = _obj(me, o.name)
    if "letters" in o: new["letters"] = 1
    bpy.data.objects.remove(o, do_unlink=True)
    return new
def outwards(o):
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data); bm.free()
    return o
def move(o, m):
    """m = at(...) or rot(...) or any 4 x 4 matrix, or (x, y, z). Works on one object or a list. Gives it back"""
    if isinstance(o, (list, tuple)): return [move(q, m) for q in o]
    if not isinstance(m, Matrix): m = Matrix.Translation(m)
    o = bake(o)
    o.data.transform(m)
    if m.determinant() < 0: o.data.flip_normals()
    return o
def scale(o, x, y=None, z=None): return move(o, Matrix.Diagonal((x, x if y is None else y, x if z is None else z, 1)))
def copy(o, m=None):
    if isinstance(o, (list, tuple)): return [copy(q, m) for q in o]
    o2 = _obj(o.data.copy(), o.name)
    o2.matrix_world = o.matrix_world.copy()
    if "letters" in o: o2["letters"] = 1
    for md in o.modifiers:
        n = o2.modifiers.new(md.name, md.type)
        for p in md.bl_rna.properties:
            if not p.is_readonly and p.identifier not in ("name", "type"):
                try: setattr(n, p.identifier, getattr(md, p.identifier))
                except Exception: pass
    return move(o2, m) if m is not None else o2
def mirror(o, axis="x"):
    """a mirrored copy on the other side"""
    return copy(o, Matrix.Diagonal((-1 if axis == "x" else 1, -1 if axis == "y" else 1, -1 if axis == "z" else 1, 1)))
def both(o, axis="x"): return join([o, mirror(o, axis)])
def join(*list_):
    """several objects become one. Later colors by paint = or give every object to m.add by itself"""
    flat = []
    def walk(q):
        for x in q:
            if isinstance(x, (list, tuple)): walk(x)
            elif x is not None: flat.append(x)
    walk(list_)
    lettered = all("letters" in o for o in flat)
    bm = bmesh.new()
    for o in flat:
        o = bake(o)
        bm.from_mesh(o.data)
        bpy.data.objects.remove(o, do_unlink=True)
    r = _from_bm(bm)
    if lettered: r["letters"] = 1
    return r
def spin(o, n, axis="z", mid=(0, 0, 0), start=0, arc=360):
    """n copies in a circle as one object: teeth, spokes, beads, rivets. The first one is the drawn one turned by start"""
    step = arc / n if abs(arc) >= 359.9 else arc / max(n - 1, 1)
    out = []
    for i in range(n):
        out.append(copy(o, Matrix.Translation(mid) @ rot(**{"xyz"["xyz".index(axis)]: start + step * i}) @ Matrix.Translation(-Vector(mid))))
    bpy.data.objects.remove(o, do_unlink=True)
    return join(out)
def row(o, n, step):
    """n copies in a line, step = (x, y, z) from one to the next"""
    out = [copy(o, tuple(Vector(step) * i)) for i in range(n)]
    bpy.data.objects.remove(o, do_unlink=True)
    return join(out)
def warp(o, fn):
    """bends an object: fn(Vector) -> Vector for every point. Give it enough points first (cuts = or subdiv)"""
    o = bake(o)
    for v in o.data.vertices: v.co = fn(v.co.copy())
    o.data.update()
    return o
def smooth(o, levels=2, simple=False):
    """subdivision: rounds a rough cage"""
    md = o.modifiers.new("Sub", "SUBSURF"); md.levels = md.render_levels = levels
    md.subdivision_type = "SIMPLE" if simple else "CATMULL_CLARK"
    return bake(o)
def bevel(o, r, seg=3, angle=30):
    """rounds all edges that are sharper than angle"""
    if r <= 0: return o
    md = o.modifiers.new("Bevel", "BEVEL")
    md.width, md.segments, md.limit_method, md.angle_limit = r, seg, "ANGLE", radians(angle)
    md.use_clamp_overlap = True
    return bake(o)
def thick(o, t, offset=-1):
    """gives an open sheet a thickness. offset -1 = to the inside, 1 = to the outside"""
    md = o.modifiers.new("Solid", "SOLIDIFY"); md.thickness, md.offset = t, offset
    return bake(o)
def _boolean(a, b, op):
    b = join(b) if isinstance(b, (list, tuple)) else bake(b)
    a = bake(a)
    outwards(a); outwards(b)
    md = a.modifiers.new("Bool", "BOOLEAN"); md.operation, md.object, md.solver = op, b, "EXACT"
    r = bake(a)
    bpy.data.objects.remove(b, do_unlink=True)
    if len(r.data.polygons) == 0: raise Exception("cutting left nothing. Do the two shapes touch, and are both closed?")
    return r
def cut(a, b): return _boolean(a, b, "DIFFERENCE")      # a without b
def melt(a, b): return _boolean(a, b, "UNION")          # one closed body out of two
def common(a, b): return _boolean(a, b, "INTERSECT")    # only where both are
def fewer(o, ratio):
    """fewer triangles, 0 to 1"""
    md = o.modifiers.new("Dec", "DECIMATE"); md.ratio = ratio
    return bake(o)
def size(o):
    ps = [o.matrix_world @ v.co for v in o.data.vertices]
    lo = Vector([min(p[i] for p in ps) for i in range(3)]); hi = Vector([max(p[i] for p in ps) for i in range(3)])
    return lo, hi


# ------------------------------------------------------------------ shapes. y0 = the bottom, like in the kit
def box(cx, y0, cz, sx, sy, sz, r=0, seg=3, cuts=0, turn=None):
    """r = radius of the round edges. cuts = extra cuts per side, for warp and smooth"""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((sx, sy, sz, 1)), verts=bm.verts)
    if cuts: bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=cuts, use_grid_fill=True)
    o = _from_bm(bm)
    if r: o = bevel(o, min(r, sx * 0.499, sy * 0.499, sz * 0.499), seg)
    return move(o, Matrix.Translation((cx, y0 + sy / 2, cz)) @ (turn or Matrix()))
def _n(d, n): return n or (12 if d < 0.7 else 18 if d < 2 else 28 if d < 5 else 44) # so many points round things get by themselves
def _round(d, length, n, r, seg, d2):
    n = _n(max(d, d2 or 0), n)
    a, b = d / 2, (d if d2 is None else d2) / 2
    if r:
        r = min(r, length * 0.499, max(a, b) * 0.95)
        p = [(0, 0)] + [(max(a - r + r * sin(k / seg * pi / 2), 0), r - r * cos(k / seg * pi / 2)) for k in range(seg + 1)]
        p += [(max(b - r + r * cos(k / seg * pi / 2), 0), length - r + r * sin(k / seg * pi / 2)) for k in range(seg + 1)] + [(0, length)]
    else: p = [(0, 0), (a, 0), (b, length), (0, length)]
    return lathe(p, n)
def cyl(cx, y0, cz, d, h, n=None, r=0, seg=3, d2=None): return move(_round(d, h, n, r, seg, d2), (cx, y0, cz))                               # standing. d2 = diameter on top
def cylZ(cx, cy, cz, d, length, n=None, r=0, seg=3, d2=None): return move(_round(d, length, n, r, seg, d2), at(cx, cy, cz - length / 2, rx=90))   # facing the viewer, cz = its middle. d2 = diameter in front
def cylX(cx, cy, cz, d, length, n=None, r=0, seg=3, d2=None): return move(_round(d, length, n, r, seg, d2), at(cx - length / 2, cy, cz, rz=-90))  # lying across, cx = its middle. d2 = diameter on the right
def ball(cx, cy, cz, dx, dy=None, dz=None, n=None):
    """cx, cy, cz = the MIDDLE"""
    n = _n(max(dx, dy or 0, dz or 0), n)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=max(6, n // 2), radius=0.5)
    o = _from_bm(bm)
    return move(o, Matrix.Translation((cx, cy, cz)) @ Matrix.Diagonal((dx, dx if dy is None else dy, dx if dz is None else dz, 1)) @ rot(x=90))
def pillow(cx, cy, cz, sx, sy, sz, ex=3, ey=None, n=36):
    """soft cube to ball: ex, ey = 2 ball, 3 pillow, 5 soft cube, 10 nearly a cube. cx, cy, cz = the middle"""
    ey = ey or ex
    def p(v, e): return math.copysign(abs(v) ** (2 / e), v)
    pts, m = [], n // 2
    for i in range(m + 1):
        a = -pi / 2 + pi * i / m
        for k in range(n):
            b = 2 * pi * k / n
            pts.append((cx + p(cos(a), ey) * p(cos(b), ex) * sx / 2, cy + p(sin(a), ey) * sy / 2, cz + p(cos(a), ey) * p(sin(b), ex) * sz / 2))
    f = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(m) for k in range(n)]
    return clean(mesh(pts, f))
def clean(o, d=0.0005):
    """welds points that lie on top of each other"""
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=d)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=d)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data); bm.free()
    return o
def curve(points, n=8, closed=False):
    """a soft line through these points (2 or 3 numbers each), n steps between two of them"""
    P = [Vector(p) for p in points]
    k, out = len(P), []
    for i in range(k if closed else k - 1):
        a, b, c, d = (P[(i - 1) % k], P[i], P[(i + 1) % k], P[(i + 2) % k]) if closed else (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, k - 1)])
        for s in range(n):
            t = s / n
            out.append(0.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not closed: out.append(P[-1])
    return out
def lathe(profile, n=48, soft=0, arc=360, close=False):
    """turned around y. profile = [(radius, y), ...] from the bottom to the top. soft = 6: a soft line through the points. close = True: the profile is a closed loop (a ring, a cup wall)"""
    P = [(max(p[0], 0), p[1]) for p in (curve(profile, soft, close) if soft else profile)]
    full = abs(arc) >= 359.9
    m = n if full else n + 1
    pts = [(r * cos(radians(arc) * k / n), y, -r * sin(radians(arc) * k / n)) for r, y in P for k in range(m)]
    f, L = [], len(P)
    for i in range(L if close else L - 1):
        for k in range(n):
            a, b, k2 = i * m, ((i + 1) % L) * m, (k + 1) % m
            f.append((a + k, a + k2, b + k2, b + k))
    if not full: f += [tuple(i * m for i in range(L)), tuple(i * m + n for i in range(L))]
    elif not close: # flat lids where the line does not start or end in the middle
        if P[0][0] > 1e-4: f.append(tuple(range(m)))
        if P[-1][0] > 1e-4: f.append(tuple((L - 1) * m + k for k in range(m)))
    return clean(mesh(pts, f))
def plate(outline, depth, r=0, seg=2, holes=()):
    """a flat outline [(x, y), ...] with a thickness, z from -depth / 2 to depth / 2. r = round edges in front and at the back. holes = more outlines that are cut out"""
    from mathutils.geometry import tessellate_polygon
    def line(pts, hole): # no doubles, outside counter-clockwise, holes clockwise
        q = [Vector((p[0], p[1])) for p in pts]
        q = [p for i, p in enumerate(q) if (p - q[i - 1]).length > 1e-4]
        area = sum(a.x * b.y - b.x * a.y for a, b in zip(q, q[1:] + q[:1]))
        return q if (area > 0) != hole else q[::-1]
    def inset(q, d): # the line moved into the material
        out, k = [], len(q)
        for i in range(k):
            a, b = (q[i] - q[i - 1]).normalized(), (q[(i + 1) % k] - q[i]).normalized()
            na, nb = Vector((-a.y, a.x)), Vector((-b.y, b.x))
            m = na + nb
            m = m / max(m.length_squared / 2, 0.35) if m.length > 1e-6 else na
            out.append(q[i] + m * d)
        return out
    lines = [line(outline, False)] + [line(h, True) for h in holes]
    r = min(r, depth * 0.49)
    seg = max(seg, 1) if r > 0 else 0
    steps = [(0, depth / 2)] if not r else [(r - r * sin(pi / 2 * k / seg), depth / 2 - r + r * cos(pi / 2 * k / seg)) for k in range(seg + 1)] # from the front edge to the side
    steps = steps + [(d, -z) for d, z in reversed(steps)]
    pts, faces, first, last = [], [], [], []
    for q in lines:
        k, at0 = len(q), len(pts)
        for d, z in steps: pts += [(p.x, p.y, z) for p in (inset(q, d) if d > 1e-6 else q)]
        for a in range(len(steps) - 1):
            for b in range(k): faces.append((at0 + a * k + b, at0 + (a + 1) * k + b, at0 + (a + 1) * k + (b + 1) % k, at0 + a * k + (b + 1) % k))
        first += range(at0, at0 + k); last += range(at0 + (len(steps) - 1) * k, at0 + len(steps) * k)
    flat, n0 = [], 0
    for q in lines: flat.append([Vector((*pts[first[n0 + b]][:2], 0)) for b in range(len(q))]); n0 += len(q)
    cover = 0
    for t in tessellate_polygon(flat):
        a, b, c = [pts[first[x]] for x in t]
        cover += abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2
        faces += [tuple(first[x] for x in t), tuple(last[x] for x in reversed(t))]
    want = sum(sum(a.x * b.y - b.x * a.y for a, b in zip(q, q[1:] + q[:1])) / 2 for q in flat)
    if abs(cover - want) > 0.01 * abs(want) + 1e-3: raise Exception("plate: a hole touches another hole or the edge, the outline crosses itself, or r is too big for a narrow place")
    return clean(mesh(pts, faces), 1e-5)
def circle(d, n=48, cx=0, cy=0, a0=0, a1=360):
    """outline for plate. With a0 and a1 a piece of a circle (degrees, counter-clockwise from the right)"""
    full = abs(a1 - a0) >= 359.9
    return [(cx + cos(radians(a0 + (a1 - a0) * k / n)) * d / 2, cy + sin(radians(a0 + (a1 - a0) * k / n)) * d / 2) for k in range(n if full else n + 1)]
def oval(w, h, n=48, cx=0, cy=0, e=2):
    """outline: oval, with e = 4 a soft rectangle"""
    return [(cx + math.copysign(abs(cos(2 * pi * k / n)) ** (2 / e), cos(2 * pi * k / n)) * w / 2, cy + math.copysign(abs(sin(2 * pi * k / n)) ** (2 / e), sin(2 * pi * k / n)) * h / 2) for k in range(n)]
def rect(w, h, r=0, n=5, cx=0, cy=0):
    """outline: rectangle with round corners"""
    if r <= 0: return [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
    r = min(r, w / 2 - 1e-3, h / 2 - 1e-3)
    return [(cx + sx * (w / 2 - r) + cos(radians(a + 90 * k / n)) * r, cy + sy * (h / 2 - r) + sin(radians(a + 90 * k / n)) * r) for sx, sy, a in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for k in range(n + 1)]
def star(points, r1, r2, turn=90): return [(cos(radians(turn) + pi * k / points) * (r1 if k % 2 == 0 else r2), sin(radians(turn) + pi * k / points) * (r1 if k % 2 == 0 else r2)) for k in range(points * 2)]
def poly(n, d, turn=90): return [(cos(radians(turn) + 2 * pi * k / n) * d / 2, sin(radians(turn) + 2 * pi * k / n) * d / 2) for k in range(n)]
def gear(teeth, r1, r2):
    """outline of a cog wheel. r1 = outside, r2 = between the teeth"""
    out = []
    for i in range(teeth):
        for q, r in ((0, r2), (0.18, r1), (0.5, r1), (0.68, r2)): a = 2 * pi * (i + q) / teeth; out.append((cos(a) * r, sin(a) * r))
    return out
def tube(points, r, n=12, closed=False, soft=0, flat=1):
    """a pipe along these points. r = radius or a list with one radius per point. soft = 6: a soft line through the points. flat = height / width of the cross section. The ends are closed"""
    if soft:
        if isinstance(r, (list, tuple)):
            k = len(r)
            rr = [lerp(r[i], r[(i + 1) % k], s / soft) for i in range(k if closed else k - 1) for s in range(soft)] + ([] if closed else [r[-1]])
        else: rr = None
        points = curve(points, soft, closed)
        r = rr or r
    P = [Vector(p) for p in points]
    P = [p for i, p in enumerate(P) if i == 0 or (p - P[i - 1]).length > 1e-5] if not isinstance(r, (list, tuple)) else P
    k = len(P)
    R = r if isinstance(r, (list, tuple)) else [r] * k
    T = [((P[(i + 1) % k] - P[i - 1]) if closed else (P[min(i + 1, k - 1)] - P[max(i - 1, 0)])).normalized() for i in range(k)]
    up = Vector((0, 1, 0)) if abs(T[0].y) < 0.9 else Vector((1, 0, 0))
    side = T[0].cross(up).normalized()
    S = []
    for i in range(k): # the ring is carried along without twisting
        side = (side - T[i] * side.dot(T[i])).normalized()
        S.append(side)
    if closed: # and the last ring meets the first one
        s = (S[-1] - T[0] * S[-1].dot(T[0])).normalized()
        w = atan2(T[0].dot(s.cross(S[0])), s.dot(S[0]))
        S = [Matrix.Rotation(w * i / k, 3, T[i]) @ q for i, q in enumerate(S)]
    pts = []
    for i in range(k):
        b = T[i].cross(S[i])
        pts += [P[i] + (S[i] * cos(2 * pi * j / n) + b * sin(2 * pi * j / n) * flat) * R[i] for j in range(n)]
    f = [(i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + (j + 1) % n, ((i + 1) % k) * n + j) for i in range(k if closed else k - 1) for j in range(n)]
    if not closed: f += [tuple(range(n)), tuple((k - 1) * n + j for j in range(n))]
    return clean(mesh(pts, f), 1e-5)
def loft(sections, caps=True):
    """a body through own cross sections: lists of (x, y, z) with the same number of points, each one a closed ring"""
    n, k = len(sections[0]), len(sections)
    pts = [p for s in sections for p in s]
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(k - 1) for j in range(n)]
    if caps: f += [tuple(range(n)), tuple((k - 1) * n + j for j in range(n))]
    return clean(mesh(pts, f), 1e-5)
def cage(sections, levels=2, caps=True):
    """the same, but the sections are only a rough cage and get rounded: animals, bodies, shoes. 8 points per ring are enough"""
    return smooth(loft(sections, caps), levels)
def coil(p0, p1, r, wire, turns, n=8, per=14):
    """a spring or a curly cord from p0 to p1"""
    a, b = Vector(p0), Vector(p1)
    d = (b - a); u = d.normalized(); s = u.cross(Vector((0, 0, 1)) if abs(u.z) < 0.9 else Vector((1, 0, 0))).normalized(); t = u.cross(s)
    k = int(turns * per)
    return tube([a + d * i / k + (s * cos(2 * pi * i / per) + t * sin(2 * pi * i / per)) * r for i in range(k + 1)], wire, n)
FONT = {}
def letters(words, height, depth, r=0, font="C:/Windows/Fonts/arialbd.ttf", space=1.0):
    """raised letters, middle at 0, 0, front face at z = depth. For words that have to be a real part of the shape (cast metal, a neon sign). Painted words: m.text"""
    if font not in FONT: FONT[font] = bpy.data.fonts.load(font)
    cu = bpy.data.curves.new("letters", "FONT")
    cu.body, cu.font, cu.size, cu.align_x, cu.align_y, cu.resolution_u = words, FONT[font], height * 1.38, "CENTER", "CENTER", 3
    cu.extrude, cu.bevel_depth, cu.offset, cu.space_character = depth / 2 - r, r, -r, space
    o = bpy.data.objects.new("letters", cu)
    bpy.context.scene.collection.objects.link(o)
    o = clean(bake(o), 0.001)
    lo, hi = size(o)
    o = move(o, (-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, depth / 2))
    o["letters"] = 1
    return o


# ------------------------------------------------------------------ the item
class Tone:
    """a color that is another one in the fake"""
    def __init__(self, real, fake, kind="color"): self.real, self.fake, self.kind = tuple(real), tuple(fake), kind
class Model:
    def __init__(self, id, info): self.id, self.info, self.parts, self.texts, self.limbs, self.kinds, self.said = id, info, [], [], [], set(), []
    def tone(self, real, fake, kind="color"): self.kinds.add(kind); return Tone(real, fake, kind)
    def real(self, kind): self.kinds.add(kind); return (kind, False)    # when = m.real("count"): only the real one has this object
    def fake(self, kind): self.kinds.add(kind); return (kind, True)     # when = m.fake("count"): only a fake has it
    def limb(self, name, joint, idle, up=None, turn=None):
        """a piece that moves. joint = (x, y, z) in the item, idle = see HOW TO MODEL.md, for example "turn z 6 5". up = the piece it hangs on. turn = rot(...) for a tilted axis.
        Everything is still drawn where it stands in the item"""
        name = "".join(w[:1].upper() + w[1:] for w in name.split()) # no spaces: Shared/Spots.luau separates its words with them
        l = {"name": name, "m": Matrix.Translation(joint) @ (turn or Matrix()), "idle": idle, "up": up}
        self.limbs.append(l)
        return l
    def add(self, o, color, mat="Stud", limb=None, t=0, when=None, crease=38, paint=None, small=False):
        """color = (r, g, b), m.tone(real, fake), or anything when paint = function(middle of the face, its normal) -> color.
        mat = Stud Smooth (dull) Paint Gloss Chrome (shiny), never studs: Flat Glossy Neon. t = see-through 0 to 1. small = True: leave it out of the small shelf copy"""
        if isinstance(o, (list, tuple)):
            for q in o: self.add(q, color, mat, limb, t, when, crease, paint, small)
            return
        assert mat in MATS, "unknown material " + str(mat)
        if o.type != "MESH": raise Exception("only meshes, please: " + o.name)
        lettered = "letters" in o
        o = bake(o)
        self.parts.append({"o": o, "color": color, "mat": mat, "limb": limb, "t": t, "when": when, "crease": crease, "paint": paint, "small": small, "letters": lettered})
    def text(self, x, y, z, w, h, real, fake=None, color=(20, 21, 26), turn=None, limb=None, stroke=None, pad=0, font=None, kind="label", when=None):
        """painted words, sharp at every size, facing +z. turn = rot(...). Lift them 0.03 to 0.07 over the surface. fake = the words of the fake"""
        if fake is not None: self.kinds.add(kind)
        self.texts.append({"m": Matrix.Translation((x, y, z)) @ (turn or Matrix()), "w": w, "h": h, "real": real, "fake": fake, "color": color, "limb": limb, "stroke": stroke, "pad": pad, "font": font, "kind": kind, "when": when})
def item(id, name, family, level, yaw=20, row=None):
    def wrap(fn):
        assert id not in ITEMS, "two items are called " + id
        assert not any(w in id for w in WORDS), "the id " + id + " contains a word that the kit takes for letters"
        ITEMS[id] = ({"name": name, "family": family, "level": level, "yaw": yaw, "row": row}, fn)
        return fn
    return wrap


# ------------------------------------------------------------------ export
def _tri(p):
    bm = bmesh.new(); bm.from_mesh(p["o"].data)
    bmesh.ops.triangulate(bm, faces=bm.faces, quad_method="BEAUTY", ngon_method="BEAUTY")
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0006)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=0.0003)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.normal_update()
    gaps = [e for e in bm.edges if len(e.link_faces) == 1]
    if gaps and len(gaps) <= 12: # a crumb that fell out while welding
        bmesh.ops.holes_fill(bm, edges=gaps, sides=0)
        bmesh.ops.triangulate(bm, faces=bm.faces)
    openEdges = sum(1 for e in bm.edges if len(e.link_faces) == 1)
    if openEdges == 0 and bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update()
    bm.verts.ensure_lookup_table(); bm.verts.index_update()
    v = [x.co.copy() for x in bm.verts]
    f = [tuple(x.index for x in q.verts) for q in bm.faces]
    c = [(q.calc_center_median(), q.normal.copy()) for q in bm.faces]
    bm.free()
    return v, f, c, openEdges
def _rgb(c): return [int(max(0, min(255, round(v)))) for v in c]
def _tone(c): return {"k": c.kind, "r": _rgb(c.real), "f": _rgb(c.fake)} if isinstance(c, Tone) else _rgb(c)
def _cf(m): return [round(v, 5) for v in (m[0][3], m[1][3], m[2][3], m[0][0], m[0][1], m[0][2], m[1][0], m[1][1], m[1][2], m[2][0], m[2][1], m[2][2])]
def export(m):
    say, tris, lines, parts = m.said, 0, [], []
    index = {id(l): i + 1 for i, l in enumerate(m.limbs)}
    lo, hi = Vector((1e9,) * 3), Vector((-1e9,) * 3)
    for i, p in enumerate(m.parts):
        v, f, c, openEdges = _tri(p)
        if not f: say.append(f"PROBLEM: object {i + 1} has no triangles"); continue
        if openEdges: say.append(f"OPEN: object {i + 1} ({p['mat']}, color {p['color'] if not isinstance(p['color'], Tone) else 'tone'}, around {tuple(round(x, 1) for x in sum(v, Vector()) / len(v))}) has {openEdges} open edges. Close it, or give it a thickness with thick()")
        if len(v) > 60000: raise Exception("object with more than 60000 points")
        tris += len(f)
        for q in v:
            for k in range(3): lo[k] = min(lo[k], q[k]); hi[k] = max(hi[k], q[k])
        inv = p["limb"]["m"].inverted() if p["limb"] else Matrix()
        w = [inv @ q for q in v]
        a = Vector([min(q[k] for q in w) for k in range(3)]); b = Vector([max(q[k] for q in w) for k in range(3)])
        s = Vector([max(b[k] - a[k], 1e-6) for k in range(3)])
        colors, face = [], bytearray()
        if p["paint"]:
            seen = {}
            for mid, n in c:
                t = p["paint"](mid, n)
                key = json.dumps(_tone(t))
                if key not in seen: seen[key] = len(colors); colors.append(_tone(t))
                face.append(seen[key])
            if len(colors) > 250: raise Exception("too many colors in one object")
        else: colors.append(_tone(p["color"]))
        raw = struct.pack("<II6fB3x", len(v), len(f), *a, *s, 1 if len(colors) > 1 else 0)
        raw += b"".join(struct.pack("<3H", *[int(round((q[k] - a[k]) / s[k] * 65535)) for k in range(3)]) for q in w)
        raw += b"".join(struct.pack("<3H", *t) for t in f)
        if len(colors) > 1: raw += bytes(face)
        name = f"{m.id}.{'letter' if p['letters'] else 'p'}{i + 1}"
        lines.append(name + " " + base64.b64encode(raw).decode())
        q = {"s": name, "m": p["mat"], "c": colors, "e": p["crease"]}
        if p["limb"]: q["l"] = index[id(p["limb"])]
        if p["t"]: q["t"] = p["t"]
        if p["when"]: q["w"] = [p["when"][0], p["when"][1]]
        if p["small"]: q["n"] = True
        parts.append(q)
    limbs = []
    for l in m.limbs:
        up = l["up"]
        assert up is None or id(up) in index and index[id(up)] < index[id(l)], "make the piece it hangs on first"
        q = {"n": l["name"], "a": _cf((up["m"].inverted() if up else Matrix()) @ l["m"]), "i": l["idle"]}
        if up: q["u"] = index[id(up)]
        limbs.append(q)
    texts = []
    for t in m.texts:
        q = {"a": _cf((t["limb"]["m"].inverted() if t["limb"] else Matrix()) @ t["m"]), "w": t["w"], "h": t["h"], "r": t["real"], "c": _tone(t["color"]), "p": t["pad"]}
        if t["fake"] is not None: q["f"], q["k"] = t["fake"], t["kind"]
        if t["limb"]: q["l"] = index[id(t["limb"])]
        if t["stroke"]: q["o"] = _rgb(t["stroke"])
        if t["font"]: q["y"] = t["font"]
        if t["when"]: q["x"] = [t["when"][0], t["when"][1]]
        texts.append(q)
    d = hi - lo
    say.insert(0, f"{m.id}: {d.x:.1f} wide, {d.y:.1f} high, {d.z:.1f} deep, {len(parts)} objects, {tris / 1000:.1f} thousand triangles, {len(limbs)} moving pieces, {len(texts)} words")
    if abs(lo.y) > 0.05: say.append(f"PROBLEM: the lowest point is at y = {lo.y:.2f}, it must be 0")
    if abs(lo.x + hi.x) > 1.5: say.append(f"look: the middle is at x = {(lo.x + hi.x) / 2:.2f}, should be about 0")
    if max(d) > 28.5 or max(d) < 13: say.append(f"PROBLEM: the longest side is {max(d):.1f}, it should be 14 to 24 (long vehicles up to 28)")
    if tris > 34000: say.append("PROBLEM: more than 34 thousand triangles. Smaller n =, fewer levels, or fewer(o, 0.5)")
    if len(parts) > 120: say.append("PROBLEM: more than 120 objects. join() what has the same color and moves together")
    if len(limbs) > 25: say.append("PROBLEM: more than 25 moving pieces")
    if not limbs: say.append("PROBLEM: nothing moves")
    miss = [k for k in KINDS if k not in m.kinds]
    if miss: say.append("PROBLEM: the fake has no mistake for " + ", ".join(miss))
    with open(os.path.join(HERE, "shapes", m.id + ".txt"), "w", newline="\n") as h: h.write("\n".join(lines) + "\n")
    info = {"id": m.id, **{k: v for k, v in m.info.items() if v is not None}, "limbs": limbs, "parts": parts, "texts": texts, "tris": tris}
    with open(os.path.join(HERE, "parts", m.id + ".json"), "w", newline="\n") as h: json.dump(info, h, separators=(",", ":"))
    family(m.info["family"])
    return lo, hi
def family(name):
    """writes ../Builder/Blender<Family>.luau from parts/*.json, in the order of the levels"""
    order = ["Common", "Rare", "Epic", "Legendary", "Mythic"]
    q = []
    for f in sorted(os.listdir(os.path.join(HERE, "parts"))):
        if f.endswith(".json"):
            with open(os.path.join(HERE, "parts", f)) as h: d = json.load(h)
            if d["family"] == name: q.append(d)
    q.sort(key=lambda d: (order.index(d["level"]), d["id"]))
    text = "[\n" + ",\n".join(json.dumps(d, separators=(",", ":")) for d in q) + "\n]"
    out = f"-- REAL OR FAKE - {name}, made in Blender. Written by Studio/Blender/rof.py, never edit it by hand: change Studio/Blender/items/ and run run.sh\nreturn function(Items: any)\n\trequire(script.Parent.BlenderKit)(Items, [==[\n{text}\n]==])\nend\n"
    path = os.path.join(STUDIO, "Builder", "Blender" + "".join(w.capitalize() for w in name.split()) + ".luau")
    with open(path, "w", newline="\n") as h: h.write(out)
    if len(out) > 195000: print("PROBLEM: " + path + " has more than 195000 letters")


# ------------------------------------------------------------------ pictures
def nameless(path):
    """takes the name of the Windows user out of the folder names that Blender writes into its file: our page on GitHub is public"""
    import io, re, zstandard
    with open(path, "rb") as h: b = h.read()
    if b[:4] == b"\x28\xb5\x2f\xfd": b = zstandard.ZstdDecompressor().stream_reader(io.BytesIO(b), read_across_frames=True).read()
    b = re.sub(rb"(?i)([\\/]Users[\\/])([^\\/\0]+)", lambda q: q[1] + b"x" * len(q[2]), b)
    with open(path, "wb") as h: h.write(zstandard.ZstdCompressor(level=9).compress(b))

def _lin(v): v /= 255; return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
_mats = {}
def _material(col, mat, t, bump):
    key = (tuple(_rgb(col)), mat, round(t, 2))
    if key in _mats: return _mats[key]
    M = bpy.data.materials.new("%s %02x%02x%02x" % (mat, *key[0]))
    M.use_nodes = True
    nt = M.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    rgba = (*[_lin(v) for v in key[0]], 1)
    M.diffuse_color = rgba
    b.inputs["Roughness"].default_value = {"Chrome": 0.28, "Gloss": 0.25, "Glossy": 0.12, "Paint": 0.35}.get(mat, 0.6)
    b.inputs["Metallic"].default_value = 0.35 if mat == "Chrome" else 0
    if mat not in ("Flat", "Glossy", "Neon"):
        tex, co, mp, mx = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeMapping"), nt.nodes.new("ShaderNodeMix")
        tex.image = bpy.data.images.load(os.path.join(GAME, "Art", "Stud Textures", "StudItem_color.png"), check_existing=True)
        tex.projection, tex.projection_blend = "BOX", 0.05
        mp.inputs["Scale"].default_value = (1 / (4 * bump),) * 3
        mx.data_type, mx.blend_type = "RGBA", "MULTIPLY"
        mx.inputs["Factor"].default_value = 1
        nt.links.new(co.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
        a, bb = [s for s in mx.inputs if s.type == "RGBA"][:2]
        a.default_value = rgba
        nt.links.new(tex.outputs["Color"], bb)
        nt.links.new(next(s for s in mx.outputs if s.type == "RGBA"), b.inputs["Base Color"])
    else: b.inputs["Base Color"].default_value = rgba
    if mat == "Neon": b.inputs["Emission Color"].default_value = rgba; b.inputs["Emission Strength"].default_value = 1.6
    if t > 0.02:
        b.inputs["Alpha"].default_value = 1 - t
        try: M.surface_render_method = "BLENDED"
        except Exception: pass
    _mats[key] = M
    return M
def dress(m, fake, bump, shift=(0, 0, 0), collection=None):
    """puts the finished item with its materials into the scene, real or with all four mistakes"""
    C = collection or bpy.context.scene.collection
    out = []
    def col(c): return (c.fake if fake else c.real) if isinstance(c, Tone) else c
    for p in m.parts:
        if p["when"] and p["when"][1] != fake: continue
        me = p["o"].data.copy()
        o = bpy.data.objects.new(p["o"].name, me)
        C.objects.link(o)
        me.materials.clear()
        if p["paint"]:
            slots = {}
            me.update()
            for q in me.polygons:
                M = _material(col(p["paint"](q.center.copy(), q.normal.copy())), p["mat"], p["t"], bump)
                if M.name not in slots: slots[M.name] = len(slots); me.materials.append(M)
                q.material_index = slots[M.name]
        else: me.materials.append(_material(col(p["color"]), p["mat"], p["t"], bump))
        me.shade_auto_smooth(angle=radians(p["crease"])) if hasattr(me, "shade_auto_smooth") else None
        if not hasattr(me, "shade_auto_smooth"):
            for q in me.polygons: q.use_smooth = True
            try: me.set_sharp_from_angle(angle=radians(p["crease"]))
            except Exception: pass
        o.location = shift
        out.append(o)
    for t in m.texts:
        if t["when"] and t["when"][1] != fake: continue
        words = t["fake"] if fake and t["fake"] is not None else t["real"]
        cu = bpy.data.curves.new("words " + words, "FONT")
        f = "C:/Windows/Fonts/arialbd.ttf"
        if f not in FONT: FONT[f] = bpy.data.fonts.load(f)
        cu.body, cu.font, cu.align_x, cu.align_y, cu.size = words, FONT[f], "CENTER", "CENTER", 1
        o = bpy.data.objects.new("words", cu)
        C.objects.link(o)
        bpy.context.view_layer.update()
        k = min(t["w"] / max(o.dimensions.x, 0.01), t["h"] / 1.05)
        o.matrix_world = Matrix.Translation(shift) @ t["m"] @ Matrix.Diagonal((k, k, k, 1))
        cu.materials.append(_material(col(t["color"]), "Flat", 0, bump))
        out.append(o)
    return out
def _look(cam, eye, to):
    f = (Vector(eye) - Vector(to)).normalized()
    r = Vector((0, 1, 0)).cross(f)
    r = r.normalized() if r.length > 1e-4 else Vector((1, 0, 0))
    u = f.cross(r)
    M = Matrix((r, u, f)).transposed().to_4x4(); M.translation = eye
    cam.matrix_world = M
def _studio(size_px):
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE"
    try: s.eevee.taa_render_samples = 24
    except Exception: pass
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = *size_px, 100
    s.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("Sky"); s.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value, bg.inputs[1].default_value = (0.62, 0.72, 0.86, 1), 0.62
    for d, e in (((-0.55, -0.75, -0.6), 2.6), ((0.8, -0.1, -0.45), 0.7), ((0.2, -0.4, 0.9), 0.8)):
        l = bpy.data.lights.new("sun", "SUN"); l.energy, l.angle = e, 0.15
        o = bpy.data.objects.new("sun", l); s.collection.objects.link(o)
        o.matrix_world = Vector(d).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    c = bpy.data.cameras.new("cam"); c.lens = 60
    o = bpy.data.objects.new("cam", c); s.collection.objects.link(o); s.camera = o
    return s, o
def pictures(m, lo, hi, out, shots):
    """shots = list of (azimuth, height angle, zoom, (x, y, z) or None, fake)"""
    import tempfile
    mid, big = (lo + hi) / 2, max(hi - lo)
    bump = big / (m.info["row"] or 13)
    for p in m.parts: p["o"].hide_render = True
    gap = big * 6
    real, fake = dress(m, False, bump), dress(m, True, bump, (gap, 0, 0))
    many = len(shots) > 1
    s, cam = _studio((620, 550) if many else (1400, 1100))
    files = []
    d0 = (hi - lo).length * 1.62
    for i, (az, el, zoom, to, isFake) in enumerate(shots):
        t = Vector(to) if to else mid
        if isFake: t = t + Vector((gap, 0, 0))
        a, e = radians(az), radians(el)
        eye = t + Vector((sin(a) * cos(e), sin(e), cos(a) * cos(e))) * d0 / zoom
        _look(cam, eye, t)
        cam.data.clip_start, cam.data.clip_end = 0.05, 1000
        s.render.filepath = f"{out}_{i}.png"
        bpy.ops.render.render(write_still=True)
        files.append(s.render.filepath)
    if many:
        args = ["ffmpeg", "-nostdin", "-v", "error", "-y"]
        for f in files: args += ["-i", f]
        n, cols = len(files), 3 if len(files) > 4 else 2
        lay = "|".join(f"{(i % cols) * 620}_{(i // cols) * 550}" for i in range(n))
        subprocess.run(args + ["-filter_complex", f"xstack=inputs={n}:layout={lay}:fill=gray", "-frames:v", "1", "-q:v", "3", out + ".jpg"], check=True)
        for f in files: os.remove(f)
    else:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", files[0], "-q:v", "2", out + ".jpg"], check=True)
        os.remove(files[0])
    print("picture: " + os.path.abspath(out + ".jpg"))
    return real, fake
def save_blend(m, lo, hi):
    """the finished model, upright, in clean layers: real one, fake one, joints"""
    s = bpy.context.scene
    mine = {p["o"].name for p in m.parts}
    for o in list(bpy.data.objects):
        if o.name not in mine: bpy.data.objects.remove(o, do_unlink=True)
    big = max(hi - lo)
    up = rot(x=90)
    for label, isFake, dx in (("Real", False, 0), ("Fake", True, (hi.x - lo.x) * 1.3)):
        c = bpy.data.collections.new(label); s.collection.children.link(c)
        for o in dress(m, isFake, big / (m.info["row"] or 13), (0, 0, 0), c): o.matrix_world = Matrix.Translation((dx, 0, 0)) @ up @ o.matrix_world
    c = bpy.data.collections.new("Joints"); s.collection.children.link(c)
    for l in m.limbs:
        e = bpy.data.objects.new(f"{l['name']}: {l['idle']}", None); e.empty_display_size = big * 0.08
        c.objects.link(e); e.matrix_world = up @ l["m"]
    for p in m.parts: bpy.data.objects.remove(p["o"], do_unlink=True)
    folder = os.path.join(GAME, "Art", "Blender Models"); os.makedirs(folder, exist_ok=True)
    bpy.ops.outliner.orphans_purge(do_recursive=True)
    bpy.context.preferences.filepaths.save_version = 0
    path = os.path.join(folder, m.info["name"].replace(":", "").replace("/", "-") + ".blend")
    bpy.ops.wm.save_as_mainfile(filepath=path, compress=True)
    nameless(path)


# ------------------------------------------------------------------ what run.sh calls
def main(args):
    """<file> <id> [pictures|close az el zoom x y z [fake]|quick|save]"""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.scene.unit_settings.system = "NONE"
    path = os.path.join(HERE, "items", args[0] + ".py")
    sys.modules["rof"] = sys.modules[__name__] if __name__ != "__main__" else sys.modules["__main__"]
    space = {"__name__": args[0], "__file__": path}
    with open(path, encoding="utf8") as h: exec(compile(h.read(), path, "exec"), space)
    id = args[1]
    if id not in ITEMS: raise Exception("no item " + id + ". There are: " + ", ".join(ITEMS))
    info, fn = ITEMS[id]
    m = Model(id, info)
    fn(m)
    lo, hi = export(m)
    for s in m.said: print(s)
    what = args[2] if len(args) > 2 else "pictures"
    folder = os.path.join(STUDIO, "Export", "blender"); os.makedirs(folder, exist_ok=True)
    y = info["yaw"]
    if what == "pictures": pictures(m, lo, hi, os.path.join(folder, id), [(y, 14, 1, None, False), (y, 14, 1, None, True), (0, 4, 1, None, False), (y + 180, 16, 1, None, False), (y - 65, 10, 1, None, False), (y, 62, 1, None, False)])
    elif what == "close":
        n = [float(x) for x in args[3:9]]
        pictures(m, lo, hi, os.path.join(folder, id + "_close"), [(n[0], n[1], n[2], (n[3], n[4], n[5]) if len(n) > 5 else None, "fake" in args)])
    if what in ("pictures", "save"): save_blend(m, lo, hi)
    print("done")

if __name__ == "__main__":
    try: main(sys.argv[sys.argv.index("--") + 1:])
    except Exception:
        import traceback; traceback.print_exc(); print("FAILED"); sys.stdout.flush(); os._exit(1)
