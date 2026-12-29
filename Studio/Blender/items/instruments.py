"""Instruments. Photos: References/Item Photos/<Name>"""
from rof import *

STEEL, LIGHTSTEEL, DARKSTEEL, INK, WHITE = (142, 147, 156), (172, 177, 185), (104, 109, 120), (20, 21, 26), (236, 232, 224)
GOLD, DEEPGOLD, PEARL, WALNUT = (222, 158, 52), (196, 128, 24), (240, 234, 220), (84, 50, 34)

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
def streaks(o, xs, tones, slant=0.03, zs=(), side=None):
    """wood: streaks along y with the borders xs, every second one leans a little. zs = borders of the streaks on the sides. Gives back the mesh and its paint function"""
    pl = [(V(x, 0, 0), V(1, slant * (-1 if i % 2 else 1), 0).normalized()) for i, x in enumerate(xs)]
    pz = [(V(0, 0, z), V(0, 0, 1)) for z in zs]
    side = side or tones
    def paint(p, n):
        if abs(n.z) < 0.55 and zs: return side[sum(1 for q, w in pz if (p - q).dot(w) > 0) % len(side)]
        return tones[sum(1 for q, w in pl if (p - q).dot(w) > 0) % len(tones)]
    return slices(o, pl + pz), paint
def symmetric(half, n=6):
    """closed soft outline from the right half, from the bottom middle to the top middle"""
    pts = half + [(-x, y) for x, y in reversed(half) if x > 1e-6]
    return [(p.x, p.y) for p in curve([(x, y, 0) for x, y in pts], n, True)]
def grow(outline, d):
    """the outline moved outwards by d"""
    q = [Vector(p) for p in outline]
    if sum(a.x * b.y - b.x * a.y for a, b in zip(q, q[1:] + q[:1])) < 0: q.reverse()
    out, k = [], len(q)
    for i in range(k):
        t = (q[(i + 1) % k] - q[i - 1]).normalized()
        out.append((q[i].x + t.y * d, q[i].y - t.x * d))
    return out

# ------------------------------------------------------------------ KAMAKO: a Hawaiian ukulele of koa wood
@item("ukulele", "Kamako Ukulele", "Instruments", "Common", yaw=18, row=16)
def ukulele(m):
    KOA = [(168, 88, 34), (190, 108, 42), (132, 64, 28), (182, 98, 38), (200, 122, 52), (150, 74, 30), (192, 110, 44), (124, 60, 26), (178, 96, 36), (196, 116, 48), (158, 80, 32)]
    SIDE = [(146, 76, 32), (160, 86, 36), (134, 68, 28)]
    ROSE, ABALONE = (62, 38, 32), m.tone((56, 160, 142), (56, 150, 172))
    turnY = m.limb("Ukulele", (0, 1.0, 0), "turn y 9 7")
    hum = m.limb("Strings", (0, 9, 0), "slide x 0.05 3.5 shake", up=turnY)
    U = dict(limb=turnY)
    lay = at(0, 2.0, 0.2, rx=-4) # leans back a little on its stand
    # the body: the figure of eight, with the hole
    B0 = 0
    half = [(0, 0), (1.9, 0.1), (3.5, 0.85), (4.45, 2.2), (4.7, 3.7), (4.4, 5.2), (3.65, 6.5), (3.3, 7.5), (3.4, 8.5), (3.7, 9.5), (3.5, 10.6), (2.6, 11.55), (1.3, 11.95), (0, 12)]
    line = symmetric(half, 4)
    hy = 8.75
    body = plate(line, 3.1, r=0.18, seg=2)
    body = cut(body, cylZ(0, hy, 1.0, 3.3, 2.4, n=36))
    body, wood = streaks(body, [-3.7, -2.55, -2.15, -1.2, 0.0, 0.55, 1.7, 2.05, 2.9, 3.8], KOA, 0.03, (-0.75, 0.45), SIDE)
    m.add(move(body, lay), (178, 98, 38), "Gloss", paint=wood, **U)
    # inside the hole: dark, with the paper label of the maker
    m.add(move(cylZ(0, hy, -0.1, 3.26, 0.3, n=36), lay), (58, 34, 26), "Flat", **U)
    m.add(move(plate(rect(2.3, 1.5, 0.1), 0.1), lay @ at(0, hy - 0.15, 0.09)), PEARL, "Flat", **U)
    m.add(move(join(plate(rect(1.7, 0.14), 0.1), move(plate(rect(1.3, 0.14), 0.1), (0, -0.35, 0)), move(plate(circle(0.5, 14), 0.1), (0, 0.42, 0))), lay @ at(0, hy - 0.2, 0.13)), (186, 62, 40), "Flat", small=True, **U)
    # dark edge around the top and the back, the pearl ring around the hole
    for z in (1.5, -1.5): m.add(move(plate(grow(line, 0.06), 0.3, r=0.08, seg=1, holes=[grow(line, -0.17)]), lay @ at(0, 0, z)), (92, 52, 34), "Gloss", **U)
    m.add(move(plate(circle(4.6, 44), 0.24, r=0.05, holes=[circle(3.12, 36)]), lay @ at(0, hy, 1.53)), ABALONE, "Gloss", **U)
    m.add(move(plate(circle(4.9, 44), 0.2, holes=[circle(4.6, 44)]), lay @ at(0, hy, 1.53)), PEARL, "Gloss", **U)
    # neck: round behind, with a heel at the body
    top = 16.2 # the nut
    neck = [[(x * w, y, 1.45 - d * k) for x, k in ((-1, 0), (1, 0), (1, 0.45), (0.72, 0.85), (0.25, 1), (-0.25, 1), (-0.72, 0.85), (-1, 0.45))] for y, w, d in ((11.6, 1.32, 2.3), (12.1, 1.3, 2.1), (12.7, 1.26, 1.5), (13.6, 1.22, 1.2), (15.6, 1.12, 1.1), (16.9, 1.12, 1.1), (17.6, 1.5, 1.0))]
    m.add(move(loft(neck), lay), (160, 86, 36), "Gloss", crease=50, **U)
    # finger board with twelve frets and pearl dots
    y0 = hy + 1.72
    m.add(move(plate([(-1.4, y0), (1.4, y0), (1.18, top), (-1.18, top)], 0.42, r=0.06, seg=1), lay @ at(0, 0, 1.66)), ROSE, "Smooth", **U)
    L = top - 3.45
    fy = [top - L * (1 - 2 ** (-k / 12)) for k in range(0, 13)]
    m.add(move(join([box(0, y - 0.05, 1.89, 2 * lerp(1.4, 1.18, (y - y0) / (top - y0)) - 0.04, 0.1, 0.12) for y in fy[1:11]]), lay), LIGHTSTEEL, "Chrome", **U)
    dots = [cylZ(x, (fy[k - 1] + fy[k]) / 2, 1.88, 0.42, 0.1, n=14) for k, xs in ((3, (0,)), (5, (0,)), (7, (0,))) for x in xs]
    m.add(move(join(dots), lay), PEARL, "Glossy", **U)
    m.add(move(box(0, top - 0.02, 1.7, 2.45, 0.3, 0.75, r=0.06, seg=2), lay), PEARL, "Gloss", **U)
    # the head: a crown with three tips
    crown = [(-1.2, 0), (1.2, 0)] + curve([(1.35, 0.35), (1.85, 0.85), (2.2, 1.6)], 3) + [(2.5, 4.55)] + curve([(2.1, 4.45), (1.4, 4.6), (0.75, 5.05), (0, 5.55), (-0.75, 5.05), (-1.4, 4.6), (-2.1, 4.45)], 2) + [(-2.5, 4.55)] + curve([(-2.2, 1.6), (-1.85, 0.85), (-1.35, 0.35)], 3)
    head = lay @ at(0, top + 0.25, 1.18, rx=-7)
    h, wood = streaks(plate(crown, 0.8, r=0.08), [-1.5, -0.4, 0.7, 1.6], [KOA[0], KOA[2], KOA[3], KOA[0]], 0.03)
    m.add(move(h, head), KOA[0], "Gloss", paint=wood, **U)
    # own sign: a plumeria
    petal = [(p.x, p.y) for p in curve([(0, 0.1), (0.36, 0.36), (0.5, 0.85), (0.22, 1.2), (-0.16, 1.18), (-0.36, 0.8), (-0.24, 0.35)], 4, True)]
    fl = head @ at(0, 2.1, 0.45)
    for when, n in ((m.real("count"), 5), (m.fake("count"), 6)):
        k = 1 if n == 5 else 0.86
        ps = [move(plate([(x * k, y) for x, y in petal], 0.14, r=0.05, seg=1), rot(z=360 / n * i) @ rot(y=10)) for i in range(n)]
        m.add(move(join(ps), fl), (244, 236, 226), "Paint", when=when, **U)
    m.add(move(ball(0, 0, 0.1, 0.62, 0.62, 0.34, n=14), fl), (240, 178, 44), "Paint", **U)
    wd = head @ at(0, 3.85, 0.44)
    m.text(*wd.translation, 3.7, 0.95, "KAMAKO", "KAMOKA", color=(250, 226, 170), turn=wd.to_3x3().to_4x4(), limb=turnY)
    # four tuners: post in front, gear case behind, pearl knob at the side
    posts = [(-1.3, 1.05), (-1.75, 2.75), (1.75, 2.75), (1.3, 1.05)]
    metal, knobs = [], []
    for i, (x, y) in enumerate(posts):
        s = 1 if x > 0 else -1
        ex = 2.05 if y < 2 else 2.38
        metal += [cylZ(x, y, 0.45, 0.72, 0.2, n=16), cylZ(x, y, 0.72, 0.36, 0.6, n=12), box(x + s * 0.12, y - 0.42, -0.6, 0.85, 0.84, 0.5, r=0.12, seg=2), cylX(s * (ex + 0.1), y, -0.55, 0.3, 1.0, n=10)]
        k = move(pillow(0, 0, 0, 1.0, 1.25, 0.5, 3.4, n=16), at(s * (ex + 0.98), y, -0.55))
        if i == 2:
            peg = m.limb("Tuner", tuple(head @ V(ex, y, -0.55)), "turn x 70 7 hold", up=turnY, turn=head.to_3x3().to_4x4())
            m.add(move(k, head), PEARL, "Gloss", limb=peg)
        else: knobs.append(k)
    m.add(move(join(metal), head), LIGHTSTEEL, "Chrome", **U)
    m.add(move(join(knobs), head), PEARL, "Gloss", **U)
    # the bridge
    by = 3.1
    for when, a in ((m.real("seams"), 0), (m.fake("seams"), -5.5)):
        b = lay @ at(0, by, 0, rz=a)
        m.add(move(join(box(0, -0.6, 1.72, 4.3, 1.2, 0.5, r=0.12, seg=2), box(0, -0.52, 1.95, 2.7, 0.52, 0.5, r=0.08, seg=1)), b), ROSE, "Smooth", when=when, **U)
        m.add(move(box(0, 0.2, 1.98, 2.7, 0.2, 0.56, r=0.04, seg=1), b), PEARL, "Gloss", when=when, **U)
    # four strings
    S = []
    for i, (px, py) in enumerate(posts):
        k = (-0.81, -0.27, 0.27, 0.81)[i]
        kk = (-0.98, -0.33, 0.33, 0.98)[i]
        p = lay.inverted() @ head @ V(px + (0.2 if px < 0 else -0.2), py, 0.82)
        S.append(tube([(kk, by - 0.3, 2.18), (kk, by + 0.3, 2.3), (k, top + 0.12, 2.12), tuple(p)], 0.06, 6))
    m.add(move(join(S), lay), (246, 242, 230), "Smooth", limb=hum)
    # the stand: a walnut disc, two hooks in front and a post behind
    m.add(lathe([(0, 0), (4.7, 0), (4.9, 0.2), (4.9, 0.55), (4.6, 0.85), (0, 0.85)], 48), WALNUT, "Paint")
    m.add(lathe([(0, 0.8), (3.6, 0.8), (3.6, 1.0), (3.45, 1.15), (0, 1.15)], 40), (120, 74, 46), "Paint", limb=turnY)
    arm = [(0, 1.0, -1.4), (0, 1.35, 0.4), (0, 1.5, 1.7), (0, 2.1, 2.45), (0, 2.9, 2.5)]
    m.add([tube([(s * 1.9 + s * x, y, z) for x, y, z in arm], 0.3, 10, soft=4) for s in (-1, 1)], WALNUT, "Paint", **U)
    m.add(tube([(0, 1.0, -1.6), (0, 3, -2.2), (0, 6, -2.35), (0, 7.4, -2.25)], 0.36, 10, soft=4), WALNUT, "Paint", **U)
    m.add(box(0, 6.6, -2.2, 2.8, 1.2, 0.7, r=0.3), WALNUT, "Paint", **U)

