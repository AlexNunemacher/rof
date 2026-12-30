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


BROW = (78, 30, 150)
PRINT = lambda: os.path.join(WORK, "print_solid.png")
WOODEN = lambda: mat((214, 142, 76), 0.5, studs=0.7, coat=0.2)
def scared(look, k=1.0): return lambda H, w: (eyes(H, w, 0.5, 1.4, 0.38, 0.43, look=look, pupil=0.36, rim=0.05), brows(H, w, 0.5, 1.98, 0.32, (-22, -22), (0, 0), 0.13, (110, 60, 20)), mouth("shock", H, w, 0.34, 1.75 * k))
def happy(look, k=1.0, brow=(90, 50, 20)): return lambda H, w: (eyes(H, w, 0.5, 1.4, 0.38, 0.43, look=look, pupil=0.66, rim=0.05), brows(H, w, 0.5, 2.0, 0.3, (-10, -10), (0.02, 0.02), 0.12, brow), mouth("laugh", H, w, 0.52, 1.35 * k))
def sweat(points):
    w = mat((120, 206, 255), 0.1, coat=1, glow=0.2, name="sweat")
    for x, y, z, k, a in points: ball(1, T(x, y, z) @ R(0, a, 0) @ Matrix.Diagonal((k, k, k * 1.45, 1)), w, 3); lathe([(k * 0.8, 0), (k * 0.45, k * 1.1), (0, k * 2.1)], T(x, y, z) @ R(0, a, 0) @ T(0, 0, k * 0.62), w, 24)

@scene
def stamp_first(o):
    """STAMP: your own hand has just stamped a golden mask"""
    F = 56; cam = camera((0.0, -8.2, 7.2), (0.05, 0, 5.2), F, (-0.9, -1.4, 5.3), 0.45)
    inside(); lamp((6, 6, 11), (0, 0, 5), 900, 4, (255, 210, 150)); lamp((-7, -3, 10), (0, 0, 5), 500, 5, (255, 250, 240))
    shop_wall(17, shelf=((-12.5, 0), (12.5, 0)))
    box(26, 7, 3, T(0, 0.6, 1.5), WOODEN(), 0.14); box(9.4, 5, 0.16, T(-0.4, 0.2, 3.06), mat((48, 176, 92), 0.55, studs=0.7), 0.06)
    X = -1.3; halo(T(X, 3.5, 5.6), 5.5, (255, 226, 120), 1.6)
    objs, size = item("King Toot's Mask", T(X, 0.5, 3.14) @ R(0, 0, 6), high=4.35, gold=True)
    print_on(objs, PRINT(), T(X, -2.4, 5.3) @ R(0, 0, 6) @ R(90, 0, 0) @ R(0, 0, 9), 2.95, 1.258, 3.6)
    M, face = held((1.75, -1.9, 4.75), (0.62, 0.42, 0.62), -8); k = 0.86
    g = stamp(M, 2.7, 1.5, k).translation; sticker(face @ T(0, -0.02, 0), PRINT(), 2.7 * k, 2.7 * k * 0.4267, glow=0.25)
    hand([(7.4, -4.6, 3.4), (6.0, -3.4, 4.6), g + Vector((1.3, -0.75, -0.1)), g + Vector((-0.4, 0.25, 0.1))], 1.05, part=0.72)
    bricks(T(X + 0.2, -1.9, 5.3), 16, ((232, 30, 40), CREAM, GOLD), 3.0, (0.13, 0.26), 20, 0.8)
    return {"exposure": 0.1}

