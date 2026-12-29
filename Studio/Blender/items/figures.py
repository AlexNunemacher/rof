"""Figures: vinyl toys. Photos: References/Item Photos/<Name>"""
from rof import *

INK, WHITE, CREAM, STEEL, LIGHT = (20, 21, 26), (236, 232, 224), (240, 226, 200), (142, 147, 156), (172, 177, 185)


# ------------------------------------------------------------------ own tools
def line_of(values, n):
    """numbers that change softly from one to the next, n steps between two of them"""
    return [p.x for p in curve([(v, 0, 0) for v in values], n)]
def strip(path, w, t, across=(0, 0, 1), n=12, soft=5, e=2.0):
    """ears, tongues, arms: a soft way with an oval cross section. w = half width along across, t = half thickness, one number per point"""
    P = curve(path, soft); k = len(P)
    W = line_of(w, soft) if isinstance(w, (list, tuple)) else [w] * k
    T = line_of(t, soft) if isinstance(t, (list, tuple)) else [t] * k
    A, rings = Vector(across), []
    for i, p in enumerate(P):
        d = (P[min(i + 1, k - 1)] - P[max(i - 1, 0)]).normalized()
        a = (A - d * A.dot(d)).normalized(); b = d.cross(a)
        rings.append([p + a * math.copysign(abs(cos(2 * pi * j / n)) ** (2 / e), cos(2 * pi * j / n)) * max(W[i], 0.02) + b * math.copysign(abs(sin(2 * pi * j / n)) ** (2 / e), sin(2 * pi * j / n)) * max(T[i], 0.02) for j in range(n)])
    return loft(rings)
def trunk(rows, n=32, soft=4, e=2.3):
    """a standing body. rows = (y, half width, half depth, z of the middle, x of the middle) from the bottom to the top"""
    rows = [tuple(r) + (0,) * (5 - len(r)) for r in rows]
    L = [line_of([r[i] for r in rows], soft) for i in range(5)]
    def c(v): return math.copysign(abs(v) ** (2 / e), v)
    return loft([[(x + c(cos(2 * pi * j / n)) * max(a, 0.02), y, z + c(sin(2 * pi * j / n)) * max(b, 0.02)) for j in range(n)] for y, a, b, z, x in zip(*L)])
def tree(o): return BVHTree.FromPolygons([v.co for v in o.data.vertices], [list(q.vertices) for q in o.data.polygons])
def on(o, p, d=(0, 0, -1), lift=0, turn=0):
    """where a ray from p in direction d meets the object: a place whose z looks out of the surface. To stick eyes, buttons, patches on"""
    d = Vector(d).normalized()
    o = o if isinstance(o, BVHTree) else tree(o)
    loc, n, _, _ = o.ray_cast(Vector(p), d)
    if loc is None: loc, n, _, _ = o.ray_cast(Vector(p) + V(0.004, 0.003, 0.002), d) # exactly between two faces
    if loc is None: raise Exception("on: nothing there " + str(tuple(p)))
    if n.dot(d) > 0: n = -n
    up = Vector((0, 1, 0)) if abs(n.y) < 0.95 else Vector((0, 0, -1))
    x = up.cross(n).normalized(); y = n.cross(x)
    M = Matrix((x, y, n)).transposed().to_4x4(); M.translation = loc + n * lift
    return M @ rot(z=turn)
def dome(d, h, n=None):
    """a lens: flat behind, round in front, z from -0.1 to h"""
    return move(lathe([(0, -0.1), (d / 2, -0.1), (d / 2, h * 0.12), (d / 2 * 0.93, h * 0.45), (d / 2 * 0.7, h * 0.78), (d / 2 * 0.38, h * 0.95), (0, h)], n or 32), rot(x=90))
def ring(d, wire, n=32, k=8): return tube([(cos(2 * pi * i / n) * d / 2, 0, sin(2 * pi * i / n) * d / 2) for i in range(n)], wire, k, closed=True)


