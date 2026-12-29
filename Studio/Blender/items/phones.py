"""Phones. Photos: References/Item Photos/<Name>"""
from rof import *

RED, DARKRED, STEEL, INK, CREAM = (176, 20, 26), (128, 14, 20), (142, 147, 156), (20, 21, 26), (232, 226, 206)

# DIALTONE 500: the desk phone of the 1950s with a dial and a curly cord
@item("dialtone500", "Dialtone 500", "Phones", "Rare", yaw=22)
def dialtone(m):
    # the housing: its side view with a thickness, then narrower towards the top and slightly hollow in the slope
    side = curve([(7.0, 0), (7.3, 1.0), (6.7, 1.9)], 5) + [(-1.6, 7.7)] + curve([(-2.4, 8.2), (-3.4, 8.3), (-4.6, 8.0)], 4) + curve([(-5.6, 7.0), (-6.4, 4), (-6.9, 0)], 5)
    body = move(plate([(-z, y) for z, y in side], 12.6, r=0.9, seg=4), rot(y=90))
    body = warp(body, lambda p: V(p.x * lerp(1.0, 0.74, max(0, p.y / 8.3)), p.y, p.z))
    m.add(body, RED, "Paint")
    m.add(box(0, 0, 0.1, 11.8, 0.5, 13.0, r=0.2), INK, "Smooth")
    # everything of the dial is drawn upright and then laid on the slope
    lay = at(0, 4.95, 2.75, rx=-55)
    m.add(move(plate(circle(9.7, 56), 0.7, r=0.25), lay @ at(z=-0.05)), DARKRED, "Gloss")
    m.add(move(cylZ(0, 0, 0.3, 7.0, 0.16), lay), INK, "Flat")
    ring = [move(letters(str((i + 1) % 10), 0.95, 0.14), at(cos(radians(62 + 27 * i)) * 4.18, sin(radians(62 + 27 * i)) * 4.18, 0.27)) for i in range(10)]
    m.add(move(join(ring), lay), (236, 232, 224), "Flat")
    dial = m.limb("Dial", (lay @ V(0, 0, 0))[:], "turn z -54 7 pulse", turn=rot(x=-55))
    for when, n in ((m.real("count"), 10), (m.fake("count"), 9)):
        holes = [circle(1.08, 20, cos(radians(62 + 27 * i)) * 2.62, sin(radians(62 + 27 * i)) * 2.62) for i in range(n)]
        m.add(move(plate(circle(7.1, 56), 0.34, r=0.05, holes=holes), lay @ at(z=0.66)), (200, 40, 44), "Gloss", limb=dial, when=when)
    m.add(move(cylZ(0, 0, 0.55, 3.3, 0.9, r=0.2), lay), STEEL, "Chrome", limb=dial)
    m.add(move(cylZ(0, 0, 0.62, 2.9, 0.9), lay), m.tone(CREAM, (232, 214, 130)), "Flat", limb=dial)
    word = lay @ at(0, 0.28, 1.12)
    m.text(*word.translation, 2.5, 0.7, "DIALTONE", "DAILTONE", color=INK, turn=rot(x=-55), limb=dial)
    m.add(move(join(box(0, -0.85, 1.08, 1.7, 0.1, 0.03), box(0, -0.55, 1.08, 1.7, 0.1, 0.03)), lay), (120, 118, 112), "Flat", limb=dial, small=True)
    # the metal hook that stops the finger, at the 0
    def stop(a): return move(plate(curve([(-0.2, -0.32), (1.5, -0.42), (1.75, 0), (1.5, 0.42), (0.5, 0.2), (-0.2, 0.75), (-0.55, 0.3)], 4, True), 0.18, r=0.06), lay @ rot(z=a) @ at(2.75, 0, 1.0))
    m.add(stop(-32), STEEL, "Chrome", when=m.real("seams"))
    m.add(stop(-72), STEEL, "Chrome", when=m.fake("seams"))
    # the cradle: two forks the handset lies in
    for s in (-1, 1):
        m.add(move(plate(curve([(-1.6, -1.4), (-1.75, 0.6), (-1.2, 1.7), (-0.75, 0.9), (0, 0.55), (0.75, 0.9), (1.2, 1.7), (1.75, 0.6), (1.6, -1.4)], 4) , 0.95, r=0.2), at(s * 2.55, 8.6, -3.2, ry=90)), RED, "Paint")
    # the handset: a bent grip with two round caps, all in one body
    hand = m.limb("Handset", (0, 9.4, -3.2), "turn z 1.6 5 shake; slide y 0.12 5 shake")
    line = [(-6.3, 9.5), (-5.2, 10.8), (-2.8, 11.35), (0, 11.5), (2.8, 11.35), (5.2, 10.8), (6.3, 9.5)]
    grip = [(1.1, 0.8), (1.45, 1.15), (1.12, 0.8), (1.05, 0.72), (1.12, 0.8), (1.45, 1.15), (1.1, 0.8)]
    rings = [[(x + (0.5 * (1 if x > 0 else -1) * -cos(2 * pi * k / 8) * h if abs(x) > 5.5 else 0), y + cos(2 * pi * k / 8) * h, -3.2 + sin(2 * pi * k / 8) * w * 1.25) for k in range(8)] for (x, y), (w, h) in zip(line, grip)]
    m.add(cage(rings, 2), RED, "Paint", limb=hand)
    for s in (-1, 1):
        cap = lathe([(0, 0), (1.55, 0), (1.95, 0.25), (2.0, 0.9), (1.75, 1.7), (1.2, 2.4), (0, 2.6)], 36)
        m.add(move(cap, at(s * 5.55, 8.35, -3.2, rz=s * 9)), RED, "Paint", limb=hand)
        m.add(move(lathe([(0, 0), (1.5, 0), (1.62, 0.12), (1.62, 0.3), (0, 0.3)], 36), at(s * 5.55, 8.18, -3.2, rz=s * 9)), DARKRED, "Gloss", limb=hand)
    # the cord: straight out of the phone, curly in a bow, up to the handset
    way = curve([(-5.4, 1.1, -2.2), (-7.6, 0.75, -1.2), (-9.3, 0.8, 1.2), (-10.2, 1.0, 0.2), (-9.9, 3.6, -1.6), (-8.6, 6.6, -2.9), (-6.6, 8.3, -3.2)], 40)
    n, pts = len(way), []
    for i, p in enumerate(way):
        t = (way[min(i + 1, n - 1)] - way[max(i - 1, 0)]).normalized()
        u = t.cross(V(0.3, 0.2, 1)).normalized(); w = t.cross(u)
        k = min(1, i / 14, (n - 1 - i) / 10) * 0.52
        a = 2 * pi * i / 8.5
        pts.append(p + (u * cos(a) + w * sin(a)) * k)
    m.add(tube(pts, 0.2, 7), DARKRED, "Smooth")
    m.add(move(cyl(0, 0, 0, 0.7, 0.9), at(-6.35, 7.9, -3.2, rz=20)), INK, "Smooth", limb=hand)
    # behind: the plate with the number, and four rubber feet
    m.add(box(0, 1.2, -6.75, 4.6, 1.5, 0.5, r=0.1), INK, "Smooth")
    m.text(0, 1.95, -7.05, 3.9, 0.9, "MODEL 500", color=(236, 232, 224), turn=rot(y=180))


