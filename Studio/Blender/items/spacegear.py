"""Space gear of the Moon flights. Photos: References/Item Photos/<Name>"""
from rof import *
import random

WHITE, INK, GOLD, ALU, STEEL, DARK = (236, 232, 224), (20, 21, 26), (222, 158, 52), (146, 151, 160), (118, 123, 134), (62, 66, 74)
FLATS = [(-1, 1), (1, 1)]
SOFT = [(-1, 0.6), (-0.7, 1), (0.7, 1), (1, 0.6)]


# ------------------------------------------------------------------ own helpers
def grow(o, d):
    """a copy that is d bigger on all sides"""
    o = copy(o)
    o.data.update()
    ns = [v.normal.copy() for v in o.data.vertices]
    for v, n in zip(o.data.vertices, ns): v.co += n * d
    o.data.update()
    return o
def patch(body, cutter, lift=0.07):
    """a thin spot that follows the surface of body wherever cutter touches it: painted things"""
    return common(grow(body, lift), cutter)
def put(m, o, *a, **k):
    """m.add that gives the object back, to lay patches on it"""
    m.add(o, *a, **k)
    return m.parts[-1]["o"]
def weigh(m, n=10):
    """says which objects have the most triangles"""
    q = sorted(((sum(len(f.vertices) - 2 for f in p["o"].data.polygons), i + 1, tuple(round(v, 1) for v in (size(p["o"])[0] + size(p["o"])[1]) / 2)) for i, p in enumerate(m.parts)), reverse=True)
    m.said.append("heaviest: " + ", ".join(f"{i} at {c} = {t}" for t, i, c in q[:n]))
def strap(points, normals, w, lift=0.15, deep=0.1, section=FLATS):
    """a band along points in space, flat on the surface with these normals. w = half its width, a number or one for every point"""
    k = len(points)
    P, N = [Vector(p) for p in points], [Vector(q).normalized() for q in normals]
    W = w if isinstance(w, (list, tuple)) else [w] * k
    rings = []
    for i in range(k):
        t = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized()
        s = N[i].cross(t).normalized()
        rings.append([P[i] + s * W[i] - N[i] * deep, P[i] - s * W[i] - N[i] * deep] + [P[i] + s * (a * W[i]) + N[i] * (h * lift) for a, h in section])
    return loft(rings)
def frame(p, n, up=(0, 1, 0)):
    """matrix of a small thing on a surface: its z looks along n, its y as far up as possible"""
    n = Vector(n).normalized(); u = Vector(up); u = (u - n * u.dot(n)).normalized(); x = u.cross(n)
    M = Matrix((x, u, n)).transposed().to_4x4(); M.translation = p
    return M
def foil(o, by=0.06, seed=1):
    """crumpled gold foil: every point is pushed a little"""
    r = random.Random(seed)
    return warp(o, lambda p: p + V(r.uniform(-by, by), r.uniform(-by, by), r.uniform(-by, by)))
def rod(a, b, r=0.16, n=8): return tube([a, b], r, n)
def moonsign(cx, cy, s, star_x, star_y, deep=2):
    """our own flag sign: a full moon with craters and a star"""
    return [move(plate(circle(2 * s, 28), deep), (cx, cy, 0))], [move(plate(oval(w * s, w * 0.86 * s, 12), deep), (cx + x * s, cy + y * s, 0)) for x, y, w in ((-0.38, 0.3, 0.56), (0.36, -0.08, 0.42), (-0.16, -0.5, 0.34))], [move(plate(star(5, 0.56 * s, 0.24 * s), deep), (star_x, star_y, 0))]