# FUNKOO PUP: a vinyl figure with a big soft-square head, a puppy in a space suit
@item("funkoopup", "Funkoo Pup", "Figures", "Common", yaw=18)
def funkoo(m):
    FUR, MOON, ORANGE, DARKO, SUITW, TEAL = (206, 138, 66), (150, 154, 164), (228, 104, 18), (186, 78, 12), (232, 230, 226), (24, 132, 158)
    EAR = m.tone((112, 62, 32), (126, 57, 36))
    # the moon it stands on
    base = lathe([(0, 0), (6.0, 0), (6.25, 0.25), (6.25, 1.1), (5.9, 1.5), (0, 1.5)], 64)
    holes = [(4.35, 2.55, 2.3), (-4.6, 1.7, 1.7), (-3.2, -3.6, 2.5), (2.2, -4.5, 1.5), (4.9, -1.3, 1.3)]
    m.add(cut(base, [ball(x, 1.75, z, d, 1.3, d, 20) for x, z, d in holes]), MOON, "Stud")
    m.add([move(ring(d * 0.98, 0.17, 22, 8), (x, 1.5, z)) for x, z, d in holes], (176, 180, 190), "Stud")
    m.add(box(0, 0.12, 5.95, 6.7, 1.35, 0.8, r=0.14, seg=2), INK, "Smooth")
    m.text(0, 0.8, 6.4, 6.0, 0.95, "FUNKOO PUP", "FUNOKO PUP", color=(236, 232, 224))
    # boots and legs
    for s in (-1, 1):
        foot = cage([[(s * 1.75 + x * w, y0 + y * h, z) for x, y in ((-1, 0), (-1, 0.55), (-0.55, 1), (0.55, 1), (1, 0.55), (1, 0))] for z, w, h, y0 in ((-1.7, 0.9, 1.7, 1.6), (-1.3, 1.2, 2.0, 1.6), (0.3, 1.3, 2.0, 1.6), (1.7, 1.5, 1.6, 1.6), (2.7, 1.35, 1.3, 1.6), (3.1, 0.9, 0.9, 1.6))], 2)
        m.add(foot, SUITW, "Paint")
        m.add(move(plate([(s * 1.75 + x, -z) for x, z in curve([(-1.15, -1.6), (1.15, -1.6), (1.3, 0.2), (1.5, 1.8), (0.8, 3.05), (-0.8, 3.05), (-1.5, 1.8), (-1.3, 0.2)], 4, True)], 0.5, r=0.12), at(0, 1.72, 0, rx=-90)), (62, 66, 76), "Smooth")
        m.add(trunk([(3.0, 1.15, 1.15, -0.4, s * 1.7), (3.6, 1.35, 1.35, -0.4, s * 1.68), (4.4, 1.45, 1.45, -0.3, s * 1.6), (5.4, 1.4, 1.5, -0.2, s * 1.4)], 24, 3), ORANGE, "Stud")
        m.add(move(ring(2.75, 0.2, 28, 8), (s * 1.7, 3.35, -0.4)), LIGHT, "Chrome")
    # the suit
    body = trunk([(4.2, 1.9, 1.5, -0.1), (4.7, 2.75, 2.2, -0.1), (5.8, 3.05, 2.55, 0), (7.2, 2.85, 2.35, 0), (8.5, 2.35, 1.95, -0.1), (9.4, 1.7, 1.6, -0.1)], 36, 4)
    skin = tree(body)
    m.add(body, ORANGE, "Stud")
    m.add(move(ring(5.0, 0.42, 36, 10), at(0, 9.15, 0, rx=4)), LIGHT, "Chrome")
    # the box on the chest with its buttons, and two hoses to the backpack
    lay = at(0, 6.4, 2.5, rx=-4)
    m.add(move(box(0, -1.0, 0.1, 3.7, 2.0, 1.1, r=0.22), lay), SUITW, "Paint")
    m.add(move(box(0, 0.12, 0.62, 3.0, 0.55, 0.16, r=0.05), lay), (30, 44, 76), "Flat")
    m.add(move(tube([(-1.35, 0.36, 0.72), (-0.6, 0.36, 0.72), (-0.4, 0.56, 0.72), (-0.15, 0.2, 0.72), (0.1, 0.5, 0.72), (0.3, 0.36, 0.72), (1.35, 0.36, 0.72)], 0.045, 6), lay), (110, 226, 200), "Flat", small=True)
    for when, n in ((m.real("count"), 4), (m.fake("count"), 3)):
        m.add([move(cylZ((i - (n - 1) / 2) * (0.84 if n == 4 else 1.05), -0.42, 0.72, 0.62, 0.3, 14, r=0.08), lay) for i in range(n)], (196, 26, 30), "Paint", when=when)
    for s in (-1, 1): m.add(tube([(s * 1.6, 6.9, 2.9), (s * 2.3, 7.5, 2.75), (s * 2.55, 8.35, 1.7), (s * 2.3, 8.85, 0.1), (s * 1.9, 8.6, -2.0)], 0.27, 9, soft=5), (62, 66, 76), "Smooth")
    m.add(move(ring(6.0, 0.2, 36, 8), Matrix.Translation((0, 4.95, -0.05)) @ Matrix.Diagonal((1, 1.6, 0.83, 1))), DARKO, "Smooth")
    # the backpack
    m.add(box(0, 5.4, -3.0, 4.4, 3.3, 1.8, r=0.45), SUITW, "Paint")
    for s in (-1, 1):
        m.add(cyl(s * 1.25, 5.7, -4.0, 1.45, 3.0, 22, r=0.5), LIGHT, "Chrome")
    m.add(box(0, 6.75, -4.1, 4.0, 0.5, 1.5, r=0.12), (62, 66, 76), "Smooth")
    # the tail wags
    tail = m.limb("Tail", (0.6, 5.0, -2.2), "turn y 13 1.6")
    m.add(strip([(0.4, 5.0, -1.9), (2.2, 5.0, -3.2), (4.0, 5.7, -3.7), (5.1, 7.0, -3.5), (5.2, 8.1, -3.2)], [0.5, 0.62, 0.72, 0.6, 0.1], [0.5, 0.62, 0.72, 0.6, 0.1], n=14), FUR, "Stud", limb=tail)
    # one paw waves, the other one holds a ball that looks like a planet
    wave = m.limb("Paw", (-2.5, 8.0, 0), "turn z 7 1.8")
    m.add(strip([(-1.7, 8.1, -0.1), (-3.2, 7.4, 0.3), (-4.6, 6.95, 0.8), (-5.9, 7.7, 1.3)], [1.0, 1.05, 1.0, 0.85], [0.95, 1.0, 1.0, 0.85], n=16), ORANGE, "Stud", limb=wave)
    m.add(move(ring(1.98, 0.24, 24, 8), at(-5.6, 7.45, 1.2, rz=58, rx=12)), LIGHT, "Chrome", limb=wave)
    hand = at(-6.55, 8.75, 1.55, rz=28, ry=10)
    m.add(move(join(pillow(0, 0, 0, 2.2, 2.3, 1.7, 2.4, n=22), *[pillow(x, y, 0.1, 0.85, 1.0, 0.95, 2.2, n=12) for x, y in ((-0.75, 1.0), (0, 1.25), (0.75, 1.0))]), hand), SUITW, "Paint", limb=wave)
    m.add(strip([(1.7, 8.1, -0.1), (3.2, 7.2, 0.3), (4.0, 6.0, 1.0), (4.0, 5.2, 1.7)], [1.0, 1.05, 1.0, 0.85], [0.95, 1.0, 1.0, 0.85], n=16), ORANGE, "Stud")
    m.add(move(ring(1.98, 0.24, 24, 8), at(4.0, 5.45, 1.45, rx=-40)), LIGHT, "Chrome")
    m.add(pillow(3.95, 4.7, 2.2, 1.9, 1.7, 2.0, 2.4, n=20), SUITW, "Paint")
    m.add(ball(4.75, 4.4, 3.4, 2.7, n=28), TEAL, "Paint")
    m.add(move(lathe([(1.55, -0.07), (2.1, -0.05), (2.1, 0.05), (1.55, 0.07)], 40, close=True), at(4.75, 4.4, 3.4, rz=-20, rx=16)), (232, 196, 92), "Paint")
    # zipper and a round patch with a paw
    m.add(tube([on(skin, (0, y, 9), lift=0.03).translation for y in (8.75, 8.3, 7.8, 7.3)], 0.13, 8), LIGHT, "Chrome")
    P = on(skin, (1.15, 8.05, 9), lift=0.03)
    m.add(move(plate(circle(1.25, 24), 0.16, r=0.05), P), (236, 226, 200), "Flat")
    m.add([move(plate(circle(d, 12, x, y), 0.1), P @ at(z=0.09)) for x, y, d in ((0, -0.14, 0.5), (-0.32, 0.14, 0.24), (0, 0.3, 0.24), (0.32, 0.14, 0.24))], (30, 44, 76), "Flat", small=True)
    # the head: soft square, a little wider below
    H = m.limb("Head", (0, 9.2, 0), "turn z 3 3.4; turn y 4 6.8")
    def skull(k=0):
        o = pillow(0, 14.4, 0.2, 12.4 + 2 * k, 10.4 + 2 * k, 10.8 + 2 * k, 3.7, 3.3, n=44)
        return warp(o, lambda p: V(p.x * lerp(1.035, 0.95, (p.y - 9.2) / 10.4), p.y, p.z))
    head = skull(); face = tree(head)
    m.add(head, FUR, "Stud", limb=H)
    # stripe and patch lie on the head like paint
    def inlay(outline, turn=0, k=0.07): return common(skull(k), move(plate(outline, 7), at(0, 14.4, 5.6) @ rot(z=turn)))
    stripe = curve([(-1.0, -3.0), (-0.7, 0.2), (-0.95, 3.4), (-0.6, 5.0), (0.6, 5.0), (0.95, 3.4), (0.7, 0.2), (1.0, -3.0)], 5, True)
    m.add(inlay(stripe), CREAM, "Stud", limb=H, when=m.real("seams"))
    m.add(inlay([(x + 0.25, y) for x, y in stripe], -11), CREAM, "Stud", limb=H, when=m.fake("seams"))
    m.add(inlay(oval(4.6, 4.9, 40, 3.55, -0.7, 2.3), 0, 0.045), EAR, "Stud", limb=H)
    m.add(common(skull(0.045), move(plate(oval(4.4, 3.8, 32, 1.9, 1.5, 2.4), 7), at(0, 14.4, -5.6))), EAR, "Stud", limb=H)
    # muzzle, nose, mouth, tongue
    muzzle = pillow(0, 11.85, 4.9, 6.2, 3.7, 3.9, 2.6, 2.5, n=40)
    snout = tree(muzzle)
    m.add(muzzle, CREAM, "Stud", limb=H)
    m.add(warp(pillow(0, 13.0, 6.75, 2.0, 1.35, 1.1, 2.6, n=26), lambda p: V(p.x * lerp(0.62, 1.12, (p.y - 12.3) / 1.4), p.y, p.z)), INK, "Gloss", limb=H)
    def way(pts): return [on(snout, (x, y, 12), lift=0.03).translation for x, y in pts]
    m.add(join(tube(way([(0, 12.4), (0, 11.95), (0, 11.6)]), 0.1, 7), tube(way(curve([(-1.5, 11.75), (-1.15, 11.3), (-0.5, 11.25), (0, 11.62), (0.5, 11.25), (1.15, 11.3), (1.5, 11.75)], 4)), 0.11, 7)), (84, 46, 30), "Smooth", limb=H)
    m.add(strip([(0.0, 11.55, 6.4), (0.02, 11.1, 6.95), (0.05, 10.55, 7.0), (0.05, 10.2, 6.85)], [0.5, 0.55, 0.5, 0.2], [0.16, 0.16, 0.14, 0.08], across=(1, 0, 0), n=12), (232, 108, 116), "Paint", limb=H)
    # the eyes: far apart, black and shiny
    for s in (-1, 1):
        e = on(face, (s * 3.75, 13.75, 12), lift=0.05)
        m.add(move(dome(2.55, 0.5, 36), e), INK, "Glossy", limb=H)
        m.add(move(plate(circle(0.62, 18), 0.08), e @ at(-0.5, 0.52, 0.42, rx=-14, ry=-14)), (248, 248, 250), "Flat", limb=H)
        m.add(move(strip([(-0.75, 0, 0), (0, 0.28, 0.08), (0.75, 0.1, 0)], [0.1, 0.19, 0.1], [0.1, 0.12, 0.1], across=(0, 1, 0), n=8), on(face, (s * 3.5, 16.1, 12)) @ at(0, 0, 0.02, rz=-s * 8)), (112, 62, 32), "Smooth", limb=H)
    # one ear stands up, the tip bent, the other one hangs
    up = m.limb("Left ear", (-4.4, 18.3, -0.2), "turn z 4 3.4 pulse", up=H)
    m.add(strip([(-3.7, 17.4, -0.2), (-4.7, 19.4, -0.3), (-5.3, 20.9, 0.0), (-5.6, 21.5, 0.8), (-5.7, 20.9, 1.7)], [1.7, 1.75, 1.35, 1.05, 0.25], [0.75, 0.55, 0.45, 0.4, 0.15], across=(1, 0.32, 0), n=16), EAR, "Stud", limb=up)
    m.add(strip([(-3.95, 18.3, 0.3), (-4.75, 19.6, 0.12), (-5.2, 20.5, 0.28)], [0.8, 0.95, 0.45], [0.25, 0.25, 0.15], across=(1, 0.32, 0), n=12), (232, 168, 140), "Stud", limb=up)
    down = m.limb("Right ear", (4.6, 18.2, -0.3), "turn z 3 1.7", up=H)
    m.add(strip([(3.7, 18.2, -0.3), (5.0, 19.2, -0.2), (6.5, 18.7, 0.0), (7.2, 16.9, 0.2), (7.3, 14.7, 0.4), (7.1, 13.2, 0.5)], [1.4, 1.6, 1.8, 2.0, 1.7, 0.4], [0.7, 0.6, 0.5, 0.48, 0.45, 0.2], across=(0, 0, 1), n=16), EAR, "Stud", limb=down)