# ------------------------------------------------------------------ tools for bent phones
def drape(o, F, lift=0.0, step=(1.1, 2.2), side=1):
    """lays a flat thing (drawn in x, y, front face towards +z, its back at z = 0) on a bent surface. F(x, y) -> z of the surface. side = -1: on the back, seen from behind. step = how fine it is cut in x and y, None = not at all"""
    o = bake(o)
    bm = bmesh.new(); bm.from_mesh(o.data)
    lo, hi = size(o)
    for k in (0, 1) if step else ():
        n = V(1, 0, 0) if k == 0 else V(0, 1, 0)
        c = math.ceil(lo[k] / step[k]) * step[k]
        while c < hi[k]:
            if c - lo[k] > 0.05 and hi[k] - c > 0.05:
                bmesh.ops.bisect_plane(bm, geom=list(bm.verts) + list(bm.edges) + list(bm.faces), dist=1e-5, plane_co=n * c, plane_no=n)
            c += step[k]
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    for v in bm.verts:
        x, y, z = v.co
        if side < 0: x = -x
        e = 0.02
        gx, gy = (F(x + e, y) - F(x - e, y)) / (2 * e), (F(x, y + e) - F(x, y - e)) / (2 * e)
        gx, gy = max(-3, min(3, gx)), max(-3, min(3, gy))
        nn = V(-gx, -gy, 1).normalized() * (z + lift)
        v.co = V(x + nn.x, y + nn.y, F(x, y) + nn.z)
        if side < 0: v.co.z = -v.co.z
    r = _from(bm)
    if "letters" in o: r["letters"] = 1
    bpy.data.objects.remove(o, do_unlink=True)
    return r
def _from(bm):
    me = bpy.data.meshes.new("part")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("part", me)
    bpy.context.scene.collection.objects.link(o)
    return o
def slab(outline, h, r=0, seg=2, holes=()): return move(plate(outline, h, r, seg, holes), (0, 0, h / 2)) # a plate whose back lies at z = 0
PIXELS = {"0": "757", "1": "262", "3": "737"}
DOTS = {"0": ("###", "#.#", "#.#", "#.#", "###"), "1": (".#.", "##.", ".#.", ".#.", "###"), "2": ("###", "..#", "###", "#..", "###"), "3": ("###", "..#", "###", "..#", "###"), "5": ("###", "#..", "###", "..#", "###"),
        "8": ("###", "#.#", "###", "#.#", "###"), "7": ("###", "..#", "..#", ".#.", ".#."), ":": ("...", ".#.", "...", ".#.", "...")}
def dots(words, x, y, px, h=0.06):
    """little numbers out of square dots, x, y = the lower left corner"""
    out = []
    for i, c in enumerate(words):
        for r, line in enumerate(DOTS[c]):
            s = 0
            while s < 3: # neighbours in a line are one box
                e = s
                while e < 3 and line[e] == "#": e += 1
                if e > s: out.append(box(x + (i * 4 + (s + e) / 2) * px, y + (4 - r) * px, h / 2, (e - s) * px, px * 0.95, h)) # never whole faces on each other: the export would turn the shape inside out
                s = max(e, s + 1)
    return join(out)

NAVY, SILVER, PIXEL = (44, 55, 84), (174, 180, 190), (38, 44, 36)

