"""Two more for old families: a paper crown and a crystal duck. Photos: References/Item Photos/<Name>"""
from rof import *

CREAM, GOLD, DEEP = (232, 220, 190), (212, 146, 40), (156, 92, 20)


# ------------------------------------------------------------------ a sheet of cardboard bent around the middle
def around(r, a, y): return V(sin(radians(a)) * r, y, cos(radians(a)) * r)  # a = 0 is the front, 90 the right side
def sheet(cols, r1, r2, rows=2, closed=False):
    """cols = [(angle, bottom, top), ...]: bent cardboard between the radii r1 and r2"""
    n, k = len(cols), rows + 1
    pts = [around(r, a, lerp(lo, hi, j / rows)) for r in (r1, r2) for a, lo, hi in cols for j in range(k)]
    def p(side, i, j): return side * n * k + (i % n) * k + j
    faces = []
    for i in range(n if closed else n - 1):
        for j in range(rows):
            faces += [(p(1, i, j), p(1, i + 1, j), p(1, i + 1, j + 1), p(1, i, j + 1)), (p(0, i, j), p(0, i, j + 1), p(0, i + 1, j + 1), p(0, i + 1, j))]
        faces += [(p(0, i, 0), p(0, i + 1, 0), p(1, i + 1, 0), p(1, i, 0)), (p(0, i, rows), p(1, i, rows), p(1, i + 1, rows), p(0, i + 1, rows))]
    if not closed:
        for i in (0, n - 1): faces += [(p(0, i, j), p(1, i, j), p(1, i, j + 1), p(0, i, j + 1)) for j in range(rows)]
    return mesh(pts, faces, "sheet")
def ribbon(a0, a1, y0, y1, r1, r2, n=60): return sheet([(lerp(a0, a1, i / n), y0, y1) for i in range(n + 1)], r1, r2, 1)
def scoop(a, b, sag, n):
    """points of a hollow arc from a to b, without b"""
    c = V((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) + V(b[1] - a[1], a[0] - b[0]).normalized() * sag
    return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * c.x + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * c.y + t * t * b[1]) for t in (i / n for i in range(n))]
def clover(k=0.0, foot=1.75):
    """outline of the clover on a point, middle at 0, 0. k = so much smaller all around"""
    out = []
    lobes = [(0, 0.84, 0.8), (-0.88, -0.14, 0.79), (0.88, -0.14, 0.79), (0, 0.1, 0.7)]
    for i in range(48):
        a = 2 * pi * i / 48 + 0.001
        d, far = (cos(a), sin(a)), 0
        for x, y, r in lobes:
            b = x * d[0] + y * d[1]; q = b * b - (x * x + y * y - (r - k) ** 2)
            if q > 0: far = max(far, b + sqrt(q))
        if d[1] < 0: far = max(far, min((foot - k) / -d[1], (0.6 - k) / max(abs(d[0]), 1e-4)))
        out.append((d[0] * far, d[1] * far))
    return out
def words_around(words, r, y, height, depth=0.16, gap=0.12):
    """raised letters around the crown -> list of objects, one for each letter that is not a space"""
    objs = [None if c == " " else letters(c, height, depth) for c in words]
    ws = [height * 0.4 if o is None else size(o)[1].x - size(o)[0].x for o in objs]
    a, out = -(sum(ws) + gap * (len(ws) - 1)) / 2, []
    for o, w in zip(objs, ws):
        t = degrees((a + w / 2) / r)
        if o is not None: out.append(move(o, Matrix.Translation(around(r, t, y)) @ rot(y=t)))
        a += w + gap
    return out