# ------------------------------------------------------------------ THE BENT TRUMPET: the jazz trumpet of 1953 with the bell that points up
@item("benttrumpet", "The Bent Trumpet", "Instruments", "Rare", yaw=24, row=16)
def benttrumpet(m):
    def brass(p, n): return (238, 182, 78) if n.y > 0.45 else (184, 118, 30) if n.y < -0.45 else (222, 158, 52)
    VALVES, BLUE = m.tone((176, 181, 188), (198, 191, 164)), (28, 44, 108)
    T = at(-1.0, 9.35, 0.2) @ Matrix.Scale(0.92, 4)
    body = m.limb("Trumpet", (-1.0, 5.75, 0.2), "turn z 1.6 3.6")
    def add(o, color=(222, 158, 52), mat="Chrome", limb=body, **k): m.add(move(o, T), color, mat, limb=limb, **k)
    # the bell: a straight horn from the bend to the wide mouth, with a wall
    bend, dirn, z = V(2.2, 2.3, -0.75), V(1, 1, 0.05).normalized(), -0.75
    out = [(0.5, 0), (0.58, 2.2), (0.76, 5), (0.98, 7.6), (1.24, 9.6), (1.62, 11.2), (2.15, 12.35), (2.95, 13.05), (3.6, 13.35)]
    wall = [(p.x, p.y) for p in curve([(r, y, 0) for r, y in out], 3)]
    prof = wall + [(3.6, 13.55)] + [(max(r - 0.2, 0.05), y + (0.2 if y > 12 else 0.12)) for r, y in reversed(wall) if y > 6.5] + [(0, 6.4)]
    lie = Matrix.Translation(bend) @ V(0, 1, 0).rotation_difference(dirn).to_matrix().to_4x4()
    add(move(lathe([(0, 0)] + prof, 40), lie), paint=brass, crease=50)
    add(move(tube([V(cos(2 * pi * k / 40) * 3.62, 13.44, sin(2 * pi * k / 40) * 3.62) for k in range(40)], 0.2, 8, closed=True), lie), (238, 182, 78))
    # from the first valve back, up around the rear bow and forward to the bend
    ry, low = 2.05, -1.8
    bow = [(-6.6 - sin(a) * ry, low + ry - cos(a) * ry, lerp(-0.3, z, k / 10)) for k in range(11) for a in (pi * k / 10,)]
    add(tube([(-1.6, low, 0), (-3.5, low, -0.2)] + bow + [(-3, 2.3, z), (1.2, 2.3, z), (1.8, 2.36, z)] + [tuple(bend + V(0.1, 0.16, 0)), tuple(bend + dirn * 1.2)], 0.49, 12), paint=brass, crease=50)
    # the lead pipe in front, the wide front bow and back into the third valve
    ly, r, x1 = 1.5, 2.05, 6.6
    front = [(x1 + sin(pi * k / 10) * r, ly - r + cos(pi * k / 10) * r, lerp(1.05, 0.5, k / 10)) for k in range(11)]
    add(tube([(-8.4, ly, 1.05), (-3, ly, 1.05), (2, ly, 1.05)] + front + [(4, ly - 2 * r, 0.3), (1.8, ly - 2 * r, 0)], 0.49, 12), paint=brass, crease=50)
    rings = [cylX(x, y, q, 1.22, 0.45, n=16, r=0.08, seg=1) for x, y, q in ((5.4, ly, 1.05), (5.4, ly - 2 * r, 0.42), (-7.9, ly, 1.05), (-5.6, 2.3, z), (-5.6, low, -0.3))]
    add(join(rings), LIGHTSTEEL, "Chrome")
    # the mouthpiece: silver, a cup with a thin shank
    mp = lathe([(0, 0), (0.36, 0), (0.34, 1.0), (0.42, 1.5), (0.62, 1.75), (0.8, 2.05), (0.86, 2.55), (1.02, 2.62), (1.06, 2.85), (0.98, 3.02), (0.8, 3.02), (0.62, 2.8), (0.3, 2.4), (0, 2.3)], 24)
    add(move(mp, at(-8.2, ly, 1.05, rz=90)), LIGHTSTEEL, "Chrome", crease=50)
    # three valves with their caps
    xs = (-1.75, 0, 1.75)
    add(join([cyl(x, -3.1, 0, 1.62, 5.4, n=24) for x in xs]), VALVES, "Chrome")
    add(join([lathe_at for x in xs for lathe_at in (cyl(x, -3.7, 0, 1.76, 0.75, n=24, r=0.15, seg=2), cyl(x, -4.0, 0, 0.7, 0.4, n=14), cyl(x, 2.2, 0, 1.76, 0.7, n=24, r=0.15, seg=2), cyl(x, -0.6, 0, 1.7, 0.24, n=24))]), paint=brass)
    add(join([cylX(0, y, 0, 0.5, 2.4, n=10) for y in (1.2, -2.6)]), DEEPGOLD)
    for i, x in enumerate(xs):
        b = m.limb("Button%d" % (i + 1), tuple(T @ V(x, 3.4, 0)), "slide y -0.62 3.6 pulse %.2f" % (i * 0.27), up=body)
        add(join(cyl(x, 2.4, 0, 0.42, 1.6, n=12), cyl(x, 3.75, 0, 1.3, 0.34, n=22, r=0.1, seg=2)), (222, 158, 52), limb=b)
        add(cyl(x, 4.05, 0, 1.06, 0.16, n=22, r=0.07, seg=2), PEARL, "Gloss", limb=b)
    # the small slides
    def loop(x0, x1, ya, yb, q, r):
        s, h = (1 if x1 > x0 else -1), (ya - yb) / 2
        return tube([(x0, ya, q)] + [(x1 + s * sin(pi * k / 6) * h, (ya + yb) / 2 + cos(pi * k / 6) * h, q) for k in range(7)] + [(x0, yb, q)], r, 10)
    add(join(loop(1.7, 4.4, 0.35, -1.0, -0.1, 0.33), loop(-1.7, -4.0, 0.3, -0.95, 0.35, 0.33)), paint=brass, crease=50)
    add(move(loop(0, 1.0, 0.55, -0.55, 0, 0.36), at(0, 0.25, 0.5, ry=-90, rz=0)), paint=brass, crease=50)
    add(join(cylX(3.6, 0.35, -0.1, 0.86, 0.35, n=14), cylX(3.6, -1.0, -0.1, 0.86, 0.35, n=14), cylX(-3.2, 0.3, 0.35, 0.86, 0.35, n=14), cylX(-3.2, -0.95, 0.35, 0.86, 0.35, n=14)), LIGHTSTEEL)
    add(tube([(3.0 + cos(2 * pi * k / 18) * 0.62, -0.32 + 1.05 + 0.58 + sin(2 * pi * k / 18) * 0.62 - 0.35, -0.1) for k in range(18)], 0.13, 8, closed=True), DEEPGOLD)
    add(tube([(3.4, ly + 0.3, 1.05), (3.5, ly + 1.0, 1.05), (3.9, ly + 1.45, 1.05), (4.5, ly + 1.4, 1.05), (4.75, ly + 0.95, 1.05)], 0.15, 8, soft=4), DEEPGOLD) # hook for the little finger
    # the bar in the front bow, and one behind
    for when, d in ((m.real("seams"), 0), (m.fake("seams"), 0.8)):
        add(tube([(6.4 - d, ly, 0.9), (6.4 + d * 0.5, ly - 2 * r, 0.45)], 0.17, 8), DARKSTEEL, when=when)
    add(tube([(-6.6, 2.3, z), (-6.3, ly, 1.05)], 0.16, 8), DEEPGOLD)
    # the stand: a walnut box with velvet, a brass post with a cradle
    m.add(box(0, 0, 0, 14, 2.1, 8, r=0.3), WALNUT, "Paint")
    m.add(box(0, 2.0, 0, 11.4, 1.55, 5.6, r=0.35), BLUE, "Smooth")
    m.add(join(cyl(-1, 3.5, 0.2, 2.6, 0.35, n=28, r=0.12), cyl(-1, 3.6, 0.2, 0.95, 1.6, n=18)), paint=brass, color=GOLD, mat="Chrome")
    m.add(box(-1, 5.1, 0.2, 5.4, 0.85, 2.0, r=0.25), BLUE, "Smooth")
    note = [plate(oval(0.78, 0.58, 16), 0.2, r=0.04, seg=1), plate([(0.18, 0), (0.38, 0), (0.38, 0.86), (0.84, 0.44), (0.86, 0.7), (0.38, 1.2), (0.18, 1.2)], 0.17)]
    for when, n in ((m.real("count"), 5), (m.fake("count"), 4)):
        w = 8.4 / (n - 1)
        m.add(join([copy(q, (-4.4 + w * i, 2.28 + (0.1 if i % 2 else 0), 2.87)) for i in range(n) for q in note]), GOLD, "Chrome", when=when)
    m.add(move(plate(rect(6.4, 1.35, 0.2), 0.2, r=0.06, seg=1), (0, 1.05, 4.02)), DEEPGOLD, "Chrome")
    m.text(0, 1.05, 4.18, 5.4, 1.15, "BEBOP", "BEBOB", color=(44, 26, 18))
    m.add(move(plate(rect(4.4, 1.2, 0.2), 0.2, r=0.06, seg=1), (0, 1.05, -4.02)), DEEPGOLD, "Chrome")
    m.text(0, 1.05, -4.18, 3.4, 1.0, "1953", color=(44, 26, 18), turn=rot(y=180))

