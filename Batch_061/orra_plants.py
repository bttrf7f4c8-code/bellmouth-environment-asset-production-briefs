"""ORRA plant parts for planters, beds and crops. Taken over from Batch_007."""
import math, numpy as np
from orra_core import *
from orra_flora import *

def path(seed, pts, wob=.04, n=None):
    """Smooth line through pts, sampled densely, with a little irregularity."""
    p = np.asarray(pts, float); q = crom(p, 6); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; m = n or max(4, int(s[-1] / .22)); t = np.linspace(0, s[-1], m); q = np.stack([np.interp(t, s, q[:, k]) for k in range(3)], 1); w = np.sin(np.pi * np.linspace(0, 1, m))[:, None]
    return q + w * np.stack([noise3(q * .9 + seed % 91 + 7 * k, k) for k in range(3)], 1) * wob

def rosette(b, seed, n, L, W, cell, tpl, tilt, bend, stem=.0, rows=6, center=(0, 0, 0), crown=None, cup=0., stalkcell="stalk_green", droop=.35, jitter=.18, sizes=(.7, 1.1), shade=.25):
    """Leaves from one root on curved stalks."""
    g = np.random.default_rng(seed); c0 = np.asarray(center, float); pos, d, u, ln = [], [], [], []
    for k in range(n):
        a = k * GOLD + g.normal(0, jitter); f = k / max(n - 1, 1); th = np.interp(f, [0, 1], tilt) + g.normal(0, .06); sz = np.interp(f, [0, 1], sizes[::-1]) * g.uniform(.85, 1.12); S = stem * sz; h = np.array([math.cos(a), math.sin(a), 0]); q = arc(c0 + h * .012, a, th, bend, S, 5) if S > .02 else np.array([c0 + h * .01] * 2)
        if S > .02: limb(b, q, np.linspace(.0045, .0030, 5) * (W / .12) ** .5, ATLAS, key_seed(seed, k), seg=4, cell=CELL[stalkcell], k_sp=99, sp=(.10, .2), sway=(0, .5), phase=k / n); t = th + bend
        else: t = th
        pos.append(q[-1]); d.append(h * math.sin(t + .25) + UP * math.cos(t + .25)); u.append(UP * math.sin(t + .25) - h * math.cos(t + .25)); ln.append(sz)
    ln = np.array(ln); leaves(b, np.array(pos), np.array(d), np.array(u), L * ln, W * ln, CELL[cell], tpl, droop * g.uniform(.7, 1.3, n), np.array(d) * .3 + UP, .35, shade * (1 - np.linspace(1, 0, n) * .6), .45, np.arange(n) / n, g.random(n), curl=cup); return np.array(pos)

FINE = leaf_shape([.05, .16, .32, .52, .72, .88], [.20, .39, .50, .46, .30, .15], .16)

def flower(b, c, up, R, n, cell, seed, eye=.25, tpl=LEAF8, cup=.45, phase=0., wide=.75, droop=.3):
    """Simple open flower: n petals round an ochre eye."""
    g = np.random.default_rng(seed); up = nrm(np.asarray(up, float)); x = nrm(np.cross(up, [.2, .9, .1])); y = np.cross(up, x); a = np.arange(n) * 2 * np.pi / n + g.uniform(0, 6); o = x * np.cos(a)[:, None] + y * np.sin(a)[:, None]; leaves(b, c + o * R * .10, nrm(o + up * cup), nrm(up - o * cup), R * g.uniform(.9, 1.08, n), R * wide, CELL[cell], tpl, droop, up, .4, .02, .85, phase, np.full(n, g.random())); ball(b, c + up * R * .10, R * eye, "flower_eye", seed, 1, .6, 0, phase, .85)

def tuft(b, seed, n, R, H, cell="grass_coast", w=.006, tilt=.5, seg=3): g = np.random.default_rng(seed); p, a = disc(seed, n, R); blades(b, p - UP * .01, a + g.normal(0, .6, n), g.uniform(.03, tilt, n), g.uniform(.3, 1.3, n), g.uniform(.5, 1.1, n) * H, g.uniform(.7, 1.3, n) * w, CELL[cell], seed + 1, seg)

def stalks(b, seed, n, R, H, cell="stalk_green", r=.0016, tilt=.25, bend=.3):
    """n flower stalks; returns top points, directions and phases."""
    g = np.random.default_rng(seed); p, a = disc(seed, n, R); T, D, PH = [], [], []
    for k in range(n): c = arc(p[k], a[k] + g.normal(0, .5), g.uniform(0, tilt), g.uniform(-.1, bend), g.uniform(*H), 6); f = g.random(); limb(b, c, np.linspace(r, r * .6, 6), ATLAS, key_seed(seed, k), seg=3, cell=CELL[cell], k_sp=99, sp=(.07, .15), sway=(0, .85), phase=f); T.append(c); D.append(nrm(c[-1] - c[-2])); PH.append(f)
    return T, D, PH

def ivy_leaves(b, seed, p, out, g, size=(.045, .085), phase=0., hang=.8):
    n = len(p); out = np.broadcast_to(out, (n, 3)); s = np.cross(out, UP); lat = g.normal(0, .8, n)[:, None]; d = nrm(-UP * hang + s * lat + out * .35); L = g.uniform(*size, n); base = p + out * g.uniform(.012, .035, n)[:, None] + g.normal(0, .02, (n, 3)) * (1 - np.abs(out)); spikes(b, p, base, .0011, CELL["stalk_green"], .3, .1, phase, seed); leaves(b, base, d, out + UP * .45 + g.normal(0, .22, (n, 3)), L, L * .92, np.where(g.random(n) < .9, CELL["ivy"], CELL["shrub"]), LEAF_IVY, .15, out + UP * .3, .4, .15, .25, phase, g.random(n))
