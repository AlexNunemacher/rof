"""Trains. Photos: References/Item Photos/<Name>. All of them stand on a short piece of track, nose to -x.
yaw is above 0: the kit turns the item by it, so one looks at its nose from the left"""
from rof import *

RED, BLACK, YELLOW = (176, 20, 26), (24, 26, 33), (236, 178, 48)
STEEL, LIGHT, DARK, GOLD = (142, 147, 156), (172, 177, 185), (104, 109, 120), (222, 158, 52)


# ------------------------------------------------------------------ what all trains need
def sector(r1, r2, a, half1, half2, n=3, n1=2):
    """outline: the gap between two spokes. r1, r2 = inside and outside, a = its middle in degrees, half1, half2 = half its width in units"""
    a = radians(a)
    b1, b2 = min(half1 / r1, 1.4), half2 / r2
    pts = [(cos(a - b1 + 2 * b1 * k / n1) * r1, sin(a - b1 + 2 * b1 * k / n1) * r1) for k in range(n1 + 1)]
    return pts + [(cos(a + b2 - 2 * b2 * k / n) * r2, sin(a + b2 - 2 * b2 * k / n) * r2) for k in range(n + 1)]
def wheel(d, spokes, w=0.7, rim=0.45, hub=0.7, spoke=0.32, flange=0.28, n=32, r=0.07):
    """a spoked railway wheel around 0, 0, 0, its outer face at z = w / 2. The flange is behind. d = where it stands on the rail"""
    r1, r2 = hub, d / 2 - rim
    gaps = [sector(r1, r2, 360 / spokes * (i + 0.5), max(pi * r1 / spokes - spoke / 2, 0.03), pi * r2 / spokes - spoke / 2) for i in range(spokes)]
    disk = plate(circle(d, n), w, r=r, seg=1, holes=gaps)
    ring = plate(circle(d + flange * 2, n), 0.22, holes=[circle(d - rim * 2 + 0.1, n)])
    return join(disk, move(ring, (0, 0, -w / 2 - 0.05)))
def along(outline, x0, x1, r=0, seg=2):
    """a cross section [(z, y), ...] pulled along x"""
    return move(plate([(-z, y) for z, y in outline], abs(x1 - x0), r=r, seg=seg), at((x0 + x1) / 2, 0, 0, ry=90))
def band(x0, x1, y, r, t, n=56, a0=None, a1=None):
    """a ring around a boiler: r = inner radius, t = thickness"""
    if a0 is None: return move(lathe([(r, x0), (r + t, x0), (r + t, x1), (r, x1)], n, close=True), at(0, y, 0, rz=-90))
    k = max(int((a1 - a0) / 360 * n), 4)
    arc = [(cos(radians(a0 + (a1 - a0) * i / k)), sin(radians(a0 + (a1 - a0) * i / k))) for i in range(k + 1)]
    return along([(z * (r + t), y + q * (r + t)) for z, q in arc] + [(z * r, y + q * r) for z, q in reversed(arc)], x0, x1)


def tidy(m):
    """joins all objects with the same color and material that move together"""
    groups, out = {}, []
    for p in m.parts:
        c = p["color"]
        k = (id(c) if isinstance(c, Tone) else tuple(c), p["mat"], id(p["limb"]), p["t"], p["when"], p["crease"], p["small"], p["letters"])
        if p["paint"]: out.append(p); continue
        if k not in groups: groups[k] = dict(p, o=[p["o"]]); out.append(groups[k])
        else: groups[k]["o"].append(p["o"])
    for p in out:
        if isinstance(p["o"], list): p["o"] = join(p["o"]) if len(p["o"]) > 1 else p["o"][0]
    m.parts = out


# TINNY EXPRESS: a wind-up tin toy of the 1930s
@item("tinnyexpress", "Tinny Express", "Trains", "Common", yaw=32, row=18)
def tinny(m):
    RED, DARK, BRASS = (156, 18, 24), (84, 88, 98), (206, 138, 36) # the photo shows a deep red, and the game makes everything brighter
    # the track: hollow tin rails on three pressed sleepers
    for s in (-1, 1):
        m.add(join(along([(s * 3.4 - 0.65, 0.5), (s * 3.4 + 0.65, 0.5), (s * 3.4 + 0.65, 0.66), (s * 3.4 + 0.14, 0.78), (s * 3.4 - 0.14, 0.78), (s * 3.4 - 0.65, 0.66)], -12, 12), cylX(0, 0.98, s * 3.4, 0.6, 24, 14, r=0.08)), LIGHT, "Chrome")
    for x in (-8, 0, 8):
        m.add(move(plate([(-1.5, 0), (1.5, 0), (1.15, 0.56), (-1.15, 0.56)], 10.8, r=0.08), (x, 0, 0)), DARK, "Gloss")
        m.add(both(box(x, 0.2, 4.75, 1.2, 0.5, 0.7, r=0.1), "z"), STEEL, "Chrome")
    AY, F, R = 1.28 + 2.45, -4.7, 2.5
    # the wheels, and the clockwork between them
    for i, x in enumerate((F, R)):
        L = m.limb("Wheels" + str(i + 1), (x, AY, 0), "spin z 9")
        for kind, n in ((m.real("count"), 8), (m.fake("count"), 7)):
            w = wheel(4.9, n, w=0.75, rim=0.5, hub=0.9, spoke=0.44)
            m.add(join(move(copy(w), (x, AY, 3.45)), move(w, at(x, AY, -3.45, ry=180))), DARK, "Chrome", limb=L, when=kind)
        m.add(join(cylZ(x, AY, 0, 0.8, 7.9, 14), *[cylZ(x, AY, s * 3.75, 1.3, 0.5, 18, r=0.1) for s in (-1, 1)]), LIGHT, "Chrome", limb=L)
    m.add(box((F + R) / 2, 2.2, 0, 11.2, 4.2, 4.9, r=0.15), BLACK, "Gloss")
    mid = (F + R) / 2
    for s in (-1, 1):
        m.add(join(move(plate(gear(14, 1.55, 1.25), 0.24, r=0.04), (mid, 4.3, s * 2.55)), move(plate(gear(9, 0.85, 0.62), 0.24, r=0.04), (mid + (2.05 if s < 0 else -1.75), 5.2 if s < 0 else 2.95, s * 2.52))), STEEL, "Chrome")
    # the key
    K = m.limb("Key", (mid, 4.3, 5.9), "spin z -7")
    wing = plate(curve([(0.3, -0.5), (1.35, -1.25), (2.75, -1.42), (3.55, -0.5), (3.55, 0.5), (2.75, 1.42), (1.35, 1.25), (0.3, 0.5)], 4, True), 0.46, r=0.13, holes=[curve([(1.7, -0.5), (2.55, -0.62), (2.9, 0), (2.55, 0.62), (1.7, 0.5), (1.4, 0)], 3, True)])
    key = join(wing, copy(wing, rot(z=180)), cylZ(0, 0, 0, 1.5, 1.0, 20, r=0.14))
    m.add(join(move(key, at(mid, 4.3, 5.9, rz=28)), cylZ(mid, 4.3, 4.0, 0.7, 3.6, 14)), BRASS, "Chrome", limb=K)
    # the running board: a bent sheet with a folded edge
    m.add(box(-0.1, 5.95, 0, 21.4, 0.75, 9.2, r=0.14), BLACK, "Gloss")
    m.add(box(-0.1, 6.16, 0, 21.52, 0.17, 9.32), YELLOW, "Paint")
    m.add(box(-10.62, 5.0, 0, 0.42, 1.8, 9.4, r=0.1), RED, "Gloss")
    for s in (-1, 1):
        m.add(join(cylX(-11.1, 5.85, s * 3.2, 0.6, 0.9, 14), cylX(-11.6, 5.85, s * 3.2, 1.35, 0.3, 24, r=0.1)), STEEL, "Chrome")
    # the boiler on its saddle
    Y, B = 10.45, 3.6
    m.add(along([(-3.3, 6.6), (3.3, 6.6), (2.7, 7.3), (2.75, 8.6), (-2.75, 8.6), (-2.7, 7.3)], -9.5, 3.7), BLACK, "Gloss")
    m.add(cylX(-1.05, Y, 0, B * 2, 10.0, 48), RED, "Gloss")
    m.add(cylX(-7.5, Y, 0, B * 2 + 0.08, 4.3, 48, r=0.12), BLACK, "Gloss")
    def rings(x, lean=0):
        def bend(o): return warp(o, lambda p: V(p.x + (p.y - Y) * lean, p.y, p.z))
        m.add(bend(band(x - 0.5, x + 0.5, Y, B - 0.1, 0.17)), YELLOW, "Paint", when=w)
        m.add(bend(band(x - 0.24, x + 0.24, Y, B - 0.1, 0.23)), BLACK, "Gloss", when=w)
    w = None
    rings(-5.2); rings(1.7)
    w = m.real("seams"); rings(-1.75)
    w = m.fake("seams"); rings(-1.75, 0.13)
    # the round front: a plate with rivets, a bulging door with two hinges and a knob
    m.add(cylX(-9.7, Y, 0, B * 2 + 0.5, 0.36, 56, r=0.12), BLACK, "Gloss")
    m.add(spin(ball(-9.9, Y + 3.3, 0, 0.36, 0.5, 0.5, 10), 12, "x", (0, Y, 0), 15), STEEL, "Chrome")
    m.add(move(lathe([(0, 0), (2.75, 0), (2.75, 0.18), (2.45, 0.42), (1.6, 0.85), (0.7, 1.05), (0, 1.1)], 44), at(-9.85, Y, 0, rz=90)), BLACK, "Gloss")
    for y in (-1, 1): m.add(move(tube([(-9.98, 0, 2.95), (-10.3, 0, 2.3), (-10.72, 0, 1.2), (-10.86, 0, 0.3)], 0.2, 8, soft=3), (0, Y + y * 0.95, 0)), DARK, "Chrome")
    m.add(move(lathe([(0, 0), (0.62, 0), (0.62, 0.2), (0.4, 0.34), (0.42, 0.5), (0, 0.62)], 20), at(-10.85, Y, 0, rz=90)), GOLD, "Chrome")
    # chimney and dome
    m.add(move(lathe([(1.0, 0), (1.35, 0), (1.35, 3.9), (1.5, 4.0), (1.5, 4.25), (1.1, 4.25), (1.0, 4.1)], 32, close=True), (-7.4, 13.2, 0)), BLACK, "Gloss")
    m.add(cyl(-7.4, 13.3, 0, 2.2, 2.6, 24), (44, 44, 50), "Smooth")
    m.add(cyl(-7.4, 13.75, 0, 3.2, 0.42, 32, r=0.16), BLACK, "Gloss")
    m.add(move(lathe([(0, 0), (1.55, 0), (1.55, 0.25), (1.2, 0.5), (1.1, 1.1), (1.05, 1.5), (0.75, 1.95), (0.3, 2.12), (0, 2.15)], 32), (0.0, 13.75, 0)), BRASS, "Chrome")
    # the cab: bent sheets with printed fields
    X0, X1, Z, TOP = 3.7, 10.3, 4.4, 13.3
    hole = rect(2.3, 2.6, 0.45, cx=1.62, cy=11.35)
    def field(g): # an L around the window, g = how much bigger
        return [(-2.75 - g, 7.35 - g), (2.75 + g, 7.35 - g), (2.75 + g, 9.45 + g), (-0.1 + g, 9.45 + g), (-0.1 + g, 12.95 + g), (-2.75 - g, 12.95 + g)]
    XM = (X0 + X1) / 2
    side = plate([(X0 - XM, 6.65), (X1 - XM, 6.65), (X1 - XM, TOP + 0.5), (X0 - XM, TOP + 0.5)], 0.36, r=0.06, holes=[hole])
    frame = plate(rect(2.8, 3.1, 0.65, cx=1.62, cy=11.35), 0.24, r=0.08, holes=[rect(2.2, 2.5, 0.4, cx=1.62, cy=11.35)])
    for s in (-1, 1):
        k = at(XM, 0, s * Z) if s > 0 else at(XM, 0, -Z) @ Matrix.Diagonal((1, 1, -1, 1))
        m.add(copy(side, k), BLACK, "Gloss")
        m.add(copy(frame, k @ at(z=0.16)), LIGHT, "Chrome")
        m.add(move(plate(field(0.14), 0.2), k @ at(z=0.14)), YELLOW, "Paint")
        m.add(move(plate(field(0), 0.2), k @ at(z=0.2)), RED, "Gloss")
    m.text(XM, 8.45, Z + 0.35, 4.9, 1.5, "TINNY", "TINY", color=YELLOW)
    m.text(XM, 8.45, -Z - 0.35, 4.9, 1.5, "TINNY", "TINY", color=YELLOW, turn=rot(y=180))
    # its front wall with two small windows, and the roof
    H, RR = 2.35, (4.85 ** 2 + 2.35 ** 2) / 4.7
    yc = TOP + 0.35 + H - RR
    A = degrees(math.asin(4.85 / RR))
    arc = [(sin(radians(-A + 2 * A * i / 16)) * (RR - 0.2), yc + cos(radians(-A + 2 * A * i / 16)) * (RR - 0.2)) for i in range(17)]
    wall = [(-4.3, 6.65)] + [(max(-4.3, min(4.3, z)), y) for z, y in arc] + [(4.3, 6.65)]
    eyes = [oval(1.3, 2.0, 16, s * 2.75, 13.35, 3) for s in (-1, 1)]
    m.add(move(plate(wall, 0.36, r=0.05, holes=eyes), at(X0 + 0.15, 0, 0, ry=90)), RED, "Gloss")
    def roof(x0, x1, lift, t, a): return band(x0, x1, yc, RR + lift, t, 90, 90 - a, 90 + a)
    m.add(roof(X0 - 0.45, X1 + 1.0, 0, 0.42, A + 1.5), BLACK, "Gloss")
    m.add(roof(X0 + 0.02, X1 + 0.53, 0.2, 0.28, A - 3.4), YELLOW, "Paint")
    m.add(roof(X0 + 0.2, X1 + 0.35, 0.2, 0.36, A - 5.2), m.tone(RED, (184, 52, 22)), "Gloss")
    # inside: the back of the boiler with a gauge and the fire door
    m.add(box(X0 + 0.7, 6.65, 0, 1.0, 5.4, 5.4, r=0.3), DARK, "Gloss")
    m.add(cylX(X0 + 1.2, 10.6, 0, 1.7, 0.3, 24, r=0.06), GOLD, "Chrome")
    m.add(cylX(X0 + 1.27, 10.6, 0, 1.35, 0.26, 24), (236, 232, 224), "Flat")
    m.add(move(box(0, 0, 0, 0.05, 0.6, 0.12), at(X0 + 1.41, 10.6, 0, rx=35)), RED, "Flat")
    m.add(cylX(X0 + 1.2, 8.3, 0, 1.9, 0.24, 24, r=0.06), BLACK, "Gloss")
    m.add(cylX(X0 + 1.26, 8.3, 0, 1.3, 0.24, 24), (200, 92, 24), "Neon")
    # the back: a red sill with a hook
    m.add(box(10.62, 5.0, 0, 0.42, 1.8, 9.4, r=0.1), RED, "Gloss")
    m.add(join(cylX(10.95, 5.85, 0, 1.3, 0.3, 20, r=0.08), move(tube([(0, 0, 0), (0.9, 0, 0), (1.15, 0.3, 0), (1.0, 0.75, 0)], 0.22, 8, soft=4), (10.9, 5.85, 0))), STEEL, "Chrome")
    for s in (-1, 1): m.add(cylX(10.95, 5.85, s * 3.2, 1.1, 0.3, 20, r=0.08), STEEL, "Chrome")


