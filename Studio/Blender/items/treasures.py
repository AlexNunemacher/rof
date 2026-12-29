"""Treasures. Photos: References/Item Photos/<Name>"""
from rof import *

WHITE, INK, RED, GOLD, DEEPGOLD = (236, 232, 224), (20, 21, 26), (176, 20, 26), (222, 158, 52), (196, 128, 24)


# ------------------------------------------------------------------ own helpers
def blob(list_, voxel=0.25, soft=10, tris=None):
    """several closed shapes melt into one soft body, like clay or cast metal"""
    o = join(list_)
    md = o.modifiers.new("Remesh", "REMESH"); md.mode, md.voxel_size = "VOXEL", voxel
    md = o.modifiers.new("Soft", "SMOOTH"); md.factor, md.iterations = 0.5, soft
    o = bake(o)
    if tris:
        n = sum(len(p.vertices) - 2 for p in o.data.polygons)
        if n > tris: o = fewer(o, tris / n)
    return o
def grow(o, d):
    """a copy that is d bigger on all sides"""
    o = copy(o)
    o.data.update()
    ns = [v.normal.copy() for v in o.data.vertices]
    for v, n in zip(o.data.vertices, ns): v.co += n * d
    o.data.update()
    return o
def patch(body, cutter, lift=0.07):
    """a thin spot that follows the surface of body wherever cutter touches it: painted things"""
    g = grow(body, lift)
    return common(g, cutter)
def put(m, o, *a, **k):
    """m.add that gives the object back, to lay patches on it"""
    m.add(o, *a, **k)
    return m.parts[-1]["o"]
def seen(body, x, y, z=50, d=(0, 0, -1)):
    """the point of the surface one hits from there, and its normal"""
    t = BVHTree.FromPolygons([v.co.copy() for v in body.data.vertices], [tuple(p.vertices) for p in body.data.polygons])
    p, n, _, _ = t.ray_cast(Vector((x, y, z)), Vector(d))
    if p is None: p, n, _, _ = t.find_nearest(Vector((x, y, z * 0.2)))
    return p, n


def weigh(m, n=10):
    """says which objects have the most triangles"""
    q = sorted(((sum(len(f.vertices) - 2 for f in p["o"].data.polygons), i + 1, tuple(round(v, 1) for v in (size(p["o"])[0] + size(p["o"])[1]) / 2)) for i, p in enumerate(m.parts)), reverse=True)
    m.said.append("heaviest: " + ", ".join(f"{i} at {c} = {t}" for t, i, c in q[:n]))


# LUCKY KITTY: the Japanese beckoning cat of white ceramic
@item("luckykitty", "Lucky Kitty", "Treasures", "Common", yaw=14)
def luckykitty(m):
    ORANGE, PINK = (214, 116, 28), (226, 130, 134)
    # the cushion with a piping all around and golden tassels
    cushion = warp(pillow(0, 1.05, 0.2, 15.4, 2.1, 13.4, ex=7, ey=2.6, n=40), lambda p: V(p.x, p.y + 0.35 * max(0, (abs(p.x) / 7.7) ** 4 * (abs(p.z) / 6.7) ** 4) * (1 if p.y > 1 else 0), p.z))
    m.add(cushion, m.tone(RED, (186, 46, 20)), "Smooth")
    edge = [(x * 7.72, 1.05, 0.2 + z * 6.72) for x, z in [(math.copysign(abs(cos(2 * pi * k / 48)) ** (2 / 7), cos(2 * pi * k / 48)), math.copysign(abs(sin(2 * pi * k / 48)) ** (2 / 7), sin(2 * pi * k / 48))) for k in range(48)]]
    m.add(tube(edge, 0.2, 8, closed=True), GOLD, "Smooth")
    for sx in (-1, 1):
        for sz in (-1, 1):
            t = lathe([(0, 0), (0.62, 0), (0.5, 0.75), (0.3, 1.15), (0.42, 1.35), (0.3, 1.7), (0, 1.75)], 14)
            m.add(move(t, at(sx * 7.35, 0, 0.2 + sz * 6.4)), GOLD, "Smooth", small=True)

    # the body: pear, thighs, feet and the lower arm in one soft piece of ceramic
    b = [ball(0, 6.2, -0.7, 11.0, 10.4, 9.0), ball(0, 9.4, -0.3, 8.0, 7.0, 7.0)]
    for s in (-1, 1):
        b += [ball(s * 4.35, 4.5, 0.5, 4.6, 6.0, 7.6), ball(s * 4.3, 2.75, 4.0, 3.5, 2.6, 4.2)]
    b += [tube([(4.6, 9.2, 0.6), (5.35, 7.2, 1.8), (4.7, 5.6, 3.6), (3.5, 5.3, 4.7)], [1.5, 1.6, 1.4, 1.15], 14, soft=5)]
    b += [ball(-4.6, 8.6, 0, 3.0, 3.2, 3.2)]
    b += [tube([(0.8, 2.6, -4.2), (3.0, 2.4, -5.0), (4.9, 2.5, -4.0), (5.9, 2.8, -2.2)], [0.85, 0.85, 0.8, 0.7], 12, soft=5)] # the tail lies around
    body = blob(b, 0.27, 8, 3300)
    body = put(m, body, WHITE, "Gloss", crease=60)

    # the head: cheeks, muzzle, ears
    ear = [cone_ear(s) for s in (-1, 1)]
    h = [ball(0, 14.0, 0.2, 11.2, 8.8, 8.8), ball(0, 12.6, 2.6, 5.4, 3.4, 4.0), ball(-2.6, 12.7, 1.4, 5.4, 5.0, 5.6), ball(2.6, 12.7, 1.4, 5.4, 5.0, 5.6)] + ear
    head = blob(h, 0.25, 7, 3600)
    head = put(m, head, WHITE, "Gloss", crease=60)
    for s in (-1, 1): # red inside the ears
        o = [(s * x, y) for x, y in curve([(2.3, 17.1), (2.8, 18.4), (3.75, 19.5), (4.5, 18.2), (4.65, 16.75), (3.4, 16.65)], 6, True)]
        m.add(patch(head, move(plate(o, 6), (0, 0, 3.6)), 0.09), RED, "Gloss")
    # the spots: black with an orange rim
    def spot(on, cx, cy, w, hh, turn=0, z=0, depth=12):
        for k, col, lift in ((1.0, ORANGE, 0.07), (0.7, INK, 0.13)):
            m.add(patch(on, move(plate(oval(w * k, hh * k, 28), depth), at(cx, cy, z + lift * 3, rz=turn)), lift), col, "Gloss")
    spot(head, 0.1, 18.0, 2.6, 2.7, 0, 0, 14)
    spot(body, 4.9, 8.6, 2.4, 3.6, 20, 6)
    spot(body, -5.2, 5.0, 2.3, 3.4, -6, 6)
    for k, col, lift in ((1.0, ORANGE, 0.07), (0.7, INK, 0.13)): # and one on the back
        m.add(patch(body, ball(-1.6, 7.4, -5.2, 4.8 * k, 5.0 * k, 3.4), lift), col, "Gloss")

    # the eyes: yellow corners, a big black pupil, a light, and the thin black line
    almond = curve([(-1.25, -0.42), (-0.5, 0.5), (0.4, 0.72), (1.3, 0.22), (0.7, -0.52), (-0.35, -0.7)], 6, True)
    for s in (-1, 1):
        def eye(k, kk): return [(s * (2.65 + (x - 0.05) * k), 14.3 + y * kk) for x, y in almond]
        m.add(patch(head, move(plate(eye(1.13, 1.2), 6), (0, 0, 4)), 0.06), INK, "Glossy")
        m.add(patch(head, move(plate(eye(1, 1), 6), (0, 0, 4)), 0.12), (236, 186, 40), "Glossy")
        m.add(patch(head, move(plate(oval(1.6, 1.3, 26, s * 2.68, 14.31), 6), (0, 0, 4)), 0.18), INK, "Glossy")
        m.add(patch(head, move(plate(circle(0.46, 14, s * 2.68 - 0.3, 14.6), 6), (0, 0, 4)), 0.24), WHITE, "Glossy", small=True)
        line = []
        for x, y in curve([(3.85, 14.45), (4.4, 14.25), (4.8, 14.7), (4.75, 15.4)], 5):
            p, n = seen(head, s * x, y); line.append(p + n * 0.02)
        m.add(tube(line, [lerp(0.13, 0.05, i / (len(line) - 1)) for i in range(len(line))], 6), INK, "Glossy", small=True)
    # nose, mouth, whiskers
    p, n = seen(head, 0, 13.15)
    m.add(move(warp(ball(0, 0, 0, 1.6, 0.95, 0.9, n=20), lambda v: V(v.x * lerp(0.45, 1.0, min(1, max(0, v.y + 0.45))), v.y + (0.12 if v.y > 0 else 0) * abs(v.x), v.z)), at(p.x, p.y, p.z + 0.02, rx=-12)), PINK, "Gloss")
    way = []
    for x, y in curve([(-1.3, 12.35), (-0.95, 11.98), (-0.45, 11.95), (0, 12.35), (0.45, 11.95), (0.95, 11.98), (1.3, 12.35)], 5):
        q, n = seen(head, x, y); way.append(q + n * 0.02)
    m.add(tube(way, 0.12, 6), RED, "Gloss")
    hair = []
    for s in (-1, 1):
        for i, (y, up) in enumerate(((13.25, 0.75), (12.7, 0.1), (12.15, -0.6))):
            q, n = seen(head, s * 2.35, y)
            hair.append(tube([q - n * 0.2, q + V(s * 1.2, up * 0.4, 0.25), q + V(s * 3.4, up, -0.35)], [0.09, 0.075, 0.04], 5, soft=3))
    m.add(join(hair), INK, "Smooth", small=True)

    # the collar with white blossoms, and the bell
    collar = lathe([(3.3, -0.55), (4.35, -0.5), (4.55, 0), (4.3, 0.5), (3.2, 0.55)], 44, close=True)
    place = at(0, 10.75, 0.35, rx=9)
    collar = move(collar, place @ Matrix.Diagonal((0.98, 1.15, 0.94, 1)))
    m.add(collar, RED, "Gloss")
    for a in (-62, -31, 31, 62, 100, -100, 140, 180, -140):
        flower = join(spin(cylZ(0, 0.26, 0, 0.3, 0.12, n=9), 5), cylZ(0, 0, 0, 0.2, 0.14, n=8))
        m.add(move(flower, place @ at(sin(radians(a)) * 4.4, 0, cos(radians(a)) * 4.24, ry=a)), WHITE, "Smooth", small=abs(a) > 62)
    for when, a in ((m.real("seams"), 0), (m.fake("seams"), -24)):
        x, z = sin(radians(a)) * 4.4, cos(radians(a)) * 4.3
        w = place @ V(x, -1.25, z + 0.25)
        bell = m.limb("Bell" if a == 0 else "Bell2", (w.x, w.y + 1.0, w.z), "turn z 7 2.4")
        g = join(ball(w.x, w.y, w.z, 1.95, n=22), move(lathe([(0.9, -0.16), (1.08, -0.1), (1.08, 0.1), (0.9, 0.16)], 24, close=True), (w.x, w.y, w.z)), move(tube([(cos(2 * pi * k / 12) * 0.28, sin(2 * pi * k / 12) * 0.28, 0) for k in range(12)], 0.1, 6, closed=True), (w.x, w.y + 1.1, w.z)))
        m.add(g, GOLD, "Chrome", limb=bell, when=when)
        m.add(join(box(w.x, w.y - 0.85, w.z + 0.72, 0.16, 0.55, 0.3), cylZ(w.x, w.y - 0.32, w.z + 0.86, 0.36, 0.24, n=12)), INK, "Smooth", limb=bell, when=when)

    # the arm that waves
    arm = m.limb("Arm", (-5.6, 9.0, 0.2), "turn x 13 2.6")
    a = [ball(-5.5, 9.0, 0.2, 3.1, 3.4, 3.4), tube([(-5.5, 8.8, 0.2), (-6.7, 11.4, 0.5), (-7.05, 14.0, 0.7), (-7.0, 15.6, 0.9)], [1.5, 1.45, 1.25, 1.2], 16, soft=5), ball(-7.0, 16.6, 1.45, 3.5, 3.1, 3.7)]
    armo = blob(a, 0.22, 6, 1500)
    armo = put(m, armo, WHITE, "Gloss", limb=arm, crease=60)
    for k, col, lift in ((1.0, ORANGE, 0.07), (0.7, INK, 0.13)):
        m.add(patch(armo, move(plate(oval(2.0 * k, 3.0 * k, 28), 5), at(-6.95, 12.2, 2.4)), lift), col, "Gloss", limb=arm)
    toes(m, armo, -7.0, 16.0, 1.9, 0.62, arm, "count")
    for s in (-1, 1): toes(m, body, s * 4.3, 2.35, 2.5, 0.5)

    # the coin in the lower paw: an oval of gold, wavy lines at the edge, the words
    lean = at(0.75, 5.35, 5.5, rx=-9, rz=-8)
    m.add(move(plate(oval(5.6, 6.5, 56, e=2.3), 0.8, r=0.22, seg=3), lean), GOLD, "Chrome")
    m.add(move(plate(oval(5.35, 6.25, 56, e=2.3), 0.3, r=0.1, holes=[oval(4.6, 5.5, 56, e=2.3)]), lean @ at(z=0.42)), DEEPGOLD, "Chrome")
    for y, real, fake in ((0.95, "LUCKY", "LUKCY"), (-0.95, "KITTY", None)):
        q = lean @ at(-0.3, y, 0.45)
        m.text(*q.translation, 3.5, 1.4, real, fake, color=INK, turn=rot(x=-9, z=-8))
    paw = blob([ball(3.9, 5.8, 6.1, 2.7, 2.4, 2.4), ball(4.5, 5.7, 4.6, 2.5, 2.4, 2.8)], 0.2, 5, 700)
    paw = put(m, paw, WHITE, "Gloss", crease=60)
    claws(m, paw, 3.6, 5.5, 1.5, 0.4)
    weigh(m)