# BURGER CROWN: the paper crown of a burger restaurant, worn by a burger
@item("burgercrown", "Burger Crown", "Crowns", "Common", yaw=16)
def burgercrown(m):
    BAND, BUN, BLUE, GREEN = m.tone((166, 24, 30), (166, 26, 60)), (176, 98, 40), (28, 86, 178), (26, 118, 68)
    R, Y = 6.5, 6.5                     # outside of the cardboard, bottom of the crown
    # tray
    m.add(cyl(0, 0, 0, 17.4, 0.55, 56, r=0.18, seg=2), (150, 26, 30), "Gloss")
    m.add(move(lathe([(8.2, 0.5), (8.75, 0.5), (8.9, 0.95), (8.6, 1.05), (8.2, 0.7)], 56, close=True), (0, 0, 0)), (150, 26, 30), "Gloss")
    m.add(cyl(0, 0.5, 0, 16.1, 0.16, 56), CREAM, "Smooth")
    # burger: bun, patty, cheese, lettuce, tomato
    m.add(move(lathe([(0, 0), (6.9, 0), (7.45, 0.3), (7.6, 0.85), (7.5, 1.5), (0, 1.5)], 48, soft=2), (0, 0.6, 0)), shade(BUN, 1.12), "Stud")
    m.add(move(lathe([(0, 0), (6.95, 0), (7.4, 0.35), (7.4, 0.9), (7.0, 1.24), (0, 1.3)], 48, soft=2), (0, 1.95, 0)), (84, 44, 30), "Stud")
    cheese = move(box(0, 0, 0, 14.6, 0.22, 14.6, cuts=9), rot(y=45))
    m.add(warp(cheese, lambda v: V(v.x, v.y + 3.2 - 1.15 * max(0, sqrt(v.x * v.x + v.z * v.z) - 7.75), v.z) if sqrt(v.x * v.x + v.z * v.z) <= 8.3 else V(v.x * (8.3 + (sqrt(v.x * v.x + v.z * v.z) - 8.3) * 0.25) / sqrt(v.x * v.x + v.z * v.z), v.y + 3.2 - 0.63 - (sqrt(v.x * v.x + v.z * v.z) - 8.3) * 0.85, v.z * (8.3 + (sqrt(v.x * v.x + v.z * v.z) - 8.3) * 0.25) / sqrt(v.x * v.x + v.z * v.z))), (232, 152, 28), "Smooth")
    m.add(move(cyl(0, 0, 0, 15.2, 0.5, 44, r=0.18, seg=2), (0, 3.38, 0)), (176, 36, 28), "Smooth")
    leaf = lathe([(5.5, 0), (7.2, 0), (8.1, -0.05), (8.35, 0.12), (8.1, 0.3), (7.2, 0.3), (5.5, 0.3)], 90, close=True)
    def wave(v):
        r, a = sqrt(v.x * v.x + v.z * v.z), math.atan2(v.z, v.x)
        k = max(0, r - 7.0)
        return V(v.x * (1 + k * 0.022 * sin(9 * a)), v.y + 3.95 + k * 0.24 * sin(18 * a), v.z * (1 + k * 0.022 * sin(9 * a)))
    m.add(warp(leaf, wave), (74, 142, 40), "Smooth")
    top = [(0, 4.1), (7.3, 4.1), (7.75, 4.5), (7.7, 5.2), (7.2, 6.0), (6.45, 6.75), (5.4, 7.6), (3.8, 8.5), (1.9, 9.0), (0, 9.15)]
    m.add(lathe(top, 48, soft=2), BUN, "Stud")
    def bun(r): # height of the bun at the radius r
        for (r1, y1), (r2, y2) in zip(top[2:], top[3:]):
            if r2 <= r <= r1: return lerp(y2, y1, (r - r2) / (r1 - r2 + 1e-6)), degrees(math.atan2(y2 - y1, r1 - r2))
        return top[-1][1], 0
    seeds = []
    for i in range(12): seeds.append((360 / 12 * i + 10 * (i % 2), 7.35 - 0.05 * (i % 3), i))
    for i in range(16): seeds.append((137.5 * i, 1.7 + 3.4 * sqrt(i / 16), i))
    q = []
    for a, r, i in seeds:
        y, tilt = bun(r)
        q.append(move(ball(0, 0, 0, 0.42, 0.24, 0.66, 8), Matrix.Translation(around(r, a, y + 0.03)) @ rot(y=a) @ rot(x=tilt) @ rot(y=50 * i)))
    m.add(join(q), (236, 214, 164), "Smooth", small=True)
    # the crown: white cardboard with the gold print on it, the cream edge stays free
    C = m.limb("Crown", (0, Y, 0), "turn y 9 7")
    half = 180 / 6 * pi / 180 * R
    pts = [(-half, 3.4), (-half + 0.4, 3.5), (-half + 0.72, 3.78)]
    pts += scoop((-2.42, 4.35), (-1.42, 5.3), 0.52, 6) + scoop((-1.42, 5.3), (-0.82, 6.6), 0.46, 6) + scoop((-0.82, 6.6), (-0.58, 8.0), 0.12, 4) + [(-0.58, 8.0)]
    pts += [(-x, y) for x, y in reversed(pts)]
    line = [(x + half * 2 * i, y) for i in range(6) for x, y in pts[:-1]]
    far = line[-20:] and [(x - half * 12, y) for x, y in line[-30:]] + line + [(x + half * 12, y) for x, y in line[:30]]
    def edge(x):
        for (x1, y1), (x2, y2) in zip(far, far[1:]):
            if x1 <= x <= x2: return lerp(y1, y2, (x - x1) / max(x2 - x1, 1e-6))
    def inner(x, k=0.22): return min(edge(x + k * sin(pi * i / 12)) - k * cos(pi * i / 12) for i in range(-6, 7))
    def deg(x): return degrees(x / R)
    m.add(sheet([(deg(x), Y, Y + y) for x, y in line], R - 0.3, R, 2, True), CREAM, "Smooth", limb=C)
    m.add(sheet([(deg(x), Y + 0.24, Y + inner(x)) for x, y in line], R - 0.1, R + 0.1, 2, True), GOLD, "Gloss", limb=C)
    # printed band with fine lines and blue gems
    B0, B1 = Y + 0.5, Y + 2.15
    m.add(ribbon(-148, 148, B0, B1, R, R + 0.17, 74), BAND, "Paint", limb=C)
    m.add(join(ribbon(-149, 149, B0 - 0.16, B0 + 0.06, R, R + 0.24, 74), ribbon(-149, 149, B1 - 0.06, B1 + 0.16, R, R + 0.24, 74)), DEEP, "Gloss", limb=C)
    def gem(shape, a, y, r, depth=0.3): # a flat cut stone: outline, small step inwards
        w = [Vector((x, y_, 0)) for x, y_ in shape]
        n = len(w)
        o = mesh([*[(p.x, p.y, 0) for p in w], *[(p.x, p.y, depth * 0.4) for p in w], *[(p.x * 0.55, p.y * 0.55, depth) for p in w]],
            [tuple(range(n))[::-1], tuple(range(2 * n, 3 * n))] + [(i + k * n, (i + 1) % n + k * n, (i + 1) % n + (k + 1) * n, i + (k + 1) * n) for k in (0, 1) for i in range(n)])
        return move(o, Matrix.Translation(around(r, a, y)) @ rot(y=a))
    diamond = [(0.95, 0), (0, 0.62), (-0.95, 0), (0, -0.62)]
    right, wrong = [52, 78, 104, 130], [56, 91, 126]
    ym = (B0 + B1) / 2
    def set_(angles): return join(*[gem([(x * 1.22, y * 1.24) for x, y in diamond], a, ym, R + 0.1, 0.2) for a in angles]), join(*[gem(diamond, a, ym, R + 0.2, 0.36) for a in angles])
    for when, angles in ((None, [-a for a in right]), (m.real("count"), right), (m.fake("count"), wrong)):
        f, g = set_(angles)
        m.add(f, CREAM, "Gloss", limb=C, when=when)
        m.add(g, BLUE, "Gloss", limb=C, when=when)
    # the words, two letters change places
    good, bad = words_around("BURGER CROWN", R + 0.1, ym, 1.0), words_around("BURGER CORWN", R + 0.1, ym, 1.0)
    m.add(join(good[:7] + good[9:]), (244, 214, 140), "Flat", limb=C)
    m.add(join(good[7:9]), (244, 214, 140), "Flat", limb=C, when=m.real("label"))
    m.add(join(bad[7:9]), (244, 214, 140), "Flat", limb=C, when=m.fake("label"))
    # the round sign with a burger on the front point
    S = Y + 4.05
    m.add(cylZ(0, S, R - 0.02, 3.2, 0.5, 40, r=0.08, seg=1), CREAM, "Gloss", limb=C)
    m.add(cylZ(0, S, R + 0.05, 2.72, 0.5, 36), (166, 24, 30), "Gloss", limb=C)
    def icon(shape, d, color): m.add(move(plate(shape, 0.3, r=0.04, seg=1), (0, S, R + 0.05 + d)), color, "Flat", limb=C)
    icon([(cos(pi * i / 14) * 0.88, 0.2 + sin(pi * i / 14) * 0.72) for i in range(15)], 0.26, (232, 152, 48))
    icon([(-0.98, 0.12)] + [(-0.98 + 1.96 * i / 12, -0.16 + (0.12 if i % 2 else 0)) for i in range(13)] + [(0.98, 0.12)], 0.25, (92, 160, 52))
    icon(rect(1.8, 0.24, 0.1, 3, 0, -0.32), 0.26, (92, 48, 32))
    icon(rect(1.76, 0.36, 0.16, 3, 0, -0.7), 0.26, (232, 152, 48))
    m.add(join(*[move(ball(x, S + y, R + 0.46, 0.16, 0.1, 0.08, 6), (0, 0, 0)) for x, y in ((-0.4, 0.48), (0, 0.66), (0.4, 0.48))]), CREAM, "Flat", limb=C)
    # green ovals on the other points
    ring = [(cos(2 * pi * i / 12) * 0.62, sin(2 * pi * i / 12) * 0.86) for i in range(12)]
    others = [60, 120, 180, 240, 300]
    m.add(join(*[gem([(x * 1.32, y * 1.24) for x, y in ring], a, Y + 4.15, R + 0.02, 0.2) for a in others]), DEEP, "Gloss", limb=C)
    m.add(join(*[gem(ring, a, Y + 4.15, R + 0.1, 0.4) for a in others]), GREEN, "Gloss", limb=C)
    # clovers with a red gem, they nod
    for i in range(6):
        a = 60 * i
        k = Matrix.Translation(around(R - 0.12, a, Y + 9.05)) @ rot(y=a)
        L = m.limb("Clover" + str(i + 1), tuple(around(R - 0.12, a, Y + 7.7)), "turn x 4 %.3g sine %.3g" % (2.6, i * 0.35), up=C, turn=rot(y=a))
        m.add(move(plate(clover(), 0.44), k), CREAM, "Smooth", limb=L)
        m.add(move(plate(clover(0.15), 0.3), k @ at(z=0.16)), GOLD, "Gloss", limb=L)
        g = gem(poly(8, 0.98, 22.5), 0, 0, 0, 0.34)
        m.add(move(g, k @ at(y=0.12, z=0.28)), (176, 20, 26), "Gloss", limb=L)
        m.add(move(plate(circle(1.3, 16), 0.12), k @ at(y=0.12, z=0.33)), DEEP, "Gloss", limb=L)
    # the back: the end lies on top, its tab sits in a slot
    m.add(ribbon(152, 181, Y + 0.06, Y + 3.3, R + 0.02, R + 0.3, 8), CREAM, "Smooth", limb=C)
    m.add(ribbon(151.4, 179.2, Y + 0.3, Y + 3.06, R + 0.2, R + 0.38, 8), GOLD, "Gloss", limb=C)
    m.add(join(*[ribbon(a - 0.9, a + 0.9, Y + 0.72, Y + 2.7, R, R + 0.15, 1) for a in (193, 201, 209)]), (70, 34, 16), "Smooth", limb=C)
    tab = [(-1.0, -0.55), (0.1, -0.55), (0.35, -0.85), (0.8, -0.8), (1.06, -0.45), (1.06, 0.45), (0.8, 0.8), (0.35, 0.85), (0.1, 0.55), (-1.0, 0.55)]
    small = [(-1.0, -0.38), (0.18, -0.38), (0.43, -0.66), (0.72, -0.62), (0.88, -0.38), (0.88, 0.38), (0.72, 0.62), (0.43, 0.66), (0.18, 0.38), (-1.0, 0.38)]
    for when, turn in ((m.real("seams"), 0), (m.fake("seams"), 21)):
        k = Matrix.Translation(around(R + 0.2, 191.5, Y + 1.7)) @ rot(y=191.5) @ rot(z=turn)
        m.add(move(plate(tab, 0.2), k), CREAM, "Smooth", limb=C, when=when)
        m.add(move(plate(small, 0.12), k @ at(z=0.1)), GOLD, "Gloss", limb=C, when=when)