@scene
def caught(o):
    """CAUGHT: the player has stamped the sneaker, the seller sweats"""
    F = 41; cam = camera((0.05, -14.2, 4.5), (0.05, 0, 4.5), F, (0, -0.6, 4), 0.35)
    daylight(); lamp((-5, -8, 6), (-2.5, 0, 4.5), 420, 4, (255, 238, 214)); lawn(); cloud(T(-12, 60, 18), 3.0, 1); cloud(T(16, 66, 15.5), 2.6, 2); cloud(T(3, 80, 23), 2.2, 3)
    stall(T(16.5, 26, 0) @ R(0, 0, -14), (236, 62, 54)); stall(T(-17, 28, 0) @ R(0, 0, 14), (40, 150, 220))
    box(14, 2.6, 2.6, T(0, 0.2, 1.3), mat((126, 74, 40), 0.5, studs=0.7, coat=0.2), 0.14)
    what = o.get("item", "Ming Dragon Vase"); objs, size = item(what, T(0.75, -0.25, 2.6), high=float(o.get("high", 4.1)))
    print_on(objs, PRINT(), T(0.75, -2.4, float(o.get("print", 4.3))) @ R(90, 0, 0) @ R(0, 0, 8), 2.75, 1.17, 3.2)
    P = T(-0.85, -0.6, 5.35) @ R(0, -16, 0) @ R(14, 0, 0); g = stamp(P, 2.2, 1.4, 0.72).translation
    def glad(H, w): eyes(H, w, z=0.66, look=(0.6, 0)); brows(H, w, tilt=(20, 20), up=(-0.03, 0.0), color=BROW); mouth("grin", H, w, 0.35, 1.18)
    B = T(-3.3, 0.7, 0.35); q = B.inverted() @ g
    dibs(B, hands=((-1.8, 0.6, 0.4), (q.x + 0.1, q.y - 0.12, q.z + 0.12)), hints=((-1, 0.6, 0), (0.8, 0.3, -0.6)), reach=(2.0, 2.75), turn=18, lean=3, head=(3, -5, -4), big=1.5, face=glad)
    animal(o.get("who", "panda"), T(3.55, 1.3, 0), hands=((-1.5, -1.1, 4.75), (1.55, -1.1, 4.8)), hints=((-1, 0, -0.5), (1, 0, -0.5)), turn=-14, lean=-6, head=(-2, 6, 2), big=1.1, face=scared((-0.75, -0.45)), shirt=(48, 176, 110))
    sweat(((2.05, -0.2, 6.75, 0.17, -30), (5.05, -0.2, 6.85, 0.19, 30), (5.3, -0.2, 6.0, 0.13, 45), (1.75, -0.2, 6.05, 0.12, -45)))
    for n, (x, z, k) in enumerate(((-0.85, 3.25, 0.2), (-1.15, 4.35, 0.15), (2.15, 6.75, 0.17), (-0.1, 6.55, 0.15), (1.95, 2.75, 0.2), (-0.35, 2.8, 0.15), (1.55, 7.2, 0.13))): bricks(T(x, -1.8, z), 1, (((232, 30, 40), CREAM, GOLD)[n % 3],), 0.02, (k, k + 0.01))
    return {}

@scene
def trick(o):
    """TRICK THEM: from behind the stage. Only we see what the others don't"""
    F = 52; cam = camera((0.1, -11.0, 5.6), (0.1, 3, 5.4), F, (0, -0.5, 4.6), 0.6)
    sky((24, 30, 92), (70, 52, 150), 0.7); sun((-0.4, -0.9, -0.9), 1.1, (255, 226, 180), 6); lamp((-5, -7, 9), (-1, 0, 4), 700, 4, (255, 236, 214)); lamp((6, -6, 7), (2, 0, 4), 420, 4, (255, 236, 220))
    lamp((0, 3, 13), (0, 7, 3), 1800, 5, (255, 214, 150)); lamp((-9, 14, 10), (0, 7, 4), 900, 4, (120, 150, 255)); lamp((9, 14, 10), (0, 7, 4), 900, 4, (255, 120, 200))
    box(40, 9, 1, T(0, -1.5, 0.5), mat((112, 62, 206), 0.5, studs=1), 0.1); box(40, 60, 1, T(0, 32, -0.5), mat((52, 60, 140), 0.6, studs=1), 0)
    box(2.6, 2.4, 1.5, T(1.75, -0.4, 1.75), mat((246, 240, 230), 0.5, studs=0.6), 0.14); box(3.0, 2.8, 0.34, T(1.75, -0.4, 2.6), mat(GOLD, 0.3, studs=0.5, metal=0.5), 0.1)
    halo(T(1.0, 16, 7.5), 14, (110, 84, 255), 0.75); lamp((3, -5, 8), (2, 0, 5), 260, 2, (255, 226, 170))
    objs, size = item(o.get("item", "Faberjay Egg"), T(1.95, -0.4, 2.77) @ R(0, 0, float(o.get("turn", 180))), high=float(o.get("high", 4.0)), gold=True)
    sticker(T(1.95, -1.9, 4.75) @ R(-3, 8, 0), PRINT(), 2.35, 1.003, 1.7)
    def sly(H, w): eyes(H, w, z=0.66, look=(0.5, 0), lid=(0.3, 0.12)); brows(H, w, tilt=(16, -10), up=(-0.08, 0.02), color=BROW); mouth("smirk", H, w, 0.32, 1.15)
    dibs(T(-1.75, -0.3, 1), hands=((-1.6, 0.9, 0.4), (2.2, -0.35, 3.3)), hints=((-1, 0.3, 0), (0.4, 0.6, -1)), turn=40, head=(2, 5, -34), big=1.45, face=sly)
    for i, (x, y, k, c, h) in enumerate(((-6.6, 6.4, "bear", (240, 80, 70), 0), (0.1, 7.0, "cat", (60, 150, 230), 0.2), (6.7, 6.4, "dog", (70, 190, 110), 0), (3.4, 9.8, "panda", (250, 190, 50), 2.6), (-3.2, 9.8, "fox", (240, 130, 200), 2.6), (9.8, 9.8, "bear", (90, 200, 220), 2.6))):
        s = -1 if x < 0 else 1
        hs = animal(k, T(x, y, 0.1 + h), hands=((-1.7, -0.5, 5.9), (1.7, -0.5, 2.6)) if i % 2 == 0 else ((-1.6, -0.5, 2.6), (1.8, -0.5, 5.9)), hints=((-1, 0, 0), (1, 0, 0)), face=happy((-0.35 * s, -0.1)), head=(0, 4 * s, -6 * s), shirt=c)
        p = hs[0 if i % 2 == 0 else 1].translation
        box(0.22, 0.22, 1.1, T(p.x, p.y - 0.3, p.z + 0.5), mat(WOOD, 0.5), 0.05); box(1.75, 0.2, 1.45, T(p.x, p.y - 0.18, p.z + 1.6), mat(CREAM, 0.5), 0.12); words("$", T(p.x, p.y - 0.34, p.z + 1.6), 1.1, mat((24, 150, 70), 0.5))
    for i in range(12): ball(0.28, T(-13 + i * 2.4, 13 + 1.5 * sin(i), 10.4 + 0.6 * cos(i * 1.7)), mat((255, 214, 120), 0.4, glow=7, name="bulb"), 3)
    return {"exposure": 0.25}

