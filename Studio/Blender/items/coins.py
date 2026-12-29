"""Coins. Photos: References/Item Photos/<Name>. The pictures on the coins are real relief: outlines with a dome, ridges and dents (relief)"""
from rof import *
import numpy as np
from mathutils.geometry import delaunay_2d_cdt
import random
from math import hypot

# ------------------------------------------------------------------ tools for reliefs. A relief is drawn flat around 0, 0, its ground is z = 0, it stands out towards +z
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
def arcword(words, height, depth, radius, mid=90, inward=False, space=0.12, r=0, font="C:/Windows/Fonts/arialbd.ttf", gap=0.45, keep=1):
    """raised letters on a circle around 0, 0. mid = the angle of the middle. inward = True: at the bottom of the coin, readable from below"""
    parts, a = [], []
    for ch in words:
        if ch == " ": parts.append((None, height * gap)); continue
        o = letters(ch, height, depth, r, font)
        if keep < 1: o = fewer(o, keep); o["letters"] = 1
        lo, hi = size(o)
        parts.append((o, hi.x - lo.x))
    whole = sum(w for _, w in parts) + space * (len(parts) - 1)
    s, out = -whole / 2, []
    for o, w in parts:
        if o:
            t = (s + w / 2) / radius
            ang = mid - degrees(t) if not inward else mid + degrees(t)
            out.append(move(o, at(cos(radians(ang)) * radius, sin(radians(ang)) * radius, 0, rz=ang - 90 if not inward else ang + 90)))
        s += w + space
    return join(out)
def tint(lay, dark, mid, light, top=0.5, steep=0.7):
    """paint for a relief: steep walls dark, high places light. lay = where it was put"""
    inv = lay.inverted(); turn = inv.to_3x3()
    def fn(p, n):
        z, k = (inv @ p).z, (turn @ n).normalized().z
        return dark if k < steep else light if z > top else mid
    return fn

# ------------------------------------------------------------------ WHEAT PENNY 1909: a copper cent with a bearded man and two wheat ears, on a small wooden easel
COPPER, COPPERD, COPPERL, COPPERXL, COPPERXD = (168, 92, 56), (122, 60, 38), (200, 124, 82), (222, 156, 112), (84, 38, 26)
WOOD, WOODD = (150, 92, 50), (110, 64, 34)
def waves(ways, w, h, swing=0.1, turns=4, taper=0.5):
    """long wavy strands of hair: grooves along these lines"""
    out = []
    for k, q in enumerate(ways):
        c = curve(q, 8); p = []
        for i, a in enumerate(c):
            t = (c[min(i + 1, len(c) - 1)] - c[max(i - 1, 0)]).normalized()
            o = swing * sin(2 * pi * turns * i / len(c) + k * 1.9)
            p.append((a.x - t.y * o, a.y + t.x * o))
        out.append(line(p[::3] + [p[-1]], w, h, 2, taper))
    return out

@item("wheatpenny", "Wheat Penny 1909", "Coins", "Common", yaw=14)
def wheatpenny(m):
    cy, tilt = 9.0, 9
    lay = at(0, cy, 0, rx=-tilt)
    back = lay @ rot(y=180)
    coin = m.limb("Coin", (0, cy, 0), "turn z 5 8", turn=rot(x=-tilt))
    T = 0.62
    F, B = lay @ at(z=T), back @ at(z=T)
    # the coin: the field, and a rim that stands out
    m.add(move(cylZ(0, 0, 0, 13.7, T * 2, 64), lay), COPPER, "Chrome", limb=coin)
    ring = lathe([(6.55, -T - 0.02), (6.75, -0.98), (7.2, -1.02), (7.5, -0.75), (7.5, 0.75), (7.2, 1.02), (6.75, 0.98), (6.55, T + 0.02)], 72, close=True)
    m.add(move(ring, lay @ rot(x=90)), m.tone(COPPERD, (140, 84, 36)), "Chrome", limb=coin)
    # front: coat, neck and face, beard, hair, ear, bow tie
    def on(o, where, dark, mid, light, top, z=0.0, **k):
        where = where @ at(z=z)
        m.add(move(o, where), None, "Chrome", limb=coin, crease=70, paint=tint(where, dark, mid, light, top), **k)
    P = F @ at(-0.25, -0.62, 0) @ Matrix.Diagonal((0.9, 0.9, 1, 1)) # the portrait
    low = [((cos(radians(a)) * 6.7 + 0.25) / 0.9, (sin(radians(a)) * 6.7 + 0.62) / 0.9) for a in range(-126, -46, 6)]
    coat = [tuple(p[:2]) for p in curve([(1.9, -1.9), (0.4, -1.3), (-1.2, -0.75), (-1.8, -1.9), (-2.5, -3.1), (-3.3, -4.3)], 4)] + low + [tuple(p[:2]) for p in curve([(4.2, -4.0), (3.3, -3.4), (2.6, -2.9)], 3)]
    on(relief(coat, 0.32, 0.7, 0.42, [line([(-0.9, -1.0), (0.2, -2.0), (0.9, -3.4), (1.5, -6.2)], 0.3, 0.2), line([(-1.2, -1.6), (-0.4, -2.7), (0.1, -4.0), (0.3, -6.3)], 0.22, -0.2),
        line([(2.4, -3.1), (2.8, -4.4), (3.2, -5.5)], 0.26, 0.16), line([(-2.2, -3.4), (-1.5, -4.4), (-1.2, -5.9)], 0.26, -0.18), line([(1.6, -2.2), (2.0, -3.6), (2.4, -6.0)], 0.22, -0.18)]), P, COPPERXD, COPPERD, COPPER, 0.42)
    face = [tuple(p[:2]) for p in curve([(2.2, 4.4), (2.75, 3.75), (3.1, 3.0), (3.28, 2.5), (3.05, 2.06), (3.36, 1.6), (3.86, 1.06), (3.72, 0.82), (3.3, 0.74), (3.26, 0.42), (3.42, 0.16), (3.2, -0.04), (3.4, -0.3), (3.2, -0.6)], 4)] + [(2.4, -1.4), (2.1, -2.3), (0.6, -2.3), (-0.9, -1.2), (-1.0, 0.6), (-0.7, 3.0), (0.6, 4.7)]
    on(relief(face, 0.42, 0.55, 0.24, [oval_(2.5, 2.05, 0.62, 0.36, -0.26), oval_(2.52, 1.98, 0.3, 0.2, 0.3), line([(1.8, 2.3), (2.5, 2.62), (3.2, 2.46)], 0.24, 0.24), oval_(1.75, 1.2, 0.7, 0.55, 0.2, 20),
        line([(3.14, 0.98), (2.8, 0.55), (2.62, 0.02)], 0.16, -0.16), line([(3.36, 0.0), (2.95, -0.04), (2.65, -0.12)], 0.12, -0.24, 4, 0.6), oval_(3.36, 0.98, 0.16, 0.12, -0.2), oval_(1.4, 0.25, 0.7, 0.5, -0.12, 30),
        line([(1.2, 3.3), (2.0, 3.45), (2.75, 3.3)], 0.14, -0.08)]), P, COPPERD, COPPERL, COPPERXL, 0.72, z=0.05)
    eye = [tuple(p[:2]) for p in curve([(2.05, 2.0), (2.45, 2.24), (2.92, 2.12), (3.0, 1.95), (2.7, 1.78), (2.35, 1.8)], 3, True)]
    on(relief(eye, 0.16, 0.16, 0.16, [oval_(2.72, 2.0, 0.17, 0.17, -0.2)], soft=0.05), P, COPPERXD, COPPERXL, COPPERXL, 0.2, z=0.42)
    beard = [tuple(p[:2]) for p in curve([(0.1, 2.0), (0.42, 1.4), (0.75, 0.5), (1.4, -0.2), (2.3, -0.42), (3.0, -0.5), (3.4, -0.62), (3.72, -1.05), (3.62, -1.6), (3.1, -1.98), (2.4, -2.05), (1.5, -1.8), (0.6, -1.3), (-0.2, -0.55), (-0.62, 0.3), (-0.6, 1.2)], 3, True)]
    on(relief(beard, 0.42, 0.45, 0.26, waves([[(0.05, 1.6), (0.15, 0.7), (0.6, -0.2), (1.3, -0.85), (2.1, -1.2)], [(-0.3, 0.9), (-0.1, 0.1), (0.5, -0.75), (1.4, -1.4), (2.3, -1.75)], [(0.45, 1.0), (0.75, 0.1), (1.5, -0.6), (2.3, -0.85)], [(2.75, -0.6), (2.6, -1.2), (2.75, -1.85)], [(3.2, -0.7), (3.1, -1.2), (3.2, -1.75)]], 0.17, -0.3, 0.07, 3)), P, COPPERXD, COPPERD, COPPER, 0.62, z=0.45)
    hair = [tuple(p[:2]) for p in curve([(2.35, 4.0), (2.85, 4.1), (3.05, 4.65), (2.65, 5.15), (2.0, 5.5), (1.2, 5.75), (0.3, 5.92), (-0.6, 5.85), (-1.35, 5.5), (-2.0, 4.95), (-2.6, 4.15), (-2.92, 3.2), (-2.9, 2.2), (-2.6, 1.2), (-2.25, 0.3), (-1.85, -0.35), (-1.3, -0.72), (-0.95, -0.2), (-0.85, 0.7),
        (-0.95, 1.8), (-0.55, 2.5), (0.05, 2.35), (0.28, 2.9), (0.35, 3.55), (0.9, 4.1), (1.7, 4.3)], 3, True)]
    on(relief(hair, 0.5, 0.6, 0.27, waves([[(2.75, 4.75), (1.7, 5.1), (0.5, 5.35), (-0.7, 5.15), (-1.7, 4.45), (-2.3, 3.45), (-2.4, 2.3), (-2.15, 1.1), (-1.7, 0.0)], [(2.5, 4.3), (1.4, 4.62), (0.3, 4.8), (-0.7, 4.5), (-1.45, 3.75), (-1.85, 2.75), (-1.85, 1.7), (-1.6, 0.6), (-1.3, -0.4)],
        [(0.9, 4.25), (0.1, 4.25), (-0.6, 3.9), (-1.1, 3.2), (-1.35, 2.3), (-1.25, 1.2)], [(0.25, 3.55), (-0.3, 3.25), (-0.65, 2.75)], [(2.2, 5.3), (1.0, 5.68), (-0.3, 5.72)], [(-2.1, 4.65), (-2.65, 3.6), (-2.72, 2.5)]], 0.2, -0.42, 0.1, 4.5)), P, COPPERXD, COPPERD, COPPER, 0.72, z=0.12)
    ear = oval(0.86, 1.36, 20, -0.42, 1.62)
    on(relief(ear, 0.3, 0.25, 0.17, [oval_(-0.36, 1.62, 0.22, 0.42, -0.34)]), P, COPPERD, COPPERL, COPPERXL, 0.4, z=0.5)
    tie = [tuple(p[:2]) for p in curve([(2.2, -2.42), (2.75, -2.0), (3.05, -2.45), (2.75, -2.95), (2.35, -2.78), (1.7, -3.35), (1.2, -3.0), (1.35, -2.35), (1.9, -2.32)], 3, True)]
    on(relief(tie, 0.3, 0.3, 0.24, [oval_(2.22, -2.6, 0.24, 0.3, 0.16)]), P, COPPERXD, COPPERL, COPPERXL, 0.55, z=0.3)
    word = {"limb": coin}
    ink = COPPERXD
    m.add(move(arcword("IN LUCK WE TRUST", 1.0, 0.34, 5.88, 90), F @ at(z=-0.05)), ink, "Chrome", **word)
    for when, w in ((m.real("label"), "LIBERTY"), (m.fake("label"), "LIBRETY")): m.add(move(letters(w, 0.98, 0.34, space=1.12), F @ at(-4.05, -1.35, -0.05)), ink, "Chrome", when=when, **word)
    for when, dy, dz in ((m.real("seams"), 0, 0), (m.fake("seams"), -0.3, -9)):
        m.add([move(letters(c, 1.15, 0.34), F @ at(3.42 + 0.79 * i + (0.1 if i == 0 else 0), -2.1 + (dy if i == 3 else 0), -0.05, rz=dz if i == 3 else 0)) for i, c in enumerate("1909")], ink, "Chrome", when=when, **word)
    # back: ONE CENT between two wheat ears
    m.add(move(join(letters("ONE", 2.3, 0.4, 0.05), move(letters("CENT", 2.1, 0.4, 0.05), (0, -2.75, 0))), B @ at(0, 1.9, -0.05)), COPPERXD, "Chrome", limb=coin)
    m.add(move(arcword("FIND A PENNY", 1.0, 0.34, 5.85, 90), B @ at(z=-0.05)), COPPERXD, "Chrome", limb=coin)
    m.add(move(arcword("PICK IT UP", 0.95, 0.34, 5.8, 270, True), B @ at(z=-0.05)), COPPERXD, "Chrome", limb=coin)
    for s in (-1, 1):
        way = curve([(s * 1.6, -4.55), (s * 3.2, -4.3), (s * 4.5, -3.0), (s * 5.15, -1.1), (s * 5.1, 1.0), (s * 4.7, 2.6), (s * 4.3, 3.7)], 20)
        def spot(t):
            i = min(int(t * (len(way) - 1)), len(way) - 2); return way[i], (way[i + 1] - way[i]).normalized()
        m.add(move(tube([(p.x, p.y, 0.02) for p in way[:90:4]], [0.2] * 23, 7), B), COPPERXD, "Chrome", limb=coin)
        awn = []
        for k in range(5): # the bristles
            p, d = spot(0.72); a = atan2(d.y, d.x) + (k - 2) * 0.11
            awn.append(tube([(p.x, p.y, 0.1), (p.x + cos(a) * 1.5, p.y + sin(a) * 1.5, 0.3), (p.x + cos(a) * 2.7, p.y + sin(a) * 2.7, 0.14)], [0.16, 0.13, 0.07], 6))
        m.add(move(join(awn), B), COPPERD, "Chrome", limb=coin)
        def grains(n):
            out = []
            for i in range(n):
                p, d = spot(lerp(0.33, 0.8, i / (n - 1))); side = 0 if i == n - 1 else 1 if i % 2 else -1
                a = degrees(atan2(d.y, d.x)) - 90 + side * -22
                q = [(x * 1.15, y * 1.15) for x, y in ((0, -0.5), (0.3, -0.25), (0.36, 0.1), (0.2, 0.5), (0, 0.78), (-0.2, 0.5), (-0.36, 0.1), (-0.3, -0.25))]
                q = [tuple(v[:2]) for v in curve(q, 3, True)]
                out.append(move(relief(q, 0.42, 0.42, 0.3, low=0.1), at(p.x - d.y * -side * 0.4, p.y + d.x * -side * 0.4, 0.06, rz=a)))
            return join(out)
        def paintg(p, n): return COPPERL
        if s == 1: # seen from behind this ear is on the right
            m.add(move(grains(9), B), COPPERL, "Chrome", limb=coin)
        else:
            m.add(move(grains(9), B), COPPERL, "Chrome", limb=coin, when=m.real("count"))
            m.add(move(grains(8), B), COPPERL, "Chrome", limb=coin, when=m.fake("count"))
    # the easel: a board, two wooden sides with a groove, a round bar
    side = [(3.4, 0.2), (3.4, 0.95), (2.75, 1.4), (2.72, 2.5), (2.35, 2.85), (1.95, 2.6), (1.85, 1.75), (1.2, 1.3), (0.35, 1.25), (0.1, 1.6), (-0.15, 2.6), (-0.68, 5.4), (-1.05, 5.75), (-1.6, 5.6), (-1.8, 5.2), (-1.9, 3.0), (-2.6, 1.3), (-3.3, 0.95), (-3.3, 0.2)]
    for s in (-1, 1): m.add(move(plate([(-z, y) for z, y in side], 1.0, r=0.14), at(s * 3.3, 0, 0, ry=90)), WOOD, "Paint")
    m.add(cylX(0, 1.6, -1.6, 0.65, 8.2, r=0.15), WOODD, "Paint")
    m.add(box(0, 0, 0.05, 9.4, 0.6, 7.6, r=0.18), WOODD, "Paint")

