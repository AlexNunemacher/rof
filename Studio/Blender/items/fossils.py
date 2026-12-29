"""Fossils. Photos: References/Item Photos/<Name>"""
from rof import *
import numpy as np
from mathutils import geometry

STEEL, LIGHTSTEEL, DARKSTEEL, INK, WHITE = (142, 147, 156), (172, 177, 185), (104, 109, 120), (20, 21, 26), (236, 232, 224)
GOLD, DEEPGOLD, BLACK, WALNUT = (222, 158, 52), (196, 128, 24), (32, 33, 40), (84, 50, 34)

# ------------------------------------------------------------------ tools of this file
def slices(o, planes, keep=None):
    """cuts new edges into a mesh along planes (point, normal), so that paint = has straight borders. Takes nothing away. keep(middle, normal): only these faces are cut"""
    o = bake(o)
    bm = bmesh.new(); bm.from_mesh(o.data)
    for p, n in planes:
        bm.normal_update()
        f = [q for q in bm.faces if keep is None or keep(q.calc_center_median(), q.normal)]
        geom = list({v for q in f for v in q.verts}) + list({e for q in f for e in q.edges}) + f
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=p, plane_no=n, dist=1e-4)
    bm.to_mesh(o.data); bm.free()
    return o
def hit(o, eye, to):
    """where a line from eye towards the point to meets the object: place, normal"""
    eye, to = Vector(eye), Vector(to)
    tree = BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    p, n, _, _ = tree.ray_cast(eye, (to - eye).normalized())
    if p is None: raise Exception("hit: nothing there at %s" % (tuple(round(q, 2) for q in to),))
    return p, n
def lay_on(o, p, n, up=V(0, 1, 0), lift=0):
    """puts something that was drawn facing +z onto a surface at p with the normal n"""
    n = n.normalized(); x = up.cross(n).normalized(); y = n.cross(x)
    M = Matrix((x, y, n)).transposed().to_4x4(); M.translation = p + n * lift
    return move(o, M)

