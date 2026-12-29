"""Music. Photos: References/Item Photos/<Name>"""
from rof import *

INK, STEEL, LIGHT, SNOW = (20, 21, 26), (142, 147, 156), (176, 180, 186), (236, 232, 224)

def slab(outline, h, r=0, seg=2, holes=()): return move(plate(outline, h, r, seg, holes), (0, 0, h / 2)) # a plate whose back lies at z = 0
def front(o, x, y, z): return move(o, (x, y, z))

# WALKMATE: the first pocket cassette player, its headphones hug it
@item("walkmate", "Walkmate", "Music", "Common", yaw=24, row=14)
def walkmate(m):
    BLUE, SILVER, ORANGE = (36, 60, 108), (166, 168, 170), m.tone((236, 112, 30), (238, 130, 34))
    H, zf = 13.2, 1.8 # height, front
    m.add(box(-0.92, 0, 0, 7.36, 10.3, 3.6, r=0.22), BLUE, "Paint")
    m.add(box(-0.92, 10.38, 0, 7.36, H - 10.38, 3.6, r=0.22), BLUE, "Paint")
    m.add(box(3.7, 0, 0, 1.8, H, 3.6, r=0.22), SILVER, "Chrome")
    m.add(box(-0.1, 0.25, 0, 8.7, H - 0.5, 3.3), INK, "Smooth")
    # the window with the cassette
    wx, wy = -2.05, 4.75
    m.add(front(slab(rect(3.9, 7.2, 0.35, 4), 0.16, 0.06), wx, wy, zf - 0.02), (176, 182, 190), "Chrome")
    m.add(front(slab(rect(3.5, 6.8, 0.25, 4), 0.1), wx, wy, zf + 0.1), (26, 28, 36), "Glossy")
    for name, y, d in (("Reel1", wy + 1.85, 2.7), ("Reel2", wy - 1.85, 1.95)):
        m.add(front(slab(circle(d, 32), 0.06), wx, y, zf + 0.18), (84, 54, 40), "Flat")
        L = m.limb(name, (wx, y, zf), "spin z 5")
        m.add(front(slab(circle(1.24, 28), 0.08, holes=[gear(6, 0.24, 0.4)]), wx, y, zf + 0.23), SNOW, "Flat", limb=L)
        m.add(front(slab(gear(3, 0.32, 0.12), 0.1), wx, y, zf + 0.2), LIGHT, "Flat", limb=L)
    m.add(front(slab(rect(2.0, 1.75, 0.1, 2), 0.06), wx, wy, zf + 0.26), (170, 174, 178), "Flat")
    m.add(join([front(slab(rect(1.6, 0.1), 0.03), wx, wy + 0.45 - 0.3 * i, zf + 0.31) for i in range(4)]), (110, 114, 122), "Flat", small=True)
    # the arrow: only its outline
    big = [(-0.3, -1.1), (0.3, -1.1), (0.3, 0.1), (0.72, 0.1), (0, 1.1), (-0.72, 0.1), (-0.3, 0.1)]
    hole = [(-0.16, -0.96), (0.16, -0.96), (0.16, 0.24), (0.44, 0.24), (0, 0.86), (-0.44, 0.24), (-0.16, 0.24)]
    for when, a in ((m.real("seams"), 0), (m.fake("seams"), 180)):
        m.add(front(move(slab(big, 0.08, holes=[hole]), rot(z=a)), 1.3, wy, zf - 0.02), SNOW, "Flat", when=when)
    m.text(-0.92, 9.2, zf + 0.05, 5.6, 1.15, "WALKMATE", "WAKLMATE", color=SNOW)
    m.text(-2.7, 11.75, zf + 0.05, 3.2, 0.8, "STEREO", color=(206, 212, 220))
    # on top: orange button, two sockets with green rings, plug with its spring
    push = m.limb("Hotline", (-2.6, H, 0), "slide y -0.2 5 pulse")
    m.add(box(-2.6, H - 0.4, 0, 1.6, 1.15, 1.15, r=0.14), (236, 140, 24), "Paint", limb=push)
    for x in (0.2, 1.9):
        m.add(cyl(x, H - 0.1, 0, 1.0, 0.2, 20), (52, 150, 92), "Gloss")
        m.add(cyl(x, H - 0.1, 0, 0.62, 0.25, 16), INK, "Smooth")
    m.add(move(lathe([(0, 0), (0.38, 0), (0.38, 1.05), (0.24, 1.2), (0, 1.2)], 14), (1.9, H, 0)), INK, "Smooth")
    m.add(tube([(1.9, H + 1.1, 0), (1.9, H + 1.7, -0.15), (1.9, H + 2.05, -0.75)], 0.24, 8, soft=3), (52, 54, 62), "Smooth")
    way = [(1.9, H + 2.0, -0.7), (1.7, H + 1.4, -2.2), (0.8, 9.0, -3.0), (0.2, 3.0, -2.9), (-0.8, 0.45, -3.6), (-3.4, 0.28, -4.0), (-5.6, 0.35, -2.8), (-6.8, 1.4, -1.0), (-7.0, 3.6, -0.2)]
    m.add(tube(way, 0.17, 7, soft=7), INK, "Smooth")
    # keys on the right side, the round hole in front
    for when, k in ((m.real("count"), 4), (m.fake("count"), 3)):
        m.add(join([box(4.75, 11.35 - i * (3.75 / (k - 1)), 0.15, 0.95, 0.95, 2.0, r=0.12) for i in range(k)]), (198, 201, 206), "Chrome", when=when)
    m.add(box(4.6, 7.35, 0.15, 0.1, 5.2, 2.4), (74, 78, 88), "Smooth")
    m.add(cylZ(3.7, 3.1, zf, 0.5, 0.12, 16), INK, "Smooth")
    m.add(join([cylZ(3.35 + 0.35 * i, 11.9 - 0.35 * j, zf, 0.2, 0.1, 8) for i in range(3) for j in range(3)]), INK, "Smooth", small=True)
    # the headphones
    ear = m.limb("Headphones", (0, 4.8, 0), "turn x 3 3.8")
    arc = [(sin(radians(a)) * 7.35, 11.6 + cos(radians(a)) * 5.85, 0) for a in range(-78, 79, 6)]
    m.add(tube(arc, 0.5, 10, flat=0.24), (160, 165, 174), "Chrome", limb=ear)
    for s in (-1, 1):
        m.add(cylX(s * 5.62, 4.8, 0, 4.5, 1.94, 32, r=0.96, seg=5), ORANGE, "Stud", limb=ear)
        m.add(cylX(s * 6.8, 4.8, 0, 3.1, 0.55, 28, r=0.15), (34, 36, 42), "Smooth", limb=ear)
        arm = [(s * 7.18, 13.4, 0), (s * 7.75, 11.6, 0), (s * 8.12, 9.4, 0), (s * 8.05, 7.2, 0), (s * 7.55, 5.6, 0), (s * 7.05, 4.8, 0)]
        m.add(tube(arm, [0.5, 0.56, 0.5, 0.46, 0.46, 0.5], 10, soft=4, flat=0.6), (34, 36, 42), "Smooth", limb=ear)
        m.add(cylX(s * 7.85, 6.2, 0, 0.62, 0.5, 14, r=0.1), STEEL, "Chrome", limb=ear)
    # behind: battery lid, plate, screws
    m.add(box(-0.92, 0.9, -1.78, 5.4, 4.6, 0.3, r=0.1), (48, 74, 126), "Paint")
    m.add(box(-0.92, 6.6, -1.78, 5.6, 1.9, 0.2, r=0.05), INK, "Smooth")
    m.text(-0.92, 7.55, -1.93, 4.9, 1.0, "TAPE 1979", color=SNOW, turn=rot(y=180))
    m.add(join([cylZ(x, y, -1.8, 0.6, 0.16, 10) for x in (-3.9, 2.0) for y in (9.6, 12.4)]), STEEL, "Chrome")

