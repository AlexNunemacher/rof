# REAL OR FAKE - the scenes of the thumbnails. Read by thumbs.py, which has all the shapes, people and things. Every scene: camera, light, set, hero, people

def daylight(power=0.85, key=3.4):
    sky((52, 146, 246), (164, 218, 255), power); sun((0.55, 0.75, -0.95), key, (255, 244, 226), 2.5); sun((-0.8, 0.5, -0.5), 0.5, (200, 224, 255), 20)
def inside(power=1.0, key=3.2):
    sky((150, 200, 246), (255, 246, 232), power); sun((0.5, 0.8, -0.95), key, (255, 240, 216), 4)
def rubber_duck(at, k=1.0, wrong=True):
    """the Ruba Duck of the game: one of its eyes sits lower on the fake"""
    y, o = mat((255, 206, 28), 0.35, studs=0.55, coat=0.5), mat((250, 120, 24), 0.35, studs=0.55, coat=0.5); M = at @ S(k)
    ball(1, M @ T(0, 0.55, 1.25) @ Matrix.Diagonal((1.75, 2.25, 1.35, 1)), y, 5); ball(1, M @ T(0, 2.45, 1.95) @ R(-35, 0, 0) @ Matrix.Diagonal((0.7, 0.95, 0.42, 1)), y, 4)
    for s in (-1, 1): ball(1, M @ T(s * 1.55, 0.75, 1.5) @ R(-14, s * -12, 0) @ Matrix.Diagonal((0.42, 1.15, 0.72, 1)), y, 4)
    ball(1.28, M @ T(0, -0.7, 3.1), y, 5)
    ball(1, M @ T(0, -2.0, 2.92) @ R(8, 0, 0) @ Matrix.Diagonal((0.86, 0.78, 0.2, 1)), o, 4); ball(1, M @ T(0, -1.9, 2.66) @ R(-10, 0, 0) @ Matrix.Diagonal((0.66, 0.62, 0.17, 1)), o, 4)
    white, black, shine = mat((252, 252, 255), 0.2, coat=0.6, name="eye"), mat(INK, 0.15, coat=0.8, name="ink"), mat((255, 255, 255), 0.2, glow=1, name="glint")
    H = Vector((0, -0.7, 3.1))
    for s in (-1, 1):
        low = wrong and s > 0; r = 0.5 if low else 0.42
        d = Vector((s * (0.6 if low else 0.44), -0.92, 0.02 if low else 0.58)).normalized(); z = d; x = Vector((0, 0, 1)).cross(z).normalized(); u = z.cross(x)
        B = Matrix((x, u, z)).transposed().to_4x4(); B.translation = H + d * 1.24; E = M @ B
        ball(1, E @ Matrix.Diagonal((r, r * 1.12, 0.17, 1)), white, 4)
        px, pz = (0.13, -0.17) if low else (-s * 0.06, 0.0)
        ball(1, E @ T(px, pz, 0.1) @ Matrix.Diagonal((r * 0.5, r * 0.54, 0.13, 1)), black, 4); ball(0.07, E @ T(px - 0.08, pz + 0.12, 0.22), shine, 3)


