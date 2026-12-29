"""Space. Photos: References/Item Photos/<Name>"""
from rof import *
from math import hypot

WHITE, INK, STEEL, STEELD, STEELL = (236, 233, 226), (24, 25, 31), (142, 147, 156), (96, 101, 111), (176, 181, 189)

def shell(r, y0, y1, a0, a1, up=0.07, deep=0.12, n=None):
    """a painted field on a round body with the radius r (or (r at the bottom, r at the top)): a curved plate that lies a little higher. a0, a1 = degrees, 0 = to the viewer, 90 = right"""
    r0, r1 = r if isinstance(r, tuple) else (r, r)
    k = n or max(2, int(abs(a1 - a0) / 9))
    o = lathe([(r0 - deep, y0), (r0 + up, y0), (r1 + up, y1), (r1 - deep, y1)], k, arc=a1 - a0, close=True)
    return move(o, rot(y=a0 - 90))
def bar(a, b, w, d=None):
    """a straight beam with a square section from a to b"""
    a, b = Vector(a), Vector(b); f = (b - a).normalized()
    s = f.cross(V(0, 1, 0) if abs(f.y) < 0.95 else V(1, 0, 0)).normalized(); u = s.cross(f)
    M = Matrix((s, f, -u)).transposed().to_4x4(); M.translation = (a + b) / 2
    l = (b - a).length
    return move(box(0, -l / 2, 0, w, l, d or w), M)