def bed(m, length, gauge, sleepers, wood, width=10.4, rail=STEEL):
    """a short piece of real track: gravel, sleepers, two rails. gauge = middle of the rail to the middle of the track. The top of the rails is at y = 2"""
    m.add(along([(-width / 2, 0), (width / 2, 0), (width / 2, 0.25), (width / 2 - 1.1, 1.0), (-width / 2 + 1.1, 1.0), (-width / 2, 0.25)], -length / 2, length / 2, r=0.08, seg=1), (112, 110, 116), "Stud")
    step = (length - 1.9) / (sleepers - 1)
    m.add(row(box(-length / 2 + 0.95, 0.75, 0, 1.25, 0.6, width - 2.5, r=0.1, seg=1), sleepers, (step, 0, 0)), wood, "Smooth")
    for s in (-1, 1):
        g = s * gauge
        m.add(along([(g - 0.55, 1.33), (g + 0.55, 1.33), (g + 0.55, 1.45), (g + 0.13, 1.55), (g + 0.13, 1.7), (g + 0.3, 1.78), (g + 0.3, 2.0), (g - 0.3, 2.0), (g - 0.3, 1.78), (g - 0.13, 1.7), (g - 0.13, 1.55), (g - 0.55, 1.45)], -length / 2, length / 2), rail, "Chrome")
def through(pts, power=1.0):
    """a soft line through [(s, value), ...] that never swings over. power 0.5: steep at the start, like a round nose"""
    X, Y = [p[0] ** power for p in pts], [p[1] for p in pts]
    n = len(X)
    d = [(Y[i + 1] - Y[i]) / (X[i + 1] - X[i]) for i in range(n - 1)]
    g = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 * d[i - 1] * d[i] / (d[i - 1] + d[i]) for i in range(1, n - 1)] + [d[-1]]
    def f(s):
        x = max(X[0], min(X[-1], max(s, 0) ** power))
        i = next((k for k in range(n - 1) if x <= X[k + 1]), n - 2)
        h = X[i + 1] - X[i]; t = (x - X[i]) / h
        return (2 * t ** 3 - 3 * t * t + 1) * Y[i] + (t ** 3 - 2 * t * t + t) * h * g[i] + (3 * t * t - 2 * t ** 3) * Y[i + 1] + (t ** 3 - t * t) * h * g[i + 1]
    return f