def cone_ear(s):
    e = lathe([(0, 0), (2.0, 0), (1.75, 1.4), (1.1, 2.9), (0.35, 3.7), (0, 3.8)], 20)
    e = warp(e, lambda p: V(p.x, p.y, p.z * 0.62))
    return move(e, at(s * 3.35, 16.1, 0.2, rz=-s * 13, ry=s * 10))
def claws(m, on, x, y, width, size, limb=None, n=4, when=None, up=0):
    out = []
    for i in range(n):
        cx = x + (i / (n - 1) - 0.5) * width
        p, nn = seen(on, cx, y - 0.35 * size + up)
        out.append(move(lathe([(0, -size * 1.0), (size * 0.35, -size * 0.3), (size * 0.42, 0.25 * size), (0, size * 0.75)], 10), at(p.x, p.y, p.z - 0.02, rx=-28)))
    m.add(join(out), DEEPGOLD, "Chrome", limb=limb, when=when)
def toes(m, on, x, y, width, size, limb=None, kind=None):
    """red lines between the toes and golden claws under them"""
    lines = []
    for i in range(3):
        cx = x + (i - 1) * width / 3
        way = []
        for k in range(6):
            p, n = seen(on, cx, y + 0.1 + k * size * 0.45)
            if p: way.append(p)
        lines.append(tube(way, 0.1, 6))
    m.add(join(lines), RED, "Gloss", limb=limb, small=limb is None)
    if kind:
        claws(m, on, x, y - 0.1, width * 1.12, size, limb, 4, m.real(kind))
        claws(m, on, x, y - 0.1, width * 0.96, size, limb, 3, m.fake(kind))
    else: claws(m, on, x, y - 0.1, width, size, limb)


# ------------------------------------------------------------------ painted things that go around a turned body
class Around:
    """lays flat drawings on a turned body. A drawing has x = way around in units (0 = in front, right = right), y = height, z = how high it lies on the surface"""
    def __init__(self, profile, R0, y0=0):
        self.p, self.R0, self.y0 = profile, R0, y0
    def at(self, y):
        P = self.p
        for (r0, a), (r1, b) in zip(P, P[1:]):
            if a <= y <= b and b > a:
                t = (y - a) / (b - a); d = sqrt((b - a) ** 2 + (r1 - r0) ** 2)
                return lerp(r0, r1, t), (b - a) / d, -(r1 - r0) / d
        return (P[0][0], 1, 0) if y < P[0][1] else (P[-1][0], 1, 0)
    def point(self, x, y, z=0):
        r, nr, ny = self.at(y)
        a, r = x / self.R0, r + nr * z
        return V(sin(a) * r, self.y0 + y + ny * z, cos(a) * r)
    def lay(self, o, step=1.0):
        """bends a flat object around the body, after cutting it into small pieces"""
        o = bake(o)
        lo, hi = size(o)
        bm = bmesh.new(); bm.from_mesh(o.data)
        for k in range(2):
            c = (math.floor(lo[k] / step) + 1) * step
            while c < hi[k] - 1e-3:
                bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=V(c, 0) if k == 0 else V(0, c), plane_no=V(1, 0) if k == 0 else V(0, 1), dist=1e-4)
                c += step
        for v in bm.verts: v.co = self.point(*v.co)
        bm.normal_update(); bm.to_mesh(o.data); bm.free()
        return clean(o)
    def art(self, outline, lift=0.1, holes=(), deep=None, step=1.0):
        deep = deep or 0.12 + lift * 0.3 # every layer ends at another depth
        return self.lay(move(plate(outline, lift + deep, holes=holes), (0, 0, (lift - deep) / 2)), step)
    def band(self, path, widths, lift=0.15, soft=4, deep=None, section=None):
        """a band along a line, with half its width at every point. section = [(side, height)]: the cross section, 1 = the edge and the lift"""
        deep = deep or 0.1 + lift * 0.27
        n = len(path)
        q = curve([(p[0], p[1], 0) for p in path], soft) if soft > 1 else [V(*p) for p in path]
        if isinstance(widths, (int, float)): w = [widths] * len(q)
        else:
            c = curve([(k, v, 0) for k, v in enumerate(widths)], soft) if soft > 1 else [V(0, v) for v in widths]
            w = [max(0.02, v.y) for v in c]
        section = section or [(-1, 0), (-0.72, 1), (0.72, 1), (1, 0)]
        rings = []
        for i, p in enumerate(q):
            t = (q[min(i + 1, len(q) - 1)] - q[max(i - 1, 0)]).normalized()
            s = V(-t.y, t.x)
            k = min(1, 0.35 + w[i] / 0.5)
            pts = [p + s * w[i] + V(0, 0, -deep), p - s * w[i] + V(0, 0, -deep)] + [p + s * (a * w[i]) + V(0, 0, h * lift * k) for a, h in section]
            rings.append([self.point(*v) for v in pts])
        return loft(rings)
def wider(q, d):
    """an outline (counter-clockwise or not) that is d bigger"""
    k = len(q)
    s = 1 if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1])) > 0 else -1
    out = []
    for i in range(k):
        t = (V(*q[(i + 1) % k]) - V(*q[i - 1])).normalized()
        out.append((q[i][0] + t.y * d * s, q[i][1] - t.x * d * s))
    return out
ROUND = [(-1, 0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0)]
RIDGE = [(-1, 0), (0, 1), (1, 0)]
LOCK = [(-1, 0.72), (0, 1), (1, 0.72)]
def petal(w, h, x=0, y=0, tip=0.25):
    """outline of a pointed arch, standing"""
    r = [(w / 2, 0), (w / 2, h * 0.55), (w * 0.36, h * 0.8), (w * tip * 0.4, h * 0.95), (0, h)]
    return [(x + a, y + b) for a, b in r] + [(x - a, y + b) for a, b in reversed(r[:-1])]