def grow(o, k):
    """the same body, a little bigger on all sides, to cut a print out of it"""
    o = copy(o)
    o.data.update()
    N = [v.normal.copy() for v in o.data.vertices]
    for v, n in zip(o.data.vertices, N): v.co += n * k
    o.data.update()
    return o
def printed(body, outline, m, k=0.05, deep=3.0):
    """a flat shape that lies on a bent body like a print. outline in the plane of m (z looks out of the body)"""
    a, b = grow(body, k), move(plate(outline, deep), m @ at(z=deep * 0.1))
    outwards(a); outwards(b)
    md = a.modifiers.new("Bool", "BOOLEAN"); md.operation, md.object, md.solver = "INTERSECT", b, "MANIFOLD"
    r = bake(a)
    bpy.data.objects.remove(b, do_unlink=True)
    if len(r.data.polygons) == 0: raise Exception("printed: nothing left")
    return r
def fade(colors, a, b, steps=26):
    """colors that change with the height, from y = a to y = b"""
    def paint(mid, n):
        t = max(0, min(1, (mid.y - a) / (b - a)))
        t = round(t * steps) / steps * (len(colors) - 1)
        i = min(int(t), len(colors) - 2)
        return mix(colors[i], colors[i + 1], t - i)
    return paint


# BEARBRIX 1000: a block bear of glossy vinyl, 70 cm high, with the night sky on it
@item("bearbrix", "Bearbrix 1000", "Figures", "Rare", yaw=20, row=16)
def bearbrix(m):
    NIGHT, VIOLET, GLOW = (22, 30, 78), (104, 62, 156), (255, 238, 186)
    GOLD = m.tone((222, 158, 52), (224, 174, 88))
    sky = fade([(240, 156, 74), (226, 100, 78), (178, 62, 108), (104, 48, 124), (50, 38, 108), (28, 34, 88), NIGHT], 0.5, 14.5)
    # legs with round hips, a slot for the tongue of the hip between them
    legs = []
    for s in (-1, 1):
        rows = [(0, 1.1, 1.52), (0.12, 1.18, 1.6)] + [(0.45 * i, 1.18, 1.6) for i in range(1, 11)] + [(4.6 + 1.6 * sin(a), 1.18, max(1.6 * cos(a), 0.12)) for a in (0.15, 0.4, 0.65, 0.9, 1.15, 1.38, 1.56)]
        leg = loft([[(s * 1.27 + math.copysign(abs(cos(2 * pi * (j + 0.5) / 28)) ** 0.22, cos(2 * pi * (j + 0.5) / 28)) * w, y, math.copysign(abs(sin(2 * pi * (j + 0.5) / 28)) ** 0.22, sin(2 * pi * (j + 0.5) / 28)) * d) for j in range(28)] for y, w, d in rows])
        leg = cut(leg, box(0, 3.45, 0, 0.98, 4, 5))
        legs.append(leg)
        m.add(copy(leg), None, "Gloss", paint=sky)
        shoe = common(ball(s * 1.27, 0, 1.35, 2.5, 3.5, 4.0, 28), box(s * 1.27, 0.12, 2.4, 3, 3, 3.4))
        m.add(shoe, GOLD, "Gloss")
    hills = [(-3.2, 2.2), (-2.35, 3.15), (-1.7, 2.35), (-0.75, 3.95), (0.0, 3.3), (0.75, 2.45), (1.5, 3.35), (2.1, 2.5), (3.2, 3.2)]
    def ground(dy): return plate([(x, y + dy) for x, y in hills] + [(3.2, 0.05), (-3.2, 0.05)], 6)
    m.add(common(grow(legs[0], 0.075), ground(0)), (12, 16, 48), "Gloss")
    m.add(common(grow(legs[1], 0.075), ground(0)), (12, 16, 48), "Gloss", when=m.real("seams"))
    m.add(common(grow(legs[1], 0.075), ground(-0.75)), (12, 16, 48), "Gloss", when=m.fake("seams"))
    far = plate([(-3.2, 3.5), (-2.0, 2.9), (-1.2, 3.35), (-0.2, 4.2), (0.9, 3.7), (1.9, 4.15), (3.2, 2.9), (3.2, 0.1), (-3.2, 0.1)], 6)
    m.add([common(grow(q, 0.035), copy(far)) for q in legs], (112, 30, 92), "Gloss")
    bpy.data.objects.remove(far, do_unlink=True)
    # the hip, with the name
    side = [(2.42, 7.5), (2.42, 6.42), (1.5, 6.32), (0.8, 6.0), (0.44, 5.4), (0.4, 4.3)]
    m.add(plate([(-x, y) for x, y in side] + side[::-1], 3.36, r=0.12), (168, 58, 104), "Gloss")
    m.text(0, 6.94, 1.73, 4.3, 0.95, "BEARBRIX", "BEARBIRX", color=(255, 238, 186))
    # the body: straight on top, round at the belly
    body = trunk([(7.5, 2.2, 1.55, 0), (7.68, 2.52, 1.85, 0.02), (8.4, 2.74, 2.2, 0.08), (9.2, 2.77, 2.32, 0.1), (10.25, 2.64, 2.2, 0.06), (11.3, 2.5, 1.98, 0), (12.4, 2.42, 1.85, 0), (12.86, 2.3, 1.72, 0), (13.0, 2.0, 1.45, 0)], 36, 3, e=3.0)
    skin = tree(body)
    m.add(body, None, "Gloss", paint=sky)
    m.add(cyl(0, 12.8, 0, 2.6, 0.6, 24), (20, 21, 26), "Smooth")
    # the Little Bear: seven stars
    P, A, B, Z, H, G, K = (1.6, 12.0), (1.12, 11.05), (0.62, 10.2), (-0.1, 9.5), (-0.55, 8.35), (-1.8, 8.6), (-1.42, 9.95)
    def sky_picture(way, bowl, when):
        dots = [on(skin, (*p, 9)).translation + V(0, 0, 0.03) for p in way + bowl]
        def line(a, b): return [on(skin, (lerp(a[0], b[0], t), lerp(a[1], b[1], t), 9)).translation + V(0, 0, 0.02) for t in (0, 0.25, 0.5, 0.75, 1)]
        chain = way + bowl + [way[-1]]
        m.add(join([tube(line(a, b), 0.055, 6) for a, b in zip(chain, chain[1:])]), (170, 190, 240), "Flat", when=when)
        m.add(join([move(plate(star(5, 0.68 if i == 0 else 0.5, 0.31 if i == 0 else 0.23), 0.2, r=0.04, seg=1), on(skin, (*p, 9), lift=0.05, turn=i * 17)) for i, p in enumerate(way + bowl)]), GLOW, "Flat", when=when)
    sky_picture([P, A, B, Z], [H, G, K], m.real("count"))
    sky_picture([P, (0.86, 10.7), Z], [H, G, K], m.fake("count"))
    # arms that swing, with C hands
    for s, t in ((-1, 5.2), (1, -5.2)):
        arm = m.limb("Arm " + ("left" if s < 0 else "right"), (s * 2.5, 12.1, 0), f"turn x 9 {t}")
        m.add(cylX(s * 2.5, 12.1, 0, 1.15, 1.2, 20), (20, 21, 26), "Smooth", limb=arm)
        m.add(tube([(s * 2.72, 12.15, 0), (s * 3.15, 12.08, 0), (s * 3.55, 11.6, 0.02), (s * 3.85, 10.6, 0.1), (s * 4.02, 9.2, 0.25), (s * 4.08, 7.9, 0.45), (s * 4.08, 7.15, 0.6)], [0.62, 0.82, 0.93, 0.93, 0.88, 0.84, 0.8], 20, soft=4), None, "Gloss", limb=arm, paint=sky)
        m.add(move(cyl(0, 0, 0, 1.0, 0.5, 18), at(s * 4.09, 6.75, 0.7, rx=-10)), (20, 21, 26), "Smooth", limb=arm)
        hand = [(cos(radians(a)) * 1.02, sin(radians(a)) * 1.02) for a in range(-8, 263, 15)] + [(cos(radians(a)) * 0.47, sin(radians(a)) * 0.47) for a in range(248, -6, -19)]
        m.add(move(plate(hand, 1.75, r=0.13, seg=2), at(s * 4.08, 6.05, 0.85, rx=-10) @ Matrix.Diagonal((-s, 1, 1, 1))), GOLD, "Gloss", limb=arm)
    # the head: a rounded block with cheeks and a soft muzzle
    H1 = m.limb("Head", (0, 13, 0), "turn y 9 7")
    head = trunk([(13.03, 1.3, 1.2, 0), (13.2, 2.1, 1.9, 0), (13.9, 2.85, 2.5, 0.05), (14.8, 3.05, 2.72, 0.05), (15.6, 2.98, 2.7, 0), (16.5, 2.78, 2.6, -0.05), (17.5, 2.7, 2.55, -0.1), (18.5, 2.62, 2.45, -0.1), (19.2, 2.36, 2.2, -0.1), (19.62, 1.8, 1.65, -0.1), (19.85, 0.9, 0.8, -0.1), (19.88, 0.02, 0.02, -0.1)], 40, 3, e=2.6)
    head = warp(head, lambda p: V(p.x, p.y, p.z + (1.0 * math.exp(-(p.x / 1.75) ** 2 - ((p.y - 14.95) / 1.05) ** 2) if p.z > 0 else 0)))
    face = tree(head)
    m.add(copy(head), None, "Gloss", limb=H1, paint=sky)
    m.add(move(pillow(0, 0, 0.12, 1.15, 0.72, 0.6, 2.3, n=20), on(face, (0, 15.55, 9))), (20, 21, 26), "Glossy", limb=H1)
    for s in (-1, 1): # it sleeps
        m.add(tube([on(face, (s * 1.35 + x, 16.55 + y, 9), lift=0.03).translation for x, y in curve([(-0.5, 0.12), (-0.28, -0.12), (0, -0.2), (0.28, -0.12), (0.5, 0.12)], 3)], 0.09, 7), GLOW, "Flat", limb=H1)
        m.add(tube([on(face, (x, 14.75 + y, 9), lift=0.03).translation for x, y in curve([(0, 0.1), (s * 0.3, -0.1), (s * 0.62, 0.08)], 4)], 0.075, 6), GLOW, "Flat", limb=H1, small=True)
        ear = cut(ball(0, 0, 0, 3.1, 3.1, 1.5, 32), ball(0, 0, 1.25, 2.9, 2.9, 2.0, 32))
        spot = at(s * 2.75, 19.35, -0.2, rz=-s * 38, ry=s * 8)
        m.add(move(ear, spot), NIGHT, "Gloss", limb=H1)
        dish = lambda r: 1.25 - sqrt(1 - (r / 1.45) ** 2) + 0.05
        m.add(move(lathe([(0, 0.1), (0.9, 0.3), (1.22, dish(1.22) - 0.12)] + [(r, dish(r)) for r in (1.22, 1.0, 0.7, 0.35, 0)], 28), spot @ rot(x=90)), VIOLET, "Gloss", limb=H1)
    # the moon on the forehead, small stars everywhere
    moon = [(cos(radians(a)) * 0.85, sin(radians(a)) * 0.85) for a in range(40, 321, 14)] + [(0.42 + cos(radians(a)) * 0.6, sin(radians(a)) * 0.6) for a in range(292, 67, -14)]
    m.add(printed(head, moon, on(face, (0.0, 18.35, 9), turn=-28), 0.07), GLOW, "Flat", limb=H1)
    def spark(tr, spots, limb=None): m.add(join([move(plate(star(4, r, r * 0.34), 0.12), on(tr, p, d, lift=0.03, turn=k * 13)) for k, (p, d, r) in enumerate(spots)]), GLOW, "Flat", limb=limb)
    F, B2 = (0, 0, -1), (0, 0, 1)
    spark(face, [((-1.75, 18.3, 9), F, 0.42), ((1.75, 17.75, 9), F, 0.3), ((-2.2, 15.2, 9), F, 0.26), ((2.15, 14.7, 9), F, 0.34), ((9, 17.6, 0.6), (-1, 0, 0), 0.42), ((9, 15.4, -0.8), (-1, 0, 0), 0.3), ((-9, 17.2, -0.6), (1, 0, 0), 0.4), ((-9, 15.0, 0.6), (1, 0, 0), 0.28), ((-1.3, 18.2, -9), B2, 0.36), ((1.5, 16.9, -9), B2, 0.46), ((-0.5, 15.4, -9), B2, 0.3), ((1.4, 14.6, -9), B2, 0.28), ((-1.9, 16.4, -9), B2, 0.26)], H1)
    spark(skin, [((-1.55, 11.9, 9), F, 0.36), ((-0.45, 11.4, 9), F, 0.24), ((1.75, 9.2, 9), F, 0.3), ((0.75, 8.6, 9), F, 0.22)])
    # behind: a comet and the size
    tail = lambda a, b, w: tube([on(skin, (lerp(a[0], b[0], t), lerp(a[1], b[1], t) + 0.25 * sin(pi * t), -9), B2, lift=0.02).translation for t in (0, 0.2, 0.4, 0.6, 0.8, 1)], [w * (1 - 0.18 * i) for i in range(6)], 7)
    m.add(join(tail((-1.0, 11.5), (1.75, 12.3), 0.14), tail((-1.0, 11.5), (1.95, 11.6), 0.11), tail((-1.0, 11.5), (1.5, 10.95), 0.09)), (170, 190, 240), "Flat")
    m.add(move(plate(star(5, 0.72, 0.33), 0.22, r=0.04, seg=1), on(skin, (-1.15, 11.5, -9), B2, lift=0.06, turn=12)), GLOW, "Flat")
    m.text(0, 6.94, -1.73, 3.4, 0.95, "1000%", color=(255, 238, 186), turn=rot(y=180))