# ------------------------------------------------------------------ MEGABITE: the tooth of the giant shark
@item("megabite", "Megabite Tooth", "Fossils", "Rare", yaw=14, row=15)
def megabite(m):
    BLUE, LIGHT, EDGE, DEEP = (90, 110, 136), (116, 134, 158), (166, 178, 192), (70, 88, 114)
    ROOT, ROOTL, ROOTD = (104, 78, 58), (126, 98, 74), (82, 60, 46)
    tooth = m.limb("Tooth", (0, 1.8, 0), "turn y 9 8")
    lay = at(0, 4.3, 0.1, rx=-5)
    def add(o, *a, limb=tooth, **k): return m.add(move(o, lay), *a, limb=limb, **k)
    inv = lay.inverted()
    # the crown: level by level a lens, sharp at both sides, round in front, flatter behind
    TOP, BASE = 16.6, 4.6
    W = [(0, 0.16), (0.02, 0.66), (0.06, 1.2), (0.15, 1.86), (0.3, 2.72), (0.5, 3.8), (0.7, 5.0), (0.85, 6.0), (1, 7.05)]
    wide = lambda t: next(lerp(a[1], b[1], (t - a[0]) / (b[0] - a[0])) for a, b in zip(W, W[1:]) if t <= b[0] + 1e-9)
    U = [-1, -0.8, -0.55, -0.32, -0.12, 0.12, 0.32, 0.55, 0.8, 1]
    fat = lambda t: (0.12 + 1.75 * t ** 0.6) * (1 - 0.4 * min(1, max(0, (t - 0.83) / 0.13))) # thinner where it sits in the root
    bend = lambda t: 0.5 * (1 - t) ** 2 # the tip leans to the viewer
    def skin(t, u, back=False): return V(u * wide(t), lerp(TOP, BASE, t), bend(t) + (-0.62 if back else 1) * fat(t) * max(0, 1 - u * u) ** 0.7)
    secs = []
    for t in (0, 0.02, 0.06, 0.13, 0.22, 0.32, 0.42, 0.52, 0.62, 0.72, 0.82, 0.92, 1): secs.append([skin(t, u) for u in U] + [skin(t, u, True) for u in U[-2:0:-1]])
    def enamel(p, n):
        q = inv @ p; t = (TOP - q.y) / (TOP - BASE); u = q.x / max(wide(min(1, max(0, t))), 0.1)
        if abs(u) > 0.8 or t < 0.05: return EDGE
        k = next(i for i, a in enumerate(U[1:]) if u <= a)
        return (EDGE, LIGHT, BLUE, LIGHT, DEEP, BLUE, LIGHT, BLUE, EDGE)[k] if n.z > 0 else (EDGE, BLUE, LIGHT, BLUE, LIGHT, BLUE, LIGHT, BLUE, EDGE)[k]
    crown = loft(secs)
    add(crown, BLUE, "Gloss", paint=enamel, crease=40)
    # light growth lines that run up from the band
    lines = [tube([skin(t, u * lerp(0.7, 1, t)) + V(0, 0, 0.0) for t in np.linspace(t1, 0.74 + 0.1 * abs(u), 8)], [0.03] + [0.085] * 7, 6) for u, t1 in ((-0.62, 0.5), (-0.34, 0.34), (-0.02, 0.2), (0.3, 0.4), (0.6, 0.55))]
    add(join(lines), (214, 218, 222), "Gloss", small=True)
    # the saw edge
    def saw(s, t0, t1, n):
        out = []
        for i in range(n):
            a, b = skin(lerp(t0, t1, i / n), s), skin(lerp(t0, t1, (i + 1) / n), s)
            d = (b - a).normalized(); o = V(d.y, -d.x, 0) * (-1 if (V(d.y, -d.x, 0).x > 0) != (s > 0) else 1)
            mid = a.lerp(b, 0.5) + o * 0.27
            f, z = -o * 0.25, V(0, 0, 0.2)
            out.append(mesh([a + f + z, b + f + z, mid + z * 0.4, a + f - z, b + f - z, mid - z * 0.4], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]))
        return out
    m_saw = dict(crease=20)
    add(join(saw(-1, 0.07, 0.8, 15)), EDGE, "Gloss", **m_saw)
    add(join(saw(1, 0.07, 0.8, 15)), EDGE, "Gloss", when=m.real("seams"), **m_saw)
    add(join(saw(1, 0.07, 0.8, 15)[:8]), EDGE, "Gloss", when=m.fake("seams"), **m_saw)
    # the root: two lobes and an arch
    def ring(x, top, low, d): # a soft rectangle from low to top, d thick to both sides
        p = lambda v: math.copysign(abs(v) ** 0.52, v)
        return [(x, (top + low) / 2 + (top - low) / 2 * p(sin(a)), 0.1 + d * p(cos(a)) * (1 if cos(a) > 0 else 0.85)) for a in (2 * pi * k / 12 for k in range(12))]
    R = [(0, 7.9, 2.25, 1.8), (1.6, 7.5, 2.0, 1.8), (3.1, 6.9, 1.1, 1.8), (4.4, 6.35, 0.15, 1.7), (5.7, 5.85, -0.3, 1.5), (6.7, 5.1, 0.05, 1.15), (7.3, 3.5, 1.1, 0.45)]
    root = cage([ring(-x, t, b, d) for x, t, b, d in R[:0:-1]] + [ring(*q) for q in R], 2)
    root = warp(root, lambda p: p + V(0, 0, 1) * 0.12 * noise.noise(p * 0.7 + V(3, 1, 8)))
    def earth(p, n):
        v = noise.noise((inv @ p) * 0.42 + V(5, 0, 2))
        return ROOTL if v > 0.16 else ROOTD if v < -0.2 else ROOT
    add(copy(root), ROOT, "Smooth", paint=earth)
    # the dark band between them: a flat roof
    BAND = m.tone((46, 48, 56), (84, 54, 42))
    def roof(x):
        u = abs(x) / 6.6; return 5.7 + 2.2 * (1 - u ** 1.25), lerp(0.95, 0.3, u ** 1.4)
    def belt(x):
        y, h = roof(x); t = min(1, (TOP - y) / (TOP - BASE)); u = min(1, abs(x) / wide(t))
        f, b, k = skin(t, u).z, skin(t, u, True).z, 0.12 * (1 - (abs(x) / 6.6) ** 2)
        return [(x, y - h, f + 0.1 + k), (x, y - h * 0.4, f + 0.14 + k * 0.8), (x, y + h * 0.5, f + 0.1 + k * 0.3), (x, y + h, f - 0.02), (x, y + h, b + 0.02), (x, y + h * 0.5, b - 0.1 - k * 0.3), (x, y - h * 0.4, b - 0.14 - k * 0.8), (x, y - h, b - 0.1 - k)]
    add(loft([belt(x) for x in (-6.5, -5.8, -4.6, -3.4, -2.1, -0.9, 0, 0.9, 2.1, 3.4, 4.6, 5.8, 6.5)]), BAND, "Paint", crease=50)
    # five barnacles on the root
    shell = lathe([(0, 0), (0.56, 0), (0.5, 0.2), (0.34, 0.46), (0.22, 0.46), (0.16, 0.24), (0, 0.24)], 14)
    spots = [(-5.7, 1.7, 1.0), (-3.7, 4.0, 0.85), (-0.7, 3.9, 1.1), (2.4, 4.9, 0.9), (5.2, 2.5, 1.1)]
    def barnacle(q):
        p, n = hit(root, (q[0], q[1], 20), (q[0], q[1], 0))
        return lay_on(move(copy(shell), at(rx=90) @ Matrix.Scale(q[2] * 1.12, 4)), p, n, lift=-0.04)
    b = [barnacle(q) for q in spots]
    bpy.data.objects.remove(root, do_unlink=True)
    for i, o in enumerate(b): add(o, (234, 224, 200), "Smooth", **({"when": m.real("count")} if i == 3 else {}))
    # the stand: black, with water on top, and steel arms that hold the tooth
    m.add(lathe([(0, 0), (6.7, 0), (6.9, 0.25), (6.9, 1.25), (6.6, 1.6), (6.3, 1.6), (6.3, 1.4), (0, 1.4)], 56), BLACK, "Gloss")
    m.add(cyl(0, 1.3, 0, 12.7, 0.2, n=56), (22, 70, 112), "Gloss")
    arms = [tube([(0, 1.5, 0), (0, 3.4, 0), (0, 5.0, -0.1), (0, 7.5, -0.3)], 0.36, 12, soft=4), cyl(0, 1.55, 0, 2.0, 0.35, n=24, r=0.12)]
    for s in (-1, 1):
        arms.append(tube([(0, 3.7, 0), (s * 2.2, 3.55, 0), (s * 4.2, 3.6, 0.1), (s * 5.8, 4.0, 0.1)], 0.3, 10, soft=4))
        arms.append(tube([(s * 5.6, 4.0, -1.5), (s * 5.6, 3.85, 0), (s * 5.6, 4.05, 1.7), (s * 5.6, 5.0, 2.2)], 0.27, 10, soft=4))
    m.add(join(arms), DARKSTEEL, "Chrome", limb=tooth)
    # the fin that swims around it
    swim = m.limb("Fin", (0, 1.6, 0), "spin y 14")
    fin = curve([(1.2, 0, 0), (0.6, 0.62, 0), (-0.1, 1.2, 0), (-0.95, 1.55, 0)], 4) + curve([(-0.95, 1.55, 0), (-0.7, 0.95, 0), (-0.62, 0.45, 0), (-0.8, 0, 0)], 4)[1:]
    m.add(move(bevel(plate([(p.x, p.y) for p in fin], 0.36), 0.07, 2), (0, 1.38, 5.2)), (110, 118, 130), "Paint", limb=swim)
    m.add(move(plate(oval(2.9, 0.7, 24), 0.16), at(-0.35, 1.56, 5.2, rx=90)), (196, 214, 226), "Paint", limb=swim)
    # the plate
    m.add(box(0, 0.12, 6.75, 7.6, 1.36, 0.5, r=0.14), DEEPGOLD, "Chrome")
    m.text(0, 0.8, 7.05, 6.7, 1.05, "MEGABITE", "MEGABTIE", color=(36, 24, 18))
    m.add(box(0, 0.12, -6.75, 5.4, 1.36, 0.5, r=0.14), DEEPGOLD, "Chrome")
    m.text(0, 0.8, -7.05, 4.4, 0.95, "SHARK", color=(36, 24, 18), turn=rot(y=180))

