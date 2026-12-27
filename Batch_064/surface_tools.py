"""Shared helpers for the tileable surfaces of Batch_064. Everything is computed with numpy; no photos, scans or outside images.
Images are n x n, rows run DOWN the wall (so water runs towards larger rows). All lengths in metres, heights in millimetres."""
import math, os
import numpy as np
from orra_core import fbm, tnoise, sstep, mix, ramp, col, worley, warp, blur, pebble_layer, split_len
from orra_flora import worley2
from orra_surfaces import grid, done, shade, const, hsh, stamp, cracks, cells, cell_map, decal, HEIGHT_MM

def blocks(n, size, rows, wmin, wmax, seed, wob=0., freq=9, minoff=.12, vertical=False):
    """Rows of blocks on a periodic tile. Returns a dict: D distance to the block edge, I random value per block, u v local coordinates in metres from the block's centre, w h block size, r row number."""
    X, Y = grid(n); X, Y = (X * size + wob * fbm(n, freq, freq, 4, seed + 1)) % size, (Y * size + wob * fbm(n, freq, freq, 4, seed + 2)) % size
    if vertical: X, Y = Y, X
    g = np.random.default_rng(seed); cy = np.r_[0, np.cumsum(rows)].astype(float); cy *= size / cy[-1]; R = np.clip(np.searchsorted(cy, Y, "right") - 1, 0, len(rows) - 1)
    o = {k: np.zeros((n, n), np.float32) for k in ("D", "I", "u", "v", "w", "h")}; prev = []
    for r in range(len(rows)):
        for _ in range(80):                                                                   # joints of neighbouring rows must not line up
            w = np.array(split_len(size, wmin, wmax, g)); e = np.r_[0, np.cumsum(w)]; e *= size / e[-1]; off = g.uniform(0, size); J = (e[:-1] + off) % size
            if not prev or min(min(abs(a - b), size - abs(a - b)) for a in J for b in prev) > minoff * wmin: break
        prev = list(J); m = R == r; x = (X[m] - off) % size; c = np.clip(np.searchsorted(e, x, "right") - 1, 0, len(w) - 1); a, b = e[c], e[c + 1]; y0, y1 = cy[r], cy[r + 1]
        o["D"][m] = np.minimum(np.minimum(x - a, b - x), np.minimum(Y[m] - y0, y1 - Y[m])); o["I"][m] = g.random(len(w))[c]; o["u"][m] = x - (a + b) / 2; o["v"][m] = Y[m] - (y0 + y1) / 2; o["w"][m] = b - a; o["h"][m] = y1 - y0
    o["r"] = R; return o

def stones(n, size, items, H, p=2.6, q=2.4, wob=.05, seed=1):
    """Sets single stones into a bed. items: (cx, cy, half length a, half width b, angle, height mm, base mm). Returns height, random id per stone (-1 = bed) and rad (0 middle .. 1 rim)."""
    g = np.random.default_rng(seed); px = n / size; H = H.astype(np.float32).copy(); ID = np.full((n, n), -1., np.float32); RAD = np.ones((n, n), np.float32)
    for cx, cy, a, b, th, h, base in items:
        k = int(max(a, b) * px * 1.18) + 2; ix_, iy_ = int(cx * px), int(cy * px); k = min(k, n // 2 - 1); xs, ys = np.arange(ix_ - k, ix_ + k + 1), np.arange(iy_ - k, iy_ + k + 1); dx, dy = ((xs + .5) / px - cx)[None, :], ((ys + .5) / px - cy)[:, None]
        c, s = math.cos(th), math.sin(th); u, v = (dx * c + dy * s) / a, (-dx * s + dy * c) / b; t = np.arctan2(v, u); p1, p2 = g.uniform(0, 6.28, 2); rad = (np.abs(u) ** p + np.abs(v) ** p) ** (1 / p) * (1 + wob * np.sin(2 * t + p1) + wob * .7 * np.sin(3 * t + p2)); e1, e2 = g.normal(0, .10, 2)
        hh = base + h * np.clip(1 - np.clip(rad, 0, 1) ** q, 0, 1) ** .5 + h * (e1 * u + e2 * v) * (rad < 1); ix = np.ix_(ys % n, xs % n); m = (rad < 1) & (hh > H[ix]); H[ix] = np.where(m, hh, H[ix]); ID[ix] = np.where(m, g.random(), ID[ix]); RAD[ix] = np.where(m, rad, RAD[ix])
    return H, ID, RAD

def strokes(n, count, seed, length, width, angle=None, spread=.4, bend=.0):
    """Thin hairs, roots, straws or scratches: returns a mask 0..1 and a random value per stroke. length and width in pixels."""
    g = np.random.default_rng(seed); M = np.zeros((n, n), np.float32); I = M.copy()
    for _ in range(count):
        L = g.uniform(*length); w = g.uniform(*width); a = g.uniform(0, np.pi) if angle is None else g.normal(angle, spread); x, y = g.uniform(0, n, 2); m = max(3, int(L / max(.6, w * .5))); da = g.normal(0, bend); s = np.linspace(-.5, .5, m); A = a + da * s * 2 + (g.normal(0, bend * .5) * np.sin(s * 7)); st = L / m; px = x + np.cumsum(np.cos(A)) * st; py = y + np.cumsum(np.sin(A)) * st; k = int(w) + 2; val = g.random(); o = np.arange(-k, k + 1)
        for qx, qy, t in zip(px, py, s): ww = w * (1 - (2 * abs(t)) ** 4 * .7); d = np.hypot((np.floor(qx) + o + .5 - qx)[None], (np.floor(qy) + o + .5 - qy)[:, None]); ix = np.ix_((int(qy) + o) % n, (int(qx) + o) % n); a_ = sstep(ww * .5 + .7, ww * .5 - .5, d); up = a_ > M[ix]; M[ix] = np.maximum(M[ix], a_); I[ix] = np.where(up, val, I[ix])
    return M, I

def drops(n, count, seed, rmin, rmax, power=2.): g = np.random.default_rng(seed); return [(*g.uniform(0, n, 2), rmin + (rmax - rmin) * g.random() ** power, *g.random(3)) for _ in range(count)]
def runs(src, steps, step, grow=1.35, s0=2.):
    """Run-off: the mask is smeared downwards, wider and paler with every step."""
    out = src.copy(); s = s0
    for k in range(1, steps + 1): out = np.maximum(out, np.roll(blur(src, s), int(step * k), 0) * min(1., s ** .9) * (1 - k / (steps + 1)) ** 1.2); s *= grow if s < 9 else 1.04
    return np.clip(out, 0, 1)
def read_h(path):
    """Height map (0..1, first row = top of the picture) read back with Blender, for the raised sample panels."""
    import bpy; im = bpy.data.images.load(path, check_existing=False); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.colorspace_settings.name = "Non-Color"; im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(h, w, 4)[::-1, :, 0]