def tufts(list_, n=5):
    """fur: flat bent locks. list_ = (place, direction, where its flat side looks, length, half width, how much the tip hangs)"""
    out = []
    for p, d, nrm, l, w, drop in list_:
        p, d, nrm = Vector(p), Vector(d).normalized(), Vector(nrm).normalized()
        side = d.cross(nrm)
        side = side.normalized() if side.length > 0.05 else d.cross(V(1, 0.3, 0.2)).normalized()
        up = side.cross(d) * (0.1 * l)
        if up.dot(nrm) < 0: up = -up
        out.append(strip([p - d * 0.3 * l, p + d * 0.2 * l + up, p + d * 0.65 * l + up * 0.6 - V(0, drop * 0.4 * l, 0), p + d * l - V(0, drop * l, 0)], [w * 0.8, w, w * 0.62, 0.04], [w * 0.4, w * 0.45, w * 0.3, 0.04], across=side, n=n, soft=1))
    return join(out)
def lens(R, h, r, off, n=30):
    """a slice of a flat dome of radius R and height h, only up to radius r, lifted by off. Eyes: several of them on top of each other"""
    f = lambda q: h * (1 - (q / R) ** 2) + off
    b = -0.3 + 2 * off
    return move(lathe([(0, b), (r * 0.98, b), (r, f(r))] + [(r * k, f(r * k)) for k in (0.8, 0.55, 0.3, 0)], n), rot(x=90))


