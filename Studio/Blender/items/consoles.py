"""Consoles. Photos: References/Item Photos/<Name>"""
from rof import *

STEEL, LIGHT, INK, WHITE = (142, 147, 156), (172, 177, 185), (20, 21, 26), (236, 232, 224)

# ------------------------------------------------------------------ small tools for all consoles
def side(points, width, r=0, seg=3):
    """a side view [(z, y), ...] pulled to a width: x from -width / 2 to width / 2"""
    return move(plate([(-z, y) for z, y in points], width, r=r, seg=seg), rot(y=90))
def corner(points, n=5):
    """an outline with round corners: (x, y, radius) or (x, y) for a sharp one"""
    out, k = [], len(points)
    for i, p in enumerate(points):
        b = Vector(p[:2]); a, c = Vector(points[i - 1][:2]), Vector(points[(i + 1) % k][:2])
        r = p[2] if len(p) > 2 else 0
        if not r: out.append(tuple(b)); continue
        u, w = (a - b), (c - b)
        d = min(r, u.length * 0.49, w.length * 0.49)
        p0, p1 = b + u.normalized() * d, b + w.normalized() * d
        for s in range(n + 1): t = s / n; out.append(tuple(p0 * (1 - t) ** 2 + b * 2 * t * (1 - t) + p1 * t * t))
    return out
def sheet(m, rows, pal, w, h, M, depth=0.12, mat="Flat", **kw):
    """a pixel picture: rows of letters, pal = letter -> color. Front face at z = 0 of M, one closed plate"""
    ny, nx = len(rows), len(rows[0])
    assert all(len(r) == nx for r in rows), [len(r) for r in rows]
    P = [(-w / 2 + w * x / nx, h / 2 - h * y / ny, 0) for y in range(ny + 1) for x in range(nx + 1)]
    F = [(y * (nx + 1) + x, (y + 1) * (nx + 1) + x, (y + 1) * (nx + 1) + x + 1, y * (nx + 1) + x + 1) for y in range(ny) for x in range(nx)]
    edge = [x for x in range(nx + 1)] + [y * (nx + 1) + nx for y in range(1, ny + 1)] + [ny * (nx + 1) + x for x in range(nx - 1, -1, -1)] + [y * (nx + 1) for y in range(ny - 1, 0, -1)]
    b0 = len(P)
    P += [(P[i][0], P[i][1], -depth) for i in edge]
    k = len(edge)
    F += [(edge[i], edge[(i + 1) % k], b0 + (i + 1) % k, b0 + i) for i in range(k)] + [tuple(b0 + i for i in range(k))]
    inv = M.inverted()
    def paint(p, n):
        q = inv @ p
        return pal[rows[min(max(int((h / 2 - q.y) / h * ny), 0), ny - 1)][min(max(int((q.x + w / 2) / w * nx), 0), nx - 1)]]
    m.add(move(mesh(P, F), M), None, mat, paint=paint, **kw)
def sprite(rows, px, depth=0.1):
    """only the filled cells (not . and not space), as one object of one color. Middle at 0, 0, front face at z = 0"""
    ny, nx = len(rows), max(len(r) for r in rows)
    out = []
    for y, r in enumerate(rows):
        x = 0
        while x < len(r):
            if r[x] in ". ": x += 1; continue
            x0 = x
            while x < len(r) and r[x] not in ". ": x += 1
            out.append(box(((x0 + x) / 2 - nx / 2) * px, (ny / 2 - y - 1) * px, -depth / 2, (x - x0) * px, px, depth))
    return join(out)
def hump(o, k, y0, y1):
    """narrower towards the top: k at y1"""
    return warp(o, lambda p: V(p.x * lerp(1, k, max(0, min(1, (p.y - y0) / (y1 - y0)))), p.y, p.z))

class Pot:
    """collects small pieces and gives everything that moves together to the item as ONE object with several colors: with Pot(m) as p: p.add(...)"""
    def __init__(self, m): self.m, self.q = m, []
    def __enter__(self): return self
    def add(self, o, color, mat="Flat", limb=None, when=None, small=False): self.q.append((o, color, mat, limb, when, small))
    def __exit__(self, *e):
        if e[0]: return
        groups = {}
        for t in self.q: groups.setdefault((t[2], id(t[3]), t[4], t[5]), []).append(t)
        for g in groups.values():
            _, _, mat, limb, when, small = g[0]
            tones = []
            for t in g:
                if t[1] not in tones: tones.append(t[1])
            if len(tones) == 1: self.m.add(join([t[0] for t in g]), tones[0], mat, limb=limb, when=when, small=small); continue
            trees = []
            for t in g:
                o = bake(t[0]); trees.append((BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]), t[1])); g[g.index(t)] = (o,)
            def paint(p, n, trees=trees): return min(trees, key=lambda q: q[0].find_nearest(p)[3])[1]
            self.m.add(join([t[0] for t in g]), None, mat, limb=limb, when=when, small=small, paint=paint)

ROO = [(7.0, 10.2), (7.7, 9.0), (9.0, 8.6), (9.3, 8.0), (8.1, 7.7), (7.6, 6.9), (7.6, 5.9), (8.9, 5.3), (8.7, 4.7), (7.2, 4.9), (7.3, 3.4), (6.0, 2.3), (5.7, 1.3), (8.2, 0.7), (8.2, 0), (4.5, 0.1), (4.4, 2.2), (3.2, 2.3), (1.6, 1.0), (0, 0.2), (0, 1.0), (1.4, 2.4), (3.0, 3.9), (4.0, 5.8), (5.5, 7.1), (6.3, 8.0), (6.3, 8.8), (6.2, 10.1), (6.8, 9.2)]
def roo(h): return [((x - 4.6) * h / 10, (y - 5) * h / 10) for x, y in ROO]


