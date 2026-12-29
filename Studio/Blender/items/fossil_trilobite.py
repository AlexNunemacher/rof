"""Fossils, the trilobite. Photos: References/Item Photos/Trilobyte. The tools for reliefs are the same as in coins.py"""
from rof import *
import numpy as np
from mathutils.geometry import delaunay_2d_cdt
import random
from math import hypot

def evenly(pts, step, closed=False):
    """the same line with points about every step"""
    P = [Vector((p[0], p[1])) for p in pts]
    if closed: P.append(P[0])
    out = []
    for a, b in zip(P, P[1:]):
        k = max(1, round((b - a).length / step))
        out += [a.lerp(b, i / k) for i in range(k)]
    return out if closed else out + [P[-1]]
def far(X, Y, line, closed=False):
    """distance of many points to a line, and where on the line (0 to 1)"""
    L = np.array([(p[0], p[1]) for p in line] + ([(line[0][0], line[0][1])] if closed else []), float)
    a, b = L[:-1], L[1:]
    d = b - a; n = np.maximum((d ** 2).sum(1), 1e-12)
    t = np.clip(((X[:, None] - a[:, 0]) * d[:, 0] + (Y[:, None] - a[:, 1]) * d[:, 1]) / n, 0, 1)
    q = np.hypot(X[:, None] - a[:, 0] - t * d[:, 0], Y[:, None] - a[:, 1] - t * d[:, 1])
    i = q.argmin(1); r = np.arange(len(X))
    s = np.concatenate([[0], np.cumsum(np.sqrt(n))])
    return q[r, i], (s[i] + t[r, i] * np.sqrt(n)[i]) / max(s[-1], 1e-9)