BROW = (70, 40, 22)
PRINT = lambda: os.path.join(WORK, "print_solid.png")
WOODEN = lambda: mat((214, 142, 76), 0.5, studs=0.7, coat=0.2)
def scared(look, k=1.0): return lambda H, w: (eyes(H, w, 0.5, 1.3, 0.36, 0.4, look=look, pupil=0.36, rim=0.05), brows(H, w, 0.48, 1.8, 0.26, (-20, -20), (0, 0), 0.11, (110, 60, 20)), mouth("shock", H, w, 0.34, 1.75 * k))
def happy(look, k=1.0, brow=(90, 50, 20)): return lambda H, w: (eyes(H, w, 0.5, 1.3, 0.36, 0.4, look=look, pupil=0.66, rim=0.05), brows(H, w, 0.5, 1.83, 0.28, (-10, -10), (0, 0), 0.1, brow), mouth("laugh", H, w, 0.52, 1.35 * k))
# the faces of the bacon
def cheer(look=(0, 0), k=1.0): return lambda H, w: (eyes(H, w, 0.23, 0.68, 0.15, 0.21, look=look, pupil=0.72), brows(H, w, 0.24, 1.0, 0.15, (-12, -12), (0.02, 0.02), 0.07, BROW), mouth("laugh", H, w, 0.38, 1.0 * k))
def wild(look=(0, 0), k=1.0): return lambda H, w: (eyes(H, w, 0.23, 0.66, 0.15, 0.2, look=look, pupil=0.7), brows(H, w, 0.24, 0.93, 0.17, (22, 22), (0, 0), 0.085, BROW), mouth("grin", H, w, 0.35, 1.15 * k))
def shocked(look=(0, 0), k=1.0): return lambda H, w: (eyes(H, w, 0.24, 0.7, 0.18, 0.25, look=look, pupil=0.4), brows(H, w, 0.24, 1.06, 0.15, (-20, -20), (0, 0), 0.07, BROW), mouth("shock", H, w, 0.28, 1.05 * k))
def sly(look=(0.5, 0)): return lambda H, w: (eyes(H, w, 0.23, 0.66, 0.15, 0.2, look=look, lid=(0.3, 0.12), pupil=0.7), brows(H, w, 0.24, 0.95, 0.16, (16, -10), (-0.08, 0.03), 0.08, BROW), mouth("smirk", H, w, 0.32, 1.15))
def sweat(points):
    w = mat((120, 206, 255), 0.1, coat=1, glow=0.2, name="sweat")
    for x, y, z, k, a in points: ball(1, T(x, y, z) @ R(0, a, 0) @ Matrix.Diagonal((k, k, k * 1.45, 1)), w, 3); lathe([(k * 0.8, 0), (k * 0.45, k * 1.1), (0, k * 2.1)], T(x, y, z) @ R(0, a, 0) @ T(0, 0, k * 0.62), w, 24)
def burst(at, n, r, color, glow=0.8, wide=0.5):
    """wide rays behind a hero, as on a sale poster"""
    m = mat(color, 0.9, glow=glow, name="burst")
    for i in range(n):
        a, h = 2 * pi * (i + 0.25) / n, pi / n * wide; decal([(0, 0), (r * cos(a - h), r * sin(a - h)), (r * cos(a + h), r * sin(a + h))], at, m)

def silver(objs, color=(214, 220, 230)):
    """the steel of an item as bright as on a photo. Between dark things it mirrors only the dark"""
    for m in {s.material for q in objs for s in q.material_slots if s.material.name.startswith("Chrome")}:
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Metallic"].default_value, b.inputs["Roughness"].default_value = 0.15, 0.3
        for n in m.node_tree.nodes:
            if n.type == "MIX": next(s for s in n.inputs if s.type == "RGBA" and not s.links).default_value = rgb(color)