# ------------------------------------------------------------------ ATAROO 2600: wood, ribs, six switches (1977)
@item("ataroo", "Ataroo 2600", "Consoles", "Common", yaw=-20, row=15)
def ataroo(m):
    BODY, DECK, PANEL, ORANGE = (42, 41, 44), (27, 27, 30), (22, 22, 25), (226, 122, 34)
    # two thick side walls and the floor between them
    wall = corner([(3.0, 0.5, 1.0), (3.75, 1.3, 0.8), (3.85, 3.25, 0.2), (-8.3, 4.25, 0.3), (-7.5, 0.5, 0.6)], 5)
    for s in (-1, 1): m.add(move(side(wall, 0.62, r=0.14), (s * 8.6, 0, 0)), BODY, "Smooth")
    m.add(side(corner([(2.8, 0.55, 0.8), (3.3, 1.2, 0.5), (3.35, 2.6), (-7.9, 3.4), (-7.3, 0.55, 0.5)]), 16.8), DECK, "Smooth")
    for z in (2.0, -6.4): m.add(join(box(-6.4, 0, z, 2.6, 0.7, 1.3, r=0.15), box(6.4, 0, z, 2.6, 0.7, 1.3, r=0.15)), INK, "Smooth")
    # the ribs of the deck: they climb to the back
    slope = -math.degrees(atan2(1.0, 12.15)); climb = at(0, 2.86, 2.6, rx=-slope)
    m.add(join([move(box(0, 0, 0, 16.7, 0.62, 1.0, r=0.16, seg=2), climb @ at(0, 0, -0.62 - 1.2 * i)) for i in range(5)]), BODY, "Smooth")
    # the wood in front, rounded at the top and at the bottom
    front = corner([(2.75, 3.32, 0.1), (3.55, 3.24, 0.35), (3.68, 1.3, 0.8), (3.0, 0.72, 0.3), (2.75, 0.9)], 6)
    wood = side(front, 16.6)
    bm = bmesh.new(); bm.from_mesh(wood.data)
    for x in range(-4, 5): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x * 1.9 + 0.5 * sin(x * 2.4), 0, 0), plane_no=(1, 0, 0.0))
    for y in range(12): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 1.0 + y * 0.2, 0), plane_no=(0, 1, 0))
    bm.to_mesh(wood.data); bm.free()
    TONES = [m.tone(a, b) for a, b in (((140, 92, 50), (145, 82, 47)), ((118, 75, 39), (122, 66, 37)), ((97, 60, 31), (101, 53, 30)))]
    def grain(p, n):
        k = noise.noise(V(p.x * 0.16 + 3, p.y * 3.1, 0.5)) + 0.25 * noise.noise(V(p.x * 0.5, p.y * 6, 9))
        return TONES[0 if k > -0.06 else 1 if k > -0.3 else 2]
    m.add(wood, None, "Smooth", paint=grain)
    m.text(6.3, 1.72, 3.74, 2.9, 0.78, "ATAROO", "ATARRO", color=WHITE, turn=rot(x=3))
    m.add(move(plate(roo(1.5), 0.12), at(6.35, 2.72, 3.62, rx=-2)), LIGHT, "Flat", small=True)
    # the raised part with the switches
    body = side(corner([(-2.75, 3.0), (-5.35, 6.35, 0.45), (-7.0, 6.35, 0.6), (-8.15, 3.3)], 4), 16.3, r=0.25)
    m.add(hump(body, 0.95, 3.2, 6.3), BODY, "Smooth")
    lay = at(0, 4.94, -4.15, rx=-37.8)
    def on(o, x=0, y=0, z=0, **k): return move(o, lay @ at(x, y, z, **k))
    m.add(on(plate(rect(15.0, 2.8, 0.25), 0.2, r=0.05), z=0.12), PANEL, "Smooth")
    m.add(on(plate(rect(14.7, 2.5, 0.2), 0.1, holes=[rect(14.44, 2.24, 0.12)]), z=0.24), ORANGE, "Flat")
    m.add(on(plate(rect(6.1, 1.72, 0.35), 0.34, r=0.1, holes=[rect(5.35, 1.1, 0.12)]), y=-0.18, z=0.26), BODY, "Smooth")
    word = lay @ at(0, 0.88, 0.27)
    m.text(*word.translation, 5.6, 0.44, "VIDEO GAME SYSTEM", color=WHITE, turn=rot(x=-37.8))
    # six switches in slots. The first one is the power switch and flips
    power = m.limb("Power", (lay @ V(-6.45, 0, 0.2))[:], "turn x 42 6 hold", turn=rot(x=-37.8))
    def slot(x): return on(plate(rect(0.78, 1.5, 0.38), 0.24, r=0.06, holes=[rect(0.5, 1.2, 0.24)]), x, z=0.24)
    def lever(x): return on(move(lathe([(0, 0), (0.2, 0), (0.27, 1.15), (0.22, 1.3), (0, 1.34)], 14), rot(x=90)), x, 0, 0.12, rx=-20)
    three = (-6.45, -5.0, -3.7)
    m.add(lever(three[0]), LIGHT, "Chrome", limb=power)
    m.add(join([lever(x) for x in three[1:]]), LIGHT, "Chrome")
    m.add(join([slot(x) for x in three]), BODY, "Smooth")
    for when, xs in ((m.real("count"), (3.7, 5.0, 6.45)), (m.fake("count"), (4.1, 6.0))):
        m.add(join([lever(x) for x in xs]), LIGHT, "Chrome", when=when)
        m.add(join([slot(x) for x in xs]), BODY, "Smooth", when=when)
    word = lay @ at(-6.3, -0.93, 0.27); m.text(*word.translation, 1.4, 0.36, "POWER", color=(226, 62, 40), turn=rot(x=-37.8))
    m.add(on(join([box(x, -0.98, 0.235, 0.7, 0.09, 0.05) for x in (-5.0, -3.7)] + [box(x, 0.88, 0.235, 0.7, 0.09, 0.05) for x in (-6.45, -5.0, -3.7)])), ORANGE, "Flat", small=True)
    # the cartridge with our own game: it stands in the slot
    for when, tilt in ((m.real("seams"), 0), (m.fake("seams"), -4.5)):
        put = at(0, 4.35, -4.05, rx=-14) @ rot(z=tilt)
        m.add(move(box(0, 0, 0, 5.0, 4.6, 0.85, r=0.16), put), (44, 44, 50), "Smooth", when=when)
        m.add(move(join([box(x, 0.3, 0, 0.3, 4.1, 1.0, r=0.06) for x in (-2.3, 2.3)]), put), INK, "Smooth", when=when)
        rows = ["y" * 22, "yyyyyyyyyyyyyyywwwyyyy", "yyyyyyyyyyyyyywwwwwyyy", "yyyyyyyyyyyyyyywwwyyyy", "y" * 22, "y" * 22, "y" * 17 + "gg" + "yyy", "y" * 15 + "gyggyyy", "yyyyyyyyyyyygygyggygyy", "yyyyyyyyyyyygyggggygyy", "ooyyyyyyyyygggyygggggy", "o" * 12 + "go" + "ooogg" + "ooo", "o" * 12 + "go" + "ooogg" + "ooo"]
        sheet(m, rows, {"y": (238, 190, 70), "w": (252, 236, 170), "b": (150, 62, 28), "g": (40, 128, 70), "o": (206, 96, 34)}, 4.0, 1.95, put @ at(0, 3.02, 0.5), when=when)
        m.add(move(plate(roo(1.45), 0.08), put @ at(-1.05, 3.05, 0.53, rz=-14)), (140, 58, 28), "Flat", when=when)
        m.add(move(box(0, 4.02, 0.42, 4.0, 0.42, 0.16), put), (196, 44, 30), "Flat", when=when)
        word = put @ at(0, 4.23, 0.54)
        m.text(*word.translation, 3.4, 0.4, "ROO JUMP", color=WHITE, turn=rot(x=-14) @ rot(z=tilt), when=when)
    # the joystick in front of it
    J = at(-6.0, 0, 6.6, ry=10)
    m.add(move(box(0, 0, 0, 5.0, 1.15, 5.0, r=0.35), J), BODY, "Smooth")
    m.add(move(box(0, 1.0, 0, 5.2, 0.95, 5.2, r=0.38), J), (40, 40, 45), "Smooth")
    m.add(move(cyl(0.25, 1.85, 0.25, 4.1, 0.16, r=0.05), J), PANEL, "Smooth")
    m.add(move(join([move(plate([(cos(radians(a)) * r, sin(radians(a)) * r) for r, a in ((1.76, 0), (1.76, 9), (1.76, 18), (1.93, 18), (1.93, 9), (1.93, 0))], 0.08), at(0.25, 2.03, 0.25, rx=-90) @ rot(z=30 * i)) for i in range(12)]), J), ORANGE, "Flat")
    m.add(move(join(cyl(-1.75, 1.9, -1.75, 1.42, 0.2, r=0.06)), J), PANEL, "Smooth")
    m.add(move(cyl(-1.75, 2.0, -1.75, 1.08, 0.36, r=0.12), J), (214, 40, 26), "Gloss")
    m.add(move(move(lathe([(0, 0), (1.6, 0), (1.62, 0.18), (1.42, 0.28), (1.36, 0.3), (1.34, 0.5), (1.12, 0.6), (1.06, 0.62), (1.04, 0.8), (0.85, 0.92), (0, 0.95)], 32), (0.25, 1.98, 0.25)), J), INK, "Smooth")
    stick = m.limb("Stick", (J @ V(0.25, 2.3, 0.25))[:], "turn z 9 5; turn x 5 7")
    m.add(move(move(lathe([(0, 0), (0.62, 0), (0.6, 0.5), (0.5, 0.75), (0.68, 3.75), (0.58, 4.1), (0.3, 4.2), (0, 4.2)], 8), (0.25, 2.35, 0.25)), J), BODY, "Smooth", limb=stick, crease=25)
    # its cable runs around the left side into the socket at the back
    m.add(tube([(-6.4, 0.6, 4.4), (-7.4, 0.35, 4.3), (-8.9, 0.24, 4.0), (-9.6, 0.24, 2.4), (-9.65, 0.24, -1.5), (-9.6, 0.24, -6.2), (-8.6, 0.24, -8.8), (-6.4, 0.4, -9.3), (-4.4, 1.5, -8.9), (-4.0, 1.9, -7.7)], 0.24, 8, soft=5), INK, "Smooth")
    # the back: a plate with two sockets
    m.add(move(plate(rect(10.4, 1.7, 0.15), 0.3, r=0.05), at(0, 2.1, -7.86, rx=12)), PANEL, "Smooth")
    m.text(0, 2.62, -8.1, 9.6, 0.55, "LEFT       POWER       RIGHT", color=ORANGE, turn=rot(x=-12) @ rot(y=180))
    m.add(join(box(-4.0, 1.5, -7.95, 1.7, 0.8, 0.7, r=0.12), box(4.0, 1.5, -7.95, 1.7, 0.8, 0.5, r=0.12)), BODY, "Smooth")
    m.add(cylZ(0, 1.85, -7.95, 0.75, 0.5), LIGHT, "Chrome")