# ------------------------------------------------------------------ BUZZ IN AMBER: a mosquito in a drop of tree resin
@item("buzzamber", "Buzz in Amber", "Fossils", "Epic", yaw=14, row=14)
def buzzamber(m):
    BUG, BUGL, STRIPE, WING, VEIN = (34, 21, 20), (50, 30, 25), (226, 182, 102), (246, 232, 196), (96, 58, 32)
    BARK, BARKD, WOOD, RING, MOSS = (94, 64, 46), (70, 46, 34), (208, 162, 102), (164, 114, 66), m.tone((100, 122, 40), (74, 118, 58))
    MY = 11.4
    piece = m.limb("Amber", (0, 3.0, 0), "turn y 13 9")
    # the amber: a polished drop, flatter from front to back, not quite even
    prof = [(0, -8.2), (2.6, -8.0), (5.2, -6.7), (6.9, -4.1), (7.4, -1.2), (6.75, 1.9), (5.2, 4.7), (3.3, 7.0), (1.6, 8.6), (0.5, 9.2), (0, 9.25)]
    drop = lathe(prof, 40, soft=3)
    def shape(p): return V(p.x * 1.0 + 0.6 * sin(p.y * 0.34 + 0.4) + 0.35 * cos(p.z * 0.4) + 1.3 * max(0, (p.y - 2) / 7) ** 1.5 + 0.45 * noise.noise(V(p.x, p.y, 0) * 0.22 + V(2, 7, 1)), p.y + 0.25 * sin(p.x * 0.45), p.z * 0.6 * (1 + 0.05 * sin(p.x * 0.7 + 1)))
    drop = move(warp(drop, shape), (0, MY, 0))
    # hollow like a glass bowl: the far wall shines through behind the mosquito, so the honey color gets deep there and the mosquito stays clear.
    # One object on purpose: the export and the kit turn a body with a negative volume outwards again
    back = move(copy(drop), at(0, MY, 0) @ Matrix.Scale(0.985, 4) @ at(0, -MY, 0)); back.data.flip_normals()
    m.add(join(drop, back), (236, 130, 4), "Gloss", t=0.5, limb=piece, crease=60)
    # the mosquito, from the side, the head to the left
    B = at(0.15, MY - 0.1, 0.5) @ Matrix.Scale(1.06, 4)
    def bug(o, *a, limb=piece, **k): m.add(move(o, B), *a, limb=limb, **k)
    tail = [(-0.1, 1.25, 0), (0.8, 1.05, 0), (1.9, 0.5, 0), (2.9, -0.25, 0), (3.7, -1.15, 0), (4.05, -1.75, 0)]
    way = curve(tail, 8); rad = [lerp(a, b, s / 8) for a, b in zip((0.5, 0.78, 0.86, 0.74, 0.48), (0.78, 0.86, 0.74, 0.48, 0.12)) for s in range(8)] + [0.12]
    body = tube(way, rad, 16)
    def stripes(p, n):
        q = B.inverted() @ p
        i = min(range(len(way)), key=lambda k: (way[k] - q).length_squared)
        return STRIPE if i % 8 in (4, 5, 6) and i > 3 else BUG
    bug(body, BUG, "Gloss", paint=stripes)
    bug(join(pillow(-0.95, 1.35, 0, 2.1, 1.95, 1.65, 2.3, n=22), ball(-2.35, 0.95, 0, 1.15, 1.15, 1.15, n=18), tube([(-1.8, 1.15, 0), (-2.2, 1.0, 0)], 0.36, 10)), BUGL, "Gloss")
    bug([ball(-2.55, 1.05, s * 0.36, 0.78, 0.86, 0.66, n=16) for s in (-1, 1)], (112, 26, 24), "Glossy")
    bug(tube([(-2.75, 0.65, 0), (-3.7, -0.35, 0), (-4.75, -1.5, 0)], [0.17, 0.12, 0.07], 8), BUG, "Gloss")
    # feathery feelers
    fe = []
    for s in (-1, 1):
        w = curve([(-2.7, 1.45, s * 0.2), (-3.5, 2.35, s * 0.5), (-4.6, 2.7, s * 0.7)], 5)
        fe.append(tube(w, 0.08, 6))
        for i in range(2, len(w) - 1, 2):
            t = (w[i + 1] - w[i - 1]).normalized(); nn = V(-t.y, t.x, 0)
            fe += [tube([w[i], w[i] + (nn * k + t * 0.6) * 0.55], 0.055, 5) for k in (-1, 1)]
    bug(join(fe), BUG, "Smooth")
    # six long legs with two bends each
    legs = [[(-1.5, 0.6, 0.5), (-2.9, -0.7, 1.1), (-3.3, -3.1, 1.0), (-4.1, -3.9, 0.9)], [(-1.4, 0.6, -0.3), (-2.0, -1.5, -0.9), (-2.0, -4.0, -0.9), (-2.7, -5.0, -0.8)],
        [(-0.9, 0.5, 0.6), (-0.5, -1.7, 1.3), (-0.8, -4.2, 1.2), (-0.2, -5.2, 1.1)], [(-0.7, 0.5, -0.3), (0.7, -1.3, -0.9), (0.9, -4.0, -0.9), (1.6, -4.8, -0.8)],
        [(-0.4, 0.6, 0.6), (1.5, -1.8, 1.3), (2.2, -3.9, 1.2), (3.1, -4.4, 1.0)], [(-0.3, 0.8, -0.3), (2.5, 1.7, -1.1), (4.5, -0.9, -1.1), (4.9, -2.6, -1.0)]]
    def leg(q):
        a, b, c, d = [Vector(p) for p in q]
        return join(tube([a, a.lerp(b, 0.5), b], [0.2, 0.17, 0.14], 8), tube([b, c], [0.14, 0.11], 8), tube([c, c.lerp(d, 0.6), d], [0.11, 0.09, 0.07], 7), ball(*b, 0.33, n=8), ball(*c, 0.26, n=8))
    bug(join([leg(q) for i, q in enumerate(legs) if i != 3]), BUG, "Smooth")
    bug(leg(legs[3]), BUG, "Smooth", when=m.real("count"))
    # two wings with veins
    def wing(L, a, z, k=1):
        out = [(p.x * k, p.y) for p in curve([(0, 0, 0), (1.2, 0.5, 0), (2.9, 0.92, 0), (4.4, 0.75, 0), (5.0, 0.15, 0), (4.4, -0.5, 0), (2.8, -0.72, 0), (1.1, -0.36, 0)], 4, True)]
        M = at(-0.75, 2.05, z, rz=a)
        v = [tube([(0.2 * k, 0, 0), (1.6 * k, q * 0.6, 0), (3.2 * k, q, 0), (4.5 * k, q * 0.9, 0)], 0.075, 6, soft=3) for q in (0.6, 0.1, -0.42)]
        return move(plate(out, 0.12), M), move(join(v), M)
    near, far = m.limb("WingNear", tuple(B @ V(-0.75, 2.05, 0.35)), "turn z 5 6 shake", up=piece), m.limb("WingFar", tuple(B @ V(-0.75, 2.05, -0.35)), "turn z -5 6 shake", up=piece)
    for z, a, l, sets in ((0.45, 26, near, ((None, 1),)), (-0.45, 62, far, ((m.real("seams"), 1), (m.fake("seams"), 0.68)))):
        for when, k in sets:
            w, v = wing(5, a, z, k)
            bug(w, WING, "Smooth", limb=l, when=when); bug(v, VEIN, "Smooth", limb=l, when=when)
    # bubbles and a few crumbs of bark
    bub = [(-2.7, 4.5, 0.5, 0.62), (-1.4, 5.6, 0.2, 0.4), (4.7, 2.6, 0.7, 0.7), (4.0, 3.9, 0.3, 0.42), (-5.3, -2.4, 0.6, 0.46), (3.6, -5.6, 0.6, 0.5), (0.2, 6.3, 0.2, 0.44)]
    m.add(join([ball(x, MY + y, z, d, n=14) for x, y, z, d in bub]), (255, 226, 150), "Glossy", limb=piece)
    m.add(join([move(box(0, 0, 0, 0.42, 0.22, 0.2, r=0.05, seg=1), at(x, MY + y, z, rz=a, ry=a)) for x, y, z, a in ((5.3, -1.5, 0.3, 30), (-4.6, -5.0, 0.2, 70), (2.0, 5.6, -0.4, 10), (0.9, 7.6, 0.1, 120))]), BARKD, "Smooth", limb=piece, small=True)
    # the stand: a slice of a pine trunk
    def rough(p):
        a = atan2(p.z, p.x); r = sqrt(p.x ** 2 + p.z ** 2)
        k = 1 + (0.035 * sin(a * 7) + 0.025 * sin(a * 12 + 1)) * min(1, r / 6)
        return V(p.x * k * 1.14, p.y, p.z * k * 0.92)
    slab = warp(lathe([(0, 0), (6.5, 0), (6.85, 0.35), (6.9, 1.7), (6.6, 2.15), (0, 2.15)], 60), rough)
    m.add(slab, BARK, "Smooth", paint=lambda p, n: BARKD if n.y < 0.5 and sin(atan2(p.z / 0.92, p.x / 1.14) * 15) > 0.35 else BARK, crease=30)
    m.add(warp(cyl(0, 2.0, 0, 12.3, 0.35, n=60), rough), WOOD, "Smooth")
    m.add([warp(lathe([(r, 2.3), (r + 0.26, 2.3), (r + 0.26, 2.42), (r, 2.42)], 48, close=True), rough) for r in (5.3, 4.5)], RING, "Smooth")
    # moss that holds the amber
    lumps = [(cos(radians(a)) * 3.9, 2.75 + (0.25 if i % 2 else 0), sin(radians(a)) * 2.5, 2.5 - 0.35 * (i % 3), 1.75 - 0.2 * (i % 2)) for i, a in enumerate(range(0, 360, 30))]
    m.add(join([pillow(x, y, z, d, h, d * 0.95, 2.4, n=14) for x, y, z, d, h in lumps] + [pillow(0, 2.7, 0, 7.4, 1.5, 4.6, 2.4, n=20)]), MOSS, "Smooth")
    # a pine cone
    cone = [pillow(0, 0.95, 0, 1.25, 1.9, 1.25, 2.2, n=14)]
    for lv, (y, r, n, s) in enumerate(((0.25, 0.42, 7, 0.9), (0.68, 0.6, 8, 1.0), (1.12, 0.52, 7, 0.9), (1.52, 0.3, 5, 0.75))):
        sc = move(pillow(0, 0, 0, 0.62 * s, 0.2, 0.7 * s, 2.6, n=8), at(0, y, r, rx=-32))
        cone.append(spin(sc, n, axis="y", start=lv * 23))
    m.add(move(join(cone), at(5.35, 3.15, 3.1, rx=8, rz=78, ry=35) @ at(0, -0.9, 0)), (136, 88, 52), "Smooth", crease=50)
    # the plate
    m.add(box(0, 0.32, 6.35, 8.6, 1.4, 0.5, r=0.14), DEEPGOLD, "Chrome")
    m.text(0, 1.02, 6.65, 7.8, 1.0, "BALTIC AMBER", "BATLIC AMBER", color=(44, 26, 18))
    m.add(box(0, 0.32, -6.75, 6.6, 1.4, 0.5, r=0.14), DEEPGOLD, "Chrome")
    m.text(0, 1.02, -7.05, 5.6, 0.9, "TREE RESIN", color=(44, 26, 18), turn=rot(y=180))