# ------------------------------------------------------------------ STRATOBLASTER '54: the electric guitar with the two horns
def inside(q, x, y):
    r = False
    for (ax, ay), (bx, by) in zip(q, q[1:] + q[:1]):
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax: r = not r
    return r
def nested(outline, loops, depth, r, seg=4, back=True):
    """like plate, but the flat faces have the closed lines loops cut into them, one inside the other: for a sunburst with paint ="""
    from mathutils.geometry import tessellate_polygon
    def ccw(q): return q if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1])) > 0 else q[::-1]
    outline, loops = ccw(outline), [ccw(q) for q in loops]
    rim = [(r * (1 - sin(pi / 2 * k / seg)), depth / 2 - r + r * cos(pi / 2 * k / seg)) for k in range(seg + 1)]
    rim = rim + [(d, -z) for d, z in reversed(rim)]
    n, pts, f = len(outline), [], []
    for d, z in rim: pts += [(x, y, z) for x, y in (grow(outline, -d) if d > 1e-6 else outline)]
    for a in range(len(rim) - 1): f += [(a * n + b, (a + 1) * n + b, (a + 1) * n + (b + 1) % n, a * n + (b + 1) % n) for b in range(n)]
    for z, first in ((depth / 2, 0), (-depth / 2, (len(rim) - 1) * n)):
        ids = [list(range(first, first + n))]
        for q in loops if back or first == 0 else []: ids.append(list(range(len(pts), len(pts) + len(q)))); pts += [(x, y, z) for x, y in q]
        for i, q in enumerate(ids):
            both_ = q + (ids[i + 1][::-1] if i + 1 < len(ids) else [])
            polys = [[Vector((pts[k][0], pts[k][1], 0)) for k in q]] + ([[Vector((pts[k][0], pts[k][1], 0)) for k in ids[i + 1][::-1]]] if i + 1 < len(ids) else [])
            f += [tuple(both_[k] for k in t) for t in tessellate_polygon(polys)]
    return clean(mesh(pts, f), 1e-5)

