"""Runway slabs that were repaired: tar in the joints and cracks, a tar patch, a poured new corner. Same 5 x 5 m grid as ORRA-1412 of Batch_070."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_core import finish, fbm, sstep, mix, ramp, col, register_material
from kit_tint import tint_instance
from way_base import res, box_hull
A = np.array; UP = A([0, 0, 1.]); V = lambda *q: A(q, float); SL = 5.
def canvas(n, s): return None, fbm(n, 4, 4, 5, s), fbm(n, 22, 22, 4, s + 200), fbm(n, 120, 120, 3, s + 400)
def ccw(p): x, y = p.T; return p if (x * np.roll(y, -1) - np.roll(x, -1) * y).sum() > 0 else p[::-1]
def tex_concrete(out, n=1024):
    """Old poured concrete: fine sand, exposed pebbles, water stains and hair cracks."""
    w, lo, mid, fine = canvas(n, 1741); peb = fbm(n, 90, 90, 2, 1742); s = sstep(.26, .42, peb); crack = np.abs(fbm(n, 4, 4, 5, 1743)); cr = sstep(.012, .002, crack) * sstep(-.05, .18, fbm(n, 3, 3, 2, 1744)); st = sstep(.05, .45, fbm(n, 3, 3, 4, 1745))
    t = np.clip(.5 + .22 * lo + .22 * mid + .18 * fine, 0, 1); rgb = ramp(t, [(0, (.150, .140, .125)), (.5, (.250, .235, .210)), (1, (.340, .322, .290))]); rgb = mix(rgb, col(.36, .33, .28), s * .45); rgb = mix(rgb, col(.115, .105, .092), st * .38); rgb = mix(rgb, col(.045, .042, .036), cr * .85)
    finish(out, "RunwayConcrete", 2., rgb, mid * .25 + fine * .35 + s * .35 - cr * 1.2, .88 - .12 * st * .4 + .04 * fine, ao_px=(2, 5))
CONC = register_material("M_BM_RunwayConcrete", 2., tex_concrete); TAR = tint_instance(CONC, "Tar", (.17, .16, .16), False); NEWC = tint_instance(CONC, "Fresh", (1.28, 1.24, 1.18), False)
def slab(b, x0, x1, y0, y1, seed, z=0., t=.22, sag=(0, 0), tilt=0., poly=None, r=.012, CONC=CONC):
    """Concrete slab with worn edges; the surface stays flat inside so that slabs meet without a step."""
    p = np.array(poly if poly is not None else [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float); p = ccw(p); c = p.mean(0); q = p + (c - p) / np.linalg.norm(c - p, axis=1)[:, None] * r * 1.6; rg = np.random.default_rng(seed); o = rg.random(2); T = TILE_M[CONC]; n = len(p); zf = lambda P: z + tilt * (P[:, 0] - x0) + sag[0] * (P[:, 1] - y0) / max(y1 - y0, .1); V_ = np.vstack([np.c_[q, zf(q)], np.c_[p, zf(p) - r], np.c_[p, np.full(n, z - t)]]); i = np.arange(n); j = (i + 1) % n; ed = np.linalg.norm(p[j] - p[i], axis=1); s = np.r_[0, np.cumsum(ed)]
    C = [.05, .06, .45, rg.uniform(.42, .58)]; Fq = np.vstack([np.stack([i + n, j + n, j, i], 1), np.stack([i + 2 * n, j + 2 * n, j + n, i + n], 1)]); Uq = np.stack([np.stack([np.c_[s[:-1], 0 * i + h0], np.c_[s[1:], 0 * i + h0], np.c_[s[1:], 0 * i + h1], np.c_[s[:-1], 0 * i + h1]], 1) for h0, h1 in ((-.02, 0), (-t, -.02))]).reshape(-1, 4, 2) / T + o; b.add(V_, Fq, Uq, C, CONC); k = np.arange(1, n - 1); f = np.stack([0 * k, k, k + 1], 1); b.add(np.c_[q, zf(q)], f, q[f] / T + (o if poly is None else 0), C, CONC); b.add(np.c_[p, np.full(n, z - t)], f[:, ::-1], p[f[:, ::-1]] / T, C, CONC)
def seal(b, P, w, seed, h=.0045):
    """Poured tar along a line: a flat bead with uneven edges, a few drips beside it."""
    g = np.random.default_rng(seed); P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(4, int(s[-1] / .045)); u = np.linspace(0, s[-1], n); q = np.stack([np.interp(u, s, P[:, j]) for j in (0, 1)], 1); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; m = np.stack([-d[:, 1], d[:, 0]], 1); e = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / 2. + .15); l, r = [w / 2 * e * (1 + .45 * noise3(np.c_[u * 7, u * 0 + k, u * 0], seed % 83) + g.normal(0, .10, n)).clip(.3, 1.9) for k in (0, 5)]
    rows = [np.c_[q + m * l[:, None], 0 * u - .004], np.c_[q + m * l[:, None] * .86, 0 * u + h], np.c_[q, 0 * u + h * 1.25], np.c_[q - m * r[:, None] * .86, 0 * u + h], np.c_[q - m * r[:, None], 0 * u - .004]]; X_ = np.stack(rows, 1).reshape(-1, 3); I = np.arange(5 * n).reshape(n, 5); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4)[:, ::-1]; nn = np.cross(X_[F[:, 1]] - X_[F[:, 0]], X_[F[:, 2]] - X_[F[:, 0]])[:, 2].sum(); F = F if nn > 0 else F[:, ::-1]; b.add(X_, F, X_[:, :2][F] / TILE_M[TAR], [.30, 0, .3, .5], TAR)
    for _ in range(int(s[-1] * 1.6)):
        i = int(g.integers(1, n - 1)); c = q[i] + m[i] * g.choice([-1, 1]) * w * g.uniform(.9, 2.2); R = g.uniform(.006, .022); a = np.arange(9) * 2 * np.pi / 9; ring_ = np.stack([c[0] + R * np.cos(a) * g.uniform(.7, 1.3), c[1] + R * np.sin(a), 0 * a - .001], 1); X_ = np.vstack([ring_, [[*c, .0028]]]); F = np.stack([np.arange(9), (np.arange(9) + 1) % 9, np.full(9, 9)], 1); b.add(X_, F, X_[:, :2][F] / TILE_M[TAR], [.30, 0, .3, .5], TAR)
def sheet(b, poly, h, seed, mat):
    """Thin patch rolled out on the concrete, its edge feathered down."""
    p = ccw(A(poly, float)); g = np.random.default_rng(seed); q = []
    for i in range(len(p)): a, c = p[i], p[(i + 1) % len(p)]; k = max(2, int(np.linalg.norm(c - a) / .06)); q += [a + (c - a) * t + g.normal(0, .006, 2) for t in np.arange(k) / k]
    q = A(q); c = q.mean(0); n = len(q); rings = [(1., -.004), (.975, h * .7), (.93, h), (.60, h * 1.08), (.30, h * 1.05)]; X_ = np.vstack([np.c_[c + (q - c) * f, np.full(n, z) + (0 if i < 1 else g.normal(0, .0006, n))] for i, (f, z) in enumerate(rings)] + [[[*c, h]]]); i = np.arange(n); j = (i + 1) % n; F = np.vstack([np.stack([k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i], 1) for k in range(4)]); T = np.stack([4 * n + i, 4 * n + j, 0 * i + 5 * n], 1); b.add(X_, F, X_[:, :2][F] / TILE_M[mat], [.15, 0, .35, .5], mat); b.add(X_[4 * n:], T - 4 * n, X_[:, :2][T] / TILE_M[mat], [.15, 0, .3, .5], mat)
def crackline(seed, a, c, n=9, amp=.10): g = np.random.default_rng(seed); t = np.linspace(0, 1, n); a, c = A(a, float), A(c, float); m = A([-(c - a)[1], (c - a)[0]]) / np.linalg.norm(c - a); return a + (c - a) * t[:, None] + m * (g.normal(0, amp, n) * np.sin(np.pi * t))[:, None]
CONNS = [("start", (0, 0, 0), (-1, 0, 0)), ("end", (SL, 0, 0), (1, 0, 0)), ("side_right", (SL / 2, -SL / 2, 0), (0, -1, 0)), ("side_left", (SL / 2, SL / 2, 0), (0, 1, 0))]
def out(b, close, notes): return res(b, [box_hull(0, SL, -SL / 2, SL / 2, -.22, 0)], pivot="middle of the start edge, z = 0 at the running surface, runway along +X", connections=CONNS, module=(SL, SL, 0), view=dict(az=-125, fill=.80, eye=2.6, ring=False, ground_z=-.26), close=close, notes=notes)
def quarters(b, seed, skip=()): g, e = .008, SL / 2; [slab(b, x0 + g, x0 + e - g, y0 + g, y0 + e - g, key_seed(seed, x0, y0)) for x0 in (0, e) for y0 in (-e, 0) if (x0, y0) not in skip]; block(b, (SL - .06, SL - .06, .05), (e, 0, -.195), np.eye(3), CONC, key_seed(seed, "bed"), r=.005, step=2., amp=0., grime=1.)
def tarred(seed):
    b = Buf(); e = SL / 2; quarters(b, seed); seal(b, [(.02, 0), (SL - .02, 0)], .050, key_seed(seed, 1)); seal(b, [(e, -e + .02), (e, -.03)], .050, key_seed(seed, 2)); seal(b, [(e, .03), (e, e - .02)], .050, key_seed(seed, 3)); seal(b, crackline(key_seed(seed, 4), (.06, 1.55), (2.44, .72)), .034, key_seed(seed, 5)); seal(b, crackline(key_seed(seed, 6), (2.60, -1.0), (4.3, -2.44), 8, .09), .030, key_seed(seed, 7)); seal(b, crackline(key_seed(seed, 8), (3.42, -1.62), (4.94, -.62), 7, .07), .028, key_seed(seed, 9))
    return out(b, dict(at=(1.6, .9, 0), dist=2.8, az=-125, pitch=26), "Runway slabs with tar poured into the joints and over three cracks. Nothing stands higher than 6 mm.")
def patched(seed):
    b = Buf(); e = SL / 2; g = .008; quarters(b, seed, ((0, -e),)); slab(b, 0, 0, 0, 0, key_seed(seed, "o"), poly=[(1.02, -1.70), (1.30, -e + g), (e - g, -e + g), (e - g, -g), (g, -g), (g, -1.52)])          # starts at the inward corner, or the fan of its faces folds over
    slab(b, 0, 0, 0, 0, key_seed(seed, "n"), z=-.002, poly=[(g, -1.545), (1.005, -1.725), (1.275, -e + g), (g, -e + g)], CONC=NEWC); seal(b, [(.02, -1.532), (1.012, -1.712), (1.287, -e + .02)], .030, key_seed(seed, 1)); sheet(b, [(3.05, .55), (4.35, .42), (4.52, 1.62), (3.72, 1.86), (2.96, 1.50)], .008, key_seed(seed, 2), TAR); seal(b, [(e, .03), (e, e - .02)], .046, key_seed(seed, 3)); seal(b, crackline(key_seed(seed, 4), (4.45, 1.55), (4.96, 2.30), 5, .04), .028, key_seed(seed, 5))
    return out(b, dict(at=(3.7, 1.0, 0), dist=2.8, az=-125, pitch=26), "Runway slabs with a rolled tar patch, a corner poured anew in paler concrete and one tarred joint. Nothing stands higher than 9 mm.")