# ------------------------------------------------------------------ OWL OF ATHENA: silver four drachmas of Athens, on a velvet cushion with a brass swivel
SILVER, SILVERD, SILVERL, SILVERXL, SILVERXD = (146, 151, 160), (88, 92, 101), (186, 190, 198), (216, 219, 225), (52, 55, 64)
BRASS, BRASSD = (206, 154, 62), (150, 104, 36)
def soft(pts, n=3, closed=True): return [tuple(p[:2]) for p in curve(pts, n, closed)]
def put(m, limb, o, where, dark, mid, light, top, z=0.0, mat="Chrome", crease=70, steep=0.7, **k):
    """lays a relief on the coin and gives it its three tones"""
    where = where @ at(z=z)
    m.add(move(o, where), None, mat, limb=limb, crease=crease, paint=tint(where, dark, mid, light, top, steep), **k)
def saddle(R, w, over, depth, base, lip=0.4):
    """a holder for a round thing with the radius R around 0, 0: a groove with a lip in front and one behind. base = distance from the middle down to its flat ground"""
    a = degrees(math.asin(w / 2 / R))
    def shape(r): return [(x, y) for x, y in circle(r * 2, 0 or 48, 0, 0, 270 - degrees(math.asin(w / 2 / r)), 270 + degrees(math.asin(w / 2 / r)))] + [(w / 2 - 0.3, -base), (-w / 2 + 0.3, -base)]
    return [plate(shape(R + 0.06), depth, r=0.05)] + [move(plate(shape(R - over), lip, r=0.12), (0, 0, s * (depth / 2 + lip / 2 - 0.02))) for s in (-1, 1)]