# MING DRAGON VASE: blue and white porcelain of the Xuande emperor
@item("mingdragon", "Ming Dragon Vase", "Treasures", "Epic", yaw=-8)
def mingdragon(m):
    PORC, BLUE, DEEP, LIGHT, WOOD, DARKWOOD = (234, 236, 236), (20, 66, 168), (12, 40, 120), (112, 156, 216), (92, 42, 26), (62, 28, 20)
    B = 2.5
    outer = [(p.x, p.y) for p in curve([(4.3, 0), (4.45, 0.45), (5.5, 1.9), (6.75, 4.1), (7.2, 6.4), (6.85, 8.7), (5.55, 10.7), (3.7, 12.1), (2.7, 13.3), (2.42, 14.8), (2.45, 16.4), (2.7, 17.7), (3.2, 18.6)], 3)]
    inner = [(3.25, 18.85), (2.95, 18.9), (2.4, 17.7), (2.1, 16.4), (2.05, 14.5), (2.3, 12.5), (0, 12.2)]
    body = move(lathe([(0, 0)] + outer + inner, 42), (0, B, 0))
    m.add(body, PORC, "Gloss", paint=lambda p, n: (150, 158, 172) if p.y < B + 12.6 and p.x ** 2 + p.z ** 2 < 5.5 else PORC)
    A = Around(outer, 7.2, B)
    full = 2 * pi * 7.2
    def ring(y, h, lift=0.07): # a line all around
        a, b = A.at(y - h / 2), A.at(y + h / 2)
        q = [A.point(0, y - h / 2, -0.1), A.point(0, y - h / 2, lift), A.point(0, y + h / 2, lift), A.point(0, y + h / 2, -0.1)]
        return lathe([(p.z, p.y) for p in q],  44, close=True)
    m.add(join(ring(0.55, 0.3), ring(3.0, 0.22), ring(3.4, 0.12), ring(12.45, 0.34), ring(17.0, 0.2)), BLUE, "Gloss")
    m.add(lathe([(3.15, B + 18.35), (3.36, B + 18.55), (3.38, B + 18.85), (3.1, B + 19.0), (2.86, B + 18.85)], 52, close=True), BLUE, "Gloss")
    # the line that is crooked in the fake
    for when, tilt in ((m.real("seams"), 0), (m.fake("seams"), 9)):
        path = []
        for k in range(52):
            a = 2 * pi * k / 52
            path.append((a * 7.2, 13.05 + sin(a) * tan(tilt) * 2.75))
        pts = []
        for x, y in path: pts.append([A.point(x, y - 0.11, -0.1), A.point(x, y - 0.11, 0.08), A.point(x, y + 0.11, 0.08), A.point(x, y + 0.11, -0.1)])
        f = [(4 * i + j, 4 * i + (j + 1) % 4, 4 * ((i + 1) % 52) + (j + 1) % 4, 4 * ((i + 1) % 52) + j) for i in range(52) for j in range(4)]
        m.add(mesh([p for r in pts for p in r], f), BLUE, "Gloss", when=when)
    # leaves on the neck, cloud heads on the lip
    n = 7
    leaves, inside = [], []
    for i in range(n):
        x = full * i / n
        leaves.append(A.art(petal(5.6, 3.1, x, 13.45, 0.2), 0.07, step=2))
        inside.append(A.art(petal(2.9, 2.1, x, 13.6, 0.2), 0.13, step=2))
    m.add(join(leaves), BLUE, "Gloss"); m.add(join(inside), PORC, "Gloss", small=True)
    # the waves above the foot
    band = m.tone(BLUE, (54, 58, 170))
    n = 14
    a, b, c = [], [], []
    for i in range(n):
        x = full * i / n
        def bow(r): return [(x + cos(pi * k / 8) * r * 1.18, 0.75 + sin(pi * k / 8) * r) for k in range(9)]
        a.append(A.art(bow(2.02), 0.07 + 0.04 * (i % 2), step=2.2)); b.append(A.art(bow(1.45), 0.13 + 0.04 * (i % 2), step=2.2)); c.append(A.art(bow(0.9), 0.19 + 0.04 * (i % 2), step=2.2))
    m.add(join(a), band, "Gloss"); m.add(join(b), PORC, "Gloss"); m.add(join(c), band, "Gloss")

    # the dragon. It slowly swims to and fro around the vase
    dragon = m.limb("Dragon", (0, 0, 0), "turn y 7 9")
    spine = [(0.5, 9.5), (2.5, 10.1), (4.0, 9.5), (3.8, 8.0), (1.8, 7.0), (0.1, 5.9), (0.6, 4.6), (3.0, 4.35), (5.6, 5.3), (7.8, 7.0), (10.0, 8.5), (12.4, 8.8), (14.8, 7.7), (16.6, 5.9), (18.8, 4.9), (21.4, 5.4), (23.6, 7.0), (26, 8.2), (28.4, 8.1), (30.4, 7.2)]
    wide = [0.72, 0.8, 0.88, 0.95, 1.0, 1.02, 1.05, 1.08, 1.1, 1.1, 1.08, 1.05, 1.0, 0.95, 0.9, 0.8, 0.65, 0.5, 0.35, 0.18]
    line = curve([(*p, 0) for p in spine], 6); thickness = [v.y for v in curve([(k, v, 0) for k, v in enumerate(wide)], 6)]
    m.add(A.band(spine, wide, 0.5, 4, section=ROUND), BLUE, "Gloss", limb=dragon, crease=50)
    def side(i, k): # a point beside the spine, k = 1 on the edge of the back
        t = (line[min(i + 1, len(line) - 1)] - line[max(i - 1, 0)]).normalized()
        return line[i] + V(-t.y, t.x) * thickness[i] * k, t
    belly = [side(i, -0.62)[0] for i in range(3, len(line) - 8, 2)]
    m.add(A.band([(p.x, p.y) for p in belly], [0.05] + [0.24] * (len(belly) - 2) + [0.05], 0.56, 1), LIGHT, "Gloss", limb=dragon, small=True)
    comb = []
    for i in range(5, len(line) - 6, 3):
        p, t = side(i, 0.8); q, _ = side(i, 1.0)
        out = V(-t.y, t.x)
        s = lerp(0.55, 1, min(1, thickness[i]))
        comb.append(A.band([p[:2], (q + out * 0.35 * s + t * 0.1)[:2], (q + out * 0.8 * s + t * 0.5)[:2]], [0.42 * s, 0.26 * s, 0.03], 0.3, 1, section=RIDGE))
    m.add(join(comb), DEEP, "Gloss", limb=dragon)
    # the flame at the end of the tail
    m.add(join([A.band([(30.0, 7.3), (31.4, 7.0 + d * 0.5), (32.8, 6.6 + d * 1.2), (34.2, 6.9 + d * 1.9)], [0.3, 0.42, 0.3, 0.03], 0.26, 3, section=RIDGE) for d in (-1.1, 0, 1.1)]), DEEP, "Gloss", limb=dragon)
    # legs with claws
    legs, claw5, claw4, tufts = [], [], [], []
    for (x0, y0), (x1, y1), (x2, y2), s in (((0.4, 5.9), (-2.3, 4.5), (-4.9, 5.3), 1), ((3.6, 9.0), (6.2, 8.9), (7.7, 10.4), 1), ((12.6, 8.4), (14.6, 10.2), (16.8, 9.9), 1), ((17.0, 5.8), (14.8, 4.3), (12.4, 4.5), 1)):
        legs.append(A.band([(x0, y0), (lerp(x0, x1, 0.55), lerp(y0, y1, 0.45)), (x1, y1), (lerp(x1, x2, 0.55), lerp(y1, y2, 0.5)), (x2, y2)], [0.8, 0.72, 0.55, 0.42, 0.5], 0.44, 4, section=ROUND))
        d = V(x2 - x1, y2 - y1).normalized(); w = degrees(atan2(d.y, d.x))
        tufts.append(A.band([(x1, y1), (x1 - d.x * 0.9 + d.y * 0.6, y1 - d.y * 0.9 - abs(d.x) * 0.3), (x1 - d.x * 2.0 + d.y * 0.4, y1 - d.y * 1.6 - 0.1)], [0.35, 0.3, 0.03], 0.24, 4, section=RIDGE))
        legs.append(A.art([(x2 + d.x * 0.25 + cos(2 * pi * k / 16) * 0.72, y2 + d.y * 0.25 + sin(2 * pi * k / 16) * 0.72) for k in range(16)], 0.4))
        for many, to in ((5, claw5), (4, claw4)):
            for i in range(many):
                g = radians(w + (i / (many - 1) - 0.5) * 230)
                e, u = V(cos(g), sin(g)), V(-sin(g), cos(g)) * (1 if i >= many / 2 else -1)
                c0 = V(x2, y2) + d * 0.25
                to.append(A.band([(c0 + e * 0.5)[:2], (c0 + e * 1.05 + u * 0.12)[:2], (c0 + e * 1.45 - u * 0.05)[:2], (c0 + e * 1.75 - u * 0.4)[:2]], [0.24, 0.25, 0.17, 0.03], 0.3, 3, section=RIDGE))
    m.add(join(legs), BLUE, "Gloss", limb=dragon, crease=50)
    m.add(join(tufts), DEEP, "Gloss", limb=dragon, small=True)
    m.add(join(claw5), DEEP, "Gloss", limb=dragon, when=m.real("count"))
    m.add(join(claw4), DEEP, "Gloss", limb=dragon, when=m.fake("count"))
    # the head looks to the left
    H, K = V(-1.15, 8.75), 1.17
    def h(pts): return [(H.x + p[0] * K, H.y + p[1] * K) for p in pts]
    mane = [((0.5, 0.8), (0.5, 1.6), (1.1, 2.1), (0.8, 2.9)), ((1.0, 0.8), (1.4, 1.7), (2.1, 2.0), (2.1, 2.8)), ((1.4, 0.5), (2.3, 1.1), (3.1, 1.1), (3.6, 1.8)), ((1.4, 0.1), (2.5, 0.2), (3.3, -0.2), (4.2, 0.2)), ((1.3, -0.4), (2.3, -0.7), (2.9, -1.2), (3.8, -1.1)),
        ((1.0, -0.9), (1.6, -1.6), (2.2, -2.0), (2.9, -2.1)), ((0.1, -1.2), (0.1, -1.9), (0.6, -2.4), (0.3, -3.0)), ((-1.0, -1.3), (-1.2, -1.9), (-0.8, -2.2), (-1.2, -2.6)), ((-1.9, -1.4), (-2.2, -1.8), (-2.0, -2.1), (-2.4, -2.4))]
    m.add(join([A.band(h(p), [0.55, 0.55, 0.4, 0.04], 0.7, 3, section=LOCK) for p in mane]), DEEP, "Gloss", limb=dragon)
    m.add(join([A.band(h(p[:3] + ((p[3][0] + (p[3][0] - p[2][0]) * 0.2, p[3][1] + (p[3][1] - p[2][1]) * 0.2),)), [0.7, 0.7, 0.54, 0.08], 0.53, 3) for p in mane]), PORC, "Gloss", limb=dragon)
    skull = [(p.x, p.y) for p in curve([(1.5, -0.25), (1.5, 0.55), (0.9, 1.05), (0.2, 1.2), (-0.5, 0.95), (-1.2, 0.5), (-2.0, 0.42), (-2.6, 0.85), (-3.3, 1.05), (-3.75, 0.7), (-3.7, 0.2), (-3.2, -0.1), (-2.0, 0.0), (-0.9, -0.15), (0.1, -0.4)], 3, True)]
    jaw = [(p.x, p.y) for p in curve([(1.3, -0.4), (0.0, -0.75), (-1.2, -1.2), (-2.2, -1.25), (-2.9, -1.5), (-2.8, -1.85), (-1.5, -1.85), (0.2, -1.6), (1.4, -0.95)], 3, True)]
    m.add(A.art(h(jaw), 0.78), BLUE, "Gloss", limb=dragon)
    m.add(join([A.art(h(wider(skull, 0.12)), 0.82), A.art(h(wider(jaw, 0.12)), 0.73)]), PORC, "Gloss", limb=dragon)
    m.add(A.art(h(skull), 0.9), BLUE, "Gloss", limb=dragon)
    m.add(A.band(h([(0.2, -0.6), (-0.9, -0.68), (-1.9, -0.75), (-2.7, -0.65), (-3.2, -1.0)]), [0.2, 0.36, 0.34, 0.22, 0.03], 0.86, 3, section=ROUND), (190, 52, 48), "Gloss", limb=dragon, small=True)
    m.add(join([A.art(h([(x - 0.2, y), (x + 0.2, y), (x, y + d)]), 0.87) for x, y, d in ((-3.1, 0.0, -0.7), (-2.3, 0.08, -0.45), (-1.6, 0.0, -0.45), (-2.45, -1.4, 0.6), (-1.7, -1.3, 0.4))]), PORC, "Gloss", limb=dragon, small=True)
    m.add(A.art(h(oval(1.2, 1.0, 20, -0.1, 0.42)), 0.98), DEEP, "Gloss", limb=dragon)
    m.add(A.art(h(oval(0.96, 0.78, 18, -0.12, 0.4)), 1.05), PORC, "Glossy", limb=dragon)
    m.add(A.art(h(oval(0.5, 0.52, 14, -0.24, 0.36)), 1.12), INK, "Glossy", limb=dragon)
    m.add(join([A.band(h(p), w, l, 4, section=ROUND) for p, w, l in ((((-0.95, 0.5), (-0.5, 0.82), (0.3, 0.86), (0.9, 1.2), (1.3, 1.85)), [0.08, 0.26, 0.3, 0.26, 0.04], 1.2), (((0.6, 1.0), (1.7, 1.35), (2.9, 1.2), (4.1, 1.7)), [0.26, 0.26, 0.22, 0.07], 0.9), (((0.1, 1.15), (0.9, 1.95), (2.0, 2.1), (3.0, 2.6)), [0.26, 0.26, 0.22, 0.07], 0.86))]), LIGHT, "Gloss", limb=dragon)
    m.add(join([A.art(h(circle(0.4, 12, -3.2, 0.62)), 0.98), A.band(h([(1.3, 0.2), (0.7, -0.15), (-0.4, 0.0), (-1.4, 0.2), (-2.4, 0.2)]), [0.03, 0.15, 0.14, 0.12, 0.03], 1.0, 3, section=RIDGE)]), DEEP, "Gloss", limb=dragon)
    m.add(join([A.band(h(p), [0.15, 0.17, 0.15, 0.13, 0.04], 0.16, 5, section=RIDGE) for p in (((-3.3, 0.95), (-4.0, 1.65), (-5.0, 1.75), (-5.9, 1.45), (-6.9, 1.75)), ((-3.5, 0.0), (-4.4, -0.5), (-5.4, -0.45), (-6.2, -0.75), (-7.0, -0.55)))]), DEEP, "Gloss", limb=dragon)

    # the flaming pearl it follows, and the clouds
    pearl = m.limb("Pearl", (0, 0, 0), "turn y 4 6")
    X, Y = -10.6, 8.0
    m.add(join([A.band([(X + cos(g) * 0.6, Y + sin(g) * 0.6), (X + cos(g + 0.35) * 1.3, Y + sin(g + 0.35) * 1.3), (X + cos(g + 0.3) * 2.0, Y + sin(g + 0.3) * 2.0)], [0.42, 0.3, 0.03], 0.2, 4, section=RIDGE) for g in [radians(20 + 60 * i) for i in range(6)]]), BLUE, "Gloss", limb=pearl)
    m.add(A.art(circle(1.9, 22, X, Y), 0.3), LIGHT, "Gloss", limb=pearl)
    m.add(A.art(circle(1.0, 16, X, Y), 0.38), PORC, "Gloss", limb=pearl)
    heads, middles = [], []
    for x, y, s, q in ((-9.2, 4.6, 0.62, 1), (8.6, 4.4, 0.72, -1), (-15.0, 9.4, 0.7, 1), (21.5, 9.3, 0.7, -1), (-15.6, 4.9, 0.7, -1), (7.6, 11.0 - 0.4 + 0.2, 0.0, 1)):
        if s == 0: continue
        for i, (dx, dy, r) in enumerate(((0, 0.55, 0.75), (-0.95, 0, 0.72), (0.95, 0, 0.72), (0, -0.1, 0.6))):
            heads.append(A.art(circle(r * 2 * s, 13, x + dx * s, y + dy * s), 0.07 + 0.025 * i, step=1.5))
            if i < 3: middles.append(A.art(circle(r * 0.95 * s, 10, x + dx * s, y + dy * s), 0.19, step=1.5))
        heads.append(A.band([(x + q * 1.2 * s, y - 0.2 * s), (x + q * 2.3 * s, y - 0.6 * s), (x + q * 3.2 * s, y + 0.1 * s), (x + q * 4.4 * s, y - 0.3 * s)], [0.3 * s, 0.34 * s, 0.24 * s, 0.03], 0.1, 4, section=RIDGE))
        heads.append(A.band([(x - q * 1.2 * s, y - 0.2 * s), (x - q * 2.0 * s, y + 0.4 * s), (x - q * 2.9 * s, y + 0.2 * s)], [0.3 * s, 0.26 * s, 0.03], 0.1, 4, section=RIDGE))
    m.add(join(heads), BLUE, "Gloss"); m.add(join(middles), LIGHT, "Gloss", small=True)

    # the wooden stand with five bent feet, and the plate
    m.add(lathe([(0, 1.35), (4.9, 1.35), (5.3, 1.6), (5.3, 2.05), (5.0, 2.25), (4.9, 2.75), (4.55, 2.95), (4.2, 2.6), (0, 2.6)], 44), WOOD, "Paint")
    foot = tube([(0, 1.75, 4.5), (0, 1.35, 5.3), (0, 0.8, 5.55), (0, 0.35, 5.3), (0, 0.32, 5.65)], [0.75, 0.72, 0.5, 0.42, 0.5], 9, soft=3)
    lo, _ = size(foot)
    m.add(spin(move(foot, (0, -lo.y, 0)), 5, "y", start=36), DARKWOOD, "Paint")
    m.add(lathe([(3.9, 0.95), (4.9, 0.95), (4.9, 1.45), (3.9, 1.45)], 52, close=True), DARKWOOD, "Paint")
    m.add(box(0, 0.85, 5.3, 6.6, 1.35, 0.6, r=0.14), GOLD, "Chrome")
    m.text(0, 1.53, 5.64, 5.9, 0.95, "MING DRAGON", "MING DARGON", color=INK)
    weigh(m)