# BOOM BLASTER: the biggest boombox of the 1980s
@item("boomblaster", "Boom Blaster", "Music", "Rare", yaw=18, row=17)
def boomblaster(m):
    SILVER, DARK, CONE = (160, 164, 171), (42, 44, 52), (46, 56, 82)
    W, H, D = 22.0, 11.6, 5.6
    zf = D / 2
    def F(o, x, y, z=0): return move(o, (x, y, zf + z)) # on the front
    m.add(box(0, 0.35, 0, W, H - 0.35, D, r=0.35), SILVER, "Chrome")
    m.add(join([box(x, 0, z, 2.0, 0.5, 1.0, r=0.1) for x in (-8.5, 8.5) for z in (-1.7, 1.7)]), INK, "Smooth")
    # upper band: dark plate, small speakers, tuner scale
    m.add(F(slab(rect(21.2, 3.0, 0.3, 3), 0.14, 0.05), 0, 9.85, -0.02), DARK, "Paint")
    m.add(F(slab(rect(21.6, 0.5, 0.1, 2), 0.2, 0.06), 0, 8.0, -0.02), m.tone((196, 24, 28), (214, 60, 24)), "Paint")
    for s in (-1, 1):
        m.add(F(move(slab(poly(8, 2.95, 22.5), 0.42, 0.12, holes=[circle(2.05, 32)]), rot()), s * 9.0, 9.85, 0.08), (188, 191, 197), "Chrome")
        m.add(F(slab(circle(2.1, 32), 0.2), s * 9.0, 9.85, 0.08), CONE, "Smooth")
        m.add(F(move(lathe([(0, 0), (0.62, 0), (0.55, 0.16), (0.3, 0.3), (0, 0.34)], 20), rot(x=90)), s * 9.0, 9.85, 0.26), LIGHT, "Chrome")
    m.add(F(slab(rect(14.4, 2.5, 0.2, 3), 0.22, 0.05), 0, 9.85, 0.08), (188, 191, 197), "Chrome")
    m.add(F(slab(rect(14.0, 2.1, 0.12, 2), 0.14), 0, 9.85, 0.2), (20, 24, 38), "Flat")
    z1 = 0.33 # over the black scale
    cream = (232, 216, 170)
    lines = [F(slab(rect(8.3, 0.06), 0.03), -2.6, y, z1) for y in (9.15, 9.75, 10.35)]
    ticks = [F(slab(rect(0.06, 0.26 if i % 4 == 0 else 0.15), 0.03), -6.5 + 0.39 * i, y + (0.14 if i % 4 == 0 else 0.1), z1) for i in range(21) for y in (9.18, 9.78, 10.38)]
    m.add(join(lines, ticks), cream, "Flat", small=True)
    m.add(join([F(letters(t, 0.36, 0.04), -6.25 + 1.5 * i, 8.96, z1) for i, t in enumerate(("88", "92", "96", "100", "104", "108")) if i < 6]), (120, 196, 150), "Flat", small=True)
    needle = m.limb("Needle", (-3, 9.85, zf), "slide x 1.6 14")
    m.add(F(slab(rect(0.16, 1.9), 0.07), -3.0, 9.85, z1 + 0.05), (226, 36, 30), "Flat", limb=needle)
    for i, x in enumerate((3.05, 5.45)):
        m.add(F(slab(rect(2.15, 1.6, 0.12, 2), 0.08), x, 9.85, z1 - 0.02), (228, 172, 84), "Flat")
        m.add(F(slab(circle(1.5, 14, 0, -0.55, 40, 140) + list(reversed(circle(1.3, 14, 0, -0.55, 40, 140))), 0.04), x, 10.0, z1 + 0.05), INK, "Flat", small=True)
        m.add(F(slab(circle(1.72, 6, 0, -0.55, 38, 66) + list(reversed(circle(1.34, 6, 0, -0.55, 38, 66))), 0.05), x, 10.0, z1 + 0.05), (206, 40, 30), "Flat")
        L = m.limb("Meter%d" % (i + 1), (x, 9.3, zf), "turn z 28 1.6 sine %.1f" % (0.15 * i))
        m.add(F(slab([(-0.07, 0), (0.07, 0), (0.03, 1.0), (-0.03, 1.0)], 0.05), x, 9.3, z1 + 0.11), INK, "Flat", limb=L)
        m.add(F(slab(circle(0.36, 12, 0, 0, 0, 180), 0.08), x, 9.2, z1 + 0.06), INK, "Flat")
    # the two big speakers
    cones = m.limb("Cones", (0, 4.05, zf), "slide z 0.13 1.2")
    for s in (-1, 1):
        c = (s * 7.25, 4.05)
        ring = lathe([(3.52, 0), (3.52, 0.4), (3.34, 0.66), (3.06, 0.62), (2.92, 0.34), (2.92, 0)], 52, close=True)
        m.add(F(move(ring, rot(x=90)), *c, -0.02), (190, 193, 199), "Chrome")
        m.add(F(slab(circle(5.95, 44), 0.12), *c, 0.0), INK, "Smooth")
        m.add(F(move(lathe([(2.86, 0), (2.86, 0.3), (2.66, 0.46), (2.42, 0.42), (2.3, 0.28), (2.3, 0)], 44, close=True), rot(x=90)), *c, -0.1), (26, 28, 34), "Smooth", limb=cones)
        cone = lathe([(0, 0), (2.36, 0), (2.36, 0.4), (1.02, 0.28), (0, 0.28)], 44)
        m.add(F(move(cone, rot(x=90)), *c, -0.02), CONE, "Smooth", limb=cones)
        m.add(F(move(lathe([(0, 0), (1.06, 0), (1.0, 0.2), (0.72, 0.42), (0.36, 0.54), (0, 0.57)], 28), rot(x=90)), *c, 0.14), (150, 156, 168), "Chrome", limb=cones)
        m.add(join([F(move(cyl(0, 0, 0, 0.42, 0.2, 8), rot(x=90)), c[0] + cos(radians(a)) * 3.22, c[1] + sin(radians(a)) * 3.22, 0.52) for a in (45, 135, 225, 315)]), (84, 88, 98), "Chrome", small=True)
    # the middle: name, cassette deck, piano keys, sockets
    m.add(F(slab(rect(6.6, 0.98, 0.12, 2), 0.14, 0.04), 0, 7.08, -0.02), INK, "Smooth")
    m.text(0, 7.08, zf + 0.17, 6.2, 0.9, "BOOM BLASTER", "BOOM BLASTRE", color=SNOW)
    m.add(F(slab(rect(6.6, 6.0, 0.25, 3), 0.1, 0.04), 0, 3.5, -0.02), DARK, "Paint")
    m.add(F(slab(rect(6.2, 3.75, 0.25, 3), 0.3, 0.08), 0, 4.45, 0.05), (178, 181, 187), "Chrome")
    for when, a in ((m.real("seams"), 0), (m.fake("seams"), -5)):
        P = at(0, 4.5, zf + 0.33, rz=a)
        m.add(move(slab(rect(5.1, 2.7, 0.25, 3), 0.12, 0.04), P), (118, 122, 132), "Chrome", when=when)
        m.add(move(slab(rect(4.6, 2.2, 0.15, 3), 0.1), P @ at(z=0.06)), (24, 26, 36), "Glossy", when=when)
        m.add(move(slab(rect(1.35, 0.95, 0.1, 2), 0.06), P @ at(z=0.2)), (240, 146, 44), "Flat", when=when)
    for i, x in enumerate((-1.35, 1.35)):
        m.add(F(slab(circle((1.95, 1.5)[i], 28), 0.05), x, 4.5, 0.485), (78, 50, 38), "Flat")
        L = m.limb("Reel%d" % (i + 1), (x, 4.5, zf), "spin z 5")
        m.add(F(slab(circle(0.98, 24), 0.07, holes=[gear(6, 0.2, 0.33)]), x, 4.5, 0.53), SNOW, "Flat", limb=L)
    for when, k in ((m.real("count"), 6), (m.fake("count"), 5)):
        step = 5.3 / (k - 1)
        m.add(join([move(box(0, 0, 0, 0.82, 1.08, 0.7, r=0.12), at(-2.65 + i * step, 1.36, zf + 0.25, rx=14)) for i in range(k)]), (196, 199, 205), "Chrome", when=when)
        m.add(move(slab(circle(0.4, 14), 0.08), at(-2.65 + step, 1.36, zf + 0.25, rx=14) @ at(0, 0.6, 0.33)), (214, 34, 30), "Flat", when=when)
    m.add(join([F(slab(circle(0.4, 14), 0.1), x, 0.8, 0.06) for x in (-2.4, -1.5, 1.5, 2.4)]), LIGHT, "Chrome", small=True)
    # on top: keys and sliders; knob on the right side
    m.add(join([box(-6.2 + i * 1.25, H - 0.1, 0.9, 1.05, 0.42, 1.3, r=0.1) for i in range(6)]), (92, 96, 106), "Paint")
    m.add(join([cyl(x, H - 0.1, 0.9, 1.3, 0.62, 24, r=0.1) for x in (3.6, 5.4, 7.2)]), (190, 193, 199), "Chrome")
    m.add(cylX(W / 2 + 0.3, 8.4, 0.2, 2.3, 0.8, 32, r=0.15), (190, 193, 199), "Chrome")
    m.add(cylX(W / 2 + 0.72, 8.4, 0.2, 1.4, 0.12, 24), DARK, "Smooth")
    # the handle
    for s in (-1, 1): m.add(box(s * 10.35, 9.6, -1.1, 0.5, 5.0, 0.95, r=0.15), (178, 181, 187), "Chrome")
    m.add(box(0, 13.75, -1.1, 21.0, 1.1, 1.35, r=0.4, seg=4), INK, "Smooth")
    m.add(join([cylX(s * 10.75, 10.1, -1.1, 0.9, 0.35, 16, r=0.08) for s in (-1, 1)]), DARK, "Smooth")
    # two telescope antennas
    for s in (-1, 1):
        L = m.limb("Antenna" + ("L" if s < 0 else "R"), (s * 6.6, 10.6, -3.0), "turn z %.1f 3.4 shake" % (s * 1.3))
        T = at(s * 6.6, 10.6, -3.0, rz=-s * 27)
        m.add(move(lathe([(0, 0), (0.3, 0), (0.3, 3.0), (0.22, 3.0), (0.22, 5.6), (0.14, 5.6), (0.14, 7.4), (0.3, 7.5), (0.3, 7.9), (0, 8.0)], 10), T), (190, 193, 199), "Chrome", limb=L)
        m.add(box(s * 6.6, 9.9, -2.95, 1.2, 1.1, 0.7, r=0.12), INK, "Smooth")
    # behind: battery lid, plate, slots
    m.add(box(0, 1.2, -zf - 0.05, 12.0, 3.6, 0.36, r=0.12), (130, 134, 142), "Chrome")
    m.add(box(0, 5.6, -zf - 0.02, 8.4, 1.6, 0.24, r=0.05), INK, "Smooth")
    m.text(0, 6.4, -zf - 0.18, 7.8, 1.0, "10 BIG BATTERIES", color=SNOW, turn=rot(y=180))
    m.add(join([box(s * (7.0 + 0.9 * i), 5.2, -zf - 0.02, 0.45, 3.2, 0.14) for s in (-1, 1) for i in range(4)]), DARK, "Smooth")