# MOON BUGGY '71: the Apollo Lunar Roving Vehicle
@item("moonbuggy", "Moon Buggy '71", "Space", "Epic", yaw=-30, row=18)
def moonbuggy(m):
    ORANGE = m.tone((214, 116, 28), (204, 84, 28))
    TIRE, STRIP, CREAM, BROWN, BEIGE = (98, 103, 112), (190, 193, 196), (228, 222, 204), (62, 50, 44), (208, 190, 156)

    # the four wheels: wire mesh, V-shaped strips, silver disc with a bar
    def side(t): return V(2.55 + 0.67 * math.copysign(abs(cos(t)) ** 0.75, cos(t)), 0, math.copysign(abs(sin(t)) ** 0.75, sin(t)) * 0.95) # radius, -, z
    def on(t, a, up=0):
        p = side(t); n = V(cos(t), 0, sin(t)); r = p.x + n.x * up
        return V(cos(a) * r, sin(a) * r, p.z + n.z * up), V(cos(a) * n.x, sin(a) * n.x, n.z)
    tires, strips, discs, darks, caps = [], [], [], [], []
    for sx in (-1, 1):
        for sz in (-1, 1):
            M = at(sx * 9, 3.3, sz * 6.5, ry=0 if sz > 0 else 180)
            t = lathe([(side(a).x, side(a).z) for a in [radians(d) for d in (-145, -110, -80, -55, -32, -10, 10, 32, 55, 80, 110, 145)]], 34, close=True)
            tires.append(move(t, M @ rot(x=90)))
            for i in range(15):
                for s in (-1, 1):
                    a0 = 2 * pi * (i + (0.5 if s > 0 else 0)) / 15
                    q = [on(s * t, a0 - (0.3 * t * (1 if sz > 0 else -1))) for t in (0.04, 0.45, 0.9, 1.3)]
                    strips.append(move(strap([p for p, _ in q], [n for _, n in q], [0.21, 0.21, 0.2, 0.12], 0.08, 0.06), M))
            darks.append(move(cylZ(0, 0, 0, 4.1, 0.9, 32), M))
            turn = 25 + 50 * (sx > 0) + 20 * (sz > 0)
            discs.append(move(lathe([(1.35, 0.42), (2.02, 0.42), (2.1, 0.62), (2.02, 0.76), (1.86, 0.76), (1.7, 0.62), (1.35, 0.62)], 32, close=True), M @ rot(x=90)))
            discs.append(move(plate(rect(3.0, 1.0), 0.34), M @ at(0, 0, 0.52, rz=turn)))
            caps.append(move(cylZ(0, 0, 0.8, 1.0, 0.75, 18, r=0.12, seg=2), M)); caps.append(move(spin(cylZ(0.72, 0, 0.72, 0.2, 0.2, 6), 2, start=turn), M))
            caps.append(move(cylZ(0, 0, -0.95, 1.7, 1.3, 20, r=0.15, seg=2), M))
    m.add(join(tires), TIRE, "Smooth", paint=None, crease=60)
    m.add(join(strips), STRIP, "Paint")
    m.add(join(darks), DARK, "Smooth"); m.add(join(discs), (214, 216, 218), "Paint"); m.add(join(caps), STEEL, "Paint", small=True)

    # fenders, each with a second piece over the end
    S = [(3.6, -1.32), (3.86, -1.16), (4.0, -0.6), (4.0, 0.6), (3.86, 1.16), (3.6, 1.32), (3.52, 1.2), (3.74, 1.02), (3.84, 0.5), (3.84, -0.5), (3.74, -1.02), (3.52, -1.2)]
    def arch(a0, a1, k, up=0, wide=1): return loft([[(cos(radians(a)) * (r + up), sin(radians(a)) * (r + up), z * wide) for r, z in S] for a in [lerp(a0, a1, i / k) for i in range(k + 1)]])
    for sx, parts in ((-1, ((132, 22, 13, 0, 1), (34, -8, 5, 0.1, 1.05), (138, 126, 2, 0.1, 1.05))), (1, ((166, 14, 17, 0, 1), (26, -6, 4, 0.1, 1.05), (184, 156, 4, 0.1, 1.05)))):
        m.add([move(join([arch(*p) for p in parts]), (sx * 9, 3.3, sz * 6.5)) for sz in (-1, 1)], ORANGE, "Gloss", crease=50)
    # small flags on the fenders
    for sx, a in ((-1, 104), (1, 62)):
        q = [V(sx * 9 + cos(radians(b)) * 4.02, 3.3 + sin(radians(b)) * 4.02, 6.5) for b in (a - 9, a, a + 9)]
        m.add(strap(q, [V(cos(radians(b)), sin(radians(b)), 0) for b in (a - 9, a, a + 9)], 0.46, 0.05, 0.03), (28, 46, 120), "Flat", small=True)
        m.add(move(cylZ(0, 0, 0, 0.44, 0.1, 12), frame(q[1] + V(cos(radians(a)), sin(radians(a)), 0) * 0.07, V(cos(radians(a)), sin(radians(a)), 0), (0, 0, 1))), WHITE, "Flat", small=True)

    # frame: a wide middle, narrow ends, arms to the wheels
    f = []
    for s in (-1, 1):
        f.append(box(0, 3.35, s * 5.2, 9.7, 1.1, 0.5, r=0.08, seg=1))
        f.append(box(-8.6, 3.5, s * 2.9, 7.9, 0.75, 0.5, r=0.08, seg=1)); f.append(box(8.1, 3.5, s * 2.9, 6.9, 0.75, 0.5, r=0.08, seg=1))
    f += [box(x, 3.42, 0, 0.55, 0.9, z, r=0.08, seg=1) for x, z in ((-4.85, 10.6), (4.85, 10.6), (-12.3, 6.2), (11.3, 6.2), (-8.4, 5.6), (8, 5.6))]
    m.add(join(f), ALU, "Paint")
    m.add(box(0, 3.5, 0, 9.4, 0.34, 10.1), (168, 173, 180), "Smooth"); m.add(row(box(-4.2, 3.8, 0, 0.32, 0.14, 9.9), 12, (0.765, 0, 0)), (136, 141, 150), "Smooth", small=True)
    arms = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            for y0, y1 in ((3.55, 2.95), (4.2, 3.75)):
                for d in (-1.15, 1.15): arms.append(rod((sx * 9 + d, y0, sz * 2.9), (sx * 9 + d * 0.25, y1, sz * 5.2), 0.15))
            arms.append(rod((sx * 9 + 0.5, 4.2, sz * 3.0), (sx * 9 + 0.3, 3.1, sz * 4.8), 0.24))
            arms.append(tube([(sx * 9, 3.6, sz * 4.9), (sx * 9, 5.2, sz * 4.95), (sx * 9, 6.6, sz * 5.1), (sx * 9, 7.18, sz * 5.6)], 0.13, 8, soft=3))
    m.add(join(arms), STEEL, "Paint")
    # black and white marks and the words on the side
    for s in (-1, 1):
        marks = [box(x, 3.52, s * 5.46, 0.5, 0.76, 0.1) for x in (-4.4, -3.5, 3.8, 4.55)] + ([] if s > 0 else [box(x, 3.52, s * 5.46, 0.5, 0.76, 0.1) for x in (-2.6, -1.7, -0.8, 0.1, 1.0, 1.9, 2.8)])
        m.add(join(marks), INK, "Flat")
    m.add(box(0.1, 3.4, 5.46, 6.4, 1.0, 0.12), WHITE, "Flat")
    m.text(0.1, 3.9, 5.57, 6.0, 0.86, "MOON BUGGY", "MOON BUGY", color=INK)

    # covers over the batteries, gold box at the nose
    m.add([warp(pillow(x, 4.72, z, w, 1.35, d, ex=7, ey=4, n=24), lambda p: p + V(0, 0.07 * sin(p.x * 2.1 + p.z) * (1 if p.y > 4.8 else 0), 0)) for x, z, w, d in ((-9.95, -1.45, 3.9, 2.7), (-9.95, 1.45, 3.9, 2.7), (-6.6, 0, 2.6, 5.5))], CREAM, "Smooth", crease=60)
    m.add(join([box(x, 5.2, z, 0.3, 0.32, d, r=0.06, seg=1) for x, z, d in ((-10.9, 0, 5.3), (-9.0, 0, 5.3))]), BEIGE, "Smooth", small=True)
    m.add(foil(box(-13.0, 3.5, 0.3, 2.2, 1.55, 4.4, cuts=5), 0.055, 3), GOLD, "Chrome", crease=12)
    m.add(join(tube([(-14.0, 4.3, -0.9), (-14.4, 4.3, -0.9), (-14.4, 4.3, 0.5), (-14.0, 4.3, 0.5)], 0.13, 8), box(-13.05, 3.72, 2.52, 1.5, 1.0, 0.12)), WHITE, "Paint", small=True)
    m.add(join([cylZ(-13.5 + 0.45 * i, 4.4, 2.62, 0.3, 0.2, 8) for i in range(3)], box(-13.05, 3.82, 2.6, 1.2, 0.26, 0.1)), INK, "Smooth", small=True)

    # television camera of gold foil, it looks around
    C = V(-12.3, 0, -2.4)
    m.add(join(cyl(C.x, 3.3, C.z, 0.5, 3.2, 10), cyl(C.x, 4.0, C.z, 0.95, 0.9, 14)), STEEL, "Paint")
    m.add(box(C.x, 6.3, C.z, 1.6, 1.25, 1.9, r=0.1, seg=2), WHITE, "Paint"); m.add(join(box(C.x - 0.8, 6.45, C.z, 0.1, 0.95, 1.55), box(C.x, 6.45, C.z + 0.95, 1.2, 0.95, 0.1)), DARK, "Smooth", small=True)
    cam = m.limb("Camera", (C.x, 7.6, C.z), "turn y 14 6")
    m.add(foil(join(box(C.x, 7.5, C.z, 0.95, 1.1, 1.25, cuts=2), box(C.x, 8.5, C.z - 0.72, 0.7, 1.1, 0.34, cuts=2), box(C.x, 8.5, C.z + 0.72, 0.7, 1.1, 0.34, cuts=2)), 0.04, 5), GOLD, "Chrome", limb=cam, crease=12)
    m.add(foil(box(C.x + 0.15, 8.75, C.z, 3.0, 1.35, 1.3, cuts=4), 0.05, 8), GOLD, "Chrome", limb=cam, crease=12)
    m.add(cylX(C.x - 1.6, 9.4, C.z, 1.15, 0.7, 20, r=0.08, d2=0.95), DARK, "Paint", limb=cam); m.add(move(ball(0, 0, 0, 0.8, 0.8, 0.3, n=16), at(C.x - 1.95, 9.4, C.z, ry=-90)), (52, 92, 150), "Glossy", limb=cam)
    m.add(tube([(C.x + 0.6, 7.0, C.z), (C.x + 1.6, 6.8, C.z + 0.2), (-9.2, 5.75, -1.6), (-6.8, 5.65, -1.1), (-5.0, 6.4, -0.6), (-4.2, 7.6, -0.4)], 0.1, 6, soft=4), INK, "Smooth", small=True)

    # the dish: an umbrella of gold mesh on a mast, it turns a little
    D = V(-10.4, 13.6, 3.05); axis = V(-0.36, 0.36, 0.86).normalized()
    m.add(join(cyl(D.x, 2.7, D.z, 0.46, D.y - 2.9, 12)), DARK, "Paint")
    m.add(join(cyl(D.x, 3.3, D.z, 1.0, 1.1, 16, r=0.08, seg=1), cyl(D.x, 7.0, D.z, 0.75, 1.3, 14, r=0.08, seg=1), cyl(D.x, 12.0, D.z, 0.75, 0.9, 14, r=0.08, seg=1), box(D.x + 0.2, 3.45, D.z - 0.3, 1.2, 0.5, 0.9)), ALU, "Paint")
    dish = m.limb("Dish", tuple(D), "turn y 7 7")
    F = frame(D + axis * 0.5, axis) @ rot(x=90) # y of the drawn dish looks along the axis
    m.add(join(ball(D.x, D.y, D.z, 1.0, n=14), move(cyl(0, -0.75, 0, 1.5, 0.65, 18, r=0.08, seg=1), F), rod(D + V(0.5, -0.1, -0.5), D + V(1.7, 0.4, -1.3), 0.34, 10)), DARK, "Paint", limb=dish)
    def bowl(r): return 1.45 * (r / 3.95) ** 1.9
    for when, k in ((m.real("count"), 10), (m.fake("count"), 9)):
        def edge(a, r, k=k): q = (a * k / (2 * pi)) % 1; return r * (1 - 0.085 * (r / 3.95) ** 2 * 4 * q * (1 - q)) # the cloth hangs in between the ribs
        rs, n = (0.42, 1.3, 2.3, 3.2, 3.95), k * 4
        up = [[V(cos(a) * edge(a, r), bowl(r), -sin(a) * edge(a, r)) for a in [2 * pi * j / n for j in range(n)]] for r in rs]
        dn = [[p - V(0, 0.14, 0) for p in ring] for ring in up]
        rings = up + dn[::-1]; pts = [p for r in rings for p in r]; z = len(rings)
        m.add(move(mesh(pts, [(i * n + j, i * n + (j + 1) % n, ((i + 1) % z) * n + (j + 1) % n, ((i + 1) % z) * n + j) for i in range(z) for j in range(n)]), F), (222, 158, 52), "Gloss", limb=dish, when=when, crease=25)
        ribs = []
        for j in range(k):
            a = 2 * pi * j / k; d = V(cos(a), 0, -sin(a))
            q = [d * r + V(0, bowl(r), 0) for r in (0.4, 1.4, 2.5, 3.4, 4.05)]
            slope = [V(0, 1, 0) - d * (1.9 * 1.45 / 3.95 * (r / 3.95) ** 0.9) for r in (0.4, 1.4, 2.5, 3.4, 4.05)]
            ribs.append(strap(q, slope, 0.14, 0.12, 0.26))
        m.add(move(join(ribs), F), WHITE, "Paint", limb=dish, when=when)
    m.add(move(join(cyl(0, -0.1, 0, 1.2, 0.35, 18), cyl(0, 0, 0, 0.36, 3.7, 10), cyl(0, 3.1, 0, 0.95, 0.75, 16, r=0.06, seg=1)), F), ALU, "Paint", limb=dish)
    m.add(move(plate([(cos(a) * r, sin(a) * r) for a, r in [(2 * pi * i / 40, 0.92 + 0.12 * cos(10 * 2 * pi * i / 40)) for i in range(40)]], 0.18, holes=[circle(0.7, 14)]), F @ at(0, 3.85, 0, rx=90)), GOLD, "Paint", limb=dish)

    # white screen box on its post, with the thin aerial
    m.add(join(box(-2.9, 3.8, 0, 1.0, 2.6, 1.1, r=0.1, seg=1), box(-1.3, 5.3, 0, 3.4, 0.6, 1.2, r=0.1, seg=1), rod((-3.0, 6.2, 0), (-3.5, 7.4, 0), 0.4, 10)), (214, 216, 218), "Paint")
    con = at(-3.7, 8.4, 0, rz=-24)
    m.add(move(plate([(-1.5, 0.75), (-0.75, 1.1), (1.05, 1.1), (1.05, -1.1), (-0.75, -1.1), (-1.5, -0.55)], 3.5, r=0.12, seg=2), con), WHITE, "Paint")
    m.add(move(box(1.08, -0.95, 0, 0.12, 1.9, 3.1), con), DARK, "Smooth")
    m.add(move(join([move(cylZ(0, 0, 0, 0.75, 0.12, 16), at(1.17, 0.42, z, ry=90)) for z in (-1, 0, 1)], [box(1.17, -0.7, -1.2 + 0.4 * i, 0.1, 0.4, 0.2) for i in range(7)]), con), WHITE, "Flat", small=True)
    m.add(join(tube([(-3.0, 6.4, 0.9), (-3.0, 6.9, 1.9), (-3.05, 8.0, 2.05), (-3.05, 13.0, 2.05)], 0.15, 8), rod((-3.0, 6.3, 0.2), (-3.0, 6.4, 0.95), 0.2), cyl(-3.05, 10.6, 2.05, 0.6, 0.5, 12)), ALU, "Paint")
    m.add(join(box(-3.05, 12.9, 2.05, 1.05, 0.55, 1.05, r=0.08, seg=1), cyl(-3.05, 13.4, 2.05, 0.42, 1.3, 12, r=0.08, seg=1)), WHITE, "Paint")
    m.add(join(cyl(-0.7, 5.85, 0, 0.45, 1.0, 10), rod((-0.7, 6.9, -0.6), (-0.7, 6.9, 0.6), 0.2, 8)), (176, 20, 26), "Gloss", small=True)

    # two seats of tubes with webbing
    tubes, dk, lt, pans = [], [], [], []
    for z in (-2.75, 2.75):
        b0, b1 = V(3.1, 6.15, 0), V(4.45, 10.5, 0); d = (b1 - b0).normalized(); nn = V(-d.y, d.x, 0)
        for s in (-1.85, 1.85):
            tubes += [rod((3.0, 3.8, z + s), (3.15, 6.3, z + s), 0.16), rod((-0.1, 3.8, z + s), (-0.1, 6.0, z + s), 0.16), tube([(-0.3, 6.0, z + s), (3.0, 6.0, z + s), b0 + V(0, 0, z + s), b1 + V(0, 0, z + s)], 0.17, 8)]
        tubes += [rod(b1 + V(0, 0, z - 2.0), b1 + V(0, 0, z + 2.0), 0.17), rod((-0.3, 6.0, z - 1.95), (-0.3, 6.0, z + 1.95), 0.17), rod((4.0, 9.0, z + 1.8), (4.95, 4.2, z + 1.8), 0.13)]
        pans.append(warp(pillow(1.35, 6.1, z, 3.2, 0.62, 3.5, ex=8, ey=4, n=20), lambda p: p)); pans.append(box(1.4, 3.86, z, 2.6, 1.7, 3.3, r=0.2, seg=2))
        for t in (0.16, 0.37, 0.58, 0.79): c = b0.lerp(b1, t) + nn * 0.05; dk.append(strap([c + V(0, 0, z - 2.0), c + V(0, 0, z + 2.0)], [nn, nn], 0.27, 0.1, 0.1))
        for o in (-1.05, 0, 1.05): lt.append(strap([b0 + nn * 0.17 + V(0, 0, z + o), b1 + nn * 0.17 + V(0, 0, z + o)], [nn, nn], 0.34, 0.1, 0.1))
        dk += [strap([V(-0.42, 6.38, z + o), V(3.0, 6.38, z + o)], [V(0, 1, 0)] * 2, 0.2, 0.1, 0.1) for o in (-1.0, 1.0)]
    m.add(pans, WHITE, "Smooth", crease=60); m.add(join(tubes), ALU, "Paint"); m.add(join(dk), BROWN, "Smooth"); m.add(join(lt), BEIGE, "Smooth")
    m.add(join([tube([(-2.4, 4.3, s * 5.2), (-2.4, 5.7, s * 5.2), (-2.2, 5.95, s * 5.2), (-1.0, 5.95, s * 5.2), (-0.8, 5.7, s * 5.2), (-0.8, 4.3, s * 5.2)], 0.17, 8) for s in (-1, 1)]), STEEL, "Paint")

    # the tool rack at the back
    m.add(join(box(6.3, 4.2, 0, 0.5, 6.0, 5.6, r=0.1, seg=1), box(8.2, 4.2, -2.55, 3.4, 5.0, 0.45, r=0.1, seg=1), box(8.5, 4.0, 0, 4.6, 0.4, 5.8, r=0.1, seg=1)), WHITE, "Paint")
    m.add(join(tube([(6.3, 9.7, 2.75), (10.3, 9.7, 2.75), (11.1, 9.7, 2.0), (11.1, 9.7, -2.0), (10.3, 9.7, -2.75), (6.3, 9.7, -2.75)], 0.17, 8), rod((11.0, 4.2, 2.1), (11.0, 9.7, 2.1), 0.15), rod((11.0, 4.2, -2.1), (11.0, 9.7, -2.1), 0.15), tube([(10.4, 4.0, 2.9), (12.2, 4.3, 2.6), (12.5, 4.3, 0), (12.2, 4.3, -2.6), (10.4, 4.0, -2.9)], 0.17, 8, soft=3)), ALU, "Paint")
    m.add(warp(pillow(9.0, 6.6, 1.6, 2.6, 4.4, 2.0, ex=6, ey=5, n=24), lambda p: p + V(0, 0, 0.12 * sin(p.y * 1.7) if p.z > 1.6 else 0)), (74, 122, 178), "Smooth", crease=60)
    m.add(join(box(9.0, 8.0, 1.65, 2.75, 0.9, 2.2, r=0.15, seg=2), box(8.4, 7.0, 2.62, 0.4, 1.2, 0.16), box(9.6, 7.0, 2.62, 0.4, 1.2, 0.16)), (52, 92, 146), "Smooth")
    tools = [rod((x, 4.4, z), (x, h, z), 0.13) for x, z, h in ((7.4, -1.6, 11.6), (8.3, -1.6, 12.4), (9.3, -1.5, 11.0), (10.2, -1.3, 11.8))]
    m.add(join(tools), STEEL, "Paint")
    m.add(join(box(7.4, 11.3, -1.6, 0.9, 1.1, 0.5, r=0.08, seg=1), box(8.3, 12.1, -1.6, 0.34, 0.34, 1.5), [rod((10.2 + 0.16 * i, 11.7, -1.3), (10.2 + 0.3 * i, 12.7, -1.3), 0.08, 6) for i in (-2, -1, 0, 1, 2)], cyl(9.3, 10.6, -1.5, 0.7, 0.9, 12, r=0.08, seg=1)), STRIP, "Paint", small=True)

    # our own flag
    P = V(6.9, 0, 3.05)
    m.add(join(cyl(P.x, 4.2, P.z, 0.34, 12.0, 10), ball(P.x, 16.3, P.z, 0.62, n=10), cyl(P.x, 4.12, P.z, 0.8, 1.0, 12), cyl(P.x, 9.5, P.z, 0.7, 0.4, 12)), ALU, "Paint")
    fl = m.limb("Flag", (P.x, 14, P.z), "turn y 6 5")
    def wave(p): return p + V(0, 0, 0.24 * sin((p.x - P.x) * 1.5) * min(1, (p.x - P.x) / 1.2))
    W, H, y0 = 5.0, 3.2, 12.6
    k, h = 14, (0, 0.62, H)
    cloth = warp(box(P.x + 0.1 + W / 2, y0, P.z, W, H, 0.22, cuts=7), wave)
    cloth = put(m, cloth, INK, "Smooth", limb=fl, crease=60, paint=lambda p, n: (24, 44, 122) if p.y > y0 + H * 2.05 / 8 else (222, 124, 34))
    for when, sx, bx in ((m.real("seams"), 3.95, 2.05), (m.fake("seams"), 1.05, 2.95)):
        moon, holes, st = moonsign(P.x + bx, y0 + 2.0, 0.98, P.x + sx, y0 + 2.35, 1.6)
        for q, c, l in ((moon, WHITE, 0.05), (holes, (186, 186, 184), 0.09), (st, (240, 196, 70), 0.06)): m.add(patch(cloth, move(join(q), (0, 0, P.z)), l), c, "Flat", limb=fl, when=when)
    m.add(rod((P.x, y0 + H + 0.06, P.z), (P.x + W + 0.2, y0 + H + 0.06, P.z), 0.13), ALU, "Paint", limb=fl)
    weigh(m)