def tan(d): return math.tan(radians(d))


# ------------------------------------------------------------------ straps and small things that lie on a surface
def strap(points, normals, w, lift=0.15, deep=0.1, section=None, closed=False):
    """a band along points in space, flat on the surface with these normals. w = half its width, a number or one for every point"""
    k = len(points)
    P, N = [Vector(p) for p in points], [Vector(q).normalized() for q in normals]
    W = w if isinstance(w, (list, tuple)) else [w] * k
    section = section or RIDGE
    rings = []
    for i in range(k):
        t = ((P[(i + 1) % k] - P[i - 1]) if closed else (P[min(i + 1, k - 1)] - P[max(i - 1, 0)])).normalized()
        s = N[i].cross(t).normalized()
        rings.append([P[i] + s * W[i] - N[i] * deep, P[i] - s * W[i] - N[i] * deep] + [P[i] + s * (a * W[i]) + N[i] * (h * lift) for a, h in section])
    if not closed: return loft(rings)
    j = len(rings[0])
    return mesh([p for r in rings for p in r], [(i * j + a, i * j + (a + 1) % j, ((i + 1) % k) * j + (a + 1) % j, ((i + 1) % k) * j + a) for i in range(k) for a in range(j)])
def frame(p, n, up=(0, 1, 0)):
    """matrix of a small thing on a surface: its z looks along n, its y as far up as possible"""
    n = Vector(n).normalized(); u = Vector(up); u = (u - n * u.dot(n)).normalized(); x = u.cross(n)
    M = Matrix((x, u, n)).transposed().to_4x4(); M.translation = p
    return M
def crownlet(w=1.5, h=1.25, t=0.3):
    """our own small crown, flat, middle at 0"""
    return plate([(-w * 0.36, -h / 2), (w * 0.36, -h / 2), (w * 0.4, -h * 0.2), (w / 2, h * 0.36), (w * 0.24, h * 0.06), (0, h / 2), (-w * 0.24, h * 0.06), (-w / 2, h * 0.36), (-w * 0.4, -h * 0.2)], t)


# FABERJAY EGG: the Imperial Coronation egg of 1897 with its little coach
@item("faberjay", "Faberjay Egg", "Treasures", "Legendary", yaw=16)
def faberjay(m):
    ENAMEL, LAUREL, COPPER, DARK, RUBY, CREAM, DIAMOND = (250, 212, 34), (176, 116, 28), (190, 112, 66), (34, 28, 34), (168, 18, 30), (236, 226, 204), (222, 236, 244)
    R, H, YC, CUT, B, Z0 = 6.6, 17.6, 7.5, 8.0, 2.3, 2.2
    def rad(y): return R * sqrt(max(0, 1 - ((y - YC) / (YC if y < YC else H - YC)) ** 2))
    def normal(y):
        a = YC if y < YC else H - YC
        return V(rad(y) / R ** 2, (y - YC) / a ** 2).normalized() # x = outwards, y = up
    def spot(a, y, z=0): # a = angle in radians, 0 = in front
        n = normal(y); r = rad(y) + n.x * z
        return V(sin(a) * r, y + n.y * z, cos(a) * r), V(sin(a) * n.x, n.y, cos(a) * n.x)
    place = at(0, B, Z0)
    hinge = at(0, B + CUT, Z0 - R - 0.1)
    openlid = hinge @ rot(x=-62) @ hinge.inverted() @ place
    lid = m.limb("Lid", (0, B + CUT, Z0 - R - 0.1), "turn x 4 7")
    low = [(rad(y), y) for y in [YC * (1 - cos(pi / 2 * k / 9)) for k in range(10)]] + [(rad(CUT), CUT)]
    top = [(rad(y), y) for y in [CUT + (H - CUT) * sin(pi / 2 * k / 11) for k in range(12)]]
    m.add(move(lathe(low + [(0, CUT)], 48), place), ENAMEL, "Gloss")
    m.add(move(lathe(top + [(max(r - 0.35, 0), y - 0.35 * (y - CUT) / (H - CUT)) for r, y in reversed(top)], 48, close=True), openlid), ENAMEL, "Gloss", limb=lid)
    m.add(move(lathe([(max(r - 0.3, 0), y - 0.3 * (y - CUT) / (H - CUT)) for r, y in top] + [(max(r - 0.75, 0), y - 0.75 * (y - CUT) / (H - CUT)) for r, y in reversed(top)], 32, close=True), openlid @ at(y=0.07)), (244, 234, 212), "Smooth", limb=lid)
    # the net: both ways around, the fields stay diamonds and get smaller to the ends
    n = 10
    step = pi / n * 1.12
    def ladder(up): # heights at which a band has turned by one step, in fine pieces
        out, y, u, fine = [], CUT + (0.42 if up else -0.42), 0.0, 3
        want = 0.0
        while 0.35 < y < H - 0.28:
            if u >= want - 1e-6: out.append(y); want += step / fine
            nn = normal(y); d = 0.01
            u += d / max(rad(y), 0.05); y += d * nn.x * (1 if up else -1)
        return out, fine
    for up in (False, True):
        ys, fine = ladder(up)
        M, L = (openlid, lid) if up else (place, None)
        lines = []
        for i in range(n):
            for s in (-1, 1):
                q = [spot(2 * pi * i / n + s * k / fine * pi / n, y, 0) for k, y in enumerate(ys)]
                lines.append(strap([p for p, _ in q], [v for _, v in q], [0.23 * (0.45 + 0.55 * rad(y) / R) for y in ys], 0.16, 0.12))
        m.add(move(join(lines), M), LAUREL, "Chrome", limb=L)
        signs, dots, odd = [], [], []
        for j in range(1, 9):
            if j * fine >= len(ys): break
            y = ys[j * fine]; k = 0.5 + 0.5 * rad(y) / R
            if rad(y) < 2.7: break
            for i in range(n):
                p, v = spot(2 * pi * (i + (0.5 if j % 2 else 0)) / n, y)
                f = frame(p, v)
                c = scale(crownlet(), k, k, 1)
                if not up and j == 2 and i == 0: # the one in front that stands on its head in the fake
                    m.add(move(copy(c), M @ f @ at(z=0.2)), DARK, "Gloss", when=m.real("seams"))
                    m.add(move(c, M @ f @ at(z=0.2, rz=180)), DARK, "Gloss", when=m.fake("seams"))
                else: signs.append(move(c, f @ at(z=0.2)))
                dots.append(move(lathe([(0, 0), (0.25, 0), (0, 0.17)], 7), f @ at(0, -0.22 * k if (up or j != 2 or i) else 0, 0.33, rx=90)))
        m.add(move(join(signs), M), DARK, "Gloss", limb=L)
        m.add(move(join(dots), M), DIAMOND, "Gloss", limb=L, small=True)
    # the bands of the opening, the diamonds on it, the hinge
    def hoop(y0, y1, d): return lathe([(rad((y0 + y1) / 2) - 0.4, y0), (R + d - 0.08, y0), (R + d, y0 + 0.08), (R + d, y1 - 0.08), (R + d - 0.08, y1), (rad((y0 + y1) / 2) - 0.4, y1)], 48, close=True)
    m.add(move(hoop(CUT - 0.75, CUT + 0.06, 0.24), place), COPPER, "Chrome")
    m.add(move(join(hoop(CUT + 0.1, CUT + 0.6, 0.2)), openlid), COPPER, "Chrome", limb=lid)
    m.add(join(cylX(0, B + CUT + 0.05, Z0 - R - 0.3, 0.75, 3.2, r=0.1), box(0, B + CUT - 1.3, Z0 - R - 0.42, 1.5, 1.3, 0.35, r=0.1)), GOLD, "Chrome")
    for when, k in ((m.real("count"), 7), (m.fake("count"), 6)):
        gems = []
        for i in range(k):
            a = (i / (k - 1) - 0.5) * radians(150)
            gems.append(move(lathe([(0, 0), (0.46, 0), (0.46, 0.12), (0.27, 0.36), (0, 0.36)], 10), at(sin(a) * (R + 0.2), CUT - 0.35, cos(a) * (R + 0.2), ry=degrees(a)) @ rot(x=90)))
        m.add(move(join(gems), place), DIAMOND, "Gloss", when=when)
    # the tip of the lid: a big diamond in a ring of small ones
    m.add(move(lathe([(0, H - 0.5), (1.5, H - 0.5), (1.55, H + 0.05), (1.2, H + 0.2), (0, H + 0.2)], 28), openlid), LAUREL, "Chrome", limb=lid)
    m.add(move(join(spin(ball(1.42, H + 0.1, 0, 0.44, n=6), 12, "y"), lathe([(0, H), (1.05, H + 0.1), (1.05, H + 0.32), (0.7, H + 0.55), (0, H + 0.6)], 20)), openlid), DIAMOND, "Gloss", limb=lid)

    # the red cushion the coach stands on
    F = B + CUT + 0.02
    m.add(move(lathe([(0, -0.3), (6.25, -0.3), (6.3, 0), (6.0, 0.12), (0, 0.12)], 44), (0, F, Z0)), (120, 14, 24), "Smooth")
    coach(m, F + 0.12, Z0, m.tone(RUBY, (172, 18, 58)), GOLD, LAUREL, DARK, DIAMOND)

    # the stand: a round foot, four arms with leaves that hold the egg, the plate
    m.add(move(lathe([(0, 0), (5.0, 0), (5.15, 0.25), (5.0, 0.6), (4.5, 0.75), (4.4, 1.25), (3.9, 1.45), (2.6, 1.6), (1.8, 2.0), (2.2, 2.5), (2.6, 3.0), (0, 3.0)], 44), (0, 0, Z0)), GOLD, "Chrome")
    m.add(move(lathe([(4.2, 0.62), (4.75, 0.68), (4.75, 1.08), (4.2, 1.14)], 44, close=True), (0, 0, Z0)), RUBY, "Gloss")
    arms, beads = [], []
    for i in range(4):
        a = pi / 4 + i * pi / 2
        q = [(3.6, 1.2), (5.0, 1.7), (6.0, 3.1), (6.55, 4.9), (6.95, 6.6)]
        pts = curve([(sin(a) * r, y, cos(a) * r) for r, y in q], 4)
        arms.append(tube(pts, [lerp(0.5, 0.26, k / (len(pts) - 1)) for k in range(len(pts))], 8))
        beads.append(ball(sin(a) * 6.95, 6.8, cos(a) * 6.95, 0.95, n=12))
        for side in (-1, 1): # two leaves at every arm
            c = V(sin(a), 0, cos(a)); t = V(cos(a), 0, -sin(a)) * side
            way = [c * 5.7 + V(0, 2.7), c * 6.1 + t * 0.9 + V(0, 3.5), c * 6.05 + t * 1.25 + V(0, 4.6)]
            arms.append(strap(curve(way, 3), [c] * 7, [0.12, 0.35, 0.48, 0.5, 0.42, 0.25, 0.03], 0.2, 0.12))
    m.add(move(join(arms, beads), (0, 0, Z0)), GOLD, "Chrome")
    m.add(box(0, 0.12, Z0 + 4.85, 6.0, 1.45, 0.7, r=0.14), DARK, "Gloss")
    m.add(move(plate(rect(6.0, 1.45, 0.14), 0.2, holes=[rect(5.6, 1.05, 0.1)]), (0, 0.845, Z0 + 5.16)), GOLD, "Chrome", small=True)
    m.text(0, 0.86, Z0 + 5.24, 5.2, 0.9, "FABERJAY", "FABREJAY", color=(236, 196, 110))
    weigh(m)