# WURLIBOX 1015: the jukebox with the bubbles
@item("wurlibox", "Wurlibox 1015", "Music", "Epic", yaw=20, row=18)
def wurlibox(m):
    WOOD, WOOD2, CHROME = (118, 54, 32), (66, 30, 24), (190, 193, 199)
    ORANGE, YELLOW, RED = (246, 128, 26), (255, 198, 54), (208, 28, 28)
    zf, cy = 3.2, 15.4 # front of the wooden body, middle of the arch
    def F(o, x, y, z=0): return move(o, (x, y, zf + z))
    def arch(r, y0, n=40): return [(-r, y0)] + [(-r, y0 + (cy - y0) * k / 3) for k in (1, 2)] + [(-cos(pi * i / n) * r, cy + sin(pi * i / n) * r) for i in range(n + 1)] + [(r, y0 + (cy - y0) * k / 3) for k in (2, 1)] + [(r, y0)]
    # body, base
    m.add(move(plate(arch(5.9, 1.2), 7.2, 0.4, 3), (0, 0, zf - 3.6)), WOOD, "Paint")
    m.add(join([box(0, 0.45, -0.4, 11.4, 1.3, 6.8, r=0.15), box(-4.6, 0, 1.9, 2.4, 1.2, 2.6, r=0.2), box(4.6, 0, 1.9, 2.4, 1.2, 2.6, r=0.2), box(-4.6, 0, -2.8, 2.4, 1.2, 2.2, r=0.2), box(4.6, 0, -2.8, 2.4, 1.2, 2.2, r=0.2)]), (178, 181, 187), "Chrome")
    # feet blocks with rings, side tubes
    for s in (-1, 1):
        m.add(F(slab(rect(2.4, 4.6, 0.3, 3), 1.15, 0.3), s * 5.0, 3.7, -0.1), WOOD2, "Paint")
        m.add(join([F(slab(rect(2.55, 0.36, 0.12, 2), 1.33, 0.12), s * 5.0, y, -0.13) for y in (5.9, 5.3, 4.7)]), (150, 84, 44), "Gloss")
        for x, r in ((5.62, 0.55), (4.38, 0.55)):
            m.add(F(cyl(s * x, 5.8, 0.28, 2 * r, 7.0, 20), 0, 0), m.tone((62, 186, 78), (112, 194, 52)), "Gloss")
        m.add(F(cyl(s * 5.0, 5.8, 0.55, 0.36, 7.0, 10), 0, 0), (214, 246, 226), "Gloss", t=0.35)
        m.add(join([F(slab(rect(2.75, 0.62, 0.2, 3), 1.31, 0.16), s * 5.0, y, -0.16) for y in (12.85, 13.95, 15.05)]), CHROME, "Chrome")
        m.add(F(slab(rect(2.45, 2.2, 0.2, 2), 1.0, 0.1), s * 5.0, 13.95, -0.1), RED, "Gloss")
    # the arch: two thick tubes, one thin with bubbles
    def half(r, z): return [(-cos(pi * i / 36) * r, cy + sin(pi * i / 36) * r, zf + z) for i in range(37)]
    m.add(tube(half(5.62, 0.28), 0.62, 14), ORANGE, "Gloss")
    m.add(tube(half(4.38, 0.28), 0.55, 14), YELLOW, "Gloss")
    m.add(tube(half(5.0, 0.62), 0.17, 8), (255, 244, 206), "Gloss", t=0.35)
    # bubbles: three pictures one after the other, so they rise
    for k in range(3):
        L = m.limb("Bubbles%d" % (k + 1), (0, 9, zf + 0.7), "frame %d 3 0.9" % (k + 1))
        side = [(s * 5.0, 6.2 + 0.32 * k + 0.96 * i) for i in range(6) for s in (-1, 1)]
        top = [(s * cos(radians(a + 5 * k)) * 5.0, cy + sin(radians(a + 5 * k)) * 5.0) for a in (12, 27, 42, 57) for s in (-1, 1)]
        m.add(join([move(lathe([(0, -0.17), (0.12, -0.12), (0.17, 0), (0.12, 0.12), (0, 0.17)], 8), (x, y, zf + 0.76)) for x, y in side + top]), (255, 255, 255), "Flat", limb=L)
    # the round window with the record
    m.add(F(slab(arch(3.8, 15.0), 0.3, 0.1, holes=[arch(3.3, 15.4)]), 0, 0, -0.02), WOOD2, "Paint")
    m.add(F(slab(arch(3.4, 15.1), 0.08), 0, 0, -0.02), (244, 190, 70), "Flat")
    m.add(F(slab([(-3.0, 0), (3.0, 0), (3.0, 0.55), (-3.0, 0.55)], 0.1), 0, 15.2, 0.05), (120, 40, 30), "Flat")
    disc = m.limb("Record", (0, 15.7, zf + 0.2), "spin z -3")
    m.add(F(slab(circle(5.3, 48), 0.12, 0.03, 1), 0, 15.7, 0.1), (24, 24, 30), "Glossy", limb=disc)
    m.add(join([F(slab(circle(d, 40), 0.02, holes=[circle(d - 0.09, 40)]), 0, 15.7, 0.215) for d in (4.7, 4.0, 3.3)]), (74, 76, 88), "Flat", limb=disc, small=True)
    m.add(F(slab(circle(2.1, 30), 0.04), 0, 15.7, 0.215), RED, "Flat", limb=disc)
    m.add(join([F(slab(rect(0.95, 0.16), 0.03), cos(radians(a)) * 0.66, 15.7 + sin(radians(a)) * 0.66, 0.25) for a in (90, 270)]), SNOW, "Flat", limb=disc)
    arm = m.limb("Arm", (2.75, 17.1, zf + 0.4), "turn z 4 3")
    m.add(join([F(slab(circle(0.7, 16), 0.2), 2.75, 17.1, 0.2), tube([(2.75, 17.1, zf + 0.42), (2.2, 17.45, zf + 0.44), (1.55, 16.95, zf + 0.42)], 0.11, 8, soft=5), F(move(slab(rect(0.34, 0.62), 0.16), rot(z=-50)), 1.4, 16.8, 0.3)]), (206, 208, 212), "Chrome", limb=arm)
    # crown
    for when, x in ((m.real("seams"), 0), (m.fake("seams"), 1.25)):
        T = at(0, cy, 0, rz=-degrees(atan2(x, 5.4))) @ at(0, -cy, 0)
        m.add(move(F(slab([(-0.95, 19.2), (0.95, 19.2), (1.2, 21.5), (0.8, 21.85), (-0.8, 21.85), (-1.2, 21.5)], 1.35, 0.25), 0, 0, 0), T), RED, "Gloss", when=when)
        claw = [(0.62, 18.95), (1.12, 18.95), (1.25, 20.2), (1.7, 21.4), (2.15, 21.75), (1.45, 22.05), (0.95, 21.3), (0.7, 20.2)]
        m.add(move(join([F(slab(curve([(s * a, b) for a, b in claw], 4, True), 1.6, 0.14), 0, 0, 0) for s in (-1, 1)] + [F(slab(rect(1.7, 0.42, 0.1, 2), 1.55, 0.1), 0, 19.15, 0)]), T), CHROME, "Chrome", when=when)
    # title strips and buttons
    m.add(F(slab(rect(7.5, 2.7, 0.15, 2), 0.35, 0.08), 0, 13.85, -0.02), WOOD2, "Paint")
    for s in (-1, 1):
        m.add(F(slab(rect(2.55, 2.1), 0.1), s * 2.05, 13.85, 0.3), (250, 232, 176), "Flat")
        m.add(join([F(slab(rect(2.55, 0.07), 0.03), s * 2.05, 13.85 + 0.42 * k, 0.4) for k in (-2, -1, 0, 1, 2)] + [F(slab(rect(0.07, 2.1), 0.03), s * 2.05, 13.85, 0.395)]), (206, 92, 40), "Flat", small=True)
        m.add(join([F(slab(rect(0.24, 2.95, 0.1, 2), 0.72, 0.1), s * 3.6 + d, 13.85, 0) for d in (-0.27, 0, 0.27)]), CHROME, "Chrome")
    m.add(F(slab(rect(1.6, 2.95, 0.15, 3), 0.55, 0.12), 0, 13.85, 0), (196, 199, 205), "Chrome")
    spots = [(s * 0.36, 13.85 + 0.66 * k) for k in (1.5, 0.5, -0.5, -1.5) for s in (-1, 1)]
    for when, q in ((m.real("count"), spots), (m.fake("count"), spots[:-1])):
        m.add(join([F(move(lathe([(0, 0), (0.26, 0), (0.26, 0.12), (0.18, 0.22), (0, 0.25)], 14), rot(x=90)), x, y, 0.52) for x, y in q]), (222, 26, 26), "Flat", when=when)
    # ribbed sign, coin slot, money tray
    m.add(join([F(slab(rect(0.3, 1.95, 0.1, 2), 0.5, 0.1), -2.45 + 0.35 * i, 11.35, 0) for i in range(15)] + [F(slab(rect(5.1, 1.5), 0.36), 0, 11.35, 0)]), CHROME, "Chrome")
    m.add(F(slab(rect(4.1, 1.05, 0.12, 2), 0.62, 0.05), 0, 11.45, 0), (255, 226, 112), "Flat")
    m.text(0, 11.45, zf + 0.65, 3.9, 0.95, "WURLIBOX", "WURLIOBX", color=(176, 30, 20))
    for s in (-1, 1): m.add(F(slab(rect(0.95, 1.5, 0.2, 3), 0.42, 0.1), s * 3.2, 11.3, -0.02), CHROME, "Chrome")
    m.add(F(slab(rect(0.6, 0.6, 0.08, 2), 0.06), -3.2, 11.55, 0.4), (36, 150, 84), "Flat")
    m.add(F(slab(rect(0.6, 0.6, 0.08, 2), 0.06), 3.2, 11.2, 0.4), INK, "Flat")
    # grille with the U tube
    uy, my = 5.75, 6.55 # middle of the round end, middle of the red medal
    def U(r, z, top=10.2): return [(-r, top, zf + z), (-r, (top + uy) / 2, zf + z)] + [(-cos(pi * i / 24) * r, uy - sin(pi * i / 24) * r, zf + z) for i in range(25)] + [(r, (top + uy) / 2, zf + z), (r, top, zf + z)]
    def Ushape(r, top): return [(-r, top)] + [(-cos(pi * i / 24) * r, uy - sin(pi * i / 24) * r) for i in range(25)] + [(r, top)]
    m.add(F(slab(Ushape(3.55, 10.45), 0.12, 0.04), 0, 0, -0.02), WOOD2, "Paint")
    m.add(F(slab(Ushape(2.1, 10.4), 0.2), 0, 0, 0), (158, 84, 36), "Smooth")
    for q, color in ((U(2.72, 0.32)[:3], ORANGE), (U(2.72, 0.32)[2:27], YELLOW), (U(2.72, 0.32)[26:], ORANGE)): m.add(tube(q, 0.66, 14), color, "Gloss")
    m.add(join([F(slab(rect(1.5, 0.3, 0.08, 2), 1.08, 0.1), s * 2.72, uy, 0) for s in (-1, 1)]), CHROME, "Chrome")
    def inside(x, y): return abs(x) <= 2.02 and (y >= uy or x * x + (y - uy) ** 2 <= 2.02 ** 2) and y <= 10.35
    bars = []
    for sgn in (-1, 1):
        for k in range(-7, 8): # diamonds, cut off at the edge of the grille
            pts = [(-2.0 + 0.05 * i, uy + 2.3 + k * 1.9 + sgn * 1.75 * (-2.0 + 0.05 * i)) for i in range(81)]
            pts = [p for p in pts if inside(*p)]
            if len(pts) > 8: bars.append(tube([(*pts[0], zf + 0.27), (*pts[-1], zf + 0.27)], 0.085, 6))
    m.add(join(bars), CHROME, "Chrome")
    m.add(F(slab([(cos(pi * i / 48) * (1.32 if i % 4 < 2 else 1.22), sin(pi * i / 48) * (1.32 if i % 4 < 2 else 1.22)) for i in range(96)], 0.55, 0.06), 0, my, 0.12), CHROME, "Chrome")
    glow = m.limb("Star", (0, my, zf + 0.8), "glow 0.72 1.6")
    m.add(F(slab(circle(2.0, 32), 0.08), 0, my, 0.65), (214, 30, 24), "Flat")
    m.add(F(slab([(cos(pi / 2 + pi * i / 8) * (0.9 if i % 4 == 0 else 0.66 if i % 2 == 0 else 0.3), sin(pi / 2 + pi * i / 8) * (0.9 if i % 4 == 0 else 0.66 if i % 2 == 0 else 0.3)) for i in range(16)], 0.08), 0, my, 0.71), (250, 200, 62), "Neon", limb=glow)
    for s in (-1, 1): # the scrolls beside the medal
        curl = [(s * (0.98 + cos(radians(w)) * q), 4.72 + sin(radians(w)) * q, zf + 0.42) for w, q in [(150 - 33 * i, 0.74 - 0.044 * i) for i in range(14)]]
        horn = curve([(s * a, b, zf + 0.42) for a, b in ((0.35, 5.1), (1.2, 5.55), (1.72, 6.3), (1.6, 7.2), (1.9, 7.75))], 4)
        m.add(join([tube(curl, 0.14, 7), tube(horn, 0.14, 7)]), CHROME, "Chrome")
    m.add(F(slab(curve([(-0.32, 3.9), (0.32, 3.9), (0.3, 2.8), (0.26, 1.7), (0, 1.35), (-0.26, 1.7), (-0.3, 2.8)], 3, True), 1.15, 0.15), 0, 0, 0), CHROME, "Chrome")
    # sides and back
    for s in (-1, 1): m.add(join([box(s * 5.92, y, -0.9, 0.3, 0.42, 5.2, r=0.08) for y in (12.65, 13.75, 14.85)]), CHROME, "Chrome")
    zb = zf - 7.2
    m.add(move(slab(arch(4.7, 2.6), 0.22, 0.08), at(0, 0, zb + 0.02, ry=180)), (92, 44, 32), "Paint")
    m.add(join([box(0, 4.0 + 0.75 * i, zb - 0.24, 6.4, 0.36, 0.14) for i in range(6)]), INK, "Smooth")
    m.add(box(0, 9.6, zb - 0.22, 6.2, 1.9, 0.16, r=0.05), (222, 178, 92), "Chrome")
    m.text(0, 10.55, zb - 0.33, 5.6, 1.2, "MADE IN 1946", color=(70, 32, 22), turn=rot(y=180))