@item("stratoblaster", "Stratoblaster '54", "Instruments", "Epic", yaw=16, row=17)
def stratoblaster(m):
    K = 0.026 # the photo in pixels -> units
    def px(q, n=3, soft=True): q = [(x * K, y * K) for x, y in q]; return [(p.x, p.y) for p in curve([(x, y, 0) for x, y in q], n, True)] if soft else q
    DARK, BROWN, AMBER, YELLOW = (42, 25, 19), (120, 50, 20), (196, 100, 28), (234, 162, 56)
    MAPLE, MAPLED, GUARD = (226, 178, 108), (204, 152, 84), m.tone((238, 235, 228), (238, 228, 196))
    turn = m.limb("Guitar", (0, 1.2, 0), "turn y 9 7.5")
    G = dict(limb=turn)
    lay = at(0, 1.75, 0.3, rx=-4)
    def add(o, *a, **k): m.add(move(o, lay), *a, **{**G, **k})
    # the body with its sunburst
    line = px([(0, 0), (-77, 5), (-127, 25), (-163, 65), (-182, 125), (-178, 185), (-161, 240), (-142, 285), (-131, 332), (-133, 377), (-146, 418), (-157, 457), (-157, 492), (-143, 515), (-123, 519), (-108, 504), (-99, 474), (-81, 447), (-55, 436), (-20, 436), (12, 400), (36, 376), (57, 370), (79, 377), (97, 400), (107, 430), (121, 446), (140, 442), (152, 417), (149, 375), (134, 330), (127, 290), (135, 245), (155, 205), (171, 165), (179, 115), (172, 68), (147, 30), (102, 7)])
    l1 = px([(0, 24), (-72, 27), (-122, 46), (-151, 88), (-160, 135), (-153, 190), (-131, 245), (-112, 290), (-103, 340), (-106, 388), (-116, 430), (-121, 475), (-101, 445), (-78, 417), (-30, 407), (40, 348), (103, 345), (103, 290), (113, 235), (136, 190), (153, 140), (151, 86), (124, 46), (72, 27)])
    l2 = px([(0, 44), (-68, 47), (-112, 70), (-136, 120), (-130, 185), (-107, 243), (-90, 290), (-84, 345), (-80, 395), (-40, 385), (40, 325), (84, 290), (94, 240), (118, 180), (130, 125), (112, 70), (66, 47)])
    l3 = px([(0, 68), (-60, 71), (-96, 95), (-110, 135), (-104, 185), (-82, 240), (-66, 290), (-50, 330), (0, 320), (50, 280), (72, 240), (94, 185), (104, 130), (92, 92), (56, 71)])
    loops = [l1, l2, l3]
    def burst(p, n):
        if abs(n.z) < 0.9: return DARK
        k = sum(1 for q in loops if inside(q, p.x, p.y))
        return (DARK, BROWN, AMBER, YELLOW)[k]
    m.add(move(nested(line, loops, 1.75, 0.42), lay), YELLOW, "Gloss", limb=turn, crease=50, paint=lambda p, n, inv=lay.inverted(): burst(inv @ p, inv.to_3x3() @ n))
    F = 0.875 # front of the body
    # the white guard
    guard = px([(-64, 413), (-67, 385), (-66, 345), (-80, 270), (-91, 222), (-88, 190), (-68, 167), (-40, 163), (0, 168), (40, 162), (91, 137), (138, 111), (157, 109), (164, 124), (157, 168), (137, 220), (113, 278), (113, 322), (132, 368), (139, 416), (129, 433), (117, 431), (106, 404), (90, 376), (62, 356), (38, 362), (30, 385), (0, 405), (-35, 414)], 3)
    add(move(plate(guard, 0.22, r=0.05, seg=1), (0, 0, F + 0.05)), GUARD, "Gloss")
    screws = [(-60, 400), (-83, 225), (-76, 176), (150, 118), (150, 180), (108, 300), (131, 420), (56, 366)]
    add(join([cylZ(x * K, y * K, F + 0.18, 0.24, 0.1, n=8) for x, y in screws]), STEEL, "Chrome", small=True)
    # three pickups, the lowest one at a slant
    def pickup(y, a, when=None):
        q = at(0, y * K, F + 0.32, rz=a)
        add(move(plate(rect(2.75, 0.7, 0.35, 6), 0.46, r=0.1), q), (222, 204, 160), "Gloss", when=when)
        add(move(join([cylZ(-1.0 + 0.4 * i, 0, 0.22, 0.22, 0.12, n=8) for i in range(6)]), q), DARKSTEEL, "Chrome", when=when, small=True)
    pickup(342, 0); pickup(212, -12)
    pickup(277, 0, m.real("seams")); pickup(277, 8, m.fake("seams"))
    # three knobs and the switch
    for i, (x, y) in enumerate(((66, 205), (103, 178), (139, 150))):
        add(move(lathe([(0, 0), (0.47, 0), (0.49, 0.12), (0.34, 0.2), (0.31, 0.5), (0.24, 0.56), (0, 0.56)], 20), at(x * K, y * K, F + 0.13, rx=90)), (222, 204, 160), "Gloss")
    add(move(plate(rect(0.16, 1.2, 0.07), 0.1), at(107 * K, 236 * K, F + 0.16, rz=40)), INK, "Smooth")
    add(join(tube([(98 * K, 240 * K, F + 0.1), (94 * K, 243 * K, F + 0.75)], 0.09, 8), ball(94 * K, 243 * K, F + 0.8, 0.36, 0.36, 0.42, n=12)), (246, 240, 222), "Gloss")
    # the bridge: a steel plate, six saddles, the tremolo bar
    add(move(plate(rect(2.7, 1.15, 0.12), 0.3, r=0.06), (0, 140 * K, F + 0.12)), LIGHTSTEEL, "Chrome")
    add(box(0, 3.02, F + 0.3, 2.7, 0.24, 0.55, r=0.08, seg=2), STEEL, "Chrome")
    add(join([box(-1.05 + 0.42 * i, 3.38, F + 0.36, 0.33, 0.72, 0.34, r=0.06, seg=1) for i in range(6)]), DARKSTEEL, "Chrome")
    pivot = V(1.15, 132 * K, F + 0.3)
    bar = m.limb("Tremolo", tuple(lay @ pivot), "turn z 9 3.8", up=turn, turn=lay.to_3x3().to_4x4())
    arm = [pivot, pivot + V(0.05, 0.02, 0.55), pivot + V(0.5, -0.05, 0.85), pivot + V(1.9, -0.45, 0.95), pivot + V(3.4, -0.85, 1.0)]
    add(tube(arm, 0.16, 10, soft=5), LIGHTSTEEL, "Chrome", limb=bar)
    add(tube([pivot + V(3.2, -0.8, 1.0), pivot + V(4.4, -1.12, 1.04)], [0.24, 0.3], 12), (246, 240, 222), "Gloss", limb=bar)
    # the jack in its boat, strap buttons
    q = at(104 * K, 82 * K, F, rz=-40)
    add(move(plate(oval(2.3, 0.95, 28, e=2.3), 0.24, r=0.08, holes=[oval(1.3, 0.5, 20, cx=0.1)]), q @ at(z=0.05)), LIGHTSTEEL, "Chrome")
    add(move(plate(oval(1.4, 0.6, 20, cx=0.1), 0.1), q @ at(z=0.01)), DARKSTEEL, "Chrome")
    add(move(cylZ(0.15, 0, 0.1, 0.36, 0.14, n=12), q), INK, "Smooth")
    knob = lathe([(0, 0), (0.2, 0), (0.14, 0.18), (0.32, 0.32), (0.3, 0.42), (0, 0.42)], 14)
    add([move(copy(knob), at(-126 * K, 516 * K, 0, rz=25)), move(knob, at(0, -0.36, 0))], LIGHTSTEEL, "Chrome")
    # the neck: light maple, black dots
    top, y0, zf = 17.1, 9.55, F + 0.42
    neck = [[(x * w, y, zf - 0.08 - d * k) for x, k in ((-1, 0), (1, 0), (1, 0.4), (0.7, 0.85), (0.25, 1), (-0.25, 1), (-0.7, 0.85), (-1, 0.4))] for y, w, d in ((y0 + 0.06, 1.26, 0.7), (11.2, 1.23, 0.9), (12.0, 1.2, 1.15), (14.5, 1.12, 1.1), (16.6, 1.06, 1.05), (17.12, 1.06, 1.0))]
    add(loft(neck), MAPLED, "Gloss", crease=50)
    add(move(plate([(-1.32, y0), (1.32, y0), (1.1, top), (-1.1, top)], 0.32, r=0.07, seg=2), (0, 0, zf)), MAPLE, "Gloss")
    wide = lambda y: lerp(1.32, 1.1, (y - y0) / (top - y0))
    L = top - 4.2
    fy = [top - L * (1 - 2 ** (-k / 12)) for k in range(16)]
    add(join([box(0, y - 0.05, zf + 0.17, 2 * wide(y) - 0.05, 0.1, 0.1) for y in fy[1:]]), STEEL, "Chrome")
    add(join([cylZ(x, (fy[k - 1] + fy[k]) / 2, zf + 0.15, 0.4 if k < 13 else 0.3, 0.1, n=14) for k, xs in ((3, (0,)), (5, (0,)), (7, (0,)), (9, (0,)), (12, (-0.5, 0.5)), (15, (0,))) for x in xs]), INK, "Gloss")
    add(box(0, top - 0.02, zf + 0.02, 2.25, 0.22, 0.6, r=0.05, seg=1), (246, 240, 222), "Gloss")
    # the head: our own shape with two pointed waves
    hd = at(0, top + 0.15, zf - 0.3)
    shape = [(-1.08, 0), (1.05, 0)] + curve([(1.2, 0.3), (1.65, 0.62), (2.3, 0.8)], 3) + curve([(2.3, 1.3), (1.75, 1.8), (1.55, 2.4), (1.75, 3.0), (2.25, 3.4)], 4) + curve([(2.1, 3.9), (1.5, 4.35), (0.75, 4.6), (0.1, 5.1)], 4) + [(-1.55, 0.75)] + curve([(-1.4, 0.45), (-1.15, 0.2)], 2)
    add(move(plate(shape, 0.66, r=0.1), hd), MAPLE, "Gloss")
    wd = lay @ hd @ at(1.12, 2.55, 0.36, rz=74)
    m.text(*wd.translation, 3.3, 0.86, "BLASTER", "BLASTRE", color=(48, 28, 20), turn=wd.to_3x3().to_4x4(), limb=turn)
    # six tuners in one line on the left, and the strings to them
    a, b = V(-1.08, 0.85, 0), V(-0.1, 4.35, 0)
    ln = (b - a).normalized()
    hum = m.limb("Strings", (0, 9, 0), "slide x 0.045 3.8 shake", up=turn)
    for when, n in ((m.real("count"), 6), (m.fake("count"), 5)):
        posts = [a.lerp(b, i / (n - 1)) for i in range(n)]
        t = V(-ln.y, ln.x, 0)
        metal = [w for p in posts for w in (cylZ(p.x, p.y, 0.36, 0.5, 0.14, n=14), cylZ(p.x, p.y, 0.55, 0.26, 0.5, n=10), move(box(0, -0.24, -0.5, 0.52, 0.48, 0.34, r=0.07, seg=1), at(p.x, p.y, 0, rz=degrees(atan2(t.y, t.x)) - 180)), tube([p + V(0, 0, -0.45), p + t * 1.05 + V(0, 0, -0.45)], 0.11, 8), move(pillow(0, 0, 0, 0.62, 0.52, 0.3, 3, n=12), Matrix.Translation(p + t * 1.25 + V(0, 0, -0.45)) @ rot(z=degrees(atan2(t.y, t.x)))))]
        add(move(join(metal), hd), LIGHTSTEEL, "Chrome", when=when)
        S = []
        for i in range(6):
            x0, x1 = -1.05 + 0.42 * i, -0.8 + 0.32 * i
            p = hd @ (posts[min(i, n - 1)] + V(0.1, 0, 0.62))
            S.append(tube([(x0, 3.5, F + 0.52), (x0, 3.75, F + 0.6), (x1, top + 0.1, zf + 0.35), tuple(p)], 0.035 + 0.005 * (5 - i), 5))
        add(join(S), (206, 208, 212), "Chrome", limb=hum, when=when)
    # behind: the cover of the springs and the neck plate
    add(move(plate(rect(3.5, 5.0, 0.4), 0.2, r=0.06, seg=1), (0, 5.6, -F - 0.03)), GUARD, "Gloss")
    add(move(plate(rect(1.9, 2.4, 0.15), 0.24, r=0.06, seg=1), (0, 10.0, -F - 0.02)), LIGHTSTEEL, "Chrome")
    add(join([cylZ(x, 10 + y, -F - 0.16, 0.36, 0.14, n=10) for x in (-0.62, 0.62) for y in (-0.85, 0.85)]), DARKSTEEL, "Chrome")
    wd = lay @ at(0, 5.6, -F - 0.17, ry=180)
    m.text(*wd.translation, 2.6, 1.3, "1954", color=(48, 28, 20), turn=wd.to_3x3().to_4x4(), limb=turn)
    # the stand: black lacquer with a steel ring, two padded arms, a short post behind
    m.add(lathe([(0, 0), (4.9, 0), (5.1, 0.25), (5.1, 0.6), (4.8, 0.85), (0, 0.85)], 48), (34, 35, 42), "Gloss")
    m.add(lathe([(0, 0.8), (3.7, 0.8), (3.7, 1.02), (3.5, 1.15), (0, 1.15)], 40), STEEL, "Chrome", limb=turn)
    arm = [(0, 1.0, -0.9), (0, 1.2, 0.3), (0, 1.35, 1.2), (0, 1.9, 1.85), (0, 2.6, 1.9)]
    m.add([tube([(s * 1.9 + s * x, y, z) for x, y, z in arm], 0.32, 10, soft=4) for s in (-1, 1)], (34, 35, 42), "Smooth", **G)
    m.add(tube([(0, 1.1, -1.2), (0, 1.9, -1.75), (0, 3.6, -1.6)], 0.34, 10, soft=4), (34, 35, 42), "Gloss", **G)
    m.add(move(box(0, -0.45, 0, 2.6, 0.9, 0.6, r=0.25), at(0, 3.5, -1.32, rx=-4)), (34, 35, 42), "Smooth", **G)