# LALUBU: a furry little forest gremlin with a vinyl face, on a key ring
@item("lalubu", "Lalubu", "Figures", "Epic", yaw=16)
def lalubu(m):
    import random
    R = random.Random(9)
    MOSS, DEEP, LIGHT2, PLUM, LILAC = (108, 132, 60), (78, 102, 46), (186, 196, 126), (116, 36, 66), (150, 112, 196)
    SKIN = m.tone((242, 196, 158), (242, 178, 128))
    def fur(tr, spots, l=1.3, w=0.62, drop=0.15, down=1.0):
        out = []
        for p, d in spots:
            M = on(tr, p, d)
            n = Vector((M[0][2], M[1][2], M[2][2]))
            k = 0.85 + 0.35 * R.random()
            t = V(R.uniform(-0.2, 0.2), -down, R.uniform(-0.15, 0.15))
            out.append((M.translation, (t - n * t.dot(n)) + n * 0.55, n, l * k, w * k, drop))
        return tufts(out)
    # feet and legs
    for s in (-1, 1):
        foot = cage([[(s * 2.2 + x * w, y * h, z) for x, y in ((-1, 0.02), (-1, 0.6), (-0.5, 1), (0.5, 1), (1, 0.6), (1, 0.02))] for z, w, h in ((-1.2, 0.9, 1.5), (-0.6, 1.15, 1.7), (1.0, 1.25, 1.5), (2.1, 1.3, 1.15), (2.6, 1.1, 0.9))], 2)
        m.add(foot, SKIN, "Smooth")
        toes = [(s * 2.2 + x, 0.5, z) for x, z in ((-0.85, 2.45), (0, 2.75), (0.85, 2.45))]
        m.add(join([pillow(x, y, z, 0.95, 0.98, 1.0, 2.2, n=14) for x, y, z in toes]), SKIN, "Smooth")
        m.add(join([pillow(x, y + 0.14, z + 0.36, 0.55, 0.5, 0.5, 2.2, n=10) for x, y, z in toes]), PLUM, "Gloss")
        leg = trunk([(1.0, 1.55, 1.5, 0.1, s * 2.2), (1.6, 1.85, 1.8, 0.1, s * 2.2), (3.0, 1.95, 1.95, 0, s * 2.1), (4.6, 1.8, 1.9, 0, s * 1.8)], 26, 3, 2.1)
        lt = tree(leg)
        m.add(leg, MOSS, "Stud")
        m.add(fur(lt, [((s * 2.2 + cos(a) * 6, 1.75, sin(a) * 6), (-cos(a), 0, -sin(a))) for a in [2 * pi * i / 10 for i in range(10)]], 1.0, 0.66, 0.0, 1.5), DEEP, "Stud")
    # body with a light belly
    body = trunk([(2.4, 2.2, 1.7, 0), (2.8, 3.2, 2.5, 0), (4.0, 3.95, 3.1, 0.05), (5.6, 3.85, 3.1, 0.05), (7.2, 3.2, 2.7, 0), (8.6, 2.6, 2.3, 0)], 34, 4, 2.15)
    skin = tree(body)
    m.add(printed(body, oval(4.9, 4.7, 36, e=2.3), at(0, 5.0, 3.1), 0.09, 4), LIGHT2, "Stud")
    m.add(body, MOSS, "Stud")
    m.add(fur(skin, [((x, y, 9), (0, 0, -1)) for x, y in ((-2.0, 7.3), (-0.7, 7.5), (0.7, 7.5), (2.0, 7.3), (0, 7.0))], 1.4, 0.75, 0.05, 1.6), LIGHT2, "Stud")
    m.add(fur(skin, [((s * 9, y, z), (-s, 0, 0)) for s in (-1, 1) for y, z in ((3.6, 1.2), (3.9, -0.8), (5.0, 0.4))] + [((x, y, -9), (0, 0, 1)) for x, y in ((-2.2, 6.6), (0.1, 7.2), (2.3, 6.4), (-2.6, 3.6), (2.6, 3.7))]), DEEP, "Stud")
    # a round tail
    tail = m.limb("Tail", (0, 3.9, -3.0), "turn y 9 1.5")
    m.add(ball(0, 4.0, -3.9, 2.3, 2.2, 2.3, 20), LIGHT2, "Stud", limb=tail)
    T = BVHTree.FromPolygons([V(x, y, z) for x, y, z in ((-9, -9, -4.9), (9, -9, -4.9), (9, 18, -4.9), (-9, 18, -4.9))], [(0, 1, 2, 3)])
    m.add(tufts([((0.75 * cos(a) * r, 4.0 + 0.75 * sin(a) * r, -4.7 + 0.35 * r), (cos(a) * r, sin(a) * r, -0.7), (cos(a) * -0.3, sin(a) * -0.3, -1), 1.0, 0.55, 0.05) for a, r in [(2 * pi * i / 7, 1.0) for i in range(7)] + [(0.3, 0.05)]]), LIGHT2, "Stud", limb=tail)
    # arms: one waves, the tag hangs on the other one
    def arm(path, limb, hand):
        a = strip(path, [1.35, 1.4, 1.35, 1.2], [1.3, 1.35, 1.35, 1.2], n=18)
        end, d = Vector(path[-1]), (Vector(path[-1]) - Vector(path[-2])).normalized()
        u = d.cross(V(0, 0, 1)).normalized(); w = d.cross(u)
        m.add(a, MOSS, "Stud", limb=limb)
        m.add(tufts([(end - d * 0.35 + (u * cos(b) + w * sin(b)) * 1.0, d * 1.0 + (u * cos(b) + w * sin(b)) * 0.6, u * cos(b) + w * sin(b), 1.0, 0.55, 0.0) for b in [2 * pi * i / 9 for i in range(9)]]), DEEP, "Stud", limb=limb)
        parts = [pillow(0, 0.75, 0, 1.55, 1.7, 1.1, 2.3, n=18)] + [strip([(x, 1.1, 0), (x * 1.45, 1.75, 0.05), (x * 1.65, 2.2 - abs(x) * 0.25, 0.1)], [0.3, 0.33, 0.22], [0.3, 0.33, 0.22], n=10, soft=3) for x in (-0.5, 0, 0.5)] + [strip([(0.45, 0.55, 0.1), (1.0, 0.85, 0.25), (1.2, 1.25, 0.35)], [0.3, 0.3, 0.2], [0.3, 0.3, 0.2], n=10, soft=3)]
        m.add(move(join(parts), hand), SKIN, "Smooth", limb=limb)
    wave = m.limb("Hand", (3.0, 7.0, 0), "turn z 6 1.7")
    arm([(2.4, 7.0, 0.0), (4.0, 6.4, 0.7), (5.6, 6.6, 1.6), (6.8, 7.7, 2.1)], wave, at(7.0, 7.9, 2.15, rz=-32, ry=180))
    arm([(-2.4, 7.0, 0.0), (-3.9, 6.5, 0.5), (-5.0, 5.7, 1.2), (-5.6, 4.7, 1.8)], None, at(-5.65, 4.5, 1.9, rz=158, rx=0))
    tag = m.limb("Tag", (-6.3, 5.2, 2.6), "turn z 5 2.6")
    m.add(tube([(-5.4, 5.1, 3.05), (-6.2, 4.75, 3.3), (-6.7, 4.0, 3.35), (-6.75, 3.25, 3.35)], 0.09, 7, soft=4), LILAC, "Smooth")
    card = [(-2.2, -1.15), (2.2, -1.15), (2.2, 0.75), (1.75, 1.2), (-1.75, 1.2), (-2.2, 0.75)]
    m.add(move(plate(card, 0.24, r=0.05, holes=[circle(0.4, 14, 0, 0.88)]), at(-6.75, 2.35, 3.35)), (238, 230, 208), "Smooth", limb=tag)
    m.add(move(plate(rect(4.0, 0.16), 0.05), at(-6.75, 1.45, 3.49)), LILAC, "Flat", limb=tag)
    m.text(-6.75, 2.24, 3.53, 3.8, 1.0, "LALUBU", "LALUFU", color=PLUM, limb=tag)
    # the head: a hood of fur, the smooth face bulges out of it
    H = m.limb("Head", (0, 8.2, 0), "turn z 4 4.2")
    hood = pillow(0, 12.3, -0.4, 11.9, 9.7, 9.6, 2.5, 2.4, n=36)
    ht = tree(hood)
    m.add(hood, MOSS, "Stud", limb=H)
    face = ball(0, 11.9, 2.7, 9.3, 7.6, 6.2, 38)
    ft = tree(face)
    m.add(copy(face), SKIN, "Smooth", limb=H)
    # fur around the face, on the cheeks and on top
    rim = [(cos(a) * 4.75, 11.95 + sin(a) * 3.95, 3.35 - 0.35 * abs(cos(a)), a) for a in [2 * pi * i / 24 for i in range(24)]]
    m.add(move(tube([(x, y, z - 0.1) for x, y, z, a in rim], 0.62, 10, closed=True), at()), LIGHT2, "Stud", limb=H)
    m.add(tufts([((x + cos(a) * 0.3, y + sin(a) * 0.3, z - 0.1), (cos(a + q), sin(a + q), 0.12), (0, 0, 1), 1.35 + 0.35 * (i % 2), 0.78, 0.1) for i, (x, y, z, a) in enumerate(rim) for q in [R.uniform(-0.2, 0.2)]]), LIGHT2, "Stud", limb=H)
    m.add(tufts([((cos(a) * 5.35, 12.1 + sin(a) * 4.45, 2.2), (cos(a), sin(a), 0.05), (0, 0, 1), 1.5 + 0.4 * (i % 2), 0.85, 0.12) for i, a in enumerate([2 * pi * (i + 0.5) / 22 for i in range(22)])]), DEEP, "Stud", limb=H)
    m.add(fur(ht, [((s * 12, y, z), (-s, 0, 0)) for s in (-1, 1) for y, z in ((10.0, 0.2), (10.8, -2.0), (12.6, -0.6), (14.4, 0.6))], 1.6, 0.8), DEEP, "Stud", limb=H)
    m.add(tufts([((x, 16.7, z), (x * 0.35, 1, 0.45), (0, -0.4, 1), 1.5, 0.62, 0.0) for x, z in ((-1.5, 1.4), (-0.5, 1.8), (0.55, 1.8), (1.5, 1.4))]), LIGHT2, "Stud", limb=H)
    m.add(fur(ht, [((x, y, -12), (0, 0, 1)) for x, y in ((-2.8, 14.4), (0, 15.2), (2.8, 14.3), (-1.5, 12.2), (1.6, 11.9), (-3.4, 10.0), (0.1, 9.4), (3.3, 9.8))], 1.7, 0.85), DEEP, "Stud", limb=H)
    # the grin
    up, low = (lambda x: 10.25 + 0.95 * (x / 3.45) ** 2), (lambda x: 8.95 + 2.25 * (x / 3.45) ** 2)
    xs = [-3.45 + 6.9 * i / 18 for i in range(19)]
    front = at(0, 0, 5)
    m.add(printed(face, [(x, up(x)) for x in xs] + [(x, low(x)) for x in xs[::-1][1:-1]], front, 0.05, 9), PLUM, "Flat", limb=H)
    for when, n in ((m.real("count"), 9), (m.fake("count"), 8)):
        a, b = -2.95, 2.95
        zig = []
        for i in range(n):
            x0, x1 = lerp(a, b, i / n), lerp(a, b, (i + 1) / n); mid = (x0 + x1) / 2
            zig += [(x0 + 0.04, up(x0) - 0.04), (mid, up(mid) - (up(mid) - low(mid)) * 0.86), (x1 - 0.04, up(x1) - 0.04)]
        m.add(printed(face, [(x, up(x) + 0.1) for x in [lerp(a - 0.1, b + 0.1, k / 14) for k in range(15)]] + zig[::-1], front, 0.13, 9), (246, 244, 236), "Flat", limb=H, when=when)
    # eyes, nose, freckles, a leaf on the forehead
    def eye(s, y, when=None):
        e = on(ft, (s * 2.35, y, 12), lift=0.02) @ Matrix.Diagonal((1, 1.14, 1, 1))
        m.add(move(lens(1.45, 0.42, 1.45, 0.0), e), (24, 26, 26), "Glossy", limb=H, when=when)
        m.add(move(lens(1.45, 0.42, 1.2, 0.05), e), None, "Glossy", limb=H, when=when, paint=lambda p, n: mix((250, 200, 76), (206, 104, 20), round(max(0, min(1, (p.y - y + 1.1) / 2.3)) * 6) / 6))
        m.add(move(lens(1.45, 0.42, 0.72, 0.12), e), (18, 18, 22), "Glossy", limb=H, when=when)
        m.add(join(move(lens(1.45, 0.05, 0.3, 0.0, 16), e @ at(-0.42, 0.5, 0.49)), move(lens(1.45, 0.04, 0.15, 0.0, 12), e @ at(0.4, -0.35, 0.5))), (250, 250, 250), "Flat", limb=H, when=when)
    eye(1, 12.75)
    eye(-1, 12.75, m.real("seams")); eye(-1, 12.15, m.fake("seams"))
    heart = [(0, -0.62), (0.45, -0.18), (0.72, 0.2), (0.62, 0.52), (0.32, 0.6), (0, 0.36), (-0.32, 0.6), (-0.62, 0.52), (-0.72, 0.2), (-0.45, -0.18)]
    m.add(move(plate(curve(heart, 3, True), 0.5, r=0.16), on(ft, (0, 11.45, 12), lift=0.1)), PLUM, "Gloss", limb=H)
    for s in (-1, 1):
        m.add(join([move(lens(1, 0.06, 0.2, 0.0, 10), on(ft, (s * x, y, 12), lift=0.03)) for x, y in ((3.35, 11.35), (3.85, 11.7), (3.8, 11.1))]), DEEP, "Flat", limb=H)
        m.add(tube([on(ft, (s * 2.35 + x, 14.35 + y, 12), lift=0.03).translation for x, y in ((-0.6, 0.1 + s * 0.12), (0, 0.24), (0.6, 0.1 - s * 0.12))], [0.08, 0.13, 0.08], 7, soft=1), DEEP, "Smooth", limb=H)
    leaf = lambda l, w, n=9: [(w * sin(pi * (i / n) ** 0.8), l * i / n) for i in range(n + 1)] + [(-w * sin(pi * (i / n) ** 0.8), l * i / n) for i in range(n - 1, 0, -1)]
    m.add(printed(face, [(x, y + 13.55) for x, y in leaf(1.25, 0.36)], front, 0.06, 9), DEEP, "Flat", limb=H)
    # ears like leaves
    for s in (-1, 1):
        ear = m.limb("Ear " + ("left" if s < 0 else "right"), (s * 3.2, 16.0, -0.3), f"turn z {s * 5} 2.1", up=H)
        bend = lambda p: V(p.x, p.y, p.z - 0.035 * p.y * p.y + 0.12 * p.x * p.x)
        spot = at(s * 2.9, 15.6, -0.2, rz=-s * 26, ry=s * 10)
        def sheet(l, w, y0, z, t):
            q = [i / 11 for i in range(12)]
            wide = [max(0.03, w * sin(pi * k ** 0.8)) for k in q]
            return move(warp(strip([(0, y0 + l * k, z) for k in q], wide, [min(t / 2, 0.05 + x * 0.6) for x in wide], across=(1, 0, 0), n=14, soft=1, e=2.8), bend), spot)
        m.add(sheet(6.4, 2.05, 0, 0, 1.0), MOSS, "Stud", limb=ear)
        m.add(sheet(4.9, 1.45, 0.75, 0.42, 0.42), LIGHT2, "Stud", limb=ear)
        vein = lambda pts, r: move(tube([bend(V(x, y, 0.62)) for x, y in pts], r, 7), spot)
        m.add(join([vein([(0, 0.9), (0, 2.2), (0, 3.6), (0, 5.2)], [0.15, 0.13, 0.1, 0.05])] + [vein([(0, y), (q * k * 0.55, y + 0.42 * k), (q * k, y + 0.95 * k)], [0.09, 0.08, 0.04]) for q in (-1, 1) for y, k in ((1.45, 0.95), (2.5, 0.95), (3.5, 0.65))]), DEEP, "Smooth", limb=ear)
    # strap, ring and clip on top
    hang = m.limb("Ring", (0, 17.6, -0.6), "turn z 9 2.8", up=H)
    m.add(box(0, 16.4, -0.6, 1.15, 2.0, 0.34, r=0.08), LILAC, "Smooth", limb=H)
    m.add(cylX(0, 18.35, -0.6, 0.62, 1.3, 16, r=0.08), (172, 177, 185), "Chrome", limb=H)
    m.add(move(ring(2.7, 0.2, 30, 9), at(0, 19.55, -0.6, rx=90)), (172, 177, 185), "Chrome", limb=hang)