def inside(X, Y, line):
    L = np.array([(p[0], p[1]) for p in line], float); M = np.roll(L, -1, 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        c = ((L[:, 1] > Y[:, None]) != (M[:, 1] > Y[:, None])) & (X[:, None] < (M[:, 0] - L[:, 0]) * (Y[:, None] - L[:, 1]) / (M[:, 1] - L[:, 1]) + L[:, 0])
    return c.sum(1) % 2 == 1
def line(pts, w, h, n=6, taper=1): return ("line", curve(pts, n) if n and len(pts) > 2 else [Vector((*p, 0)) for p in pts], w, h, taper)   # a ridge (h > 0) or a groove (h < 0), w = half width
def oval_(x, y, rx, ry, h, deg=0): return ("oval", x, y, rx, ry, h, deg)                                                                  # a soft hill or dent
def relief(outline, h, r, step=0.3, marks=(), low=0.12, deep=0.25, holes=(), fine=True, soft=0.12, jitter=0):
    """outline = closed line, h = height of the dome, r = so far from the edge it is full. low = height of the steep edge, deep = so far it goes into the coin.
    marks = line(...), oval_(...) or a function(X, Y) -> height"""
    rings = [evenly(outline, step, True)] + [evenly(q, step, True) for q in holes]
    edge = [p for q in rings for p in q]
    ex, ey = np.array([p.x for p in edge]), np.array([p.y for p in edge])
    want = []
    if fine:
        for q in marks:
            if callable(q): continue
            if q[0] == "line":
                for o in (0, -q[2] * 0.95, q[2] * 0.95):
                    way = evenly(q[1], max(step * 0.8, 0.12))
                    for i, p in enumerate(way):
                        t = (way[min(i + 1, len(way) - 1)] - way[max(i - 1, 0)]).normalized()
                        want.append((p.x - t.y * o, p.y + t.x * o))
            else:
                a = radians(q[6]); k = max(6, int(4 * (q[3] + q[4]) / step))
                want.append((q[1], q[2]))
                for f in (0.55, 1):
                    for i in range(k):
                        u, v = cos(2 * pi * i / k) * q[3] * f, sin(2 * pi * i / k) * q[4] * f
                        want.append((q[1] + u * cos(a) - v * sin(a), q[2] + u * sin(a) + v * cos(a)))
    lines = [] # lines that run along the edge, so the border between dark and light is clean
    for q in rings:
        turn_ = 1 if sum(a.x * b.y - b.x * a.y for a, b in zip(q, q[1:] + q[:1])) > 0 else -1
        if q is not rings[0]: turn_ = -turn_
        for d in (min(r * 0.3, step), min(r * 0.3, step) + step * 0.75):
            p = []
            for i, a in enumerate(q):
                t = (q[(i + 1) % len(q)] - q[i - 1])
                if t.length > 1e-6: t.normalize(); p.append((a.x - t.y * turn_ * d, a.y + t.x * turn_ * d))
            X, Y = np.array([v[0] for v in p]), np.array([v[1] for v in p])
            D = np.full(len(X), 1e9)
            for w in rings: D = np.minimum(D, far(X, Y, w, True)[0])
            lines += [v for v, e in zip(p, D) if e > d * 0.93]
    x0, x1, y0, y1 = ex.min(), ex.max(), ey.min(), ey.max()
    rows, j = [], 0
    y = y0 + step * 0.4
    while y < y1:
        x = x0 + step * (0.5 if j % 2 else 0.05)
        while x < x1: rows.append((x + jitter * step * noise.noise(V(x * 7.3, y * 5.1, 2)) * 1.6, y + jitter * step * noise.noise(V(x * 6.1, y * 8.7, 9)) * 1.6)); x += step
        y += step * 0.866; j += 1
    seen, keep = {}, []
    def free(p, d):
        c = (int(p[0] // step), int(p[1] // step))
        for a in range(-1, 2):
            for b in range(-1, 2):
                for q in seen.get((c[0] + a, c[1] + b), ()):
                    if (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2 < d * d: return False
        return True
    def put(p): seen.setdefault((int(p[0] // step), int(p[1] // step)), []).append(p)
    for p in edge: put((p.x, p.y))
    for group, d in ((want, 0.42), (lines, 0.5), (rows, 0.72)):
        if not group: continue
        G = np.array(group, float)
        ok = inside(G[:, 0], G[:, 1], rings[0])
        for q in rings[1:]: ok &= ~inside(G[:, 0], G[:, 1], q)
        for p, o in zip(group, ok):
            if o and free(p, step * d): put(p); keep.append(p)
    cons, at0 = [], 0
    for q in rings: cons.append([(at0 + i, at0 + (i + 1) % len(q)) for i in range(len(q))]); at0 += len(q)
    E = [e for c in cons for e in c]
    pts = [Vector((p.x, p.y)) for p in edge] + [Vector(p) for p in keep]
    v, _, f, _, _, _ = delaunay_2d_cdt(pts, E, [], 2 if holes else 1, 1e-5)
    X, Y = np.array([p.x for p in v]), np.array([p.y for p in v])
    D = np.full(len(X), 1e9)
    for q in rings: D = np.minimum(D, far(X, Y, q, True)[0])
    Z = low + h * np.sqrt(np.maximum(0, 1 - (1 - np.minimum(D / r, 1)) ** 2))
    fade = np.minimum(1, D / soft)
    for q in marks:
        if callable(q): Z += q(X, Y) * fade
        elif q[0] == "line":
            d, t = far(X, Y, q[1])
            w = q[2] * (1 - q[4] * 0.6 * np.abs(2 * t - 1) ** 2)
            Z += q[3] * np.where(d < w, 0.5 + 0.5 * np.cos(pi * np.minimum(d / w, 1)), 0) * (1 - q[4] * np.abs(2 * t - 1) ** 4) * fade
        else:
            a = radians(q[6]); dx, dy = X - q[1], Y - q[2]
            d = np.hypot((dx * cos(a) + dy * sin(a)) / q[3], (-dx * sin(a) + dy * cos(a)) / q[4])
            Z += q[5] * np.where(d < 1, 0.5 + 0.5 * np.cos(pi * np.minimum(d, 1)), 0) * fade
    Z = np.maximum(Z, 0.05)
    top = [(p.x, p.y, z) for p, z in zip(v, Z)]
    faces = [tuple(q) for q in f]
    # the wall down into the coin and a cheap ground, made only of the points of the edge
    count = {}
    for q in faces:
        for a, b in zip(q, q[1:] + q[:1]): count[(a, b)] = 1
    rim = [(a, b) for a, b in count if (b, a) not in count]
    n0 = len(top); low_ = {}
    for a, b in rim:
        for c in (a, b):
            if c not in low_: low_[c] = n0 + len(low_); top.append((v[c].x, v[c].y, -deep))
    faces += [(b, a, low_[a], low_[b]) for a, b in rim]
    ids = list(low_); back = {c: i for i, c in enumerate(ids)}
    g = delaunay_2d_cdt([v[c] for c in ids], [(back[a], back[b]) for a, b in rim], [], 2 if holes else 1, 1e-6)
    if len(g[0]) == len(ids): faces += [tuple(low_[ids[i]] for i in reversed(q)) for q in g[2]]
    else: raise Exception("relief: the outline crosses itself")
    return clean(mesh(top, faces), 1e-5)
def soft(pts, n=3, closed=True): return [tuple(p[:2]) for p in curve(pts, n, closed)]

# TRILOBYTE: a trilobite with big eyes on its broken stone plate. Eight body rings, because eight bits are a byte
def both_sides(right): return right + [(-x, y) for x, y in right[::-1] if abs(x) > 1e-6]
def broken(outline, z0, z1, seed, wild=0.3, step=1.1, r=0.22):
    """a layer of stone with a rough broken edge, between z0 and z1"""
    p = evenly(outline, step, True)
    q = [(a.x + wild * noise.noise(V(a.x * 0.9, a.y * 0.9, seed)) * 1.8 + wild * 0.5 * noise.noise(V(a.x * 3.1, a.y * 3.1, seed + 9)), a.y + wild * noise.noise(V(a.y * 0.9, a.x * 0.9, seed + 4)) * 1.8) for a in p]
    return move(plate(q, z1 - z0, r, 1), at(0, 0, (z0 + z1) / 2))
def bodyring(yc, w, a, p, back=0.75):
    """one ring of the body: an arch in the middle and a rib to each side. w = half width, a = half width of the arch, p = distance to the next ring"""
    prof = [(0.52, None), (0.52, 0.62), (0.4, 0.2), (0.2, 0.0), (-0.1, 0.0), (-0.3, 0.12), (-0.44, 0.38), (-0.52, 0.66), (-0.52, None)]      # (along the body, so much lower than the crest)
    xs = [w * q for q in (0.86, 0.94, 1.0)]
    xs = [a * sin(pi / 2 * i / 4) for i in range(5)] + [a + 0.18] + [a + (w * 0.86 - a) * i / 5 for i in range(1, 5)] + xs
    xs = [-x for x in xs[:0:-1]] + xs
    out = []
    for x in xs:
        t = abs(x)
        if t < a: z = 1.2 + 0.95 * math.sqrt(max(0, 1 - (t / a) ** 2)); y = 0.1 * (1 - (t / a) ** 2)
        else:
            u = (t - a) / (w - a)
            z = 1.05 + 0.3 * sin(pi * min(1, u * 1.15)) - 0.75 * max(0, (u - 0.45) / 0.55) ** 2; y = -back * max(0, (u - 0.35) / 0.65) ** 2
        k = 1 if t < w * 0.9 else 0.92 if t < w * 0.97 else 0.55
        if t >= w * 0.97: z *= 0.72
        out.append([(x, yc + y + e * p * k, -0.35 if h is None else z - h * min(1, z / 1.1)) for e, h in prof])
    return loft(out)
@item("trilobyte", "Trilobyte", "Fossils", "Common", yaw=14, row=16)
def trilobyte(m):
    STONE, STONED, STONEDD, HALO = (150, 147, 140), (122, 120, 116), (110, 109, 108), (178, 172, 160)
    BODY = [m.tone(a, b) for a, b in (((60, 38, 28), (59, 41, 26)), ((98, 62, 40), (95, 67, 38)), ((132, 88, 56), (128, 93, 53)))]
    turning = m.limb("Plate", (0, 2.2, 0), "turn y 11 11")
    lay = at(0, 11.1, 0.9, rx=-11)
    inv = lay.inverted(); flat = inv.to_3x3()
    def carve(p, n):
        k = (flat @ n).normalized(); z = (inv @ p).z
        return BODY[0] if k.z < 0.42 or z < 0.32 else BODY[2] if k.z > 0.8 and k.y > -0.25 else BODY[1]
    add = lambda o, c, mat="Paint", **k: m.add(move(o, lay), c, mat, limb=turning, **k)
    # the stone: three layers, the front one lost a corner
    edge = [(-5.3, -7.7), (-1.5, -8.2), (2.2, -7.9), (3.4, -6.7), (4.9, -6.3), (6.2, -4.6), (6.3, -2.0), (7.0, 0.6), (6.6, 3.6), (5.4, 5.6), (4.7, 7.6), (1.4, 8.3), (-1.4, 7.7), (-4.0, 8.2), (-5.8, 6.4), (-6.4, 3.1), (-6.0, 0.2), (-7.0, -2.6), (-6.5, -5.6)]
    mid = [(-5.5, -8.0), (-1.5, -8.4), (2.6, -8.1), (5.6, -8.0), (6.9, -5.4), (6.7, -2.2), (7.3, 0.7), (7.1, 3.4), (5.9, 5.5), (5.3, 7.4), (1.6, 8.1), (-1.6, 7.9), (-4.6, 8.0), (-6.4, 6.0), (-6.8, 3.1), (-6.4, 0.2), (-7.2, -2.9), (-6.9, -5.9)]
    back = [(-4.9, -8.1), (4.8, -8.2), (6.4, -5.2), (6.2, 0.4), (6.7, 3.0), (4.6, 7.0), (0.6, 8.9), (-3.0, 8.6), (-5.6, 5.2), (-6.0, 0.4), (-6.5, -4.0)]
    add(broken(edge, -0.8, 0, 3), STONE, "Stud", crease=25)
    add(broken(mid, -1.75, -0.75, 11), STONED, "Stud", crease=25)
    add(broken(back, -2.7, -1.7, 23, 0.4), STONEDD, "Stud", crease=25)
    # the lighter ground where the stone was scraped off around the animal
    halo = soft(both_sides([(0, 7.35), (2.2, 7.1), (4.3, 5.9), (5.6, 4.0), (5.75, 1.6), (5.45, -0.8), (4.95, -3.2), (3.9, -5.3), (2.0, -7.0), (0, -7.45)]), 3)
    add(relief(halo, 0.12, 0.6, 0.75, low=0.06, deep=0.1, fine=False, jitter=0.6), HALO, "Stud", crease=40)
    # head: cheeks with a rim, the big round forehead with grains, a ring behind it
    head = soft(both_sides([(0, 6.85), (1.9, 6.6), (3.6, 5.6), (4.75, 4.1), (5.2, 2.6), (5.05, 1.45), (4.3, 1.9), (2.6, 2.45), (0, 2.55)]), 3)
    rim = [(4.75, 1.9), (4.72, 2.8), (4.3, 4.0), (3.3, 5.25), (1.8, 6.15), (0, 6.4)]
    add(relief(head, 1.0, 2.6, 0.5, [line([(x, y) for x, y in rim] + [(-x, y) for x, y in rim[-2::-1]], 0.26, -0.42), line([(1.9, 2.9), (3.2, 2.8), (4.3, 2.4)], 0.22, -0.4), line([(-1.9, 2.9), (-3.2, 2.8), (-4.3, 2.4)], 0.22, -0.4)], low=0.3, deep=0.3), None, crease=45, paint=carve)
    brow = soft(both_sides([(0, 6.7), (1.5, 6.4), (2.35, 5.5), (2.3, 4.5), (1.75, 3.6), (1.5, 3.05), (1.55, 2.5), (0, 2.42)]), 3)
    add(relief(brow, 1.55, 1.7, 0.42, [line([(-1.8, 3.15), (0, 3.02), (1.8, 3.15)], 0.3, -0.75), line([(1.1, 3.75), (1.9, 4.05)], 0.2, -0.3), line([(-1.1, 3.75), (-1.9, 4.05)], 0.2, -0.3)], low=0.75, deep=0.8), None, crease=50, paint=carve)
    random.seed(5); grains = []
    while len(grains) < 46:
        x, y = random.uniform(-1.9, 1.9), random.uniform(3.75, 6.2)
        if (x / 1.95) ** 2 + ((y - 5.0) / 1.35) ** 2 < 1 and all(hypot(x - q[0], y - q[1]) > 0.36 for q in grains): grains.append((x, y))
    def top(x, y): d = min(1.7, 1.7 * (1 - math.sqrt((x / 2.35) ** 2 + ((y - 5.0) / 1.75) ** 2)) * 1.05); return 0.75 + 1.55 * math.sqrt(max(0, 1 - (1 - d / 1.7) ** 2))
    add(join([ball(x, y, top(x, y) + 0.0, 0.3, n=7) for x, y in grains]), BODY[2], "Smooth", small=True)
    # eyes: a round hill with a band of lenses that looks to the side
    def eye(s, y0, when=None):
        E = at(s * 3.3, y0, 0.6) @ Matrix.Diagonal((0.82, 1.12, 1, 1)) @ rot(x=90)
        hill = lathe([(0, 0), (1.36, 0), (1.36, 0.3), (1.24, 0.42), (0.84, 1.25), (0.9, 1.36), (0.76, 1.58), (0.4, 1.7), (0, 1.73)], 20)
        add(move(hill, E), None, when=when, crease=50, paint=carve)
        a0 = 90 if s > 0 else 270
        band = move(lathe([(0.6, 0.42), (1.28, 0.42), (1.12, 0.85), (0.9, 1.3), (0.6, 1.3)], 14, arc=230, close=True), rot(y=a0 - 115 - 90))
        add(move(band, E), (40, 28, 24), "Glossy", when=when, crease=40)
        dots = [move(ball(0, 0, 0, 0.27, n=6), E @ rot(y=a0 - 98 + 28 * i + 14 * (j % 2)) @ at(0, 0.6 + 0.26 * j, 1.18 - 0.115 * j)) for j in range(3) for i in range(8 - j % 2)]
        add(join(dots), (222, 150, 62), "Glossy", when=when, small=True)
    eye(1, 4.15)
    eye(-1, 4.15, m.real("seams")); eye(-1, 3.45, m.fake("seams"))
    # the body: eight rings (the fake has seven wider ones)
    def rings(k):
        p = 5.75 / k
        for i in range(k):
            y = 2.35 - p * (i + 0.5); t = (i + 0.5) / k
            yield bodyring(y, 4.95 - 0.1 * t - 0.95 * t ** 2.2, 1.62 - 0.35 * t, p, 0.7 + 0.35 * t)
    add(join(list(rings(8))), None, when=m.real("count"), crease=40, paint=carve)
    add(join(list(rings(7))), None, when=m.fake("count"), crease=40, paint=carve)
    add(box(0, -4.0, 0.15, 7.0, 7.2, 0.6), BODY[0], "Smooth")
    # the tail shield with fan ribs
    tail = soft(both_sides([(0, -3.1), (2.2, -3.1), (3.95, -3.55), (3.9, -4.4), (3.1, -5.7), (1.7, -6.65), (0, -7.0)]), 3)
    fan = []
    for i in range(5):
        a = radians(-14 - 14.5 * i); b = a - 0.13
        x0, y0 = 1.25 - 0.17 * i, -3.45 - 0.5 * i
        l = (2.5, 2.55, 2.35, 1.95, 1.4)[i]
        way = [(x0, y0), (x0 + l * 0.5 * cos(a), y0 + l * 0.5 * sin(a)), (x0 + l * 0.5 * cos(a) + l * 0.45 * cos(b), y0 + l * 0.5 * sin(a) + l * 0.45 * sin(b))]
        fan += [line([(s * x, y) for x, y in way], 0.2, -0.42) for s in (-1, 1)]
    add(relief(tail, 0.95, 2.2, 0.36, fan, low=0.35, deep=0.35), None, crease=45, paint=carve)
    axis = soft(both_sides([(0, -2.95), (1.15, -3.0), (1.05, -3.9), (0.75, -5.0), (0.4, -5.9), (0, -6.15)]), 3)
    add(relief(axis, 0.75, 0.9, 0.3, [line([(-1.2, -3.55 - 0.48 * i), (0, -3.65 - 0.48 * i), (1.2, -3.55 - 0.48 * i)], 0.16, -0.32) for i in range(5)], low=0.8, deep=0.6), None, crease=45, paint=carve)
    # a small shell in the corner and a crack in the stone
    shell = soft([(-1.0, 0.1), (-0.75, 0.7), (0, 0.95), (0.75, 0.7), (1.0, 0.1), (0.6, -0.6), (0, -0.95), (-0.6, -0.6)], 3)
    sh = at(-4.75, -5.9, -0.02, rz=24)
    add(move(relief(shell, 0.42, 0.9, 0.24, [line([(0, -0.8), (0.95 * sin(radians(a)), 0.95 * cos(radians(a)))], 0.12, -0.2) for a in (-66, -40, -14, 14, 40, 66)], low=0.12, deep=0.15), sh), (222, 206, 172), "Paint", crease=40)
    add(move(plate([(4.55, 7.05), (4.62, 6.25), (5.3, 5.4), (5.1, 4.3), (5.85, 3.0), (5.32, 4.3), (5.58, 5.45), (4.86, 6.3), (4.75, 7.0)], 0.12), (0, 0, 0)), STONEDD, "Flat")
    # the stand: a flat wooden box with paper cards in brass frames, on it a brass disc that turns with two claws
    WOOD, WOODD, BRASS, BRASSD, PAPER = (112, 68, 40), (80, 46, 28), (206, 154, 62), (150, 104, 36), (232, 222, 196)
    m.add(box(0, 0, 0, 14.2, 0.55, 9.6, r=0.18), WOODD, "Paint")
    m.add(box(0, 0.5, 0, 13.4, 1.4, 8.8, r=0.3), WOOD, "Paint")
    for s in (-1, 1):
        m.add(cut(box(0, 0.62, s * 4.42, 7.4, 1.16, 0.3, r=0.08), box(0, 0.8, s * 4.62, 6.7, 0.8, 0.36)), BRASS, "Chrome")
        m.add(box(0, 0.75, s * 4.38, 6.8, 0.9, 0.22), PAPER, "Flat")
    m.text(0, 1.2, 4.53, 6.2, 0.72, "TRILOBYTE", "TRILOBTYE", color=(44, 32, 26))
    m.text(0, 1.2, -4.53, 6.2, 0.68, "8 BITS IN A BYTE", color=(44, 32, 26), turn=rot(y=180))
    m.add(lathe([(0, 1.8), (3.95, 1.8), (3.95, 2.1), (3.8, 2.25), (0, 2.25)], 40), BRASSD, "Chrome", limb=turning)
    side = lambda pts, x, d: move(plate(pts, d, r=0.08), at(x, 0, 0) @ rot(y=-90))
    for s in (-1, 1):
        x = s * 2.35
        m.add(join(box(x, 2.2, 0.15, 1.0, 0.6, 5.2, r=0.12), side([(1.95, 2.3), (2.75, 2.3), (2.6, 4.0), (2.3, 4.25), (1.98, 4.0)], x, 0.9), side([(-2.45, 2.3), (-1.75, 2.3), (-3.0, 7.4), (-3.3, 7.7), (-3.62, 7.4)], x, 0.9)), BRASS, "Chrome", limb=turning)