# ------------------------------------------------------------------ STANLEY REX: the skull of a T. rex on its museum stand
# Traced from the photo side.jpg (1200 x 900, the nose is on the right there and on the left here). 56 points of the photo = 1 unit
class Bone:
    """a flat bone with openings, drawn from the side in points of the photo, puffed up and bent around a path seen from above (x, half width)"""
    def __init__(b, outline, holes, path, lean, y0, step=0.5, rim=0.24, fat=0.3, grid=0.86, off=0.0):
        b.y0, b.lean, b.rim, b.fat, b.off = y0, lean, rim, fat, off
        w = curve([(x, z, 0) for x, z in path], 10)
        b.px = np.array([p.x for p in w]); b.pz = np.array([p.y for p in w])
        b.ps = np.concatenate([[0], np.cumsum(np.hypot(np.diff(b.px), np.diff(b.pz)))])
        b.loops = []
        for l in [outline] + list(holes):
            q = curve([(*b.flat(*p), 0) for p in l], 5, True)
            q = np.array([(p.x, p.y) for p in q]); r = np.vstack([q, q[:1]])
            d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(r, axis=0).T))]); n = max(8, int(round(d[-1] / step)))
            t = np.linspace(0, d[-1], n, endpoint=False)
            b.loops.append(np.stack([np.interp(t, d, r[:, 0]), np.interp(t, d, r[:, 1])], 1))
        b.a = np.vstack(b.loops); b.b = np.vstack([np.roll(l, -1, 0) for l in b.loops])
        b.step, b.grid = step, grid
    def flat(b, px, py):
        x = (605 - px) / 56
        return float(np.interp(x, b.px, b.ps)), (450 - py) / 56
    def far(b, P): # how far from the border, and is it inside
        P = np.asarray(P, float).reshape(-1, 2); ab = b.b - b.a; L = (ab ** 2).sum(1) + 1e-12
        ap = P[:, None] - b.a[None]; t = np.clip((ap * ab[None]).sum(2) / L, 0, 1)
        d = np.sqrt((((ap - t[..., None] * ab[None]) ** 2).sum(2)).min(1))
        y, x = P[:, 1:2], P[:, 0:1]; up = (b.a[None, :, 1] > y) != (b.b[None, :, 1] > y)
        with np.errstate(divide="ignore", invalid="ignore"): cr = x < b.a[None, :, 0] + (y - b.a[None, :, 1]) / (b.b[None, :, 1] - b.a[None, :, 1]) * ab[None, :, 0]
        return d, ((up & cr).sum(1) % 2) == 1
    def frame(b, s):
        e = 0.05; P = lambda q: (np.interp(q, b.ps, b.px), np.interp(q, b.ps, b.pz))
        s0, s1 = max(0, s - e), min(b.ps[-1], s + e); p, q, r = P(s), P(s0), P(s1)
        t = Vector((r[0] - q[0], r[1] - q[1])).normalized()
        return p, (-t.y, t.x), t # place, outwards, backwards
    def out(b, s, y, h):
        (x, z), n, _ = b.frame(s); x, z = x + n[0] * h, z + n[1] * h + min(0, s)
        return V(x, y + b.y0, z * b.lean(x, y) + b.off)
    def high(b, d, s, y):
        k = max(0, 1 - d / b.rim / 1.6); t = min(1, d / 1.5)
        return b.rim * sqrt(max(0, 1 - k * k)) + b.fat * t * t * (3 - 2 * t) + (0.1 * noise.noise(V(s, y, 3) * 0.85) * min(1, d / 0.4))
    def on(b, px, py, lift=0): # a point on the outside
        s, y = b.flat(px, py); d, _ = b.far([(s, y)])
        return b.out(s, y, b.high(d[0], s, y) + lift)
    def body(b):
        pts, edges = [tuple(p) for l in b.loops for p in l], []
        i = 0
        for l in b.loops: edges += [(i + k, i + (k + 1) % len(l)) for k in range(len(l))]; i += len(l)
        more = []
        for l in b.loops:
            t = np.roll(l, -1, 0) - np.roll(l, 1, 0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], 1)
            for d in (0.11, 0.36):
                for sg in (-1, 1):
                    q = l + n * d * sg; f, ins = b.far(q); more.append(q[ins & (f > d * 0.93)])
        lo, hi = b.a.min(0), b.a.max(0); g = b.grid; G = []
        for r, y in enumerate(np.arange(lo[1], hi[1], g * 0.866)): G += [(x + (g / 2 if r % 2 else 0), y) for x in np.arange(lo[0], hi[0], g)]
        G = np.array(G); f, ins = b.far(G); more.append(G[ins & (f > 0.66)])
        ring = []
        for q in np.vstack(more):
            if all((q[0] - r[0]) ** 2 + (q[1] - r[1]) ** 2 > 0.035 for r in ring[-400:]): ring.append(tuple(q))
        v, _, fs, *_ = geometry.delaunay_2d_cdt([Vector(p) for p in pts + ring], edges, [], 0, 1e-5)
        v = np.array([tuple(p) for p in v]); d, _ = b.far(v); fs = [f for f in fs if len(f) == 3]
        _, ins = b.far([v[list(f)].mean(0) for f in fs])
        edge = d < 1e-3
        fs = [f for f, k in zip(fs, ins) if k and not all(edge[j] for j in f)]
        P, back = [], {}
        for (s, y), q in zip(v, d): P.append(b.out(s, y, 0 if q < 1e-3 else b.high(q, s, y)))
        for j, ((s, y), q) in enumerate(zip(v, d)):
            if edge[j]: back[j] = j
            else: back[j] = len(P); P.append(b.out(s, y, -0.75 * b.rim * sqrt(max(0, 1 - max(0, 1 - q / b.rim / 1.6) ** 2)) - 0.03))
        return clean(mesh(P, [tuple(f) for f in fs] + [tuple(back[j] for j in f)[::-1] for f in fs]))