@scene
def stamp_first(o):
    """STAMP: through your own eyes. Magnifying glass left, stamp right, and in front of you the dream car for $12,000"""
    F = 62; cam = camera((0.0, -9.4, 7.0), (0.0, 0, 5.15), F, (0, 0.4, 5), 0.9)
    daylight(); lamp((5, -5, 10), (0, 0, 5), 700, 4, (255, 236, 200)); lawn((92, 214, 62)); cloud(T(22, 70, 22), 3.0, 2)
    for x, y, a in ((-13.5, 12, 0), (13.5, 14, 0)): box(9, 9, 26, T(x, y, 13), mat((206, 104, 40), 0.55, studs=1.6), 0.1)
    stall(T(4.6, 34, 0), (236, 62, 54)); stall(T(-5.2, 36, 0), (40, 150, 220))
    box(6.4, 4.6, 2.3, T(0, 0.9, 1.15), WOODEN(), 0.14); box(6.9, 5.1, 0.5, T(0, 0.9, 2.45), mat((250, 196, 50), 0.4, studs=0.7, coat=0.3), 0.12)
    halo(T(0, 5, 5.4), 5.0, (255, 236, 140), 1.3)
    P = T(float(o.get("x", 0)), float(o.get("y", 1.2)), float(o.get("z", 3.8))) @ R(float(o.get("tip", 12)), 0, 0); plate = mat((104, 58, 214), 0.4, studs=0.6, coat=0.3) # the car stands on a tilted plate, so one sees all of it
    lathe([(0, -0.4), (2.7, -0.4), (2.77, -0.33), (2.77, -0.07), (2.7, 0), (0, 0)], P, plate, 72); lathe([(0, 2.6), (1.5, 2.6), (1.5, 3.2), (0, 3.2)], T(P.translation.x, P.translation.y, 0), mat(GOLD, 0.3, studs=0.5, metal=0.4), 48)
    lamp((-3.5, -5, 8.5), (-0.6, 0.6, 4.2), 420, 3, (255, 250, 240))
    with hero():
        objs, size = item(o.get("item", "Bugnotti Charon"), P @ R(0, 0, float(o.get("turn", 52))), long=float(o.get("long", 5.4)))
        silver(objs)
    with hero(2):
        M, face = held((2.45, -2.4, 4.35), (0.42, 0.66, 0.62), -8); k = 0.8
        g = stamp(M, 2.7, 1.5, k).translation; sticker(face @ T(0, -0.02, 0), PRINT(), 2.7 * k, 2.7 * k * 0.4267, glow=0.35)
        hand([(7.6, -5.2, 1.6), (6.2, -3.4, 3.2), g + Vector((1.25, -0.5, -0.45)), g + Vector((-0.35, 0.2, 0.05))], 0.98, part=0.74)
        G = T(-2.75, -2.2, 5.15) @ R(6, 0, 0) @ S(0.72); h = glass(G, 1.32, 1.7, -122).translation
        lathe([(0, -0.03), (1.26, -0.03), (1.26, 0.03), (0, 0.03)], G @ R(90, 0, 0), mat((196, 236, 255), 0.08, clear=0.62, coat=1, name="pane"), 48).name = "pane"
        decal(band([(-0.84, 0.14), (-0.6, 0.6), (-0.14, 0.86)], 0.17), G @ T(0, -0.08, 0), mat((255, 255, 255), 0.4, glow=1.2, name="shine"))
        hand([(-6.6, -5.4, 0.6), (-5.6, -4.0, 1.7), h + Vector((-0.8, -0.4, -0.45)), h + Vector((0.12, 0.05, 0.05))], 0.86, part=0.72)
    return {"exposure": 0.1}

@scene
def giant(o):
    """RICH: a tiny bacon carries a giant skull, and everybody wants it"""
    F = 56; cam = camera((0, -15.5, 3.4), (0, 0, 4.25), F, (2.6, -0.5, 5), 1.6)
    sky((58, 16, 150), (226, 110, 255), 0.45); sun((0.55, 0.75, -0.9), 3.2, (255, 244, 222), 3); lamp((-3, -10, 8), (3, 0, 5.5), 1500, 4, (255, 246, 226)); lamp((9, 5, 9), (3, 0, 5), 900, 4, (120, 200, 255))
    lawn((170, 84, 236), studs=1.2)
    halo(T(71, 340, 89), 166, (255, 200, 255), 1.5)
    s = random.Random(3); star = mat((255, 255, 255), 0.4, glow=4, name="star")
    for i in range(46): ball(s.uniform(0.05, 0.16), T(s.uniform(-24, 24), 30, s.uniform(6, 24)), star, 2)
    k = 0.6; B = T(3.3, -0.6, 0) @ S(k)
    with hero():
        bacon(B, hands=((-1.55, -0.15, 6.35), (1.55, -0.15, 6.35)), hints=((-1, 0, 0), (1, 0, 0)), feet=((-0.75, -0.1, 0), (0.75, 0.1, 0)), reach=(2.9, 2.9), head=(4, 0, 0), big=1.42, face=cheer())
        objs, size = item("Stanley Rex", T(3.3, -0.5, 6.4 * k) @ R(0, -3, -20), high=4.55)
        for q in objs: q.hide_render = q.type == "FONT" # no name on the plate, only the price counts (the owner, 2026-12-31)
    with hero(2): animal("cat", T(-5.6, 0.2, 0) @ S(0.7), hands=((-1.7, -0.5, 5.6), (1.7, -0.5, 5.8)), hints=((-1, 0, 0), (1, 0, 0)), turn=22, lean=6, head=(-4, 0, 8), face=happy((0.6, 0.5)), shirt=(236, 62, 54))
    with hero(3): animal("dog", T(-2.0, 0.8, 0) @ S(0.7), hands=((-1.7, -0.5, 5.8), (1.7, -0.5, 5.6)), hints=((-1, 0, 0), (1, 0, 0)), turn=18, lean=6, head=(-4, 0, 6), face=happy((0.7, 0.5), brow=(90, 60, 40)), shirt=(48, 176, 110))
    return {"exposure": 0.05}