# ------------------------------------------------------------------ NINTOASTER: the gray box with the flap (1985)
TOAST = curve([(-3.5, -3.2), (-3.1, -4.0), (0, -4.1), (3.1, -4.0), (3.5, -3.2), (3.45, 0.6), (4.25, 1.9), (4.0, 3.5), (2.4, 4.2), (0, 3.9), (-2.4, 4.2), (-4.0, 3.5), (-4.25, 1.9), (-3.45, 0.6)], 3, True)
def toast(h, k=1.0): return [(p.x * h / 8.3 * k, p.y * h / 8.3 * k) for p in TOAST]
def toasty(h, d):
    """our sign: a slice of toast with a face, front side at z = d"""
    eye = lambda s: cylZ(s * h * 0.15, h * 0.12, 0, h * 0.12, d * 2, n=10)
    mouth = plate(circle(h * 0.46, 14, 0, h * 0.0, 200, 340) + circle(h * 0.28, 12, 0, h * 0.0, 200, 340)[::-1], d * 2)
    return join(plate(toast(h), d * 2, holes=[toast(h, 0.8)]), eye(-1), eye(1), mouth)
@item("nintoaster", "Nintoaster", "Consoles", "Rare", yaw=20, row=15)
def nintoaster(m):
    LID, LOW, BLACK, RED, BAR = (184, 182, 177), m.tone((117, 113, 109), (109, 112, 119)), (30, 30, 34), (184, 28, 28), (118, 118, 122)
    TOP, MID, X = 7.1, 3.4, 4.95 # top of the lid, border of the two halves, middle of the black band
    # the lower half gets narrower towards the floor
    def ring(y, w, z0, z1): return [(x, y, z) for x, z in ((-w / 2, z1), (w / 2, z1), (w / 2, z0), (-w / 2, z0))]
    m.add(bevel(loft([ring(0.35, 14.0, -8.5, 3.2), ring(2.2, 16.2, -8.95, 3.5), ring(MID, 16.8, -9.0, 3.6)]), 0.14, 2), LOW, "Smooth")
    m.add(join([box(x, 0, z, 1.6, 0.5, 1.3, r=0.12) for x in (-5.4, 5.4) for z in (1.6, -7.2)]), INK, "Smooth")
    # the lid: a room behind the flap, a channel for the ribs
    lid = cut(box(0, MID - 0.02, -2.7, 17.2, TOP - MID + 0.02, 12.7, r=0.22), join(box(-2.1, MID + 0.5, 3.2, 9.9, 4, 4.2), box(X, TOP - 0.4, -2.9, 3.0, 1, 8.0)))
    def inside(p, n):
        if -7.1 < p.x < 2.9 and MID + 0.4 < p.y < TOP - 0.05 and p.z > 1.05 and not (n.z > 0.9 and p.z > 3.5): return (46, 45, 48)
        if abs(p.x - X) < 1.52 and TOP - 0.45 < p.y < TOP - 0.01 and -6.95 < p.z < 1.15: return (84, 83, 86)
        return LID
    m.add(lid, None, "Smooth", paint=inside)
    # the game inside, with its own label
    m.add(box(-2.1, MID + 0.6, 1.6, 7.6, 1.9, 2.0, r=0.12), (150, 148, 146), "Smooth")
    m.add(box(-2.1, MID + 0.82, 2.3, 5.8, 1.46, 0.64), (226, 150, 40), "Flat")
    m.text(-1.4, MID + 1.55, 2.68, 3.4, 0.95, "TOAST", color=(96, 44, 16))
    m.add(move(toasty(1.15, 0.05), (-4.1, MID + 1.55, 2.63)), (110, 52, 18), "Flat")
    # the flap: over the front and over the edge of the lid, it turns at its back edge
    flap = m.limb("Flap", (0, TOP, 1.2), "turn x -58 9 hold")
    f = side(corner([(1.16, TOP + 0.08), (3.76, TOP + 0.08, 0.3), (3.76, MID + 0.28), (3.4, MID + 0.28), (3.4, TOP - 0.3, 0.15), (1.16, TOP - 0.3)], 4), 9.7, r=0.07, seg=2)
    m.add(move(f, (-2.1, 0, 0)), (192, 190, 185), "Smooth", limb=flap)
    m.add(box(-2.1, MID + 0.2, 3.67, 2.6, 0.24, 0.3, r=0.06), LID, "Smooth", limb=flap)
    m.text(-3.55, 5.46, 3.8, 6.2, 1.1, "NINTOASTER", "NINTOATSER", color=RED, limb=flap)
    m.text(-3.55, 4.4, 3.8, 6.2, 0.55, "TOASTED GAMES", color=RED, limb=flap)
    m.add(move(toasty(1.9, 0.05), (1.35, 5.3, 3.79)), RED, "Flat", limb=flap)
    # the black band: front, edge, lid, and the same at the back. Between them the ribs
    m.add(move(side(corner([(3.84, MID - 0.05), (3.84, TOP + 0.1, 0.3), (1.16, TOP + 0.1), (1.16, TOP - 0.3), (3.4, TOP - 0.3), (3.4, MID - 0.05)], 4), 3.0, r=0.06, seg=2), (X, 0, 0)), BLACK, "Smooth")
    m.add(move(side(corner([(-9.2, MID - 0.2), (-9.2, TOP + 0.1, 0.3), (-6.96, TOP + 0.1), (-6.96, TOP - 0.3), (-8.8, TOP - 0.3), (-8.8, MID - 0.2)], 4), 3.0, r=0.06, seg=2), (X, 0, 0)), BLACK, "Smooth")
    m.add(move(side([(3.0, 0.42), (3.42, 0.42), (3.72, 2.2), (3.84, MID - 0.12), (3.2, MID - 0.12)], 3.0, r=0.06, seg=2), (X, 0, 0)), BLACK, "Smooth")
    for when, n in ((m.real("count"), 6), (m.fake("count"), 5)):
        step = 8.0 / n
        m.add(join([box(X, TOP - 0.5, 1.1 - step * (i + 0.5), 2.86, 0.6, step - 0.38, r=0.12, seg=2) for i in range(n)]), LID, "Smooth", when=when)
    # lamp and keys
    KEY, tilt = 2.25, rot(x=6)
    for when, x in ((m.real("seams"), -7.0), (m.fake("seams"), -1.15)):
        lamp = m.limb("Lamp" if x < -5 else "Lamp2", (x, KEY, 3.5), "glow 0.3 3")
        m.add(move(box(0, -0.5, 0, 1.0, 1.0, 0.3, r=0.08), at(x, KEY, 3.5, rx=6)), BLACK, "Smooth", when=when)
        m.add(move(box(0, -0.31, 0, 0.62, 0.62, 0.3, r=0.06), at(x, KEY, 3.6, rx=6)), (206, 24, 18), "Neon", limb=lamp, when=when)
    for x, w in ((-5.3, "POWER"), (-2.9, "RESET")):
        m.add(move(box(0, -0.7, 0, 2.05, 1.4, 0.5, r=0.12), at(x, KEY, 3.55, rx=6)), (150, 148, 150), "Smooth")
        m.text(x, KEY - 0.03, 3.86, 1.75, 0.55, w, color=RED, turn=tilt)
    # the two sockets, one with the plug of the controller
    for x in (4.2, 5.7): m.add(move(plate(corner([(-0.5, -0.8), (0.3, -0.8), (0.52, -0.5), (0.52, 0.5), (0.3, 0.8), (-0.5, 0.8)], 2), 0.24, r=0.06), at(x, 1.9, 3.7, rx=8)), (62, 62, 68), "Smooth")
    m.add(move(join([cylZ(x, y, 0, 0.22, 0.16, n=8) for x in (-0.2, 0.2) for y in (-0.45, 0, 0.45)]), at(5.7, 1.9, 3.84, rx=8)), INK, "Smooth", small=True)
    m.add(move(join(box(0, -0.72, 0.4, 1.0, 1.44, 1.0, r=0.16), box(0, -0.42, 1.1, 0.7, 0.84, 0.7, r=0.14)), at(4.2, 1.9, 3.7, rx=8)), BLACK, "Smooth")
    m.add(tube([(4.2, 1.75, 5.0), (4.2, 1.35, 6.0), (4.0, 0.4, 7.0), (3.1, 0.22, 6.6), (1.6, 0.22, 5.2), (-0.8, 0.22, 4.9), (-1.9, 0.5, 5.2), (-2.3, 0.85, 6.0)], 0.22, 8, soft=6), INK, "Smooth")
    # the controller, a little raised at the back
    C = at(-2.7, 1.0, 7.5, ry=8) @ rot(x=11)
    m.add(move(box(0, -0.6, 0, 9.4, 1.2, 4.3, r=0.16), C), LID, "Smooth")
    def lie(o, x=0, z=0, y=0.6): return move(o, C @ at(x, y, z, rx=-90)) # drawn upright, then laid on the controller
    m.add(lie(plate(rect(8.7, 3.2, 0.12), 0.14, r=0.03), 0, 0.12, 0.62), BLACK, "Smooth")
    cross = [(-0.4, -1.1), (0.4, -1.1), (0.4, -0.4), (1.1, -0.4), (1.1, 0.4), (0.4, 0.4), (0.4, 1.1), (-0.4, 1.1), (-0.4, 0.4), (-1.1, 0.4), (-1.1, -0.4), (-0.4, -0.4)]
    m.add(lie(plate([(x * 1.18, y * 1.18) for x, y in cross], 0.12, r=0.03), -2.95, 0.2, 0.7), LID, "Smooth")
    m.add(lie(plate(cross, 0.3, r=0.07), -2.95, 0.2, 0.8), INK, "Smooth")
    m.add(lie(cylZ(0, 0, 0, 0.5, 0.06), -2.95, 0.2, 0.95), (70, 70, 76), "Smooth", small=True)
    m.add(lie(join([plate(rect(2.5, 0.36, 0.1, cy=y), 0.1) for y in (1.2, 0.72, 0.24, -1.35)]), -0.15, 0.12, 0.72), BAR, "Smooth")
    m.add(lie(plate(rect(2.5, 0.85, 0.15), 0.12, r=0.03), -0.15, 0.72, 0.72), LID, "Smooth")
    m.add(lie(join([plate(rect(0.75, 0.36, 0.17, cx=x), 0.2, r=0.05) for x in (-0.55, 0.55)]), -0.15, 0.72, 0.8), INK, "Smooth")
    m.add(lie(join([plate(rect(1.35, 1.35, 0.12, cx=x), 0.12, r=0.03) for x in (2.0, 3.5)]), 0, 0.72, 0.72), LID, "Smooth")
    press = m.limb("A", (C @ V(3.5, 0.8, 0.72))[:], "slide y -0.14 3 pulse", turn=rot(y=8) @ rot(x=11))
    dome = lambda x: move(cyl(0, 0, 0, 1.05, 0.42, r=0.14), C @ at(x, 0.72, 0.72))
    m.add(dome(2.0), (200, 28, 24), "Gloss"); m.add(dome(3.5), (200, 28, 24), "Gloss", limb=press)
    m.add(lie(toasty(1.15, 0.04), 2.75, -0.75, 0.71), RED, "Flat")
    m.add(move(box(0, 0, 0, 6.5, 0.8, 0.9, r=0.1), at(-2.5, 0, 6.1, ry=8)), INK, "Smooth")
    # right side: the picture and sound plugs. Back: vents and the power socket
    S = at(7.78, 1.62, 0.4, rz=-29)
    m.add(move(plate(rect(3.4, 1.5, 0.2), 0.3, r=0.06), S @ rot(y=90)), BLACK, "Smooth")
    for z, c in ((-0.8, (222, 178, 40)), (0.8, (200, 28, 24))):
        m.add(move(cylX(0.25, 0, z, 0.86, 0.3, r=0.05), S), c, "Gloss"); m.add(move(cylX(0.4, 0, z, 0.4, 0.3, n=10), S), LIGHT, "Chrome")
    m.add(join([box(-5.6 + 1.1 * i, 4.3, -9.08, 0.55, 1.9, 0.16, r=0.05) for i in range(8)]), BAR, "Smooth")
    m.add(box(-4.6, 1.3, -8.95, 3.6, 1.4, 0.4, r=0.1), BLACK, "Smooth")
    m.add(cylZ(-5.4, 2.0, -9.1, 0.8, 0.4), STEEL, "Chrome"); m.add(cylZ(-3.9, 2.0, -9.1, 0.8, 0.4), (222, 178, 40), "Gloss")