# NOKIO 3310: the phone of the year 2000 that never breaks, with the worm game
@item("nokio3310", "Nokio 3310", "Phones", "Common", yaw=20, row=15)
def nokio(m):
    H, kx, ky, E = 21.0, 0.0204, 0.01921, 3.6
    def P(x, y): return ((x - 230) * kx, (1095 - y) * ky)                      # a point of the photo
    def both_sides(pts): return [P(x, y) for x, y in pts] + [P(460 - x, y) for x, y in reversed(pts[1:-1])]
    def ends(y, r): # 0 at the very end, 1 as soon as the round edge is over
        d = min(y, H - y)
        return 1 if d >= r else sqrt(max(0, 1 - ((r - d) / r) ** 2))
    def hw(y): return (231 - 1.39e-4 * (1095 - y / ky - 520) ** 2) * kx - 1.25 * (1 - ends(y, 1.25))
    def hd(y): return 2.25 - 0.45 * ((y - 11) / 10) ** 2 - 0.55 * (1 - ends(y, 0.7))
    def F(x, y): y = max(0.02, min(H - 0.02, y)); return hd(y) * max(0, 1 - min(1, abs(x) / hw(y)) ** E) ** (1 / E)
    def ring(y, more=0, n=44):
        c = lambda v: math.copysign(abs(v) ** (2 / E), v)
        return [((hw(y) + more) * c(cos(2 * pi * k / n)), y, (hd(y) + more) * c(sin(2 * pi * k / n))) for k in range(n)]
    ys = [0, 0.08, 0.25, 0.5, 0.85, 1.25] + [lerp(1.25, H - 1.25, k / 15) for k in range(1, 15)] + [H - 1.25, H - 0.85, H - 0.5, H - 0.25, H - 0.08, H]
    m.add(loft([ring(y) for y in ys]), NAVY, "Paint")
    # the seam around the side and the light gray clips on it
    band = [(q[0], q[1]) for q in [((hw(y) + 0.04), y) for y in ys] + [(-(hw(y) + 0.04), y) for y in reversed(ys)]]
    band = [(x, max(0.06, min(H + 0.04, y + (0.04 if y > H - 0.3 else 0)))) for x, y in band]
    m.add(move(plate(band, 0.14), (0, 0, 0.35)), INK, "Smooth")
    clip = curve([(0, 1.9), (0.62, 1.0), (0.72, 0), (0.45, -1.3), (0, -1.9), (-0.45, -1.3), (-0.72, 0), (-0.62, 1.0)], 4, True)
    for s in (-1, 1):
        m.add(move(plate(clip, 0.7, r=0.12), at(s * (hw(7.6) - 0.22), 7.6, 0.35, ry=90)), SILVER, "Gloss")
        m.add(move(plate(oval(0.5, 1.5, 20, e=3), 0.7), at(s * (hw(7.9) - 0.17), 7.9, 0.35, ry=90)), INK, "Smooth", small=True)
    # the silver frame: a thin band that ends in a thick U
    outer = curve(both_sides([(230, 10), (320, 12), (385, 24), (412, 70), (428, 190), (441, 310), (443, 430), (434, 515), (405, 595), (350, 662), (290, 705), (230, 718)]), 3, True)
    inner = curve(both_sides([(230, 34), (310, 36), (362, 46), (386, 90), (402, 200), (414, 310), (410, 400), (390, 490), (356, 545), (300, 578), (230, 588)]), 3, True)
    m.add(drape(slab(outer, 0.26, 0.1, holes=[inner]), F, -0.02), SILVER, "Gloss")
    # the window with the screen
    win = curve(both_sides([(230, 268), (330, 270), (398, 276), (406, 330), (402, 420), (384, 500), (360, 538), (300, 552), (230, 556)]), 2, True)
    m.add(drape(slab(win, 0.16, 0.05), F, -0.02), (22, 28, 46), "Gloss")
    scr = curve(both_sides([(230, 294), (330, 296), (382, 300), (391, 312), (392, 400), (384, 500), (376, 518), (330, 524), (230, 527)]), 2, True)
    m.add(drape(slab(scr, 0.12, 0.03, 1), F, 0.08), m.tone((132, 152, 112), (154, 160, 92)), "Flat")
    def lcd(o): return drape(scale(o, 1, 1, 1.5), F, 0.18)
    X0, Y0, C = -2.66, P(0, 512)[1], 0.38 # the field of the worm: 14 x 7 fields
    fw, fh = 14 * C, 7 * C
    W, T, B = fw / 2 + 0.1, Y0 + fh + 0.12, Y0 - 0.02
    frame = [box(-W + W / 7 * (i + 0.5), y - 0.055, 0.03, W / 7 - 0.03, 0.11, 0.06) for i in range(14) for y in (B, T, T + 0.22)] + [box(x, lerp(B, T, i / 7) + 0.07, 0.03, 0.11, (T - B) / 7 - 0.03, 0.06) for i in range(7) for x in (-W, W)]
    m.add(lcd(join(*frame, dots("0310", -2.75, Y0 + fh + 0.6, 0.13), dots("17:28", 0.35 - 0.0, Y0 + fh + 0.6, 0.13))), PIXEL, "Flat")
    def cell(i, j, k=0.33): return box(X0 + (i + 0.5) * C, Y0 + 0.05 + (j + 0.5) * C - k / 2, 0.03, k, k, 0.06)
    loop = [(i, 1) for i in range(2, 10)] + [(10, j) for j in range(1, 5)] + [(i, 5) for i in range(10, 2, -1)] + [(2, j) for j in range(5, 1, -1)]
    n = len(loop)
    for f in range(8):
        L = m.limb("Worm%d" % (f + 1), (0, 12, 2), "frame %d 8 2.8" % (f + 1))
        head = f * n // 8 + 8
        m.add(lcd(join([cell(*loop[(head - q) % n], 0.42 if q == 0 else 0.33) for q in range(9)])), PIXEL, "Flat", limb=L)
    food = m.limb("Food", (0, 12, 2), "glow 1.6 1.4")
    fx, fy = X0 + 6.5 * C, Y0 + 0.05 + 3.5 * C
    m.add(lcd(join(box(fx, fy - 0.36, 0.03, 0.24, 0.24, 0.06), box(fx, fy + 0.12, 0.03, 0.24, 0.24, 0.06), box(fx - 0.24, fy - 0.12, 0.03, 0.24, 0.24, 0.06), box(fx + 0.24, fy - 0.12, 0.03, 0.24, 0.24, 0.06))), PIXEL, "Flat", limb=food)
    # earpiece and name plate
    m.add(drape(slab(rect(0.62, 3.1, 0.3, cy=P(0, 121)[1]), 0.12, 0.04), F, -0.02), (78, 92, 128), "Paint")
    for when, k in ((m.real("count"), 5), (m.fake("count"), 4)):
        m.add(join([drape(slab(oval(1.05, 0.36, 14, 0, P(0, 121)[1] + (i - (k - 1) / 2) * 2.3 / (k - 1)), 0.08, 0.02), F, 0.09, None) for i in range(k)]), INK, "Smooth", when=when)
    m.add(drape(slab(rect(3.3, 0.82, 0.1, 2, cy=P(0, 238)[1]), 0.14, 0.04), F, -0.02), INK, "Smooth")
    m.text(0, P(0, 238)[1], F(0, P(0, 238)[1]) + 0.17, 3.0, 0.86, "NOKIO", "NOIKO", color=(232, 234, 238))
    # the three keys in the U
    dark = lambda pts, more: [((x - sum(p[0] for p in pts) / len(pts)) * more + sum(p[0] for p in pts) / len(pts), (y - sum(p[1] for p in pts) / len(pts)) * more + sum(p[1] for p in pts) / len(pts)) for x, y in pts]
    lens = curve([P(*p) for p in [(136, 594), (175, 582), (230, 577), (285, 582), (324, 594), (300, 615), (265, 627), (230, 630), (195, 627), (160, 615)]], 4, True)
    ckey = curve([P(*p) for p in [(62, 612), (98, 600), (126, 618), (156, 640), (146, 662), (124, 690), (92, 664)]], 4, True)
    arrows = curve([P(*p) for p in [(256, 656), (296, 640), (340, 612), (380, 582), (396, 584), (404, 606), (380, 648), (340, 686), (300, 706), (268, 716)]], 4, True)
    m.add(join([drape(slab(dark(q, 1 + 0.16 / max(1, s)), 0.05), F, 0.225, None) for q, s in ((lens, 2.0), (ckey, 1.0), (arrows, 1.6))]), INK, "Smooth")
    m.add(join([drape(slab(q, 0.34, 0.12, 2), F, 0.24, (1.1, 1.1)) for q in (lens, ckey, arrows)]), (206, 210, 216), "Gloss")
    line = m.limb("Line", (0, P(0, 600)[1], 2), "glow 0.55 3")
    m.add(drape(slab(curve([P(*p) for p in [(188, 596), (230, 600), (272, 596), (273, 604), (230, 609), (187, 604)]], 3, True), 0.06), F, 0.56), (40, 160, 214), "Gloss", limb=line)
    chevron = lambda x, y, a: move(plate([(-0.24, -0.1), (0, 0.14), (0.24, -0.1), (0.24, 0.06), (0, 0.32), (-0.24, 0.06)], 0.05), at(*P(x, y), 0.025, rz=a))
    cc = move(plate(circle(0.62, 20, a0=50, a1=310) + circle(0.36, 20, a0=310, a1=50), 0.05), at(*P(108, 641), 0.025, rz=-15))
    m.add(drape(join(chevron(364, 618, -42), chevron(296, 680, 150), cc), F, 0.57), INK, "Flat")
    # twelve oval keys
    marks = "123456789*0#"
    abc = ["", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz", "", "", ""]
    push = {"2": 0.0, "6": 0.75, "8": 0.5, "4": 0.25}
    def keys(ids, frown=False):
        rims, tops, words, tiny = [], [], [], []
        for i in ids:
            c, r = i % 3, i // 3
            x, y = (c - 1) * 2.72, P(0, 742 + 82 * r)[1]
            if c != 1: tilt = 14 * (1 if c == 2 else -1)
            else: tilt, y = 0, y - 0.46
            if frown: tilt = -tilt
            place = at(x, y, 0, rz=tilt)
            rims.append(drape(move(slab(oval(2.4, 1.44, 24, e=2.3), 0.07), place), F, -0.02, None))
            tops.append(drape(move(slab(oval(2.18, 1.22, 24, e=2.3), 0.42, 0.16, 2), place), F, -0.02, None))
            t = marks[i]
            dx = 0 if not abc[i] else 0.58 if c == 2 else -0.55
            up = 0.1 * (c - 1)
            words.append(drape(move(letters(t, 0.8 if t != "*" else 1.2, 0.05), at(x + dx, y + up, 0)), F, 0.4, None))
            if abc[i]: tiny.append(drape(move(letters(abc[i], 0.36, 0.05), at(x + (-0.35 if c == 2 else 0.4), y - 0.06, 0)), F, 0.4, None))
        return join(rims), join(tops), join(words), join(tiny) if tiny else None
    def put(ids, limb=None, when=None, frown=False):
        rims, tops, words, tiny = keys(ids, frown)
        m.add(rims, INK, "Smooth", when=when)
        m.add(tops, (206, 210, 216), "Gloss", limb=limb, when=when)
        m.add(words, INK, "Flat", limb=limb, when=when)
        if tiny: m.add(tiny, INK, "Flat", limb=limb, small=True, when=when)
    put([0, 2, 4, 6, 8])
    for i in (1, 3, 5, 7): put([i], m.limb("Key" + marks[i], (0, 6, 2), "slide z -0.14 2.8 pulse %.2f" % push[marks[i]]))
    put([9, 10, 11], when=m.real("seams"))
    put([9, 10, 11], when=m.fake("seams"), frown=True)
    # behind: battery cover, black plate, silver catch. On top the power key
    cover = curve([(0, 16.6), (2.6, 16.2), (3.7, 14.6), (4.05, 11), (3.8, 6), (3.3, 2.4), (2.2, 1.5), (0, 1.3), (-2.2, 1.5), (-3.3, 2.4), (-3.8, 6), (-4.05, 11), (-3.7, 14.6), (-2.6, 16.2)], 3, True)
    m.add(drape(slab(cover, 0.34, 0.2, 3), F, -0.04, side=-1), (52, 64, 96), "Paint")
    m.add(drape(slab(rect(4.4, 1.5, 0.35, cy=18.0), 0.2, 0.06), F, -0.02, side=-1), INK, "Gloss")
    m.text(0, 18.0, -F(0, 18.0) - 0.24, 3.6, 1.1, "3310", color=(232, 234, 238), turn=rot(y=180))
    m.add(drape(slab(rect(3.4, 0.75, 0.36, cy=2.35), 0.2, 0.08), F, 0.3, side=-1), SILVER, "Gloss")
    m.add(move(plate(oval(3.4, 1.0, 28, e=2.6), 0.3, r=0.1), at(0, H, 0.35, rx=90)), INK, "Smooth")


SEGMENTS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "gfabcd"}
def seven(words, h, step, depth, lean=0.12):
    """red numbers of a lamp display out of seven bars each, middle at 0, 0, back at z = 0"""
    w, t = h * 0.46, h * 0.13
    bars = {"a": (0, h / 2, w, 0), "d": (0, -h / 2, w, 0), "g": (0, 0, w, 0), "b": (w / 2, h / 4, h / 2, 1), "c": (w / 2, -h / 4, h / 2, 1), "f": (-w / 2, h / 4, h / 2, 1), "e": (-w / 2, -h / 4, h / 2, 1)}
    out = []
    for i, c in enumerate(words):
        for q in SEGMENTS[c]:
            x, y, l, tall = bars[q]
            l -= t * 0.5
            pts = [(-l / 2, 0), (-l / 2 + t / 2, -t / 2), (l / 2 - t / 2, -t / 2), (l / 2, 0), (l / 2 - t / 2, t / 2), (-l / 2 + t / 2, t / 2)]
            out.append(move(slab(pts, depth), at((i - (len(words) - 1) / 2) * step + x + y * lean, y, 0, rz=90 - degrees(lean) if tall else 0)))
    return join(out)

