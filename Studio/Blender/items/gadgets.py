"""Gadgets: handheld games, watches, cameras. Photos: References/Item Photos/<Name>"""
from rof import *
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(HERE, "items"))
from consoles import Pot, side, corner, munchy, cube, GREEN, CUBES, STEEL, LIGHT, INK, WHITE # the small tools live in consoles.py


# ------------------------------------------------------------------ SWYTCH NEON: the handheld in its dock (2017)
def pill(h):
    """our sign: a slide switch"""
    return join(plate(rect(h * 1.9, h, h * 0.5, 8), 0.1, holes=[rect(h * 1.62, h * 0.72, h * 0.36, 8)]), plate(circle(h * 0.5, 20, h * 0.42, 0), 0.1))
@item("swytch", "Swytch Neon", "Handheld games", "Legendary", yaw=18, row=17)
def swytch(m):
    BLACK, TAB, SKY, RED = (40, 40, 45), (26, 26, 30), (34, 150, 204), m.tone((206, 50, 58), (208, 66, 50))
    Y, F = 5.75, 0.82 # middle of the tablet, its front
    # the dock: low in front, high behind, with a slot
    m.add(side(corner([(3.0, 0, 0.2), (3.0, 0.9, 0.3), (1.9, 2.0, 0.25), (0.98, 2.0, 0.1), (0.98, 1.0), (-0.98, 1.0), (-0.98, 7.6, 0.15), (-2.7, 7.6, 0.6), (-3.2, 0, 0.2)], 4), 14.4, r=0.14, seg=2), BLACK, "Smooth")
    # name and lamp on the slope of the lip
    lip = at(0, 1.45, 2.45, rx=-45)
    m.text(*(lip @ V(0, 0.02, 0.06)), 5.4, 0.98, "SWYTCH", "SWYCTH", color=WHITE, turn=rot(x=-45))
    m.add(move(pill(0.72), lip @ at(-4.4, 0, 0.03)), (208, 52, 60), "Flat")
    lamp = m.limb("Lamp", (6.2, 0.6, 3.0), "glow 0.3 3")
    m.add(box(6.2, 0.36, 2.96, 0.6, 0.24, 0.16, r=0.04), (36, 170, 60), "Neon", limb=lamp)
    # the tablet
    m.add(box(0, Y - 4.7, 0, 16.1, 9.4, 1.6, r=0.18), TAB, "Smooth")
    m.add(move(plate(rect(15.5, 8.8, 0.3), 0.12, r=0.04), (0, Y, F)), (17, 17, 21), "Smooth")
    m.add(join([box(x, Y + 4.62, z, 1.4, 0.2, 0.3, r=0.06) for x, z in ((-6.2, 0.2), (5.2, 0.1))] + [box(-1.8 + 0.72 * i, Y + 4.6, -0.2, 0.42, 0.18, 0.7, r=0.04) for i in range(6)]), (12, 12, 15), "Smooth", small=True)
    # the game: all layers flat, 0.05 apart
    S = at(0, Y + 0.05, F + 0.07); W, H = 6.3, 3.55
    pot = Pot(m)
    def lay(o, k, c, **kw): pot.add(move(o, S @ at(0, 0, 0.05 * k)), c, "Flat", **kw)
    def hill(pts): return plate(curve(pts, 6) + [(pts[-1][0], -H), (pts[0][0], -H)], 0.1)
    lay(plate(rect(2 * W, 2 * H), 0.12), 0, (72, 166, 226))
    lay(plate(rect(2 * W, 2.6, 0, 1, 0, -0.6), 0.1), 1, (128, 200, 236))
    lay(plate(circle(1.5, 24, 4.7, 2.3), 0.1), 1, (250, 214, 84))
    lay(hill([(-W, 0.2), (-4.6, 0.9), (-2.4, -0.7), (-0.4, -1.4), (1.6, -0.3), (3.6, 0.4), (W, -0.8)]), 2, (70, 160, 128))
    lay(hill([(-W, -1.4), (-3.4, -0.9), (-0.6, -1.9), (2.4, -1.7), (4.6, -0.8), (W, -1.2)]), 3, (52, 136, 74))
    lay(plate(rect(2 * W, 1.35, 0, 1, 0, -H + 0.675), 0.1), 4, (146, 86, 44))
    lay(plate(rect(2 * W, 0.45, 0, 1, 0, -2.42), 0.1), 5, (92, 190, 60))
    lay(join([plate([(x * 0.7 - 6.25, -2.5), (x * 0.7 - 6.0, -2.95), (x * 0.7 - 5.8, -2.95), (x * 0.7 - 5.6, -2.5)], 0.1) for x in range(18)]), 4.6, (92, 190, 60))
    for x, y, w in ((1.9, -0.2, 2.8),):
        lay(plate(rect(w, 0.62, 0.08, 2, x, y), 0.1), 5, (146, 86, 44)); lay(plate(rect(w, 0.24, 0.08, 2, x, y + 0.26), 0.1), 6, (92, 190, 60))
    lay(join([plate(rect(0.5, 0.2, 0, 1, x, y), 0.1) for x, y in ((-5.2, -3.1), (-3.0, -3.3), (-0.4, -3.05), (2.4, -3.25), (5.0, -3.1))]), 5, (112, 62, 32))
    for when, n in ((m.real("count"), 6), (m.fake("count"), 5)):
        for i in range(n):
            t = i / (n - 1); x, y = -2.3 + 5.6 * t, 0.9 + 1.35 * sin(pi * (0.12 + 0.76 * t))
            lay(plate(circle(0.76, 18, x, y), 0.1), 6, (184, 110, 20), when=when); lay(plate(circle(0.58, 18, x, y), 0.1), 7, (252, 200, 48), when=when); lay(plate(rect(0.12, 0.3, 0, 1, x, y), 0.1), 8, (184, 110, 20), when=when)
    cloud = m.limb("Cloud", (S @ V(-3.6, 2.4, 0))[:], "slide x 0.9 11")
    lay(join(plate(oval(2.6, 0.7, 24, -3.7, 2.2), 0.1), move(plate(circle(1.0, 18, -4.0, 2.5), 0.1), (0, 0, 0.012)), move(plate(circle(0.8, 18, -3.2, 2.45), 0.1), (0, 0, 0.024))), 4, (244, 248, 250), limb=cloud)
    hop = m.limb("Hop", (S @ V(-3.7, -1.2, 0))[:], "slide y 1.5 2.4 pulse")
    munchy(pot, S @ at(-3.7, -1.1, 0.42), 1.95, 34, limb=hop)
    walk = m.limb("Walk", (S @ V(3.9, -1.7, 0))[:], "slide x 0.8 6")
    cube(pot, S @ at(3.9, -1.58, 0.42), 1.12, CUBES[3], limb=walk)
    # the two side controllers: outside round, inside straight
    for s in (-1, 1):
        shape = corner([(s * 8.12, Y - 4.7), (s * 11.1, Y - 4.7, 2.7), (s * 11.1, Y + 4.7, 2.7), (s * 8.12, Y + 4.7)], 8)
        m.add(plate(shape, 1.9, r=0.34, seg=3), SKY if s < 0 else RED, "Smooth")
        m.add(box(s * 8.06, Y - 4.4, 0, 0.2, 8.8, 1.0), INK, "Smooth")
        key = corner([(s * 8.7, Y + 3.9), (s * 8.7, Y + 4.95), (s * 11.35, Y + 4.95, 2.8), (s * 11.35, Y + 1.6), (s * 10.6, Y + 1.6)], 8)
        m.add(move(plate(key, 0.8, r=0.12, seg=2), (0, 0, -0.35)), (30, 30, 34), "Smooth")
    G = 0.95 # front of the controllers
    def stick(x, y, limb=None, when=None):
        m.add(move(lathe([(0, 0), (1.02, 0), (0.98, 0.14), (0.62, 0.2), (0.5, 0.5), (0, 0.5)], 28), at(x, y, G - 0.04, rx=90)), (24, 24, 28), "Smooth", when=when)
        m.add(move(lathe([(0, 0.3), (0.55, 0.3), (0.9, 0.62), (0.94, 0.78), (0.84, 0.92), (0.6, 0.86), (0, 0.8)], 28), at(x, y, G, rx=90)), (52, 52, 58), "Smooth", limb=limb, when=when)
    def button(x, y, d=0.8, h=0.3): return cylZ(x, y, G, d, h * 2, r=0.1)
    lean = m.limb("Stick", (-9.55, Y + 2.0, G), "turn x 11 4; turn y 11 5.5")
    stick(-9.55, Y + 2.0, limb=lean)
    m.add(join([button(-9.55 + x, Y - 0.75 + y) for x, y in ((0, 0.85), (0.85, 0), (0, -0.85), (-0.85, 0))]), (34, 34, 38), "Smooth")
    m.add(join([move(plate(poly(3, 0.36, 90 - 90 * k), 0.06), (-9.55 + x, Y - 0.75 + y, G + 0.31)) for k, (x, y) in enumerate(((0, 0.85), (0.85, 0), (0, -0.85), (-0.85, 0)))]), (190, 194, 200), "Flat", small=True)
    m.add(join(box(-8.85, Y + 3.62, G, 0.72, 0.2, 0.3, r=0.04), box(-9.1, Y - 3.05, G, 0.72, 0.72, 0.36, r=0.08)), INK, "Smooth")
    m.add(join(box(8.85, Y + 3.62, G, 0.76, 0.2, 0.3, r=0.04), box(8.85, Y + 3.34, G, 0.2, 0.76, 0.28, r=0.04)), INK, "Smooth")
    for when, up, down in ((m.real("seams"), Y + 1.75, Y - 1.3), (m.fake("seams"), Y - 0.75, Y + 2.0)):
        q = ((0, 0.85, "X"), (0.85, 0, "A"), (0, -0.85, "B"), (-0.85, 0, "Y"))
        m.add(join([button(9.55 + x, up + y) for x, y, _ in q]), (34, 34, 38), "Smooth", when=when)
        m.add(join([move(letters(c, 0.4, 0.05), (9.55 + x, up + y, G + 0.29)) for x, y, c in q]), (216, 220, 226), "Flat", when=when, small=True)
        stick(9.55, down, when=when)
    m.add(cylZ(9.1, Y - 3.35, G, 0.9, 0.3, r=0.06), (150, 152, 160), "Smooth"); m.add(cylZ(9.1, Y - 3.35, G, 0.62, 0.42, r=0.05), INK, "Smooth")
    # behind: vents, our sign, the name of this edition, keys of the controllers
    m.add(move(plate(rect(12.4, 5.2, 0.4), 0.2, r=0.06), at(0, 3.6, -2.98, rx=3.8)), (52, 52, 58), "Smooth")
    back = at(0, 3.6, -3.1, rx=3.8) @ rot(y=180)
    m.add(move(pill(1.5), back @ at(0, 1.05, 0.02)), (208, 52, 60), "Flat")
    m.text(*(back @ V(0, -0.95, 0.07)), 8.2, 1.1, "NEON EDITION", color=(120, 200, 236), turn=back.to_3x3().to_4x4())
    m.add(join([box(-3.6 + 1.2 * i, Y + 2.45, -0.86, 0.7, 1.5, 0.2, r=0.06) for i in range(7)]), (12, 12, 15), "Smooth")
    for s, c in ((-1, SKY), (1, RED)):
        m.add(join([cylZ(s * 9.6, Y + 3.0, -0.95, 0.7, 0.3, r=0.08)] + [box(s * 9.6, Y - 3.2 + 0.9 * k, -0.95, 1.5, 0.4, 0.2, r=0.06) for k in range(3)]), (30, 30, 34), "Smooth")
    pot.__exit__(None)


