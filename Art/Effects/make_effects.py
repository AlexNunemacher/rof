# REAL OR FAKE - draws the flat pictures for the effects (Client/VfxList.luau). Our own art, made from maths, nothing copied. One picture = one job.
#   Flash.png    the first moment: a hot core with long thin rays      Ring.png    16 small pictures: a wave that gets thin and breaks up
#   Spark.png    a streak, flies with its head first (up)              Pow.png     the jagged star of a heavy hit
#   Crack.png    cracks in the floor                                   Drop.png    a thick drop of juice, head up
#   Bolt.png     lightning, from the upper to the lower edge           Twinkle.png a small star with four points
# Everything is white, the game gives the color. Needs numpy.
#   python make_effects.py            (the turning brick and the studded smoke: make_effects_blender.py)
import os, sys, zlib, struct
import numpy as np
HERE = os.path.dirname(os.path.abspath(sys.argv[0]))

def save(name, a, tone=None):
    a = np.clip(a, 0, 1); n, m = a.shape
    g = np.full(a.shape, 255.0) if tone is None else np.clip(tone, 0, 1) * 255
    px = np.dstack([g, g, g, a * 255]).round().astype(np.uint8)
    raw = b"".join(b"\0" + px[i].tobytes() for i in range(n))
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    open(os.path.join(HERE, name), "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", m, n, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
    print(name, m, n)
def grid(n, s=4):
    y, x = np.mgrid[0:n * s, 0:n * s]
    return (x + 0.5) / (n * s) * 2 - 1, (y + 0.5) / (n * s) * 2 - 1
def small(a, s=4): h, w = a.shape; return a.reshape(h // s, s, w // s, s).mean((1, 3))
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def wave(ang, seed, n): # smooth noise round a circle with n knots, 0 to 1
    k = np.random.default_rng(seed).random(n); p = (ang / (2 * np.pi)) % 1 * n; i = p.astype(int) % n; f = p - np.floor(p); f = f * f * (3 - 2 * f)
    return k[i] * (1 - f) + k[(i + 1) % n] * f

# ---- flash
x, y = grid(256); r = np.hypot(x, y); ang = np.arctan2(y, x)
core = np.clip(1 - r / 0.42, 0, 1) ** 1.5
halo = np.clip(1 - r, 0, 1) ** 3 * 0.55
rays = 0
for i, (deg, long, wide) in enumerate([(0, .98, .05), (90, .98, .05), (45, .62, .04), (135, .62, .04), (22, .45, .03), (112, .5, .03), (67, .42, .03), (157, .47, .03)]):
    t = np.radians(deg); u = np.abs(x * np.cos(t) + y * np.sin(t)); v = np.abs(-x * np.sin(t) + y * np.cos(t))
    rays = np.maximum(rays, np.clip(1 - v / (wide * np.clip(1 - u / long, 1e-4, 1) + 1e-4), 0, 1) * np.clip(1 - u / long, 0, 1) ** 0.6)
save("Flash.png", small(np.maximum(core * 1.4, np.maximum(halo, rays))))

# ---- ring: 16 pictures
n = 256; sheet = np.zeros((n * 4, n * 4)); x, y = grid(n, 3); r = np.hypot(x, y); ang = np.arctan2(y, x)
hole = wave(ang, 5, 23) * 0.6 + wave(ang, 6, 61) * 0.4
for f in range(16):
    t = f / 15; out = 0.93; wide = 0.34 * (1 - t) ** 1.3 + 0.035
    body = smooth(out, out - 0.025, r) * np.clip((r - (out - wide)) / wide, 0, 1) ** 1.6
    rim = smooth(out, out - 0.02, r) * smooth(out - 0.075 * (1 - t * 0.5), out - 0.055 * (1 - t * 0.5), r)
    a = np.maximum(body * 0.8, rim)
    a *= smooth(t * 1.15 - 0.42, t * 1.15 - 0.30, hole) # it breaks up, not everywhere at once
    sheet[f // 4 * n:(f // 4 + 1) * n, f % 4 * n:(f % 4 + 1) * n] = small(a, 3)
save("Ring.png", sheet)

# ---- spark: thick and round in front, thin behind
x, y = grid(128); k = (y + 0.9) / 1.8 # 0 = head, 1 = end
wide = 0.13 * np.clip(1 - k, 0, 1) ** 0.8 * np.clip(k / 0.08, 0, 1) ** 0.5
a = np.clip(1 - np.abs(x) / (wide + 1e-4), 0, 1) ** 0.7
glow = np.clip(1 - np.abs(x) / (wide * 2.6 + 1e-4), 0, 1) ** 2 * 0.45
save("Spark.png", small(np.where((k > 0) & (k < 1), np.maximum(a, glow) * np.clip(1.15 - k * 0.8, 0, 1), 0)))

# ---- pow: long and short points, a hole in the middle that lets the flash through
x, y = grid(256); r = np.hypot(x, y); ang = np.arctan2(y, x) + 0.13
points = 12; rng = np.random.default_rng(12); long = np.where(np.arange(points) % 2 == 0, rng.uniform(0.84, 0.98, points), rng.uniform(0.56, 0.72, points)); p = (ang / (2 * np.pi)) % 1 * points; i = p.astype(int) % points; f = np.abs(p - np.floor(p) - 0.5) * 2
edge = 0.34 + (long[i] - 0.34) * (1 - f) ** 1.9
save("Pow.png", small(smooth(edge, edge - 0.02, r) * (0.35 + 0.65 * smooth(0.0, 0.4, r))))

# ---- crack: branches from the middle
rng = np.random.default_rng(4); n, s = 512, 2; x, y = grid(n, s); a = np.zeros(x.shape)
def line(p, q, w0, w1):
    d = np.array(q) - np.array(p); L = d @ d; t = np.clip(((x - p[0]) * d[0] + (y - p[1]) * d[1]) / L, 0, 1); dist = np.hypot(x - p[0] - t * d[0], y - p[1] - t * d[1])
    w = w0 + (w1 - w0) * t; np.maximum(a, smooth(w, w - 0.006, dist), out=a)
for b in range(9):
    t = b / 9 * 2 * np.pi + rng.uniform(-.2, .2); p = np.zeros(2); w = 0.034; far = rng.uniform(.62, .92); steps = 6
    for k in range(steps):
        t2 = t + rng.uniform(-.55, .55); q = p + np.array([np.cos(t2), np.sin(t2)]) * far / steps; w2 = 0.034 * (1 - (k + 1) / steps) + 0.004
        line(p, q, w, w2)
        if k in (1, 3): t3 = t2 + rng.choice([-1, 1]) * rng.uniform(.6, 1); e = q + np.array([np.cos(t3), np.sin(t3)]) * far * .2; line(q, e, w2 * .8, .004)
        p, w = q, w2
save("Crack.png", small(a, s) * smooth(1, 0.7, small(np.hypot(x, y), s)))

# ---- drop: a ball that runs out into a tail, with a little light on it
x, y = grid(128); hy, R, T = -0.40, 0.5, 1.32; d = np.hypot(x, y - hy); slope = R / np.sqrt(T * T - R * R)
wide = np.clip(T - (y - hy), 0, None) * slope
a = np.maximum(smooth(R + .015, R - .015, d), smooth(wide + .012, wide - .012, np.abs(x)) * (y - hy > R * R / T) * (y - hy < T))
tone = np.where(np.hypot(x + 0.17, y - hy + 0.17) < 0.13, 1.0, 0.9 - 0.22 * np.clip((x + (y - hy) * .6 + .2) / 0.8, 0, 1))
save("Drop.png", small(a), small(tone))

# ---- bolt: for a beam, 128 wide, 512 high
n, h, s = 128, 512, 2; yy, xx = np.mgrid[0:h * s, 0:n * s]; X = (xx + .5) / (n * s) * 2 - 1; Y = (yy + .5) / (h * s); rng = np.random.default_rng(21)
def zig(seed, knots, amp, w, y0=0, y1=1, x0=0.0):
    g = np.random.default_rng(seed); py = np.linspace(y0, y1, knots); px = x0 + g.uniform(-amp, amp, knots); px[0] = x0
    if y1 == 1: px[-1] = 0
    m = np.interp(Y[:, 0], py, px); on = (Y >= y0) & (Y <= y1); d = np.abs(X - m[:, None]); fade = 1 if y1 == 1 else np.clip((y1 - Y) / (y1 - y0), 0, 1)
    return on * np.maximum(smooth(w * fade + .02, w * fade - .02, d), np.clip(1 - d / (w * 5), 0, 1) ** 2 * .45 * fade), m
main, m = zig(3, 11, .34, .085); a = main
for seed, y0, y1 in ((8, .2, .52), (9, .45, .8), (14, .62, .93)): a = np.maximum(a, zig(seed, 6, .55, .04, y0, y1, m[int(y0 * h * s)])[0])
save("Bolt.png", small(a * smooth(1, .9, np.abs(X)), s))

# ---- twinkle
x, y = grid(128); q = np.abs(x) ** 0.55 + np.abs(y) ** 0.55
save("Twinkle.png", small(np.maximum(smooth(0.97, 0.9, q), np.clip(1 - np.hypot(x, y) / 0.6, 0, 1) ** 2 * 0.6)))