# ------------------------------------------------------------------ MUNCHY CABINET: yellow arcade machine (1980), with our own creatures
import rof
if not hasattr(rof, "_dress"): # the Blender pictures show only the first picture of a film, or all of them would lie on top of each other
    rof._dress = rof.dress
    def _dress_first(m, *a, **k):
        def later(l):
            while l:
                w = [q.split() for q in l["idle"].split(";")]
                if any(q[0] == "frame" and int(q[1]) > 1 for q in w if q): return True
                l = l["up"]
            return False
        parts, texts = m.parts, m.texts
        m.parts, m.texts = [p for p in parts if not later(p["limb"])], [t for t in texts if not later(t["limb"])]
        try: return rof._dress(m, *a, **k)
        finally: m.parts, m.texts = parts, texts
    rof.dress = _dress_first
GREEN, LEAF, CUBES = (76, 176, 48), (30, 104, 42), [(224, 92, 30), (208, 60, 130), (52, 142, 214), (142, 84, 206)]
def pie(d, gap, n=30):
    """a round body with an open mouth to the right, gap = half the angle of the mouth"""
    return [(cos(radians(gap + (360 - 2 * gap) * k / n)) * d / 2, sin(radians(gap + (360 - 2 * gap) * k / n)) * d / 2) for k in range(n + 1)] + [(-0.06 * d, 0)]