@item("owlcoin", "Owl of Athena", "Coins", "Rare", yaw=12)
def owlcoin(m):
    cy = 10.35
    lay = at(0, cy, 0)
    coin = m.limb("Coin", (0, cy, 0), "turn y 11 9")
    wob = [0.1, -0.12, 0.16, 0.05, -0.2, 0.12, 0.02, -0.16, 0.18, -0.06, 0.1, -0.14, 0.06, 0.16]
    def edge(a): # struck by hand: not quite round
        t = a / 360 * len(wob); i = int(t) % len(wob); f = (1 - cos((t % 1) * pi)) / 2
        return 7.42 + lerp(wob[i], wob[(i + 1) % len(wob)], f)
    out = [(cos(radians(a)) * edge(a), sin(radians(a)) * edge(a)) for a in range(0, 360, 5)]
    body = plate(out, 2.3, r=0.62, seg=4)
    pit = move(plate([(x * cos(0.1) - y * sin(0.1), x * sin(0.1) + y * cos(0.1)) for x, y in oval(12.7, 12.5, 48, e=3)], 2), (0, 0, 1.72))
    pit2 = move(plate(oval(13.1, 13.1, 56), 2), (0.1, 0, -1.76))
    body = cut(cut(body, pit), pit2)
    m.add(move(body, lay), None, "Chrome", limb=coin, paint=lambda p, n: SILVERD if abs(p.z) < 0.8 and abs(n.z) > 0.9 else SILVERXD if abs(p.z) < 1.1 and hypot(p.x, p.y - cy) < 6.7 else SILVER)
    F, B = lay @ at(z=0.72), lay @ rot(y=180) @ at(z=0.76)
    S3 = (SILVERXD, SILVER, SILVERL)
    # the owl: tail, body with small feathers, wing, legs, head, eyes, beak
    put(m, coin, relief(soft([(-2.6, -1.6), (-4.0, -2.3), (-5.4, -3.15), (-5.2, -3.6), (-3.6, -3.35), (-2.0, -2.8)]), 0.3, 0.4, 0.3, [line([(-2.6, -2.2), (-5.2, -3.3)], 0.14, -0.24)]), F, *S3, 0.35, z=0.05)
    body = soft([(0.4, 2.0), (2.3, 1.7), (2.7, 0.7), (2.3, -0.5), (1.5, -1.6), (0.4, -2.45), (-1.0, -2.85), (-2.6, -2.7), (-3.6, -2.1), (-3.2, -0.9), (-2.0, 0.6), (-0.8, 1.7)])
    dots = [oval_(x, y, 0.34, 0.34, 0.26) for x, y in ((1.55, 1.05), (2.15, 0.55), (1.3, 0.3), (1.95, -0.2), (1.05, -0.45), (1.6, -0.85), (0.7, -1.2), (1.15, -1.6), (0.0, -1.35), (0.35, -2.0), (-0.75, -1.5), (-0.45, -2.2), (-1.5, -1.65), (-1.3, -2.35), (-2.25, -1.8), (-2.2, -2.45))]
    put(m, coin, relief(body, 0.5, 0.9, 0.3, dots), F, *S3, 0.66)
    wing = soft([(0.55, 1.35), (0.75, 0.4), (0.0, -0.5), (-1.7, -0.95), (-3.7, -1.6), (-5.9, -2.45), (-6.1, -2.0), (-4.6, -0.5), (-2.5, 0.9), (-0.7, 1.75)])
    put(m, coin, relief(wing, 0.42, 0.4, 0.28, [line([(0.0, 0.95), (-1.6, 0.5), (-3.6, -0.6), (-5.9, -1.95)], 0.17, -0.36), line([(0.05, 0.25), (-1.7, -0.2), (-3.5, -1.0), (-5.6, -2.05)], 0.17, -0.36), line([(-0.6, 1.7), (-0.95, 0.7), (-0.75, -0.6)], 0.16, -0.3)]), F, SILVERXD, SILVER, SILVERXL, 0.5, z=0.36)
    for x in (-2.2, -0.6):
        put(m, coin, relief(soft([(x - 0.42, -2.3), (x + 0.42, -2.3), (x + 0.3, -3.6), (x + 0.42, -4.35), (x + 1.15, -4.55), (x + 1.1, -4.95), (x - 0.5, -4.95), (x - 0.3, -3.8)]), 0.3, 0.3, 0.26, []), F, SILVERXD, SILVER, SILVERL, 0.3, z=0.02, steep=0.35)
    head = [(1.45 + math.copysign(abs(cos(a)) ** 0.8, cos(a)) * 3.35, 3.35 + math.copysign(abs(sin(a)) ** 0.8, sin(a)) * 2.05) for a in [2 * pi * i / 44 for i in range(44)]]
    frill = [line([(1.45 + cos(a) * 2.75, 3.35 + sin(a) * 1.55), (1.45 + cos(a) * 3.4, 3.35 + sin(a) * 2.15)], 0.13, -0.3, taper=0) for a in [2 * pi * (i + 0.5) / 26 for i in range(26)]]
    put(m, coin, relief(head, 0.45, 0.6, 0.27, frill), F, SILVERXD, SILVER, SILVERL, 0.56, z=0.3)
    def eye(x, y, k): # a ring, the dark gap, the ball with a pupil
        o = F @ at(x, y, 0.62)
        m_ = (move(join(move(lathe([(1.02 * k, 0), (1.24 * k, 0.02), (1.28 * k, 0.24), (1.14 * k, 0.38), (0.98 * k, 0.3), (0.95 * k, 0)], 32, close=True), rot(x=90))), o),
            move(cylZ(0, 0, 0.09, 2.1 * k, 0.2, 28), o), move(move(lathe([(0, 0), (0.78 * k, 0), (0.72 * k, 0.24), (0.5 * k, 0.4), (0, 0.46)], 28), rot(x=90)), o), move(cylZ(0, 0, 0.42, 0.62 * k, 0.16, 18, r=0.05), o))
        return m_
    def eyes(k2, dy, when):
        a, b = eye(0.15, 3.45, 1), eye(2.8, 3.45 + dy, k2)
        for i, (c, mat) in enumerate(((SILVERXL, "Chrome"), (SILVERXD, "Flat"), (SILVERXL, "Chrome"), (SILVERXD, "Glossy"))): m.add(join(a[i], b[i]), c, mat, limb=coin, when=when)
    eyes(1, 0, m.real("seams")); eyes(0.8, -0.1, m.fake("seams"))
    put(m, coin, relief(soft([(1.47, 3.0), (1.95, 2.45), (1.72, 1.75), (1.45, 1.2), (1.2, 1.75), (0.98, 2.45)]), 0.5, 0.45, 0.22), F, SILVERXD, SILVERL, SILVERXL, 0.35, z=0.55)
    # olive twig with a berry, the moon, the letters of Athens
    def leaf(x, y, l, w, deg): return move(relief(soft([(0, -l / 2), (w * 0.42, -l * 0.18), (w / 2, l * 0.08), (w * 0.3, l * 0.34), (0, l / 2), (-w * 0.3, l * 0.34), (-w / 2, l * 0.08), (-w * 0.42, -l * 0.18)]), 0.3, 0.3, 0.15, [line([(0, -l * 0.4), (0, l * 0.05), (0, l * 0.36)], 0.11, -0.22, 4, 0.3)], soft=0.05), at(x, y, 0, rz=deg))
    twig = tube([(-4.75, 4.85, 0.1), (-4.35, 4.4, 0.16), (-3.9, 4.1, 0.1)], 0.16, 8)
    for when, list_ in ((m.real("count"), ((-2.75, 5.05, -72), (-4.95, 3.2, -168), (-3.7, 3.3, -146))), (m.fake("count"), ((-2.75, 5.05, -72), (-4.95, 3.2, -168)))):
        put(m, coin, join([leaf(x, y, 2.6 if i < 2 else 1.9, 1.05 if i < 2 else 0.9, d) for i, (x, y, d) in enumerate(list_)]), F, SILVERXD, SILVERL, SILVERXL, 0.38, when=when)
    m.add(move(twig, F), SILVER, "Chrome", limb=coin)
    moon = [(cos(radians(a)) * 0.95, sin(radians(a)) * 0.95) for a in range(100, 331, 15)] + [(0.28 + cos(radians(a)) * 0.78, 0.2 + sin(radians(a)) * 0.78) for a in range(325, 115, -15)]
    put(m, coin, relief(moon, 0.25, 0.25, 0.2), F @ at(-2.75, 1.72, 0, rz=8), SILVERXD, SILVERL, SILVERXL, 9, steep=0.4)
    sig = [move(letters("A", 1.75, 0.45, 0.05), at(5.1, 0.75, 0, rz=-8)), move(plate(circle(1.9, 28), 0.5, r=0.08, holes=[circle(1.15, 20)]), at(4.65, -1.45, 0.2)), move(cylZ(0, 0, 0.2, 0.48, 0.5, 14, r=0.08), at(4.65, -1.45, 0)), move(letters("E", 1.7, 0.45, 0.05), at(3.9, -3.75, 0, rz=-4))]
    m.add(move(join(sig), F @ at(z=-0.05)), SILVERL, "Chrome", limb=coin)
    # the back: Athena with her helmet, earring, three leaves
    N = B @ at(0.1, 0.2, 0) @ Matrix.Diagonal((0.93, 0.93, 1, 1))
    crest = soft([(4.9, 4.1), (3.7, 5.5), (1.8, 6.25), (-0.6, 6.3), (-3.0, 5.5), (-5.0, 3.9), (-6.1, 1.6), (-6.2, -1.0), (-5.3, -3.6), (-4.6, -3.9), (-4.5, -2.0), (-4.7, 0.4), (-4.0, 2.7), (-2.4, 4.3), (-0.2, 5.0), (2.0, 4.9), (3.8, 4.1)])
    ribs = []
    for i in range(17):
        a = radians(40 + 172 * i / 16); q = (cos(a) * 4.0 - 0.1, sin(a) * 4.5 + 0.4); r = (cos(a) * 6.6 - 0.1, sin(a) * 6.6 + 0.2)
        ribs.append(line([q, r], 0.19, -0.3, taper=0))
    put(m, coin, relief(crest, 0.34, 0.4, 0.3, ribs), N, SILVERXD, SILVER, SILVERL, 0.6)
    neck = [(-3.4, -1.0), (0.6, 0.6), (3.0, -3.0), (2.6, -4.6), (2.35, -5.4), (2.6, -6.3), (0.6, -6.62), (-1.6, -6.4), (-3.2, -5.8), (-3.4, -3.4)]
    put(m, coin, relief(neck, 0.22, 0.5, 0.36, waves([[(-0.2, -0.8), (-0.5, -2.6), (-0.3, -4.6), (-0.5, -6.3)], [(-1.2, -1.0), (-1.45, -2.8), (-1.3, -4.6), (-1.5, -6.2)], [(-2.2, -1.2), (-2.45, -3.0), (-2.3, -4.6), (-2.4, -5.9)]], 0.2, -0.24, 0.14, 3)), N, SILVERXD, (118, 122, 131), SILVER, 9, steep=0.6)
    face = soft([(4.35, 2.2), (4.6, 1.3), (4.75, 0.6), (5.2, -0.6), (5.75, -1.55), (5.5, -1.95), (5.05, -2.05), (4.98, -2.35), (5.28, -2.7), (5.0, -2.98), (5.2, -3.3), (4.85, -3.65), (5.05, -4.3), (4.7, -5.05), (3.8, -5.45), (2.6, -5.0), (1.4, -4.0), (0.6, -2.6), (0.3, -0.4), (1.4, 1.6), (3.0, 2.2)])
    put(m, coin, relief(face, 0.5, 0.6, 0.27, [line([(2.6, 0.75), (3.6, 1.05), (4.6, 0.7)], 0.2, 0.22), oval_(3.5, -0.05, 1.3, 0.75, -0.22), line([(5.25, -2.7), (4.75, -2.72), (4.3, -2.55)], 0.13, -0.3, 4, 0.6), oval_(5.2, -1.75, 0.2, 0.16, -0.24), line([(4.95, -1.4), (4.75, -1.85), (4.95, -2.1)], 0.14, -0.2), oval_(3.0, -2.2, 0.9, 0.8, 0.14)]), N, SILVERXD, SILVERL, SILVERXL, 0.75, z=0.05)
    put(m, coin, relief(soft([(2.0, -0.1), (2.95, 0.62), (4.0, 0.68), (4.85, 0.1), (4.05, -0.7), (2.95, -0.74)]), 0.1, 0.2, 0.25), N, SILVERXD, SILVERXD, SILVERXD, 0.2, z=0.36)
    put(m, coin, relief(soft([(2.3, -0.12), (3.0, 0.42), (3.9, 0.48), (4.6, 0.08), (4.0, -0.5), (3.0, -0.55)]), 0.16, 0.2, 0.16, [oval_(3.6, -0.02, 0.36, 0.36, -0.28)], soft=0.05), N, SILVERXD, SILVERXL, SILVERXL, 0.2, z=0.5)
    helmet = soft([(4.75, 2.35), (4.3, 3.3), (3.0, 4.2), (1.0, 4.7), (-1.2, 4.4), (-3.0, 3.3), (-4.1, 1.5), (-4.3, -0.4), (-4.85, -2.0), (-4.2, -2.35), (-3.0, -1.75), (-1.6, -0.9), (0.2, -0.55), (1.1, 0.4), (2.2, 1.35), (3.6, 1.8)])
    swirl = [line([(-3.6, -1.2), (-3.3, 0.6), (-2.2, 1.7), (-1.0, 1.4), (-0.9, 0.5), (-1.7, 0.35)], 0.22, 0.26), line([(4.5, 2.1), (3.0, 2.1), (1.6, 1.5), (0.4, 0.2)], 0.17, -0.3), line([(-3.9, -1.7), (-2.6, -1.0), (-1.2, -0.2), (0.3, 0.1)], 0.16, -0.28)]
    put(m, coin, relief(helmet, 0.6, 0.7, 0.3, swirl), N, SILVERXD, SILVER, SILVERL, 0.8, z=0.12)
    put(m, coin, join([leaf(x, y, 1.75, 0.8, d) for x, y, d in ((3.3, 3.05, 10), (2.15, 3.2, 18), (1.0, 3.15, 26))]), N, SILVERXD, SILVERXL, SILVERXL, 0.3, z=0.72)
    ear = [relief(oval(0.95, 1.5, 20, 1.15, -1.1), 0.3, 0.25, 0.2, [oval_(1.2, -1.05, 0.24, 0.46, -0.32)]), move(cylZ(0, 0, 0.12, 1.15, 0.5, 22, r=0.16), (1.15, -2.45, 0.05)), move(cylZ(0, 0, 0.42, 0.5, 0.2, 14, r=0.08), (1.15, -2.45, 0.05))]
    put(m, coin, join(ear), N, SILVERXD, SILVERXL, SILVERXL, 0.3, z=0.52)
    # the stand: dark wood, a velvet cushion, a brass swivel that turns with the coin
    hold = saddle(7.45, 6.6, 0.62, 2.5, 7.95)
    m.add(move(join(hold), at(0, cy, 0)), BRASS, "Chrome", limb=coin)
    m.add(cyl(0, 2.3, 0, 4.4, 0.32, 40, r=0.1), BRASSD, "Chrome")
    m.add(pillow(0, 1.45, 0, 10.6, 2.1, 7.4, 6, 4, 48), m.tone((24, 44, 120), (50, 40, 122)), "Smooth")
    m.add(box(0, 0, 0, 11.4, 0.85, 8.2, r=0.2), (84, 48, 30), "Paint")
    m.add(box(0, 0.85, 3.72, 6.6, 1.25, 0.3, r=0.1), BRASS, "Chrome")
    m.text(0, 1.48, 3.9, 6.0, 0.95, "ATHENS 440 BC", "ATHNES 440 BC", color=(52, 34, 16))