@scene
def split(o):
    """REAL OR FAKE: twice the same thing, one is worth a fortune"""
    F = 50; cam = camera((0, -14, 4.7), (0, 0, 4.55), F, (0, -1, 4.6), 1.6)
    sky((120, 200, 255), (255, 255, 255), 0.8); sun((0.4, 0.8, -0.9), 3.0, (255, 246, 230), 3); lamp((-6, -8, 8), (-3.5, 0, 5), 700, 4, (230, 255, 220)); lamp((6, -8, 8), (3.5, 0, 5), 700, 4, (255, 226, 214))
    for sx, floor, wall, ray in ((-1, (74, 206, 70), (30, 176, 66), (120, 246, 110)), (1, (226, 60, 56), (190, 16, 40), (255, 96, 84))):
        box(30, 60, 1, T(sx * 15, 10, -0.5), mat(floor, 0.7, studs=1), 0).visible_diffuse = False; box(40, 0.4, 40, T(sx * 20, 11, 10), mat(wall, 0.8, glow=0.5), 0)
        n = 26; m = mat(ray, 0.9, glow=0.55, name="burst"); c = Vector((sx * 5.6, 0, 6.2))
        for i in range(n):
            a, h = 2 * pi * (i + 0.25) / n, pi / n * 0.5; far = 30; p = [(c.x, c.z)] + [(c.x + far * cos(a + q), c.z + far * sin(a + q)) for q in (-h, h)]
            decal(p, T(0, 10.7, 0), m, clip=[(0, -20), (sx * 40, -20), (sx * 40, 40), (0, 40)][::sx])
        box(4.6, 3.4, 2.2, T(sx * 3.95, 1.7, 1.1), mat((250, 250, 250), 0.45, studs=0.7), 0.14)
    box(0.42, 0.3, 40, T(0, 10.2, 8) @ R(0, 0, 0), mat((255, 255, 255), 0.5, glow=2, name="line"), 0); box(0.34, 60, 0.12, T(0, 10, 0.02), mat((255, 255, 255), 0.5, glow=1.4, name="line 2"), 0)
    what = o.get("item", "King Toot's Mask"); high = float(o.get("high", 4.1))
    with hero(): item(what, T(-3.95, 1.4, 2.2) @ R(0, 0, 16), high=high, gold=True)
    with hero(2):
        objs, size = item(what, T(3.95, 1.4, 2.2) @ R(0, 0, -16), high=high, gold=True, which="Fake")
        print_on(objs, PRINT(), T(3.6, -1.2, 4.35) @ R(0, 0, -10) @ R(90, 0, 0) @ R(0, 0, 10), 2.9, 1.237, 3.8)
    with hero(3): bacon(T(0, -1.7, -0.55), hands=((-0.92, -0.85, 4.72), (0.92, -0.85, 4.72)), hints=((-1, 0.1, -0.7), (1, 0.1, -0.7)), reach=(2.0, 2.0), big=1.5, face=shocked((0, 0), 1.0))
    return {"exposure": 0.05}

