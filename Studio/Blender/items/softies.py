"""Soft things: a teddy bear and a canvas shoe. Photos: References/Item Photos/<Name>"""
from rof import *
with open(os.path.join(HERE, "items", "figures.py"), encoding="utf8") as h: exec(h.read()) # my tools stand there: strip, trunk, on, tree, dome, ring, grow, printed, tufts, lens, alongz


def chips(list_, flat=0.05, deep=0.22):
    """many small flat prints as one object. list_ = (matrix, outlines): the outline lies in front, a point behind it is hidden in the body. Few triangles"""
    pts, faces = [], []
    for M, outlines in list_:
        for q in outlines:
            a = sum(x * y2 - x2 * y for (x, y), (x2, y2) in zip(q, q[1:] + q[:1]))
            q = q if a > 0 else q[::-1]
            k, n = len(pts), len(q)
            cx, cy = sum(p[0] for p in q) / n, sum(p[1] for p in q) / n
            pts += [M @ V(x, y, flat) for x, y in q] + [M @ V(cx, cy, -deep)]
            faces += [tuple(k + i for i in range(n))] + [(k + (i + 1) % n, k + i, k + n) for i in range(n)]
    return mesh(pts, faces)
def pawprint(s=1.0): return [oval(0.5 * s, 0.4 * s, 8, 0, -0.13 * s)] + [oval(0.2 * s, 0.25 * s, 6, x * s, y * s) for x, y in ((-0.27, 0.13), (0, 0.27), (0.27, 0.13))]
def diamond(s=1.0): return [[(0, 0.3 * s), (-0.2 * s, 0), (0, -0.3 * s), (0.2 * s, 0)]]


def fluff(list_, n=6):
    """soft curls of mohair: like tufts, but with round ends"""
    out = []
    for p, d, nrm, l, w, drop in list_:
        p, d, nrm = Vector(p), Vector(d).normalized(), Vector(nrm).normalized()
        side = d.cross(nrm)
        side = side.normalized() if side.length > 0.05 else d.cross(V(1, 0.3, 0.2)).normalized()
        up = side.cross(d) * (0.13 * l)
        if up.dot(nrm) < 0: up = -up
        out.append(strip([p - d * 0.25 * l, p + d * 0.2 * l + up, p + d * 0.65 * l + up * 0.9 - V(0, drop * 0.4 * l, 0), p + d * 0.92 * l + up * 0.2 - V(0, drop * 0.8 * l, 0), p + d * l - up * 0.3 - V(0, drop * l, 0)], [w * 0.8, w, w * 0.86, w * 0.5, w * 0.16], [w * 0.36, w * 0.42, w * 0.34, w * 0.2, w * 0.08], across=side, n=n, soft=1))
    return join(out)