# ------------------------------------------------------------------ CASSIO F-19: the digital watch of 1989
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg", "S": "afgcd", "U": "bcdef", "A": "abcefg", "F": "aefg", "R": "abcefg", "M": "abcef", "O": "abcdef"}
def digit(c, w, h, t, cx=0, cy=0, depth=0.08):
    """one number out of seven bars like on a liquid crystal display. Front face at z = depth / 2"""
    def bar(x0, y0, x1, y1): # with pointed ends
        a, b = Vector((x0, y0)), Vector((x1, y1)); u = (b - a).normalized(); n = Vector((-u.y, u.x)) * t / 2
        a, b = a + u * 0.05 * t, b - u * 0.05 * t; k = u * t / 2
        return plate([a + Vector((cx, cy)), a + k + n + Vector((cx, cy)), b - k + n + Vector((cx, cy)), b + Vector((cx, cy)), b - k - n + Vector((cx, cy)), a + k - n + Vector((cx, cy))], depth)
    x, y = (w - t) / 2, (h - t) / 2
    B = {"a": (-x, y, x, y), "b": (x, y, x, 0), "c": (x, 0, x, -y), "d": (-x, -y, x, -y), "e": (-x, 0, -x, -y), "f": (-x, y, -x, 0), "g": (-x, 0, x, 0)}
    return join([bar(*B[s]) for s in SEG[c]])
