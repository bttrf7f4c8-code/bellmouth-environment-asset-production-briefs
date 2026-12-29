"""Shared parts of the wayfinding set (ORRA-0481 to 0500): sign paint, writing fields, map sheet, flag cloth, boards."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_rooms import *
from orra_textiles import *
from orra_textiles import vcol
from orra_cargo import *
from orra_letters import *

def tex_field(out, n=1024):
    """Writing field: bone-white paint, one picture for the whole panel (UV 0 to 1). Thin brush marks, darker towards the frame. Put your own text or picture in its place."""
    g = np.linspace(0, 1, n, dtype=np.float32); X_, Y_ = np.meshgrid(g, g); e = np.minimum(np.minimum(X_, 1 - X_), np.minimum(Y_, 1 - Y_)); lo, mid, br, fine = fbm(n, 3, 3, 5, 2011), fbm(n, 12, 12, 5, 2012), fbm(n, 4, 110, 3, 2013), fbm(n, 200, 200, 2, 2014); t = np.clip(.62 + .16 * lo + .10 * mid + .10 * br + .05 * fine, 0, 1); rgb = ramp(t, [(0, (.500, .470, .400)), (.6, (.690, .660, .580)), (1, (.780, .755, .680))]); d = sstep(.09, .0, e + .03 * mid); rgb = mix(rgb, rgb * col(.66, .60, .52), d * .6); sp = sstep(.40, .48, fbm(n, 40, 40, 3, 2015) + .25 * d); rgb = mix(rgb, rgb * col(.70, .56, .42), sp * .45); finish(out, "SignField", 1., rgb, br * .22 + mid * .12, .62 + .08 * mid + .12 * d, ao_k=.5, ao_px=(2, 6))
def tex_mapsheet(out, n=1024):
    """Town chart drawn for this set: a made-up stretch of coast, NOT the layout of Bellmouth. Swap the picture when the map is final. No writing."""
    A_ = 1.5; g = np.linspace(0, 1, n, dtype=np.float32); X_, Y_ = np.meshgrid(g * A_, g); r = np.random.default_rng(2021); lo, mid, fine = fbm(n, 4, 4, 5, 2022), fbm(n, 24, 24, 4, 2023), fbm(n, 220, 220, 2, 2024); w1 = fbm(n, 5, 4, 5, 2025)
    coast = .735 + .10 * np.sin(X_ * 3.0 + .5) - .11 * np.exp(-((X_ - .80) / .17) ** 2) + .045 * w1; d = Y_ - coast; sea = d > 0; paper = ramp(np.clip(.6 + .2 * lo + .14 * mid + .07 * fine, 0, 1), [(0, (.560, .500, .385)), (.6, (.715, .665, .545)), (1, (.800, .765, .655))]); rgb = mix(paper, paper * col(.66, .78, .80), sea * .85); ink = np.zeros((n, n), np.float32); px = 1. / n
    ln = lambda q, w: sstep(w + px, w - px * .5, np.abs(q)); ink = np.maximum(ink, ln(d, .0022))
    for k, a in ((.016, .55), (.034, .40), (.056, .28), (.084, .18)): ink = np.maximum(ink, ln(d - k, .0010) * a)
    rx = 1.10 + .10 * np.sin(Y_ * 7.5) + .03 * np.sin(Y_ * 17 + 1); rw = .012 + .020 * Y_ ** 2; land = ~sea; riv = land & (np.abs(X_ - rx) < rw); rgb = mix(rgb, paper * col(.66, .78, .80), riv * .85); ink = np.maximum(ink, ln(np.abs(X_ - rx) - rw, .0013) * land)
    h = .55 * np.exp(-(((X_ - .26) / .30) ** 2 + ((Y_ - .13) / .22) ** 2)) + .35 * np.exp(-(((X_ - 1.38) / .20) ** 2 + ((Y_ - .10) / .20) ** 2)) + .05 * w1; gy, gx = np.gradient(h); gm = np.hypot(gx, gy) * n + 1e-4
    for c in np.arange(.10, .60, .065): ink = np.maximum(ink, sstep(.0016, .0006, np.abs(h - c) / gm) * land * .55)
    roads = [[(-.02, .47), (.22, .50), (.45, .52), (.66, .50), (.90, .53), (1.08, .50), (1.52, .42)], [(.44, .52), (.50, .38), (.47, .22), (.56, -.02)], [(.66, .50), (.72, .56), (.80, .615)], [(.90, .53), (.92, .38), (.86, .26), (.90, .12)], [(.22, .50), (.26, .62), (.30, .70)], [(.47, .22), (.66, .25), (.86, .26)], [(1.08, .50), (1.22, .56), (1.36, .60)], [(.50, .38), (.70, .385), (.92, .38)]]; dist = np.full((n, n), 9., np.float32)
    for R in roads:
        for a, b_ in zip(R[:-1], R[1:]): a, b_ = A(a), A(b_); v = b_ - a; t = np.clip(((X_ - a[0]) * v[0] + (Y_ - a[1]) * v[1]) / (v @ v), 0, 1); dist = np.minimum(dist, np.hypot(X_ - a[0] - t * v[0], Y_ - a[1] - t * v[1]))
    dist = dist + .003 * mid; rd = (dist < .0085) & land; rgb = mix(rgb, paper * 1.06, rd * 1.); ink = np.where(rd, 0, ink); ink = np.maximum(ink, ln(dist - .0085, .0009) * land * .8); hs = np.zeros((n, n), np.float32); clay = np.zeros((n, n), np.float32)
    for R in roads:                                                                          # houses along the roads
        for a, b_ in zip(R[:-1], R[1:]):
            a, b_ = A(a), A(b_); v = b_ - a; L = np.linalg.norm(v); v = v / L; m = A([-v[1], v[0]])
            for s in np.arange(.02, L - .01, .030):
                for q in (-1, 1):
                    if r.random() < .30: continue
                    c = a + v * (s + r.uniform(-.004, .004)) + m * q * r.uniform(.024, .034); i, j = int(c[1] * n), int(c[0] / A_ * n)
                    if not (6 < i < n - 6 and 6 < j < n - 6) or sea[min(i + 20, n - 1), j] or riv[i, max(j - 10, 0):j + 10].any() or dist[i, j] < .017: continue
                    u, w = (X_ - c[0]) * v[0] + (Y_ - c[1]) * v[1], (X_ - c[0]) * m[0] + (Y_ - c[1]) * m[1]; bx = np.maximum(np.abs(u) - r.uniform(.006, .011), np.abs(w) - r.uniform(.005, .008)); hs = np.maximum(hs, (bx < 0) * r.uniform(.5, 1.)); ink = np.maximum(ink, ln(bx, .0010))
    rgb = mix(rgb, col(.52, .25, .16), hs * .75)
    for _ in range(210):                                                                     # trees
        x, y = r.uniform(.03, A_ - .03), r.uniform(.03, .66); i, j = int(y * n), int(x / A_ * n)
        if sea[min(i + 12, n - 1), j] or riv[i, j] or dist[i, j] < .045 or hs[max(i - 9, 0):i + 9, max(j - 7, 0):j + 7].any(): continue
        ink = np.maximum(ink, ln(np.hypot(X_ - x, Y_ - y) - r.uniform(.0045, .0075), .0008) * .75)
    pier = np.minimum.reduce([np.maximum(np.abs(X_ - x) - .006, np.abs(Y_ - y0) - .055) for x, y0 in ((.70, .705), (.80, .72), (.90, .715))]); rgb = mix(rgb, paper, (pier < 0) * 1.); ink = np.maximum(ink, ln(pier, .0011)); q = np.hypot(X_ - 1.33, Y_ - .845); an = np.arctan2(Y_ - .845, X_ - 1.33); star = q - .062 * (.35 + .65 * np.abs(np.cos(2 * an)) ** 6); ink = np.maximum(ink, np.maximum(ln(q - .078, .0012), ln(star, .0013))); ink = np.maximum(ink, (star < 0) * (np.sin(an * 4) > 0) * .9); half = (np.hypot(X_ - 1.33 - .098, Y_ - .845) < .012); rgb = mix(rgb, col(.60, .36, .12), half * .9)
    e = np.minimum(np.minimum(X_, A_ - X_), np.minimum(Y_, 1 - Y_)); ink = np.maximum(ink * (e > .030), np.maximum(ln(e - .030, .0018), ln(e - .020, .0009))); tick = ((X_ * 20 % 1 < .5) ^ (Y_ * 20 % 1 < .5)) & (e > .021) & (e < .029); ink = np.maximum(ink, tick * .8); rgb = np.where((e < .030)[..., None], paper, rgb); fade = 1 - .28 * sstep(.0, .5, lo); st = sstep(.12, .5, fbm(n, 6, 6, 5, 2026)); rgb = mix(rgb, rgb * col(.82, .74, .60), st * .4); finish(out, "MapSheet", 1., mix(rgb, col(.130, .125, .140), ink * .85 * fade), mid * .1, .80 + .05 * mid, ao_k=.4, ao_px=(2, 4))
def tex_flag(out, n=1024):
    """Civic flag, UV 0 to 1 on a cloth of 3 to 2: low sun over two waves on slate blue, clay-red band at the hoist. Same mark as on the lectern, the ferry and the station."""
    A_ = 1.5; g = np.linspace(0, 1, n, dtype=np.float32); u, v = np.meshgrid(g, g); w = canvas(n, 2031)[0]; lo, mid = fbm(n, 4, 4, 4, 2032), fbm(n, 14, 14, 4, 2033); x, y = u * A_, 1 - v; cx, cy = .84, .52; dx, dy = x - cx, y - cy; aa = .0022; rgb = np.broadcast_to(col(.150, .225, .268), (n, n, 3)).copy(); cream, clay = col(.720, .665, .535), col(.400, .140, .092); band_ = sstep(.262 + aa, .262 - aa, x); rgb = mix(rgb, clay, band_); rgb = mix(rgb, cream, sstep(.012, .009, np.abs(x - .280)))
    R = np.hypot(dx, dy); ang = np.arctan2(dy, dx); sun = sstep(.150 + aa, .150 - aa, R) * sstep(-aa, aa, dy); ray = np.zeros((n, n), np.float32)
    for a in np.radians(np.linspace(14, 166, 7)): t = dx * math.cos(a) + dy * math.sin(a); s = -dx * math.sin(a) + dy * math.cos(a); ray = np.maximum(ray, sstep(.0125, .0095, np.abs(s) + np.maximum(t - .255, 0) * .5) * sstep(.180, .184, t) * sstep(.292, .288, t))
    wv = np.zeros((n, n), np.float32)
    for y0, hw in ((-.075, .33), (-.165, .25)): wv = np.maximum(wv, sstep(.0175, .0145, np.abs(dy - y0 - .026 * np.sin(dx * 19))) * sstep(hw + aa, hw - aa, np.abs(dx)))
    rgb = mix(rgb, cream, np.maximum(np.maximum(sun, ray), wv)); seam = np.minimum(np.minimum(x, A_ - x), np.minimum(y, 1 - y)); st = sstep(.0032, .0016, np.abs(seam - .018)) * (np.sin((x + y) * 420) > -.1); rgb = rgb * (.86 + .10 * w + .10 * lo + .07 * mid)[..., None]; rgb = mix(rgb, rgb * 1.5, st * .6); rgb = mix(rgb, rgb * col(1.10, 1.06, 1.0), sstep(.9, 1.5, x) * .35); finish(out, "CivicFlag", 1.5, rgb, w * .14 + (seam < .020) * .5, .88 + .03 * mid, ao_k=.4, ao_px=(2, 4))
FIELD = register_material("M_BM_SignField", 1., tex_field); MAPSHEET = register_material("M_BM_MapSheet", 1., tex_mapsheet); FLAG = register_material("M_BM_CivicFlag", 1.5, tex_flag)
SBLUE = register_material("M_BM_SignPaintBlue", 1., painted("SignPaintBlue", 2041, [(0, (.105, .160, .190)), (.5, (.165, .232, .265)), (1, (.250, .322, .348))], .43)); SGREEN = register_material("M_BM_SignPaintGreen", 1., painted("SignPaintGreen", 2051, [(0, (.120, .170, .125)), (.5, (.195, .255, .185)), (1, (.300, .362, .270))], .43)); RED = register_material("M_BM_PaintRedClay", 1., painted("PaintRedClay", 1521, [(0, (.215, .062, .040)), (.5, (.350, .115, .075)), (1, (.480, .195, .130))], .40))

SK = dict(step=(.14, .05, .05), r=.005, amp=.0010, chips=.002, grime=.40)                        # planed sign timber
SI = dict(r=.0025, step=.12, amp=.0005, grime=.6)
def field(b, c, w, h, seed, n=(0, -1, 0), mat=FIELD, t=.004, tilt=0., back=False):
    """Flat panel whose picture fills the front exactly once (UV 0 to 1, upright, not mirrored). c = centre of the front face."""
    P, nn = plane(c, n, 1., tilt); q = P([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]); V = np.vstack([q, q - nn * t]); u = A([(0, 0), (1, 0), (1, 1), (0, 1)], float); F = [(0, 1, 2, 3), (7, 6, 5, 4)]; U = [u, u[[3, 2, 1, 0]] if not back else u[[2, 3, 0, 1]]]
    for i in range(4): j = (i + 1) % 4; F.append((i, i + 4, j + 4, j)); U.append(A([u[i], u[i] * .98 + .01, u[j] * .98 + .01, u[j]]))
    return b.add(V, A(F), A(U), [0, 0, .12, .5], mat)
def planks(b, w, h, c, n_, seed, mat, t=.034, gap=.003, along="x"):
    """Panel of n_ planks round c, faces on +Y and -Y."""
    c = A(c, float)
    for i in range(n_):
        if along == "x": z = c[2] - h / 2 + (i + .5) * h / n_; beam(b, (c[0] - w / 2, c[1], z), (c[0] + w / 2, c[1], z), t, h / n_ - gap, mat, key_seed(seed, i), **SK)
        else: x = c[0] - w / 2 + (i + .5) * w / n_; beam(b, (x, c[1], c[2] - h / 2), (x, c[1], c[2] + h / 2), w / n_ - gap, t, mat, key_seed(seed, i), up=Y, **SK)
    for i in range(1, n_):                                                                   # loose tongues close the joints, as in a real board wall
        if along == "x": z = c[2] - h / 2 + i * h / n_; beam(b, (c[0] - w / 2 + .006, c[1], z), (c[0] + w / 2 - .006, c[1], z), t * .30, .022, mat, key_seed(seed, "tg", i), grime=.8)
        else: x = c[0] - w / 2 + i * w / n_; beam(b, (x, c[1], c[2] - h / 2 + .006), (x, c[1], c[2] + h / 2 - .006), .022, t * .30, mat, key_seed(seed, "tg", i), up=Y, grime=.8)
    return b
def frame4(b, w, h, c, fw, ft, seed, mat=OILED, over=.0):
    """Rectangular timber frame round an opening of w x h; the head and the sill run through."""
    c = A(c, float)
    for s in (-1, 1): beam(b, c + [-w / 2 - fw - over, 0, s * (h / 2 + fw / 2)], c + [w / 2 + fw + over, 0, s * (h / 2 + fw / 2)], ft, fw, mat, key_seed(seed, "h", s), **SK); beam(b, c + [s * (w / 2 + fw / 2), 0, -h / 2 + .0004], c + [s * (w / 2 + fw / 2), 0, h / 2 - .0004], fw, ft - .003, mat, key_seed(seed, "v", s), up=Y, **SK)
    return b
def footstone(b, x, y, seed, s=.30, h=.16, sink=.05): return block(b, (s, s, h), (x, y, h / 2 - sink), mat=LIME, seed=seed, r=.020, step=.05, amp=.005, chips=.012, moss=.25)
def civic(b, c, s, seed, mat=BRASS, n=(0, -1, 0), free=False):
    """Civic mark of the towns, our own drawing: ring, low sun with rays, two waves. Same as in Batch_013 and Batch_015. s = radius. free = stands free: the rays reach the sun."""
    M = plane(c, n, s); q = PBuf(); raised(q, M, _ring(1.), .11 * s, .09 * s, seed, mat, 0., 8, .02 * s); P, nn = M; e = unit(P([(1, 0)])[0] - P([(0, 0)])[0]); u = np.cross(nn, e); prism(q, A([(.34 * math.cos(t), .02 + .34 * math.sin(t)) for t in np.linspace(0, np.pi, 15)]) * s, (P([(0, 0)])[0] + nn * .055 * s, np.stack([e, u, nn], 1)), .06 * s, mat, seed)
    for i, t in enumerate(np.linspace(.35, np.pi - .35, 5)): raised(q, M, [((.32 if free else .46) * math.cos(t), .02 + (.32 if free else .46) * math.sin(t)), (.70 * math.cos(t), .02 + .70 * math.sin(t))], .075 * s, .06 * s, key_seed(seed, i), mat, 0., 8, .012 * s)
    for y0, w in ((-.22, .84), (-.50, .66)): raised(q, M, [(x, y0 + .07 * math.sin(x * 8.2)) for x in np.linspace(-w, w, 21)], .085 * s, .06 * s, seed + 3, mat, 0., 8, .012 * s)
    return b.merge(q)
def _ring(r, n=41): t = np.linspace(0, 2 * np.pi, n); return [(r * math.cos(a), r * math.sin(a)) for a in t]
def cloth(b, G, mat, seed, t=.0016):
    """Cloth sheet from a grid of points (u along the length, v from bottom to top): two faces with the same picture, UV 0 to 1 once; the back shows it mirrored, like a real flag."""
    nu, nv = G.shape[:2]; du, dv = np.gradient(G, axis=0), np.gradient(G, axis=1); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1)[..., None]; u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); U = np.stack([u, v], -1).reshape(-1, 2); F = grid_faces(nu, nv); m = nu * nv; V = np.vstack([(G + N * t / 2).reshape(-1, 3), (G - N * t / 2).reshape(-1, 3)]); I = np.arange(m).reshape(nu, nv); rim = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; j = np.roll(rim, -1); E_ = np.stack([rim, rim + m, j + m, j], 1); FF = np.vstack([F, F[:, ::-1] + m, E_]); In = U + (.5 - U) * .012; UU = np.concatenate([U[F], U[F[:, ::-1]], np.stack([U[rim], In[rim], In[j], U[j]], 1)]); return b.add(V, FF, UU, vcol(V, seed, .2), mat)
def grass_tufts(b, seed, P, H=.22, n=26, cell="grass_coast"):
    """Small tufts of coarse grass round the foot of a post."""
    for i, (x, y) in enumerate(P): g = np.random.default_rng(key_seed(seed, i)); a = g.uniform(0, 6.283, n); r = .045 * g.uniform(0, 1, n) ** .5; blades(b, np.stack([x + r * np.cos(a), y + r * np.sin(a), 0 * a - .01], 1), a + g.normal(0, .5, n), g.uniform(.05, .55, n), g.uniform(.3, 1.2, n), H * g.uniform(.55, 1.15, n), .007, CELL[cell], key_seed(seed, "g", i), 3)
    return b