# SATURNUS V: a plastic model of the moon rocket next to its red launch tower
@item("saturnus", "Saturnus V", "Space", "Common", yaw=14, row=19)
def saturnus(m):
    RX, TX, UP = -2.9, 3.95, 0.7
    here = lambda o: move(o, (RX, UP, 0))
    # the launch table with a hole for the fire
    m.add(plate_y(rect(14.2, 9.6, 0.5, 4), 0.3, 1.45, 0.16, [circle(4.3, 28, RX, 0)]), (128, 131, 138), "Stud")
    m.add(plate_y(rect(14.6, 10.0, 0.6, 4), 0, 0.5, 0.12), (84, 88, 97), "Stud")
    m.add(join([move(plate([(-0.62, 0), (0.62, 0), (0.3, 1.95), (-0.42, 1.95)], 0.62, r=0.06), at(RX, 1.7, 0, ry=45 + 90 * k) @ at(-3.0, 0, 0)) for k in range(4)]), (92, 96, 105), "Stud")
    for s in (-1, 1): m.add(box(0, 0.62, s * 4.78, 7.8, 0.95, 0.24, r=0.08), INK, "Paint")
    m.text(0, 1.1, 4.94, 7.0, 0.8, "SATURNUS V", "SATRUNUS V", color=(236, 233, 226))
    m.text(0, 1.1, -4.94, 7.0, 0.8, "TO THE MOON 1969", color=(236, 233, 226), turn=rot(y=180))
    # five engines
    bell = [(0.0, 2.6), (0.0, 0.7), (0.5, 0.5), (0.8, 0.0), (0.93, 0.0), (0.9, 0.3), (0.96, 0.36), (0.94, 0.5), (0.84, 0.54), (0.74, 0.95), (0.8, 1.01), (0.78, 1.14), (0.66, 1.18), (0.5, 1.6), (0.46, 2.6)]
    five = [move(lathe(bell[::-1], 18), (RX + x, 2.0, z)) for x, z in ((0, 0), (1.22, 1.22), (-1.22, 1.22), (1.22, -1.22), (-1.22, -1.22))]
    m.add(join(five), STEEL, "Chrome")
    # first and second stage
    R = 2.1
    m.add(here(lathe([(0, 3.55), (1.95, 3.55), (R, 3.7), (R, 10.35), (0, 10.35)], 44)), WHITE, "Paint")
    m.add(here(lathe([(0, 10.35), (R, 10.35), (R, 14.35), (1.45, 15.45), (0, 15.45)], 44)), WHITE, "Paint")
    m.add(here(join([lathe([(R - 0.2, y), (R + 0.12, y), (R + 0.12, y + h), (R - 0.2, y + h)], 44, close=True) for y, h in ((3.62, 0.3), (7.9, 0.16), (10.2, 0.26), (14.2, 0.2))])), (198, 198, 196), "Paint")
    # black fields: tall ones at the bottom, a ring of squares in the middle, one at every joint above
    m.add(here(join([shell(R, 4.0, 6.0, a, a + 45) for a in (22.5 - 45, 67.5, 157.5, 247.5)])), INK, "Paint")
    squares = [-30 + 60 * i for i in range(6)]
    m.add(here(join([shell(R, 8.35, 9.9, a - 15, a + 15) for a in squares[1:]])), INK, "Paint")
    m.add(here(shell(R, 8.35, 9.9, squares[0] - 15, squares[0] + 15)), INK, "Paint", when=m.real("seams"))
    m.add(here(move(shell(R, 8.35, 9.9, -15, 15), at(0, 0.42, 0, ry=squares[0]) @ at(0, 9.1, R, rz=6) @ at(0, -9.1, -R))), INK, "Paint", when=m.fake("seams"))
    m.add(here(join([shell((R, 1.7), 14.36, 15.16, a, a + 50) for a in (-60, 120)])), INK, "Paint")
    # third stage, black ring, cone, service module, capsule
    m.add(here(lathe([(0, 15.4), (1.45, 15.4), (1.45, 17.6), (0.98, 19.1), (0, 19.1)], 36)), WHITE, "Paint")
    m.add(here(lathe([(1.2, 17.2), (1.53, 17.2), (1.53, 17.62), (1.2, 17.62)], 36, close=True)), INK, "Paint")
    m.add(here(lathe([(0, 19.05), (1.0, 19.05), (1.0, 20.25), (0, 20.25)], 28)), STEELL, "Chrome")
    m.add(here(join(*[shell(1.0, 19.2, 20.1, a, a + 40) for a in (-20, 70, 160, 250)])), (208, 206, 200), "Paint")
    m.add(here(lathe([(0, 20.2), (1.06, 20.2), (1.06, 20.32), (0.34, 21.5), (0, 21.55)], 28)), WHITE, "Paint")
    # the escape tower on the tip
    legs = [bar((RX + sx * 0.42, 21.05 + UP, sz * 0.42), (RX + sx * 0.16, 22.35 + UP, sz * 0.16), 0.13) for sx in (-1, 1) for sz in (-1, 1)]
    m.add(join(legs, move(lathe([(0, 22.3), (0.34, 22.25), (0.24, 22.6), (0.24, 23.7), (0.1, 24.0), (0.07, 24.4), (0, 24.45)], 16), (RX, UP, 0))), (190, 40, 34), "Paint")
    # four engine covers with fins
    cover = lathe([(0, 0), (0.92, 0), (0.86, 0.5), (0.1, 2.35), (0, 2.38)], 20)
    m.add(join([move(copy(cover), at(RX, 3.2 + UP, 0, ry=a) @ at(0, 0, 1.78)) for a in (45, 135, 225, 315)]), WHITE, "Paint")
    bpy.data.objects.remove(cover, do_unlink=True)
    fin = [(0, 0), (1.35, -0.25), (1.35, 0.35), (0.55, 1.5), (0, 1.7)]
    m.add(join([move(plate(fin, 0.2, r=0.05), at(RX, 3.35 + UP, 0, ry=a - 90) @ at(2.45, 0, 0)) for a in (45, 135, 225, 315)]), (206, 206, 204), "Paint")
    # a pipe along the side, small things on the service module
    m.add(join(box(RX - R - 0.04, 6.15 + UP, 0, 0.3, 7.9, 0.5, r=0.08), move(box(0, 6.15, R + 0.04, 0.5, 1.9, 0.3, r=0.08), at(RX, UP, 0, ry=200))), (206, 206, 204), "Paint")
    m.add(join([move(box(0, 19.5, 1.05, 0.34, 0.34, 0.3, r=0.05), at(RX, UP, 0, ry=a)) for a in (0, 90, 180, 270)]), (190, 40, 34), "Paint")
    m.text(RX + sin(radians(8)) * (R + 0.09), 12.3 + UP, cos(radians(8)) * (R + 0.09), 3.5, 0.95, "SATURNUS", color=(178, 34, 30), turn=rot(y=8) @ rot(z=90))
    # the tower: four posts, floors, braces, a lift shaft
    RED = m.tone((184, 40, 32), (192, 57, 32))
    w, y0, step, floors = 1.65, 1.7, 3.05, 6
    top = y0 + step * floors
    post = [box(TX + sx * w, y0, sz * w, 0.5, top - y0, 0.5, r=0.06, seg=1) for sx in (-1, 1) for sz in (-1, 1)]
    beams = []
    for i in range(1, floors + 1):
        y = y0 + step * i
        beams += [box(TX, y - 0.42, s * w, 2 * w, 0.42, 0.36) for s in (-1, 1)] + [box(TX + s * w, y - 0.42, 0, 0.36, 0.42, 2 * w) for s in (-1, 1)]
    for i in range(floors):
        a, b = y0 + step * i + 0.05, y0 + step * (i + 1) - 0.3
        if i % 2: a, b = b, a
        for s in (-1, 1): beams += [bar((TX - w, a, s * w), (TX + w, b, s * w), 0.26), bar((TX + s * (w + 0.0), a, -w), (TX + s * w, b, w), 0.26)]
    m.add(join(post), RED, "Paint")
    m.add(join(beams), RED, "Paint")
    m.add(box(TX, y0, 0, 1.7, top - y0 - 0.1, 1.7), (112, 116, 125), "Stud")
    m.add(join([box(TX, y0 + step * i - 0.2, 0, 2 * w + 0.28, 0.16, 2 * w + 0.28) for i in range(1, floors)]), (92, 96, 105), "Stud")
    m.add(box(TX, top - 0.05, 0, 4.4, 0.42, 4.4, r=0.1), (92, 96, 105), "Stud")
    # arms to the rocket, they swing back a little
    heights = [(5.0, R), (8.0, R), (11.05, R), (14.1, R), (17.1, 1.54)]
    def arm(y, r):
        x1 = TX - w - 0.1; x0 = RX + r + 0.16; l = x1 - x0
        o = [box((x0 + x1) / 2, y, z, l, 0.26, 0.22) for z in (-0.5, 0.5)] + [box((x0 + x1) / 2, y + 0.75, z, l, 0.2, 0.2) for z in (-0.5, 0.5)] + [box((x0 + x1) / 2, y + 0.06, 0, l, 0.14, 1.0)]
        k = max(2, round(l / 0.9))
        for i in range(k): o += [bar((x0 + l * i / k, y + 0.2, z), (x0 + l * (i + 1) / k, y + 0.8, z), 0.15) for z in (-0.5, 0.5)]
        return join(o), box(x0 + 0.02, y - 0.12, 0, 0.36, 1.2, 1.35, r=0.08)
    for i, (y, r) in enumerate(heights):
        L = m.limb("Arm%d" % (i + 1), (TX - w, y, 0), "turn y 9 %s up" % (6.5 + 0.7 * (i % 3)))
        a, tip = arm(y, r)
        when = m.real("count") if i == 3 else None
        m.add(a, (214, 212, 206), "Paint", limb=L, when=when)
        m.add(tip, STEELD, "Paint", limb=L, when=when)
    m.kinds.add("count"); m.add(box(TX - w - 0.12, 14.1, 0, 0.2, 0.9, 1.3, r=0.05), STEELD, "Paint", when=m.fake("count"))
    # the crane on top turns, a red lamp glows
    c = m.limb("Crane", (TX, top + 0.4, 0), "turn y 16 9")
    YEL = (226, 168, 40)
    m.add(join(cyl(TX, top + 0.3, 0, 1.7, 0.7, r=0.1), box(TX, top + 0.95, 0, 1.6, 1.15, 1.5, r=0.15)), YEL, "Paint", limb=c)
    m.add(join(box(TX - 2.2, top + 1.45, 0.42, 4.6, 0.26, 0.26), box(TX - 2.2, top + 1.45, -0.42, 4.6, 0.26, 0.26), bar((TX - 4.4, top + 1.65, 0), (TX - 0.3, top + 2.45, 0), 0.24), box(TX - 4.4, top + 1.36, 0, 0.36, 0.44, 1.2)), YEL, "Paint", limb=c)
    m.add(box(TX + 1.35, top + 1.1, 0, 1.3, 0.95, 1.7, r=0.12), STEELD, "Paint", limb=c)
    m.add(join(cyl(TX - 4.0, top + 0.35, 0, 0.12, 1.1, 8), box(TX - 4.0, top + 0.1, 0, 0.4, 0.34, 0.4, r=0.08)), INK, "Smooth", limb=c)
    m.add(cyl(TX, top + 2.05, 0, 0.26, 0.9, 10), STEEL, "Chrome", limb=c)
    lamp = m.limb("Lamp", (TX, top + 3.05, 0), "glow 0.5 2.4", up=c)
    m.add(ball(TX, top + 3.05, 0, 0.62, n=14), (190, 26, 24), "Neon", limb=lamp)