# BRICKOLA 8000: the first mobile phone one could buy, as big as a brick
@item("brickola", "Brickola 8000", "Phones", "Epic", yaw=28, row=17)
def brickola(m):
    W, CREAMY, GRAY, BLACK = 5.4, (222, 208, 178), (122, 114, 104), (26, 27, 32)
    front = [(0, 3.35), (0.9, 3.45), (3.3, 1.75), (10.6, 1.75), (11.9, 2.35), (16.3, 2.55)] # y -> z of the bent front
    def G(x, y):
        for (a, p), (b, q) in zip(front, front[1:]):
            if y <= b: return lerp(p, q, max(0, (y - a) / (b - a)))
        return front[-1][1]
    def soft(x, y): return sum(G(x, y + d) for d in (-0.45, -0.3, -0.15, 0, 0.15, 0.3, 0.45)) / 7 # the bends are round
    def side(z0, z1, top): # an outline seen from the side: x = -z
        return [(-z, y) for z, y in top]
    fr = [(soft(0, y), y) for y in [0.0, 0.5, 0.9, 1.3, 1.8, 2.4, 3.0, 3.4, 3.8, 5, 7, 9, 10.2, 10.6, 11.1, 11.6, 12.1, 13, 14.5, 16.0]]
    shell = [(-0.55, 0.0)] + [(3.2, 0.0)] + fr[1:] + [(2.35, 16.6), (1.9, 16.8), (-0.55, 16.35)]
    m.add(move(plate([(-z, y) for z, y in shell], W, r=0.3, seg=3), rot(y=90)), CREAMY, "Paint")
    m.add(move(plate([(-z, y) for z, y in [(-0.75, 0.12), (-0.45, 0.12), (-0.45, 16.24), (-0.75, 16.18)]], W - 0.12), rot(y=90)), BLACK, "Smooth")
    m.add(move(plate([(-z, y) for z, y in [(-0.65, 0.0), (-3.1, 0.0), (-3.35, 0.3), (-3.35, 15.1), (-3.0, 15.6), (-0.65, 16.3)]], W, r=0.3, seg=3), rot(y=90)), GRAY, "Smooth")
    # cream frame and black panel on the bent front
    hole = rect(4.05, 15.2, 0.5, 4, cy=8.55)
    m.add(drape(slab(rect(W - 0.12, 16.3, 0.55, 4, cy=8.4), 0.28, 0.12, holes=[hole]), soft, -0.04, (3, 0.55)), CREAMY, "Paint")
    m.add(drape(slab(rect(4.12, 15.26, 0.5, 4, cy=8.55), 0.12), soft, -0.02, (3, 0.55)), BLACK, "Smooth")
    # the ear dish with its holes
    cy = 14.15
    m.add(drape(slab(oval(3.7, 3.5, 40, 0, cy, 4), 0.3, 0.14, 3, holes=[oval(2.75, 2.55, 40, 0, cy, 3.2)]), soft, 0.06, None), (44, 46, 54), "Paint")
    holes = [(0, 0)] + [(x * 0.52, y * 0.52) for x in (-1, 0, 1) for y in (-1, 0, 1) if x or y] + [(1.04, 0), (-1.04, 0), (0, 1.04), (0, -1.04)]
    m.add(join([drape(slab(circle(0.3, 10, x * 0.82, cy + y * 0.82), 0.05), soft, 0.1, None) for x, y in holes]), (150, 154, 162), "Smooth")
    # the dark window with the red digits
    wy = 11.05
    m.add(drape(slab(rect(3.75, 1.5, 0.16, 3, cy=wy), 0.12, 0.04), soft, 0.08, (3, 0.3)), (46, 14, 18), "Glossy")
    led = m.limb("Digits", (0, wy, 2.2), "glow 0.6 2.4")
    for when, w in ((m.real("count"), "5551984"), (m.fake("count"), "555198")):
        m.add(drape(move(seven(w, 0.8, 0.5, 0.06), (0, wy, 0)), soft, 0.21, None), (214, 22, 18), "Neon", limb=led, when=when)
    # the keys: 4 rows of numbers, a gap, 3 rows of functions
    keytone, red = m.tone((234, 224, 196), (236, 217, 158)), (206, 40, 30)
    names = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], ["*", "0", "#"], ["RCL", "CLR", "SND"], ["STO", "FCN", "END"], ["PWR", "LOCK", "VOL"]]
    rows = [9.2, 8.27, 7.34, 6.41, 5.22, 4.34, 3.46]
    def key(c, r): return drape(slab(rect(1.12, 0.72, 0.17, 3, (c - 1) * 1.3, rows[r]), 0.36, 0.1, 2), soft, 0.06, None)
    def words(c, r):
        t = names[r][c]
        return drape(move(letters(t, 0.5 if r < 3 else 0.62 if t == "*" else 0.48 if r == 3 else 0.27, 0.05), ((c - 1) * 1.3, rows[r], 0)), soft, 0.4, None)
    five = m.limb("Key5", (0, rows[1], 2), "slide z -0.14 2.4 pulse")
    m.add(key(1, 1), keytone, "Paint", limb=five); m.add(words(1, 1), INK, "Flat", limb=five)
    m.add(join([key(c, r) for r in range(7) for c in range(3) if (c, r) not in ((1, 1), (2, 4), (1, 4))]), keytone, "Paint")
    m.add(join([words(c, r) for r in range(4) for c in range(3) if (c, r) != (1, 1)]), INK, "Flat")
    m.add(join([words(c, r) for r in range(4, 7) for c in range(3) if (c, r) not in ((1, 4), (2, 4))]), INK, "Flat", small=True)
    m.add(key(1, 4), keytone, "Paint", when=m.real("seams")); m.add(key(2, 4), red, "Paint", when=m.real("seams"))
    m.add(key(2, 4), keytone, "Paint", when=m.fake("seams")); m.add(key(1, 4), red, "Paint", when=m.fake("seams"))
    m.add(join(words(1, 4), words(2, 4)), INK, "Flat", when=m.real("seams"), small=True)
    names[4] = ["RCL", "SND", "CLR"]
    m.add(join(words(1, 4), words(2, 4)), INK, "Flat", when=m.fake("seams"), small=True)
    # the name on the chin and the slot of the microphone
    ly = 2.25
    slope = degrees(atan2(soft(0, ly - 0.3) - soft(0, ly + 0.3), 0.6))
    m.text(0, ly, soft(0, ly) + 0.16, 3.5, 0.8, "BRICKOLA", "BRIKCOLA", color=(236, 232, 224), turn=rot(x=-slope))
    m.add(drape(slab(oval(1.2, 0.36, 18, 0, 1.4, 3), 0.08, 0.02), soft, 0.08, None), (150, 154, 162), "Smooth")
    # the antenna: two pieces of rubber, so it swings like a whip
    ax, az = 1.35, -1.75
    m.add(cyl(ax, 15.4, az, 1.7, 0.85, 24, r=0.15), BLACK, "Smooth")
    a1 = m.limb("Antenna", (ax, 16.1, az), "turn z 2.5 2.4; turn x 1.5 3.1")
    m.add(move(lathe([(0, 0), (0.62, 0), (0.62, 0.3), (0.5, 0.7), (0.43, 4.6), (0.3, 4.9), (0, 4.9)], 18), (ax, 16.1, az)), (38, 40, 46), "Smooth", limb=a1)
    a2 = m.limb("Tip", (0, 4.7, 0), "turn z 3.5 2.4 sine 0.85")
    a2["m"] = Matrix.Translation((ax, 20.8, az)); a2["up"] = a1
    m.add(move(lathe([(0, 0), (0.29, 0), (0.24, 2.6), (0.34, 2.7), (0.34, 3.05), (0.2, 3.2), (0, 3.2)], 14), (ax, 20.75, az)), (38, 40, 46), "Smooth", limb=a2)
    # behind: battery with catch and plate, sides: two flat fields
    m.add(box(0, 12.6, -3.35, 2.6, 1.0, 0.36, r=0.12), CREAMY, "Paint")
    m.add(box(0, 6.6, -3.35, 3.7, 2.0, 0.2, r=0.05), BLACK, "Smooth")
    m.text(0, 7.6, -3.49, 3.3, 0.95, "8000", color=(236, 232, 224), turn=rot(y=180))
    m.add(join([cylZ(x, y, -3.36, 0.55, 0.16, 10) for x in (-2.0, 2.0) for y in (1.0, 14.4)]), (142, 147, 156), "Chrome")