# ------------------------------------------------------------------ cloth
def soft01(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def blob(list_, voxel=0.25, soft=10, tris=None):
    """several closed shapes melt into one soft body"""
    o = join(list_) if isinstance(list_, (list, tuple)) else list_
    md = o.modifiers.new("Remesh", "REMESH"); md.mode, md.voxel_size = "VOXEL", voxel
    md = o.modifiers.new("Soft", "SMOOTH"); md.factor, md.iterations = 0.5, soft
    o = bake(o)
    if tris:
        n = sum(len(p.vertices) - 2 for p in o.data.polygons)
        if n > tris: o = fewer(o, tris / n)
    return o
class Skin:
    """finds points on the surface of a body: from outside towards the middle"""
    def __init__(self, o): self.t = BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    def at(self, mid, d, far=40):
        d = Vector(d).normalized(); p, n, _, _ = self.t.ray_cast(Vector(mid) + d * far, -d)
        return p, n


# APOLLA 11 HELMET: the outer helmet of the first walk on the Moon
@item("apollahelmet", "Apolla 11 Helmet", "Space", "Legendary", yaw=20)
def apollahelmet(m):
    CLOTH, SEAM, RUBBER, FRAME, MOON = (232, 230, 224), (196, 194, 186), (32, 33, 38), (206, 208, 210), (142, 142, 140)
    BLUE = m.tone((24, 92, 190), (62, 68, 186))
    C = V(0, 12.5, 0); UP = -23 # the visor looks up a little, so its lower edge comes forward
    def ring(y, r, z=0, w=1.0, fold=0, n=64): return [(sin(2 * pi * k / n) * r * w * (1 + fold * sin(9 * 2 * pi * k / n + y)), y + fold * 4 * sin(7 * 2 * pi * k / n), z + cos(2 * pi * k / n) * r * (1 + fold * sin(9 * 2 * pi * k / n + y))) for k in range(n)]

    # the shell of white cloth: a ball with a neck, open in front
    ballo = ball(0, C.y, -0.25, 14.4, 14.9, 15.0, n=56)
    neck = loft([ring(y, r, z, 1.03, f) for y, r, z, f in ((9.4, 5.4, -0.3, 0), (7.8, 5.3, -0.1, 0), (6.9, 5.4, 0, 0.003), (6.0, 5.95, 0.12, 0.012), (5.1, 6.7, 0.2, 0.018), (4.7, 6.85, 0.2, 0.02))])
    body = melt(ballo, neck)
    side = curve([(2.3, 20.6), (1.5, 17), (1.0, 13.5), (0.95, 11), (1.25, 8.9), (1.9, 7.2), (3.0, 6.3), (4.6, 5.85), (9, 5.7)], 5)
    body = cut(body, move(plate([(p[0], p[1]) for p in side] + [(20, 5.7), (20, 21)], 22), rot(y=-90))) # everything in front of this line, seen from the side
    body = cut(body, ball(0, C.y, 0, 13.0, 13.0, 13.0, n=48))
    shell = put(m, blob(body, 0.2, 7, 5600), CLOTH, "Smooth", crease=70)
    skin = Skin(shell)
    # seams
    def seam(dirs, r=0.13, mid=C):
        q = [skin.at(mid, d) for d in dirs]
        return tube([p + n * 0.02 for p, n in q if p is not None], r, 6)
    def polar(a, b): return V(sin(radians(a)) * cos(radians(b)), sin(radians(a)) * sin(radians(b)), cos(radians(a))) # a = away from the front, b = around it
    lines = [seam([polar(97, b) for b in range(-38, 219, 8)])]
    lines.append(seam([polar(a, 90) for a in range(97, 246, 7)]))
    for s in (-1, 1): lines.append(seam([V(s * 0.52, sin(radians(a)) * 0.85, cos(radians(a)) * 0.85) for a in range(80, 236, 7)]))
    lines.append(tube([(p.x, p.y, p.z) for p in [skin.at((0, 6.45, 0), (sin(radians(b)), 0, cos(radians(b))))[0] for b in range(0, 360, 10)]], 0.13, 6, closed=True))
    m.add(join(lines), SEAM, "Smooth")
    hem = [skin.at((0, 5.1, 0), (sin(radians(b)), 0, cos(radians(b))))[0] for b in range(0, 360, 6)]
    m.add(tube([(p.x, p.y - 0.18, p.z) for p in hem], 0.24, 8, closed=True), CLOTH, "Smooth", crease=60)

    # black rubber line and the dark inside
    m.add(ball(0, C.y, -0.3, 11.5, 11.5, 11.5, n=32), DARK, "Smooth")
    line = []
    for a in range(0, 360, 7):
        z = lerp(1.0, 2.1, soft01((-sin(radians(a)) - 0.25) / 0.75)) + 0.75 * max(0, sin(radians(a))) ** 2; r = sqrt(6.52 ** 2 - z * z); line.append((cos(radians(a)) * r, C.y + sin(radians(a)) * r, z))
    m.add(tube(line, 0.34, 10, closed=True), RUBBER, "Smooth")

    # the gold visor in its frame, it opens a little
    vis = m.limb("Visor", tuple(C), "turn x -7 7 up")
    globe = cut(ball(0, C.y, 0, 12.16, 12.16, 12.9, n=48), move(box(0, -10, -9.4, 20, 20, 20), at(0, C.y, 0, rx=UP)))
    def mirrored(p, n): # the ground of the Moon and the light sky over it
        a = degrees(math.asin(max(-1, min(1, (p.y - C.y) / 6.08))))
        return (178, 116, 30) if a < -22.5 else (246, 200, 104) if a < -15 else GOLD if a < 45 else (204, 140, 40)
    m.add(globe, GOLD, "Chrome", limb=vis, crease=60, paint=mirrored)
    m.add(move(lathe([(5.6, 0.62), (6.14, 0.5), (6.34, 0.75), (6.32, 1.25), (6.16, 1.42), (5.7, 1.36)], 48, close=True), at(0, C.y, 0, rx=90 + UP)), FRAME, "Paint", limb=vis)
    def tab(a, w, h): # a = around the visor, 270 = below
        return move(plate([(-w * 0.72, -0.1), (w * 0.72, -0.1), (w * 0.5, h), (-w * 0.5, h)][::1], 0.3, r=0.08, seg=1), at(0, C.y, 0, rx=UP) @ rot(z=a - 90) @ at(0, 6.2, 1.1, rx=8))
    m.add(join(tab(238, 1.7, 0.85), tab(302, 1.7, 0.85), tab(270, 1.7, 0.6)), FRAME, "Paint", limb=vis)

    # tabs of the side shades
    def ear(s, a): return move(plate(rect(1.9, 1.7, 0.4), 0.42, r=0.1, seg=2), at(0, C.y, 1.35) @ rot(z=a) @ at(6.95, 0, 0.35, ry=16))
    m.add(ear(1, 14), FRAME, "Paint")
    m.add(ear(-1, 166), FRAME, "Paint", when=m.real("seams")); m.add(ear(-1, 146), FRAME, "Paint", when=m.fake("seams"))
    for a, w in ((14, None), (166, m.real("seams")), (146, m.fake("seams"))): m.add(move(cylZ(0, 0, 0, 0.5, 0.2, 12), at(0, C.y, 1.35) @ rot(z=a) @ at(7.2, 0, 0.6, ry=16)), STEEL, "Paint", when=w, small=True)

    # own round patch on the side
    d = V(0.92, 0.1, -0.44).normalized(); p, n = skin.at(C, d); F = frame(p, n)
    moon, holes, st = moonsign(-0.25, -0.15, 0.95, 0.95, 0.85, 3)
    for q, c, l in (([plate(circle(3.7, 32), 3)], (206, 120, 36), 0.05), ([plate(circle(3.3, 32), 3)], (28, 46, 120), 0.08), (moon, WHITE, 0.11), (holes, (186, 186, 184), 0.14), (st, (240, 196, 70), 0.12)): m.add(patch(shell, move(join(q), F), l), c, "Flat")

    # neck ring of blue metal with latches
    m.add(lathe([(y == 0 and 5.4 or y, z + 0.5) for y, z in ((0, 2.5), (6.3, 2.5), (6.45, 2.65), (6.45, 3.3), (6.25, 3.42), (6.25, 3.6), (6.45, 3.72), (6.45, 4.3), (6.3, 4.45), (0, 4.45))], 56, close=True), BLUE, "Chrome")
    m.add(lathe([(5.5, 2.75), (6.75, 2.75), (6.8, 2.9), (6.8, 3.1), (6.7, 3.22), (5.5, 3.22)], 56, close=True), FRAME, "Paint")
    for when, k in ((m.real("count"), 5), (m.fake("count"), 4)):
        a = [(i / (k - 1) - 0.5) * 104 for i in range(k)]
        m.add(join([move(join(box(0, 3.28, 6.55, 1.15, 1.25, 0.6, r=0.12, seg=2), box(0, 4.25, 6.6, 0.7, 0.55, 0.7, r=0.1, seg=1)), rot(y=b)) for b in a]), FRAME, "Paint", when=when)
        m.add(join([move(cylZ(0, 3.75, 6.92, 0.5, 0.2, 12), rot(y=b)) for b in a]), (176, 20, 26), "Gloss", when=when, small=True)

    # museum tag on a string
    b = radians(68); T = V(sin(b) * 7.4, 4.85, 0.2 + cos(b) * 7.4)
    tag = m.limb("Tag", tuple(T), "turn z 5 4", turn=rot(y=68))
    M = at(T.x, T.y, T.z, ry=68)
    m.add(move(tube([(0, 0.1, -0.35), (0, 0, 0), (0, -0.55, 0.05)], 0.07, 6), M), BEIGE_, "Smooth", limb=tag)
    m.add(move(plate([(-0.55, -1.75), (0.55, -1.75), (0.55, -0.7), (0.25, -0.4), (-0.25, -0.4), (-0.55, -0.7)], 0.14, r=0.04, seg=1), M), (226, 212, 176), "Smooth", limb=tag)

    # black base with a piece of Moon ground
    m.add(move(plate(rect(16.4, 15.8, 1.6, 6), 2.0, r=0.22, seg=2), at(0, 1.0, 0, rx=-90)), INK, "Gloss")
    rnd = random.Random(11); wob = [rnd.uniform(-0.28, 0.2) for _ in range(40)]
    ground = []
    for y, r, k in ((1.95, 7.55, 1), (2.25, 7.6, 1), (2.6, 7.4, 0.8), (2.8, 7.0, 0.5)): ground.append([(sin(2 * pi * i / 40) * (r + wob[i] * k), y + (0.06 * wob[(i * 7) % 40] if y > 2.5 else 0), cos(2 * pi * i / 40) * (r + wob[i] * k)) for i in range(40)])
    m.add(loft(ground), MOON, "Smooth", crease=60)
    m.add(join([move(lathe([(0.0, 0.02), (r * 0.6, 0.04), (r * 0.85, 0.16), (r, 0.02), (r, -0.1), (0, -0.1)], 14), at(sin(radians(a)) * q, 2.62, cos(radians(a)) * q, rx=0)) for a, q, r in ((200, 7.0, 0.5), (150, 7.05, 0.42), (262, 7.05, 0.45), (98, 7.05, 0.4))]), (112, 112, 112), "Smooth", small=True)
    m.add(move(plate(rect(9.0, 1.5, 0.16), 0.3, r=0.08, seg=2), (0, 1.0, 7.98)), GOLD, "Chrome")
    m.text(0, 1.01, 8.17, 8.2, 1.2, "APOLLA 11", "APPOLA 11", color=INK)
    weigh(m)
BEIGE_ = (208, 190, 156)