@scene
def spot(o):
    """SPOT IT: two ducks, and the magnifying glass finds what is wrong with one of them"""
    F = 52; E = Vector((0.2, -12.2, 6.0)); cam = camera(E, (0.2, 0, 5.55), F, (1.6, -2.0, 6), 0.5)
    inside(1.0, 3.2); shop_wall(20, wall=(58, 190, 206), shelf=())
    lamp((7, 5, 11), (0, 0, 5), 800, 4, (255, 226, 180)); lamp((-6, -8, 9), (0, 0, 5), 260, 5)
    box(30, 8, 3, T(0, 0.6, 1.5), WOODEN(), 0.14)
    rubber_duck(T(-3.05, 0.9, 3) @ R(0, 0, 34), 1.0, False)
    D = T(1.75, 0.4, 3) @ R(0, 0, -30); rubber_duck(D, 1.12)
    H = D @ Vector((0.0, -1.5, 3.3)); C = E + (H - E) * (9.2 / (H - E).length); G = T(*C) @ R(4, 0, 0)
    h = glass(G, 1.5, 1.7, -40).translation
    a, s = 1.4, 0.07; Rr = (a * a + s * s) / (2 * s); prof = [(Rr * sin(t), -Rr * cos(t) + Rr - s) for t in (math.asin(a / Rr) * i / 24 for i in range(25))]
    lens = bpy.data.materials.new("lens"); lens.use_nodes = True; b = next(n for n in lens.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Transmission Weight"].default_value, b.inputs["Roughness"].default_value, b.inputs["IOR"].default_value = 1, 0, 1.6; b.inputs["Specular IOR Level"].default_value = 0.1
    L = lathe(prof + [(r, -z) for r, z in prof[::-1]], G @ R(90, 0, 0), lens, 96); L.visible_shadow = False
    hand([(6.8, -9.6, 1.6), (5.4, -8.4, 3.0), h + Vector((0.75, -0.45, -0.7)), h + Vector((-0.05, 0.05, 0.05))], 0.82, part=0.78)
    return {"exposure": 0.1}

@scene
def flip(o):
    """FLIP: everybody wants what you hold up"""
    F = 52; cam = camera((0, -9.8, 6.2), (0, 0, 5.6), F, (0, -2.0, 5.6), 0.5)
    inside(1.0, 3.0); lamp((0, 4, 12), (0, -1, 5), 1300, 4, (255, 214, 140)); shop_wall(18, wall=(40, 140, 226), shelf=((-13, 0), (13, 0)))
    box(26, 4, 3, T(0, 0.3, 1.5), WOODEN(), 0.14)
    halo(T(0, 5, 6.0), 5.2, (255, 255, 255), 1.15)
    objs, size = item(o.get("item", "Stanley Rex"), T(-0.3, -2.0, 4.4) @ R(-3, 0, float(o.get("turn", -20))), long=float(o.get("long", 3.45)))
    lamp((-2.5, -6.6, 8), (0, -1.6, 6), 560, 2, (255, 244, 224))
    hand([(3.6, -8.4, 0.6), (2.6, -6.4, 2.0), (0.7, -3.6, 3.4), (0.05, -2.1, 4.25)], 1.0, part=0.83)
    tag = T(2.2, -2.9, 4.45) @ R(0, 10, 0)
    box(1.75, 0.12, 0.98, tag, mat((255, 214, 52), 0.45), 0.05); words(o.get("price", "$40K"), tag @ T(0, -0.1, -0.02), 0.54, mat((150, 18, 24), 0.5))
    sweep(curve([(1.0, -2.6, 4.75), (1.45, -2.8, 5.3), (2.2, -2.9, 4.9)], 16), lambda t: (0.06, 0.06), T(), mat(CREAM, 0.6), r=1)
    animal("cat", T(-3.75, 1.6, 0.6), hands=((-0.3, -1.9, 4.2), (1.75, -2.2, 4.9)), hints=((-1, 0, -1), (1, 0, -1)), turn=16, lean=8, head=(2, -5, 6), face=happy((0.6, 0.15)), shirt=(230, 70, 90))
    animal("dog", T(4.0, 1.7, 0.6), hands=((-1.75, -2.2, 4.9), (0.4, -1.9, 4.2)), hints=((-1, 0, -1), (1, 0, -1)), turn=-16, lean=8, head=(2, 5, -6), face=happy((-0.6, 0.15), brow=(90, 60, 40)), shirt=(70, 190, 110))
    return {"exposure": 0.1}

@scene
def slam(o):
    """STAMP, the other idea: the stamp comes straight at you"""
    icon = o.get("icon") == "1"; F = 60 if not icon else 38
    cam = camera((0, -7.75, 5.1), (0, 0, 5.05), F, (-0.4, -1.8, 4.6), 1.1) if not icon else camera((-0.1, -8.5, 5.0), (-0.1, 0, 5.12), F, (0, -1.8, 4.6), 1.1)
    daylight(); lamp((-4, -8, 7), (-0.5, 0, 5), 420 if not icon else 640, 4, (255, 236, 214)); lawn(); cloud(T(-22, 60, 16), 3.2, 1); cloud(T(24, 66, 17), 3.0, 2); cloud(T(2, 90, 26), 3.0, 3)
    if not icon: stall(T(12.5, 15, 0) @ R(0, 0, -16), (236, 62, 54)); stall(T(-13, 17, 0) @ R(0, 0, 16), (40, 150, 220))
    B = T(-1.7, 1.1, 0.4) if not icon else T(-0.75, 0.6, 0.85); k = 0.88
    M, face = held((1.0, -2.6, 3.9) if not icon else (0.25, -2.4, 3.62), (0.06, 0.72, 0.68), 9)
    g = stamp(M, 2.85, 1.45, k).translation; sticker(face @ T(0, -0.02, 0), PRINT(), 2.85 * k, 2.85 * k * 0.4267, glow=0.8)
    def wild(H, w): eyes(H, w, z=0.66, rx=0.16, rz=0.22); brows(H, w, tilt=(22, 22), up=(-0.02, -0.02), color=BROW); mouth("grin", H, w, 0.35, 1.22)
    q = B.inverted() @ g
    dibs(B, hands=((-1.9, 0.9, 0.4), (q.x + 0.1, q.y - 0.35, q.z)), hints=((-1, 0.6, 0), (1, 0, 0.4)), reach=(2.0, 3.2), turn=-10, lean=8, head=(-4, 5, 10), big=1.5, face=wild)
    c = cam @ Vector((0.35, -0.28, -6.5)) if not icon else cam @ Vector((0.1, -0.3, -6.5))
    rays(T(*c), 26, *((3.0, 5.2) if not icon else (2.5, 4.2)), wide=0.13, glow=1.4)
    return {} if not icon else {"size": (1024, 1024)}

@scene
def people(o):
    """only to look at the figures"""
    camera((0, -16, 4.4), (0, 0, 3.8), 50); daylight(); lawn()
    def calm(H, w): eyes(H, w); mouth("smile", H, w, 0.3, 1.0)
    def glad(H, w): eyes(H, w, z=0.66); brows(H, w, tilt=(18, 18), up=(-0.02, -0.02), color=BROW); mouth("grin", H, w, 0.35, 1.15)
    def old(H, w): eyes(H, w, z=0.64, look=(0.4, 0)); brows(H, w, tilt=(14, 14), color=BROW); mouth("grin", H, w, 0.33, 1.1)
    dibs(T(-4.3, 0, 0), face=calm, big=1.4); dibs(T(0, 0, 0), face=glad, big=1.4, hands=((-2.2, -0.6, 3.0), (1.9, -0.8, 5.0))); dibs(T(4.3, 0, 0), face=old, big=1.4, turn=20)
    return {}