# ------------------------------------------------------------------ cut crystal
def cuts(rows, tip=True):
    """directions of the facets, left and right the same. rows = [(height angle, how many, turned by half a step), ...]"""
    out = [V(0, 1, 0), V(0, -1, 0)] if tip else []
    for up, n, half in rows:
        for i in range(n):
            a = 2 * pi * (i + (0.5 if half else 0)) / n
            out.append(V(sin(a) * cos(radians(up)), sin(radians(up)), cos(a) * cos(radians(up))))
    return out
FINE = [(0, 11, False), (33, 10, True), (-33, 10, True), (64, 6, False), (-64, 6, False)]
COARSE = [(0, 9, False), (34, 8, True), (-34, 8, True), (66, 5, False), (-66, 5, False)]
SMALL = [(0, 6, False), (42, 5, True), (-42, 5, True)]
def crystal(blobs, rows=FINE, grow=0.0, extra=(), edge=0.0):
    """a stone with flat facets around soft blobs [((x, y, z), (rx, ry, rz)), ...]. grow = bigger or smaller, extra = more planes [(point, direction)], edge = width of the cut edges"""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=80)
    planes = []
    for d in cuts(rows):
        far = max(V(*c).dot(d) + sqrt(sum((d[k] * max(r[k] + grow, 0.02)) ** 2 for k in range(3))) for c, r in blobs)
        planes.append((d * far, d))
    for co, no in planes + [(V(*p), V(*d).normalized()) for p, d in extra]:
        res = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-4, plane_co=co, plane_no=no, clear_outer=True)
        rim = [e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge) and len(e.link_faces) < 2]
        if len(rim) > 2: bmesh.ops.edgeloop_fill(bm, edges=rim)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.004)
    o = _from_bm_(bm)
    FLAT.update((round(p.normal.x, 2), round(p.normal.y, 2), round(p.normal.z, 2)) for p in o.data.polygons)
    return bevel(o, edge, 1, 4) if edge else o