@scene
def caught(o):
    """CAUGHT: the bacon has stamped the vase, the seller sweats"""
    F = 45; cam = camera((0.05, -14.2, 4.9), (0.05, 0, 4.95), F, (0, -0.6, 4), 0.6)
    daylight(); lamp((-5, -8, 6), (-2.5, 0, 4.5), 420, 4, (255, 238, 214)); lawn((92, 214, 62)); cloud(T(-14, 60, 20), 3.0, 1); cloud(T(18, 66, 17.5), 2.6, 2)
    stall(T(16.5, 26, 0) @ R(0, 0, -14), (236, 62, 54)); stall(T(-17, 28, 0) @ R(0, 0, 14), (40, 150, 220))
    box(14.5, 2.6, 2.6, T(0, 0.2, 1.3), WOODEN(), 0.14)
    with hero():
        what = o.get("item", "Ming Dragon Vase"); objs, size = item(what, T(0.75, -0.25, 2.6), high=float(o.get("high", 4.1)), which="Fake")
        print_on(objs, PRINT(), T(0.75, -2.4, float(o.get("print", 4.3))) @ R(90, 0, 0) @ R(0, 0, 8), 2.75, 1.17, 3.2)
    with hero(2):
        P = T(-0.85, -0.6, 5.35) @ R(0, -16, 0) @ R(14, 0, 0); g = stamp(P, 2.2, 1.4, 0.72).translation
        B = T(-3.3, 0.7, 0.35); q = B.inverted() @ g
        bacon(B, hands=((-1.8, 0.6, 0.4), (q.x + 0.1, q.y - 0.12, q.z + 0.12)), hints=((-1, 0.6, 0), (0.8, 0.3, -0.6)), reach=(2.0, 2.75), turn=18, lean=3, head=(3, -5, -4), big=1.5, face=wild((0.6, 0)))
    with hero(3):
        animal(o.get("who", "panda"), T(3.75, 1.3, 0), hands=((-1.5, -1.1, 4.75), (1.55, -1.1, 4.8)), hints=((-1, 0, -0.5), (1, 0, -0.5)), turn=-14, lean=-6, head=(-2, 6, 2), big=1.1, face=scared((-0.75, -0.45)), shirt=(48, 176, 110))
        sweat(((2.3, -0.2, 6.2, 0.16, -30), (5.2, -0.2, 6.85, 0.19, 30), (5.5, -0.2, 6.0, 0.14, 45)))
    return {}