# SHINKANZEN 0: the first bullet train, 1964
@item("shinkanzen", "Shinkanzen 0", "Trains", "Rare", yaw=32, row=20)
def shinkanzen(m):
    WHITE, BLUE, GLASS, GREY = (226, 220, 207), (16, 54, 134), (28, 36, 50), (150, 154, 164)
    X0, END, YC = -13.0, 26.0, 6.3
    bed(m, 26, 1.95, 9, (150, 146, 142))
    # the body as a surface: half width, height above and below the widest line, how boxy it is. s = way from the tip of the nose
    W = through([(0, 0), (0.1, 0.68), (0.4, 1.32), (1.0, 1.98), (2, 2.7), (3.5, 3.4), (5, 3.85), (7, 4.18), (9, 4.32), (11, 4.36), (26, 4.36)], 0.5)
    UP = through([(0, 0), (0.1, 0.66), (0.4, 1.26), (1.0, 1.8), (2, 2.2), (3.5, 2.58), (5, 2.88), (6.3, 3.2), (7.2, 4.15), (8.2, 4.98), (9.2, 5.4), (10.4, 5.55), (26, 5.55)], 0.5)
    DN = through([(0, 0), (0.1, 0.66), (0.4, 1.3), (1.0, 1.9), (2, 2.4), (3.5, 2.8), (5, 3.0), (26, 3.0)], 0.5)
    EU, ED = through([(0, 2), (3, 2.05), (6, 2.3), (9, 2.9), (11, 3.4), (26, 3.4)]), through([(0, 2), (3, 2.4), (6, 5), (11, 9), (26, 9)])
    def ring(s, off, n=52):
        out = []
        for k in range(n):
            a = 2 * pi * k / n
            c, q = cos(a), sin(a)
            e, h = (EU(s), UP(s)) if q >= 0 else (ED(s), DN(s))
            out.append((X0 + s, YC + math.copysign(abs(q) ** (2 / e), q) * (h + off), math.copysign(abs(c) ** (2 / e), c) * (W(s) + off)))
        return out
    def body(off=0.0):
        S = [0.012, 0.06, 0.16, 0.32, 0.55, 0.85, 1.2, 1.7, 2.3, 3.0, 3.8, 4.7, 5.6, 6.2, 6.7, 7.2, 7.8, 8.5, 9.2, 10.0, 11.0, END]
        q = [ring(s, off) for s in S]
        q = [[(x - (off if i < 2 else 0) + (off if i == len(S) - 1 else 0), y, z) for x, y, z in r] for i, r in enumerate(q)]
        return loft(q)
    def slab(outline, z0=-6, z1=6): return move(plate(outline, z1 - z0), (0, 0, (z0 + z1) / 2)) # a shape seen from the side, through the whole train
    def skin(off, *shapes): return common(body(off), join(*shapes))
    def P(s, y): return (X0 + s, y)
    def side(s, y): # the place on the right hand side of the driver (+z) and its normal
        def z(a, b):
            h, e = (UP(a), EU(a)) if b >= YC else (DN(a), ED(a))
            return W(a) * max(1 - abs((b - YC) / h) ** e, 0) ** (1 / e)
        d = 0.03
        nx, ny = -(z(s + d, y) - z(s - d, y)) / (2 * d), -(z(s, y + d) - z(s, y - d)) / (2 * d)
        n = V(nx, ny, 1).normalized()
        r = V(0, 1, 0).cross(n).normalized(); u = n.cross(r)
        M = Matrix((r, u, n)).transposed().to_4x4(); M.translation = (X0 + s, y, z(s, y))
        return M
    # white above, blue below, the cone in the tip
    m.add(cut(body(), join(box(0, -1, 0, 40, 5.15, 20), box(X0 - 1, 0, 0, 4.46, 14, 14))), WHITE, "Gloss")
    m.add(skin(0.05, box(X0 - 1, 3.0, 0, 4.43, 8, 8)), (206, 206, 204), "Gloss")
    m.add(skin(0.1, box(X0 + 1.27, 3.0, 0, 0.14, 8, 8)), (74, 80, 94), "Smooth")
    m.add(skin(0.05, slab([P(6.5, 2), P(27, 2), P(27, 4.25), P(6.5, 4.25)])), BLUE, "Gloss")
    for s in (-1, 1):
        for y in (-0.75, 0.75): m.add(move(box(0, -0.16, 0, 0.5, 0.32, 0.3, r=0.1), side(1.2, YC + y) if s > 0 else Matrix.Diagonal((1, 1, -1, 1)) @ side(1.2, YC + y)), GREY, "Chrome")
    # the snow plow: outlines from above in several heights
    def bow(y, front, back, half, e):
        n = 20
        q = [(sin(pi / 2 * k / n), cos(pi / 2 * k / n)) for k in range(n + 1)]
        line = [(X0 + back - (back - front) * c ** (2 / e), y, half * s ** (2 / e)) for s, c in q]
        return line + [(x, y, -z) for x, y, z in reversed(line[1:])]
    m.add(loft([bow(2.3, 0.75, 5.6, 4.2, 1.75), bow(2.5, 0.72, 6.2, 4.3, 1.75), bow(3.2, 1.05, 7.6, 4.42, 1.8), bow(3.9, 1.15, 8.6, 4.46, 1.95), bow(4.3, 1.2, 9.0, 4.43, 2.05)]), BLUE, "Gloss")
    m.add(loft([bow(2.15, 1.0, 5.4, 4.0, 1.75), bow(2.6, 1.0, 5.6, 4.0, 1.75)]), (22, 26, 36), "Smooth")
    # its fold in the shape of a V, rivets along the upper edge, a step on both sides
    def nose(y, f, out): # a place on the plow: f = 0 in the middle, 1 at the side
        k = (y - 3.2) / 1.1
        front, back, half, e = lerp(1.05, 1.2, k), lerp(7.6, 9.0, k), 4.43, lerp(1.8, 2.05, k)
        a = f * pi / 2
        return V(X0 + back - (back - front + out) * cos(a) ** (2 / e), y, (half + out) * sin(a) ** (2 / e))
    line = [nose(4.25 - 1.0 * (1 - f / 0.42) ** 1.2 if f < 0.42 else 4.25, f, 0.02) for f in [0.42 * k / 9 for k in range(10)]]
    m.add(tube([V(p.x, p.y, -p.z) for p in reversed(line[1:])] + line, 0.17, 8), (12, 28, 72), "Gloss")
    m.add(join(*[ball(p.x, p.y, s * p.z, 0.3, n=10) for s in (-1, 1) for p in [nose(4.0, 0.5 + 0.07 * k, 0.02) for k in range(7)]]), (12, 28, 72), "Chrome")
    for s in (-1, 1): m.add(move(join(box(0, 2.4, 0.3, 1.5, 0.22, 0.8, r=0.06), box(0, 2.46, 0, 1.4, 0.7, 0.3, r=0.06)), at(X0 + 2.6, 0, s * 3.05, ry=-32 if s > 0 else 212)), DARK, "Chrome")
    # the band with the windows: round in front
    r = 1.2
    ends = [P(9.0 + r - r * sin(radians(180 * k / 14)), 8.2 + r * cos(radians(180 * k / 14))) for k in range(15)]
    m.add(skin(0.07, slab(ends + [P(END + 0.02, 7.0), P(END + 0.02, 9.4)])), m.tone(BLUE, (10, 76, 138)), "Gloss")
    m.add(skin(0.07, slab([P(10.8, 10.05), P(END + 0.02, 10.05), P(END + 0.02, 10.32), P(10.8, 10.32)])), BLUE, "Gloss")
    for when, n in ((m.real("count"), 8), (m.fake("count"), 7)):
        step = 12.1 / n
        m.add(skin(0.2, *[slab(rect(1.24, 1.66, 0.36, 3, X0 + 13.0 + step * (i + 0.5), 8.2)) for i in range(n)]), LIGHT, "Chrome", when=when)
        m.add(skin(0.26, *[slab(rect(0.94, 1.36, 0.26, 3, X0 + 13.0 + step * (i + 0.5), 8.2)) for i in range(n)]), GLASS, "Glossy", when=when)
    # door with handrails
    m.add(skin(0.13, slab(rect(1.75, 5.1, 0.25, 3, X0 + 11.55, 7.0))), GREY, "Chrome")
    m.add(skin(0.19, slab(rect(1.5, 4.85, 0.2, 3, X0 + 11.55, 7.0))), WHITE, "Gloss")
    m.add(skin(0.25, slab(rect(0.62, 1.5, 0.2, 3, X0 + 11.55, 8.2))), GLASS, "Glossy")
    for s in (-1, 1): m.add(tube([(X0 + 10.35, 5.0, s * 4.2), (X0 + 10.35, 5.0, s * 4.62), (X0 + 10.35, 7.4, s * 4.62), (X0 + 10.35, 7.4, s * 4.2)], 0.1, 8), LIGHT, "Chrome")
    # windshield: a band that runs around the cab
    pane = [P(4.6, 9.72), P(9.35, 9.72), P(9.75, 10.0), P(9.4, 10.95), P(8.9, 11.25), P(4.6, 11.25)]
    edge = [P(4.2, 9.5), P(9.5, 9.5), P(10.05, 9.95), P(9.6, 11.1), P(9.0, 11.45), P(4.2, 11.45)]
    m.add(skin(0.05, slab(edge)), GREY, "Chrome")
    m.add(skin(0.11, slab(pane)), GLASS, "Glossy")
    rim = [P(4.3, 9.55), P(9.48, 9.55), P(9.98, 9.95), P(9.56, 11.06), P(8.98, 11.4), P(4.3, 11.4)]
    def post(z0, z1): return common(body(0.17), slab(rim, z0, z1))
    m.add(join(post(2.72, 3.0), post(-3.0, -2.72), skin(0.17, slab([P(8.55, 9.57), P(8.85, 9.57), P(8.65, 11.36), P(8.35, 11.36)]))), WHITE, "Gloss")
    m.add(post(-0.17, 0.17), WHITE, "Gloss", when=m.real("seams"))
    m.add(post(0.63, 0.97), WHITE, "Gloss", when=m.fake("seams"))
    # lamps: steel ring, warm light, clear lens
    glow = m.limb("Lamps", (X0 + 2, 6, 0), "glow 0.6 5")
    for s in (-1, 1):
        M = side(2.0, 6.15)
        if s < 0: M = Matrix.Diagonal((1, 1, -1, 1)) @ M
        m.add(move(lathe([(0.55, -0.6), (0.85, -0.6), (0.85, 0.1), (0.76, 0.2), (0.62, 0.2), (0.55, 0.1)], 28, close=True), M @ rot(x=90)), LIGHT, "Chrome")
        m.add(move(cylZ(0, 0, -0.2, 1.24, 0.5, 24), M), (196, 128, 44), "Neon", limb=glow)
        m.add(move(ball(0, 0, 0.02, 1.2, 1.2, 0.44, 20), M), (250, 226, 180), "Glossy", t=0.6, small=True)
    # wipers
    for i, z in enumerate((-1.5, 1.95)):
        c = V(X0 + 6.45, 9.62, z)
        w = m.limb("Wiper" + str(i + 1), c[:], "turn x 24 5 sine", turn=rot(z=-46))
        q = Matrix.Translation(c) @ rot(z=-46)
        m.add(join(move(tube([(0, 0, 0), (-0.02, 0.8, 0.12 if z < 0 else -0.12)], 0.09, 6), q @ at(-0.32, 0, 0)), move(box(-0.3, 0.45, 0.14 if z < 0 else -0.14, 0.12, 1.25, 0.14), q), move(cylX(-0.2, 0, 0, 0.4, 0.5, 10), q)), (30, 32, 40), "Smooth", limb=w)
    # roof: vents on the shoulder, covers, fin, pantograph
    m.add(skin(0.08, *[slab(rect(1.05, 0.5, 0.1, 2, X0 + 12.2 + 1.5 * i, 10.95)) for i in range(9)]), (58, 62, 72), "Smooth")
    m.add(row(box(X0 + 12.6, 11.7, 0, 2.3, 0.42, 3.6, r=0.18, seg=2), 3, (2.6, 0, 0)), GREY, "Paint")
    m.add(move(plate([(-0.5, 0), (0.6, 0), (0.42, 1.15), (0.12, 1.15)], 0.24, r=0.08), (X0 + 10.3, 11.7, 0)), GREY, "Chrome")
    PX, PY = X0 + 22.6, 12.45
    m.add(join(*[cyl(PX + x, 11.7, z, 0.5, 0.5, 14) for x in (-1.3, 1.3) for z in (-1.2, 1.2)]), (128, 70, 44), "Gloss")
    m.add(join(*[box(PX, 12.15, z, 3.3, 0.24, 0.3, r=0.05, seg=1) for z in (-1.2, 1.2)], *[box(PX + x, 12.15, 0, 0.3, 0.24, 2.7, r=0.05, seg=1) for x in (-1.3, 1.3)]), DARK, "Chrome")
    L, a = 2.5, 28
    j0 = V(PX + 1.1, PY, 0); j1 = j0 + V(-cos(radians(a)) * L, sin(radians(a)) * L, 0); j2 = j1 + V(cos(radians(a)) * L, sin(radians(a)) * L, 0)
    low = m.limb("Pantograph1", j0[:], "turn z -7 6 up")
    top = m.limb("Pantograph2", j1[:], "turn z 14 6 up", up=low)
    head = m.limb("Pantograph3", j2[:], "turn z -7 6 up", up=top)
    m.add(join(*[tube([j0 + V(0, 0, z), j1 + V(0, 0, z * 0.8)], 0.13, 8) for z in (-0.95, 0.95)], cylZ(*j0, 0.42, 2.4, 12)), GREY, "Chrome", limb=low)
    m.add(join(*[tube([j1 + V(0, 0, z), j2 + V(0, 0, z)], 0.11, 8) for z in (-0.72, 0.72)], cylZ(*j1, 0.36, 2.0, 12)), GREY, "Chrome", limb=top)
    m.add(join(*[tube([j2 + V(x, -0.12, -2.3), j2 + V(x, 0.18, -1.7), j2 + V(x, 0.18, 1.7), j2 + V(x, -0.12, 2.3)], 0.13, 8) for x in (-0.4, 0.4)], box(j2.x, j2.y - 0.12, 0, 0.9, 0.22, 2.0, r=0.05, seg=1)), (72, 76, 88), "Chrome", limb=head)
    # below: wheels, their frames, boxes with the machines
    for i, s in enumerate((9.6, 12.6, 20.6, 23.6)):
        w = m.limb("Axle" + str(i + 1), (X0 + s, 3.1, 0), "spin z 5")
        disk = wheel(2.2, 6, w=0.5, rim=0.3, hub=0.42, spoke=0.3, flange=0.22, n=24)
        m.add(join(move(copy(disk), (X0 + s, 3.1, 2.0)), move(disk, at(X0 + s, 3.1, -2.0, ry=180)), cylZ(X0 + s, 3.1, 0, 0.4, 4.6, 10)), DARK, "Chrome", limb=w)
    for s in (11.1, 22.1):
        for z in (-1, 1): m.add(join(box(X0 + s, 2.9, z * 2.95, 4.9, 0.44, 0.5, r=0.12, seg=2), *[cylZ(X0 + s + q, 3.12, z * 3.12, 0.9, 0.74, 16, r=0.1) for q in (-1.5, 1.5)]), (60, 64, 74), "Smooth")
    m.add(box(X0 + 16.6, 2.5, 0, 5.6, 1.4, 6.6, r=0.2), (60, 64, 74), "Smooth")
    m.add(box(X0 + 17, 3.0, 0, 17.6, 0.9, 5.0), (30, 32, 40), "Smooth")
    # words
    for s in (1, -1):
        t = rot(y=0 if s > 0 else 180)
        m.text(X0 + 19.2, 5.7, s * 4.44, 11, 1.3, "SHINKANZEN", "SHINKAZEN", color=BLUE, turn=t)
    # the back: way to the next car, buffers, coupler, handles
    E = X0 + END
    m.add(move(plate(rect(3.3, 6.0, 0.5, 4, 0, 7.0), 0.5, r=0.08, holes=[rect(2.5, 5.2, 0.35, 4, 0, 7.0)]), at(E + 0.18, 0, 0, ry=90)), (44, 47, 56), "Smooth")
    m.add(box(E + 0.03, 4.4, 0, 0.12, 5.2, 2.6), GREY, "Paint")
    m.add(box(E + 0.1, 7.3, 0, 0.1, 1.7, 1.3), GLASS, "Glossy")
    m.add(join(cylX(E + 0.35, 3.4, 0, 0.7, 1.1, 16, r=0.1), box(E + 0.7, 2.95, 0, 0.6, 0.9, 1.0, r=0.12)), DARK, "Chrome")
    for s in (-1, 1): m.add(tube([(E - 0.1, 5.2, s * 3.1), (E + 0.3, 5.2, s * 3.1), (E + 0.3, 8.2, s * 3.1), (E - 0.1, 8.2, s * 3.1)], 0.1, 8), LIGHT, "Chrome")
    m.add(join(*[cylX(E + 0.03, 9.6, s * 2.6, 0.75, 0.24, 18, r=0.05) for s in (-1, 1)]), (150, 22, 26), "Glossy")


