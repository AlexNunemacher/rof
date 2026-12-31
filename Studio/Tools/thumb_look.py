"""REAL OR FAKE - the last step of a thumbnail: strong colors, a white line around the heroes, then the words.

    python -I thumb_look.py NAME FOLDER [line=7] [color=1.22]          NAME.raw.png + NAME.mask.png (thumbs.py) + NAME.back.png + NAME.front.png (thumb_text.ps1) -> NAME.png
    Only numpy and ffmpeg. thumbs.sh calls it.
"""
import os, subprocess, sys
import numpy as np

name, home = sys.argv[1], sys.argv[2]
opt = dict(q.split("=", 1) for q in sys.argv[3:] if "=" in q)
SIZE = (1024, 1024) if name.startswith("icon") else (1920, 1080)
W, H = SIZE

def load(kind, form="rgb24"):
    n = 4 if form == "rgba" else 3; f = os.path.join(home, "%s.%s.png" % (name, kind))
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-vf", "scale=%d:%d:flags=lanczos" % SIZE, "-f", "rawvideo", "-pix_fmt", form, "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, n).astype(np.float32) / 255
def blur(a, r):
    """three soft boxes one after the other = nearly a Gauss"""
    for _ in range(3):
        for ax in (0, 1):
            p = np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode="edge"); c = np.cumsum(p, axis=ax, dtype=np.float64)
            n = a.shape[ax]; a = ((np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), ax) - np.take(c, np.arange(n), ax)) / (2 * r + 1)).astype(np.float32)
    return a
def grow(m, r):
    """a mask that is r dots bigger on every side"""
    out = m.copy()
    for q in (r, r * 0.5):
        for a in np.arange(0, 2 * np.pi, np.pi / 16):
            dx, dy = int(round(q * np.cos(a))), int(round(q * np.sin(a))); y0, y1, x0, x1 = max(dy, 0), H + min(dy, 0), max(dx, 0), W + min(dx, 0)
            out[y0:y1, x0:x1] = np.maximum(out[y0:y1, x0:x1], m[y0 - dy:y1 - dy, x0 - dx:x1 - dx])
    return out
def over(a, layer): k = layer[..., 3:]; return a * (1 - k) + layer[..., :3] * k

a, m = load("raw"), load("mask"); heroes = m.max(2)
# strong, warm colors: more of every color, a bit more contrast, light parts glow a little
color, line = float(opt.get("color", 1.22)), int(float(opt.get("line", 7)) * H / 1080 + 0.5) or 1
grey = (a @ np.array([0.3, 0.59, 0.11], np.float32))[..., None]; a = np.clip(grey + (a - grey) * color, 0, 1)
a = a + 0.10 * (a * a * (3 - 2 * a) - a) * 2
glow = blur(np.clip(a - 0.72, 0, 1), W // 110); a = 1 - (1 - a) * (1 - np.clip(glow * 0.9, 0, 1))
# behind the heroes: a little calmer and darker at the edges, so they stand out
y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot((x / W - 0.5) * 1.15, y / H - 0.5); back = a * (1 - 0.34 * np.clip((d - 0.36) / 0.42, 0, 1))[..., None]
if os.path.exists(os.path.join(home, name + ".back.png")): back = over(back, load("back", "rgba"))
shade = blur(grow(heroes, line), W // 90)[..., None]; back = back * (1 - 0.42 * shade)
for i in range(3): # every group has its own line. A group does not lie on the one before it, only its line
    g = m[..., i]
    if g.max() < 0.5: continue
    edge = np.clip(grow(g, line) - heroes, 0, 1)[..., None]; back = back * (1 - edge) + edge
k = heroes[..., None]; a = back * (1 - k) + a * k
if os.path.exists(os.path.join(home, name + ".front.png")): a = over(a, load("front", "rgba"))
out = (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8).tobytes()
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % SIZE, "-i", "-", os.path.join(home, name + ".png")], input=out, check=True)