@item("stanleyrex", "Stanley Rex", "Fossils", "Mythic", yaw=22, row=18)
def stanleyrex(m):
    BONE, LIGHT, DARK, DEEP = (146, 114, 82), (172, 140, 104), (114, 86, 62), (74, 56, 44)
    TROOT, TTIP, STAND = (78, 56, 42), (32, 29, 33), (30, 31, 36)
    Y0 = 11.1
    X = lambda px: (605 - px) / 56
    Y = lambda py: Y0 + (450 - py) / 56
    table = lambda T: (lambda x: float(np.interp(x, [a for a, _ in T], [b for _, b in T])))
    # ---------------- the upper skull
    TOP = table([(X(a), (450 - b) / 56) for a, b in ((1165, 345), (1145, 320), (1100, 285), (1040, 245), (960, 206), (850, 201), (700, 190), (600, 165), (540, 130), (475, 98), (400, 72), (330, 68), (270, 108), (215, 140), (150, 230))])
    NARROW = table([(-10, 0.3), (-8, 0.32), (-6, 0.4), (-3, 0.42), (0, 0.5), (1.5, 0.62), (3.5, 0.62), (5.5, 0.6), (9, 0.6)])
    def lean(x, y):
        t = min(1, max(0, (y - 0.1) / max(0.5, TOP(x) - 0.1))); return lerp(1, NARROW(x), t ** 1.25)
    path = [(-10, 0), (-9.88, 0.75), (-9.5, 1.3), (-8.8, 1.78), (-7.8, 2.15), (-6.2, 2.45), (-4, 2.7), (-1.5, 3.0), (1, 3.55), (3, 4.15), (5, 4.65), (7, 4.85), (9.2, 4.6)]
    outline = [(110, 446), (128, 415), (150, 385), (160, 330), (148, 268), (138, 240), (150, 205), (178, 170), (215, 138), (262, 108), (300, 80), (340, 66), (400, 72), (438, 92), (452, 116), (468, 98), (495, 103), (540, 130), (600, 165), (650, 182), (700, 190), (780, 198), (850, 201), (905, 203), (955, 205), (1000, 222), (1060, 256), (1110, 290), (1146, 322), (1163, 350), (1166, 385), (1164, 425), (1140, 436), (1120, 418), (1095, 430), (1040, 448), (960, 462), (880, 470), (800, 475), (715, 472), (650, 456), (605, 432), (560, 416), (520, 402), (480, 412), (430, 436), (350, 446), (260, 452), (190, 450)]
    nostril = [(930, 226), (1000, 241), (1060, 276), (1110, 316), (1132, 352), (1122, 372), (1090, 362), (1042, 334), (985, 296), (940, 258)]
    window = [(548, 206), (610, 216), (660, 222), (700, 238), (735, 270), (748, 305), (738, 340), (706, 368), (655, 386), (605, 374), (568, 350), (530, 322), (518, 290), (536, 246)]
    small = [(818, 270), (842, 284), (846, 306), (824, 326), (792, 346), (770, 338), (770, 312), (788, 286)]
    orbit = [(394, 146), (425, 140), (458, 152), (476, 178), (478, 225), (462, 268), (440, 302), (432, 332), (412, 326), (420, 285), (442, 250), (420, 222), (396, 196)]
    behind = [(288, 132), (250, 136), (204, 170), (176, 214), (194, 244), (238, 254), (250, 282), (222, 312), (194, 340), (180, 378), (232, 392), (278, 368), (300, 312), (310, 250), (304, 186)]
    up = Bone(outline, [nostril, window, small, orbit, behind], path, lean, Y0)
    def colors(bone, inv, k=1.0):
        def f(p, n):
            q = inv @ p; s = float(np.interp(q.x, bone.px, bone.ps)); _, o, _ = bone.frame(s); r = inv.to_3x3() @ n
            if r.x * o[0] + abs(r.z) * (1 if r.z * q.z > 0 else -1) * o[1] < -0.15: return shade(DEEP, 1.15)
            a = noise.noise(V(q.x, q.y, abs(q.z) * 0.4) * 0.5 + V(4, 1, 7)) + 0.35 * noise.noise(q * 1.3)
            return shade(LIGHT if a > 0.2 else DARK if a < -0.22 else BONE, k)
        return f
    I = Matrix.Identity(4)
    m.add(both(up.body(), "z"), BONE, "Smooth", paint=colors(up, I), crease=50)
    # the small window is filled up with plaster in the fake
    m.add(both(Bone([(822, 256), (854, 276), (858, 308), (830, 338), (790, 358), (758, 346), (758, 308), (778, 276)], [], path, lean, Y0, rim=0.12, fat=0.1).body(), "z"), LIGHT, "Smooth", when=m.fake("seams"), crease=50)
    # the roof: nose bone, forehead, crest and the back of the head
    HALF = table([(-10, 0.2), (-9.2, 0.42), (-8, 0.62), (-6.3, 0.95), (-3, 1.15), (0, 1.5), (1.6, 2.1), (3.2, 2.35), (4.4, 1.5), (5.6, 0.75), (6.8, 1.3), (8.0, 2.5)])
    secs = []
    for px in (1150, 1125, 1095, 1060, 1010, 955, 900, 840, 770, 700, 640, 590, 540, 500, 460, 420, 380, 340, 300, 262, 225, 190, 165):
        x = X(px); y, w = Y0 + TOP(x), HALF(x); h = 0.34 if x < -6.5 else 0.42
        b = 0.12 * noise.noise(V(x * 0.9, 0, 5))
        secs.append([(x, y - h * 1.3, 0), (x, y - h * 1.2, w * 0.6), (x, y - h * 0.7, w * 0.95), (x, y - h * 0.1, w), (x, y + h * 0.3 + b, w * 0.7), (x, y + h * 0.42 - b, 0), (x, y + h * 0.3 + b, -w * 0.7), (x, y - h * 0.1, -w), (x, y - h * 0.7, -w * 0.95), (x, y - h * 1.2, -w * 0.6)])
    tint = lambda p, n: (lambda a: LIGHT if a > 0.18 else DARK if a < -0.2 else BONE)(noise.noise(p * 0.55 + V(1, 6, 2)))
    m.add(cage(secs, 1), BONE, "Smooth", paint=tint, crease=50)
    # rough bumps over the eyes
    def lump(px, py, z, sx, sy, sz, rz=0, rx=0):
        o = warp(pillow(0, 0, 0, sx, sy, sz, 2.3, n=14), lambda p: p * (1 + 0.16 * noise.noise(p * 1.9 + V(px, py, 0) * 0.37)))
        return move(o, at(X(px), Y(py), z, rx=rx, rz=rz))
    m.add(both(join(lump(494, 112, 2.05, 1.8, 0.62, 1.1, 24), lump(392, 80, 2.5, 2.4, 0.7, 1.3, 6), lump(322, 82, 2.3, 1.6, 0.55, 1.1, -20)), "z"), LIGHT, "Smooth", paint=tint, crease=50)
    # inside: braincase, back of the head, palate, the knob for the neck
    inner = [pillow(X(312), Y(222), 0, 6.8, 2.2, 2.2, 2.6, n=16), pillow(X(180), Y(245), 0, 0.9, 3.9, 5.2, 3.2, n=16), ball(X(152), Y(270), 0, 1.1, 1.0, 1.0, n=12)]
    pal = []
    for px, k in ((1120, 0.5), (1040, 0.72), (940, 0.74), (820, 0.7), (700, 0.62), (580, 0.55), (460, 0.5), (360, 0.55), (280, 0.6)):
        x = X(px); w = float(np.interp(x, up.px, up.pz)) * k; y = Y(415 if px > 600 else lerp(415, 372, (600 - px) / 320))
        pal.append([(x, y - 0.18, -w), (x, y + 0.1, -w), (x, y + 0.5, -w * 0.35), (x, y + 0.5, w * 0.35), (x, y + 0.1, w), (x, y - 0.18, w), (x, y + 0.12, w * 0.35), (x, y + 0.12, -w * 0.35)])
    inner.append(loft(pal))
    inner += [move(pillow(0, 0, 0, 1.0, 2.5, 0.8, 2.4, n=14), at(X(436), Y(438), s * 2.5, rz=-38, rx=s * 8)) for s in (-1, 1)]
    inner += [tube([(X(172), Y(300), s * 3.3), (X(150), Y(350), s * 3.6), (X(126), Y(405), s * 3.95), (X(98), Y(440), s * 4.1)], [0.4, 0.42, 0.5, 0.62], 10, soft=3) for s in (-1, 1)]
    m.add(join(inner), DEEP, "Smooth", paint=lambda p, n: shade(DEEP, 1.25) if noise.noise(p * 0.6) > 0.12 else DEEP, crease=50)
    # ---------------- the lower jaw, a bit more closed than in the photo
    JP = (X(80), Y(470), 0)
    jaw = m.limb("Jaw", JP, "turn z 6 7 up")
    J = at(*JP, rz=-1) @ Matrix.Translation(-Vector(JP)); JI = J.inverted()
    jpath = [(-8.15, 0), (-8.05, 0.6), (-7.7, 1.05), (-7, 1.42), (-5.5, 1.86), (-3, 2.3), (0, 2.8), (3, 3.35), (6, 3.75), (8.5, 4.0), (10.2, 4.05)]
    joutline = [(46, 505), (55, 470), (85, 448), (125, 452), (180, 448), (250, 447), (330, 459), (400, 474), (462, 503), (520, 540), (565, 562), (610, 598), (660, 638), (725, 660), (800, 671), (870, 673), (950, 674), (1012, 681), (1052, 688), (1062, 705), (1056, 738), (1034, 768), (990, 802), (940, 822), (880, 821), (800, 803), (720, 787), (640, 777), (560, 776), (480, 781), (392, 779), (335, 758), (280, 716), (220, 676), (160, 630), (108, 585), (68, 566), (45, 540)]
    slot = [(290, 640), (335, 652), (392, 646), (440, 618), (474, 606), (492, 624), (486, 662), (470, 698), (430, 690), (392, 700), (345, 694), (308, 678)]
    dot = [(248 + 19 * cos(a), 537 + 19 * sin(a)) for a in (2 * pi * k / 8 for k in range(8))]
    low = Bone(joutline, [slot, dot], jpath, lambda x, y: lerp(0.9, 1, min(1, max(0, (y + 6.6) / 5))), Y0)
    def add(o, *a, **k): return m.add(move(o, J), *a, limb=jaw, **k)
    add(both(low.body(), "z"), BONE, "Smooth", paint=colors(low, JI, 0.95), crease=50)
    add(both(lump(78, 482, 3.95, 1.7, 1.5, 1.6), "z"), DARK, "Smooth", crease=50)
    # ---------------- the teeth: curved backwards, brown at the root, black at the tip
    def tooth(b, s, y, L, down, inside=0.05):
        """down = -1 hangs, 1 stands"""
        (x, z), n, t = b.frame(s); r = min(0.44, 0.1 + 0.118 * L)
        at_ = V(x - n[0] * inside, y, z - n[1] * inside); bk = V(t.x, 0, t.y); o = V(n[0], 0, n[1])
        way = [at_ - V(0, down * 0.45, 0), at_ + V(0, down * L * 0.25, 0) - bk * L * 0.02 + o * 0.03 * L, at_ + V(0, down * L * 0.62, 0) + bk * L * 0.05 + o * 0.04 * L, at_ + V(0, down * L * 0.88, 0) + bk * L * 0.18 + o * 0.02 * L, at_ + V(0, down * L, 0) + bk * L * 0.27]
        w = curve(way, 2); R = [r, r, r, r * 0.95, r * 0.84, r * 0.66, r * 0.46, r * 0.27, 0.05]
        cutp = 4 # from here on the tip is black
        return tube(w[:cutp + 1], R[:cutp + 1], 7), tube(w[cutp:], [q * 1.03 for q in R[cutp:]], 7)
    def rows(b, list_, down, border):
        out = []
        for px, L in list_:
            s = px if px < 5 else b.flat(px, 0)[0]; q = (605 - 56 * np.interp(s, b.ps, b.px))
            out.append(tooth(b, s, Y(border(q)), L / 56, down))
        return out
    T = table([(-1166, 432), (-1095, 432), (-1040, 450), (-960, 463), (-880, 471), (-800, 476), (-715, 473), (-650, 457)])
    upper = rows(up, [(0.4, 86), (1.2, 100), (2.0, 122), (1076, 158), (1014, 184), (950, 96), (890, 142), (832, 62), (780, 112), (730, 78), (686, 56)], -1, lambda px: T(-px))
    m.add(both(join([a for a, _ in upper]), "z"), TROOT, "Gloss", crease=60)
    m.add(both(join([a for _, a in upper]), "z"), TTIP, "Gloss", crease=60)
    D = table([(-1062, 692), (-1012, 681), (-950, 674), (-870, 673), (-800, 671), (-725, 660), (-660, 638)])
    lower = rows(low, [(1046, 76), (1008, 96), (964, 128), (912, 108), (858, 136), (804, 110), (753, 74), (706, 98), (662, 70)], 1, lambda px: D(-px))
    GAP = 5 # the sixth one from the front, on the side of the viewer
    for k, c in ((0, TROOT), (1, TTIP)):
        all_ = [q[k] for q in lower]; one = all_.pop(GAP); far = mirror(one, "z")
        o = both(join(all_), "z")
        add(join(o, far), c, "Gloss", crease=60); add(one, c, "Gloss", when=m.real("count"), crease=60)
    # small nerve holes and old cracks
    def dots(b, list_): return both(join([lay_on(ball(0, 0, 0, d * 1.15, d * 0.95, 0.14, n=6), b.on(px, py), V(0, 0.05, 1), lift=0.0) for px, py, d in list_]), "z")
    m.add(dots(up, [(px, 446 + (6 if px < 900 else -2) - (px > 1000) * 14 + 5 * sin(px), 0.24 + 0.05 * sin(px * 3)) for px in range(690, 1090, 36)] + [(px, 408 + 9 * sin(px * 0.7), 0.2) for px in range(720, 1060, 62)] + [(330, 302, 0.34), (548, 178, 0.36), (1125, 390, 0.26), (1090, 378, 0.24)]), DEEP, "Smooth", small=True)
    add(dots(low, [(px, 706 + (px - 700) * 0.02 + 4 * sin(px), 0.22 + 0.04 * sin(px * 2)) for px in range(690, 1030, 34)] + [(565, 652, 0.4), (980, 760, 0.24), (1010, 735, 0.24), (940, 775, 0.22), (170, 522, 0.42)]), DEEP, "Smooth", small=True)
    def crack(b, pts, r=0.055): return tube([b.on(p.x, p.y, -0.005) for p in curve(pts, 4)], r, 5)
    m.add(both(join(crack(up, [(1085, 366), (1040, 330), (985, 296), (925, 262), (880, 232), (800, 216), (720, 205)]), crack(up, [(560, 368), (590, 392), (640, 404), (668, 446)]), crack(up, [(300, 338), (330, 360), (390, 368), (420, 350)]), crack(up, [(478, 322), (500, 350), (556, 366)]), crack(up, [(210, 396), (250, 410), (330, 420)]), crack(up, [(900, 330), (930, 370), (925, 405)]), crack(up, [(1000, 340), (990, 380), (1010, 420)])), "z"), shade(DEEP, 0.95), "Smooth", small=True)
    add(both(join(crack(low, [(150, 575), (230, 610), (290, 628)]), crack(low, [(528, 556), (512, 588), (482, 598)]), crack(low, [(462, 704), (430, 735), (408, 772)]), crack(low, [(560, 700), (680, 730), (800, 742), (900, 752)]), crack(low, [(330, 480), (380, 520), (450, 545), (500, 572)])), "z"), shade(DEEP, 0.95), "Smooth", small=True)
    # ---------------- the stand
    m.add(move(bevel(plate(rect(18.6, 9.0, 1.2, 6), 1.5), 0.16, 2), at(0, 0.75, 0, rx=90)), STAND, "Gloss")
    m.add(move(plate(rect(18.8, 9.2, 1.3, 6), 0.22), at(0, 0.42, 0, rx=90)), DEEPGOLD, "Chrome")
    ROCK = m.tone((156, 84, 56), (158, 97, 57))
    def rough(p):
        if p.y < 0.2: return p
        return V(p.x + 0.2 * noise.noise(p * 0.8), p.y * (0.75 + 0.45 * noise.noise(V(p.x * 0.33, 2, p.z * 0.45))) - 0.05 * p.z, p.z + 0.2 * noise.noise(p * 0.8 + V(9, 0, 0)))
    m.add(move(warp(pillow(0, 0, 0, 17.4, 1.9, 7.7, 5, n=26), rough), (0, 1.35, 0)), ROCK, "Smooth", crease=25)
    # a footprint of the same animal in the rock: three toes with claws and the heel
    toe = lambda a, l: move(plate([(p.x, p.y) for p in curve([(-0.3, 0, 0), (-0.42, l * 0.45, 0), (-0.24, l * 0.8, 0), (0, l * 1.12, 0), (0.24, l * 0.8, 0), (0.42, l * 0.45, 0), (0.3, 0, 0)], 3, True)], 0.3), at(rz=a))
    track = [move(join(toe(0, 1.75), toe(42, 1.45), toe(-42, 1.45), move(plate(oval(1.15, 1.0, 20), 0.3), (0, -0.1, 0.01))), at(x, y, z, rx=-90 + 6, ry=0) @ rot(z=r)) for x, y, z, r in ((-4.4, 2.32, 2.0, 62), (4.6, 2.32, 2.3, 74))]
    m.add(track, (92, 52, 42), "Smooth", crease=40)
    steel = [cyl(X(440), 1.6, 0, 0.95, Y(225) - 1.6, n=20), cyl(X(440), 2.0, 0, 2.6, 0.45, n=28, r=0.12), cyl(X(440), Y(430), 0, 1.5, 0.5, n=20, r=0.1), cyl(X(745), 1.6, 0, 0.6, Y(420) - 1.6, n=16), cyl(X(745), 1.95, 0, 1.7, 0.4, n=24, r=0.1), cyl(X(745), Y(434), 0, 1.6, 0.3, n=20, r=0.08)]
    m.add(join(steel), STAND, "Gloss")
    m.add(join([move(cyl(0, 0, 0, 0.42, 0.24, n=6), (X(440) + 0.95 * cos(a), 2.4, 0.95 * sin(a))) for a in (pi / 4 + pi / 2 * k for k in range(4))] + [cylZ(JP[0], JP[1], s * 4.75, 0.8, 0.5, n=20, r=0.1) for s in (-1, 1)]), LIGHTSTEEL, "Chrome")
    # two museum lamps that shine up
    lampl = m.limb("Light", (0, 2, 3.5), "glow 0.45 4")
    for x in (-7.4, 7.4):
        M = at(x, 2.75, 3.2, rx=-24, rz=-x * 3)
        m.add(join(move(lathe([(0, -0.55), (0.42, -0.5), (0.6, -0.1), (0.66, 0.5), (0.56, 0.5), (0.5, 0.3), (0, 0.3)], 22), M), tube([(x, 1.7, 3.2), (x, 2.4, 3.2)], 0.2, 10), cyl(x, 1.7, 3.2, 1.0, 0.35, n=18)), STAND, "Gloss")
        m.add(move(ball(0, 0.32, 0, 1.0, 0.3, 1.0, n=16), M), (216, 150, 70), "Neon", limb=lampl)
    # the plates
    m.add(box(0, 0.12, 4.6, 9.6, 1.3, 0.4, r=0.12), DEEPGOLD, "Chrome")
    m.text(0, 0.77, 4.85, 8.6, 1.0, "STANLEY REX", "STANELY REX", color=(36, 24, 18))
    m.add(box(0, 0.12, -4.6, 7.6, 1.3, 0.4, r=0.12), DEEPGOLD, "Chrome")
    m.text(0, 0.77, -4.85, 6.6, 0.95, "HELL CREEK", color=(36, 24, 18), turn=rot(y=180))