def strip(path, t):
    """outline of a bent sheet seen from the side: path = [(x, y), ...] is its upper side, t = thickness"""
    out, n = [], len(path)
    for i, (x, y) in enumerate(path):
        a, b = path[max(i - 1, 0)], path[min(i + 1, n - 1)]
        d = Vector((b[0] - a[0], b[1] - a[1])).normalized()
        out.append((x + d.y * t, y - d.x * t))
    return list(path) + out[::-1]
def ease(x0, y0, x1, y1, n=10): return [(lerp(x0, x1, k / n), lerp(y0, y1, (1 - cos(pi * k / n)) / 2)) for k in range(n + 1)] # a soft step
def driver(d, spokes, r, w=0.5):
    """a driving wheel with crank and counterweight, crank at the left -> (its middle, its tyre)"""
    r1, r2 = 0.62, d / 2 - 0.42
    gaps, off = [], 180 / spokes
    for i in range(spokes):
        a = 360 / spokes * i + off
        if min(a % 360, 360 - a % 360) < 46: continue # the counterweight lies on the right
        if abs(a % 360 - 180) < 200 / spokes: g = sector(r + 0.42, r2, a, 0.1, pi * r2 / spokes - 0.13, 2, 1)
        else: g = sector(r1, r2, a, max(pi * r1 / spokes - 0.1, 0.03), pi * r2 / spokes - 0.13, 2, 1)
        gaps.append(g)
    mid = join(plate(circle(d - 0.42, 32), w * 0.8, holes=gaps), cylZ(0, 0, 0.12, 1.1, w * 0.9, 16), cylZ(-r, 0, 0.1, 0.86, w * 0.9, 14),
        move(plate([(cos(radians(a)) * r2 * 1.02, sin(radians(a)) * r2 * 1.02) for a in range(-46, 47, 23)] + [(r2 * 0.5, r2 * 0.62), (r2 * 0.5, -r2 * 0.62)], w * 0.4), (0, 0, w * 0.32)))
    tyre = lathe([(d / 2 - 0.3, -w / 2 - 0.2), (d / 2 + 0.14, -w / 2 - 0.2), (d / 2 + 0.14, -w / 2), (d / 2, -w / 2), (d / 2, w / 2), (d / 2 - 0.3, w / 2)], 36, close=True)
    return mid, move(tyre, rot(x=90))
def engine(m, tag, xs, main, y, d, spokes, r, length, time, color, tyre, z0=2.2, mat="Gloss", rods=LIGHT, make=driver):
    """driving wheels on both sides with rods that really work. xs = middles of the axles, main = number of the one that is driven, r = crank, length = main rod.
    At rest all cranks look to the front. That way the rod only needs one swing and the piston one push. Gives back the x of the crosshead"""
    axles = []
    for i, x in enumerate(xs):
        L = m.limb(tag + "Axle" + str(i + 1), (x, y, 0), "spin z %g" % time)
        mid, ring = make(d, spokes, r)
        for o, c in ((mid, color), (ring, tyre)):
            m.add(join(move(copy(o), (x, y, z0 - 0.25)), move(o, Matrix.Translation((x, y, -z0 + 0.25)) @ Matrix.Diagonal((1, 1, -1, 1)))), c, mat, limb=L)
        m.add(join(cylZ(x, y, 0, 0.55, z0 * 2, 10), *[cylZ(x - r, y, s * (z0 + (0.75 if i == main else 0.35)), 0.34, 1.5 if i == main else 0.7, 12) for s in (-1, 1)]), DARK, mat, limb=L)
        axles.append(L)
    def bar(x0, x1, h, bosses, w):
        o = [box((x0 + x1) / 2, y - h / 2, 0, x1 - x0, h, w, r=0.05, seg=1)] + [cylZ(x, y, 0, q, w + 0.1, 16) for x, q in bosses]
        return join(o)
    pin = (xs[main] - r, y, 0)
    C = m.limb(tag + "Rod1", pin, "spin z %g" % -time, up=axles[main])
    q = bar(xs[0] - r, xs[-1] - r, 0.4, [(x - r, 0.8) for x in xs], 0.24)
    m.add(both(move(q, (0, 0, z0 + 0.42)), "z"), rods, "Chrome", limb=C)
    M = m.limb(tag + "Rod2", pin, "spin z %g; turn z %.4g %g sine 0.5" % (-time, degrees(math.asin(r / length)), time), up=axles[main])
    e = xs[main] - r - length
    q = bar(e, xs[main] - r, 0.46, [(xs[main] - r, 0.98), (e, 0.62)], 0.24)
    m.add(both(move(q, (0, 0, z0 + 0.82)), "z"), rods, "Chrome", limb=M)
    H = m.limb(tag + "Piston", (e, y, 0), "slide x %g %g up" % (2 * r, time))
    q = join(box(e, y - 0.52, z0 + 0.82, 0.95, 1.04, 0.62, r=0.08, seg=1), cylX(e - 1.35, y, z0 + 0.82, 0.3, 2.3, 12))
    m.add(both(q, "z"), STEEL, "Chrome", limb=H)
    return e
def along_arc(words, x, y, r, height, z, turn=0, gap=0.09, depth=0.14):
    """raised letters on a circle around x, y -> list of (letter, object). turn = extra degrees"""
    objs = [None if c == " " else letters(c, height, depth) for c in words]
    ws = [height * 0.42 if o is None else size(o)[1].x - size(o)[0].x for o in objs]
    ws = [w - (0.16 * height if words[i:i + 2] == "LY" else 0) for i, w in enumerate(ws)] # L and Y stand closer
    total = sum(ws) + gap * (len(ws) - 1)
    a, out = total / 2, []
    base = height * 0.36
    for c, o, w in zip(words, objs, ws):
        if o is not None:
            t = (a - w / 2) / r
            out.append((c, move(o, at(x + sin(-t) * r, y + cos(t) * r, z, rz=degrees(t) + turn))))
        a -= w + gap
    return out