def munchy(m, M, d, gap=32, limb=None, mat="Flat", rim=True, lift=0.05, when=None):
    """our creature: a green ball with one tooth and a leaf on its head. Lies on the plane of M, looks to the right"""
    def put(o, z): return move(o, M @ at(0, 0, z))
    a = radians(gap)
    if rim: m.add(put(join(plate(circle(d * 1.12, 30), lift * 2), plate(curve([(-0.03 * d, 0.45 * d), (0.02 * d, 0.68 * d), (0.32 * d, 0.79 * d), (0.27 * d, 0.55 * d), (0.08 * d, 0.45 * d)], 4, True), lift * 2)), 0), INK, mat, limb=limb, when=when)
    m.add(put(plate(pie(d, gap), lift * 2), lift), GREEN, mat, limb=limb, when=when)
    m.add(put(plate(curve([(0.02 * d, 0.47 * d), (0.06 * d, 0.63 * d), (0.27 * d, 0.73 * d), (0.23 * d, 0.57 * d), (0.08 * d, 0.47 * d)], 3, True), lift * 2), lift * 1.6), LEAF, mat, limb=limb, when=when)
    tooth = [(0.27 * d, 0.27 * d * math.tan(a)), (0.27 * d, 0.27 * d * math.tan(a) - 0.17 * d), (0.40 * d, 0.40 * d * math.tan(a) - 0.21 * d), (0.40 * d, 0.40 * d * math.tan(a))]
    m.add(put(join(plate(tooth, lift * 2), plate(oval(0.2 * d, 0.24 * d, 16, 0.04 * d, 0.27 * d), lift * 2)), lift * 2), WHITE, mat, limb=limb, when=when)
    m.add(put(plate(circle(0.11 * d, 12, 0.08 * d, 0.26 * d), lift * 2), lift * 3), INK, mat, limb=limb, when=when)
def cube(m, M, d, color, limb=None, mat="Flat", rim=True, lift=0.05, when=None):
    """what it chases: a cube with worried eyes and two feet"""
    def put(o, z): return move(o, M @ at(0, 0, z))
    if rim: m.add(put(plate(rect(d * 1.16, d * 1.16, 0.2 * d, 3), lift * 2), 0), INK, mat, limb=limb, when=when)
    m.add(put(join(plate(rect(d, d * 0.86, 0.16 * d, 3, 0, 0.07 * d), lift * 2), plate(rect(0.3 * d, 0.3 * d, 0, 1, -0.24 * d, -0.35 * d), lift * 1.9), plate(rect(0.3 * d, 0.3 * d, 0, 1, 0.24 * d, -0.35 * d), lift * 1.9)), lift), color, mat, limb=limb, when=when)
    m.add(put(join([plate(oval(0.27 * d, 0.34 * d, 12, x * d, 0.14 * d), lift * 2) for x in (-0.18, 0.2)]), lift * 2), WHITE, mat, limb=limb, when=when)
    m.add(put(join([plate(circle(0.13 * d, 8, x * d, 0.12 * d), lift * 2) for x in (-0.23, 0.15)]), lift * 3), INK, mat, limb=limb, when=when)