# ------------------------------------------------------------------ PIECE OF EIGHT: pirate silver with two pillars, stuck in a rock of the reef, partly dark from the sea
SEA, SEAD, SEAL, SEAXL, SEAXD, GREEN = (152, 149, 141), (106, 104, 99), (188, 184, 174), (214, 210, 200), (54, 53, 54), (92, 118, 104)
def rock(sx, sy, sz, seed, n=22, flat=0.75, rough=0.55):
    """a craggy stone, its flat bottom at y = 0"""
    o = pillow(0, 0, 0, 2, 2, 2, 2.6, 2.6, n)
    def f(p):
        q = p + Vector((noise.noise(p * 1.7 + V(seed, 0, 0)), noise.noise(p * 1.7 + V(0, seed, 0)) * 0.5, noise.noise(p * 1.7 + V(0, 0, seed)))) * rough * 0.5
        return V(q.x * sx / 2, max(0, min(q.y, flat)) * sy / flat, q.z * sz / 2)
    return clean(warp(o, f), 0.02)
def drape(o, ground, d=(0, 0, -1)):
    """lays a flat thing (drawn around 0, 0, facing the viewer, already moved to its place in x and y) onto a bumpy ground"""
    bm = bmesh.new(); bm.from_mesh(ground.data); tree = BVHTree.FromBMesh(bm); bm.free()
    def f(p):
        h = tree.ray_cast(V(p.x, p.y, 30), V(0, 0, -1))
        return V(p.x, p.y, (h[0].z if h[0] else 0) + p.z)
    return warp(o, f)