# FLYING SCOTSMIN: the apple green express engine of 1923
@item("scotsmin", "Flying Scotsmin", "Trains", "Epic", yaw=32, row=20)
def scotsmin(m):
    GREEN, RED, BRASS, WHITE = (74, 112, 50), (156, 18, 24), (206, 138, 36), (232, 230, 218)
    WHEELS = m.tone(GREEN, (44, 108, 74))
    bed(m, 27.4, 1.95, 10, (98, 66, 44))
    XS, WY, D, YB = (-3.1, 1.75, 6.6), 4.25, 4.5, 9.45
    e = engine(m, "", XS, 1, WY, D, 16, 0.95, 6.9, 6, WHEELS, (120, 125, 136), rods=(150, 155, 164))
    # small wheels in front and behind
    for i, (x, d, n) in enumerate(((-10.7, 2.3, 8), (-6.55, 2.3, 8), (10.3, 2.8, 8))):
        L = m.limb("Small" + str(i + 1), (x, 2 + d / 2, 0), "spin z %.3g" % (6 * d / D))
        w = wheel(d, n, w=0.45, rim=0.3, hub=0.4, spoke=0.2, flange=0.14, n=24, r=0)
        m.add(join(move(copy(w), (x, 2 + d / 2, 1.97)), move(w, at(x, 2 + d / 2, -1.97, ry=180))), WHEELS, "Gloss", limb=L)
        m.add(join(cylZ(x, 2 + d / 2, 0, 0.5, 4.7, 12)), DARK, "Gloss", limb=L)
    # frames
    m.add(box(0, 3.4, 0, 24.2, 2.9, 2.7, r=0.12, seg=1), (40, 42, 50), "Smooth")
    for s in (-1, 1):
        m.add(join(box(-8.6, 2.75, s * 2.5, 5.6, 0.5, 0.3, r=0.1, seg=1), *[box(x, 2.6, s * 2.52, 0.95, 1.1, 0.42, r=0.12, seg=1) for x in (-10.7, -6.55)]), DARK, "Gloss")
        m.add(join(box(10.9, 3.25, s * 2.65, 4.6, 1.0, 0.35, r=0.1, seg=1), box(10.3, 2.9, s * 2.7, 1.1, 1.3, 0.5, r=0.12, seg=1)), BLACK, "Gloss")
    # the foot plate: swings up over the cylinders and down in front of the cab
    way = [(-12.35, 5.3)] + ease(-11.0, 5.3, -9.5, 6.5, 6) + ease(7.3, 6.5, 9.0, 5.0, 6) + [(13.35, 5.0)]
    for s in (-1, 1):
        m.add(move(plate(strip(way, 0.26), 1.75), (0, 0, s * 2.78)), BLACK, "Gloss")
        m.add(move(plate(strip([(min(x, 13.3), y - 0.07) for x, y in way], 0.09), 0.2), (0, 0, s * 3.58)), RED, "Paint")
    m.add(box(-11.4, 5.03, 0, 1.9, 0.3, 4.2, r=0.05, seg=1), BLACK, "Gloss")
    m.add(move(plate([(-12.2, 5.2), (-9.2, 5.2), (-9.2, 7.0), (-9.9, 6.9), (-11.3, 5.75), (-12.2, 5.6)], 3.0, r=0.06, seg=1), (0, 0, 0)), BLACK, "Gloss")
    # boiler, a little wider at the back
    def R(x): return 2.42 + 0.032 * (x + 5.9)
    m.add(move(lathe([(0, -6.2), (R(-6.2), -6.2), (R(7.4), 7.4), (0, 7.4)], 44), at(0, YB, 0, rz=-90)), GREEN, "Gloss")
    m.add(cylX(-7.85, YB, 0, 5.06, 3.9, 44, r=0.1, seg=1), BLACK, "Gloss")
    for when, n in ((m.real("count"), 5), (m.fake("count"), 4)):
        rings = []
        for i in range(n):
            x = lerp(-5.55, 5.9, i / (n - 1))
            rings.append(cylX(x, YB, 0, R(x) * 2 + 0.14, 0.24, 44))
        m.add(join(rings), WHITE, "Paint", when=when)
    # the firebox: wide, its front edge slopes
    def box_ring(x, bottom, half, top, e):
        q = []
        for k in range(13): a = pi * k / 12; q.append((x, 9.1 + abs(sin(a)) ** (2 / e) * (top - 9.1), math.copysign(abs(cos(a)) ** (2 / e), cos(a)) * half))
        return q + [(x, lerp(9.1, bottom, t), -half) for t in (0.35, 0.7, 1)] + [(x, bottom, half * t) for t in (-0.5, 0, 0.5)] + [(x, lerp(9.1, bottom, t), half) for t in (1, 0.7, 0.35)]
    m.add(bevel(loft([box_ring(6.3, 7.6, 2.62, 12.2, 2.05), box_ring(7.4, 6.5, 2.86, 12.28, 2.15), box_ring(8.7, 5.0, 3.0, 12.3, 2.25), box_ring(10.6, 5.0, 3.05, 12.3, 2.3)]), 0.12, 1, 50), GREEN, "Gloss")
    m.add(common(loft([box_ring(6.3, 7.5, 2.66, 12.24, 2.05), box_ring(7.4, 6.4, 2.9, 12.32, 2.15), box_ring(8.7, 4.9, 3.04, 12.34, 2.25), box_ring(10.6, 4.9, 3.09, 12.34, 2.3)]), box(9.35, 5.1, 0, 0.22, 9, 8)), WHITE, "Paint")
    # smokebox: door, straps, handle, rivets, saddle, steam pipes
    F = -9.8
    m.add(band(F - 0.08, F + 0.25, YB, 2.3, 0.33, 44), (52, 55, 66), "Gloss")
    m.add(move(lathe([(0, 0), (2.12, 0), (2.12, 0.12), (1.9, 0.3), (1.2, 0.52), (0, 0.62)], 30), at(F, YB, 0, rz=90)), BLACK, "Gloss")
    for y in (-0.72, 0.72): m.add(move(tube([(F - 0.2, y, 2.05), (F - 0.36, y, 1.6), (F - 0.55, y, 0.8), (F - 0.6, y, 0), (F - 0.55, y, -0.8), (F - 0.42, y, -1.35)], 0.13, 6, soft=2, flat=0.8), (0, YB, 0)), LIGHT, "Chrome")
    dart = m.limb("Handle", (F - 0.62, YB, 0), "turn x 16 7 shake")
    m.add(join(cylX(F - 0.72, YB, 0, 0.62, 0.36, 18, r=0.06), move(cylX(0, 0, 0, 0.16, 0.12, 8), (F - 0.9, YB, 0)), move(box(0, -1.0, 0, 0.14, 1.1, 0.2, r=0.05, seg=1), at(F - 0.88, YB, 0, rx=-20)), move(box(0, -0.9, 0, 0.14, 1.0, 0.18, r=0.05, seg=1), at(F - 0.78, YB, 0, rx=35))), LIGHT, "Chrome", limb=dart)
    m.add(along([(-2.0, 5.9), (2.0, 5.9), (1.7, 7.3), (1.75, 8.2), (-1.75, 8.2), (-1.7, 7.3)], -9.4, -6.2), BLACK, "Gloss")
    for s in (-1, 1):
        m.add(move(cyl(0, 0, 0, 0.95, 2.6, 18), at(-8.15, 6.0, s * 2.65, rx=-16 * s, rz=5)), DARK, "Gloss")
        m.add(cylZ(-6.6, YB + 0.15, s * 2.5, 0.9, 0.16, 16), BRASS, "Chrome")
    # chimney, dome, valves, whistle
    m.add(move(lathe([(0, -0.35), (1.25, -0.35), (1.05, 0.0), (0.92, 0.3), (0.95, 0.72), (1.12, 0.86), (1.12, 1.04), (0.9, 1.08), (0.78, 0.7), (0, 0.6)], 26), (-8.1, YB + 2.5, 0)), BLACK, "Gloss")
    m.add(cyl(-6.5, YB + 2.35, 0, 0.62, 0.55, 16, r=0.12), BRASS, "Chrome")
    m.add(move(lathe([(0, -0.5), (1.42, -0.5), (1.3, 0.0), (1.12, 0.42), (0.7, 0.72), (0, 0.8)], 24), Matrix.Translation((1.4, YB + R(1.4), 0)) @ Matrix.Diagonal((1.35, 1, 0.95, 1))), GREEN, "Gloss")
    for x in (8.0, 8.9): m.add(join(cyl(x, 12.1, 0, 0.62, 0.55, 14, r=0.08, seg=1), cyl(x, 12.6, 0, 0.42, 0.35, 12, r=0.08, seg=1)), BRASS, "Chrome")
    # handrails
    def rail(s, drop):
        A = 24
        def p(x, out): r = (2.53 if x < -5.9 else R(x)) + out; return V(x, YB + sin(radians(A)) * r - drop * (6.0 - x) / 15.4, s * cos(radians(A)) * r)
        knobs = [tube([p(x, -0.7), p(x, 0.42)], 0.09, 5) for x in (-9.2, -6.1, -3.0, 0.1, 3.2, 6.1)]
        return join(tube([p(-9.35, 0.36), p(-5.9, 0.4), p(6.25, 0.36)], 0.115, 8), knobs)
    m.add(join(rail(1, 0), rail(-1, 0)), LIGHT, "Chrome", when=m.real("seams"))
    m.add(join(rail(1, 0.75), rail(-1, 0.75)), LIGHT, "Chrome", when=m.fake("seams"))
    # wheel arches with a brass edge, the name over the middle wheel
    for x in XS:
        a = [(cos(radians(t)) * 2.72, sin(radians(t)) * 2.72) for t in range(52, 129, 6)]
        for s in (-1, 1):
            m.add(move(plate(a, 1.2), (x, WY, s * 2.72)), GREEN, "Gloss")
            m.add(move(plate(circle(5.62, 12, 0, 0, 51, 129) + circle(5.3, 12, 0, 0, 51, 129)[::-1], 0.3), (x, WY, s * 3.25)), BRASS, "Chrome")
    q = curve([(0, 0), (1, 0)], 1)
    arc = lambda r0, r1, a0, a1: [(cos(radians(lerp(a0, a1, k / 14))) * r1, sin(radians(lerp(a0, a1, k / 14))) * r1) for k in range(15)] + [(cos(radians(lerp(a1, a0, k / 14))) * r0, sin(radians(lerp(a1, a0, k / 14))) * r0) for k in range(15)]
    for s in (-1, 1):
        k = Matrix.Translation((XS[1], WY, 0)) @ rot(y=0 if s > 0 else 180)
        m.add(move(plate(arc(2.86, 3.98, 38, 142), 0.24, r=0.05, seg=1), k @ at(z=3.3)), BRASS, "Chrome")
        m.add(move(plate(arc(2.97, 3.87, 39.5, 140.5), 0.2), k @ at(z=3.36)), BLACK, "Gloss")
        good, bad = along_arc("FLYING SCOTSMIN", 0, 0, 3.42, 0.54, 3.44, gap=0.065), along_arc("FLYING SCOSTMIN", 0, 0, 3.42, 0.54, 3.44, gap=0.065)
        for i, ((c, o), (c2, o2)) in enumerate(zip(good, bad)):
            if i in (9, 10):
                m.add(move(o, k), (232, 176, 64), "Flat", when=m.real("label")); m.add(move(o2, k), (232, 176, 64), "Flat", when=m.fake("label"))
            else: bpy.data.objects.remove(o2, do_unlink=True)
        m.add(join([move(o, k) for i, (c, o) in enumerate(good) if i not in (9, 10)]), (232, 176, 64), "Flat")
    # cylinders and slide bars
    for s in (-1, 1):
        z = s * 3.02
        m.add(join(cylX(-8.55, WY, z, 1.9, 2.7, 24, r=0.1, seg=1), box(-8.55, 4.3, s * 2.75, 2.5, 1.95, 1.2, r=0.15, seg=1), cylX(-8.55, 5.75, z, 1.15, 3.1, 18, r=0.1, seg=1)), BLACK, "Gloss")
        m.add(join(cylX(-9.95, WY, z, 1.5, 0.3, 22, r=0.1, seg=1), cylX(-7.15, WY, z, 1.1, 0.3, 18), cylX(-10.15, 5.75, z, 0.7, 0.25, 14)), STEEL, "Chrome")
        m.add(join(cylX(-9.72, WY, z, 1.97, 0.12, 24), cylX(-7.38, WY, z, 1.97, 0.12, 24)), RED, "Paint")
        m.add(join(*[box(-5.35, WY + y, z, 3.6, 0.2, 0.4, r=0.04, seg=1) for y in (-0.76, 0.56)], box(-3.5, WY + 0.57, s * 3.0, 0.26, 1.75, 0.46, r=0.05, seg=1)), STEEL, "Chrome")
        m.add(tube([(-7.0, 5.75, z), (-2.6, 5.75, z), (-1.6, 5.4, z), (-1.5, 4.95, z)], 0.13, 8), STEEL, "Chrome")
    # cab
    X0, X1, Z, TOP = 10.1, 13.35, 3.45, 10.75
    XM = (X0 + X1) / 2
    hole = [rect(1.0, 1.75, 0.2, 3, cx, 9.55) for cx in (-0.72, 0.6)]
    outline = [(X0 - XM, 4.95), (X1 - XM, 4.95), (X1 - XM, 8.1)] + ease(X1 - XM, 8.1, X1 - XM - 0.3, 8.6, 4)[1:] + [(X1 - XM - 0.3, 10.2), (X1 - XM, 10.75), (X0 - XM, 10.75)]
    for s in (-1, 1):
        k = Matrix.Translation((XM, 0, s * Z)) @ Matrix.Diagonal((1, 1, s, 1))
        m.add(move(plate(outline, 0.32, r=0.05, seg=1, holes=hole), k), GREEN, "Gloss")
        m.add(join(*[move(plate(rect(1.3, 2.05, 0.3, 2, cx, 9.55), 0.2, holes=[rect(0.94, 1.69, 0.16, 2, cx, 9.55)]), k @ at(z=0.12)) for cx in (-0.72, 0.6)]), BRASS, "Chrome")
        line = rect(2.85, 2.9, 0.25, 4, 0, 6.65)
        m.add(move(plate(line, 0.2, holes=[rect(2.65, 2.7, 0.18, 4, 0, 6.65)]), k @ at(z=0.12)), WHITE, "Paint")
        m.add(tube([(X1 + 0.05, 5.2, s * Z), (X1 + 0.3, 5.5, s * Z), (X1 + 0.3, 8.0, s * Z), (X1, 8.4, s * Z)], 0.1, 8), BRASS, "Chrome")
        m.text(XM, 6.65, s * (Z + 0.27), 2.5, 1.5, "4472", color=(232, 176, 64), turn=rot(y=0 if s > 0 else 180))
    RR = 5.4
    yc, A = 12.25 - RR, degrees(math.asin(3.75 / RR))
    top = [(sin(radians(lerp(-A, A, i / 16))) * RR, yc + cos(radians(lerp(-A, A, i / 16))) * RR) for i in range(17)]
    wall = [(-3.4, 5.07)] + [(max(-3.4, min(3.4, z)), y - 0.1) for z, y in top] + [(3.4, 5.07)]
    m.add(move(plate(wall, 0.3, r=0.04, seg=1), at(X0 + 0.12, 0, 0, ry=90)), GREEN, "Gloss")
    m.add(join(*[move(plate(oval(1.0, 1.5, 18, s * 2.75, 10.1, 3), 0.2, r=0.05, seg=1), at(X0 - 0.1, 0, 0, ry=90)) for s in (-1, 1)]), (28, 36, 50), "Glossy")
    m.add(band(X0 - 0.35, X1 + 0.55, yc, RR, 0.34, 100, 90 - A - 1, 90 + A + 1), BLACK, "Gloss")
    m.add(box(XM, 12.35, 0, 2.2, 0.42, 1.7, r=0.12, seg=2), DARK, "Gloss")
    # inside: fire door, gauges, pipes, levers, wooden floor
    m.add(box(X0 + 0.55, 5.1, 0, 0.8, 5.9, 5.0, r=0.3), DARK, "Gloss")
    m.add(box(XM + 0.3, 4.86, 0, 2.9, 0.26, 6.6, r=0.04, seg=1), (112, 72, 42), "Stud")
    fire = m.limb("Fire", (X0 + 1, 7, 0), "glow 0.65 3")
    m.add(box(X0 + 0.9, 6.3, 0, 0.22, 0.95, 1.5, r=0.08, seg=1), (196, 84, 20), "Neon", limb=fire)
    m.add(move(plate(rect(2.1, 1.5, 0.3, 4, 0, 6.78), 0.3, r=0.06, seg=1, holes=[rect(1.4, 0.86, 0.2, 4, 0, 6.78)]), at(X0 + 1.0, 0, 0, ry=90)), BLACK, "Gloss")
    for z, y, d in ((-1.3, 9.7, 1.2), (0.0, 10.0, 1.4), (1.3, 9.7, 1.2)):
        m.add(cylX(X0 + 1.0, y, z, d, 0.3, 18), BRASS, "Chrome")
        m.add(cylX(X0 + 1.06, y, z, d - 0.32, 0.28, 18), WHITE, "Flat")
        m.add(move(box(0, -0.1, 0, 0.06, d * 0.38, 0.1), at(X0 + 1.21, y, z, rx=40 * (z or 0.5))), RED, "Flat")
    m.add(join(*[tube([(X0 + 0.95, 8.4, z), (X0 + 1.25, 8.4, z), (X0 + 1.25, 8.9, z * 1.1)], 0.1, 8) for z in (-1.6, 1.6)], tube([(X0 + 1.15, 8.3, -1.9), (X0 + 1.15, 8.3, 1.9)], 0.12, 8)), BRASS, "Chrome")
    m.add(join(tube([(X0 + 1.0, 8.0, -0.2), (X0 + 1.4, 8.0, 0), (X0 + 1.5, 7.9, 1.6)], 0.12, 8), ball(X0 + 1.5, 7.9, 1.65, 0.4, n=12)), RED, "Gloss")
    # both ends: buffer beams, buffers, hooks, lamps
    for x, side in ((-12.5, -1), (13.5, 1)):
        m.add(box(x, 4.0, 0, 0.4, 1.45, 7.0, r=0.08, seg=2), RED, "Gloss")
        for s in (-1, 1):
            m.add(cylX(x + side * 0.4, 4.72, s * 2.4, 0.85, 0.55, 20, r=0.08), BLACK, "Gloss")
            m.add(join(cylX(x + side * 0.7, 4.72, s * 2.4, 0.42, 0.6, 14), move(lathe([(0, 0), (0.78, 0), (0.8, 0.12), (0.5, 0.26), (0, 0.32)], 18), at(x + side * 0.88, 4.72, s * 2.4, rz=-90 * side))), LIGHT, "Chrome")
        m.add(join(box(x + side * 0.2, 4.35, 0, 0.3, 0.75, 0.6, r=0.06, seg=1), move(tube([(0, 0, 0), (0.55, 0, 0), (0.78, 0.22, 0), (0.62, 0.52, 0)], 0.15, 8, soft=3), Matrix.Translation((x + side * 0.2, 4.72, 0)) @ Matrix.Diagonal((side, 1, 1, 1)))), DARK, "Chrome")
    m.text(-12.74, 4.72, 0.97, 1.12, 0.8, "4472", color=(232, 176, 64), turn=rot(y=-90))
    m.text(-12.74, 4.72, -0.97, 0.8, 0.8, "No", color=(232, 176, 64), turn=rot(y=-90))
    for s in (-1, 1):
        m.add(join(cyl(-12.0, 5.3, s * 2.5, 0.75, 0.85, 14, r=0.08, seg=1), cyl(-12.0, 6.1, s * 2.5, 0.5, 0.35, 12, r=0.08, seg=1), cylX(-12.36, 5.75, s * 2.5, 0.56, 0.3, 14)), WHITE, "Gloss")
        m.add(cylX(-12.5, 5.75, s * 2.5, 0.4, 0.14, 16), (250, 214, 130), "Glossy")
    tidy(m)