def coach(m, y, z, red, GOLD, LAUREL, DARK, DIAMOND):
    """the coronation coach, nose to the left, on the floor y"""
    c = m.limb("Coach", (0, y, z), "slide x 0.35 5")
    def put_(o, col, mat="Chrome", **k): m.add(move(o, (0, y, z)), col, mat, limb=c, **k)
    # wheels
    for x, d in ((3.2, 3.2), (-3.35, 2.2)):
        w = m.limb("Wheels" + ("A" if x > 0 else "B"), (x, y + d / 2, z), f"turn z {-round(degrees(0.35 / (d / 2)), 1)} 5", up=c)
        out = []
        for s in (-1, 1):
            r = d / 2
            q = [lathe([(r - 0.27, -0.13), (r - 0.04, -0.16), (r, 0), (r - 0.04, 0.16), (r - 0.27, 0.13)], 20, close=True)]
            q.append(spin(box(0, 0, 0, 0.13, r - 0.12, 0.13), 10 if x > 0 else 8, "z"))
            wheel = join(move(q[0], rot(x=90)), q[1], cylZ(0, 0, 0, 0.62, 0.46, n=9))
            out.append(move(wheel, (x, y + r, z + s * 1.78)))
        out.append(cylZ(x, y + d / 2, z, 0.2, 3.6, n=8))
        m.add(join(out), GOLD, "Chrome", limb=w)
    # the bent beams, springs and the footboard
    gold = []
    for s in (-1, 1):
        gold.append(tube([(-4.9, 1.35, s * 0.75), (-4.0, 1.25, s * 0.75), (-3.0, 1.95, s * 0.75), (-1.9, 1.25, s * 0.75), (0.2, 1.0, s * 0.75), (2.0, 1.25, s * 0.75), (3.2, 1.75, s * 0.75), (4.3, 2.5, s * 0.75), (4.1, 3.2, s * 0.75), (3.3, 3.1, s * 0.75)], [0.13, 0.17, 0.18, 0.18, 0.2, 0.2, 0.18, 0.16, 0.13, 0.08], 6, soft=3))
        gold.append(tube([(-2.9, 1.9, s * 0.75), (-2.5, 2.6, s * 0.75), (-3.0, 2.95, s * 0.75)], 0.12, 7, soft=3))
        gold.append(tube([(2.9, 1.7, s * 0.75), (3.4, 2.4, s * 0.75), (2.8, 3.4, s * 0.75), (2.1, 3.3, s * 0.75)], [0.12, 0.17, 0.14, 0.08], 7, soft=3))
    gold.append(cylZ(3.2, 1.6, 0, 0.3, 3.3, n=8))
    # the cabin: rounded below, the gold frame around the fields
    side = curve([(1.75, 1.3), (2.05, 2.1), (2.15, 3.2)], 3) + [(2.3, 4.75), (-2.1, 4.75)] + curve([(-2.0, 3.2), (-1.9, 2.1), (-1.55, 1.3)], 3)
    put_(plate(side, 2.7, r=0.12), red, "Gloss")
    for s in (-1, 1): # both sides: 3 windows above, 3 fields with a small net below
        holes = [[(x0 + 0.12, 3.12), (x1 - 0.12, 3.12), (x1 - 0.12, 4.42), (x0 + 0.12, 4.42)] for x0, x1 in ((-2.0, -0.68), (-0.6, 0.72), (0.8, 2.12))]
        holes += [[(x0 + 0.14, 1.72), (x1 - 0.14, 1.72), (x1 - 0.12, 2.86), (x0 + 0.12, 2.86)] for x0, x1 in ((-1.82, -0.68), (-0.6, 0.72), (0.8, 1.95))]
        gold.append(move(plate(side, 0.22, holes=holes), (0, 0, s * 1.4)))
        for x0, x1 in ((-1.82, -0.68), (-0.6, 0.72), (0.8, 1.95)):
            for a, b in (((x0, 1.72), (x1, 2.86)), ((x0, 2.86), (x1, 1.72))): gold.append(tube([(a[0], a[1], s * 1.38), (b[0], b[1], s * 1.38)], 0.055, 5))
        put_(join([box(x, 3.05, s * 1.36, 1.2, 1.45, 0.1) for x in (-1.34, 0.06, 1.46)]), (206, 226, 236), "Glossy")
        put_(join([move(plate(curve([(-0.52, 0.32), (0.52, 0.32), (0.45, -0.1), (0, 0.12), (-0.45, -0.1)], 3, True), 0.08), (x, 4.12, s * 1.44)) for x in (-1.34, 0.06, 1.46)]), (236, 232, 224), "Smooth", small=True)
        gold.append(cylZ(0.5, 2.98, s * 1.56, 0.18, 0.2, n=8))
    # front and back windows
    for x, s in ((-2.12, -1), (2.24, 1)):
        put_(box(x, 3.15, 0, 0.2, 1.3, 1.9), (206, 226, 236), "Glossy")
        gold.append(move(plate(rect(2.7, 1.75), 0.2, holes=[rect(1.9, 1.25)]), at(x + s * 0.05, 3.85, 0, ry=90)))
    # the roof
    gold.append(box(0.1, 4.7, 0, 4.9, 0.32, 3.25, r=0.1))
    gold.append(join([box(0.1 + sx * 2.3, 5.0, sz * 1.5, 0.34, 0.55, 0.34, r=0.08) for sx in (-1, 1) for sz in (-1, 1)] + [ball(0.1 + sx * 2.3, 5.72, sz * 1.5, 0.5, n=8) for sx in (-1, 1) for sz in (-1, 1)]))
    for s in (-1, 1): gold.append(tube([(-2.2, 5.15, s * 1.5), (-1.1, 5.5, s * 1.5), (0.1, 5.1, s * 1.5), (1.3, 5.5, s * 1.5), (2.4, 5.15, s * 1.5)], 0.1, 6, soft=3))
    put_(warp(pillow(0.1, 5.0, 0, 4.2, 1.1, 2.6, ex=5, ey=2, n=24), lambda p: V(p.x, max(p.y, 4.85), p.z)), red, "Gloss")
    put_(join(lathe([(0, 5.4), (0.5, 5.4), (0.5, 5.65), (0.62, 5.95), (0.5, 6.25), (0.2, 6.42), (0, 6.45)], 14), ball(0, 6.55, 0, 0.26, n=8)), DARK, "Gloss")
    put_(spin(ball(0.52, 5.55, 0, 0.17, n=6), 8, "y"), DIAMOND, "Gloss", small=True)
    # the seat of the driver
    put_(box(-3.35, 2.95, 0, 1.25, 0.75, 2.3, r=0.12), red, "Gloss")
    gold.append(join(box(-3.35, 2.82, 0, 1.4, 0.16, 2.45, r=0.05), box(-3.35, 3.66, 0, 1.4, 0.16, 2.45, r=0.05), box(-3.35, 2.0, 0, 0.35, 0.9, 1.3)))
    way = [V(p.x, p.y) for p in curve([(-4.0, 2.3), (-4.8, 2.6), (-5.25, 3.35)], 4)]
    gold.append(strap(way, [V(way[min(i + 1, 8)].y - way[max(i - 1, 0)].y, way[max(i - 1, 0)].x - way[min(i + 1, 8)].x) for i in range(9)], 0.95, 0.1, 0.1, [(-1, 1), (1, 1)]))
    gold.append(box(-4.0, 2.2, 0, 0.7, 0.18, 1.6))
    put_(join(gold), GOLD, "Chrome")