FLAT = set() # how the big facets look, everything else is a cut edge
def _from_bm_(bm):
    me = bpy.data.meshes.new("crystal")
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("crystal", me)
    bpy.context.scene.collection.objects.link(o)
    outwards(o)
    return o
turned_back = rot(y=35) # the duck looks to the left
def dice(n, seed=0):
    s = sin(round(n[0], 2) * 127.1 + round(n[1], 2) * 311.7 + round(n[2], 2) * 74.7 + seed * 19.19) * 43758.5453
    return s - math.floor(s)
def sparkle(tones, glints=(), seed=0, light=0.0, edge=None):
    """paint: every facet gets one tone, bright ones look up. tones from bright to dark, glints are rare"""
    def paint(mid, n):
        n = turned_back @ n.normalized() if turned_back else n.normalized()
        if edge and not any(abs(q[0] - n[0]) < 0.012 and abs(q[1] - n[1]) < 0.012 and abs(q[2] - n[2]) < 0.012 for q in FLAT): return edge
        if glints and dice(n, seed + 5) < 0.07: return glints[int(dice(n, seed + 9) * len(glints)) % len(glints)]
        v = dice(n, seed) * 0.72 + 0.28 * (0.5 - 0.5 * n[1]) - light
        return tones[max(0, min(len(tones) - 1, int(v * len(tones))))]
    return paint