# ------------------------------------------------------------------ STRADIVARIOUS 1716: the violin that was never played
import numpy as np
def field(outline, X, Y):
    """distance to the outline at the points X, Y (numpy arrays), positive inside"""
    q = np.array(outline, float); a, b = q, np.roll(q, -1, 0)
    d2, ins = np.full(X.shape, 1e9), np.zeros(X.shape, bool)
    for (ax, ay), (bx, by) in zip(a, b):
        ex, ey = bx - ax, by - ay
        t = np.clip(((X - ax) * ex + (Y - ay) * ey) / max(ex * ex + ey * ey, 1e-12), 0, 1)
        d2 = np.minimum(d2, (X - ax - t * ex) ** 2 + (Y - ay - t * ey) ** 2)
        if ay != by: ins ^= ((ay > Y) != (by > Y)) & (X < ex * (Y - ay) / (by - ay) + ax)
    return np.where(ins, 1, -1) * np.sqrt(d2)
def contour(outline, d, step=0.09, every=0.16):
    """the closed line that runs d inside of the outline, without crossing itself at corners"""
    q = np.array(outline); lo, hi = q.min(0) - 0.013, q.max(0) + step
    xs, ys = np.arange(lo[0], hi[0], step), np.arange(lo[1], hi[1], step)
    X, Y = np.meshgrid(xs, ys, indexing="ij"); F = field(outline, X, Y) - d
    link = {}
    def key(i, j, k): return (i, j, k) # k = 0 edge to the right, 1 edge upwards
    def point(e):
        i, j, k = e; i2, j2 = (i + 1, j) if k == 0 else (i, j + 1)
        t = F[i, j] / (F[i, j] - F[i2, j2]); return (X[i, j] + (X[i2, j2] - X[i, j]) * t, Y[i, j] + (Y[i2, j2] - Y[i, j]) * t)
    P = F > 0
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            c = (P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1])
            if all(c) or not any(c): continue
            e = [key(i, j, 0), key(i + 1, j, 1), key(i, j + 1, 0), key(i, j, 1)]
            hit = [e[k] for k in range(4) if c[k] != c[(k + 1) % 4]]
            if len(hit) == 4: hit = [hit[0], hit[1], hit[2], hit[3]] if c[1] else [hit[1], hit[2], hit[3], hit[0]]
            for a, b in zip(hit[::2], hit[1::2]): link.setdefault(a, []).append(b); link.setdefault(b, []).append(a)
    best = []
    while link:
        a = next(iter(link)); way, last = [a], None
        while True:
            n = [b for b in link[way[-1]] if b != last] or link[way[-1]]
            last = way[-1]
            if n[0] == a: break
            way.append(n[0])
        for w in way: link.pop(w, None)
        if len(way) > len(best): best = way
    pts = [point(e) for e in best]
    out = [pts[0]] # evenly spaced, corners stay
    for p in pts[1:]:
        if (p[0] - out[-1][0]) ** 2 + (p[1] - out[-1][1]) ** 2 >= every ** 2: out.append(p)
    if (out[0][0] - out[-1][0]) ** 2 + (out[0][1] - out[-1][1]) ** 2 < (every / 2) ** 2: out.pop()
    return out