# ------------------------------------------------------------------ painted sheets and skins
class Skin:
    """asks a surface where it is"""
    def __init__(self, o): self.t = BVHTree.FromPolygons([v.co.copy() for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons])
    def front(self, x, y, z=60, d=(0, 0, -1)):
        p, n, _, _ = self.t.ray_cast(Vector((x, y, z)), Vector(d))
        if p is None: p, n, _, _ = self.t.find_nearest(Vector((x, y, 2)))
        return p, n
def sheet(rows, tones, t=0.3):
    """a sheet through rows of points (seen from outside: rows from the top to the bottom, points from left to right), tones[i][j] = the color between them.
    Gives the closed object and its paint function"""
    a, b = len(rows), len(rows[0])
    N = []
    for i in range(a):
        for j in range(b):
            u = rows[i][min(j + 1, b - 1)] - rows[i][max(j - 1, 0)]; v = rows[max(i - 1, 0)][j] - rows[min(i + 1, a - 1)][j]
            n = u.cross(v); N.append(n.normalized() if n.length > 1e-9 else V(0, 0, 1))
    P = [p for r in rows for p in r]
    Q = [p - n * t for p, n in zip(P, N)]
    k = a * b
    f, col = [], []
    for i in range(a - 1):
        for j in range(b - 1):
            q = (i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1)
            f.append(q); col.append(tones[i][j]); f.append(tuple(x + k for x in reversed(q))); col.append(tones[i][j])
    edge = [(i * b, (i + 1) * b, i, 0) for i in range(a - 1)] + [((i + 1) * b + b - 1, i * b + b - 1, i, b - 2) for i in range(a - 1)] + [(j + 1, j, 0, j) for j in range(b - 1)] + [((a - 1) * b + j, (a - 1) * b + j + 1, a - 2, j) for j in range(b - 1)]
    for x, y, i, j in edge: f.append((x, y, y + k, x + k)); col.append(tones[i][j])
    tree = BVHTree.FromPolygons([p.copy() for p in P + Q], f)
    return mesh(P + Q, f), (lambda p, n: col[tree.find_nearest(p)[2]])
def along(table, u):
    """a soft line through (u, x, y, z ...) lines of a table, value at u"""
    k = 0
    while k < len(table) - 2 and u > table[k + 1][0]: k += 1
    a, b, c, d = table[max(k - 1, 0)], table[k], table[k + 1], table[min(k + 2, len(table) - 1)]
    h = c[0] - b[0]; t = (u - b[0]) / h
    out = []
    for i in range(1, len(b)):
        m0 = (c[i] - a[i]) / (c[0] - a[0]) * h; m1 = (d[i] - b[i]) / (d[0] - b[0]) * h
        out.append((2 * t ** 3 - 3 * t * t + 1) * b[i] + (t ** 3 - 2 * t * t + t) * m0 + (3 * t * t - 2 * t ** 3) * c[i] + (t ** 3 - t * t) * m1)
    return out
def bump(d, s): return math.exp(-(d / s) ** 2)
def soft01(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)


# KING TOOT'S MASK: the gold mask of Tutankhamun
FACE_FRONT = [(11.4, 2.35), (12.3, 2.6), (12.85, 3.0), (13.05, 3.8), (13.2, 4.42), (13.45, 4.72), (13.8, 4.8), (14.2, 4.74), (14.65, 4.8), (15.3, 4.78), (16.0, 4.66), (16.8, 4.55), (17.5, 4.48), (18.2, 4.52), (18.9, 4.5), (19.6, 4.3), (20.4, 3.8)]
FACE_WIDE = [(11.4, 2.0), (12.3, 1.98), (12.85, 1.98), (13.05, 2.02), (13.2, 2.08), (13.45, 2.2), (13.8, 2.36), (14.2, 2.52), (14.65, 2.68), (15.3, 2.86), (16.0, 3.0), (16.8, 3.08), (17.5, 3.1), (18.2, 3.08), (18.9, 3.02), (19.6, 2.9), (20.4, 2.6)]
def faceform(x, y):
    """what the features add to the round head: nose, eyes, lips"""
    ax = abs(x)
    side = soft01(ax / 0.55) # nothing of the sides may leave a fold in the middle
    # nose: a straight narrow bridge, a soft tip, small wings
    ridge = along([(15.25, 0, 0.3), (15.42, 0.05, 0.34), (15.54, 0.5, 0.36), (15.7, 0.98, 0.36), (15.95, 1.14, 0.35), (16.3, 0.98, 0.31), (16.8, 0.68, 0.29), (17.3, 0.4, 0.3), (17.8, 0.18, 0.4), (18.3, 0.05, 0.6), (18.6, 0, 0.8)], min(18.6, max(15.25, y)))
    z = ridge[0] * bump(x, ridge[1])
    z += 0.52 * side * bump(ax - 0.5, 0.19) * bump(y - 15.72, 0.19)
    # the brow bone and the hollow under it, the round lid
    arch = 18.42 - 0.13 * (ax - 1.5) ** 2
    z += 0.12 * bump(y - arch, 0.26) * soft01((ax - 0.4) / 0.7)
    z -= 0.44 * side * bump(ax - 1.45, 0.85) * bump(y - 17.62, 0.52)
    z -= 0.18 * side * bump(ax - 0.62, 0.3) * bump(y - 17.45, 0.5)
    z += 0.27 * side * bump(ax - 1.5, 0.72) * bump(y - 17.5, 0.36)
    # cheeks
    z += 0.14 * side * bump(ax - 1.75, 0.8) * bump(y - 16.35, 0.7)
    z -= 0.08 * side * bump(ax - 1.45, 0.5) * bump(y - 14.85, 0.5)
    # lips: the upper one with a bow, the lower one full, corners a little up
    lo, mid, hi = lips(ax)
    if ax < 1.12:
        k = (1 - (ax / 1.12) ** 2) ** 0.8
        def full(a, b, h): c, r = (a + b) / 2, (b - a) / 2 + 0.03; return h * k * math.exp(-abs((y - c) / (r * 1.12)) ** 3)
        z += full(mid, hi, 0.36) + full(lo, mid, 0.4)
    z -= 0.16 * soft01((1.15 - ax) / 0.4) * bump(y - mid, 0.06)
    z -= 0.09 * side * bump(ax - 1.12, 0.14) * bump(y - mid, 0.14)
    z -= 0.07 * bump(x, 0.13) * bump(y - 15.22, 0.14)
    z -= 0.13 * bump(x, 0.7) * bump(y - 14.02, 0.12)
    z += 0.15 * bump(x, 0.62) * bump(y - 13.66, 0.26)
    return z
def lips(ax):
    """lower edge, line between them, upper edge"""
    t = min(1, ax / 1.08)
    mid = 14.66 + 0.05 * t * t
    return mid - 0.4 * sqrt(max(0, 1 - t ** 2.2)), mid, mid + 0.38 * max(0, 1 - t ** 1.5) + 0.03 * bump(ax - 0.24, 0.16) * (1 - t) - 0.05 * bump(ax, 0.12)
def facemesh():
    ys = []
    y = 11.4
    while y < 20.4:
        ys.append(y)
        y += 0.5 if y < 12.6 else 0.11 if y < 13.3 else 0.17 if y < 13.9 else 0.095 if y < 16.1 else 0.2 if y < 16.9 else 0.14 if y < 18.0 else 0.17 if y < 18.8 else 0.4
    ys.append(20.4)
    # the angles: close together in the middle
    half = [atan2(x, 4.7) for x in (0, 0.08, 0.17, 0.27, 0.38, 0.5, 0.62, 0.76, 0.92, 1.1, 1.3, 1.52, 1.76, 2.02, 2.3, 2.62)] + [radians(a) for a in (34, 40, 47, 55, 64, 74, 88, 104)]
    ts = [-t for t in reversed(half[1:])] + half
    rings = []
    for y in ys:
        f, w = along(FACE_FRONT, y)[0], along(FACE_WIDE, y)[0]
        r = []
        for t in ts:
            a = t
            p = 2.25
            R = (abs(sin(a) / w) ** p + abs(cos(a) / f) ** p) ** (-1 / p)
            x, z = sin(a) * R, cos(a) * R
            r.append(V(x, y, z + faceform(x, y) * soft01((z - 0.6) / 1.6)))
        r += [V(r[-1].x * 0.8, y, -1.6), V(r[0].x * 0.8, y, -1.6)]
        rings.append(r)
    return loft(rings)

CLOTH_FRONT = [(0, 0, 19.8, 4.72), (0.15, 0.95, 19.75, 4.56), (0.3, 1.9, 19.45, 3.95), (0.42, 2.72, 18.85, 2.8), (0.5, 3.12, 18.2, 1.75), (0.62, 3.3, 16.9, 0.95), (0.75, 3.2, 15.4, 0.95), (0.88, 2.85, 13.9, 1.4), (1, 2.4, 12.35, 2.1)]
CLOTH_EDGE = [(0, 0, 22.95, 0.6), (0.15, 1.95, 22.72, 0.6), (0.3, 3.85, 22.2, 0.6), (0.42, 5.25, 21.2, 0.75), (0.5, 5.6, 20.05, 0.65), (0.62, 6.0, 18.2, 0.3), (0.75, 6.6, 16.1, 0.1), (0.88, 7.25, 14.1, 0), (1, 7.85, 12.3, 0)]
CLOTH_BACK = [(0, 0, 19.6, -5.3), (0.15, 1.6, 19.4, -5.25), (0.3, 3.2, 18.8, -5.0), (0.42, 4.4, 17.9, -4.7), (0.5, 4.9, 17.1, -4.5), (0.62, 5.35, 15.8, -4.2), (0.75, 5.5, 14.6, -4.0), (0.88, 5.4, 13.4, -3.9), (1, 5.3, 12.3, -3.8)]
BUST = [(1.7, 2.4, 4.3, -3.2), (1.95, 3.6, 4.85, -3.35), (2.5, 4.75, 5.2, -3.5), (3.4, 5.8, 5.45, -3.65), (4.8, 6.75, 5.55, -3.8), (6.6, 7.4, 5.35, -3.95), (8.4, 7.72, 4.85, -4.05), (10.0, 7.7, 4.15, -4.1), (11.2, 7.3, 3.45, -4.1), (12.0, 6.6, 2.85, -4.0), (12.5, 5.2, 2.2, -3.6), (12.9, 3.0, 1.0, -2.6)]

def stripes(blue, gold, frm, to, start=0):
    """thin painted stripes in a sheet: tones of the rows"""
    return blue if (frm + start) % 2 == 0 else gold