def brilliant(o, tones, glints=(), seed=0, edge=None, light=()):
    """paint for a stone made by crystal(): neighbors always get very different tones, the cut edges the tone edge. light = directions that stay bright"""
    big = {}
    for p in o.data.polygons:
        k = (round(p.normal.x, 2), round(p.normal.y, 2), round(p.normal.z, 2))
        if k in FLAT: big[k] = max(big.get(k, 0), p.area)
    names = sorted((k for k in big if big[k] > 0.12), key=lambda k: (-round(k[1], 1), dice(k, seed + 3)))
    got = {}
    for k in names:
        near = [(got[q], V(*q).dot(V(*k))) for q in got if V(*q).dot(V(*k)) > 0.62]
        def score(i): return min([abs(i - t) for t, _ in near] + [3]) + dice(k, seed + i) * 1.5 - (i * 0.6 if any(V(*d).normalized().dot(V(*k)) > 0.85 for d in light) else 0)
        got[k] = max(range(len(tones)), key=score)
    gl = {k: glints[int(dice(k, seed + 9) * len(glints)) % len(glints)] for k in names if glints and dice(k, seed + 5) < 0.08}
    def paint(mid, n):
        n = turned_back @ n.normalized()
        for k in names:
            if abs(k[0] - n[0]) < 0.012 and abs(k[1] - n[1]) < 0.012 and abs(k[2] - n[2]) < 0.012: return gl.get(k) or tones[got[k]]
        return edge
    return paint