def alongz(rows, n=24, soft=4, e=2.3, levels=0):
    """a lying body: heads, jaws, feet. rows = (z, half width, half height, y of the middle, x of the middle) from the back to the front"""
    rows = [tuple(r) + (0,) * (5 - len(r)) for r in rows]
    L = [line_of([r[i] for r in rows], soft) for i in range(5)]
    def c(v): return math.copysign(abs(v) ** (2 / e), v)
    return loft([[(x + c(cos(2 * pi * j / n)) * max(a, 0.02), y + c(sin(2 * pi * j / n)) * max(b, 0.02), z) for j in range(n)] for z, a, b, y, x in zip(*L)])
def spike(p, d, l, w, t, across=(0, 0, 1), n=8, hook=0):
    """a horn, claw, tooth: thick at p, sharp in direction d. hook = how far the tip bends down"""
    p, d = Vector(p), Vector(d).normalized()
    return strip([p - d * 0.25 * l, p + d * 0.1 * l, p + d * 0.6 * l + V(0, -hook * 0.3, 0), p + d * l + V(0, -hook, 0)], [w, w, w * 0.55, 0.03], [t, t, t * 0.55, 0.03], across=across, n=n, soft=2)
def snail(turns=2.2, R=1.95, wire=0.92, out=1.7, n=14, steps=46, start=0, side=1):
    """a snail shell, seen from +z"""
    P, W = [], []
    for i in range(steps + 1):
        t = i / steps
        a = radians(start) + side * 2 * pi * turns * t
        r = R * (1 - t) ** 1.15 + 0.05
        P.append((cos(a) * r, sin(a) * r, out * t ** 0.9)); W.append(wire * (1 - t) ** 0.9 + 0.24)
    return tube(P, W, n)