@item("kingtoot", "King Toot's Mask", "Treasures", "Mythic", yaw=14, row=18)
def kingtoot(m):
    AU, AU2, LAPIS, DLAPIS, TURQ, BLACK = (216, 150, 42), (178, 114, 24), (28, 58, 150), (18, 34, 96), (64, 178, 180), (24, 24, 30)
    CARN = m.tone((200, 78, 28), (186, 48, 30))
    # the face with ears and eyes
    face = put(m, facemesh(), AU, "Glossy" if os.environ.get("PLAIN") else "Chrome", crease=70)
    eyes(m, face, LAPIS, BLACK)
    ears = []
    for s in (-1, 1):
        e = [plate(curve([(0.0, -1.45), (0.36, -1.2), (0.42, -0.6), (0.72, 0.05), (0.9, 0.75), (0.72, 1.35), (0.2, 1.55), (-0.25, 1.25), (-0.4, 0.5), (-0.36, -0.3), (-0.32, -1.05)], 4, True), 0.26)]
        e.append(tube([(-0.3, 0.35, 0.16), (-0.12, 1.2, 0.2), (0.3, 1.45, 0.22), (0.72, 1.2, 0.22), (0.84, 0.65, 0.22), (0.62, 0.0, 0.22), (0.36, -0.55, 0.2)], [0.13, 0.16, 0.18, 0.18, 0.17, 0.14, 0.12], 8, soft=4))
        e.append(tube([(0.2, 0.95, 0.12), (0.48, 0.55, 0.16), (0.3, 0.0, 0.18), (0.05, -0.45, 0.16)], [0.1, 0.15, 0.15, 0.1], 8, soft=4))
        e.append(ball(0.04, -1.02, 0.1, 0.66, 0.78, 0.42, n=14)); e.append(ball(-0.3, -0.25, 0.14, 0.36, 0.6, 0.34, n=10))
        e = blob(e, 0.075, 3, 750)
        ears.append(move(e if s > 0 else mirror(e), at(s * 3.32, 16.55, 1.3, ry=s * 24, rz=-s * 6)))
        m.add(move(cylZ(0.04, -1.08, 0.3, 0.24, 0.12, n=10), at(s * 3.32, 16.55, 1.3, ry=s * 24, rz=-s * 6)), DLAPIS, "Smooth", small=True)
    m.add(ears, AU, "Chrome", crease=70)

    # the striped cloth: every stripe starts at the face, goes over the edge and ends at the knot behind
    n = 10 # pairs of stripes on each side
    us = [0] + [(2 * i + 1) / (4 * n + 1) for i in range(2 * n + 1)]
    def line(u, s):
        f, e, b = along(CLOTH_FRONT, u), along(CLOTH_EDGE, u), along(CLOTH_BACK, u)
        g = min(1, u / 0.42)
        mid = [(a + c) / 2 for a, c in zip(f, e)]
        mid[1] += 0.5 * (1 - g); mid[2] += lerp(0.65, 0.85, g)
        k = [0.7 * u, 13.15 - 0.75 * u, -5.55]
        q = curve([V(s * p[0], p[1], p[2]) for p in (f, mid, e, b, k)], 4)
        return q
    rows, tones = [], []
    for i in range(len(us) - 1, 0, -1): rows.append(line(us[i], -1)); tones.append([LAPIS if i % 2 else AU] * 16)
    for i in range(1, len(us)): rows.append(line(us[i], 1)); tones.append([LAPIS if (i + 1) % 2 else AU] * 16)
    tones = [[LAPIS if (abs(i - 2 * n) % 2 == 0) else AU] * 16 for i in range(len(rows) - 1)]
    cloth, paint = sheet([list(r) for r in rows], tones, 0.32)
    m.add(cloth, LAPIS, "Gloss", paint=paint, crease=50)
    # the golden edge over the forehead and beside the face, and below the wings
    way = [along(CLOTH_FRONT, u) for u in [k / 14 for k in range(15)]]
    pts = [V(-a, b, c) for a, b, c in reversed(way[1:])] + [V(a, b, c) for a, b, c in way]
    nrm = [V(p.x * 0.6, 0.5, max(0.8, p.z)) for p in pts]
    m.add(strap([p + q.normalized() * 0.02 + V(0, -0.14 * bump(p.x, 2.6), 0) for p, q in zip(pts, nrm)], nrm, [lerp(0.17, 0.36, bump(p.x, 2.4)) for p in pts], 0.16, 0.25, [(-1, 0.7), (-0.8, 1), (0.8, 1), (1, 0.7)]), AU, "Chrome")

    # the bust
    rings = []
    ys = [1.7, 1.82, 1.95, 2.2, 2.5, 2.9, 3.4, 4.0, 4.8, 5.7, 6.6, 7.5, 8.4, 9.2, 10.0, 10.6, 11.2, 11.6, 12.0, 12.25, 12.5, 12.7, 12.9]
    for y in ys:
        w, f, b = along(BUST, y)
        r = []
        for k in range(44):
            a = 2 * pi * k / 44
            c, t = cos(a), sin(a)
            r.append((math.copysign(abs(c) ** 0.8, c) * w, y, abs(t) ** 0.8 * (f if t > 0 else b)))
        rings.append(r)
    bust = put(m, loft(rings), AU, "Chrome", crease=50)
    skin = Skin(bust)
    # rows of the collar between a small and a wide bow
    OUT = [(0, 0, 1.98), (0.2, 3.05, 2.3), (0.36, 4.95, 3.2), (0.52, 6.25, 4.75), (0.68, 7.05, 6.7), (0.84, 7.36, 8.9), (1, 7.3, 10.7)]
    IN = [(0, 0, 9.35), (0.2, 1.05, 9.4), (0.36, 2.2, 9.55), (0.52, 3.35, 9.85), (0.68, 4.25, 10.3), (0.84, 4.75, 10.9), (1, 4.95, 11.5)]
    def spot(v, q):
        s = 1 if v >= 0 else -1
        a, b = along(IN, abs(v)), along(OUT, abs(v))
        p, nn = skin.front(s * lerp(a[0], b[0], q), lerp(a[1], b[1], q))
        return p, nn
    LINE = AU
    plan = [(0, 0.02, LINE), (0.02, 0.13, CARN), (0.13, 0.15, LINE), (0.15, 0.26, LAPIS), (0.26, 0.28, LINE), (0.28, 0.39, TURQ), (0.39, 0.41, LINE), (0.41, 0.52, LAPIS), (0.52, 0.54, LINE), (0.54, 0.65, CARN), (0.65, 0.67, LINE), (0.67, 0.77, LAPIS), (0.77, 0.79, LINE), (0.79, 0.955, DLAPIS), (0.955, 1.0, LINE)]
    vs = [k / 22 for k in range(-22, 23)]
    grid = []
    for q in [plan[0][0]] + [b for _, b, _ in plan]:
        r = []
        for v in vs:
            p, nn = spot(v, q); r.append(p + nn * 0.16)
        grid.append(r)
    collar, paint = sheet(grid, [[c] * 44 for _, _, c in plan], 0.3)
    m.add(collar, LAPIS, "Gloss", paint=paint, crease=50)
    # drops on the edge
    for when, many in ((m.real("count"), 9), (m.fake("count"), 8)):
        out = []
        for i in range(many):
            v = (i / (many - 1) - 0.5) * 1.36
            p, nn = spot(v, 0.868); c, _ = spot(v, 0.7)
            d = [(0, 0.52), (0.2, 0.2), (0.4, -0.1), (0.38, -0.34), (0.2, -0.5), (0, -0.54), (-0.2, -0.5), (-0.38, -0.34), (-0.4, -0.1), (-0.2, 0.2)]
            out.append(move(plate(d, 0.3, r=0.08, seg=1), frame(p + nn * 0.2, nn, c - p)))
        m.add(join(out), TURQ, "Gloss", when=when)

    # the two flaps of the cloth in front of the shoulders
    for s in (-1, 1):
        rows, tones = [], []
        k = 9
        ts = [0, 0.03]
        for i in range(k): ts += [0.03 + (i + 0.55) / k * 0.93, 0.03 + (i + 1) / k * 0.93]
        ts += [1.0]
        inner = [(0, 2.3, 12.35), (0.5, 2.0, 8.4), (0.85, 1.92, 5.3), (1, 2.35, 4.35)]
        outer = [(0, 6.8, 12.2), (0.25, 5.75, 10.2), (0.5, 5.15, 8.1), (0.85, 4.4, 5.2), (1, 3.75, 4.35)]
        lift = [(0, 0.6), (0.2, 0.58), (0.6, 0.5), (1, 0.42)]
        for t in ts:
            a, b, l = along(inner, t), along(outer, t), along(lift, t)[0]
            cs = (0, 0.09, 0.36, 0.63, 0.91, 1) if s > 0 else (1, 0.91, 0.63, 0.36, 0.09, 0)
            r = []
            for c in cs:
                p, nn = skin.front(s * lerp(a[0], b[0], c), lerp(a[1], b[1], c)); r.append(p + nn * l)
            rows.append(r)
        for i in range(len(ts) - 1): tones.append([AU] * 5 if i % 2 == 0 or i == 0 else [AU, LAPIS, LAPIS, LAPIS, AU])
        flap, paint = sheet(rows, tones, 0.42)
        m.add(flap, LAPIS, "Gloss", paint=paint, crease=50)

    # falcon heads on the shoulders at the ends of the collar
    for s in (-1, 1):
        p, nn = V(s * 7.0, 10.75, 1.0), V(s * 0.9, 0.35, 0.75)
        f = frame(p, nn)
        m.add(move(pillow(0, 0, 0, 2.8, 2.5, 1.3, ex=2.6, ey=2.4, n=20), f), AU, "Chrome")
        m.add(move(join(plate(oval(0.8, 0.62, 16), 0.2), strap([V(-0.75 * s, 0.15, 0), V(-0.2 * s, 0.5, 0), V(0.5 * s, 0.35, 0), V(0.95 * s, -0.1, 0)], [V(0, 0, 1)] * 4, [0.06, 0.12, 0.12, 0.05], 0.1), strap([V(-0.1 * s, -0.25, 0), V(-0.25 * s, -0.7, 0), V(0.2 * s, -0.85, 0)], [V(0, 0, 1)] * 3, [0.14, 0.12, 0.04], 0.1)), f @ at(0, 0, 0.66)), DLAPIS, "Gloss", small=True)

    beard(m, AU)
    serpents(m, AU, AU2, LAPIS, DLAPIS, TURQ, CARN.real)
    back(m, bust, AU, AU2, LAPIS)

    # the black base with the plate
    m.add(box(0, 0.1, 0.4, 11.6, 1.85, 9.6, r=0.25), BLACK, "Gloss")
    m.add(join(box(0, 0.0, 0.4, 12.2, 0.55, 10.2, r=0.18), move(plate(rect(6.6, 1.32, 0.12), 0.3, r=0.06), (0, 1.12, 5.24))), AU, "Chrome")
    m.text(0, 1.13, 5.42, 5.8, 0.95, "KING TOOT", "KING TOTO", color=BLACK)
    weigh(m)

def beard(m, AU):
    """a braid of two colors, a little forward, with a thick end"""
    A, B = (92, 118, 168), (62, 86, 138)
    def shape():
        k, seg = 9, 14
        rings, tones = [], []
        L = [(0, 0.98, 0.72, 13.3, 4.35), (0.3, 0.86, 0.68, 11.3, 4.95), (0.6, 0.78, 0.64, 9.3, 5.5), (0.82, 0.74, 0.62, 7.9, 5.85), (0.92, 0.84, 0.72, 7.2, 6.05), (1, 0.62, 0.55, 6.7, 6.2)]
        return L
    L = shape()
    limb = m.limb("Beard", (0, 13.2, 4.3), "turn x -1.6 6 up")
    for when, turn in ((m.real("seams"), 0), (m.fake("seams"), 6.5)):
        k = 11
        ts = [i / k * 0.88 for i in range(k + 1)] + [0.92, 0.96, 1.0]
        rows = []
        for t in ts:
            w, d, y, z = along(L, t)
            r = []
            for j in range(16):
                a = 2 * pi * j / 16
                x = cos(a)
                r.append(V(x * w, y + (0.34 * (1 - abs(x)) - 0.17 if 0 < t < 0.9 else 0) * -1, z + sin(a) * d))
            rows.append(r)
        o = loft(rows)
        o = move(o, at(0, 13.3, 4.3) @ rot(z=turn) @ at(0, -13.3, -4.3))
        inv = (at(0, 13.3, 4.3) @ rot(z=turn) @ at(0, -13.3, -4.3)).inverted()
        def tone(p, n, inv=inv):
            q = inv @ p
            y = q.y + 0.34 * (1 - min(1, abs(q.x) / 0.8)) - 0.17
            i = 0
            while i < len(ts) - 1 and along(L, ts[i + 1])[2] > y + 0.0: i += 1
            return A if i % 2 == 0 or i >= k else B
        m.add(o, A, "Gloss", limb=limb, when=when, paint=tone, crease=50)
        end = move(lathe([(0.9, -0.16), (1.02, -0.1), (1.02, 0.14), (0.9, 0.2)], 24, close=True), at(0, 13.12, 4.42, rx=-14))
        m.add(move(end, at(0, 13.3, 4.3) @ rot(z=turn) @ at(0, -13.3, -4.3)), AU, "Chrome", limb=limb, when=when)

