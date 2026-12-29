# The solid little stud brick for confetti, splashes and fireworks (Ui.PICTURES.brick): white, so a particle can give it any color. Needs numpy.
#   python make_brick.py brick.png
import sys, zlib, struct
import numpy as np
N, S = 128, 4
y, x = np.mgrid[0:N * S, 0:N * S] / (N * S) * 2 - 1 + 1 / (N * S)
def box(cx, cy, h, r):  # below 0 = inside of the round square
    dx, dy = np.abs(x - cx) - (h - r), np.abs(y - cy) - (h - r)
    return np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0) - r
tone = np.full(x.shape, 232.0)
body = box(0, 0, 0.9, 0.16)
edge = body > -0.09
tone[edge & (x + y < 0)] = 250; tone[edge & (x + y >= 0)] = 196
shade = box(0.05, 0.06, 0.46, 0.1); tone[shade < 0] = 186
stud = box(0, 0, 0.46, 0.1); tone[stud < 0] = 246
rim = (stud < 0) & (stud > -0.06); tone[rim & (x + y < 0)] = 255; tone[rim & (x + y >= 0)] = 214
alpha = np.where(body < 0, 255.0, 0)
small = lambda a: a.reshape(N, S, N, S).mean((1, 3)).round().astype(np.uint8)
g, a = small(tone), small(alpha)
raw = b"".join(b"\0" + np.dstack([g, g, g, a])[i].tobytes() for i in range(N))
chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
open(sys.argv[1], "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))