# STEIFTON LOUIE: the most expensive teddy bear in the world, in a raincoat, with its trunk
@item("steiflouie", "Steifton Louie", "Teddies", "Mythic", yaw=14)
def steiflouie(m):
    import random
    R = random.Random(4)
    FUR, PALE, MID, DARK, COAT, COAT2, PRINT, BRASS = (212, 160, 86), (234, 198, 132), (224, 178, 106), (176, 122, 58), (68, 43, 31), (52, 33, 25), (214, 174, 106), (222, 158, 52)
    LEATHER = m.tone((198, 140, 74), (206, 128, 62))
    B = -2.7 # the middle of the bear
    def locks(tr, spots, l=1.2, w=0.55, down=1.0, out=0.45, limb=None, color=FUR):
        q = []
        for p, d in spots:
            M = on(tr, p, d); n = V(M[0][2], M[1][2], M[2][2]); k = 0.85 + 0.3 * R.random()
            t = V(R.uniform(-0.35, 0.35), -down, R.uniform(-0.2, 0.2))
            q.append((M.translation, (t - n * t.dot(n)) + n * out, n, l * k, w * k, 0.0))
        m.add(fluff(q), color, "Stud", limb=limb)
    around = lambda n, y, r, x=0, z=0, a0=0: [((x + cos(a) * r, y, z + sin(a) * r), (-cos(a), 0, -sin(a))) for a in [a0 + 2 * pi * i / n for i in range(n)]]
    # feet: only fluff looks out below the coat
    for s in (-1, 1):
        x = B + s * 1.9
        foot = alongz([(-1.9, 1.0, 0.8, 0.95, x), (-1.2, 1.6, 1.15, 1.17, x), (0.6, 1.75, 1.2, 1.22, x + s * 0.1), (2.2, 1.75, 1.1, 1.12, x + s * 0.2), (3.1, 1.2, 0.75, 0.9, x + s * 0.2), (3.35, 0.4, 0.3, 0.85, x + s * 0.2)], 24, 3)
        ft = tree(foot)
        m.add(foot, FUR, "Stud")
        m.add(cyl(x, 1.4, -0.4, 3.0, 2.6, 24), FUR, "Stud")
        locks(ft, [((x + s * 0.12 + a, 9, z), (0, -1, 0)) for a, z in ((-0.95, 0.9), (0, 0.7), (0.95, 0.9))], 1.9, 0.75, 0.0, 0.35, color=PALE)
        locks(ft, [((x + s * 0.1 + sin(a) * 6, 1.35, 0.4 + cos(a) * 6), (-sin(a), 0, -cos(a))) for a in [radians(q) for q in (-135, -100, -65, 65, 100, 135)]], 1.15, 0.75, 1.0, 0.25)
    # the raincoat: narrow at the belt, below it a bell with soft folds
    rows = [(2.75, 3.75, 3.2, 0, B), (2.95, 4.2, 3.6, 0, B), (4.4, 4.02, 3.45, 0, B), (6.4, 3.62, 3.1, 0, B), (8.3, 3.08, 2.65, 0, B), (9.6, 3.3, 2.8, 0.05, B), (11.4, 3.42, 2.85, 0.05, B), (12.9, 3.0, 2.5, 0, B), (14.1, 2.2, 1.95, 0, B), (14.5, 1.7, 1.5, 0, B)]
    coat = trunk(rows, 38, 2, 2.15)
    def folds(p):
        k = max(0, min(1, (7.8 - p.y) / 5)); a = atan2(p.z, p.x - B)
        f = 1 + 0.045 * k * cos(7 * a + 0.6)
        return V(B + (p.x - B) * f, p.y, p.z * f)
    coat = warp(coat, folds); ct = tree(coat)
    m.add(copy(coat), COAT, "Stud")
    front = at(0, 0, 2.2)
    # the edge where it closes, a darker hem, two pocket flaps
    m.add(printed(coat, [(B - 0.95, 2.0), (B + 6, 2.0), (B + 6, 3.5), (B - 0.75, 3.5), (B - 0.75, 12.6), (B - 0.95, 12.6)], front, 0.1, 8), COAT2, "Smooth")
    for s in (-1, 1): m.add(printed(coat, [(B + s * 1.5, 6.1), (B + s * 3.0, 6.3), (B + s * 3.0, 5.2), (B + s * 1.5, 5.0)], front, 0.14, 8), COAT2, "Smooth")
    # eight gold buttons in two rows
    spots = [(B + x, y) for y in (10.8, 9.55, 7.15, 5.8) for x in (-1.4, 0.9)]
    m.add([move(lathe([(0, -0.1), (0.42, -0.1), (0.42, 0.12), (0.34, 0.2), (0.26, 0.13), (0, 0.16)], 18), on(ct, (x, y, 9), lift=0.1) @ rot(x=90)) for x, y in spots], BRASS, "Chrome")
    # belt with a buckle
    belt = lambda y, h, t: loft([[(B + c * (a + t), yy, z * (b + t)) for c, z in [(math.copysign(abs(cos(2 * pi * j / 40)) ** 0.93, cos(2 * pi * j / 40)), math.copysign(abs(sin(2 * pi * j / 40)) ** 0.93, sin(2 * pi * j / 40))) for j in range(40)]] for yy, a, b in ((y - h / 2, 3.13, 2.7), (y - h / 2 + 0.08, 3.2, 2.77), (y + h / 2 - 0.08, 3.2, 2.77), (y + h / 2, 3.13, 2.7))])
    m.add(belt(8.4, 1.0, 0.06), LEATHER, "Smooth")
    m.add(move(plate(rect(1.7, 1.55, 0.25), 0.28, r=0.08, holes=[rect(1.05, 0.9, 0.12)]), at(B - 0.2, 8.4, 2.98)), BRASS, "Chrome")
    m.add(box(B - 0.2, 8.31, 3.02, 0.9, 0.18, 0.16, r=0.05), BRASS, "Chrome")
    # the collar: a standing ring with two points in front
    m.add(move(lathe([(2.15, 0), (2.7, 0.75), (3.15, 1.6), (2.95, 1.7), (2.45, 0.95), (1.8, 0.3)], 34, arc=292, close=True), at(B, 13.2, 0, ry=-56 - 180 + 90)), COAT2, "Smooth")
    lapel = lambda s: [(B + s * 0.12, 13.9), (B + s * 0.3, 12.5), (B + s * 1.7, 11.65), (B + s * 2.6, 12.7), (B + s * 1.9, 14.2)]
    m.add([printed(coat, lapel(s), front, 0.22, 8) for s in (-1, 1)], (94, 62, 44), "Smooth")
    def thread(pts, lift): return tube([on(ct, (x, y, 9), lift=lift).translation for x, y in [(lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for a, b in zip(pts, pts[1:]) for t in (0, 0.34, 0.67)] + [pts[-1]]], 0.055, 5)
    m.add(join([thread([(B + (x - B) * 0.94 + (0.1 if x > B else -0.1), y + (0.08 if y < 12 else 0)) for x, y in lapel(s)[1:4]], 0.22) for s in (-1, 1)] + [thread([(B - 1.12, 11.4), (B - 1.12, 9.2)], 0.0), thread([(B - 1.12, 7.6), (B - 1.12, 3.3)], 0.0)]), LEATHER, "Smooth", small=True)
    # pattern on the coat: paws and diamonds in straight rows
    keep = [(x, y, 0.72) for x, y in spots]
    prints = []
    for i, y in enumerate([3.95, 5.15, 6.35, 7.35, 9.55, 10.75, 11.95, 13.1]):
        n = {0: 20, 1: 20, 2: 20, 3: 20, 4: 16, 5: 16, 6: 16, 7: 12}[i]
        for j in range(n):
            a = 2 * pi * (j + 0.5 * (i % 2)) / n
            p = V(B + cos(a) * 9, y, sin(a) * 9)
            M = on(ct, p, (-cos(a), 0, -sin(a))); q = M.translation
            if q.z > 0 and any((q.x - x) ** 2 + (q.y - y2) ** 2 < r * r for x, y2, r in keep): continue
            if q.z > 0 and (abs(q.x - (B - 0.85)) < 0.42 or (y > 11.3 and abs(q.x - B) < 2.5) or (4.7 < y < 6.6 and 1.1 < abs(q.x - B) < 3.3)): continue
            prints.append((M, pawprint(0.95) if (i + j) % 2 else diamond(1.05)))
    m.add(chips(prints), PRINT, "Flat")
    # arms. The left one of the bear holds the trunk, the other one lifts the hat
    def sleeve(path, r, limb, cuffs=True):
        o = strip(path, r, r, n=20, soft=5); t = tree(o)
        m.add(o, COAT, "Stud", limb=limb)
        c = curve(path, 5); out = []
        for i, q in enumerate(range(4, len(c) - 3, 4)):
            d = (c[q + 1] - c[q - 1]).normalized(); u = d.cross(V(0, 0, 1)).normalized(); w = d.cross(u)
            for j in range(7):
                b = 2 * pi * (j + 0.5 * (i % 2)) / 7; e = u * cos(b) + w * sin(b)
                M = on(t, c[q] + e * 5, -e)
                out.append((M, pawprint(0.95) if (i + j) % 2 else diamond(1.05)))
        m.add(chips(out), PRINT, "Flat", limb=limb)
        d = (c[-1] - c[-3]).normalized(); u = d.cross(V(0, 0, 1)).normalized(); w = d.cross(u)
        k = r[-1]
        m.add(tube([c[-1] - d * 1.0, c[-1] - d * 0.9, c[-1] - d * 0.1, c[-1]], [k + 0.02, k + 0.16, k + 0.16, k + 0.04], 20), LEATHER, "Smooth", limb=limb)
        return c[-1], d, u, w
    def pawhand(end, d, u, w, limb, length=1.7, r=1.15):
        o = strip([end - d * 0.5, end + d * 0.5, end + d * length, end + d * (length + 0.55)], [r * 0.9, r, r * 0.85, r * 0.3], [r * 0.9, r * 0.95, r * 0.8, r * 0.3], n=18, soft=4)
        t = tree(o)
        m.add(o, FUR, "Stud", limb=limb)
        top = end + d * (length * 0.72)
        m.add(join([tube([on(t, top + d * (0.75 - abs(k) * 0.25) * j + V(k * 0.5, 0, 6), (0, 0, -1), lift=0.03).translation for j in (0, 0.5, 1)], 0.085, 6) for k in (-1, 0, 1)]), INK, "Smooth", limb=limb)
        m.add(fluff([(end + d * 0.05 + (u * cos(b) + w * sin(b)) * r * 0.92, d + (u * cos(b) + w * sin(b)) * 0.28, u * cos(b) + w * sin(b), 1.25, 0.72, 0.0) for b in [2 * pi * i / 7 for i in range(7)]]), PALE, "Stud", limb=limb)
    e = sleeve([(B + 2.3, 12.7, 0), (B + 3.9, 11.9, 0.1), (B + 5.3, 10.2, 0.4), (B + 6.2, 8.6, 0.6)], [1.6, 1.62, 1.5, 1.38], None)
    pawhand(*e, None, 1.5)
    lift = m.limb("Arm", (B - 2.7, 12.6, 0), "turn z -5 5.2 pulse")
    e = sleeve([(B - 2.3, 12.7, 0), (B - 4.2, 12.6, 0.3), (B - 5.8, 14.2, 0.8), (B - 5.6, 16.9, 1.3)], [1.6, 1.6, 1.45, 1.32], lift)
    pawhand(*e, lift, 2.5)
    # the head: broad, a long muzzle, wide ears
    H = m.limb("Head", (B, 14.4, 0), "turn z 2.5 5.2; turn y 4 7.8")
    snout = lambda p: V(p.x, p.y, p.z + (2.7 * math.exp(-((p.x - B) / 1.75) ** 2 - ((p.y - 16.35) / 1.35) ** 2) if p.z > 0 else 0))
    head = warp(pillow(B, 17.4, 0.1, 8.7, 7.2, 6.9, 2.35, 2.3, n=38), snout); ht = tree(head)
    m.add(copy(head), FUR, "Stud", limb=H)
    m.add(printed(head, oval(3.7, 3.3, 28, B, 16.3, 2.3), at(0, 0, 4), 0.06, 8), PALE, "Smooth", limb=H)
    # nose and mouth are stitched with black wool, a seam runs up the muzzle
    q = on(ht, (B, 16.95, 12)).translation
    m.add(warp(pillow(q.x, q.y, q.z - 0.02, 1.95, 1.2, 1.1, 2.5, n=24), lambda p: V(q.x + (p.x - q.x) * lerp(0.5, 1.06, (p.y - q.y + 0.6) / 1.2), p.y, p.z)), INK, "Smooth", limb=H)
    wool = lambda pts: tube([on(ht, (B + p[0], p[1], 12), lift=0.1).translation for p in curve(pts, 4)], 0.1, 7)
    m.add(join([wool([(0, 16.6), (0, 16.2), (0, 15.75)])] + [wool([(0, 15.75), (s * 0.45, 15.42), (s * 1.0, 15.35), (s * 1.45, 15.6)]) for s in (-1, 1)]), INK, "Smooth", limb=H)
    m.add(tube([on(ht, (B, y, 12), lift=0.05).translation for y in (17.6, 18.1, 18.7, 19.2)], 0.06, 6), DARK, "Smooth", limb=H, small=True)
    for s in (-1, 1): # old boot buttons
        q = on(ht, (B + s * 1.95, 18.2, 12), lift=0.03)
        m.add(move(lens(0.74, 0.4, 0.74, 0.0, 24), q), (30, 17, 12), "Glossy", limb=H)
        m.add(move(lens(0.74, 0.4, 0.5, 0.04, 18), q), INK, "Glossy", limb=H)
        m.add(move(plate(circle(0.24, 12), 0.08), q @ at(-0.2, 0.22, 0.4)), (250, 250, 250), "Flat", limb=H)
        ear = cut(ball(0, 0, 0, 3.7, 3.6, 1.6, 26), ball(0, -0.1, 1.12, 2.9, 2.8, 1.8, 22))
        spot = at(B + s * 4.05, 19.2, 0.9, rz=-s * 48, ry=s * 10)
        m.add(move(ear, spot), FUR, "Stud", limb=H)
        m.add(move(ball(0, -0.1, 0.2, 2.6, 2.5, 0.34, 20), spot), PALE, "Smooth", limb=H)
        locks(ht, [((B + s * 12, y, z), (-s, 0, 0)) for y, z in ((16.7, 1.4), (16.2, 0.2), (17.1, -0.6))], 1.4, 0.9, out=0.25, limb=H)
        locks(ht, [((B + s * x, y, 12), (0, 0, -1)) for x, y in ((3.35, 16.5),)], 1.3, 0.8, out=0.2, limb=H, color=MID)
    locks(ht, [((B + x, y, -12), (0, 0, 1)) for x, y in ((-2, 16.2), (0, 16.6), (2, 16.2), (-1.1, 15.2), (1.1, 15.2))], 1.6, 0.95, out=0.2, limb=H)
    m.add(fluff([(on(ht, (B + x, y, 12)).translation, (x * 0.35, -0.55, 0.6), (0, 0.5, 1), 1.25, 0.72, 0.1) for x, y in ((-1.75, 19.75), (-0.85, 20.05), (0.1, 20.15), (0.95, 20.0), (1.8, 19.7))]), MID, "Stud", limb=H)
    # button in the ear, with its yellow tag
    m.add(move(lathe([(0, -0.3), (0.42, -0.3), (0.42, 0.1), (0.3, 0.24), (0, 0.27)], 18), at(B + 4.9, 18.7, 1.75, ry=10) @ rot(x=90)), BRASS, "Chrome", limb=H)
    tag = m.limb("Tag", (B + 4.9, 18.7, 1.8), "turn z 4 2.4", up=H)
    m.add(move(plate(rect(4.2, 1.6, 0.12, 2), 0.16, r=0.04), at(B + 6.75, 18.2, 1.8, rz=-6)), (244, 200, 48), "Smooth", limb=tag)
    m.text(B + 6.95, 18.18, 1.92, 3.5, 1.1, "STEIFTON", "STIEFTON", color=(120, 20, 24), turn=rot(z=-6), limb=tag)
    # the rain hat, tilted far back; it lifts a little
    hat = m.limb("Hat", (B + 1.5, 19.6, -2.2), "turn z -5 5.2 pulse", up=H)
    tilt = at(B - 0.1, 20.1, -1.5, rx=-27, rz=3)
    wave_ = lambda p: V(p.x, p.y + 0.16 * sin(3 * atan2(p.z, p.x)) * max(0, (Vector((p.x, 0, p.z)).length - 3.3) / 1.8), p.z)
    shape = warp(lathe([(0, 2.0), (2.6, 1.8), (3.0, 0.2), (4.6, -0.55), (4.95, -0.75), (5.05, -0.6), (4.95, -0.42), (3.4, 0.35), (3.12, 0.8), (3.0, 1.9), (2.5, 2.75), (1.4, 3.15), (0, 3.25)], 44), wave_); st = tree(shape)
    m.add(move(shape, tilt), COAT, "Stud", limb=hat)
    m.add(move(lathe([(3.05, 0.5), (3.32, 0.45), (3.26, 1.25), (3.0, 1.3)], 44, close=True), tilt), LEATHER, "Smooth", limb=hat)
    prints = [(on(st, (cos(a) * r, 9, sin(a) * r), (0, -1, 0)), q) for r, n in ((4.2, 18), (1.5, 6)) for q, a in [(pawprint(0.95) if i % 2 else diamond(1.05), 2 * pi * i / n) for i in range(n)]]
    prints += [(on(st, (cos(a) * 9, 1.95, sin(a) * 9), (-cos(a), 0, -sin(a))), q) for q, a in [(pawprint(0.95) if i % 2 else diamond(1.05), 2 * pi * i / 14) for i in range(14)]]
    prints += [(on(st, (cos(a) * 3.9, -9, sin(a) * 3.9), (0, 1, 0)), q) for q, a in [(pawprint(0.95) if i % 2 else diamond(1.05), 2 * pi * i / 16) for i in range(16)]]
    m.add(move(chips(prints), tilt), PRINT, "Flat", limb=hat)
    # ---- the travel trunk
    TX, W, HH, D, Z = 6.75, 6.6, 5.5, 3.3, 0.9
    m.add(box(TX, 0.1, Z, W, HH, D, r=0.1, seg=1), (82, 53, 36), "Stud")
    t = 0.62
    rail = []
    for y in (0.34, HH - 0.1):
        for z in (Z - D / 2 + 0.2, Z + D / 2 - 0.2): rail.append(box(TX, y - 0.3, z, W + 0.24, t, t, r=0.08, seg=1))
        for s in (-1, 1): rail.append(box(TX + s * (W / 2 - 0.2), y - 0.3, Z, t, t, D + 0.24, r=0.08, seg=1))
    for s in (-1, 1):
        for z in (Z - D / 2 + 0.2, Z + D / 2 - 0.2): rail.append(box(TX + s * (W / 2 - 0.2), 0.12, z, t + 0.02, HH - 0.2, t + 0.02, r=0.08, seg=1))
    m.add(join(rail), LEATHER, "Smooth")
    m.add(join([box(TX + s * (W / 2 - 0.12), y, z, 0.98, 0.98, 0.98, r=0.16, seg=1) for s in (-1, 1) for y in (0, HH - 0.72) for z in (Z - D / 2 + 0.12, Z + D / 2 - 0.12)]), BRASS, "Chrome")
    F = Z + D / 2
    m.add(box(TX, 3.98, Z, W + 0.1, 0.14, D + 0.1), INK, "Smooth")
    # brass nails under the lid
    for when, n in ((m.real("count"), 7), (m.fake("count"), 6)):
        m.add(join([move(dome(0.54, 0.22, 10), at(TX + (i - (n - 1) / 2) * 4.6 / (n - 1), HH - 0.13, F + 0.12)) for i in range(n)]), BRASS, "Chrome", when=when)
    # lock, two latches, handle
    m.add(join(box(TX, 3.0, F + 0.08, 1.5, 1.75, 0.3, r=0.12, seg=2), box(TX, 3.25, F + 0.24, 0.8, 1.15, 0.26, r=0.1, seg=2)), BRASS, "Chrome")
    m.add(join(move(cylZ(0, 0, 0, 0.3, 0.1, 10), at(TX, 3.95, F + 0.38)), box(TX, 3.5, F + 0.38, 0.13, 0.45, 0.1)), INK, "Smooth")
    for s in (-1, 1): m.add(box(TX + s * 2.05, 3.25, F + 0.06, 0.5, 1.5, 0.28, r=0.1, seg=2), BRASS, "Chrome")
    m.add(tube([(TX - 3.6, HH + 0.1, Z), (TX - 3.4, HH + 0.75, Z), (TX - 2.6, HH + 1.15, Z), (TX - 1.7, HH + 1.15, Z), (TX - 0.9, HH + 0.75, Z), (TX - 0.7, HH + 0.1, Z)], 0.27, 10, soft=3), LEATHER, "Smooth")
    # its pattern: straight rows on a real one
    def canvas(turn):
        q = []
        for zz, ry, half in ((F, 0, W / 2), (Z - D / 2, 180, W / 2), (0, 90, D / 2)):
            for y0, y1 in ((0.75, 3.85),):
                for i in range(-6, 7):
                    for j in range(-5, 6):
                        a, b = (i + 0.5 * (j % 2)) * 1.12, j * 0.98
                        x, y = a * cos(turn) - b * sin(turn), 2.35 + a * sin(turn) + b * cos(turn)
                        if abs(x) > half - 0.78 or not y0 < y < y1: continue
                        if ry == 0 and (abs(x) < 1.05 and y > 2.65 or abs(abs(x) - 2.05) < 0.55 and y > 2.9): continue
                        M = at(TX + W / 2, y, Z - x, ry=90) if ry == 90 else at(TX + (x if ry == 0 else -x), y, zz, ry=ry)
                        q.append((M @ rot(z=degrees(turn)), pawprint(0.95) if (i + j) % 2 else diamond(1.05)))
        return chips(q)
    m.add(canvas(0), PRINT, "Flat", when=m.real("seams"))
    m.add(canvas(radians(9)), PRINT, "Flat", when=m.fake("seams"))


# CHUCKSTER 70: the canvas shoe with the white rubber toe
@item("chuckster", "Chuckster 70", "Sneakers", "Common", yaw=22)
def chuckster(m):
    CANVAS, STRIP, LINING, LACE, THREAD, RED, GUM, SILVER = (44, 44, 48), (60, 60, 65), (226, 212, 182), (238, 236, 228), (218, 212, 198), (186, 38, 44), (150, 98, 54), (186, 190, 198)
    RUBBER, ROUGH = m.tone((238, 233, 222), (238, 219, 172)), m.tone((212, 206, 194), (212, 192, 146))
    lift_toe = lambda x: 0.6 * max(0, (-4.5 - x) / 5.5) ** 2
    spring = lambda p: V(p.x, p.y + lift_toe(p.x), p.z)
    # the foot: every section goes from a point on the instep (a) to a point on the sole or the heel (b)
    rows = [(-9.72, 2.2, -9.65, 1.5, 0.8, 2.2, 2.5), (-9.35, 2.85, -9.2, 1.3, 1.75, 2.2, 3), (-8.7, 3.3, -8.4, 1.2, 2.6, 2.2, 4), (-7.7, 3.7, -7.3, 1.2, 3.25, 2.2, 5), (-6.3, 4.05, -5.8, 1.2, 3.65, 2.2, 6),
        (-4.9, 4.45, -4.0, 1.2, 3.75, 2.2, 6), (-3.5, 5.15, -1.8, 1.2, 3.6, 2.2, 6), (-2.2, 6.05, 1.0, 1.2, 3.3, 2.25, 6), (-1.0, 7.15, 4.4, 1.2, 3.1, 2.35, 6), (0.05, 8.35, 8.0, 1.25, 3.1, 2.5, 5),
        (0.95, 9.55, 9.75, 3.2, 3.15, 2.6, 3), (1.6, 10.6, 9.6, 5.6, 3.1, 2.7, 2.6), (2.05, 11.4, 9.3, 8.2, 3.0, 2.8, 2.5), (2.3, 12.0, 9.65, 11.2, 3.0, 2.8, 2.5)]
    def rings(rows, n, soft, k=0.0):
        L = [line_of([r[i] for r in rows], soft) for i in range(7)]; out = []
        for xa, ya, xb, yb, w, et, eb in zip(*L):
            a, b = V(xa, ya), V(xb, yb); mid, half = (a + b) / 2, (a - b) / 2
            half = half * (1 + k / half.length); q = []
            for j in range(n):
                c, s = cos(2 * pi * (j + 0.5) / n), sin(2 * pi * (j + 0.5) / n); e = et if s > 0 else eb
                p = mid + half * math.copysign(abs(s) ** (2 / e), s); q.append(V(p.x, p.y, math.copysign(abs(c) ** (2 / e), c) * (w + k)))
            out.append(q)
        return out
    plain = loft(rings(rows, 40, 3)); body = warp(copy(plain), spring)
    helpers = []
    def aid(o): helpers.append(o); return o # bodies that I only measure on: they go away at the end
    skin = aid(grow(body, 0.3)); T = tree(skin); aid(body)
    # the line of the sole: once around the foot
    pt = tree(plain); hits = []
    for i in range(300):
        a = 2 * pi * i / 300; d = V(cos(a), 0, sin(a)); loc = pt.ray_cast(V(0, 2.0, 0) + d * 30, -d)[0]; hits.append(V(loc.x, 0, loc.z))
    def even(q, n):
        q = q + [q[0]]; l = [0]
        for a, b in zip(q, q[1:]): l.append(l[-1] + (b - a).length)
        out, k = [], 0
        for i in range(n):
            s = l[-1] * i / n
            while l[k + 1] < s: k += 1
            out.append(q[k].lerp(q[k + 1], (s - l[k]) / max(1e-6, l[k + 1] - l[k])))
        return out
    way = even(hits, 84)
    for _ in range(3): way = [(way[i - 1] + way[i] * 2 + way[(i + 1) % 84]) / 4 for i in range(84)]
    bpy.data.objects.remove(plain, do_unlink=True)
    out_ = []
    for i in range(84):
        t = way[(i + 1) % 84] - way[i - 1]; q = V(t.z, 0, -t.x).normalized(); out_.append(q if q.dot(way[i]) > 0 else -q)
    edge = lambda i, y, k: spring(way[i % 84] + out_[i % 84] * k + V(0, y, 0))
    band = lambda q: loft([[edge(i, y, k) for i in range(84)] for y, k in q])
    m.add(band([(0, 0.3), (0.1, 0.46), (0.36, 0.5), (0.46, 0.4)]), GUM, "Stud")
    m.add(band([(0.4, 0.3), (0.42, 0.42), (2.08, 0.46), (2.2, 0.4), (2.22, 0.1)]), RUBBER, "Paint")
    # rough bumper around the toe
    front = [i % 84 for i in range(84, 168)]; front = [i for i in front if way[i].x < -3.9]
    k0 = max(range(len(front)), key=lambda j: abs((front[(j + 1) % len(front)] - front[j]) % 84)); front = front[k0 + 1:] + front[:k0 + 1]
    m.add(loft([[edge(i, 0.46, 0.3), edge(i, 0.5, 0.6), edge(i, 0.62, 0.68), edge(i, 1.7, 0.68), edge(i, 1.84, 0.58), edge(i, 1.86, 0.3)] for i in front]), RUBBER, "Paint")
    bumps, step = [], 0
    for a, b in zip(front, front[1:]):
        for t in (0.25, 0.75):
            for r, y in enumerate((0.8, 1.16, 1.52)):
                yy = y + (0.18 if step % 2 else 0) - 0.09
                p = edge(a, yy, 0.68).lerp(edge(b, yy, 0.68), t); n = out_[a].lerp(out_[b], t).normalized(); up = V(0, 1, 0); x = up.cross(n)
                M = Matrix((x, up, n)).transposed().to_4x4(); M.translation = p; bumps.append((M, [[(0, 0.17), (-0.19, 0), (0, -0.17), (0.19, 0)]]))
            step += 1
    m.add(chips(bumps, 0.06, 0.1), ROUGH, "Paint")
    # two lines on the sole
    m.add(tube([edge(i, 2.24, 0.4) for i in range(84)], 0.16, 6, closed=True), RED, "Smooth")
    back = [i for i in range(84) if way[i].x >= -4.4]; k0 = max(range(len(back)), key=lambda j: (back[(j + 1) % len(back)] - back[j]) % 84); back = back[k0 + 1:] + back[:k0 + 1]
    for when, wave in ((m.real("seams"), 0.0), (m.fake("seams"), 0.2)):
        m.add(tube([edge(i, 1.18 + wave * sin(j * 0.72), 0.41) for j, i in enumerate(back)], 0.11, 6), INK, "Smooth", when=when)
    # inside: a hole with light lining
    hole = [(3.6, 4.4, 8.6, 4.4, 2.0, 2.6, 2.5), (2.7, 5.2, 9.0, 4.9, 2.5, 2.6, 2.5), (1.7, 7.4, 9.1, 6.4, 2.75, 2.6, 2.5), (1.85, 9.6, 9.05, 8.2, 2.75, 2.7, 2.5), (2.65, 12.0, 9.3, 11.2, 2.68, 2.8, 2.5), (2.85, 12.9, 9.45, 12.1, 2.68, 2.8, 2.5)]
    cave = lambda k: move(loft(rings(hole, 28, 2, k)), (0, -2.5 * k - 0.1, 0)) # every layer gets a hole of its own size, so no two faces lie in one place
    base = cut(copy(body), cave(-0.04))
    m.add(base, CANVAS, "Stud")
    m.add(cut(cut(loft(rings(hole[:-1], 28, 2, 0.03)), loft(rings([(3.7, 4.65, 8.6, 4.6, 2.0, 2.6, 2.5)] + hole[1:], 28, 2, -0.16))), box(5, 11.9, 0, 20, 4, 20)), LINING, "Stud")
    # the two sides lie on the foot and leave the middle free for the tongue
    slot = [(-13, 7), (-6.9, 7), (-6.7, 3.4), (-6.1, 2.2), (-5.4, 1.25), (-4.6, 0.95), (-1, 0.95), (2.0, 1.15), (3.4, 1.2)]
    slot = slot + [(x, -z) for x, z in slot[::-1]]
    down = at(0, 6, 0) @ rot(x=-90)
    sides = cut(cut(copy(skin), cave(0.05)), move(plate(slot, 30), down))
    m.add(sides, CANVAS, "Stud")
    m.add(printed(body, [(-13, -7), (-6.95, -7), (-6.95, -3), (-6.65, -1.5), (-6.55, 0), (-6.65, 1.5), (-6.95, 3), (-6.95, 7), (-13, 7)], at(0, 3, 0) @ rot(x=-90), 0.17, 8), RUBBER, "Paint")
    rim = rings(rows, 40, 3)[-1]
    m.add(tube([p + V(0, 0.02, 0) for p in rim], 0.33, 8, closed=True), STRIP, "Smooth")
    # heel strip and heel label
    m.add(cut(printed(body, rect(1.6, 9.6, 0.1, 2), at(9.0, 6.7, 0, ry=90), 0.42, 6), cave(0.12)), STRIP, "Stud")
    hx = max(p.x for p in way) + 0.42
    m.add(move(plate(rect(3.5, 1.45, 0.2), 0.3, r=0.06), at(hx, 1.24, 0, ry=90)), RUBBER, "Paint")
    m.text(hx + 0.2, 1.24, 0, 3.2, 0.85, "CHUCKSTER", "CHUKCSTER", color=RED, turn=rot(y=90))
    # the instep: places along the tongue
    top = [V(a, b + lift_toe(a)) for a, b in zip(line_of([r[0] for r in rows[4:]], 6), line_of([r[1] for r in rows[4:]], 6))]
    L = [0]
    for a, b in zip(top, top[1:]): L.append(L[-1] + (b - a).length)
    def inst(s):
        k = max(0, min(len(L) - 2, sum(1 for v in L if v <= s) - 1)); t = (top[k + 1] - top[k]).normalized()
        return top[k] + t * (s - L[k]), t, V(-t.y, t.x, 0)
    def spot(s, z, lift=0.0):
        p, t, n = inst(s); M = on(T, p + n * 6 + V(0, 0, z), -n); q = V(M[0][2], M[1][2], M[2][2])
        return M.translation + q * lift
    s0, s1 = 1.75, L[-1] - 0.85; ds = (s1 - s0) / 7
    m.add(strip([inst(s)[0] + inst(s)[2] * k for s, k in ((1.0, -0.2), (3, 0.08), (5.2, 0.1), (7.4, 0.1), (L[-1], 0.1))] + [inst(L[-1])[0] + V(0.15, 0.75, 0), inst(L[-1])[0] + V(0.1, 1.35, 0), inst(L[-1])[0] + V(0.08, 1.5, 0)], [0.9, 1.1, 1.25, 1.35, 1.6, 1.7, 1.35, 0.7], [0.14, 0.16, 0.16, 0.17, 0.22, 0.24, 0.2, 0.08], n=16, soft=4, e=2.6), STRIP, "Stud")
    # the light lining looks out at the edge of the opening
    for g in (-1, 1):
        q = [on(T, (p.x, 20, g * p.y), (0, -1, 0)).translation - V(0, 0.03, 0) for p in curve([(-6.45, 2.85, 0), (-6.1, 2.2, 0), (-5.4, 1.25, 0), (-4.6, 0.97, 0), (-2.8, 0.97, 0), (-1, 0.97, 0), (0.6, 1.07, 0), (1.75, 1.13, 0)], 5)]
        m.add(tube(q, 0.085, 6), LINING, "Smooth")
    # eyelets
    hole_ = [(0.2, -0.12), (0.43, -0.12), (0.45, 0.03), (0.34, 0.12), (0.21, 0.05)]
    wide = lambda k: 2.1 + 0.03 * k
    def eyelet(M, k=1.0): return move(lathe([(r * k, y * k) for r, y in hole_], 14, close=True), M @ rot(x=90)), move(plate(circle(0.5 * k, 10), 0.06), M @ at(z=0.0))
    def eyes(ks): return [on(T, inst(s0 + ds * k)[0] + inst(s0 + ds * k)[2] * 6 + V(0, 0, s * wide(k)), -inst(s0 + ds * k)[2]) for k in ks for s in (-1, 1)]
    vents = [on(T, (x, 3.35, s * 9), (0, 0, -s)) for x in (1.2, 3.6) for s in (-1, 1)]
    a = [eyelet(M) for M in eyes(range(7))] + [eyelet(M, 0.82) for M in vents]
    m.add(join([p[0] for p in a]), SILVER, "Chrome"); m.add(join([p[1] for p in a]), INK, "Flat")
    a = [eyelet(M) for M in eyes([7])]
    m.add(join([p[0] for p in a]), SILVER, "Chrome", when=m.real("count")); m.add(join([p[1] for p in a]), INK, "Flat", when=m.real("count"))
    # laces: one straight bar, then crosses
    laces = [strip([spot(s0, z, l) for z, l in ((-wide(0), -0.02), (-1.5, 0.16), (-0.8, 0.2), (0, 0.22), (0.8, 0.2), (1.5, 0.16), (wide(0), -0.02))], 0.3, 0.075, inst(s0)[1], 6, 2)]
    for k in range(1, 7):
        s = s0 + ds * k; t = inst(s - ds * 0.4)[1]
        for g in (-1, 1): laces.append(strip([spot(s, g * wide(k), -0.02), spot(s - ds * 0.12, g * 1.5, 0.17), spot(s - ds * 0.3, g * 0.8, 0.17 + 0.03 * g), spot(s - ds * 0.5, 0, 0.08 + 0.07 * g), spot(s - ds * 0.75, -g * 0.75, -0.02), spot(s - ds * 0.85, -g * 1.15, -0.12)], 0.3, 0.075, t, 6, 2))
    m.add(laces, LACE, "Stud")
    # the bow
    s = s0 + ds * 6; K = spot(s, 0, 0.42); _, t, n = inst(s)
    at_ = lambda z, up, out: K + V(0, 0, z) + t * up + n * out
    m.add(pillow(K.x, K.y, K.z, 0.75, 0.8, 0.85, 2.4, n=14), LACE, "Stud")
    for g in (-1, 1):
        l = m.limb("BowLeft" if g < 0 else "BowRight", tuple(K), "turn x %s 2.6 pulse" % (-5 * g))
        m.add(strip([at_(0.1 * g, 0.1, 0), at_(1.1 * g, 0.75, 0.35), at_(2.3 * g, 0.95, 0.3), at_(3.3 * g, 0.35, 0.1), at_(3.35 * g, -0.45, 0.05), at_(2.4 * g, -0.6, 0.25), at_(1.2 * g, -0.15, 0.3), at_(0.1 * g, 0, 0.05)], 0.32, 0.08, n, 6, 4), LACE, "Stud", limb=l)
        q = [K + V(0, 0, 0.1 * g), K + V(-0.55, -0.1, 1.1 * g), K + V(-0.45, -0.8, 2.6 * g), K + V(0.0, -2.0, 3.65 * g), K + V(0.35, -3.6, 4.0 * g), K + V(0.3, -4.4, 4.05 * g)]
        m.add(strip(q, 0.3, 0.08, V(1, 0.2, 0), 6, 4), LACE, "Stud", limb=l)
        d = (q[-1] - q[-2]).normalized(); m.add(tube([q[-1] - d * 0.1, q[-1] + d * 0.65], 0.13, 8), SILVER, "Chrome", limb=l)
    # white double seams
    def seam(dense, d):
        """short stitches along places on the canvas. dense = list of (from, direction)"""
        pts = [(M.translation, V(M[0][2], M[1][2], M[2][2])) for M in [on(T, p, d_) for p, d_ in dense]]; q, l, want = [], 0, 0.15
        for (a, n1), (b, n2) in zip(pts, pts[1:]):
            h = (b - a).length
            while want < l + h and h > 1e-6:
                x = (b - a).normalized(); n = (n1 + n2).normalized(); y = n.cross(x).normalized(); n = x.cross(y)
                M = Matrix((x, y, n)).transposed().to_4x4(); M.translation = a.lerp(b, (want - l) / h) + n * d; q.append((M, [[(-0.17, -0.055), (0.17, -0.055), (0.17, 0.055), (-0.17, 0.055)]])); want += 0.52
            l += h
        return q
    seams = []
    for g in (-1, 1):
        side = lambda pts: [((p.x, p.y, g * 12), (0, 0, -g)) for p in curve([(x, y, 0) for x, y in pts], 8)]
        for k in (0, 0.26):
            seams += seam(side([(-6.2 + k, 2.9 - k * 0.3), (-4.9, 3.35 - k), (-3.2, 3.75 - k), (-1.5, 4.8 - k * 0.8), (-0.1 + k * 0.4, 6.3 - k * 0.7), (1.1 + k * 0.8, 8.1 - k * 0.4), (2.15 + k * 0.9, 9.8), (2.9 + k, 11.3)]), 0.0)
            seams += seam(side([(3.4, 11.35 - k), (6, 11.05 - k), (8.6, 10.75 - k)]), 0.0)
        edge_ = [(p, d_) for p, d_ in [(inst(q)[0] + inst(q)[2] * 6 + V(0, 0, g * (1.22 + 0.024 * q)), -inst(q)[2]) for q in [1.6 + 0.35 * i for i in range(23)] if q < L[-1] - 0.3]]
        seams += seam([((x, 20, g * z), (0, -1, 0)) for x, z in ((-6.35, 3.2), (-6.1, 2.75), (-5.75, 2.2), (-5.3, 1.7))] + edge_, 0.0)
    m.add(chips(seams, 0.035, 0.12), THREAD, "Flat")
    T = tree(aid(grow(body, 0.42)))
    m.add(chips([c for z in (-0.62, -0.4, 0.4, 0.62) for c in seam([((16, y, z), (-1, 0, 0)) for y in [2.8 + 0.4 * i for i in range(21)]], 0.0)], 0.035, 0.12), THREAD, "Flat")
    # the patch at the ankle: a thrown ball
    T = tree(skin); P = on(T, (6.35, 8.15, 12), (0, 0, -1), lift=0.1); R4 = P.to_3x3().to_4x4()
    m.add(move(plate(circle(4.1, 40), 0.36, r=0.06), P), (240, 238, 230), "Flat")
    m.add(chips([(P @ rot(z=i * 15) @ at(0, 1.83, 0.18), [[(-0.15, -0.045), (0.15, -0.045), (0.15, 0.045), (-0.15, 0.045)]]) for i in range(24)], 0.04, 0.1), (40, 66, 140), "Flat")
    for y, x0, x1 in ((0.98, 0.48, 1.2), (0.62, 0.62, 1.5), (0.26, 0.48, 1.25)): m.add(move(plate([(x0, y - 0.09), (x1, y - 0.03), (x1, y + 0.03), (x0, y + 0.09)], 0.1), P @ at(z=0.18)), (40, 66, 140), "Flat")
    c = P @ V(-0.25, 0.62, 0.18)
    ball_ = m.limb("Ball", tuple(c), "spin z 7", turn=R4); B4 = R4.copy(); B4.translation = c
    m.add(move(plate(circle(1.5, 28), 0.14, r=0.03), B4), (222, 112, 38), "Flat", limb=ball_)
    arc = lambda cx, r, a0, a1: tube([(cx + cos(radians(lerp(a0, a1, i / 8))) * r, sin(radians(lerp(a0, a1, i / 8))) * r, 0.07) for i in range(9)], 0.04, 5)
    m.add(move(join(arc(0, 0.72, 0, 180), arc(0, 0.72, 180, 360), tube([(-0.7, 0, 0.07), (0.7, 0, 0.07)], 0.04, 5), tube([(0, -0.7, 0.07), (0, 0.7, 0.07)], 0.04, 5), arc(1.0, 0.75, 135, 225), arc(-1.0, 0.75, -45, 45)), B4), INK, "Flat", limb=ball_)
    c = P @ V(0, -0.52, 0.25); m.text(c.x, c.y, c.z, 3.4, 0.8, "CHUCKSTER", "CHUKCSTER", color=RED, turn=R4)
    c = P @ V(0, -1.22, 0.25); m.text(c.x, c.y, c.z, 1.4, 0.6, "70", color=(40, 66, 140), turn=R4)
    for o in helpers: bpy.data.objects.remove(o, do_unlink=True)