def plate_y(outline, y0, h, r=0, holes=()):
    """a flat outline (x, z) lying on the ground"""
    return move(plate(outline, h, r, 2, holes), at(0, y0 + h / 2, 0, rx=90))

# SPUTNIP 1: the first satellite as a polished metal model on a wooden stand
@item("sputnip", "Sputnip 1", "Space", "Rare", yaw=16, row=17)
def sputnip(m):
    R, cx, cy, tip = 4.6, -6.6, 9.9, 17.0
    sat = at(cx, cy, 0, rz=11)                                             # along x: the nose to the left, the antennas to the right
    S = m.limb("Satellite", (cx, cy, 0), "turn x 9 10", turn=rot(z=11))
    BRASS, BRASSD, RUST = (206, 154, 62), (150, 104, 36), (150, 58, 34)
    tones = [(142, 147, 157), (154, 159, 168), (168, 173, 181), (184, 188, 195), (204, 207, 213)]
    def metal(k): # polished: light from above, a dark ground below
        def fn(p, n):
            h = (p.y - cy) / R
            i = 0 if h < -0.62 else 1 if h < -0.2 else 2 if h < 0.28 else 3 if h < 0.7 else 4
            return shade(tones[i], k)
        return fn
    half = lambda r, s: common(ball(cx, cy, 0, 2 * r, n=52), move(box(s * 8, -8, 0, 16, 16, 16), sat))
    m.add(half(R + 0.12, -1), None, "Chrome", limb=S, paint=metal(1.04), crease=50)
    m.add(half(R, 1), None, "Chrome", limb=S, paint=metal(0.94), crease=50)
    ring = lambda x, r0, r1, w: move(lathe([(r0, x - w / 2), (r1 - 0.05, x - w / 2), (r1, x - w / 2 + 0.05), (r1, x + w / 2 - 0.05), (r1 - 0.05, x + w / 2), (r0, x + w / 2)], 60, close=True), sat @ rot(z=-90))
    m.add(ring(0.0, R - 0.4, R + 0.52, 0.34), STEELL, "Chrome", limb=S)
    m.add(join(ring(-0.24, R - 0.4, R + 0.3, 0.2), ring(0.24, R - 0.4, R + 0.3, 0.2)), STEELD, "Chrome", limb=S)
    # twelve big bolts in the seam
    def bolt(a): return move(join(cylX(0, 0, 0, 0.66, 0.86, 6), cylX(0, 0, 0, 0.32, 1.1, 8)), sat @ rot(x=a) @ at(0, R + 0.27, 0))
    angles = [15 + 30 * i for i in range(12)]
    m.add(join([bolt(a) for a in angles if a != 75]), BRASS, "Chrome", limb=S)
    m.add(bolt(75), BRASS, "Chrome", limb=S, when=m.real("count"))
    m.add(move(cylX(0, 0, 0, 0.34, 0.37, 10), sat @ rot(x=75) @ at(0, R + 0.27, 0)), INK, "Smooth", limb=S, when=m.fake("count"))
    # the nose: a round plate with a ring of rivets. Behind: four small round openings
    m.add(move(lathe([(0, -0.3), (1.15, -0.3), (1.15, 0.05), (1.0, 0.16), (0, 0.16)], 28), sat @ at(-R - 0.02, 0, 0) @ rot(z=90)), STEELD, "Chrome", limb=S)
    m.add(move(lathe([(0, 0), (0.62, 0), (0.55, 0.16), (0, 0.2)], 20), sat @ at(-R - 0.14, 0, 0) @ rot(z=90)), BRASS, "Chrome", limb=S)
    hole = [move(lathe([(0, -0.3), (0.62, -0.3), (0.62, 0.1), (0.42, 0.14), (0.36, -0.02), (0, -0.02)], 18), sat @ rot(x=90 * i) @ rot(z=-52) @ at(0, R, 0)) for i in range(4)]
    m.add(join(hole), STEELD, "Chrome", limb=S)
    # four antennas: foot, holder, red insulator, thin rod in three steps
    c, s = cos(radians(14.5)), sin(radians(14.5))
    def antenna(phi, bent=False):
        A = sat @ rot(x=phi)
        p0 = V(-0.5 * R, 0.86 * R + 0.42, 0); d = V(c, s, 0)
        p = lambda t: p0 + d * t
        foot = move(box(0, -0.9, 0, 1.5, 1.05, 1.15, r=0.16), at(*p(0.45), rz=14.5))
        hold = move(lathe([(0, 0), (0.42, 0), (0.5, 0.15), (0.5, 1.7), (0.4, 1.85), (0.4, 2.9), (0, 2.9)], 14), at(*p(-0.35), rz=14.5 - 90))
        wrap = move(lathe([(0, 0), (0.47, 0), (0.47, 0.95), (0, 0.95)], 14), at(*p(1.75), rz=14.5 - 90))
        L = (tip + 0.5 * R) / c
        q = [p(2.4), p(L * 0.36), p(L * 0.36), p(L * 0.68), p(L * 0.68), p(L)]
        r = [0.3, 0.28, 0.22, 0.2, 0.15, 0.12]
        if bent: q = q[:5] + [p(L * 0.68) + (rot(z=-11).to_3x3() @ d) * L * 0.32]
        rod = join(tube(q[0:2], r[0:2], 10), tube(q[2:4], r[2:4], 10), tube(q[4:6], r[4:6], 10), ball(*q[5], 0.42, n=10), *[move(cylX(0, 0, 0, 0.62, 0.42, 12, r=0.06), at(*q[k], rz=14.5)) for k in (1, 3)])
        return move(join(foot, hold), A), move(wrap, A), move(rod, A)
    parts = [antenna(a) for a in (45, 135, 225)]
    m.add(join([q[0] for q in parts]), STEEL, "Chrome", limb=S)
    m.add(join([q[1] for q in parts]), RUST, "Paint", limb=S)
    m.add(join([q[2] for q in parts]), STEELL, "Chrome", limb=S)
    last, bent = antenna(315), antenna(315, True)
    m.add(last[0], STEEL, "Chrome", limb=S); m.add(last[1], RUST, "Paint", limb=S)
    m.add(last[2], STEELL, "Chrome", limb=S, when=m.real("seams")); m.add(bent[2], STEELL, "Chrome", limb=S, when=m.fake("seams"))
    for q in bent[:2]: bpy.data.objects.remove(q, do_unlink=True)
    # the stand: a wooden block with a step, a column, a cup with a slit for the seam
    bx = -4.8
    WOOD = m.tone((124, 76, 42), (132, 67, 42))
    m.add(box(bx, 0, 0, 13.0, 0.95, 9.0, r=0.22), WOOD, "Paint")
    m.add(box(bx, 0.9, 0, 11.6, 1.5, 7.6, r=0.3), WOOD, "Paint")
    m.add(move(lathe([(0, 0), (1.9, 0), (1.9, 0.2), (1.6, 0.4), (0.75, 0.75), (0.62, 1.2), (0.62, 1.9), (0.95, 2.3), (0, 2.3)], 32), (cx, 2.35, 0)), BRASS, "Chrome")
    r1 = R + 0.17
    prof = [(r1 * sin(radians(a)), cy - r1 * cos(radians(a))) for a in (0, 6, 12, 18, 25)] + [(r1 * sin(radians(25)) + 0.2, cy - r1 * cos(radians(25)) + 0.02)] + [(1.75, cy - R - 0.12), (1.05, 4.72), (0, 4.6)]
    cup = move(lathe(prof[::-1], 36), (cx, 0, 0))
    slit = move(box(0, -8, 0, 1.15, 7.0, 9), sat)
    m.add(cut(cup, slit), BRASSD, "Chrome")
    m.add(box(bx, 1.0, 3.74, 7.2, 1.25, 0.24, r=0.08), BRASS, "Glossy")
    m.text(bx, 1.63, 3.89, 6.3, 0.95, "SPUTNIP 1", "SPUNTIP 1", color=(46, 30, 16))
    m.add(box(bx, 1.0, -3.74, 7.2, 1.25, 0.24, r=0.08), BRASS, "Glossy")
    m.text(bx, 1.63, -3.89, 6.4, 0.9, "BEEP BEEP 1957", color=(46, 30, 16), turn=rot(y=180))
    # a lamp that beeps, and a small loudspeaker
    lampx = bx + 4.55
    m.add(cyl(lampx, 2.3, 1.6, 1.25, 0.3, 24, r=0.08), BRASS, "Chrome")
    lamp = m.limb("Lamp", (lampx, 2.7, 1.6), "glow 0.35 1.3")
    m.add(ball(lampx, 2.62, 1.6, 0.8, n=16), (190, 26, 24), "Neon", limb=lamp)
    m.add(cyl(lampx, 2.3, -1.2, 2.0, 0.26, 28, r=0.08), INK, "Smooth")
    m.add(join([box(lampx, 2.5, -1.2 + z, w, 0.14, 0.2) for z, w in ((-0.6, 1.1), (-0.2, 1.7), (0.2, 1.7), (0.6, 1.1))]), STEEL, "Chrome", small=True)