@item("pieceofeight", "Piece of Eight", "Coins", "Epic", yaw=-14)
def pieceofeight(m):
    cy = 10.4
    lay = at(0, cy, 0)
    coin = m.limb("Coin", (0, cy, 0), "turn z 4 9")
    # cut with shears: a circle with a few flat places
    flats = ((28, 7.18), (62, 7.3), (118, 7.12), (171, 7.25), (214, 7.05), (322, 7.2), (352, 7.32))
    def edge(a): return min([7.5] + [d / cos(radians(a - b)) for b, d in flats if cos(radians(a - b)) > 0.5])
    def ringline(r, step=5): return [(cos(radians(a)) * edge(a) * r, sin(radians(a)) * edge(a) * r) for a in range(0, 360, step)]
    def dirt(x, y): return noise.noise(V(x * 0.33 + 3.1, y * 0.33 - 1.7, 0.4)) + 0.35 * noise.noise(V(x * 0.9, y * 0.9, 5)) - 0.028 * (x + y)
    def metal(z0): # the sea has left dark and green places, more of them at the bottom left
        def fn(p, n):
            d = dirt(p.x, p.y - cy) if n.z > -0.5 else dirt(-p.x - 2, p.y - cy + 1)
            if abs(n.z) < 0.6: return SEAD
            k = max(0, min(1, (d + 0.3) / 0.85)); k = round(k * k * (3 - 2 * k) * 6) / 6
            return mix((140, 137, 130), mix((74, 90, 84), SEAXD, k), k)
        return fn
    m.add(move(plate(ringline(0.97), 1.28), lay), SEAD, "Chrome", limb=coin)
    for s in (0, 180): m.add(move(relief(ringline(0.93), 0.0, 1, 0.44, low=0.08, deep=0.3, jitter=0.5), lay @ rot(y=s) @ at(z=0.62)), None, "Chrome", limb=coin, paint=metal(0))
    rim = plate(ringline(1), 1.95, r=0.28, seg=3, holes=[ringline(0.885)])
    def rimpaint(p, n):
        d = dirt(p.x, p.y - cy)
        k = max(0, min(1, (d - 0.05) / 0.5)); k = round(k * 5) / 5
        return mix(SEA, mix(GREEN, SEAXD, k), k)
    m.add(move(rim, lay), None, "Chrome", limb=coin, paint=rimpaint)
    teeth = []
    for i in range(46):
        a = 360 * i / 46; r = edge(a) * 0.925
        teeth += [move(box(0, -0.31, 0, 0.42, 0.62, 0.24), at(cos(radians(a)) * r, sin(radians(a)) * r, s * 0.98, rz=a - 90)) for s in (-1, 1)]
    m.add(move(join(teeth), lay), SEAL, "Chrome", limb=coin)
    F, B = lay @ at(z=0.7), lay @ rot(y=180) @ at(z=0.7)
    T3 = (SEAXD, SEAL, SEAXL)
    # the pillars: base, shaft, head, crown, a band around
    def pillar(x, h):
        y0 = -3.3
        q = [relief(rect(2.0, 0.55, 0.1, 2, x, y0 + 0.2), 0.2, 0.2, 0.3), relief(rect(1.7, 0.5, 0.1, 2, x, y0 + 0.65), 0.26, 0.2, 0.3), relief(rect(1.75, 0.5, 0.12, 2, x, y0 + h + 0.95), 0.26, 0.2, 0.3), relief(rect(2.0, 0.3, 0.05, 2, x, y0 + h + 1.3), 0.2, 0.12, 0.3)]
        shaft = relief(rect(1.24, h, 0, 5, x, y0 + 0.85 + h / 2), 0.5, 0.62, 0.3, soft=0.05)
        c = y0 + h + 1.45
        crown = relief([(x - 0.7, c), (x + 0.7, c), (x + 0.85, c + 0.95), (x + 0.42, c + 0.55), (x, c + 1.15), (x - 0.42, c + 0.55), (x - 0.85, c + 0.95)], 0.26, 0.26, 0.24)
        k = 1 if x < 0 else -1
        band = [relief([(x - 0.95, y + k * -0.42), (x + 0.95, y + k * 0.42), (x + 0.95, y + k * 0.42 + 0.62), (x - 0.95, y + k * -0.42 + 0.62)], 0.16, 0.16, 0.3) for y in (y0 + 1.7, y0 + 3.3)]
        return q + [crown], shaft, band
    def pillars(h2, when):
        a, b = pillar(-3.6, 3.85), pillar(3.6, h2)
        put(m, coin, join(a[0], b[0]), F, *T3, 0.3, when=when)
        put(m, coin, join(a[1], b[1]), F, SEAXD, SEA, SEAL, 0.5, when=when)
        put(m, coin, join(a[2], b[2]), F, SEAXD, SEAXL, SEAXL, 0.9, z=0.42, when=when)
    pillars(3.85, m.real("seams")); pillars(3.15, m.fake("seams"))
    # two worlds and one crown
    put(m, coin, relief(circle(3.7, 40, 1.0, -0.55), 0.4, 1.0, 0.36), F, SEAXD, SEA, SEAL, 9)
    put(m, coin, relief(circle(3.7, 40, -1.0, -0.55), 0.5, 1.0, 0.36), F, SEAXD, SEA, SEAL, 9, z=0.12)
    lands = [soft([(-2.35, 0.4), (-1.5, 0.75), (-0.9, 0.3), (-1.3, -0.2), (-1.2, -0.7), (-1.7, -1.6), (-2.05, -1.0), (-1.9, -0.3)]), soft([(-0.75, -0.6), (-0.1, -0.3), (0.2, -0.9), (-0.3, -1.6), (-0.7, -1.2)])]
    put(m, coin, join([relief(q, 0.16, 0.2, 0.26) for q in lands]), F, SEAXD, SEAXL, SEAXL, 9, z=0.62, steep=0.55)
    put(m, coin, relief(soft([(1.35, 0.35), (2.2, 0.6), (2.45, -0.1), (2.0, -0.5), (2.3, -1.1), (1.7, -1.7), (1.35, -0.9)]), 0.16, 0.2, 0.26), F, SEAXD, SEAXL, SEAXL, 9, z=0.42, steep=0.55)
    put(m, coin, relief(rect(3.0, 0.62, 0.12, 3, 0, 1.55), 0.26, 0.25, 0.28), F, *T3, 0.32, z=0.2)
    arcs = [line([(sx * 1.45, 1.95), (sx * 1.75, 2.75), (sx * 0.9, 3.35), (0, 3.2)], 0.26, 0.4, taper=0) for sx in (-1, 1)] + [line([(0, 1.9), (0, 3.3)], 0.26, 0.4, taper=0)]
    put(m, coin, relief(soft([(-1.5, 1.8), (1.5, 1.8), (2.0, 2.7), (1.3, 3.45), (0, 3.6), (-1.3, 3.45), (-2.0, 2.7)]), 0.12, 0.3, 0.26, arcs), F, SEAXD, SEA, SEAXL, 0.36, z=0.08)
    put(m, coin, join([relief(circle(0.62, 12, x, y), 0.24, 0.3, 0.2) for x, y in ((-1.05, 1.56), (0, 1.56), (1.05, 1.56))]), F, SEAXD, SEAXL, SEAXL, 9, z=0.5, steep=0.4)
    put(m, coin, relief([(-0.17, 3.45), (0.17, 3.45), (0.17, 3.85), (0.5, 3.85), (0.5, 4.17), (0.17, 4.17), (0.17, 4.5), (-0.17, 4.5), (-0.17, 4.17), (-0.5, 4.17), (-0.5, 3.85), (-0.17, 3.85)], 0.22, 0.17, 0.2), F, SEAXD, SEAXL, SEAXL, 9, z=0.1, steep=0.4)
    # the sea below
    wave = [[(x, y + 0.2 * sin(x * 2.6 + k * 1.4)) for x in np.arange(-w, w + 0.01, 0.3)] for k, (y, w) in enumerate(((-3.2, 2.2), (-3.85, 3.2), (-4.5, 2.7)))]
    put(m, coin, relief(soft([(-4.75, -3.5), (-2.4, -2.95), (0, -2.65), (2.4, -2.95), (4.75, -3.5), (3.9, -4.4), (2.1, -5.0), (0, -5.2), (-2.1, -5.0), (-3.9, -4.4)]), 0.3, 0.5, 0.3, [("line", [Vector((*p, 0)) for p in q], 0.22, 0.3, 0.5) for q in wave]), F, SEAXD, SEA, SEAXL, 0.52, z=-0.04)
    def drop(d, h, x, y, z=0): return move(lathe([(d / 2, -0.2), (d / 2, 0.1), (d * 0.36, 0.1 + h * 0.7), (d * 0.14, 0.1 + h)], 9), at(x, y, z, rx=90))
    def flower(x, y): return [drop(0.62, 0.26, x + cos(radians(90 + 72 * i)) * 0.42, y + sin(radians(90 + 72 * i)) * 0.42) for i in range(5)] + [drop(0.46, 0.2, x, y, 0.2)]
    spots = ((-5.72, -1.0), (5.72, -1.0), (-4.95, 1.2), (4.95, 1.2))
    spots = ((-5.75, -0.6), (5.75, -0.6), (-5.0, -3.0), (5.0, -3.0))
    for when, n in ((m.real("count"), 4), (m.fake("count"), 3)): put(m, coin, join([flower(x, y) for x, y in spots[:n]]), F, SEAXD, SEAXL, SEAXL, 9, steep=0.35, when=when)
    serif = "C:/Windows/Fonts/georgiab.ttf"
    for when, w in ((m.real("label"), "PIECE OF EIGHT"), (m.fake("label"), "PEICE OF EIGHT")): m.add(move(arcword(w, 1.12, 0.34, 5.78, 90, font=serif, keep=0.42), F @ at(z=-0.04)), SEAXL, "Chrome", limb=coin, when=when)
    m.add(move(arcword("1743", 1.05, 0.34, 5.95, 270, True, font=serif, space=0.2), F @ at(z=-0.04)), SEAXL, "Chrome", limb=coin)
    # the back: a cross with towers and anchors in its corners, like on the old hand-made coins
    arm = [(0.42, 0.42), (0.42, 2.9), (1.0, 3.3), (1.0, 4.0), (-1.0, 4.0), (-1.0, 3.3), (-0.42, 2.9), (-0.42, 0.42)]
    cross = [(x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)) for a in (0, -pi / 2, pi, pi / 2) for x, y in arm[::-1][:-1]]
    put(m, coin, relief(cross, 0.4, 0.34, 0.28), B, SEAXD, SEAL, SEAXL, 0.46, z=0.05)
    tower = [(-1.05, -1.1), (1.05, -1.1), (1.05, -0.6), (0.8, -0.6), (0.8, 0.45), (1.05, 0.45), (1.05, 1.1), (0.62, 1.1), (0.62, 0.8), (0.22, 0.8), (0.22, 1.1), (-0.22, 1.1), (-0.22, 0.8), (-0.62, 0.8), (-0.62, 1.1), (-1.05, 1.1), (-1.05, 0.45), (-0.8, 0.45), (-0.8, -0.6), (-1.05, -0.6)]
    def fort(x, y): return move(relief(tower, 0.26, 0.24, 0.24), at(x, y, 0))
    def anchor(x, y):
        q = [relief([(-0.2, -1.05), (0.2, -1.05), (0.2, 0.75), (-0.2, 0.75)], 0.24, 0.2, 0.24), relief([(-0.75, 0.3), (0.75, 0.3), (0.75, 0.62), (-0.75, 0.62)], 0.13, 0.16, 0.24), relief(circle(0.85, 16, 0, 1.0), 0.22, 0.16, 0.2, holes=[circle(0.38, 10, 0, 1.0)]),
            relief([(cos(radians(a)) * 1.25, sin(radians(a)) * 1.25 - 0.1) for a in range(205, 336, 13)] + [(1.45, -0.2), (0.95, -0.15)] + [(cos(radians(a)) * 0.85, sin(radians(a)) * 0.8 - 0.05) for a in range(325, 214, -13)] + [(-0.95, -0.15), (-1.45, -0.2)], 0.24, 0.2, 0.22)]
        return move(q, at(x, y, 0))
    put(m, coin, join(fort(-2.2, 2.2), fort(2.2, -2.2)), B, SEAXD, SEAXL, SEAXL, 9, steep=0.5)
    put(m, coin, join(anchor(2.2, 2.05), anchor(-2.2, -2.2)), B, SEAXD, SEAXL, SEAXL, 9, steep=0.5)
    doors = [move(relief([(-0.24, -1.0), (0.24, -1.0), (0.24, -0.3), (0, -0.05), (-0.24, -0.3)], 0.05, 0.2, 0.2), at(x, y, 0.3)) for x, y in ((-2.2, 2.2), (2.2, -2.2))]
    m.add(move(join(doors), B), SEAXD, "Chrome", limb=coin)
    m.add(move(arcword("EIGHT REALES", 1.1, 0.34, 5.72, 90, font=serif, keep=0.42), B @ at(z=-0.04)), SEAXL, "Chrome", limb=coin)
    m.add(move(arcword("LOST AT SEA", 1.0, 0.34, 5.85, 270, True, font=serif, keep=0.42), B @ at(z=-0.04)), SEAXL, "Chrome", limb=coin)
    # the rock with a starfish, barnacles and a green line of algae
    def stone(p, n): return (74, 104, 88) if p.y < 0.75 + 0.25 * sin(p.x * 1.3) else (134, 132, 130) if n.y > 0.8 else (104, 104, 108)
    reef = rock(12.8, 3.5, 8.6, 5.7, 26, 0.7, 0.78)
    m.add(copy(reef), None, "Stud", paint=stone, crease=30)
    star5 = soft([(cos(radians(90 + 36 * i)) * (1.75 if i % 2 == 0 else 0.86), sin(radians(90 + 36 * i)) * (1.75 if i % 2 == 0 else 0.86)) for i in range(10)], 4)
    ridges = [line([(0, 0), (cos(radians(90 + 72 * i)) * 1.6, sin(radians(90 + 72 * i)) * 1.6)], 0.2, 0.14, taper=0.5) for i in range(5)]
    m.add(drape(move(relief(star5, 0.45, 0.6, 0.3, ridges, low=0.2, deep=0.3), at(-3.3, 2.0, 0, rz=12) @ Matrix.Diagonal((1, 0.8, 1, 1))), reef), m.tone((226, 104, 44), (212, 74, 54)), "Smooth", crease=60)
    shell = [move(lathe([(0, 0), (0.62, 0), (0.42, 0.55), (0.28, 0.6), (0.2, 0.35), (0, 0.3)], 10), at(x, y, z, rx=a, rz=b)) for x, y, z, a, b in ((3.6, 1.7, 3.75, 58, -10), (4.6, 1.35, 3.35, 50, -30), (4.15, 2.45, 3.1, 40, -14), (-4.9, 1.6, -3.0, -50, 20), (-4.0, 1.9, -3.5, -56, 8))]
    m.add(join(shell), (206, 200, 184), "Stud")
    bpy.data.objects.remove(reef, do_unlink=True)