def ribbon(path, widths, t, lift=0, r=0.12):
    """a strap along (z, y) points: widths = one per point, t = thickness, lift = how far it lies outside of the path"""
    P = [Vector((p[0], p[1])) for p in path]; n = len(P); rings = []
    for i, p in enumerate(P):
        u = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); out = Vector((u.y, -u.x)) # the outside, when the way goes over the top and down behind
        w = widths[i] / 2
        rings.append([(x, p.y + out.y * (lift + e), p.x + out.x * (lift + e)) for x, e in ((-w, r), (-w, t - r), (-w + r, t), (w - r, t), (w, t - r), (w, r), (w - r, 0), (-w + r, 0))])
    return loft(rings)
@item("cassio", "Cassio F-19", "Watches", "Common", yaw=22, row=14)
def cassio(m):
    RESIN, GLASS, BLUE, YELLOW, LCD, DARK = (36, 36, 40), (16, 16, 20), (22, 88, 184), (232, 184, 56), m.tone((136, 152, 114), (150, 154, 100)), (30, 34, 32)
    A = at(0, 9.0, 2.9, rx=-9) # the middle of the case, leaning back a little
    def on(o, z=0, x=0, y=0): return move(o, A @ at(x, y, z))
    pot = Pot(m)
    # wood foot and cushion
    m.add(box(0, 0, -0.9, 10.4, 1.15, 8.6, r=0.3), (112, 58, 32), "Smooth")
    m.add(box(0, 1.0, -0.9, 9.0, 0.5, 7.2, r=0.2), (142, 78, 44), "Smooth")
    loop = curve([(-0.5, 5.75), (-2.6, 6.55), (-5.3, 6.1), (-7.5, 4.0), (-8.35, 0.9), (-7.9, -2.4), (-6.2, -5.0), (-3.6, -6.5), (-0.7, -6.6)], 6)
    way = [(p.x, p.y) for p in loop]
    inner = [(p[0] * 0.98 - 0.1, p[1] * 0.985 - 0.02) for p in way]
    m.add(on(side([(-1.15, 4.6)] + inner[2:-2] + [(-1.15, -5.0)], 8.6, r=0.7, seg=3)), (206, 198, 178), "Smooth")
    # the strap: wide at the case, narrow behind
    n = len(way); cutAt = 27 # there the tail goes through the buckle
    width = [lerp(7.0, 5.0, min(1, i / 20)) if i < 24 else lerp(5.0, 7.0, max(0, (i - 34) / 14)) for i in range(n)]
    m.add(on(ribbon(way, width, 0.6)), RESIN, "Smooth")
    m.add(on(ribbon(way[16:33], [4.86] * 17, 0.46, lift=0.6)), (44, 44, 49), "Smooth") # the tail lies on top of it
    m.add(on(join([ribbon(way[a:a + 2], [width[a] - 0.5] * 2, 0.22, lift=0.55, r=0.05) for a in (2, 4, 6)] + [ribbon(way[a:a + 2], [width[a] - 0.5] * 2, 0.22, lift=0.55, r=0.05) for a in (n - 4, n - 6, n - 8)])), (24, 24, 28), "Smooth")
    m.add(on(join([ribbon(way[a:a + 2], [0.7] * 2, 0.12, lift=1.0, r=0.03) for a in (18, 20, 22, 26, 28, 30)])), (14, 14, 17), "Smooth")
    m.add(on(ribbon(way[13:16], [5.7] * 3, 0.68, lift=0.5, r=0.2)), RESIN, "Smooth") # the keeper
    frame = [ribbon(way[23:26], [0.55] * 3, 0.5, lift=0.85, r=0.12)]
    for s in (-1, 1): frame.append(move(ribbon(way[22:27], [0.6] * 5, 0.75, lift=0.5, r=0.15), (s * 2.8, 0, 0)))
    for a in (22, 26): frame.append(ribbon(way[a - 1:a + 1], [6.2] * 2, 0.62, lift=0.75, r=0.15))
    m.add(on(join(frame)), STEEL, "Chrome")
    # the case: eight corners, a step, the blocks that hold the strap
    big = [(-4.0, 5.0), (4.0, 5.0), (4.55, 4.7), (5.5, 2.9), (5.62, 0.9), (5.62, -1.4), (5.5, -2.9), (4.55, -4.95), (4.0, -5.25), (-4.0, -5.25), (-4.55, -4.95), (-5.5, -2.9), (-5.62, -1.4), (-5.62, 0.9), (-5.5, 2.9), (-4.55, 4.7)]
    m.add(on(plate(big, 1.9, r=0.32, seg=3), -0.35), RESIN, "Smooth")
    m.add(on(join(side([(0.35, 4.6), (0.35, 5.6), (-0.3, 6.3), (-1.0, 6.4), (-1.22, 5.4), (-1.22, 4.6)], 7.5, r=0.16), side([(0.35, -4.8), (-1.22, -4.8), (-1.22, -6.0), (-0.9, -7.15), (-0.2, -7.1), (0.35, -6.4)], 7.5, r=0.16))), (30, 30, 34), "Smooth")
    step = [(-3.75, 4.55), (3.75, 4.55), (4.95, 2.95), (5.05, 0), (4.95, -3.1), (3.75, -4.75), (-3.75, -4.75), (-4.95, -3.1), (-5.05, 0), (-4.95, 2.95)]
    m.add(on(plate(step, 0.8, r=0.28, seg=3), 0.68), (46, 46, 51), "Smooth")
    # guards beside the keys, the keys
    m.add(on(join([box(s * 5.5, y - 0.55, -0.35, 0.7, 1.1, 1.5, r=0.2) for s in (-1, 1) for y in (2.35, 0.5, -0.35, -2.6)])), (30, 30, 34), "Smooth")
    press = m.limb("Key", (A @ V(-5.7, 1.42, -0.3))[:], "slide x 0.16 6 pulse", turn=rot(x=-9))
    def key(s, y): return on(join(cylX(s * 5.95, y, -0.3, 0.74, 1.0, r=0.1), cylX(s * 5.75, y, -0.3, 0.96, 0.3, r=0.06)))
    m.add(key(-1, 1.42), LIGHT, "Chrome", limb=press)
    m.add(key(1, -1.48), LIGHT, "Chrome")
    m.add(key(-1, -1.48), LIGHT, "Chrome", when=m.real("count")); m.fake("count")
    # the glass with its lines
    def face(x, y, c): return [(-x + c, y), (x - c, y), (x - 0.12 * c, y - 0.85 * c), (x, y - 1.6 * c), (x, -y + 1.6 * c - 0.15), (x - 0.12 * c, -y + 0.85 * c - 0.15), (x - c, -y - 0.15), (-x + c, -y - 0.15), (-x + 0.12 * c, -y + 0.85 * c - 0.15), (-x, -y + 1.6 * c - 0.15), (-x, y - 1.6 * c), (-x + 0.12 * c, y - 0.85 * c)]
    m.add(on(plate(face(4.62, 4.05, 1.1), 0.3, r=0.08), 1.06), GLASS, "Glossy")
    F = 1.21
    def lay(o, k, c, **kw): pot.add(on(o, F + 0.035 * k), c, "Flat", **kw)
    lay(plate(face(4.42, 3.85, 1.05), 0.08, holes=[face(4.18, 3.61, 0.98)]), 0.6, BLUE)
    lay(plate(face(3.98, 3.41, 0.92), 0.08, holes=[face(3.9, 3.33, 0.9)]), 0.6, (226, 226, 222))
    for when, w in ((m.real("seams"), 0), (m.fake("seams"), -2.3)): lay(move(plate(rect(7.5, 0.13), 0.08), at(0, 2.2, 0, rz=w)), 0.7, BLUE, when=when)
    lay(join(plate(rect(2.35, 0.13, 0, 1, -2.62, -2.42), 0.08), plate(rect(2.35, 0.13, 0, 1, 2.62, -2.42), 0.08)), 0.6, BLUE)
    badge = lambda k: [(-1.2 * k, 0.42 * k), (1.2 * k, 0.42 * k), (1.2 * k, -0.12 * k), (0.85 * k, -0.46 * k), (-0.85 * k, -0.46 * k), (-1.2 * k, -0.12 * k)]
    lay(move(plate(badge(1.12), 0.08, holes=[badge(0.98)]), (0, -2.84, 0)), 0.6, BLUE)
    arrow = lambda x, y, s: plate([(x - 0.2 * s, y), (x + 0.2 * s, y + 0.12), (x + 0.2 * s, y - 0.12)], 0.08)
    lay(join(arrow(-3.35, 1.78, 1), arrow(-3.35, -2.12, 1), arrow(3.35, -2.12, -1)), 0.6, (206, 36, 34))
    lay(plate(rect(6.95, 3.44, 0.42, 6, 0, -0.18), 0.08, holes=[rect(6.79, 3.28, 0.36, 6, 0, -0.18)]), 0.6, (226, 226, 222))
    # the display lights up when the key is pressed
    light = m.limb("Light", (A @ V(0, -0.18, F))[:], "glow 0.8 6 hold", turn=rot(x=-9))
    m.add(on(plate(rect(6.6, 3.1, 0.3, 6), 0.1), F, 0, -0.18), LCD, "Flat", limb=light)
    Q = 1.3
    ink = [digit("1", 0.86, 1.5, 0.2, -2.72, -0.85), digit("0", 0.86, 1.5, 0.2, -1.66, -0.85), digit("5", 0.86, 1.5, 0.2, -0.22, -0.85), digit("8", 0.86, 1.5, 0.2, 0.82, -0.85), digit("5", 0.62, 1.08, 0.15, 1.88, -1.06),
           digit("S", 0.52, 0.74, 0.12, -0.72, 0.72), digit("A", 0.52, 0.74, 0.12, 0.0, 0.72), digit("2", 0.52, 0.74, 0.12, 1.9, 0.72), digit("4", 0.52, 0.74, 0.12, 2.6, 0.72),
           plate(circle(0.2, 10, -0.94, -0.55), 0.08), plate(circle(0.2, 10, -0.94, -1.15), 0.08)] + [plate(rect(0.09, 0.34, 0, 1, -2.9 + 0.17 * i, 0.72), 0.08) for i in range(5)]
    lay(join(ink), 1.9, DARK)
    for k in range(10):
        f = m.limb(f"Second{k}", (A @ V(2.72, -1.06, F))[:], f"frame {k + 1} 10 10", turn=rot(x=-9))
        lay(digit(str(k), 0.62, 1.08, 0.15, 2.68, -1.06), 1.9, DARK, limb=f)
    def words(x, y, w, h, s, fake=None, c=WHITE): m.text(*(A @ V(x, y, F + 0.06)), w, h, s, fake, color=c, turn=rot(x=-9))
    words(-1.75, 2.78, 3.2, 0.78, "CASSIO", "CASSOI"); words(2.2, 2.78, 1.9, 0.72, "F-19", c=YELLOW)
    words(1.35, 1.82, 4.3, 0.42, "ALARM CHRONO", c=YELLOW); words(0, -2.88, 1.5, 0.62, "WR", c=(212, 40, 38))
    lay(join(move(letters("WATER", 0.4, 0.08), (-2.42, -2.92, -0.04)), move(letters("RESIST", 0.4, 0.08), (2.42, -2.92, -0.04))), 0.8, WHITE, small=True)
    pot.__exit__(None)
    # name of the model behind on the foot
    m.add(box(0, 0.22, -5.2, 5.6, 0.74, 0.12, r=0.03), (214, 170, 74), "Paint")
    m.text(0, 0.59, -5.32, 5.0, 0.56, "SINCE 1989", color=INK, turn=rot(y=180))