def serpents(m, AU, AU2, LAPIS, DLAPIS, TURQ, CARN):
    # the cobra on the right, it sways a little
    c = m.limb("Cobra", (0.72, 19.7, 4.8), "turn z 2.5 5")
    X = 0.72
    spine = [(19.3, 4.95, 0.46, 0.3), (19.8, 5.3, 0.55, 0.34), (20.5, 5.65, 0.78, 0.38), (21.25, 5.92, 1.03, 0.42), (21.95, 6.05, 1.04, 0.42), (22.45, 6.15, 0.62, 0.4), (22.85, 6.3, 0.4, 0.38)]
    m.add(loft([[(X + cos(2 * pi * k / 16) * w, y, z + sin(2 * pi * k / 16) * d) for k in range(16)] for y, z, w, d in [along([(i, *q) for i, q in enumerate(spine)], j / 3) for j in range(19)]]), AU, "Chrome", limb=c)
    def front(t, dx=0): # a point on the front of the hood
        y, z, w, d = along([(i, *q) for i, q in enumerate(spine)], t); return V(X + dx * w, y, z + d * sqrt(max(0, 1 - dx * dx)))
    m.add(strap([front(t) for t in (0.2, 1, 2, 3, 4, 4.8)], [V(0, 0.3, 1)] * 6, [0.16, 0.18, 0.2, 0.2, 0.18, 0.12], 0.1, 0.1, [(-1, 0.8), (1, 0.8)]), DLAPIS, "Gloss", limb=c)
    for col, a, b in ((TURQ, 0.35, 1.35), (CARN, 1.55, 2.7)):
        m.add(join([strap([front(lerp(a, b, k / 3), s * 0.62) for k in range(4)], [V(s * 0.6, 0.2, 1)] * 4, [0.15, 0.17, 0.18, 0.18], 0.1, 0.12, [(-1, 0.8), (1, 0.8)]) for s in (-1, 1)]), col, "Gloss", limb=c, small=True)
    m.add(blob([ball(X, 23.0, 6.55, 1.0, 0.72, 1.3, n=16), ball(X, 22.92, 7.1, 0.74, 0.48, 0.8, n=14)], 0.08, 3, 420), LAPIS, "Gloss", limb=c)
    m.add(join([ball(X + s * 0.42, 23.14, 6.85, 0.3, n=9) for s in (-1, 1)]), (236, 190, 60), "Glossy", limb=c, small=True)
    # its body lies in a loop on the cloth
    m.add(tube([(X + 0.1, 19.75, 4.85), (X + 0.75, 20.3, 4.75), (X + 1.35, 20.95, 4.2), (X + 1.1, 21.55, 3.7), (X + 0.4, 21.5, 3.85), (X - 0.2, 21.9, 3.3), (X - 0.35, 22.5, 2.55)], [0.26, 0.28, 0.28, 0.27, 0.25, 0.22, 0.12], 9, soft=4), AU, "Chrome")
    # the vulture on the left
    X = -0.92
    v = [tube([(X, 19.3, 4.85), (X - 0.02, 20.0, 5.3), (X - 0.02, 20.7, 5.42), (X, 21.3, 5.42), (X, 21.7, 5.7)], [0.6, 0.55, 0.45, 0.42, 0.45], 12, soft=4), ball(X, 22.0, 5.85, 1.2, 1.2, 1.5, n=16)]
    m.add(blob(v, 0.1, 4, 700), AU, "Chrome")
    m.add(tube([(X, 21.95, 6.25), (X, 21.95, 6.85), (X, 21.65, 7.35), (X, 21.15, 7.45)], [0.42, 0.36, 0.25, 0.06], 10, soft=4), (84, 100, 134), "Gloss")
    m.add(join([ball(X + s * 0.52, 22.22, 6.2, 0.3, n=9) for s in (-1, 1)]), DLAPIS, "Glossy", small=True)
    m.add(join([strap([V(X - 0.5, y, 5.38 + z), V(X, y - 0.12, 5.86 + z), V(X + 0.5, y, 5.38 + z)], [V(-0.7, 0, 0.8), V(0, 0, 1), V(0.7, 0, 0.8)], 0.07, 0.07, 0.1) for y, z in ((19.75, -0.02), (20.2, 0.05), (20.65, 0.02))]), AU2, "Chrome", small=True)

def back(m, bust, AU, AU2, LAPIS):
    # the tail of the cloth with rings, and columns of our own signs
    r, tones = [], []
    k = 13
    q = curve([(0, 13.2, -5.5), (0, 11.5, -5.35), (0, 8.5, -5.0), (0, 5.6, -4.7), (0, 4.2, -4.45)], 1)
    ts = [i / k for i in range(k + 1)]
    path = curve([(0, 13.3, -5.45), (0, 10.5, -5.2), (0, 7.4, -4.9), (0, 4.1, -4.6)], 8)
    pts = []
    for i in range(k + 1):
        f = i / k * (len(path) - 1); a = int(min(f, len(path) - 2)); pts.append(path[a].lerp(path[a + 1], f - a))
    rings = [[p + V(cos(2 * pi * j / 14) * w, 0, sin(2 * pi * j / 14) * w * 0.9) for j in range(14)] for p, w in zip(pts, [0.85] + [0.98] * (k - 1) + [0.55])]
    ys = [p.y for p in pts]
    def tone(p, n):
        i = sum(1 for y in ys if y > p.y)
        return AU if i % 2 else LAPIS
    m.add(loft(rings), AU, "Gloss", paint=tone, crease=50)
    m.add(move(lathe([(0.7, -0.3), (1.2, -0.26), (1.3, 0), (1.2, 0.3), (0.7, 0.35)], 24, close=True), (0, 13.0, -5.45)), AU2, "Chrome")
    skin = Skin(bust)
    def glyph(i):
        if i == 0: return [plate(circle(0.8, 16), 0.2, holes=[circle(0.36, 10)])] # sun
        if i == 1: return [strap([V(x, 0.14 * (1 if j % 2 else -1), 0) for j, x in enumerate((-0.5, -0.3, -0.1, 0.1, 0.3, 0.5))], [V(0, 0, 1)] * 6, 0.09, 0.1, 0.1, [(-1, 1), (1, 1)])] # water
        if i == 2: return [plate([(-0.45, -0.32), (0.45, -0.32), (0, 0.42)], 0.2)] # hill
        if i == 3: return [plate(oval(1.0, 0.5, 16), 0.2, holes=[circle(0.26, 8)])] # eye
        if i == 4: return [plate([(-0.42, -0.35), (0.42, -0.35), (0.42, -0.12), (0.14, -0.12), (0.14, 0.12), (-0.14, 0.12), (-0.14, 0.36), (-0.42, 0.36)], 0.2)] # stairs
        return [plate(circle(0.9, 14, 0, -0.2, 0, 180), 0.2)] # loaf
    signs, lines = [], []
    for s in (-1, 1):
        for c, x in enumerate((1.95, 3.35, 4.75)):
            for j in range(6 if c < 2 else 5):
                y = 10.9 - j * 1.35
                p, nn = skin.front(s * x, y, -60, (0, 0, 1))
                g = join(glyph((j * 2 + c * 3 + (1 if s > 0 else 0)) % 6))
                signs.append(move(g, frame(p + nn * 0.05, nn)))
        for x in (1.25, 2.65, 4.05, 5.45):
            q = [skin.front(s * x, y, -60, (0, 0, 1)) for y in (11.6, 9.8, 8.0, 6.2, 4.6, 3.4)]
            lines.append(strap([p for p, _ in q], [nn for _, nn in q], 0.07, 0.1, 0.1))
    m.add(join(signs), AU2, "Chrome", small=True)
    m.add(join(lines), AU2, "Chrome", small=True)


def eyes(m, face, LAPIS, BLACK):
    k = 14
    for a, b in ((0, 1), (1, 2)): # the lips in a deeper gold
        q = [(-1.08 + 2.16 * i / (2 * k)) for i in range(2 * k + 1)]
        edge = [(x, lips(abs(x))[b] - (0.012 if b == 1 else 0)) for x in q] + [(x, lips(abs(x))[a] + (0.012 if a == 1 else 0)) for x in reversed(q[1:-1])]
        m.add(patch(face, move(plate(edge, 6), (0, 0, 4)), 0.035), (212, 146, 38), "Chrome", crease=70)
    for s in (-1, 1):
        def side(q): return [(s * x, y) for x, y in q]
        almond = [(p.x, p.y) for p in curve([(0.72, 17.34), (1.05, 17.62), (1.55, 17.76), (2.05, 17.62), (2.42, 17.4), (2.0, 17.25), (1.5, 17.18), (1.05, 17.21)], 5, True)]
        rim = [(p.x, p.y) for p in curve([(0.52, 17.3), (0.98, 17.76), (1.55, 17.94), (2.12, 17.78), (2.5, 17.54), (2.95, 17.32)], 5)] + [(2.98, 17.14)] + [(p.x, p.y) for p in curve([(2.5, 17.24), (2.0, 17.1), (1.5, 17.03), (1.0, 17.07), (0.52, 17.2)], 5)]
        brow = [(p.x, p.y) for p in curve([(0.42, 18.5), (0.9, 18.74), (1.55, 18.84), (2.2, 18.62), (2.75, 18.12)], 5)] + [(2.86, 17.98)] + [(p.x, p.y) for p in curve([(2.62, 17.98), (2.15, 18.4), (1.55, 18.58), (0.95, 18.5), (0.5, 18.34)], 5)]
        m.add(patch(face, move(plate(side(rim), 6), (0, 0, 4)), 0.06), LAPIS, "Glossy")
        m.add(patch(face, move(plate(side(brow), 6), (0, 0, 4)), 0.08), LAPIS, "Glossy")
        m.add(patch(face, move(plate(side(almond), 6), (0, 0, 4)), 0.1), (238, 232, 220), "Glossy")
        m.add(patch(face, common(move(plate(side([(x, lerp(y, 17.46, 0.07)) for x, y in almond]), 6), (0, 0, 4)), move(plate(circle(0.78, 24, s * 1.52, 17.48), 5), (0, 0, 4))), 0.14), BLACK, "Glossy")
        m.add(patch(face, move(plate(circle(0.2, 10, s * 1.52 - 0.14, 17.61), 6), (0, 0, 4)), 0.18), (238, 232, 220), "Glossy", small=True)