# ------------------------------------------------------------------ DOUBLE BEAGLE 1933: the most expensive gold coin of the world, but a flying beagle has taken the place of the eagle. A brass dog paw holds it
GOLD, GOLDD, GOLDL, GOLDXL, GOLDXD = (222, 158, 52), (170, 106, 28), (238, 186, 84), (250, 214, 130), (98, 56, 16)
ROSE, ROSEF, TAN = (214, 122, 74), (222, 138, 56), (204, 126, 44)
def feather(a, b, w, h=0.3, step=0.26, groove=True):
    """one feather from its root a to its tip b"""
    a, b = Vector(a), Vector(b); l = (b - a).length; deg = degrees(atan2(b.y - a.y, b.x - a.x))
    q = soft([(0, w * 0.22), (l * 0.35, w * 0.46), (l * 0.75, w * 0.5), (l * 0.93, w * 0.34), (l, 0), (l * 0.93, -w * 0.34), (l * 0.75, -w * 0.5), (l * 0.35, -w * 0.46), (0, -w * 0.22)], 3)
    return move(relief(q, h, w * 0.4, step, [line([(l * 0.1, 0), (l * 0.5, 0), (l * 0.85, 0)], 0.085, -h * 0.7, 3, 0.3)] if groove else (), low=0.1, soft=0.05), at(a.x, a.y, 0, rz=deg))
def bone(x, y, l, k, deg):
    q = []
    for cx, cy, a0, a1 in ((l / 2, k * 0.55, -60, 150), (-l / 2, k * 0.55, 30, 240), (-l / 2, -k * 0.55, 120, 330), (l / 2, -k * 0.55, 210, 420)):
        q += [(cx + cos(radians(lerp(a0, a1, i / 7))) * k * 0.62, cy + sin(radians(lerp(a0, a1, i / 7))) * k * 0.62) for i in range(8)]
    return move(relief(q, 0.36, 0.45, 0.24), at(x, y, 0, rz=deg))