@item("stradivarious", "Stradivarious 1716", "Instruments", "Mythic", yaw=16, row=18)
def stradivarious(m):
    EDGE, RED, MID, GOLDEN = (112, 36, 20), (150, 54, 24), (180, 74, 30), (200, 96, 38)
    BOX, BOXD, EBONY, BRIDGE = (214, 152, 72), (166, 104, 44), (27, 25, 30), (232, 200, 144)
    VELVET = m.tone((18, 78, 54), (18, 76, 76))
    turn = m.limb("Violin", (-1.55, 2.2, 0), "turn y 9 8")
    lay = at(-1.55, 2.62, -0.1, rx=-4)
    def add(o, *a, limb=turn, **k): m.add(move(o, lay), *a, limb=limb, **k)
    inv = lay.inverted(); iro = inv.to_3x3()
    # the outline: lower bow, corner, waist, corner, upper bow
    half = [(p.x, p.y) for part in ([(0, 0), (1.2, 0.08), (2.45, 0.55), (3.5, 1.45), (4.1, 2.5), (4.24, 3.3), (4.1, 4.1), (3.78, 4.72), (3.68, 5.0), (3.86, 5.3)],
        [(3.8, 5.56), (3.35, 5.6), (2.75, 5.92), (2.38, 6.45), (2.28, 7.05), (2.42, 7.65), (2.78, 8.1), (3.3, 8.3)],
        [(3.33, 8.54), (3.05, 8.86), (3.1, 9.35), (3.36, 9.95), (3.45, 10.6), (3.28, 11.4), (2.75, 12.08), (1.8, 12.58), (0.8, 12.78), (0, 12.8)]) for p in curve([(x, y, 0) for x, y in part], 3)]
    line = half + [(-x, y) for x, y in reversed(half) if x > 1e-6]
    def depth(x, y): return float(field(line, np.array([[x]]), np.array([[y]]))[0, 0])
    H = 0.62
    def arch(d): return H * (1 - math.exp(-max(0, d - 0.42) / 1.15))
    rings = [contour(line, d, every=e) for d, e in ((0.44, 0.26), (0.75, 0.32), (1.15, 0.4), (1.7, 0.45))]
    def shell(front): # a thin arched plate, in front z = 0.62 to 0.92
        o = nested(line, rings, 0.32, 0.12, seg=2, back=False)
        o = slices(o, [(V(x, 0, 0), V(1, 0, 0)) for x in (-2.0, 0, 2.0)] + [(V(0, y, 0), V(0, 1, 0)) for y in (2.2, 3.6, 5.2, 6.8, 8.4, 10.0, 11.0)], lambda p, n: n.z > 0.9)
        ps = np.array([v.co[:2] for v in o.data.vertices])
        D = field(line, ps[:, 0], ps[:, 1])
        for v, d in zip(o.data.vertices, D):
            if v.co.z > 0: v.co.z += arch(d)
        return move(o, at(0, 0, 0.76)) if front else move(o, at(0, 0, -0.76) @ Matrix.Diagonal((1, 1, -1, 1)))
    # the f-holes, cut into the top
    def fhole(s, dy=0):
        c = curve([(0.98, 7.42, 0), (1.12, 7.72, 0), (1.42, 7.66, 0), (1.5, 7.2, 0), (1.52, 6.5, 0), (1.62, 5.8, 0), (1.72, 5.35, 0), (2.05, 5.22, 0), (2.28, 5.5, 0)], 6)
        n = len(c); L, R = [], []
        for i, p in enumerate(c):
            t = (c[min(i + 1, n - 1)] - c[max(i - 1, 0)]).normalized(); u = i / (n - 1)
            w = 0.075 + 0.135 * sin(pi * u) ** 1.6
            L.append((s * (p.x - t.y * w), p.y + t.x * w + dy)); R.append((s * (p.x + t.y * w), p.y - t.x * w + dy))
        eyes = [(s * 1.02, 7.36 + dy, 0.2), (s * 2.22, 5.56 + dy, 0.27)]
        return L + R[::-1], eyes
    def top(dy):
        fs = [fhole(-1), fhole(1, dy)]
        o = shell(True)
        for q, eyes in fs:
            k = move(plate(q, 2.0), (0, 0, 1.9))
            for x, y, r in eyes: k = melt(k, cylZ(x, y, 1.9, 2 * r, 2.0, n=18))
            o = cut(o, k)
        def paint(p, n):
            p, n = inv @ p, iro @ n
            for q, eyes in fs:
                if (inside(q, p.x, p.y) or any((p.x - x) ** 2 + (p.y - y) ** 2 < (r * 1.02) ** 2 for x, y, r in eyes) or abs(n.z) < 0.5) and 4.4 < p.y < 8.2 and 0.7 < abs(p.x) < 2.6 and p.z > 0.8 and p.z < 1.6 and (n.z < 0.5 or p.z < 0.98): return (34, 18, 16)
            if n.z < 0.6: return EDGE
            return (EDGE, RED, MID, GOLDEN, GOLDEN)[sum(1 for q in rings if inside(q, p.x, p.y))]
        return o, paint
    for when, dy in ((m.real("seams"), 0), (m.fake("seams"), -0.45)):
        o, paint = top(dy)
        add(o, RED, "Gloss", paint=paint, when=when, crease=45)
    # the dark inside under the f-holes, the sides of flamed maple
    core = grow(line, -0.16)
    n = len(core); run = [0]
    for i in range(1, n): run.append(run[-1] + math.dist(core[i], core[i - 1]))
    def flames(p, nn):
        q = inv @ p
        if abs((iro @ nn).z) > 0.7: return (34, 18, 16)
        i = min(range(n), key=lambda k: (core[k][0] - q.x) ** 2 + (core[k][1] - q.y) ** 2)
        return (RED, MID, RED, (150, 56, 24))[int(run[i] / 0.75) % 4]
    add(plate(core, 1.26), RED, "Gloss", paint=flames)
    # the back: two halves of flamed maple, the flames run down from the middle
    back = shell(False)
    k = 0.42
    ys = [-1.6 + 0.62 * i for i in range(24)]
    for s in (1, -1): back = slices(back, [(V(0, y, 0), V(-s * k, 1, 0).normalized()) for y in ys], lambda p, n: n.z < -0.6 and p.x * s > 0)
    def flamed(p, nn):
        q, nn = inv @ p, iro @ nn
        i = sum(1 for r in rings if inside(r, q.x, q.y))
        if nn.z > -0.6 or i == 0: return EDGE
        v = (q.y - k * abs(q.x) + 1.6) / 0.62
        dark = int(math.floor(v)) % 2 == 0
        return ((150, 54, 24), (174, 70, 28), (196, 88, 34), (204, 96, 38), (204, 96, 38))[i] if dark else ((160, 60, 25), (192, 86, 32), (214, 108, 42), (222, 118, 48), (222, 118, 48))[i]
    add(back, MID, "Gloss", paint=flamed, crease=45)
    # the black line around the edge, in front and behind
    ln = plate(contour(line, 0.24, every=0.25), 0.08, holes=[contour(line, 0.36, every=0.25)])
    add([move(copy(ln), (0, 0, 0.93)), move(ln, (0, 0, -0.93))], EBONY, "Gloss")
    # neck and board
    nut, y0 = 16.3, 7.85
    zb = lambda y: lerp(2.3, 1.42, (y - y0) / (nut - y0)) # top of the board
    def board(y, w, up=0): return [(w * cos(pi * k / 8), y, zb(y) - 0.26 + up + 0.26 * sin(pi * k / 8)) for k in range(9)] + [(-w, y, zb(y) - 0.52), (w, y, zb(y) - 0.52)]
    add(loft([board(y0, 1.12), board(y0 + 0.12, 1.16), board(12, 0.97), board(nut, 0.76)]), EBONY, "Paint", crease=30)
    neck = [[(x * w, y, zz - d * kk) for x, kk in ((-1, 0), (1, 0), (1, 0.35), (0.75, 0.8), (0.3, 1), (-0.3, 1), (-0.75, 0.8), (-1, 0.35))] for y, w, d, zz in ((12.3, 0.95, 2.4, 1.6), (12.95, 0.92, 2.2, 1.6), (13.5, 0.86, 1.45, 1.55), (14.1, 0.8, 1.0, 1.45), (15.4, 0.76, 0.86, 1.3), (16.6, 0.76, 0.95, 1.1))]
    add(cage(neck, 1), MID, "Gloss", crease=50)
    add(box(0, nut - 0.04, 0.95, 1.5, 0.24, 0.58, r=0.06, seg=1), EBONY, "Gloss")
    # the peg box: a trough that leans back
    side = [(1.12, 16.35), (0.95, 17.4), (0.55, 18.6), (0.2, 19.35), (0.0, 19.9), (-0.75, 19.9), (-0.62, 19.2), (-0.3, 18.2), (0.05, 17.2), (0.25, 16.35)]
    trough = move(plate([(-z, y) for z, y in side], 1.56, r=0.1, seg=2), rot(y=90))
    trough = warp(trough, lambda p: V(p.x * lerp(1.0, 0.72, min(1, max(0, (p.y - 16.35) / 3.4))), p.y, p.z))
    hollow = move(plate([(-z, y) for z, y in ((1.7, 16.75), (1.7, 19.2), (0.35, 19.1), (0.1, 18.7), (0.5, 17.3), (0.62, 16.75))], 0.86), rot(y=90))
    trough = cut(trough, warp(hollow, lambda p: V(p.x * lerp(1.0, 0.72, min(1, max(0, (p.y - 16.35) / 3.4))), p.y, p.z)))
    add(trough, MID, "Gloss", crease=40, paint=lambda p, nn: (92, 34, 20) if abs((inv @ p).x) < 0.44 and (iro @ nn).z > -0.5 and 16.76 < (inv @ p).y < 19.19 and (inv @ p).z < 1.0 and abs((iro @ nn).x) < 0.95 else MID)
    # the scroll: a strip that rolls up, every turn wider than the one before
    cz, cy, secs, steps = 0.12, 20.35, [], 54
    for i in range(steps + 1):
        u = i / steps; a = radians(228 - 690 * u) # from behind below, up over the top to the viewer and in
        r = lerp(1.36, 0.42, u ** 0.85); w = lerp(0.62, 0.4, u); hw = lerp(0.52, 1.04, u ** 1.15)
        c, s = cos(a), sin(a)
        ring = []
        for rr, x in ((r - w, -hw), (r - 0.09, -hw), (r, -hw + 0.1), (r, hw - 0.1), (r - 0.09, hw), (r - w, hw)): ring.append((x, cy + s * rr, cz + c * rr))
        secs.append(ring)
    add(loft(secs), MID, "Gloss", crease=40, paint=lambda p, nn: GOLDEN if abs((iro @ nn).x) < 0.35 else MID if abs((iro @ nn).x) > 0.9 else (60, 24, 18))
    add(cylX(0, cy, cz, 0.56, 2.36, n=18, r=0.08), BOX, "Gloss")
    # four carved pegs of boxwood
    def peg(s, y, z):
        head = [cylX(s * 0.72, 0, 0, 0.34, 1.3, n=12), lathe([(0, 0), (0.3, 0), (0.36, 0.1), (0.3, 0.2), (0, 0.2)], 14)]
        o = join(head[0], move(head[1], at(s * 1.28, 0, 0, rz=-90 * s)), pillow(s * 1.92, 0, 0, 1.0, 0.98, 0.42, 2.4, n=18), ball(s * 2.46, 0, 0, 0.3, n=10))
        return move(o, (0, y, z))
    places = [(-1, 17.05, 0.72), (1, 17.55, 0.58), (-1, 18.2, 0.36), (1, 18.7, 0.18)]
    add(join([peg(*p) for p in places if p != places[2]]), BOX, "Gloss")
    add(peg(*places[2]), BOX, "Gloss", when=m.real("count"))
    add(join([cylZ(s * 1.92, y, z + 0.2, 0.42, 0.12, n=12) for s, y, z in (places[0], places[1], places[3])]), BOXD, "Gloss", small=True)
    add(cylZ(-1.92, places[2][1], places[2][2] + 0.2, 0.42, 0.12, n=12), BOXD, "Gloss", when=m.real("count"), small=True)
    # the bridge
    by = 5.5
    zt = 0.92 + arch(2.3) - 0.03
    br = [(-1.05, 0), (-0.5, 0), (-0.42, 0.22), (0.42, 0.22), (0.5, 0), (1.05, 0), (1.0, 0.2), (0.72, 0.42), (0.98, 0.72), (0.98, 1.02)] + [(0.95 * cos(pi * k / 8), 1.05 + 0.27 * sin(pi * k / 8)) for k in range(1, 8)] + [(-0.98, 1.02), (-0.98, 0.72), (-0.72, 0.42), (-1.0, 0.2)]
    heart = [(0, 0.45), (0.2, 0.66), (0.12, 0.82), (0, 0.76), (-0.12, 0.82), (-0.2, 0.66)]
    add(move(plate(br, 0.26, r=0.04, seg=1, holes=[heart, circle(0.24, 10, 0.55, 0.8), circle(0.24, 10, -0.55, 0.8)]), at(0, by, zt, rx=90)), BRIDGE, "Smooth")
    # the tailpiece: carved boxwood, a dark band on top, the golden knob below
    tz = lambda y: 0.92 + arch(max(0.3, min(y, 3.4))) + lerp(0.12, 0.42, y / 3.6)
    def tail(y, w): return [(w * cos(pi * k / 8), y, tz(y) + 0.3 * sin(pi * k / 8)) for k in range(9)] + [(-w, y, tz(y) - 0.12), (w, y, tz(y) - 0.12)]
    add(loft([tail(-0.12, 0.3), tail(0.05, 0.42), tail(0.7, 0.46), tail(1.6, 0.6), tail(2.6, 0.86), tail(3.3, 1.02)]), BOX, "Gloss", crease=35)
    add(loft([tail(3.24, 1.06), tail(3.62, 1.12), tail(3.68, 1.08)]), EBONY, "Gloss", crease=35)
    leaf = lambda a, d, k=1: move(plate([(p.x * k, p.y * k) for p in curve([(0, 0, 0), (0.17, 0.2, 0), (0.14, 0.42, 0), (0, 0.62, 0), (-0.14, 0.42, 0), (-0.17, 0.2, 0)], 2, True)], 0.12, r=0.03, seg=1), rot(z=a) @ at(0, d, 0))
    rose = join([leaf(72 * i, 0.08, 0.85) for i in range(5)] + [ball(0, 0, 0.05, 0.26, 0.26, 0.2, n=10)])
    tilt = degrees(atan2(tz(3) - tz(2), 1))
    add(move(rose, at(0, 2.55, tz(2.55) + 0.32, rx=tilt)), BOXD, "Gloss")
    add([move(leaf(a, 0.05, kk), at(0, y, tz(y) + 0.31, rx=tilt)) for y, a, kk in ((1.75, 0, 0.8), (1.6, 125, 0.7), (1.6, -125, 0.7), (0.85, 0, 0.7))], BOXD, "Gloss", small=True)
    add(move(lathe([(0, 0), (0.2, 0), (0.16, 0.2), (0.32, 0.36), (0.3, 0.5), (0, 0.54)], 14), at(0, 0.05, 0, rx=180)), BOX, "Gloss")
    # four strings: tailpiece, bridge, nut, pegs
    S = []
    for i in range(4):
        x1, x2, x3 = -0.66 + 0.44 * i, -0.78 + 0.52 * i, -0.45 + 0.3 * i
        lift = lambda x, h: h * sqrt(max(0, 1 - (x / 1.05) ** 2))
        s, py, pz = places[(0, 2, 3, 1)[i]]
        S.append(tube([(x1, 3.4, tz(3.4) + lift(x1, 0.3) + 0.03), (x2, by, zt + 1.05 + lift(x2, 0.27) + 0.03), (x3, nut + 0.05, 1.55 + 0.03 * (i in (1, 2))), (x3 * 0.5, py, pz + 0.2)], 0.045, 6))
    hum = m.limb("Strings", tuple(lay @ V(0, 9, 1.5)), "slide x 0.045 3.6 shake", up=turn)
    add(join(S), (238, 232, 214), "Chrome", limb=hum)
    # the bow: it stands beside the violin with the hair to the viewer
    bx = 5.15
    bow = m.limb("Bow", (bx, 1.7, 0.6), "turn y 24 8")
    put = at(bx, 1.75, 0.6, rx=0, ry=34)
    def addb(o, *a, **k): m.add(move(o, put), *a, limb=bow, **k)
    way = [(0.42, 1.0, 0), (0.4, 4.0, 0), (0.16, 8.5, 0), (0.02, 12.0, 0), (0.12, 16.0, 0), (0.36, 19.2, 0), (0.4, 19.9, 0)]
    addb(tube(way, [0.23, 0.22, 0.2, 0.18, 0.17, 0.16, 0.16], 12, soft=5), (112, 40, 24), "Gloss")
    addb(plate(curve([(0.56, 19.5), (0.42, 20.3), (0.0, 20.75), (-0.5, 20.85), (-0.52, 20.2), (-0.1, 20.0), (0.2, 19.5)], 3, True), 0.44, r=0.08), (112, 40, 24), "Gloss")
    addb(box(-0.56, 20.05, 0, 0.14, 0.84, 0.5, r=0.04, seg=1), (240, 234, 220), "Gloss")
    addb(box(-0.45, 1.95, 0, 0.1, 18.3, 0.46, r=0.03, seg=1), (228, 216, 186), "Smooth")
    addb(move(plate([(0.24, 0.55), (0.24, 2.55), (-0.1, 2.5), (-0.52, 2.2), (-0.52, 0.55)], 0.62, r=0.1), (0, 0, 0)), EBONY, "Gloss")
    addb(join(cylZ(-0.14, 1.35, 0, 0.56, 0.7, n=18)), (240, 234, 220), "Glossy")
    addb(join(box(-0.32, 2.12, 0, 0.5, 0.42, 0.72, r=0.05, seg=1), box(-0.14, 0.5, 0, 0.84, 0.24, 0.7, r=0.05, seg=1), cyl(0.42, 0.42, 0, 0.5, 0.7, n=12)), GOLD, "Chrome")
    addb(coil((0.415, 2.9, 0), (0.405, 4.3, 0), 0.23, 0.07, 9, n=5, per=10), GOLD, "Chrome", small=True)
    # the stand: walnut, green velvet, gold
    m.add(box(0, 0, 0, 14.6, 1.25, 8.2, r=0.28), WALNUT, "Gloss")
    m.add(box(0, 1.1, 0, 14.0, 0.3, 7.6, r=0.1, seg=2), GOLD, "Chrome")
    m.add(box(0, 1.3, 0, 13.4, 0.72, 7.0, r=0.32), VELVET, "Smooth")
    m.add(cyl(-1.55, 1.95, 0, 6.4, 0.3, n=44, r=0.12), GOLD, "Chrome", limb=turn)
    m.add(move(lathe([(0, 0), (1.0, 0), (1.0, 0.16), (0.76, 0.3), (0.74, 0.72), (0.84, 0.84), (0, 0.84)], 28), (bx, 1.95, 0.6)), GOLD, "Chrome")
    arm = [(0, 2.15, -0.8), (0, 2.25, 0.5), (0, 2.35, 1.3), (0, 2.9, 1.75), (0, 3.6, 1.7)]
    m.add([tube([(-1.55 + s * 1.7 + s * x, y, z) for x, y, z in arm], 0.26, 10, soft=4) for s in (-1, 1)], GOLD, "Chrome", limb=turn)
    m.add([ball(-1.55 + s * 1.7, 3.6, 1.7, 0.72, 0.85, 0.72, n=14) for s in (-1, 1)], VELVET, "Smooth", limb=turn)
    m.add(tube([(-1.55, 2.15, -1.3), (-1.55, 3.0, -2.0), (-1.55, 5.4, -2.05)], 0.28, 10, soft=4), GOLD, "Chrome", limb=turn)
    m.add(move(box(0, -0.5, 0, 2.6, 1.0, 0.6, r=0.25), at(-1.55, 5.3, -1.9, rx=-4)), VELVET, "Smooth", limb=turn)
    m.add(move(plate(rect(9.0, 1.0, 0.18), 0.2, r=0.06, seg=1), (0, 0.62, 4.12)), GOLD, "Chrome")
    m.text(0, 0.62, 4.28, 8.2, 0.86, "CREMONA 1716", "CREMOMA 1716", color=(44, 26, 18))
    m.add(move(plate(rect(9.0, 1.0, 0.18), 0.2, r=0.06, seg=1), (0, 0.62, -4.12)), GOLD, "Chrome")
    m.text(0, 0.62, -4.28, 7.6, 0.8, "NEVER PLAYED", color=(44, 26, 18), turn=rot(y=180))