def ground(o):
    """-> fn(point, direction): where a ray hits the object and how it looks there"""
    from mathutils.bvhtree import BVHTree
    t = BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    def hit(p, d):
        q = t.ray_cast(V(*p), V(*d).normalized())
        assert q[0] is not None, "no hit"
        return q[0], q[1]
    return hit
def facing(p, n, turn=0):
    """a place on a surface, z looks away from it"""
    n = V(*n).normalized()
    x = V(0, 1, 0).cross(n).normalized()
    y = n.cross(x)
    return Matrix.Translation(p) @ Matrix(((x.x, y.x, n.x, 0), (x.y, y.y, n.y, 0), (x.z, y.z, n.z, 0), (0, 0, 0, 1))) @ rot(z=turn)


# SWARDUCKSKI: a duck of cut crystal on a mirror that turns
@item("swarduckski", "Swarduckski", "Ducks", "Legendary", yaw=0, row=14)
def swarduckski(m):
    WHITE, ICE, BLUE, SLATE, NIGHT = (218, 232, 240), (170, 210, 232), (112, 164, 206), (76, 122, 170), (44, 80, 132)
    CLEAR = [WHITE, ICE, BLUE, SLATE]
    GLINT = [(226, 186, 212), (238, 226, 170), (178, 226, 206)]
    TINT = [m.tone(a, b) for a, b in (((150, 204, 236), (150, 216, 224)), ((92, 164, 220), (88, 184, 204)), ((48, 118, 190), (42, 140, 168)), ((26, 76, 146), (22, 96, 124)))]
    GOLD_, NAVY, SILVER = (222, 158, 52), (22, 30, 66), (172, 177, 185)
    # stand: lacquer, silver edges, light ring
    m.add(move(lathe([(0, 0), (6.7, 0), (6.9, 0.2), (6.9, 2.5), (6.6, 2.8), (0, 2.8)], 56), (0, 0, 0)), NAVY, "Gloss")
    m.add(join(*[move(lathe([(6.7, y), (7.06, y), (7.06, y + 0.26), (6.7, y + 0.26)], 56, close=True), (0, 0, 0)) for y in (0.12, 2.4)]), SILVER, "Chrome")
    glow = m.limb("Light", (0, 2.8, 0), "glow 0.6 5")
    m.add(cyl(0, 2.75, 0, 11.9, 0.22, 48), (96, 168, 206), "Neon", limb=glow)
    m.add(box(0, 0.5, 6.86, 9.0, 1.78, 0.44, r=0.1, seg=1), SILVER, "Chrome")
    m.add(box(0, 0.62, 6.95, 8.76, 1.54, 0.4, r=0.05, seg=1), NAVY, "Gloss")
    m.text(0, 1.39, 7.2, 8.3, 1.25, "SWARDUCKSKI", "SWARDUKCSKI", color=(232, 238, 244))
    # the mirror with a cut edge
    T = m.limb("Mirror", (0, 2.8, 0), "spin y 40")
    turned = rot(y=-35)
    def add(o, color, mat="Gloss", **k): m.add(move(o, turned) if not isinstance(o, list) else [move(q, turned) for q in o], color, mat, limb=k.pop("limb", T), **k)
    add(lathe([(0, 2.9), (5.9, 2.9), (6.15, 3.12), (5.7, 3.42), (0, 3.42)], 24), None, "Chrome", paint=lambda p, n: (196, 212, 222) if n[1] > 0.9 else [(214, 226, 232), (150, 178, 200), (110, 140, 168)][int(dice(n) * 3)], crease=5)
    # the duck
    Y = 3.4
    body = [((0, Y + 3.7, 0.1), (4.35, 3.75, 5.3)), ((0, Y + 4.7, -4.3), (2.3, 2.0, 1.6))]
    head = [((0, Y + 10.2, 2.4), (3.05, 2.95, 3.15))]
    floor = [((0, Y - 0.02, 0), (0, -1, 0))]
    shell, skull = crystal(body, FINE, extra=floor, edge=0.1), crystal(head, [(0, 9, True), (40, 8, False), (-40, 8, False), (72, 4, True)], edge=0.09)
    onbody, onhead = ground(shell), ground(skull)
    C = dict(crease=1, t=0.2)
    EDGE = (232, 242, 246)
    add(shell, None, paint=brilliant(shell, CLEAR, GLINT, 1, EDGE, [(0, 0.1, 1)]), **C)
    add(skull, None, paint=brilliant(skull, CLEAR, GLINT, 2, EDGE, [(0, 0.3, 1), (0.6, 0.3, 0.7)]), **C)
    core = [WHITE, ICE, BLUE, SLATE, NIGHT]
    add(crystal(body, COARSE, -0.75, extra=[((0, Y + 0.3, 0), (0, -1, 0))]), None, paint=sparkle(core, GLINT, 3), crease=1)
    add(crystal(head, COARSE, -0.65), None, paint=sparkle(core, GLINT, 4), crease=1)
    # wings and tail: pointed stones like petals
    wing = [((4.25, Y + 4.3, 0.9), (0.95, 2.0, 2.3)), ((5.15, Y + 6.5, -4.3), (0.16, 0.2, 0.2))]
    second = [((4.2, Y + 2.7, 0.4), (0.85, 1.2, 1.7)), ((4.9, Y + 3.7, -3.9), (0.14, 0.18, 0.18))]
    for s in (1, -1):
        side = lambda bl: [((x * s, y, z), r) for (x, y, z), r in bl]
        for bl, seed in ((wing, 11), (second, 12)): add(crystal(side(bl), COARSE, edge=0.07), None, paint=sparkle(TINT, (), seed, 0, TINT[0]), crease=1)
        add(crystal([((1.5 * s, Y + 5.6, -4.6), (0.9, 0.7, 0.9)), ((2.5 * s, Y + 7.6, -7.4), (0.16, 0.16, 0.16))], SMALL, edge=0.06), None, paint=sparkle(TINT, (), 13, 0, TINT[0]), crease=1)
    add(crystal([((0, Y + 5.8, -4.7), (1.15, 0.8, 1.0)), ((0, Y + 8.9, -7.6), (0.16, 0.16, 0.16))], SMALL, edge=0.06), None, paint=sparkle(TINT, (), 14, 0, TINT[0]), crease=1)
    # tuft on the head
    for x, y, z, r in ((0, 14.9, 0.4, 0.62), (0.95, 14.2, 0.2, 0.5), (-0.95, 14.2, 0.2, 0.5)):
        add(crystal([((x * 0.5, Y + 12.7, 1.6), (r, 0.5, r)), ((x, Y + y, z), (0.1, 0.1, 0.1))], SMALL, edge=0.06), None, paint=sparkle(TINT, (), 15, 0, TINT[0]), crease=1)
    # neck, gold collar, hanging blue stones
    N = V(0, Y + 7.25, 1.75)
    tilt = Matrix.Translation(N) @ rot(x=8)
    add(move(cyl(0, -0.8, 0, 4.7, 1.6, 14), tilt), None, paint=sparkle(CLEAR, (), 6), crease=1)
    add(move(lathe([(2.2, -0.3), (2.62, -0.3), (2.82, 0), (2.62, 0.3), (2.2, 0.3)], 32, close=True), tilt), GOLD_, "Chrome")
    drop = [(0, 0.62), (0.4, 0.12), (0.5, -0.24), (0.3, -0.6), (0, -0.74), (-0.3, -0.6), (-0.5, -0.24), (-0.4, 0.12)]
    def stone(k, big, depth): # a flat cut stone with a step
        n = len(drop)
        return move(mesh([*[(x * big, y * big, -0.3) for x, y in drop], *[(x * big, y * big, depth * 0.35) for x, y in drop], *[(x * big * 0.5, y * big * 0.5, depth) for x, y in drop]],
            [tuple(range(n)), tuple(range(2 * n, 3 * n))] + [(i + q * n, (i + 1) % n + q * n, (i + 1) % n + (q + 1) * n, i + (q + 1) * n) for q in (0, 1) for i in range(n)]), k)
    for when, angles in ((m.real("count"), (-64, -32, 0, 32, 64)), (m.fake("count"), (-60, -20, 20, 60))):
        frame, stones = [], []
        for a in angles:
            d = V(sin(radians(a)), 0, cos(radians(a)))
            p, n = onbody(N + d * 9 + V(0, -1.35, 0), -d)
            k = facing(p, (n + d * 0.6 + V(0, 0.15, 0)))
            frame.append(stone(k, 1.32, 0.16)); stones.append(stone(k @ at(z=0.08), 1.0, 0.42))
        add(join(frame), GOLD_, "Chrome", when=when)
        add(join(stones), None, when=when, paint=sparkle([(60, 120, 210), (28, 78, 178), (20, 52, 140)], (), 21), crease=1)
    # beak of gold with facets
    add(crystal([((0, Y + 9.75, 4.9), (1.75, 0.62, 0.9)), ((0, Y + 9.7, 7.0), (1.3, 0.2, 0.75))], [(0, 10, False), (45, 8, True), (-60, 5, True)]), None, "Chrome", paint=sparkle([(238, 184, 84), GOLD_, GOLD_, (190, 122, 32)], (), 31, 0.1), crease=1)
    add(crystal([((0, Y + 8.95, 4.7), (1.35, 0.4, 0.8)), ((0, Y + 8.9, 6.2), (0.85, 0.16, 0.6))], [(0, 8, False), (45, 6, True), (-50, 6, True)]), None, "Chrome", paint=sparkle([GOLD_, (190, 122, 32), (166, 100, 24)], (), 32), crease=1)
    # eyes: one sits lower on a fake
    for s in (1, -1):
        for when, dy in (((None, 0),) if s < 0 else ((m.real("seams"), 0), (m.fake("seams"), -0.55))):
            d = V(0.62 * s, 0, 0.78)
            p, n = onhead(V(0, Y + 11.05 + dy, 2.4) + d * 9, -d)
            k = facing(p, n + d)
            add(move(lathe([(0, -0.3), (0.62, -0.3), (0.62, 0.05), (0.4, 0.26), (0, 0.32)], 12), k @ rot(x=90)), (18, 20, 30), "Glossy", when=when, crease=5)
            add(move(cylZ(0.18, 0.2, 0.3, 0.3, 0.12, 10), k), (236, 242, 246), "Flat", when=when)
    # two sparkles
    for i, (o, p, r) in enumerate(((onhead, (-3.2, Y + 14.6, 7), 1.0), (onbody, (3.4, Y + 2.7, 9), 1.15))):
        mid = V(0, Y + 10.2, 2.4) if i == 0 else V(0, Y + 4, 0)
        q, n = o(p, mid - V(*p))
        L = m.limb("Sparkle" + str(i + 1), tuple(turned @ q), "glow 0.15 %.3g" % (3.4 + i), up=T)
        add(move(plate(star(4, r, r * 0.24, 90), 0.1), facing(q + n * 0.08, n)), (196, 206, 214), "Neon", limb=L)