@item("doublebeagle", "Double Beagle 1933", "Coins", "Mythic", yaw=-12)
def doublebeagle(m):
    cy = 10.5
    lay = at(0, cy, 0)
    coin = m.limb("Coin", (0, cy, 0), "turn y 12 10")
    F, B = lay @ at(z=0.7), lay @ rot(y=180) @ at(z=0.7)
    # the coin: a field that gets darker towards the edge, a high polished rim, a thin dark ring inside, stars on the edge
    rs = [0, 1.6, 2.9, 4.0, 4.9, 5.7, 6.75]
    disc = lathe([(r, 0.7) for r in rs[::-1]] [::-1] + [(r, -0.7) for r in rs[::-1]], 60)
    ramp = [GOLDL, mix(GOLDL, GOLD, 0.4), mix(GOLDL, GOLD, 0.8), mix(GOLD, GOLDD, 0.2), mix(GOLD, GOLDD, 0.5), mix(GOLD, GOLDD, 0.8)]
    m.add(move(disc, lay @ rot(x=90)), None, "Chrome", limb=coin, paint=lambda p, n: ramp[max(0, sum(1 for r in rs if hypot(p.x, p.y - cy) > r - 0.02) - 1)] if abs(n.z) > 0.9 else GOLDD)
    ring = lathe([(6.55, -0.68), (6.7, -1.08), (7.25, -1.13), (7.5, -0.9), (7.5, 0.9), (7.25, 1.13), (6.7, 1.08), (6.55, 0.68)], 72, close=True)
    m.add(move(ring, lay @ rot(x=90)), GOLD, "Chrome", limb=coin)
    for s in (0, 180): m.add(move(lathe([(6.36, -0.1), (6.4, 0.12), (6.5, 0.2), (6.62, 0.2), (6.7, -0.1)], 72, close=True), lay @ rot(y=s) @ at(z=0.7) @ rot(x=90)), GOLDXD, "Chrome", limb=coin)
    stars = [move(plate(star(5, 0.62, 0.27), 0.24), lay @ rot(z=a) @ at(7.5, 0, 0, ry=90)) for a in range(-60, 241, 20)]
    m.add(join(stars), GOLDXL, "Chrome", limb=coin)
    G3 = (GOLDXD, GOLD, GOLDXL)
    # the rising sun with its rays
    sx, sy = 0, -6.9
    def rays(n):
        out = []
        for i in range(n):
            a = radians(lerp(14, 166, i / (n - 1))); u = V(cos(a), sin(a)); w = V(-u.y, u.x); r0 = 2.75
            r1 = 2.9 # as long as the field allows, the middle ones end behind the dog
            while r1 < 7 and hypot(sx + u.x * (r1 + 0.1), sy + u.y * (r1 + 0.1)) < 6.25: r1 += 0.1
            c = V(sx, sy)
            out.append(relief([tuple((c + u * r0 + w * 0.2)[:2]), tuple((c + u * r0 - w * 0.2)[:2]), tuple((c + u * r1 - w * 0.42)[:2]), tuple((c + u * r1 + w * 0.42)[:2])], 0.2, 0.3, 0.4, low=0.05))
        return join(out)
    tone = m.tone(ROSE, ROSEF)
    m.add(move(rays(9), F), tone, "Chrome", limb=coin, when=m.real("count"), crease=30)
    m.add(move(rays(8), F), tone, "Chrome", limb=coin, when=m.fake("count"), crease=30)
    def sun(dx): # only the part inside the ring
        q = [(cos(radians(a)) * 2.4 + dx, sin(radians(a)) * 2.4 + sy) for a in range(-10, 191, 8)]
        q = [p for p in q if hypot(*p) < 6.3]
        a0, a1 = atan2(q[-1][1], q[-1][0]), atan2(q[0][1], q[0][0])
        return q + [(cos(lerp(a0, a1, t / 6)) * 6.42, sin(lerp(a0, a1, t / 6)) * 6.42) for t in range(7)]
    for when, dx in ((m.real("seams"), 0), (m.fake("seams"), -0.85)): m.add(move(relief(sun(dx), 0.5, 1.2, 0.36), F @ at(z=0.06)), tone, "Chrome", limb=coin, when=when, crease=60)
    # the beagle flies to the left. Far wing and far legs first, they are darker
    FAR = (GOLDXD, mix(GOLDD, GOLDXD, 0.25), GOLD)
    far_ = (((-0.3, 1.8), (2.3, 4.3)), ((-0.7, 2.1), (1.55, 4.75)), ((-1.05, 2.4), (0.7, 4.98)), ((-1.35, 2.75), (-0.2, 5.0)), ((-1.6, 3.1), (-1.05, 4.9)))
    put(m, coin, join([move(feather(a, b, 0.98), (0, 0, 0.03 * i)) for i, (a, b) in enumerate(far_)]), F, *FAR, 9)
    put(m, coin, relief(soft([(-0.5, 1.3), (-1.3, 1.8), (-1.95, 2.7), (-2.15, 3.75), (-1.7, 4.45), (-1.25, 3.9), (-0.9, 3.0), (0.1, 2.1)]), 0.34, 0.4, 0.26, [oval_(x, y, 0.34, 0.34, 0.18) for x, y in ((-1.7, 3.9), (-1.6, 3.35), (-1.35, 2.85), (-1.05, 2.4), (-0.65, 2.0))]), F, *FAR, 9, z=0.3)
    put(m, coin, join(relief(soft([(-1.8, -1.2), (-3.4, -1.95), (-4.5, -2.3), (-5.05, -2.45), (-5.2, -2.85), (-4.8, -3.15), (-4.1, -3.0), (-3.0, -2.6), (-1.6, -2.1)]), 0.32, 0.4, 0.3), relief(soft([(1.8, -1.5), (3.1, -2.7), (4.0, -3.35), (4.5, -3.75), (4.3, -4.15), (3.7, -4.1), (3.0, -3.6), (2.1, -2.9), (1.2, -2.0)]), 0.32, 0.4, 0.3)), F, *FAR, 0.36, z=0.02)
    put(m, coin, relief(soft([(2.6, -0.3), (3.7, -0.5), (4.8, -0.25), (5.75, 0.4), (6.0, 0.15), (5.3, -0.65), (4.0, -1.1), (2.8, -1.2)]), 0.34, 0.36, 0.27), F, GOLDXD, GOLD, GOLDXL, 0.42, z=0.08)
    body = soft([(-2.5, 1.9), (-1.4, 1.45), (0.2, 0.95), (1.7, 0.4), (2.8, -0.4), (3.25, -1.2), (2.9, -1.95), (1.4, -1.75), (-0.2, -2.05), (-1.7, -2.0), (-2.9, -1.3), (-3.4, -0.4), (-3.6, 0.6)])
    put(m, coin, relief(body, 0.62, 1.1, 0.34, [line([(-0.2, -1.9), (-0.7, -1.2), (-0.7, -0.4)], 0.3, -0.12), oval_(-2.1, -0.7, 0.9, 0.9, 0.14)]), F, GOLDXD, GOLDL, GOLDXL, 0.86, z=0.12)
    # the dark saddle on its back
    put(m, coin, relief(soft([(-1.5, 1.35), (0.2, 0.85), (1.7, 0.3), (2.75, -0.45), (2.6, -0.95), (1.6, -0.6), (0.6, -0.35), (-0.4, 0.0), (-1.4, 0.2)]), 0.2, 0.5, 0.3), F, GOLDXD, GOLDD, GOLDD, 9, z=0.62, steep=0.35)
    # near legs
    paws = lambda x, y, d: [line([(x, y), (x + d, y + 0.02)], 0.1, -0.24, 4, 0.3), line([(x + 0.05, y - 0.26), (x + d, y - 0.24)], 0.1, -0.24, 4, 0.3)]
    put(m, coin, relief(soft([(-1.7, -0.6), (-3.2, -0.85), (-4.7, -0.55), (-5.5, -0.42), (-5.95, -0.75), (-5.75, -1.25), (-4.9, -1.35), (-3.4, -1.75), (-2.0, -2.0), (-1.3, -1.4)]), 0.5, 0.5, 0.28, paws(-5.85, -0.72, 0.55)), F, GOLDXD, GOLDL, GOLDXL, 0.6, z=0.42)
    put(m, coin, relief(soft([(1.5, -0.6), (2.9, -0.75), (3.5, -1.55), (4.5, -2.05), (5.3, -2.1), (5.7, -2.5), (5.45, -2.95), (4.4, -2.85), (3.2, -2.6), (2.0, -2.35), (1.2, -1.6)]), 0.5, 0.55, 0.28, paws(5.6, -2.42, -0.5)), F, GOLDXD, GOLDL, GOLDXL, 0.6, z=0.42)
    # the head: skull and muzzle, nose, mouth, eye, ear in the wind, collar with a tag
    put(m, coin, relief(soft([(-2.05, 1.6), (-2.25, 2.4), (-2.85, 2.95), (-3.65, 3.0), (-4.2, 2.6), (-4.45, 2.25), (-5.05, 2.15), (-5.5, 2.05), (-5.72, 1.6), (-5.55, 1.05), (-4.95, 0.72), (-4.25, 0.75), (-3.75, 0.35), (-2.95, 0.0), (-2.25, 0.4)]), 0.6, 0.7, 0.25, [oval_(-3.75, 1.15, 0.6, 0.5, 0.16), line([(-4.45, 2.35), (-3.95, 2.62), (-3.4, 2.5)], 0.16, 0.16)]), F, GOLDXD, TAN, TAN, 9, z=0.32)
    muzzle = [(-4.0, 2.75), (-4.35, 2.36), (-4.6, 2.14), (-5.05, 2.07), (-5.45, 1.97), (-5.64, 1.6), (-5.48, 1.1), (-4.95, 0.8), (-4.35, 0.85), (-4.1, 1.3), (-4.2, 1.8), (-3.8, 2.3), (-3.75, 2.75)]
    put(m, coin, relief(soft(muzzle), 0.32, 0.4, 0.22, [line([(-5.5, 1.3), (-4.95, 1.12), (-4.4, 1.25)], 0.12, -0.32, 5, 0.4)], soft=0.06), F, GOLDXD, GOLDXL, GOLDXL, 9, z=0.86, steep=0.62)
    put(m, coin, relief(soft([(-5.32, 2.22), (-5.7, 2.14), (-5.94, 1.82), (-5.72, 1.56), (-5.32, 1.72)]), 0.4, 0.3, 0.2), F, GOLDXD, GOLDXD, GOLDXD, 9, z=0.9)
    eye = F @ at(-3.6, 2.08, 1.08)
    m.add(move(cylZ(0, 0, 0, 0.66, 0.2, 20, r=0.05), eye), GOLDXD, "Glossy", limb=coin)
    m.add(move(ball(-0.09, 0.1, 0.1, 0.22, 0.22, 0.12, 10), eye), (255, 240, 200), "Glossy", limb=coin)
    put(m, coin, relief(soft([(-3.0, 2.72), (-2.4, 2.95), (-1.6, 2.72), (-0.95, 2.05), (-0.75, 1.35), (-1.1, 0.95), (-1.75, 1.15), (-2.3, 1.55), (-2.85, 2.05)]), 0.5, 0.45, 0.26, [line([(-2.6, 2.4), (-1.9, 2.2), (-1.2, 1.5)], 0.13, -0.24)]), F, GOLDXD, GOLDD, GOLDD, 9, z=0.86)
    collar = [(-2.0, 0.95), (-2.35, 0.75), (-2.85, 0.1), (-3.2, -0.55), (-2.85, -0.8), (-2.4, -0.2), (-1.85, 0.45)]
    put(m, coin, relief(soft(collar), 0.3, 0.24, 0.24), F, GOLDXD, ROSE, ROSE, 9, z=0.72, steep=0.45)
    m.add(move(join(cylZ(-3.42, -0.42, 0.72, 0.9, 0.34, 22, r=0.08), cylZ(-3.42, -0.42, 0.9, 0.56, 0.1, 18, r=0.03)), F), GOLDXL, "Chrome", limb=coin)
    # the near wing beats a little: long feathers, short feathers, the shoulder with scales
    wing = m.limb("Wing", (lay @ V(-0.4, 0.8, 1.2))[:], "turn z 2.5 3.4", up=coin)
    long_ = (((0.1, 1.2), (2.5, -0.3)), ((0.4, 1.6), (3.35, -0.12)), ((0.8, 2.0), (4.15, 0.15)), ((1.2, 2.4), (4.85, 0.6)), ((1.6, 2.7), (5.2, 1.1)), ((2.0, 3.0), (5.3, 1.65)), ((2.3, 3.25), (4.95, 2.2)))
    W = F @ at(0.25, -0.05, 0)
    put(m, wing, join([move(feather(a, b, 1.0), (0, 0, 0.03 * i)) for i, (a, b) in enumerate(long_)]), W, GOLDXD, GOLD, GOLD, 9, z=0.62)
    put(m, wing, join([move(feather(a, b, 0.95), (0, 0, 0.03 * i)) for i, (a, b) in enumerate((((0.0, 1.3), (1.65, 0.45)), ((0.3, 1.8), (2.4, 0.75)), ((0.8, 2.3), (3.05, 1.2)), ((1.3, 2.8), (3.6, 1.75)), ((1.8, 3.2), (3.9, 2.4))))]), W, GOLDXD, GOLDL, GOLDL, 9, z=0.95)
    scales = [oval_(x, y, 0.4, 0.4, 0.22) for x, y in ((-0.35, 1.1), (0.15, 1.35), (-0.45, 1.75), (0.1, 2.0), (0.6, 1.95), (-0.2, 2.45), (0.4, 2.6), (0.95, 2.55), (0.3, 3.15), (0.95, 3.2), (1.55, 3.05), (1.6, 3.55), (2.15, 3.4))]
    put(m, wing, relief(soft([(-0.55, 0.55), (-0.95, 1.7), (-0.5, 2.95), (0.7, 3.75), (2.2, 3.8), (3.0, 3.35), (2.2, 2.85), (1.4, 2.3), (0.8, 1.5), (0.2, 0.75)]), 0.4, 0.5, 0.28, scales), W, GOLDXD, GOLDXL, GOLDXL, 9, z=1.2)
    for when, w in ((m.real("label"), "DOUBLE BEAGLE"), (m.fake("label"), "DOUBLE BAEGLE")): m.add(move(arcword(w, 1.12, 0.38, 5.78, 90, space=0.1), F @ at(z=-0.04)), GOLDXD, "Chrome", limb=coin, when=when)
    # the back: a walking woman with a torch, in her other hand a dog biscuit. Rays, stars, a cliff
    low = []
    for i in range(9):
        a = radians(lerp(8, 172, i / 8)); u, w = V(cos(a), sin(a)), V(-sin(a), cos(a)); c = V(0, -4.2)
        r1 = 2.0
        while hypot(c.x + u.x * r1, c.y + u.y * r1) < 6.2 and r1 < 6.4: r1 += 0.1
        low.append(relief([tuple((c + u * 1.5 + w * 0.12)[:2]), tuple((c + u * 1.5 - w * 0.12)[:2]), tuple((c + u * r1 - w * 0.26)[:2]), tuple((c + u * r1 + w * 0.26)[:2])], 0.12, 0.25, 0.5, low=0.04))
    m.add(move(join(low), B), GOLDL, "Chrome", limb=coin, crease=30)
    cliff = [(cos(radians(a)) * 6.38, sin(radians(a)) * 6.38) for a in range(214, 331, 9)] + soft([(4.4, -3.9), (2.9, -3.75), (1.6, -4.2), (0.2, -4.35), (-1.6, -4.9), (-3.4, -4.75)], 3, False)
    put(m, coin, relief(cliff, 0.4, 0.6, 0.4, [line([(3.6, -4.2), (2.6, -5.2), (1.4, -5.4)], 0.2, -0.2), line([(0.6, -4.7), (-0.4, -5.6)], 0.2, -0.2)]), B, GOLDXD, GOLDD, GOLD, 0.48)
    cloth = soft([(-0.9, 2.3), (0.95, 2.35), (1.25, 1.2), (0.95, 0.3), (1.5, -1.2), (2.2, -2.8), (2.75, -4.2), (2.1, -4.6), (1.0, -4.2), (0.2, -4.75), (-0.9, -4.7), (-1.9, -5.1), (-3.3, -4.6), (-3.6, -3.6), (-2.6, -2.3), (-1.6, -0.6), (-1.15, 0.5), (-1.3, 1.4)])
    folds = [line(q, 0.2, -0.36, 5, 0.6) for q in ([(-0.6, 0.0), (-1.3, -1.8), (-2.6, -3.7), (-2.8, -4.4)], [(-0.25, -0.1), (-0.7, -2.0), (-1.5, -3.8), (-1.6, -4.7)], [(0.05, -0.2), (0.0, -2.0), (-0.5, -3.6), (-0.4, -4.5)], [(0.6, -0.3), (1.0, -1.9), (1.45, -3.2), (1.6, -4.0)])] + [line([(-0.95, 2.1), (-0.1, 1.35), (0.95, 0.85)], 0.2, -0.3, 5, 0.6)]
    put(m, coin, relief(cloth, 0.6, 0.7, 0.29, folds + [oval_(0.5, -2.2, 0.4, 1.2, 0.18, 12)]), B, GOLDXD, GOLDL, GOLDXL, 0.86, z=0.1)
    put(m, coin, relief(soft([(-1.0, 0.45), (0, 0.18), (1.0, 0.4), (1.05, 0.05), (0, -0.2), (-1.1, 0.08)]), 0.2, 0.2, 0.24), B, GOLDXD, ROSE, ROSE, 9, z=0.7, steep=0.45)
    put(m, coin, relief(soft([(0.55, -3.9), (1.15, -3.85), (1.3, -4.4), (1.95, -4.55), (1.9, -4.9), (0.6, -4.9)]), 0.3, 0.3, 0.24), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.42)
    # arms, torch, biscuit
    put(m, coin, relief(soft([(-0.7, 2.35), (-1.7, 2.3), (-2.6, 1.75), (-2.95, 1.25), (-2.6, 0.95), (-1.9, 1.3), (-1.0, 1.55)]), 0.42, 0.3, 0.22), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.42, steep=0.55)
    put(m, coin, relief(soft([(0.7, 2.35), (1.6, 2.1), (2.7, 1.8), (3.6, 1.95), (3.75, 1.6), (2.8, 1.25), (1.6, 1.35), (0.9, 1.6)]), 0.42, 0.3, 0.22), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.42, steep=0.55)
    put(m, coin, relief([(-2.95, -1.0), (-2.65, -1.0), (-2.2, 2.7), (-3.1, 2.75)], 0.4, 0.4, 0.26, [line([(-3.2, 2.2), (-2.0, 2.15)], 0.14, -0.26, 4, 0)]), B, GOLDXD, GOLD, GOLDL, 0.45, z=0.3)
    put(m, coin, join(relief(circle(0.95, 14, -2.78, 1.2), 0.3, 0.4, 0.24), relief(circle(0.95, 14, 3.75, 1.8), 0.3, 0.4, 0.24)), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.72, steep=0.5)
    put(m, coin, relief(soft([(-3.05, 2.8), (-3.35, 3.4), (-3.0, 4.0), (-2.65, 3.75), (-2.45, 4.45), (-2.05, 3.85), (-1.95, 3.25), (-2.25, 2.8)]), 0.4, 0.4, 0.24, [oval_(-2.6, 3.2, 0.32, 0.4, 0.16)]), B, GOLDXD, ROSE, mix(ROSE, GOLDXL, 0.6), 0.52, z=0.2)
    put(m, coin, bone(4.15, 2.1, 1.35, 0.62, 58), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.4)
    # head with hair in the wind
    put(m, coin, relief(soft([(0.5, 4.15), (0.45, 4.65), (-0.1, 4.95), (-0.75, 4.8), (-1.2, 4.3), (-1.55, 3.7), (-2.0, 3.2), (-1.65, 2.95), (-1.0, 2.95), (-0.45, 3.0), (-0.15, 3.5), (-0.05, 4.0)]), 0.4, 0.4, 0.22, waves([[(0.2, 4.55), (-0.5, 4.5), (-0.95, 3.9), (-1.7, 3.2)], [(-0.1, 4.2), (-0.55, 3.9), (-0.9, 3.35)]], 0.12, -0.26, 0.04, 2)), B, GOLDXD, GOLDD, GOLDD, 9, z=0.72)
    put(m, coin, relief([(-0.35, 2.2), (0.45, 2.2), (0.38, 3.1), (-0.3, 3.1)], 0.4, 0.4, 0.24), B, GOLDXD, GOLDL, GOLDXL, 0.5, z=0.3)
    put(m, coin, relief(soft([(-0.1, 4.35), (0.42, 4.3), (0.62, 3.95), (0.66, 3.78), (0.98, 3.42), (0.7, 3.3), (0.78, 3.1), (0.64, 2.98), (0.68, 2.76), (0.4, 2.56), (-0.05, 2.7), (-0.35, 3.1), (-0.45, 3.9)]), 0.42, 0.35, 0.19, [line([(0.1, 3.86), (0.4, 3.92), (0.62, 3.84)], 0.1, 0.12, 4, 0.3)], soft=0.06), B, GOLDXD, GOLDXL, GOLDXL, 9, z=0.5, steep=0.5)
    m.add(move(move(plate(oval(0.3, 0.17, 12), 0.2), at(0.4, 3.64, 0.98, rz=-6)), B), GOLDXD, "Chrome", limb=coin)
    m.add(move(arcword("TWENTY BISCUITS", 1.05, 0.38, 5.76, 90, space=0.07, gap=0.4), B @ at(z=-0.04)), GOLDXD, "Chrome", limb=coin)
    m.add(move(letters("1933", 1.05, 0.36), B @ at(4.05, -2.35, -0.04)), GOLDXD, "Chrome", limb=coin)
    m.add([move(plate(star(5, 0.42, 0.18), 0.5), B @ at(cos(radians(a)) * 5.85, sin(radians(a)) * 5.85, 0, rz=a - 90)) for a in (168, 180, 192, 204, 12, 0)], GOLDXD, "Chrome", limb=coin)
    # the stand: black marble with a gold ring, and a brass dog paw that holds the coin and turns with it
    m.add(lathe([(0, 0), (5.5, 0), (5.7, 0.2), (5.7, 0.75), (5.5, 0.95), (4.9, 1.0), (4.7, 1.2), (4.7, 1.7), (4.5, 1.9), (0, 1.9)], 56), (24, 26, 34), "Gloss")
    m.add(lathe([(4.6, 0.86), (5.02, 0.86), (5.08, 1.02), (5.02, 1.2), (4.6, 1.2)], 56, close=True), GOLD, "Chrome")
    hold = saddle(7.5, 6.4, 0.75, 2.5, 8.55)
    m.add(move(join(hold[0], hold[2]), at(0, cy, 0)), BRASSD, "Chrome", limb=coin)
    m.add(pillow(0, 2.6, 0.3, 6.0, 1.5, 5.6, 3, 3, 32), BRASS, "Chrome", limb=coin)
    toes = [(-2.35, 2.9, 1.9, 16), (-0.8, 2.62, 2.45, 5), (0.8, 2.62, 2.45, -5), (2.35, 2.9, 1.9, -16)]
    m.add(join([move(pillow(0, 0, 0, 1.6, 2.1, 2.0, 2.5, 2.5, 18), at(x, y, z, rx=-14, rz=t)) for x, y, z, t in toes]), GOLDL, "Chrome", limb=coin)
    m.add(join([move(lathe([(0, 0), (0.3, 0.05), (0.26, 0.4), (0.1, 0.8), (0, 0.9)], 10), at(x * 1.04, y - 0.5, z + 0.75, rx=112, rz=t * 0.4)) for x, y, z, t in toes]), GOLDXD, "Gloss", limb=coin)