def pear(h):
    """our sign: a pear with a leaf, as outlines, middle at 0, 0"""
    k = h / 2.7
    body = curve([(0, 1.0), (0.36, 0.8), (0.46, 0.35), (0.62, -0.05), (0.92, -0.6), (0.72, -1.2), (0.25, -1.4), (0, -1.36), (-0.25, -1.4), (-0.72, -1.2), (-0.92, -0.6), (-0.62, -0.05), (-0.46, 0.35), (-0.36, 0.8)], 4, True)
    leaf = curve([(0.0, 0.9), (0.14, 1.36), (0.62, 1.55), (0.5, 1.15)], 4, True)
    return [[(x * k, y * k) for x, y in q] for q in (body, leaf)]

# PEAR PHONE ONE: the first phone that is nearly all screen, in its white dock
@item("pearphone", "Pear Phone One", "Phones", "Legendary", yaw=20, row=14)
def pearphone(m):
    BEZEL, GLASS, ALU, DOCK = m.tone((160, 165, 176), (180, 169, 142)), (20, 21, 27), (170, 171, 174), (232, 230, 226)
    WHITE, GREY, H, W = (236, 238, 242), (70, 74, 84), 17.5, 9.4
    T = at(0, 1.15, 0.55, rx=-11)
    mid = H / 2
    def P(o): return move(o, T)
    def face(w, h, r, z0, z1, e=0, seg=2, holes=(), cx=0, cy=mid, n=6): return P(move(plate(rect(w, h, r, n, cx, cy), z1 - z0, e, seg, holes), (0, 0, (z0 + z1) / 2)))
    # the phone: aluminium back, black lower part, silver bezel, black glass
    back = move(plate(rect(W, H, 1.75, 7, 0, mid), 1.5, 0.62, 4), (0, 0, -0.35))
    m.add(P(common(copy(back), box(0, 4.35, 0, 20, 20, 5))), ALU, "Chrome")
    m.add(P(common(back, box(0, -1, 0, 20, 5.29, 5))), (32, 34, 40), "Paint")
    m.add(face(W + 0.24, H + 0.24, 1.85, 0.12, 1.0, 0.2, 3, [rect(W - 0.7, H - 0.7, 1.4, 6, 0, mid)]), BEZEL, "Chrome")
    m.add(face(W - 0.5, H - 0.5, 1.5, 0.2, 0.86, 0.04, 1), GLASS, "Gloss")
    sy, sw, sh = 9.1, 8.0, 11.5
    m.add(face(sw, sh, 0.1, 0.7, 0.92, cy=sy, n=1), (26, 34, 62), "Flat")
    top, low = sy + sh / 2, sy - sh / 2
    m.add(face(sw - 0.06, 2.32, 0.1, 0.8, 0.96, cy=low + 1.2, n=1), (104, 112, 130), "Flat")
    m.add(face(1.9, 0.42, 0.2, 0.7, 0.93, 0.04, cy=16.1), GREY, "Smooth")
    m.add(P(cylZ(0, 1.82, 0.85, 1.95, 0.3, 32, r=0.08)), (44, 46, 54), "Gloss")
    for when, a in ((m.real("seams"), 0), (m.fake("seams"), 24)):
        ring = move(plate(rect(0.86, 0.86, 0.22, 4), 0.08, holes=[rect(0.6, 0.6, 0.14, 4)]), at(0, 1.82, 1.03, rz=a))
        m.add(P(ring), (200, 204, 212), "Flat", when=when)
    # line at the top of the screen
    bars = [box(-3.7 + i * 0.2, top - 0.42, 0.95, 0.14, 0.1 + 0.07 * i, 0.06) for i in range(4)] + [box(3.45, top - 0.42, 0.95, 0.56, 0.28, 0.06), box(3.8, top - 0.34, 0.95, 0.08, 0.12, 0.06)]
    m.add(P(join(bars)), WHITE, "Flat", small=True)
    m.add(P(move(letters("9:41", 0.34, 0.06), (0, top - 0.3, 0.92))), WHITE, "Flat", small=True)
    # the app squares, all signs are our own
    Z, S = 0.9, 1.42
    def A(c, r): return ((c - 1.5) * 1.92, top - 1.5 - r * 2.02) if r < 3 else ((c - 1.5) * 1.92, low + 1.22)
    def pic(c, r, color, *signs, limb=None, when=None): # signs = (shape around 0, 0, color, how high it lies)
        x, y = A(c, r)
        m.add(P(move(slab(rect(S, S, 0.3, 4), 0.14, 0.04, 1), (x, y, Z))), color, "Flat", limb=limb, when=when)
        for o, col, *up in signs: m.add(P(move(o, (x, y, Z + 0.12 + (up[0] if up else 0)))), col, "Flat", limb=limb, when=when)
    def disc(d, cx=0, cy=0, n=24): return slab(circle(d, n, cx, cy), 0.06)
    def bar(cx, cy, w, h): return box(cx, cy - h / 2, 0.03, w, h, 0.06)
    ax, ay = A(0, 0)
    msg = m.limb("Message", (T @ V(ax, ay, 0.9))[:], "turn z 5 3.4 shake", turn=rot(x=-11))
    pic(0, 0, (58, 186, 72), (join(slab(oval(1.02, 0.78, 24, 0, 0.08), 0.06), slab([(-0.3, -0.12), (-0.02, -0.28), (-0.38, -0.5)], 0.06)), WHITE), (disc(0.52, 0.62, 0.62, 18), (214, 32, 34), 0.04), (bar(0.62, 0.62, 0.09, 0.3), WHITE, 0.08), limb=msg)
    pic(1, 0, WHITE, (bar(0, 0.5, 1.3, 0.36), (206, 40, 40)), (move(letters("9", 0.72, 0.06), (0, -0.16, 0)), INK))
    pic(2, 0, (92, 176, 232), (disc(0.42, 0.3, 0.3), (250, 206, 60)), (slab([(-0.66, -0.5), (0.66, -0.5), (0.66, -0.3), (0.3, 0.02), (0.02, -0.2), (-0.26, 0.2), (-0.66, -0.16)], 0.06), (52, 142, 62)))
    pic(3, 0, (142, 148, 160), (join(slab(rect(1.02, 0.66, 0.12, 3, 0, -0.06), 0.06), bar(0, 0.36, 0.4, 0.2)), INK), (disc(0.5, 0, -0.06), (110, 170, 220), 0.04), (disc(0.22, 0, -0.06, 14), INK, 0.08))
    pic(0, 1, (150, 98, 58), (join(slab(rect(1.0, 0.72, 0.14, 3, 0, -0.1), 0.06), move(bar(0, 0, 0.07, 0.5), at(-0.18, 0.4, 0, rz=30)), move(bar(0, 0, 0.07, 0.5), at(0.18, 0.4, 0, rz=-30))), (232, 214, 176)), (slab(rect(0.6, 0.48, 0.1, 3, -0.1, -0.1), 0.06), (64, 122, 160), 0.04))
    pic(1, 1, (24, 36, 74), (join(*[bar(-0.42 + 0.28 * i, -0.48 + h / 2, 0.19, h) for i, h in enumerate((0.36, 0.6, 0.48, 0.94))]), (96, 208, 122)))
    pic(2, 1, (226, 218, 188), (move(bar(0, 0, 0.24, 1.36), rot(z=-38)), (236, 150, 40)), (slab([(-0.66, 0.0), (-0.1, 0.66), (-0.66, 0.66)], 0.06), (120, 188, 96)), (join(disc(0.36, 0.3, 0.26, 16), slab([(0.15, 0.17), (0.45, 0.17), (0.3, -0.24)], 0.06)), (206, 40, 40), 0.04))
    pic(3, 1, (64, 140, 224), (join(disc(0.58, 0, 0, 20), *[move(bar(0, 0.48, 0.12, 0.2), rot(z=45 * i)) for i in range(8)]), (252, 210, 70)))
    pic(0, 2, (30, 32, 40), (disc(1.14, 0, 0, 28), WHITE), (bar(0.0, 0.17, 0.09, 0.42), INK, 0.04), (bar(0.13, 0.0, 0.32, 0.09), INK, 0.05))
    cx, cy = A(0, 2)
    hand = m.limb("Hand", (T @ V(cx, cy, Z))[:], "tick z 12 -12", turn=rot(x=-11))
    m.add(P(move(join(bar(0, 0.14, 0.055, 0.66), disc(0.15, 0, 0, 10)), (cx, cy, Z + 0.2))), (214, 32, 34), "Flat", limb=hand)
    pic(1, 2, (222, 126, 46), (join(bar(0, 0.4, 0.98, 0.28), *[slab(rect(0.24, 0.24, 0.05, 2, -0.36 + 0.36 * i, 0.0 - 0.36 * j), 0.06) for i in range(3) for j in range(2)]), (60, 48, 44)))
    pic(2, 2, (250, 222, 110), (bar(0, 0.5, 1.3, 0.34), (140, 86, 48)), (join(*[bar(0, 0.12 - 0.26 * i, 1.06, 0.07) for i in range(3)]), (150, 128, 70)))
    pic(3, 2, (150, 156, 168), when=m.real("count"))
    gx, gy = A(3, 2)
    cog = m.limb("Gear", (T @ V(gx, gy, Z))[:], "spin z 14", turn=rot(x=-11))
    m.add(P(move(slab(gear(8, 0.52, 0.4), 0.06, holes=[circle(0.36, 14)]), (gx, gy, Z + 0.12))), (52, 56, 68), "Flat", limb=cog, when=m.real("count"))
    # the four on the bar
    phone = move(tube([(-0.36, 0.34, 0), (-0.3, -0.02, 0), (0.02, -0.3, 0), (0.34, -0.36, 0)], [0.17, 0.11, 0.11, 0.17], 8, soft=4), (0, 0, 0.02))
    pic(0, 3, (58, 186, 72), (scale(phone, 1, 1, 0.5), WHITE))
    pic(1, 3, (70, 150, 230), (slab(rect(1.04, 0.72, 0.08, 2), 0.06), WHITE), (join(*[move(bar(0, 0, 0.07, 0.64), at(s * 0.25, 0.14, 0, rz=s * 56)) for s in (-1, 1)]), (120, 150, 190), 0.04))
    pic(2, 3, (206, 224, 240), (disc(1.12, 0, 0, 28), (44, 112, 206)), (move(slab([(-0.15, 0), (0.15, 0), (0, 0.48)], 0.06), rot(z=-40)), (214, 40, 40), 0.05), (move(slab([(0.15, 0), (-0.15, 0), (0, -0.48)], 0.06), rot(z=-40)), WHITE, 0.05))
    note = join(disc(0.34, -0.26, -0.32, 16), disc(0.34, 0.3, -0.22, 16), bar(-0.13, 0.02, 0.09, 0.68), bar(0.43, 0.12, 0.09, 0.68), slab([(-0.175, 0.18), (0.475, 0.28), (0.475, 0.5), (-0.175, 0.4)], 0.07))
    pic(3, 3, (240, 128, 40), (note, WHITE))
    # sides and back: keys, camera, sign, words
    m.add(P(join(box(-W / 2 - 0.04, 12.6, -0.25, 0.3, 1.9, 0.5, r=0.1), box(-W / 2 - 0.04, 15.0, -0.25, 0.3, 0.8, 0.5, r=0.1), box(2.6, H - 0.12, -0.25, 1.7, 0.3, 0.5, r=0.1))), GREY, "Smooth")
    m.add(P(cylZ(3.35, 15.95, -1.1, 1.0, 0.18, 24, r=0.05)), GREY, "Gloss"); m.add(P(cylZ(3.35, 15.95, -1.16, 0.6, 0.2, 20)), (18, 22, 40), "Glossy")
    m.add(P(join(*[move(slab([(-x, y) for x, y in q], 0.1, 0.02), at(0, 12.4, -1.05, ry=0) @ Matrix.Diagonal((1, 1, -1, 1))) for q in pear(3.0)])), (78, 84, 96), "Gloss")
    bt = T @ V(0, 7.0, -1.14)
    m.text(*bt, 4.4, 0.95, "PHONE ONE", color=(34, 37, 45), turn=rot(x=-11) @ rot(y=180))
    # the white dock
    def flat(o): return move(o, rot(x=-90)) # drawn in x, y, lies on the ground, y points to the back
    m.add(flat(slab(rect(11.6, 8.8, 2.4, 8, 0, 0.35), 2.2, 0.35, 3)), DOCK, "Paint")
    m.add(move(plate(rect(6.4, 4.0, 1.2, 6, 0, 2.0), 1.3, 0.35, 3), T @ at(0, 0, -1.72)), DOCK, "Paint")
    m.add(flat(move(slab(rect(9.9, 3.1, 0.7, 5, 0, -0.3), 0.1), (0, 0, 2.14))), (120, 124, 132), "Smooth")
    m.add(box(0, 0.42, 4.03, 6.6, 1.36, 0.14, r=0.05), (190, 195, 203), "Chrome")
    m.text(0, 1.1, 4.15, 5.9, 1.0, "PEAR PHONE", "PEAR PHNOE", color=INK)
    m.add(join(box(-1.0, 0.7, -4.73, 2.2, 0.7, 0.14, r=0.05), cylZ(1.7, 1.05, -4.73, 0.8, 0.14, 18)), GREY, "Smooth")