def disk_wheel(d, holes, r, w=0.5):
    """a driving wheel made of a disk with round holes, like on the big American engines -> (its middle, its tyre)"""
    r2 = d / 2 - 0.36
    ring = []
    for i in range(holes):
        a = 360 / holes * (i + 0.5)
        if abs(a - 180) < 25: continue # the crank
        ring.append([(cos(radians(a)) * r2 * 0.68 + cos(2 * pi * k / 6) * 0.2 * d / 3.1, sin(radians(a)) * r2 * 0.68 + sin(2 * pi * k / 6) * 0.2 * d / 3.1) for k in range(6)])
    mid = join(plate(circle(d - 0.42, 24), w * 0.8, holes=ring), cylZ(0, 0, 0.1, 0.8, w * 0.9, 14), cylZ(-r, 0, 0.1, 0.66, w * 0.9, 12))
    tyre = lathe([(d / 2 - 0.26, -w / 2 - 0.2), (d / 2 + 0.12, -w / 2 - 0.2), (d / 2 + 0.12, -w / 2), (d / 2, -w / 2), (d / 2, w / 2), (d / 2 - 0.26, w / 2)], 30, close=True)
    return mid, move(tyre, rot(x=90))


# BIG BOI 4014: the giant with two sets of driving wheels, 1941
@item("bigboi", "Big Boi 4014", "Trains", "Legendary", yaw=32, row=20)
def bigboi(m):
    BLACK, GRAPHITE, GREY, BRASS, WHITE, RED = (32, 34, 42), m.tone((118, 121, 128), (104, 119, 138)), (74, 78, 90), (206, 138, 36), (226, 224, 216), (156, 18, 24)
    PALE, ROD = (150, 155, 164), (158, 163, 172)
    bed(m, 28, 1.95, 11, (98, 66, 44), rail=(112, 92, 84))
    WY, D, YB, TIME = 3.55, 3.1, 8.85, 5
    A, B = (-8.0, -4.8, -1.6), (4.0, 7.2, 10.4)
    for tag, xs in (("Front", A), ("Back", B)): engine(m, tag, xs, 1, WY, D, 9, 0.62, 3.5, TIME, BLACK, PALE, rods=ROD, make=disk_wheel)
    for i, x in enumerate((-12.0, 13.0)):
        L = m.limb("Small" + str(i + 1), (x, 2.88, 0), "spin z %.3g" % (TIME * 1.76 / D))
        w = join(cylZ(0, 0, 0, 1.76, 0.44, 24), cylZ(0, 0, -0.3, 2.0, 0.16, 24))
        m.add(join(move(copy(w), (x, 2.88, 2.0)), move(w, at(x, 2.88, -2.0, ry=180))), PALE, "Gloss", limb=L)
        m.add(join(cylZ(x, 2.88, 0, 0.5, 4.8, 12), *[cylZ(x, 2.88, s * 2.12, 1.16, 0.3, 18) for s in (-1, 1)]), BLACK, "Gloss", limb=L)
    # frames, trailing truck
    m.add(box(0.2, 2.95, 0, 26.0, 3.2, 2.8, r=0.1, seg=1), (40, 42, 50), "Smooth")
    m.add(box(-0.6, 5.4, 0, 22.8, 1.4, 4.0, r=0.1, seg=1), (40, 42, 50), "Smooth")
    for s in (-1, 1): m.add(join(box(12.9, 3.5, s * 2.75, 2.2, 0.5, 0.4, r=0.1, seg=1), box(13.0, 2.5, s * 2.75, 0.85, 1.1, 0.5, r=0.12, seg=1)), GREY, "Gloss")
    # cylinders with light faces, slide bars, valve gear
    for x in (-10.75, 1.3):
        for s in (-1, 1):
            z = s * 3.02
            m.add(join(cylX(x, WY, z, 2.0, 2.0, 24), cylX(x, 5.05, z, 1.35, 2.0, 20), box(x, 3.6, s * 2.72, 1.96, 2.0, 1.5, r=0.1, seg=1), box(x, 3.7, z, 1.9, 1.3, 1.96, r=0.2, seg=2)), BLACK, "Gloss")
            m.add(join(cylX(x - 1.06, WY, z, 1.72, 0.26, 22), cylX(x - 1.06, 5.05, z, 1.1, 0.26, 18), cylX(x + 1.06, WY, z, 1.2, 0.26, 18), cylX(x + 1.06, 5.05, z, 0.8, 0.26, 14)), PALE, "Chrome")
            m.add(join(*[box(x + 2.5, WY + y, z, 2.9, 0.18, 0.36) for y in (-0.72, 0.54)], box(x + 3.8, WY + 0.6, s * 3.0, 0.24, 1.9, 0.4), box(x + 3.05, 5.0, z, 4.0, 0.2, 0.2), move(box(0, -0.75, 0, 0.3, 1.5, 0.2, r=0.04, seg=1), at(x + 5.0, 5.35, z, rz=16))), PALE, "Chrome")
    # boiler: black with bands, graphite smokebox, in front the round door
    m.add(move(lathe([(0, -6.7), (2.82, -6.7), (2.95, 3.0), (2.95, 11.1), (0, 11.1)], 40), at(0, YB, 0, rz=-90)), BLACK, "Gloss")
    m.add(join(*[cylX(x, YB, 0, 6.04 if x > 0 else 5.95, 0.2, 40) for x in (-4.2, -1.4, 1.4, 4.4, 7.6)]), (62, 66, 78), "Gloss")
    m.add(cylX(-8.8, YB, 0, 5.74, 4.7, 40, r=0.12, seg=1), GRAPHITE, "Gloss")
    m.add(join(cylX(-6.42, YB, 0, 5.95, 0.3, 40), cylX(-9.0, YB, 0, 5.84, 0.18, 40)), GREY, "Gloss")
    F = -11.15
    m.add(move(lathe([(0, 0), (2.5, 0), (2.5, 0.16), (2.2, 0.36), (1.4, 0.62), (0, 0.78)], 40), at(F, YB, 0, rz=90)), GRAPHITE, "Gloss")
    m.add(spin(cylX(F - 0.05, YB + 2.66, 0, 0.26, 0.24, 6), 20, "x", (0, YB, 0), 9), PALE, "Chrome")
    m.add(move(tube([(F - 0.3, 1.35, 2.0), (F - 0.52, 1.35, 1.4), (F - 0.66, 1.35, 0), (F - 0.52, 1.35, -1.4), (F - 0.3, 1.35, -2.0)], 0.14, 6, soft=2), (0, YB, 0)), GREY, "Chrome")
    # walkway with a light edge
    for s in (-1, 1):
        m.add(box(-0.2, 7.15, s * 3.0, 21.8, 0.24, 1.3), BLACK, "Gloss")
        m.add(box(-0.2, 7.1, s * 3.68, 21.84, 0.34, 0.16), PALE, "Chrome")
        m.add(join(*[move(box(0, -0.8, 0, 0.18, 0.9, 0.7), at(x, 7.1, s * 3.05, rx=s * 18)) for x in (-9.0, 3.0)]), BLACK, "Gloss")
    # handrail and sand pipes on the boiler
    def on(x, a, out, s): return V(x, YB + sin(radians(a)) * (2.94 + out), s * cos(radians(a)) * (2.94 + out))
    for s in (-1, 1):
        m.add(join(tube([on(-10.9, 44, 0.32, s), on(10.9, 44, 0.32, s)], 0.1, 6), *[tube([on(x, 44, -0.4, s), on(x, 44, 0.36, s)], 0.09, 5) for x in (-10.4, -6.6, -2.7, 1.2, 5.1, 9.0)]), PALE, "Chrome")
        m.add(join(*[tube([on(x, 66, 0.08, s), on(x + 0.2, 30, 0.1, s), on(x + 0.5, -20, 0.1, s)], 0.12, 5, soft=3) for x in (-4.6, -3.2, 3.2, 4.9)]), GREY, "Chrome")
    # steel plugs on the firebox side
    for when, n in ((m.real("count"), 6), (m.fake("count"), 5)):
        q = [move(cylZ(0, 0, 0.02, 0.62, 0.28, 14), Matrix.Translation(on(lerp(5.0, 10.2, i / (n - 1)), 16, 0, s)) @ rot(y=0 if s > 0 else 180) @ rot(x=-16)) for i in range(n) for s in (-1, 1)]
        m.add(join(q), PALE, "Chrome", when=when)
    # pipes and air tanks under the walkway
    for s in (-1, 1):
        z = s * 3.05
        m.add(tube([(-9.0, 7.6, s * 2.5), (-9.1, 6.9, z), (-9.9, 6.3, z), (-10.7, 5.5, z)], 0.5, 12, soft=4), GREY, "Gloss")
        m.add(tube([(-8.0, 7.0, s * 2.6), (-7.0, 6.55, z), (-5.6, 5.9, z), (-3.0, 5.72, z), (-0.4, 5.72, z), (0.7, 5.6, z), (1.3, 5.2, z)], 0.42, 12, soft=4), GREY, "Gloss")
        m.add(join(cylX(-2.7, 6.68, z, 1.0, 4.6, 20, r=0.16, seg=2), cylX(2.6, 6.68, z, 1.0, 4.2, 20, r=0.16, seg=2)), BLACK, "Gloss")
        m.add(join(*[cylX(x, 6.68, z, 1.12, 0.18, 20) for x in (-4.3, -1.1, 1.2, 4.0)]), PALE, "Chrome")
        # the plate with the name under the firebox
        m.add(box(8.0, 5.45, s * 2.7, 5.2, 1.6, 1.2, r=0.08, seg=1), GREY, "Gloss")
        m.add(box(8.0, 5.6, s * 3.28, 4.6, 1.3, 0.14, r=0.05, seg=1), (24, 26, 33), "Gloss")
        m.text(8.0, 6.25, s * 3.4, 4.2, 1.15, "BIG BOI", "BIG BIO", color=WHITE, turn=rot(y=0 if s > 0 else 180))
    # on top: chimney box, sand boxes, dome, valves
    m.add(join(box(-8.7, 11.2, 0, 3.0, 1.05, 1.9, r=0.25, seg=2), box(-8.7, 12.15, 0, 3.2, 0.22, 2.1, r=0.06, seg=1)), GRAPHITE, "Gloss")
    m.add(join(*[cyl(-8.7 + x, 12.2, 0, 1.0, 0.24, 18) for x in (-0.72, 0.72)]), (44, 44, 50), "Smooth")
    for x in (-3.9, 4.05): m.add(join(box(x, 11.0, 0, 3.4, 1.2, 2.5, r=0.42, seg=2), box(x, 12.1, 0, 2.3, 0.26, 1.4, r=0.1, seg=1)), BLACK, "Gloss")
    m.add(cyl(0.0, 11.4, 0, 1.9, 0.75, 26, r=0.25, seg=2), BLACK, "Gloss")
    m.add(join(*[cyl(x, 11.5, 0, 0.55, 0.95, 12, r=0.1, seg=1) for x in (7.0, 7.8, 8.6)]), BRASS, "Chrome")
    m.add(cylZ(9.7, 11.95, 0, 0.8, 1.7, 18, r=0.12, seg=1), GREY, "Gloss")
    # front: beam, pilot with slots, coupler, steps
    m.add(box(-13.0, 4.55, 0, 1.0, 0.85, 7.2, r=0.1, seg=1), BLACK, "Gloss")
    m.add(box(-13.52, 4.86, 0, 0.12, 0.2, 7.0), PALE, "Chrome")
    slots = [[(z - 0.17, 0.3), (z + 0.17, 0.3), (z + 0.17, 1.72), (z - 0.17, 1.72)] for z in (-2.75, -2.2, -1.65, -1.1, 1.1, 1.65, 2.2, 2.75)]
    m.add(move(plate([(-3.15, 0), (3.15, 0), (3.4, 2.3), (-3.4, 2.3)], 0.32, holes=slots), at(-13.62, 2.3, 0, ry=-90) @ rot(x=-9)), GREY, "Gloss")
    m.add(box(-13.25, 2.45, 0, 0.6, 2.1, 5.9), (24, 26, 33), "Smooth")
    m.add(join(box(-13.75, 3.35, 0, 0.7, 0.95, 1.3, r=0.12, seg=1), box(-13.95, 3.5, 0.24, 0.45, 0.6, 0.5, r=0.1, seg=1), box(-13.9, 3.5, -0.32, 0.36, 0.6, 0.34)), PALE, "Chrome")
    for s in (-1, 1): m.add(join(*[box(-13.0, y, s * 3.5, 0.6, 0.16, 0.8) for y in (2.9, 3.75)], *[box(-13.0, 2.84, s * 3.5 + z, 0.3, 1.8, 0.12) for z in (-0.4, 0.4)]), GREY, "Gloss")
    # the shield with two louver doors
    m.add(box(-12.3, 5.3, 0, 1.5, 2.7, 5.0, r=0.16, seg=2), BLACK, "Gloss")
    for s in (-1, 1):
        m.add(box(-13.06, 5.55, s * 1.2, 0.16, 1.75, 1.7, r=0.05, seg=1), GREY, "Gloss")
        m.add(row(move(box(0, -0.09, 0, 0.12, 0.2, 1.36), at(-13.16, 5.86, s * 1.2, rz=-25)), 5, (0, 0.29, 0)), (24, 26, 33), "Gloss")
        m.add(move(plate([(-13.0, 5.3), (-11.5, 5.3), (-11.5, 8.0), (-12.3, 8.0)], 0.3, r=0.05, seg=1), (0, 0, s * 2.95)), BLACK, "Gloss")
        m.add(tube([(-13.1, 5.35, s * 3.35), (-13.05, 7.6, s * 3.2), (-12.75, 8.75, s * 3.05), (-12.1, 9.0, s * 3.0), (-11.5, 8.6, s * 3.0), (-11.2, 7.3, s * 3.1)], 0.12, 7, soft=3), PALE, "Chrome")
        m.add(tube([(-12.95, 7.95, s * 1.2), (-12.9, 9.1, s * 1.2), (-12.5, 9.45, s * 1.25), (-11.7, 9.45, s * 1.5)], 0.11, 7, soft=3), PALE, "Chrome")
    # the name plate and the headlight above it
    m.add(box(-13.12, 7.36, 0, 0.18, 0.86, 2.7, r=0.07, seg=1), BRASS, "Chrome")
    m.add(box(-13.18, 7.45, 0, 0.18, 0.68, 2.5, r=0.04, seg=1), (24, 26, 33), "Gloss")
    m.text(-13.32, 7.79, 0, 2.2, 0.62, "BIG BOI", "BIG BIO", color=WHITE, turn=rot(y=-90))
    light = m.limb("Headlight", (-12.9, 8.85, 0), "glow 0.65 4")
    for when, z in ((m.real("seams"), 0), (m.fake("seams"), 0.62)):
        m.add(join(cylX(-12.4, 8.85, z, 1.3, 1.0, 24, r=0.1, seg=1), box(-12.4, 7.9, z, 0.7, 0.6, 0.7)), BLACK, "Gloss", when=when)
        m.add(move(lathe([(0.48, 0), (0.72, 0), (0.72, 0.24), (0.6, 0.32), (0.48, 0.24)], 24, close=True), at(-12.82, 8.85, z, rz=90)), PALE, "Chrome", when=when)
        m.add(cylX(-12.9, 8.85, z, 1.04, 0.24, 22), (214, 164, 84), "Neon", limb=light, when=when)
    # bell between two slanted number boards, small signal lamps
    bell = m.limb("Bell", (-11.75, 12.35, 0), "turn x 15 3")
    m.add(move(lathe([(0, 0.18), (0.4, 0.05), (0.62, -0.02), (0.6, 0.1), (0.42, 0.42), (0.34, 0.8), (0.2, 0.98), (0, 1.02)], 24), (-11.75, 11.3, 0)), BRASS, "Chrome", limb=bell)
    m.add(ball(-11.75, 11.34, 0, 0.3, n=10), RED, "Chrome", limb=bell)
    m.add(join(tube([(-11.75, 11.2, -0.82), (-11.75, 12.35, -0.82), (-11.75, 12.35, 0.82), (-11.75, 11.2, 0.82)], 0.1, 6), box(-11.5, 11.05, 0, 0.8, 0.3, 2.0, r=0.06, seg=1)), GREY, "Chrome")
    for s in (-1, 1):
        k = at(-11.35, 11.75, s * 1.9, ry=-90 + s * 32)
        m.add(move(box(0, -0.45, 0, 2.0, 0.9, 0.36, r=0.06, seg=1), k), (24, 26, 33), "Gloss")
        m.add(move(letters("4014", 0.62, 0.07), k @ at(z=0.17)), WHITE, "Flat")
        m.add(box(-11.0, 10.4, s * 1.8, 0.4, 1.2, 0.4), GREY, "Gloss")
        m.add(cylX(-11.45, 10.75, s * 2.35, 0.6, 0.5, 16, r=0.08, seg=1), GREY, "Gloss")
        m.add(ball(-11.72, 10.75, s * 2.35, 0.26, 0.44, 0.44, 12), (30, 130, 110), "Glossy")
    # cab
    X0, X1, Z, TOP = 10.85, 13.95, 3.5, 11.2
    XM = (X0 + X1) / 2
    hole = rect(2.0, 1.7, 0.2, 3, 0, 9.75)
    for s in (-1, 1):
        k = Matrix.Translation((XM, 0, s * Z)) @ Matrix.Diagonal((1, 1, s, 1))
        m.add(move(plate([(X0 - XM, 5.2), (X1 - XM, 5.2), (X1 - XM, TOP), (X0 - XM, TOP)], 0.32, r=0.05, seg=1, holes=[hole]), k), BLACK, "Gloss")
        m.add(move(plate(rect(2.4, 2.1, 0.3, 3, 0, 9.75), 0.2, holes=[rect(1.94, 1.64, 0.18, 3, 0, 9.75)]), k @ at(z=0.12)), PALE, "Chrome")
        m.add(move(box(0, 8.9, 0, 0.14, 1.7, 0.14), k), PALE, "Chrome")
        m.add(move(box(0, 5.3, 0, X1 - X0 - 0.4, 3.3, 0.1), k @ at(z=-0.19)), (58, 104, 70), "Paint")
        m.text(XM, 7.2, s * (Z + 0.23), 2.6, 1.6, "4014", color=WHITE, turn=rot(y=0 if s > 0 else 180))
        m.add(tube([(X1, 5.4, s * Z), (X1 + 0.14, 5.6, s * Z), (X1 + 0.14, 8.2, s * Z), (X1, 8.4, s * Z)], 0.1, 6), PALE, "Chrome")
    RR = 6.2
    yc, a0 = 12.35 - RR, degrees(math.asin(3.75 / RR))
    top = [(sin(radians(lerp(-a0, a0, i / 14))) * RR, yc + cos(radians(lerp(-a0, a0, i / 14))) * RR) for i in range(15)]
    m.add(move(plate([(-3.45, 5.27)] + [(max(-3.45, min(3.45, z)), y - 0.1) for z, y in top] + [(3.45, 5.27)], 0.3), at(X0 + 0.12, 0, 0, ry=90)), BLACK, "Gloss")
    m.add(join(*[move(plate(rect(0.62, 1.3, 0.15, 2, s * 3.12, 10.2), 0.2), at(X0 - 0.09, 0, 0, ry=90)) for s in (-1, 1)]), (28, 36, 50), "Glossy")
    m.add(band(X0 - 0.3, X1 + 0.25, yc, RR, 0.32, 84, 90 - a0 - 1, 90 + a0 + 1), BLACK, "Gloss")
    m.add(box(XM, 12.45, 0, 1.7, 0.36, 1.8, r=0.1, seg=1), GREY, "Gloss")
    # inside: black wall with red valve wheels, gauges, fire door, two seats
    m.add(box(X0 + 0.55, 5.3, 0, 0.8, 6.2, 5.2, r=0.25, seg=2), GREY, "Gloss")
    m.add(box(XM + 0.2, 5.05, 0, 3.0, 0.26, 6.7), (112, 72, 42), "Stud")
    fire = m.limb("Fire", (X0 + 1, 7, 0), "glow 0.65 3")
    m.add(box(X0 + 0.92, 6.05, 0, 0.2, 0.95, 1.5), (196, 84, 20), "Neon", limb=fire)
    m.add(move(plate(rect(2.1, 1.5, 0.3, 3, 0, 6.52), 0.3, holes=[rect(1.4, 0.86, 0.2, 3, 0, 6.52)]), at(X0 + 1.03, 0, 0, ry=90)), BLACK, "Gloss")
    for z, y in ((-1.8, 7.9), (-0.9, 8.1), (0.9, 8.1), (1.8, 7.9), (-1.9, 9.1), (1.9, 9.1)):
        m.add(join(move(tube([(0, cos(2 * pi * k / 10) * 0.3, sin(2 * pi * k / 10) * 0.3) for k in range(10)], 0.085, 5, closed=True), (X0 + 1.3, y, z)), cylX(X0 + 1.1, y, z, 0.16, 0.5, 6), box(X0 + 1.3, y - 0.05, z, 0.1, 0.1, 0.6)), RED, "Gloss")
    for z, y, d in ((-0.8, 9.6, 1.1), (0.55, 9.75, 1.4)):
        m.add(cylX(X0 + 1.0, y, z, d, 0.3, 18), BRASS, "Chrome")
        m.add(cylX(X0 + 1.06, y, z, d - 0.3, 0.28, 18), WHITE, "Flat")
        m.add(move(box(0, -0.1, 0, 0.06, d * 0.38, 0.1), at(X0 + 1.21, y, z, rx=40 * z)), RED, "Flat")
    m.add(tube([(X0 + 1.1, 8.8, -1.6), (X0 + 1.25, 8.75, 0), (X0 + 1.1, 8.8, 1.6)], 0.1, 6), BRASS, "Chrome")
    for s in (-1, 1): m.add(join(box(XM + 0.75, 6.7, s * 2.55, 1.2, 0.35, 1.2, r=0.12, seg=1), box(XM + 0.75, 5.3, s * 2.55, 0.35, 1.5, 0.35)), (112, 72, 42), "Stud")
    # the back
    m.add(box(13.95, 4.35, 0, 0.36, 0.88, 7.0, r=0.08, seg=1), BLACK, "Gloss")
    m.add(join(box(14.05, 4.45, 0, 0.3, 0.7, 1.1), *[box(14.05, 4.6, s * 2.4, 0.3, 0.4, 0.7, r=0.08, seg=1) for s in (-1, 1)]), PALE, "Chrome")
    tidy(m)