@item("munchyman", "Munchy Cabinet", "Consoles", "Epic", yaw=24, row=16)
def munchyman(m):
    YELLOW, BLACK, EDGE, BLUE = (224, 162, 34), (26, 26, 30), m.tone((218, 86, 26), (212, 64, 28)), (22, 34, 112)
    # the side walls with their soft S line and the rubber edge around them
    def wall(k): # k = how far the edge stands out
        f = curve([(4.9, 0.3), (5.15, 5), (5.5, 9.4), (5.6, 10.7), (4.95, 12.1), (3.75, 14.0), (3.2, 16.0), (3.3, 17.8), (3.8, 19.4)], 5)
        pts = [(p.x, p.y) for p in f] + corner([(3.95, 20.0), (3.6, 20.7, 0.4), (-4.9, 20.7, 0.7), (-5.4, 0.3)], 4)[1:]
        return plate([(-z, y) for z, y in pts], k, r=0.05, seg=1)
    out, pot = [], Pot(m)
    for s in (-1, 1):
        m.add(move(wall(0.62), at(s * 4.75, 0, 0, ry=90)), YELLOW, "Paint")
        rim = []
        f = curve([(4.9, 0.3), (5.15, 5), (5.5, 9.4), (5.6, 10.7), (4.95, 12.1), (3.75, 14.0), (3.2, 16.0), (3.3, 17.8), (3.8, 19.4)], 5)
        line = [(p.x, p.y) for p in f] + corner([(3.95, 20.0), (3.6, 20.7, 0.4), (-4.9, 20.7, 0.7), (-5.4, 0.3)], 4)[1:]
        n = len(line); P = [Vector(p) for p in line]; N = []
        for i in range(n):
            t = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); N.append(Vector((t.y, -t.x)))
        rings = [[(s * 4.75 + x, p.y + q.y * e, p.x + q.x * e) for x, e in ((-0.36, -0.12), (-0.36, 0.14), (-0.2, 0.26), (0.2, 0.26), (0.36, 0.14), (0.36, -0.12))] for p, q in zip(P, N)]
        out.append(loft(rings))
    m.add(join(out), EDGE, "Gloss")
    # the body between them: yellow below, black above
    m.add(side([(4.55, 0.7), (5.05, 9.9), (-4.9, 9.9), (-4.9, 0.7)], 9.0), YELLOW, "Paint")
    m.add(box(0, 0, -0.25, 9.6, 0.9, 9.5, r=0.1), BLACK, "Smooth")
    m.add(side([(5.2, 9.75), (5.2, 10.85), (2.55, 12.3), (0.35, 17.75), (2.85, 18.0), (3.1, 20.25), (-4.95, 20.25), (-4.95, 9.75)], 9.0), BLACK, "Smooth")
    # the sign: it shines
    tilt = -math.degrees(atan2(0.25, 2.25)); S = at(0, 19.12, 3.0, rx=-tilt)
    lit = m.limb("Marquee", (0, 19.1, 3.0), "glow 0.7 4")
    m.add(move(plate(rect(8.9, 1.9), 0.2), S), BLUE, "Neon", limb=lit)
    m.add(move(join(box(0, 0.93, 0.06, 9.0, 0.2, 0.34, r=0.04), box(0, -1.13, 0.06, 9.0, 0.2, 0.34, r=0.04)), S), LIGHT, "Chrome")
    munchy(pot, S @ at(-3.35, -0.1, 0.12), 1.3, 34)
    cube(pot, S @ at(3.6, -0.05, 0.12), 1.0, CUBES[0])
    m.text(*(S @ V(0.35, -0.02, 0.16)), 5.1, 1.55, "MUNCHY", "MUNCYH", color=(250, 206, 40), stroke=(160, 30, 24), turn=rot(x=-tilt))
    # the screen: our own maze. Munchy runs behind two cubes, a film of six pictures
    T = at(0, 14.95, 1.52, rx=-22)
    m.add(move(plate(rect(8.8, 6.0, 0.1), 0.24, holes=[rect(6.5, 5.5, 0.25)]), T @ at(0, 0.05, 0.1)), (40, 40, 46), "Smooth")
    m.add(move(plate(rect(6.6, 5.6), 0.1), T @ at(0, 0.05, 0.0)), (12, 13, 24), "Flat")
    u = 0.186
    def line(x0, y0, x1, y1): return box((x0 + x1) / 2 * u, min(y0, y1) * u - 0.05, 0.08, (abs(x1 - x0) + 0.8) * u, (abs(y1 - y0) + 0.8) * u, 0.08)
    def frame(x0, y0, x1, y1): return [line(x0, y0, x1, y0), line(x0, y1, x1, y1), line(x0, y0 + 1, x0, y1 - 1), line(x1, y0 + 1, x1, y1 - 1)]
    walls = frame(-16, -13, 16, 11)
    for s in (-1, 1): walls += frame(*sorted((s * 11, s * 6))[:1], 3.6, sorted((s * 11, s * 6))[1], 6.4) + frame(sorted((s * 11, s * 6))[0], -8, sorted((s * 11, s * 6))[1], -5) + [line(s * 11, -1, s * 8, -1)]
    walls += [line(0, 4, 0, 10), line(0, -12, 0, -8), line(-4, 0.6, 4, 0.6), line(-4, -1.6, 4, -1.6)]
    m.add(move(join(walls), T), (26, 52, 170), "Neon")
    dots = [(x, y) for y in (8.5, 2.1, -10.5) for x in range(-14, 15, 4) if abs(x) > 1] + [(x, y) for x in (-13.5, 13.5) for y in (5, -1, -4.5, -7.5)]
    m.add(move(join([box(x * u, y * u - 0.07, 0.07, 0.14, 0.14, 0.08) for x, y in dots]), T), (240, 206, 150), "Flat", small=True)
    for i in range(6):
        film = m.limb(f"Film{i + 1}", (T @ V(0, 0, 0))[:], f"frame {i + 1} 6 2.7", turn=rot(x=-22))
        x = (-12 + i * 4.8) * u
        munchy(pot, T @ at(x, -3.3 * u, 0.1), 0.74, 36 if i % 2 == 0 else 12, limb=film, rim=False, lift=0.03)
        for k in (1, 2):
            x2 = x + 5.6 * k * u
            if x2 < 14.5 * u: cube(pot, T @ at(x2, -3.3 * u, 0.1), 0.6, CUBES[k], limb=film, rim=False, lift=0.03)
    m.text(*(T @ V(0, 2.42, 0.1)), 3.6, 0.42, "HI  98760", color=WHITE, turn=rot(x=-22))
    # the control panel: one stick with a red ball, two start buttons
    C = at(0, 11.62, 3.84, rx=-61.3)
    m.add(move(plate(rect(8.7, 2.8, 0.15), 0.16, r=0.04), C), (38, 38, 44), "Smooth")
    m.add(move(join([box(x, y - 0.08, 0.05, 0.16, 0.16, 0.12) for x, y in [(-3.9 + 0.52 * i, 1.15) for i in range(16)] + [(-3.9 + 0.52 * i, -1.15) for i in range(16)]]), C), (240, 190, 60), "Flat", small=True)
    munchy(pot, C @ at(-2.7, -0.1, 0.1), 1.2, 34)
    m.add(move(cylZ(0, 0, 0.14, 1.7, 0.2, r=0.06), C), BLACK, "Smooth")
    stick = m.limb("Stick", (C @ V(0, 0, 0.2))[:], "turn z 11 3.1; turn x 9 4.3")
    j = at(*(C @ V(0, 0, 0.1))[:], rx=8)
    m.add(move(cyl(0, 0, 0, 0.34, 1.6, n=12), j), LIGHT, "Chrome", limb=stick)
    m.add(move(ball(0, 1.75, 0, 1.15), j), (206, 24, 22), "Gloss", limb=stick)
    for x in (2.1, 3.3):
        m.add(move(cylZ(x, -0.1, 0.12, 0.95, 0.2, r=0.05), C), BLACK, "Smooth")
        m.add(move(cylZ(x, -0.1, 0.24, 0.66, 0.3, r=0.1), C), WHITE, "Gloss")
    # the coin door
    lean = 3.1
    for when, turn in ((m.real("seams"), 0), (m.fake("seams"), 2.8)):
        D = at(0, 7.3, 4.92, rx=lean) @ rot(z=turn)
        m.add(move(plate(rect(5.2, 3.9, 0.4), 0.3, r=0.08), D), BLACK, "Smooth", when=when)
        m.add(move(plate(rect(4.5, 3.2, 0.2), 0.2, r=0.06), D @ at(z=0.12)), (44, 44, 50), "Smooth", when=when)
        m.add(move(join([box(x, 0.45, 0.22, 0.95, 0.85, 0.2, r=0.05) for x in (-1.1, 1.1)]), D), (206, 206, 200), "Smooth", when=when)
        m.add(move(join([box(x, 0.56, 0.3, 0.12, 0.6, 0.1) for x in (-1.1, 1.1)] + [box(x, -1.4, 0.2, 0.85, 0.65, 0.14, r=0.03) for x in (-1.1, 1.1)]), D), INK, "Smooth", when=when)
        m.add(move(join([cylZ(x, -0.25, 0.3, 0.5, 0.3, r=0.06) for x in (-1.1, 1.1)] + [cylZ(0, -0.95, 0.3, 0.62, 0.3, r=0.06)]), D), LIGHT, "Chrome", when=when)
        m.add(move(join([box(x, 0.65, 0.22, 0.34, 0.42, 0.18, r=0.03) for x in (-1.95, 1.95)]), D), (200, 40, 20), "Neon", when=when)
    # below it: Munchy and the cubes it chases
    F = at(0, 3.0, 4.72, rx=lean)
    for when, n in ((m.real("count"), 4), (m.fake("count"), 3)):
        for i in range(n): cube(pot, F @ at(-0.55 + (1.38 if n == 4 else 1.65) * i, -0.1, 0.02), 1.08, CUBES[i], when=when)
    munchy(pot, F @ at(-2.75, -0.05, 0.04), 2.3, 32)
    # the pictures on the side walls
    for s in (-1, 1):
        W = at(s * 5.06, 9.0, -0.4, ry=90 * s) @ Matrix.Diagonal((-s, 1, 1, 1)) # both look to the front
        munchy(pot, W @ at(0.9, 0, 0.03), 5.6, 32, mat="Smooth", lift=0.06)
        m.add(move(join([plate([(-1.4 - 0.3 * k, y - 0.32), (-1.4 - 0.3 * k, y + 0.32), (-4.6 + 0.5 * k, y + 0.12), (-4.6 + 0.5 * k, y - 0.12)], 0.08) for k, y in enumerate((1.6, 0.4, -0.8, -2.0))]), W), (222, 88, 24), "Smooth")
        cube(pot, W @ at(1.6, -5.6, 0.03), 2.5, CUBES[2], mat="Smooth", lift=0.06)
        cube(pot, W @ at(-1.9, -5.6, 0.03), 2.5, CUBES[1], mat="Smooth", lift=0.06)
    pot.__exit__(None)
    # the back: a door with slots for the warm air
    m.add(box(0, 2.2, -4.95, 7.2, 14.6, 0.3, r=0.08), BLACK, "Smooth")
    m.add(join([box(0, 13.0 + 0.75 * i, -5.1, 4.6, 0.36, 0.2, r=0.05) for i in range(4)]), (70, 70, 76), "Smooth")
    m.add(cylZ(2.7, 9.2, -5.15, 0.9, 0.4, r=0.08), LIGHT, "Chrome")
    m.add(box(0, 5.4, -5.1, 4.4, 1.7, 0.14, r=0.04), YELLOW, "Smooth")
    m.text(0, 6.25, -5.2, 3.9, 1.1, "NO. 1980", color=INK, turn=rot(y=180))