# KAIJURO: a soft vinyl monster from Japan, with snail shells for horns and a drum for a belly
@item("kaijuro", "Kaijuro", "Figures", "Legendary", yaw=20)
def kaijuro(m):
    TEAL, NAVY, MINT, SILVER, RED, SKIN = (16, 100, 112), (14, 56, 88), (140, 206, 180), (172, 177, 185), (170, 26, 30), (238, 226, 196)
    GOLD = m.tone((222, 158, 52), (216, 142, 62))
    def spray(where, inner, outer, k=8, a=TEAL, b=MINT): # color b at the place, fades out to color a
        w = Vector(where)
        def paint(mid, n):
            t = 1 - max(0, min(1, ((mid - w).length - inner) / (outer - inner)))
            return mix(a, b, round(t * k) / k)
        return paint
    # legs and feet
    for s in (-1, 1):
        m.add(trunk([(0.9, 1.75, 1.7, 0.1, s * 2.75), (1.8, 1.8, 1.8, 0.0, s * 2.75), (3.2, 2.0, 2.05, -0.1, s * 2.75), (4.8, 2.35, 2.5, -0.1, s * 2.65), (6.4, 2.35, 2.6, -0.1, s * 2.4), (7.6, 1.6, 1.9, -0.1, s * 2.0)], 26, 3), None, "Paint", paint=spray((s * 2.75, 0.4, 0.5), 2.0, 6.6))
        foot = alongz([(-1.9, 1.0, 0.6, 0.85, s * 2.8), (-1.3, 1.6, 0.95, 0.96, s * 2.8), (0.5, 1.8, 1.15, 1.17, s * 2.85), (2.2, 2.0, 1.0, 1.02, s * 2.95), (3.4, 1.9, 0.72, 0.75, s * 3.0), (4.0, 1.2, 0.4, 0.55, s * 3.0)], 24, 3, 2.5)
        m.add(foot, None, "Paint", paint=spray((s * 2.75, 0.4, 0.5), 3.4, 6.6))
        m.add(join([ball(s * 3.0 + x, 0.66, z, 1.35, 1.25, 1.6, 14) for x, z in ((-1.2, 3.3), (0, 3.75), (1.2, 3.3))]), MINT, "Paint")
        m.add(join([spike((s * 3.0 + x, 0.62, z), (x * 0.12, -0.05, 1), 1.15, 0.42, 0.42, (1, 0, 0), hook=0.25) for x, z in ((-1.25, 3.95), (0, 4.4), (1.25, 3.95))]), SILVER, "Chrome")
    # the body
    body = trunk([(4.6, 2.2, 1.9, -0.1), (5.2, 3.3, 2.9, -0.05), (6.8, 4.2, 3.55, 0.1), (8.6, 4.45, 3.8, 0.2), (10.6, 4.0, 3.3, 0.05), (12.4, 3.35, 2.6, -0.1), (13.8, 2.6, 2.1, -0.15), (14.7, 2.2, 1.9, -0.15)], 36, 4, 2.2)
    skin = tree(body)
    m.add(body, None, "Paint", paint=lambda p, n: mix(TEAL, NAVY, round(max(0, min(1, (1.2 - p.z) / 3.6)) * 8) / 8))
    # the belly is a drum
    lay = at(0, 8.75, 3.45, rx=-5)
    m.add(move(lathe([(0, -1.6), (3.0, -1.6), (3.55, -0.6), (3.62, 0.2), (3.5, 0.62), (3.1, 0.78), (0, 0.78)], 44), lay @ rot(x=90)), RED, "Gloss")
    m.add(move(lathe([(0, 0.6), (3.05, 0.6), (3.05, 0.84), (2.6, 0.98), (1.4, 1.1), (0, 1.13)], 44), lay @ rot(x=90)), SKIN, "Smooth")
    for when, n in ((m.real("count"), 8), (m.fake("count"), 7)):
        m.add(join([move(dome(0.66, 0.26, 12), lay @ at(cos(radians(90 + 360 * i / n)) * 3.2, sin(radians(90 + 360 * i / n)) * 3.2, 0.72)) for i in range(n)]), INK, "Paint", when=when)
    word = lay @ at(0, -0.72, 1.19)
    m.text(*word.translation, 4.2, 1.15, "KAIJURO", "KAJIURO", color=(150, 20, 26), turn=rot(x=-5))
    swirl = [(cos(a) * r, sin(a) * r, 1.1) for a, r in [(radians(-60) + 2 * pi * 1.6 * t, 0.14 + 0.72 * t) for t in [i / 26 for i in range(27)]]]
    m.add(move(tube(swirl, [0.09 + 0.09 * i / 26 for i in range(27)], 7), lay @ at(0, 0.95, -0.02)), (150, 20, 26), "Flat")
    # warts like on the old ones
    spots = [((s * x, y, 9), (0, 0, -1), d) for s in (-1, 1) for x, y, d in ((2.5, 12.6, 0.6), (1.5, 13.2, 0.45), (3.3, 11.6, 0.45))] + [((s * 9, y, z), (-s, 0, 0), d) for s in (-1, 1) for y, z, d in ((9.6, -0.6, 0.7), (8.3, 0.6, 0.55), (7.4, -1.2, 0.6), (10.6, -1.5, 0.5))]
    m.add(join([move(ball(0, 0, 0, d, d, d * 0.6, 10), on(skin, p, q)) for p, q, d in spots]), MINT, "Paint")
    # spikes down the back, on their own ridge
    m.add(join([spike(on(skin, (0, y, -9), (0, 0, 1)).translation, (0, 0.55, -1), l, 1.05, 0.5, (0, 1, 0.55), 8) for y, l in ((13.4, 2.2), (11.7, 2.8), (9.9, 3.1), (8.0, 2.9), (6.2, 2.3))]), GOLD, "Gloss")
    m.add(join([spike(on(skin, (s * 1.7, y, -9), (0, 0, 1)).translation, (s * 0.35, 0.5, -1), 1.6, 0.7, 0.4, (0, 1, 0.5), 8) for s in (-1, 1) for y in (12.4, 10.6, 8.8, 7.0)]), GOLD, "Gloss")
    # the tail
    tail = m.limb("Tail", (0, 5.4, -2.4), "turn y 7 3.6")
    way = [(0, 5.9, -1.6), (0.2, 4.4, -4.2), (1.4, 2.6, -6.4), (4.0, 1.7, -7.0), (6.6, 1.9, -5.9), (8.1, 3.2, -4.5), (8.6, 4.6, -3.7)]
    m.add(strip(way, [2.1, 2.2, 1.85, 1.5, 1.1, 0.7, 0.12], [2.1, 2.1, 1.8, 1.45, 1.05, 0.7, 0.12], across=(0, 0, 1), n=20, soft=5), None, "Paint", limb=tail, paint=spray((8.6, 4.6, -3.7), 1.0, 7.5, a=NAVY))
    tw = curve(way, 5)
    m.add(join([spike(tw[i] + V(0, r * 0.8, 0) + b * r * 0.35, V(0, 1, 0) + b * 0.75, l, 0.6, 0.32, (tw[i + 1] - tw[i - 1]).normalized(), 8) for i, r, l, b in ((5, 2.0, 1.7, V(0, 0, -1)), (9, 1.8, 1.6, V(0, 0, -1)), (13, 1.6, 1.4, V(0, 0, -0.6)), (17, 1.35, 1.2, V(0.2, 0, -0.4)), (21, 1.0, 1.0, V(0.2, 0, -0.2)))]), GOLD, "Gloss", limb=tail)
    # arms: raised, ready to drum
    for s, t in ((-1, 2.4), (1, -2.4)):
        arm = m.limb("Arm " + ("left" if s < 0 else "right"), (s * 3.2, 12.4, 0), f"turn x 7 {t}")
        path = [(s * 2.7, 12.5, -0.1), (s * 4.3, 12.0, 0.1), (s * 5.5, 10.9, 1.3), (s * 5.9, 11.2, 3.0), (s * 5.7, 12.2, 4.2)]
        m.add(strip(path, [1.5, 1.6, 1.35, 1.15, 0.95], [1.5, 1.6, 1.4, 1.2, 1.0], n=20, soft=4), None, "Paint", limb=arm, paint=spray(path[-1], 0.8, 5.0))
        palm = V(s * 5.65, 12.75, 4.7)
        m.add(join([ball(*palm, 2.2, 2.3, 1.6, 18)] + [strip([palm + V(x * 0.7, 0.5, 0), palm + V(x * 1.12, 1.25, 0.22), palm + V(x * 1.22, 1.75, 0.5)], [0.56, 0.54, 0.42], [0.56, 0.54, 0.42], n=10, soft=3) for x in (-0.9, 0, 0.9)] + [strip([palm + V(-s * 0.7, -0.2, 0.2), palm + V(-s * 1.4, 0.1, 0.6), palm + V(-s * 1.7, 0.5, 1.0)], [0.48, 0.45, 0.35], [0.48, 0.45, 0.35], n=10, soft=3)]), MINT, "Paint", limb=arm)
        m.add(join([spike(palm + V(x * 1.24, 1.75, 0.52), (x * 0.1, 1, 0.55), 1.15, 0.38, 0.38, (1, 0, 0), hook=0.1) for x in (-0.9, 0, 0.9)] + [spike(palm + V(-s * 1.7, 0.5, 1.0), (-s * 0.5, 0.7, 0.7), 0.95, 0.3, 0.3, (1, 0, 0.2))]), SILVER, "Chrome", limb=arm)
        m.add(join([spike((s * 6.3, 10.6, 0.9), (s * 0.8, -0.5, -0.6), 1.5, 0.5, 0.36, (0, 0.6, -0.6), 8), spike((s * 4.4, 13.1, -0.2), (s * 0.45, 1, -0.2), 1.5, 0.6, 0.36, (1, -0.3, 0), 8)]), GOLD, "Gloss", limb=arm)
    # the neck joint and the head
    m.add(cyl(0, 14.3, -0.15, 4.0, 0.75, 28), INK, "Smooth")
    H = m.limb("Head", (0, 14.8, -0.15), "turn y 6 6.2")
    head = alongz([(-3.4, 0.9, 0.9, 17.1), (-3.0, 2.0, 1.9, 17.2), (-1.8, 2.85, 2.6, 17.35), (0.0, 3.05, 2.65, 17.4), (1.3, 2.85, 2.1, 17.4), (2.5, 2.4, 1.3, 16.95), (3.9, 2.25, 1.05, 16.8), (5.0, 1.95, 0.92, 16.74), (5.6, 1.2, 0.62, 16.72), (5.75, 0.3, 0.2, 16.72)], 30, 3, 2.35)
    face = tree(head)
    m.add(head, None, "Paint", limb=H, paint=spray((0, 16.6, 6.2), 1.2, 6.0))
    jaw = m.limb("Jaw", (0, 15.6, -0.6), "turn x 6 3.2 up", up=H)
    m.add(alongz([(-2.0, 1.4, 0.9, 15.5), (-1.0, 2.3, 1.25, 15.4), (0.8, 2.4, 1.15, 15.1), (2.6, 2.15, 0.8, 14.75), (4.0, 1.85, 0.6, 14.5), (4.9, 1.2, 0.45, 14.45), (5.1, 0.4, 0.25, 14.45)], 26, 3, 2.35), None, "Paint", limb=jaw, paint=spray((0, 14.5, 5.6), 0.8, 5.4))
    m.add(alongz([(0.2, 1.8, 0.5, 15.7), (2.0, 1.85, 0.5, 15.42), (3.6, 1.55, 0.4, 15.05), (4.4, 0.9, 0.3, 14.95)], 18, 2), (150, 26, 40), "Paint", limb=jaw)
    m.add(alongz([(-0.5, 1.9, 0.6, 16.2), (2.4, 1.95, 0.6, 16.05), (4.2, 1.7, 0.45, 15.95), (5.0, 1.1, 0.3, 15.98)], 18, 2), (110, 16, 28), "Smooth", limb=H)
    teeth = lambda dots, d, l, w: join([spike((x, y, z), (x * 0.06, d, 0.12), l, w, w, (1, 0, 0), 6) for x, y, z in dots])
    m.add(teeth([(-1.85, 16.05, 3.5), (-1.7, 15.98, 4.6), (-0.95, 15.95, 5.3), (0, 15.95, 5.5), (0.95, 15.95, 5.3), (1.7, 15.98, 4.6), (1.85, 16.05, 3.5)], -1, 0.85, 0.32), (244, 240, 226), "Gloss", limb=H)
    m.add(teeth([(-1.6, 15.05, 3.4), (-1.2, 14.9, 4.35), (-0.45, 14.85, 4.75), (0.45, 14.85, 4.75), (1.2, 14.9, 4.35), (1.6, 15.05, 3.4)], 1, 0.75, 0.29), (244, 240, 226), "Gloss", limb=jaw)
    for s in (-1, 1):
        e = on(face, (s * 1.85, 18.35, 9), (-s * 0.05, 0, -1), lift=-0.02) @ rot(y=s * 6, x=14)
        m.add(move(lens(1.22, 0.5, 1.22, 0.0, 26), e), INK, "Glossy", limb=H)
        m.add(move(lens(1.22, 0.5, 0.98, 0.05, 26), e), (246, 186, 30), "Glossy", limb=H)
        m.add(move(lens(1.22, 0.5, 0.72, 0.1, 16), e @ Matrix.Diagonal((0.42, 1.1, 1, 1))), INK, "Glossy", limb=H)
        m.add(move(plate(circle(0.34, 12), 0.08), e @ at(-0.38, 0.4, 0.52)), (250, 250, 250), "Flat", limb=H)
        m.add(strip([on(face, (s * x, y, 9), lift=0.12).translation for x, y in ((0.62, 18.75), (1.45, 19.2), (2.2, 19.0))] + [on(face, (s * 9, 18.9, 0.7), (-s, 0, 0), lift=0.05).translation], [0.32, 0.45, 0.42, 0.2], [0.35, 0.42, 0.38, 0.2], across=(0, 1, 0), n=12, soft=4), NAVY, "Paint", limb=H)
        m.add(move(ball(0, 0, 0, 0.55, 0.42, 0.25, 10), on(face, (s * 0.72, 17.2, 9))), (12, 34, 50), "Smooth", limb=H)
        shell = snail(start=200 if s > 0 else -20, side=-s)
        m.add(move(shell, at(s * 3.55, 18.7, -0.7, ry=s * 38, rx=-8)), GOLD, "Gloss", limb=H)
    # crest and nose horn
    m.add(join([spike((0, y, z), (0, 1, -0.25), l, 0.85, 0.4, (0, 0.2, 1), 8) for y, z, l in ((19.7, 0.4, 1.9), (19.8, -1.3, 2.3), (19.1, -2.9, 1.9))]), GOLD, "Gloss", limb=H)
    for when, lean in ((m.real("seams"), 0), (m.fake("seams"), 0.45)):
        m.add(spike((0, 17.5, 4.3), (lean, 1, 0.28), 2.3, 0.62, 0.62, (1, 0, 0), 14), SILVER, "Chrome", limb=H, when=when)