# GRAMMO VIKTOR: wind-up record player with a flower horn
@item("grammo", "Grammo Viktor", "Music", "Legendary", yaw=24, row=17)
def grammo(m):
    BRASS, OAK, NICKEL = (198, 134, 48), (122, 68, 30), (178, 181, 187)
    top = 5.9 # upper side of the lid
    # the oak box
    m.add(join([box(0, 0, 0, 12.4, 0.85, 12.0, r=0.2), box(0, 0.8, 0, 11.7, 0.5, 11.3, r=0.2), box(0, 4.75, 0, 11.3, 0.5, 10.9, r=0.18), box(0, 5.2, 0, 12.1, 0.7, 11.7, r=0.25, seg=3)]), OAK, "Gloss")
    m.add(box(0, 1.1, 0, 10.7, 3.8, 10.3), (140, 80, 36), "Gloss")
    def panel(w): return slab(rect(w, 2.9, 0.2, 2), 0.2, 0.08)
    sides = [at(0, 3.02, 5.13), at(5.33, 3.02, 0, ry=90), at(-5.33, 3.02, 0, ry=-90), at(0, 3.02, -5.13, ry=180)]
    m.add(join([move(panel(8.2 if i in (0, 3) else 8.4), T) for i, T in enumerate(sides)]), m.tone((210, 142, 60), (208, 118, 54)), "Gloss")
    # columns at the front corners
    def column():
        return lathe([(0, 0), (0.62, 0), (0.62, 0.35), (0.42, 0.5), (0.5, 1.2), (0.54, 1.8), (0.48, 2.6), (0.42, 3.05), (0.62, 3.2), (0.62, 3.5), (0, 3.5)], 18)
    m.add(move(column(), (-4.95, 1.27, 5.35)), (150, 84, 38), "Gloss")
    m.add(move(column(), (4.95, 1.27, 5.35)), (150, 84, 38), "Gloss", when=m.real("seams"))
    m.add(move(column(), at(4.95, 3.02, 5.38, rz=11) @ at(0, -1.75, 0)), (150, 84, 38), "Gloss", when=m.fake("seams"))
    # the sign
    m.add(move(slab(oval(5.4, 1.9, 40), 0.16, 0.05), (0, 3.02, 5.3)), BRASS, "Chrome")
    m.add(move(slab(oval(5.0, 1.55, 40), 0.1), (0, 3.02, 5.42)), (24, 40, 34), "Flat")
    m.text(0, 3.02, 5.55, 3.7, 1.0, "GRAMMO", "GARMMO", color=(248, 208, 104))
    # plate and record
    zc = 0.35
    m.add(cyl(0, top - 0.02, zc, 10.1, 0.36, 48, r=0.1), (72, 118, 74), "Smooth")
    rec = m.limb("Record", (0, top + 0.4, zc), "spin y -4")
    m.add(move(lathe([(0, 0), (4.85, 0), (4.85, 0.12), (4.72, 0.17), (0, 0.17)], 56), (0, top + 0.32, zc)), (22, 22, 28), "Glossy", limb=rec)
    flat = at(0, top + 0.49, zc, rx=-90)
    m.add(join([move(slab(circle(d, 48), 0.02, holes=[circle(d - 0.12, 48)]), flat) for d in (8.6, 7.3, 6.0, 4.7)]), (78, 80, 92), "Flat", limb=rec, small=True)
    m.add(join([move(slab([(cos(radians(a + b)) * r, sin(radians(a + b)) * r) for r, b in ((1.9, -9), (4.6, -9), (4.6, 9), (1.9, 9))], 0.05), flat) for a in (35, 215)]), (58, 60, 72), "Flat", limb=rec)
    m.add(move(slab(circle(3.3, 36), 0.05), flat), (196, 30, 34), "Flat", limb=rec)
    m.add(join([move(slab(rect(1.7, 0.3), 0.03), flat @ at(0, y, 0.05)) for y in (0.95, -0.95)] + [move(slab(circle(0.95, 24), 0.03, holes=[circle(0.7, 24)]), flat @ at(0, 0, 0.05))]), (246, 214, 120), "Flat", limb=rec)
    m.add(cyl(0, top + 0.4, zc, 0.3, 0.5, 10), NICKEL, "Chrome")
    # iron arm behind, elbow
    m.add(join([box(0, 1.6, -5.95, 2.6, 3.6, 0.7, r=0.15), box(0, 4.6, -6.45, 1.5, 3.2, 1.0, r=0.3, seg=3), cyl(0, 7.2, -6.45, 2.1, 0.55, 24, r=0.12)]), (52, 54, 62), "Smooth")
    E, d = Vector((0, 9.9, -6.45)), Vector((sin(radians(-11)) * cos(radians(39)), sin(radians(39)), cos(radians(11)) * cos(radians(39))))
    m.add(tube([(0, 7.6, -6.45), (0, 8.7, -6.5), E + Vector((0, 0.15, -0.02)), E + d * 0.9 + Vector((0, 0.1, 0)), E + d * 1.8], 0.72, 16, soft=5), BRASS, "Chrome")
    M = Matrix.Translation(E + d * 1.2) @ Vector((0, 1, 0)).rotation_difference(d).to_matrix().to_4x4()
    m.add(join([move(cyl(0, y, 0, 1.95, 0.4, 24, r=0.1), M) for y in (0.1,)] + [cyl(0, 8.3, -6.48, 1.8, 0.32, 24, r=0.1)]), NICKEL, "Chrome")
    # the horn: way along the middle line, radius
    way = curve([(0.2, 0.72), (1.6, 0.86), (3.2, 1.2), (4.8, 1.95), (6.2, 3.1), (7.3, 4.6), (7.95, 6.0), (8.1, 6.95)], 3)
    def horn(k, skin=0.0, n=8):
        rings = []
        for j, (l, r) in enumerate([(p[0], p[1]) for p in way]):
            u = j / (len(way) - 1)
            ring = []
            for i in range(k * n):
                q = abs(sin(pi * i / n)) ** 0.75 # 0 between two petals, 1 in the middle of one
                R = (r - skin) * (1 + 0.17 * u ** 3 * (q - 0.55))
                w = 2 * pi * i / (k * n) + pi / 2 + pi / k
                ring.append((cos(w) * R, l + skin * 0.9 * u - 0.45 * q * u ** 5, sin(w) * R))
            rings.append(ring)
        return rings
    for when, k in ((m.real("count"), 8), (m.fake("count"), 7)):
        a, b = horn(k), horn(k, 0.24)
        m.add(move(loft(a + b[:0:-1], caps=True), M), BRASS, "Chrome", when=when)
        def line(rings, i, j0, off): # along the horn, a little beside its skin
            f = lambda p: 1 - off / max(sqrt(p[0] ** 2 + p[2] ** 2), 0.1)
            return [(q[i][0] * f(q[i]), q[i][1] + off * 0.5, q[i][2] * f(q[i])) for q in rings[j0:]]
        ribs = [tube(line(b, i * 8, 8, 0.03), 0.13, 6) for i in range(k)] + [tube(line(a, i * 8, 8, -0.03), 0.13, 6) for i in range(k)]
        edge = [tuple((Vector(p) + Vector(q)) / 2) for p, q in zip(a[-1], b[-1])]
        m.add(move(join(ribs + [tube(edge, 0.24, 8, closed=True)]), M), (236, 184, 84), "Chrome", when=when)
    m.add(move(lathe([(0, 1.0), (0.62, 1.0), (0.74, 2.2), (0.92, 3.2), (1.28, 4.2), (1.58, 4.75), (1.5, 4.75), (1.1, 4.1), (0.6, 3.0), (0, 2.6)], 32), M), (74, 42, 18), "Smooth")
    # tone arm, sound box, needle
    arm = m.limb("Arm", (0, 7.9, -6.45), "turn y 2.5 5")
    B = at(2.3, 7.75, 1.05, rx=-8, ry=-6)
    m.add(tube([(0, 7.95, -6.5), (0.7, 8.35, -4.4), (1.7, 8.75, -2.2), (2.25, 8.5, -0.3), (2.3, 7.8, 1.2)], [0.55, 0.5, 0.42, 0.38, 0.36], 12, soft=6), BRASS, "Chrome", limb=arm)
    m.add(move(join([slab(circle(2.3, 32), 0.5, 0.12), move(slab(circle(2.0, 32), 0.1, 0.03), (0, 0, 0.47))]), B), (188, 191, 197), "Chrome", limb=arm)
    m.add(move(join([move(slab(poly(4, 0.42, 45), 0.04), at(z=0.57) @ rot(z=60 * i) @ at(0.62, 0)) for i in range(6)] + [move(slab(circle(0.24, 12), 0.04), (0, 0, 0.57))]), B), INK, "Flat", limb=arm)
    m.add(tube([(2.3, 6.75, 1.45), (2.27, 6.53, 1.68)], [0.2, 0.05], 8), NICKEL, "Chrome", limb=arm)
    # crank on the right side
    m.add(cylX(5.75, 3.02, 0.6, 1.5, 0.9, 20, r=0.1), NICKEL, "Chrome")
    cr = m.limb("Crank", (6.5, 3.02, 0.6), "spin x 7")
    m.add(join([cylX(6.7, 3.02, 0.6, 0.55, 1.3, 12), tube([(7.2, 3.02, 0.6), (7.3, 2.4, 1.0), (7.3, 1.75, 2.2), (7.35, 1.6, 2.7)], 0.24, 10, soft=4)]), NICKEL, "Chrome", limb=cr)
    m.add(move(lathe([(0, 0), (0.36, 0), (0.46, 0.3), (0.52, 0.9), (0.46, 1.5), (0.3, 1.75), (0, 1.8)], 16), at(7.2, 1.6, 2.7, rz=-90)), (150, 66, 30), "Gloss", limb=cr)
    # on the lid: brake and needle cup
    m.add(cyl(-5.0, top - 0.05, 4.8, 1.3, 0.4, 20, r=0.1), BRASS, "Chrome")
    m.add(join([cyl(5.1, top - 0.05, 4.7, 0.7, 0.45, 14, r=0.08), move(box(0, 0, 0, 1.4, 0.18, 0.3, r=0.05), at(4.8, top + 0.32, 4.9, ry=35))]), NICKEL, "Chrome")