# ------------------------------------------------------------------ LEIKAH NULL: the most expensive camera (1923)
def dense(pts, step):
    """more points along straight lines of an outline"""
    out = []
    for i, p in enumerate(pts):
        a, b = Vector(p[:2]), Vector(pts[(i + 1) % len(pts)][:2]); k = max(1, int(round((b - a).length / step)))
        out += [tuple(a.lerp(b, j / k)) for j in range(k)]
    return out
def around(words, r, h, a0, step, depth=0.06):
    """raised letters on a circle, clockwise, a0 = angle of the first one (90 = on top)"""
    return join([move(letters(c, h * (0.8 if c in ":,.=" else 1), depth), rot(z=a0 - step * i - 90) @ at(0, r, 0)) for i, c in enumerate(words) if c != " "])
@item("leikah", "Leikah Null", "Cameras", "Mythic", yaw=-20, row=18)
def leikah(m):
    PAINT, SKIN, BRASS, OLD, SILVER, RED = (24, 24, 28), m.tone((33, 32, 34), (52, 39, 32)), (212, 150, 56), (150, 102, 42), LIGHT, (22, 70, 50)
    ZC, ZF, Y0, XL, YL = -2.3, 0.2, 1.75, 1.5, 6.05 # middle and front of the body, its lowest point, middle of the lens
    pot = Pot(m)
    def rub(p, k): return 0.16 + noise.noise(V(p.x * 0.42 + k, p.y * 1.4, p.z * 0.42 - k)) # where hands have rubbed the paint away
    def worn(k, share=0.12): # black paint, brass along the round edges
        def f(p, n):
            e = max(abs(n.x), abs(n.y), abs(n.z)) if k < 0 else (abs(n.y) if abs(n.y) > 0.3 else 1)
            if e < 0.97: return BRASS if rub(p, k) > -share else OLD if rub(p, k) > -share - 0.16 else PAINT
            return PAINT
        return f
    def flat(o, y, x=0, z=0): return move(o, at(x, y, z, rx=-90)) # drawn upright, laid flat, y = its middle
    # the foot: lacquered wood, red velvet, a brass line and the plate with the name
    m.add(flat(plate(rect(22.6, 11.6, 1.5, 6), 1.5, r=0.3, seg=3), 0.75, 0, 0.1), (84, 38, 22), "Paint")
    m.add(flat(plate(rect(21.6, 10.6, 1.2, 6), 0.2, r=0.04, holes=[rect(21.0, 10.0, 0.95, 6)]), 1.55, 0, 0.1), BRASS, "Chrome")
    m.add(flat(plate(rect(21.2, 10.2, 1.0, 6), 0.5, r=0.08), 1.5, 0, 0.1), RED, "Smooth")
    m.add(box(0, 0.2, 5.86, 8.6, 1.12, 0.2, r=0.05), BRASS, "Chrome")
    m.text(0, 0.76, 6.0, 7.8, 0.92, "LEIKAH NULL", "LIEKAH NULL", color=(40, 24, 12))
    m.add(join([cylZ(x, 0.76, 5.98, 0.3, 0.1, n=10) for x in (-4.05, 4.05)]), OLD, "Chrome", small=True)
    # the body: bottom plate, leather, top plate, all with half round ends
    def shape(d): return dense(rect(20 - d, 5 - d, 2.46 - d / 2, 9), 0.7)
    m.add(flat(plate(shape(0), 0.95, r=0.16, seg=2), Y0 + 0.47, 0, ZC), None, "Gloss", paint=worn(3))
    m.add(flat(plate(rect(19.8, 4.8, 2.36, 10), 6.6), Y0 + 4.1, 0, ZC), SKIN, "Smooth")
    m.add(flat(plate(shape(0), 1.15, r=0.18, seg=2), Y0 + 7.75, 0, ZC), None, "Gloss", paint=worn(8))
    TOP = Y0 + 8.325
    # six steel screws in the leather, two more behind
    def screw(x, y, z=ZF - 0.08, s=1): return move(cylZ(0, 0, 0, 0.62, 0.2, n=14, r=0.05, seg=1), (x, y, z))
    def slot(x, y, a, z=ZF + 0.03): return move(box(0, -0.05, 0, 0.5, 0.1, 0.06), at(x, y, z, rz=a))
    spots = [(-8.0, 8.05, 20), (-8.0, 3.75, 70), (-3.6, 3.6, -35), (6.7, 8.05, 50), (8.3, 5.9, 10), (6.7, 3.75, -20)]
    for when, q in ((m.real("count"), spots), (m.fake("count"), spots[:4] + spots[5:])):
        m.add(join([screw(x, y) for x, y, _ in q]), SILVER, "Chrome", when=when); m.add(join([slot(x, y, a) for x, y, a in q]), INK, "Smooth", when=when)
    # the mount of the lens: a round plate with a lobe for the lock at the upper left
    lobe = [(cos(radians(a)) * 3.75, sin(radians(a)) * 3.75) for a in range(162, 162 + 325, 9)] + [(cos(radians(134)) * 4.1 + 0.62 * cos(radians(a)), sin(radians(134)) * 4.1 + 0.62 * sin(radians(a))) for a in range(60, 211, 25)]
    m.add(move(plate(lobe, 0.5, r=0.12, seg=2), (XL, YL, ZF + 0.12)), None, "Gloss", paint=lambda p, n: BRASS if abs(n.z) < 0.97 and rub(p, 5) > -0.2 else PAINT)
    m.add(move(join([cylZ(cos(radians(a)) * 3.2, sin(radians(a)) * 3.2, 0.39, 0.5, 0.12, n=14, r=0.03) for a in (62, 242)]), (XL, YL, ZF)), SILVER, "Chrome")
    lock = (cos(radians(134)) * 4.1 + XL, sin(radians(134)) * 4.1 + YL)
    m.add(cylZ(*lock, ZF + 0.62, 0.62, 0.6, r=0.1), SILVER, "Chrome")
    m.add(move(around("2 3 4 6 10", 3.2, 0.52, 36, 11.5), (XL, YL, ZF + 0.36)), (224, 216, 196), "Flat", small=True)
    m.add(move(lathe([(2.15, 0), (2.62, 0), (2.62, 0.42), (2.5, 0.55), (2.15, 0.55)], 40, close=True), at(XL, YL, ZF + 0.3, rx=90)), BRASS, "Chrome")
    # the tube that is pulled out, silver, rubbed down to the brass
    lens = m.limb("Lens", (XL, YL, ZF + 0.6), "slide z -1.5 10 hold 0.45")
    tube_ = lathe([(0, -2.2), (2.16, -2.2)] + [(2.16, 0.3), (2.16, 2.3), (2.16, 3.0)] + [(0, 3.0)], 40)
    m.add(move(tube_, at(XL, YL, ZF + 0.6, rx=90)), None, "Chrome", limb=lens, paint=lambda p, n: BRASS if p.z > ZF + 2.9 or p.z < ZF + 0.9 else SILVER)
    m.add(move(plate(gear(44, 2.98, 2.88), 0.95, r=0.05, seg=1), (XL, YL, ZF + 4.1)), PAINT, "Gloss", limb=lens)
    m.add(move(lathe([(2.62, 0), (2.9, 0), (2.96, 0.08), (2.9, 0.18), (2.62, 0.18)], 44, close=True), at(XL, YL, ZF + 4.5, rx=90)), BRASS, "Chrome", limb=lens)
    m.add(move(lathe([(1.5, 0), (2.72, 0), (2.72, 0.24), (1.95, 0.3), (1.8, 0.1), (1.5, 0.06)], 44, close=True), at(XL, YL, ZF + 4.45, rx=90)), PAINT, "Gloss", limb=lens)
    m.add(move(lathe([(1.36, 0), (1.76, 0), (1.76, 0.18), (1.66, 0.24), (1.42, 0.14), (1.36, 0.08)], 40, close=True), at(XL, YL, ZF + 4.48, rx=90)), (226, 164, 60), "Chrome", limb=lens)
    m.add(move(around("ANASTIGMAT 1:3,5  F=50", 2.32, 0.4, 170, 14.4, 0.05), (XL, YL, ZF + 4.71)), (232, 224, 204), "Flat", limb=lens, small=True)
    # the glass: dark blue, with the light of a window in it
    G = at(XL, YL, ZF + 4.3)
    m.add(move(ball(0, 0, 0, 2.86, 2.86, 0.9, n=28), G), (20, 26, 52), "Glossy", limb=lens)
    def onglass(o, k): return move(o, G @ at(0, 0, 0.43 + 0.03 * k))
    pot.add(onglass(plate(circle(1.75, 26), 0.06), 0), (38, 58, 118), "Glossy", limb=lens)
    pot.add(onglass(plate(circle(1.05, 22), 0.06), 1), (70, 106, 178), "Glossy", limb=lens); pot.add(onglass(plate(circle(0.5, 16), 0.06), 2), (16, 20, 42), "Glossy", limb=lens)
    pot.add(onglass(join(plate(oval(0.42, 0.62, 16, -0.36, 0.38), 0.06), plate(circle(0.2, 10, 0.42, -0.4), 0.06)), 3), (226, 234, 246), "Glossy", limb=lens)
    # the little lever for the opening of the lens
    m.add(move(join(box(0, -0.2, 0, 0.62, 0.4, 0.34, r=0.06)), G @ rot(z=198) @ at(1.98, 0, 0.5)), (48, 48, 54), "Gloss", limb=lens); m.add(move(cylZ(0, 0, 0, 0.17, 0.1, n=10), G @ rot(z=198) @ at(2.08, 0, 0.7)), WHITE, "Flat", limb=lens, small=True)
    # on top: knobs with a grip pattern and a rubbed brass rim
    def knob(x, z, d, h, limb=None, y=TOP):
        m.add(flat(plate(gear(30, d / 2, d / 2 - 0.09), h, r=0.05, seg=1), y + h / 2, x, z), (34, 34, 39), "Gloss", limb=limb)
        m.add(move(lathe([(d / 2 - 0.26, 0), (d / 2 - 0.05, 0), (d / 2 - 0.02, 0.07), (d / 2 - 0.12, 0.15), (d / 2 - 0.26, 0.15)], 36, close=True), (x, y + h - 0.05, z)), BRASS, "Chrome", limb=limb)
    XK = -7.35
    m.add(flat(plate(circle(4.35, 48), 0.24, r=0.06), TOP + 0.08, XK, ZC), SILVER, "Chrome")
    m.add(move(join([move(box(0, 0, 0, 0.09, 0.05, 0.5 if i % 4 == 0 else 0.28), rot(y=15 * i) @ at(0, 0, 1.86 if i % 4 == 0 else 1.96)) for i in range(24)]), (XK, TOP + 0.19, ZC)), INK, "Flat", small=True)
    wind = m.limb("Wind", (XK, TOP, ZC), "turn y -70 8 hold")
    knob(XK, ZC, 3.1, 1.35, limb=wind, y=TOP + 0.18)
    m.add(move(box(0, 0, 0, 2.5, 0.36, 0.66, r=0.12), at(XK, TOP + 1.42, ZC, ry=28)), (34, 34, 39), "Gloss", limb=wind); m.add(cyl(XK, TOP + 1.7, ZC, 0.42, 0.16, n=14, r=0.05), SILVER, "Chrome", limb=wind)
    m.add(move(lathe([(0.62, 0), (0.9, 0), (0.94, 0.1), (0.84, 0.2), (0.62, 0.12)], 28, close=True), (-4.1, TOP - 0.02, ZC - 0.75)), BRASS, "Chrome"); m.add(ball(-4.1, TOP + 0.12, ZC - 0.75, 1.3, 1.1, 1.3), (22, 22, 26), "Gloss")
    m.add(join(flat(plate(oval(1.5, 0.72, 20, e=2.6), 0.2, r=0.05), TOP + 0.08, -3.95, ZC + 1.25), cyl(-4.35, TOP + 0.1, ZC + 1.25, 0.5, 0.42, r=0.1)), (46, 46, 52), "Gloss"); m.add(cyl(-3.55, TOP + 0.12, ZC + 1.25, 0.42, 0.16, n=14), SILVER, "Chrome")
    knob(-1.95, ZC, 2.3, 1.2)
    m.add(cyl(-1.95, TOP + 1.12, ZC, 1.74, 0.12), SILVER, "Chrome"); m.add(join([cyl(-1.95 + cos(radians(a)) * 0.6, TOP + 1.2, ZC + sin(radians(a)) * 0.6, 0.24, 0.07, n=8) for a in range(0, 360, 60)] + [cyl(-1.95, TOP + 1.2, ZC, 0.36, 0.08, n=10)]), INK, "Smooth", small=True)
    knob(7.7, ZC, 2.4, 1.35); m.add(cyl(7.7, TOP + 1.2, ZC, 1.9, 0.2), (44, 44, 50), "Gloss"); m.add(cyl(7.7, TOP + 1.36, ZC, 0.4, 0.12, n=12), SILVER, "Chrome")
    # the clips for a viewfinder
    m.add(flat(plate(rect(2.3, 2.5, 0.2), 0.16, r=0.04), TOP + 0.07, 4.85, ZC), (40, 40, 45), "Gloss")
    for s in (-1, 1):
        c = move(plate([(s * a, b) for a, b in [(0.22, 0), (0.44, 0), (0.44, 0.62), (-0.3, 0.62), (-0.3, 0.42), (0.22, 0.42)][::s]], 1.9, r=0.03, seg=1), (4.85 + s * 0.72, TOP + 0.1, ZC))
        m.add(c, None, "Gloss", paint=lambda p, n: BRASS if p.y > TOP + 0.6 and n.y > 0.5 else PAINT)
    # the folding finder: a frame with a big glass, hinged at its front edge
    HZ, HY = ZF - 0.85, TOP + 0.52
    m.add(box(XL, TOP - 0.05, ZF - 0.72, 2.7, 0.2, 1.1, r=0.05), (40, 40, 45), "Gloss")
    m.add(join([cyl(XL + x, TOP + 0.1, ZF - 0.5, 0.42, 0.12, n=14, r=0.04) for x in (-0.9, 0.9)]), SILVER, "Chrome")
    fold = m.limb("Finder", (XL, HY, HZ), "turn x -82 10 hold")
    m.add(join([box(XL + s * 2.24, TOP - 0.05, HZ, 0.26, 0.86, 0.56, r=0.08) for s in (-1, 1)]), (40, 40, 45), "Gloss"); m.add(cylX(XL, HY, HZ, 0.34, 4.96, n=14, r=0.06), SILVER, "Chrome")
    ring = plate(dense(rect(4.1, 3.5, 0.12, 2, 0, 1.75), 0.5), 0.62, r=0.09, seg=1, holes=[dense(rect(3.2, 2.35, 0.1, 2, 0, 1.92), 0.6)])
    m.add(move(ring, (XL, HY - 0.12, HZ)), None, "Gloss", limb=fold, paint=lambda p, n: BRASS if max(abs(n.x), abs(n.y), abs(n.z)) < 0.97 and rub(p, 2) > -0.25 else PAINT)
    m.add(box(XL, HY + 0.52, HZ, 3.3, 2.5, 0.16), (178, 206, 226), "Glossy", limb=fold, t=0.55)
    m.add(join(box(XL, HY + 0.6, HZ + 0.1, 0.06, 2.3, 0.05), box(XL, HY + 1.77, HZ + 0.1, 3.2, 0.06, 0.05)), (60, 66, 76), "Flat", limb=fold, small=True)
    m.add(move(join(plate([(-1.2, -0.9), (-0.7, -0.9), (0.1, 0.9), (-0.4, 0.9)], 0.05), plate([(-0.45, -0.9), (-0.25, -0.9), (0.55, 0.9), (0.35, 0.9)], 0.05)), (XL + 0.5, HY + 1.77, HZ + 0.1)), (236, 244, 250), "Glossy", limb=fold, t=0.35, small=True)
    # the tiny sight in front of it: a ring on a stalk
    for when, x in ((m.real("seams"), XL), (m.fake("seams"), XL - 1.25)):
        sight = join(plate(circle(0.95, 22, 0, 1.75), 0.26, r=0.06, seg=1, holes=[circle(0.46, 16, 0, 1.75)]), plate([(-0.3, -0.35), (0.3, -0.35), (0.16, 1.36), (-0.16, 1.36)], 0.24, r=0.05, seg=1), cylZ(0, -0.35, 0, 0.8, 0.3, n=18, r=0.06))
        m.add(move(sight, (x, TOP - 0.25, ZF + 0.1)), BRASS, "Chrome", when=when)
        m.add(cylZ(x, TOP - 0.6, ZF + 0.24, 0.36, 0.14, n=12), SILVER, "Chrome", when=when)
    # the cap of leather and red felt on its string
    m.add(join(box(-5.2, 5.9, ZF + 0.02, 0.62, 1.0, 0.24, r=0.06)), PAINT, "Gloss"); m.add(move(tube([(-0.3, 0, 0), (-0.26, 0, 0.32), (0.26, 0, 0.32), (0.3, 0, 0)], 0.09, 8, soft=3), (-5.2, 6.4, ZF + 0.1)), BRASS, "Chrome")
    K = at(-5.5, 1.72, 3.05, rx=4, rz=-3)
    m.add(move(cyl(0, 0, 0, 3.3, 0.34, r=0.08), K), (150, 20, 32), "Smooth"); m.add(move(join(cyl(0, 0.3, 0, 3.5, 0.42, r=0.14), cyl(0, 0.62, 0, 2.5, 0.2, r=0.07)), K), (40, 38, 40), "Smooth")
    m.add(move(box(0.5, 0.78, 0.15, 1.6, 0.22, 0.75, r=0.06), K @ rot(y=24)), (126, 82, 40), "Smooth")
    m.add(tube([(-5.2, 6.4, ZF + 0.36), (-5.5, 5.4, ZF + 0.95), (-6.3, 4.0, ZF + 1.2), (-6.5, 2.9, ZF + 1.7), (-5.9, 2.65, ZF + 2.3), (-5.4, 2.55, ZF + 2.8)], 0.12, 7, soft=6), (84, 48, 74), "Smooth")
    # behind: two screws, the red window, the engraved number, the plate of the foot
    B = at(0, 0, ZC - 2.42, ry=180)
    m.add(move(join([move(screw(0, 0, 0), (x, y, 0)) for x, y in ((-7.6, 8.05), (7.6, 8.05), (-7.6, 3.75), (7.6, 3.75))]), B), SILVER, "Chrome")
    m.add(move(join([slot(x, y, a, 0.11) for x, y, a in ((-7.6, 8.05, 30), (7.6, 8.05, 80), (-7.6, 3.75, -10), (7.6, 3.75, 55))]), B), INK, "Smooth", small=True)
    m.add(move(plate(circle(1.7, 30), 0.3, r=0.08, holes=[circle(1.05, 24)]), B @ at(0, 5.9, 0.06)), BRASS, "Chrome"); m.add(move(cylZ(0, 5.9, 0.04, 1.1, 0.2), B), (150, 20, 26), "Glossy")
    m.text(1.75, TOP + 0.03, ZC - 1.85, 3.3, 0.62, "NO. 105", color=(232, 224, 204), turn=rot(y=180) @ rot(x=-90))
    m.add(box(0, 0.2, -5.66, 8.6, 1.12, 0.2, r=0.05), BRASS, "Chrome")
    m.text(0, 0.76, -5.8, 7.8, 0.86, "GERMANY 1923", color=(40, 24, 12), turn=rot(y=180))
    pot.__exit__(None)