@scene
def trick(o):
    """TRICK THEM: from behind the stage. Only we see what the others don't"""
    F = 54; cam = camera((0.1, -11.0, 5.8), (0.1, 3, 5.75), F, (0, -0.5, 4.6), 0.9)
    sky((30, 26, 120), (150, 60, 220), 0.8); sun((-0.4, -0.9, -0.9), 1.1, (255, 226, 180), 6); lamp((-5, -7, 9), (-1, 0, 4), 900, 4, (255, 236, 214)); lamp((6, -6, 7), (2, 0, 4), 520, 4, (255, 236, 220))
    lamp((0, 3, 13), (0, 7, 3), 2400, 5, (255, 224, 170)); lamp((-9, 14, 10), (0, 7, 4), 900, 4, (120, 150, 255)); lamp((9, 14, 10), (0, 7, 4), 900, 4, (255, 120, 200))
    box(40, 9, 1, T(0, -1.5, 0.5), mat((132, 66, 236), 0.5, studs=1), 0.1); box(40, 60, 1, T(0, 32, -0.5), mat((62, 70, 170), 0.6, studs=1), 0)
    box(2.6, 2.4, 1.5, T(1.75, -0.4, 1.75), mat((246, 240, 230), 0.5, studs=0.6), 0.14); box(3.0, 2.8, 0.34, T(1.75, -0.4, 2.6), mat(GOLD, 0.3, studs=0.5, metal=0.5), 0.1)
    halo(T(1.0, 16, 7.5), 15, (180, 100, 255), 1.0); lamp((3, -5, 8), (2, 0, 5), 260, 2, (255, 226, 170))
    with hero():
        objs, size = item(o.get("item", "Faberjay Egg"), T(1.95, -0.4, 2.77) @ R(0, 0, float(o.get("turn", 180))), high=float(o.get("high", 4.0)), gold=True, which="Fake")
        sticker(T(1.95, -1.9, 4.75) @ R(-3, 8, 0), PRINT(), 2.35, 1.003, 1.7)
    with hero(2): bacon(T(-1.75, -0.3, 1), hands=((-1.6, 0.9, 0.4), (2.2, -0.35, 3.3)), hints=((-1, 0.3, 0), (0.4, 0.6, -1)), turn=40, head=(2, 5, -34), big=1.45, face=sly())
    for i, (x, y, k, c, h, bid) in enumerate(((-6.6, 6.4, "bear", (240, 80, 70), 0, "$9K"), (0.1, 7.0, "cat", (60, 150, 230), 0.2, "$10K"), (6.7, 6.4, "dog", (70, 190, 110), 0, "$12K"), (3.4, 9.8, "panda", (250, 190, 50), 2.6, "$8K"), (-3.2, 9.8, "fox", (240, 130, 200), 2.6, "$11K"), (9.8, 9.8, "bear", (90, 200, 220), 2.6, "$7K"))):
        s = -1 if x < 0 else 1
        hs = animal(k, T(x, y, 0.1 + h), hands=((-1.7, -0.5, 5.9), (1.7, -0.5, 2.6)) if i % 2 == 0 else ((-1.6, -0.5, 2.6), (1.8, -0.5, 5.9)), hints=((-1, 0, 0), (1, 0, 0)), face=happy((-0.35 * s, -0.1)), head=(0, 4 * s, -6 * s), shirt=c)
        p = hs[0 if i % 2 == 0 else 1].translation
        box(0.22, 0.22, 1.1, T(p.x, p.y - 0.3, p.z + 0.5), mat(WOOD, 0.5), 0.05); box(2.3, 0.2, 1.45, T(p.x, p.y - 0.18, p.z + 1.6), mat(CREAM, 0.5), 0.12); words(bid, T(p.x, p.y - 0.34, p.z + 1.6), 0.72, mat((20, 140, 60), 0.5))
    for i in range(12): ball(0.28, T(-13 + i * 2.4, 13 + 1.5 * sin(i), 10.8 + 0.6 * cos(i * 1.7)), mat((255, 214, 120), 0.4, glow=7, name="bulb"), 3)
    return {"exposure": 0.3}