# ------------------------------------------------------------------ SUPER PLAY PROTOTYPE: cartridges and discs in one box (1991)
@item("superplay", "Super Play Prototype", "Consoles", "Legendary", yaw=22, row=15)
def superplay(m):
    SHELL, OLD, DRAWER, CART, KEY = (186, 181, 166), m.tone((196, 168, 88), (200, 178, 112)), (98, 94, 86), (126, 124, 130), (176, 156, 84)
    pot = Pot(m)
    # the shell: one box with a lip over the yellowed front, a deep room for the disc
    body = side([(-8.4, 0.35), (3.9, 0.35), (3.9, 2.8), (4.3, 2.8), (4.3, 5.1), (-8.4, 5.1)], 14.2, r=0.2)
    body = cut(cut(body, box(0.5, 3.2, 4.2, 12.2, 1.25, 0.8)), box(0.65, 3.2, 1.0, 9.3, 1.25, 7.2))
    m.add(body, None, "Smooth", paint=lambda p, n: (40, 39, 40) if 3.15 < p.y < 4.5 and abs(p.x - 0.5) < 6.15 and p.z < 4.25 and p.z > -2.7 and not (n.y > 0.9 and p.y > 5) else SHELL)
    m.add(join([box(x, 0, z, 1.7, 0.45, 1.4, r=0.12) for x in (-5.4, 5.4) for z in (2.4, -6.8)]), INK, "Smooth")
    m.add(side([(3.6, 0.55), (4.02, 0.55), (4.12, 2.72), (3.6, 2.72)], 13.8, r=0.06), OLD, "Smooth")
    m.add(move(plate(rect(9.4, 1.75, 0.6, cx=0), 0.2, r=0.06), at(0.6, 1.62, 4.1, rx=-2)), OLD, "Smooth")
    # window with a green lamp, drawer, olive key
    m.add(box(-4.9, 3.26, 4.0, 1.3, 1.13, 0.44, r=0.06), (58, 56, 54), "Smooth")
    lamp = m.limb("Lamp", (-4.75, 3.9, 4.2), "glow 0.35 2.4")
    m.add(box(-4.75, 3.72, 4.18, 0.55, 0.26, 0.16, r=0.04), (40, 176, 40), "Neon", limb=lamp)
    m.add(box(5.95, 3.26, 4.05, 1.15, 1.13, 0.5, r=0.1), (138, 124, 74), "Smooth")
    drawer = m.limb("Drawer", (0.65, 3.4, 4.1), "slide z 3.5 9 hold")
    m.add(box(0.65, 3.27, 4.06, 9.1, 1.1, 0.42, r=0.07), DRAWER, "Smooth", limb=drawer)
    m.add(box(0.65, 3.3, 1.3, 8.4, 0.24, 5.4, r=0.05), (70, 68, 66), "Smooth", limb=drawer)
    def shine(p, n): # the colors of the rainbow in the disc
        a = degrees(atan2(p.z - 1.45, p.x - 0.65)) % 180
        return (206, 210, 218) if a < 24 or 80 < a < 104 or a > 160 else (158, 186, 214) if a < 52 else (196, 170, 206) if a < 80 else (176, 206, 176) if a < 132 else (178, 182, 192)
    m.add(move(plate(circle(4.9, 30), 0.12, holes=[circle(0.75, 30)]), at(0.65, 3.62, 1.45, rx=-90)), None, "Glossy", limb=drawer, paint=shine)
    m.add(cyl(0.65, 3.5, 1.45, 0.7, 0.3, r=0.06), INK, "Smooth", limb=drawer)
    m.text(0.65, 3.83, 4.31, 6.2, 0.9, "SUPER PLAY", "SUPPER PLAY", color=(232, 226, 206), limb=drawer)
    # front below: power slider, sound plug, two sockets
    m.add(box(-6.15, 3.3, 4.32, 1.0, 0.75, 0.3, r=0.08), KEY, "Smooth")
    m.add(cylZ(-5.9, 1.75, 4.1, 0.55, 0.24, r=0.05), INK, "Smooth"); m.add(box(-4.85, 1.5, 4.1, 0.85, 0.42, 0.2, r=0.05), (112, 104, 78), "Smooth")
    def socket(x, y): return move(join(plate(rect(3.0, 1.15, 0.42), 0.3, r=0.08), plate(rect(2.6, 0.8, 0.3), 0.36, r=0.04)), at(x, y, 4.16, rx=-2))
    m.add(socket(-1.5, 1.62), INK, "Smooth")
    for when, y in ((m.real("seams"), 1.62), (m.fake("seams"), 1.98)):
        m.add(socket(2.6, y), INK, "Smooth", when=when)
        m.add(join([cylZ(2.6 + dx, y, 4.36, 0.24, 0.1, n=8) for dx in (-0.95, -0.6, -0.25, 0.25, 0.6, 0.95)]), (150, 146, 130), "Chrome", when=when, small=True)
    m.add(join(box(-1.5, 1.06, 4.8, 2.7, 1.1, 1.1, r=0.3), box(-1.5, 1.24, 5.4, 1.0, 0.74, 0.6, r=0.16)), INK, "Smooth")
    m.add(tube([(-1.5, 1.6, 5.7), (-1.4, 1.4, 6.4), (-0.4, 0.5, 7.0), (1.2, 0.22, 6.6), (1.6, 0.22, 5.5), (0.2, 0.22, 5.0), (-2.4, 0.25, 5.2), (-3.4, 0.55, 5.9), (-3.6, 0.75, 6.4)], 0.22, 8, soft=6), INK, "Smooth")
    # the top: two flat round buttons, the display, the keys
    T = at(0, 5.1, 0, rx=-90) # x to the right, y to the back, z up
    def top(o, x, z, y=0): return move(o, T @ at(x, -z, y))
    m.add(top(plate(circle(2.7, 36), 0.24, r=0.06), -4.6, 1.8, 0.05), (150, 146, 134), "Smooth"); m.add(top(cylZ(0, 0, 0, 2.3, 0.3, r=0.1), -4.6, 1.8, 0.12), (170, 165, 150), "Smooth")
    m.add(top(plate(circle(1.7, 30), 0.24, r=0.06), -1.9, 2.2, 0.05), (150, 146, 134), "Smooth"); m.add(top(cylZ(0, 0, 0, 1.36, 0.3, r=0.1), -1.9, 2.2, 0.12), (170, 165, 150), "Smooth")
    m.add(top(plate(rect(4.3, 1.7, 0.2), 0.2, r=0.06), 3.8, -1.1, 0.05), (24, 28, 46), "Smooth")
    m.add(top(plate(rect(3.7, 1.15, 0.1), 0.1), 3.8, -1.1, 0.14), (26, 70, 118), "Glossy")
    for i in range(3):
        f = m.limb(f"Track{i + 1}", (3.8, 5.3, -1.1), f"frame {i + 1} 3 4.5")
        m.text(3.8, 5.33, -1.1, 3.1, 0.95, f"DISC 0{i + 1}", color=(150, 226, 240), turn=rot(x=-90), limb=f)
    m.add(top(plate(rect(4.3, 3.0, 0.2), 0.16, r=0.05), 3.8, 1.75, 0.04), (66, 62, 56), "Smooth")
    for when, n in ((m.real("count"), 6), (m.fake("count"), 5)):
        m.add(top(join([box((i % 2) * 2.05 - 1.02, -(i // 2) * 0.94 - 0.3, 0, 1.75, 0.6, 0.5, r=0.1) for i in range(n)]), 3.8, 0.81, 0.12), KEY, "Smooth", when=when)
    m.text(3.8, 5.16, -2.75, 3.6, 0.72, "NO. 001", color=(150, 44, 62), turn=rot(x=-90))
    # the cartridge with its own game in the raised plate
    m.add(box(0.2, 4.9, -6.0, 10.4, 0.62, 3.4, r=0.2), SHELL, "Smooth")
    P = at(0.2, 0, -5.9)
    m.add(move(box(0, 5.3, 0, 7.8, 3.6, 1.2, r=0.22), P), CART, "Smooth")
    m.add(move(join([box(x, 6.0 + 0.52 * i, 0, 0.5, 0.28, 1.36, r=0.06, seg=1) for x in (-3.72, 3.72) for i in range(5)]), P), (98, 96, 104), "Smooth")
    L = P @ at(0, 7.2, 0.62)
    m.add(move(plate(rect(6.1, 2.3, 0.25), 0.14, r=0.03), L), (24, 22, 48), "Flat")
    pot.add(move(join([plate(star(4, 0.17 * k, 0.05 * k), 0.06) and move(plate(star(4, 0.17 * k, 0.05 * k), 0.06), (x, y, 0.08)) for x, y, k in ((-2.7, 0.75, 1.4), (-1.6, 0.9, 0.9), (2.6, 0.9, 1.1), (2.75, -0.2, 1.5), (-2.75, -0.1, 0.9), (0.2, 0.85, 1.0))]), L), (250, 224, 130))
    slug = curve([(0.55, -0.8), (2.35, -0.8), (2.75, -0.55), (2.5, -0.35), (2.3, 0.2), (2.2, 0.75), (2.0, 0.75), (1.95, 0.25), (1.75, 0.72), (1.56, 0.68), (1.65, 0.1), (1.5, -0.35), (0.9, -0.5)], 4, True)
    pot.add(move(plate(slug, 0.08), L @ at(0, 0, 0.09)), (236, 170, 60))
    pot.add(move(plate(circle(1.35, 26), 0.08), L @ at(0.85, 0.05, 0.13)), (226, 74, 92))
    pot.add(move(plate(circle(0.95, 22), 0.08), L @ at(0.9, 0.0, 0.17)), (250, 150, 120)); pot.add(move(plate(circle(0.5, 16), 0.08), L @ at(0.95, -0.03, 0.21)), (226, 74, 92))
    m.text(*(L @ V(-1.45, -0.1, 0.13)), 2.7, 1.7, "STAR\nSNAIL", color=(250, 206, 60), stroke=(170, 36, 60))
    # the controller: a dog bone with our own button colors
    C = at(-3.9, 0.69, 7.9, ry=10) @ rot(x=7)
    bone = [(2.75 + cos(radians(a)) * 1.9, sin(radians(a)) * 1.9) for a in range(-126, 127, 9)] + [(-2.75 + cos(radians(a)) * 1.9, sin(radians(a)) * 1.9) for a in range(54, 307, 9)]
    def lie(o, x=0, z=0, y=0.0): return move(o, C @ at(x, y, z, rx=-90))
    m.add(lie(plate(bone, 0.98, r=0.3, seg=3)), (178, 175, 172), "Smooth")
    m.add(lie(join(cylZ(2.75, 0, 0.5, 3.0, 0.14, r=0.05), cylZ(-2.75, 0, 0.5, 2.6, 0.14, r=0.05))), (142, 140, 142), "Smooth")
    m.add(move(join([box(x, -0.3, -1.72, 2.3, 0.6, 0.6, r=0.2) for x in (-2.75, 2.75)]), C), (142, 140, 142), "Smooth")
    cross = [(-0.32, -0.92), (0.32, -0.92), (0.32, -0.32), (0.92, -0.32), (0.92, 0.32), (0.32, 0.32), (0.32, 0.92), (-0.32, 0.92), (-0.32, 0.32), (-0.92, 0.32), (-0.92, -0.32), (-0.32, -0.32)]
    m.add(lie(plate(cross, 0.34, r=0.08), -2.75, 0, 0.7), (46, 46, 52), "Smooth")
    m.add(lie(join([move(plate(rect(0.85, 0.32, 0.15), 0.24, r=0.06), at(x, 0, 0, rz=38)) for x in (-0.5, 0.5)]), 0, 0.15, 0.56), (46, 46, 52), "Smooth")
    for x, y, c in ((0, 0.92, (214, 104, 26)), (0.92, 0, (196, 40, 104)), (0, -0.92, (120, 168, 36)), (-0.92, 0, (22, 140, 146))):
        m.add(lie(cylZ(0, 0, 0, 0.86, 0.34, r=0.12), 2.75 + x, -y, 0.68), c, "Gloss")
    # the back: three plugs for picture and sound, the power socket
    m.add(box(-1.2, 1.5, -8.4, 5.4, 1.6, 0.4, r=0.1), INK, "Smooth")
    for x, c in ((-2.9, (222, 178, 40)), (-1.3, WHITE), (0.3, (200, 28, 24))):
        m.add(cylZ(x, 2.3, -8.65, 0.95, 0.3, r=0.05), c, "Gloss"); m.add(cylZ(x, 2.3, -8.8, 0.44, 0.3, n=10), LIGHT, "Chrome")
    m.add(box(4.6, 1.6, -8.4, 1.8, 1.4, 0.36, r=0.1), INK, "Smooth"); m.add(cylZ(4.6, 2.3, -8.6, 0.7, 0.3), STEEL, "Chrome")
    pot.__exit__(None)