@scene
def spot(o):
    """SPOT IT: the bacon looks through a magnifying glass, two ducks, one of them is wrong"""
    F = 50; cam = camera((0, -13.0, 5.5), (0, 0, 5.25), F, (0, -2.2, 5.4), 1.1)
    daylight(); lamp((0, -9, 9), (0, 0, 5), 620, 5, (255, 244, 226)); lawn((92, 214, 62)); cloud(T(-22, 66, 21), 3.2, 1); cloud(T(24, 70, 19), 3.0, 2)
    stall(T(14.5, 24, 0) @ R(0, 0, -14), (236, 62, 54)); stall(T(-14.5, 24, 0) @ R(0, 0, 14), (40, 150, 220))
    box(30, 5, 3, T(0, -0.6, 1.5), WOODEN(), 0.14)
    with hero(): rubber_duck(T(-4.1, -0.9, 3) @ R(0, 0, 24) @ S(0.86), 1.0, False)
    with hero(2): rubber_duck(T(4.1, -0.9, 3) @ R(0, 0, -24) @ S(0.86), 1.0, True)
    with hero(3):
        B = T(-0.1, 0.9, 0.8); G = T(0.68, -1.2, 5.86) @ S(0.76); r = 1.0
        def look(H, w):
            eyes(H, w, 0.24, 0.68, 0.15, 0.2, look=(0.2, -0.2), pupil=0.55); brows(H, w, 0.24, 1.02, 0.16, (14, -16), (-0.05, 0.05), 0.08, BROW); mouth("shock", H, w, 0.24, 0.8, -0.2)
        h = glass(G, r, 1.0, -62).translation; q = B.inverted() @ h
        bacon(B, hands=((-1.5, -1.2, 2.3), (q.x + 0.1, q.y + 0.1, q.z)), hints=((-1, 0, 0.2), (1, 0.2, -0.6)), reach=(2.0, 2.6), big=1.5, face=look)
        # what the glass shows: the same eye, only huge
        D = G @ T(0, 0.12, 0); decal(oval(0, 0, 1.04, 1.04), D, mat(SKIN, 0.5, glow=0.25)); decal(oval(0, -0.04, 0.72, 0.84), D, mat(INK, 0.3, name="ink"), lift=0.02); decal(oval(0, -0.04, 0.66, 0.78), D, mat((252, 252, 255), 0.25, glow=0.3, name="big eye"), lift=0.03)
        decal(oval(0.08, -0.12, 0.36, 0.42), D, mat(INK, 0.3, name="ink"), lift=0.04); decal(oval(-0.06, 0.08, 0.12, 0.14), D, mat((255, 255, 255), 0.2, glow=0.8, name="glint"), lift=0.05); decal(oval(0.2, -0.28, 0.06, 0.07), D, mat((255, 255, 255), 0.2, glow=0.8, name="glint"), lift=0.05)
        decal(band([(-0.62, 0.86), (0, 0.98), (0.6, 0.8)], 0.16), D, mat(BROW, 0.6), lift=0.03, clip=oval(0, 0, 1.02, 1.02))
    return {"exposure": 0.1}

@scene
def slam(o):
    """STAMP, the icon: the stamp comes straight at you"""
    F = 38; cam = camera((-0.1, -8.5, 5.0), (-0.1, 0, 5.12), F, (0, -1.8, 4.6), 1.6)
    daylight(); lamp((-4, -8, 7), (-0.5, 0, 5), 640, 4, (255, 236, 214)); lawn((92, 214, 62)); cloud(T(-22, 60, 16), 3.2, 1); cloud(T(24, 66, 17), 3.0, 2)
    burst(T(-1.5, 300, 21), 18, 256, (150, 222, 255), 0.9, 0.5)
    B = T(-0.75, 0.6, 0.85); k = 0.88
    with hero():
        M, face = held((0.25, -2.4, 3.62), (0.06, 0.72, 0.68), 9)
        g = stamp(M, 2.85, 1.45, k).translation; sticker(face @ T(0, -0.02, 0), PRINT(), 2.85 * k, 2.85 * k * 0.4267, glow=0.8)
        q = B.inverted() @ g
        bacon(B, hands=((-1.9, 0.9, 0.4), (q.x + 0.1, q.y - 0.35, q.z)), hints=((-1, 0.6, 0), (1, 0, 0.4)), reach=(2.0, 3.2), turn=-10, lean=8, head=(-4, 5, 10), big=1.5, face=wild())
    return {"size": (1024, 1024)}

@scene
def people(o):
    """only to look at the figures"""
    camera((0, -16, 4.4), (0, 0, 3.8), 50); daylight(); lawn()
    with hero(): bacon(T(-6, 0, 0), face=cheer(), big=1.4); bacon(T(-2, 0, 0), face=wild(), big=1.4, hands=((-2.2, -0.6, 3.0), (1.9, -0.8, 5.0))); bacon(T(2, 0, 0), face=shocked(), big=1.4); bacon(T(6, 0, 0), face=sly(), big=1.4, turn=20)
    return {}
