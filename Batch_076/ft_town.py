"""Batch_076: quay front, hillside blocks, edges of the town, warehouses, council hall, farm."""
from ft_base import *
from ft_base import _grid
W_B, D_T, H_T, N_T, ST = 60., 12., 5., 4, 3.2                 # hillside block: width, depth and rise of one terrace, number of terraces, width of the lanes
RISE = H_T / D_T
FAR = "One LOD is enough (Nanite works too); no collision; shadows only where the sun reaches it"
def out(b, mods=None, con=(), notes="", far=150, view=None, grid=10., pivot="", **k):
    return dict(buf=b, hulls=[], sharp=80., grid=grid, pivot=pivot, module=mods, connections=[(n, p, d) for n, p, d in con], view=view or dict(az=-68, pitch=14), lod=FAR, notes=notes + " Backdrop only, not enterable: keep it at least %d m from the player." % far, **k)

def wallq(q, a, c, z0, z1, tint=.4, seed=0, row="p_lime", cap=.0):
    """Masonry face from a to c (as seen from outside, left to right), built from courses of 1.1 m."""
    n = max(1, round((z1 - z0) / 1.1)); L = math.hypot(c[0] - a[0], c[1] - a[1]); g = np.random.default_rng(seed + int(z0 * 10) + 977)
    for i in range(n): za, zb = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; u = g.random() * 24; q.quad([(*a, za), (*c, za), (*c, zb), (*a, zb)], row, u, u + L, 0, 1, tint, .35 + .4 * (i == 0))
def pave(q, x0, x1, y0, y1, z, tint=.35, z1=None):
    """Paving in strips of 1.5 m, so that the slabs keep their size."""
    n = max(1, round((y1 - y0) / 1.5)); z1 = z if z1 is None else z1
    for i in range(n): a, c = i / n, (i + 1) / n; u = (i * 7.3 + 3 * z) % 24; q.quad([(x0, y0 + (y1 - y0) * a, z + (z1 - z) * a), (x1, y0 + (y1 - y0) * a, z + (z1 - z) * a), (x1, y0 + (y1 - y0) * c, z + (z1 - z) * c), (x0, y0 + (y1 - y0) * c, z + (z1 - z) * c)], "p_lime", u, u + x1 - x0, 0, 1, tint + .1 * (i % 2), .6)
def steps(q, x0, x1, y0, y1, z0, z1, n=10):
    for i in range(n): ya, za, zb = y0 + (y1 - y0) * i / n, z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; q.quad([(x0, ya, za), (x1, ya, za), (x1, ya, zb), (x0, ya, zb)], "p_lime", 0, x1 - x0, 0, .5, .3, .7); q.quad([(x0, ya, zb), (x1, ya, zb), (x1, y0 + (y1 - y0) * (i + 1) / n, zb), (x0, y0 + (y1 - y0) * (i + 1) / n, zb)], "p_lime", 0, x1 - x0, .3, .9, .7, .3)
def parapet(q, x0, x1, y, z, h=.9, t=.4, tint=.5): q.box(x0, x1, y, y + t, z, z + h, "p_lime", tint, .5)
WALLS = ("cream", "lime", "rose", "grey", "cream", "lime", "cream", "rose"); ROOFS = ("clay", "clay", "slate", "clay", "slate", "clay", "clay")

def quay_row(seed):
    """72 m of harbour front: eight houses of three to five floors behind an 11 m wide quay."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); L = 72.; wallq(q, (0, 0), (L, 0), -4.4, -.35, .3, 5); q.box(0, L, -.12, .9, -.35, 0, "p_lime", .75, .4, k=1); pave(q, 0, L, .9, 11, 0, .3)
    plan = [(3, 4, "cream", "clay"), (4, 3, "lime", "slate"), (2, 4, "rose", "clay"), (3, 5, "cream", "slate"), (4, 3, "lime", "clay"), (2, 3, "grey", "slate"), (3, 4, "rose", "clay"), (3, 4, "cream", "clay")]; x = 0.
    for i, (n, fl, w, r) in enumerate(plan): house(q, (x + 1.5 * n, 11. + (0, .0, .35, .0, .2, .5, 0, .15)[i], 0), 0, n, 10 - .5 * (i % 3), fl, w, r, key_seed(seed, i), drop=1., chim=2 + (i % 3 == 0), lit=.22, bal=.55, awn=.7, dorm=(0, 2, 0, 1, 2, 1, 0, 1)[i], side=(1, 1)); x += 3 * n
    q.at((0, 0, 0)); [q.cone((x, 1.0, 0), .16, .20, .7, "copper", 6, .1) for x in range(4, 72, 8)]
    for x in (10, 34, 58): q.beam((x, 3.0, 0), (x, 3.0, 4.6), .13, "green", .3); q.box(x - .22, x + .22, 2.78, 3.22, 4.6, 5.1, "copper", .2); [q.glow([(x - .17, y, 4.66), (x + .17, y, 4.66), (x + .17, y, 5.02), (x - .17, y, 5.02)] if y < 3 else [(x + .17, y, 4.66), (x - .17, y, 4.66), (x - .17, y, 5.02), (x + .17, y, 5.02)]) for y in (2.76, 3.24)]
    for i in range(5): x = 6 + 14 * i + 3 * g.random(); q.box(x, x + 1.2, 5.2, 6.2, 0, .9 + .5 * g.random(), "timber", .5); q.box(x + 1.3, x + 2.1, 5.4, 6.1, 0, .7, "timber", .7)
    wallq(q, (L, 22), (0, 22), -1, 3, .3, 9); q.out(b); [tree(b, (x, 4.2, 0), 6.5, 2.1, key_seed(seed, "t", x)) for x in (21, 47, 66)]
    return out(b, (72., 22., 0), [("row start", (0, 0, 0), (-1, 0, 0)), ("row end", (L, 0, 0), (1, 0, 0)), ("hill", (0, 22, 3.), (0, 1, 0))], "Harbour front of 72 m; copies follow each other every 72 m. The first hillside block goes on the point 'hill' behind it.", 120, dict(az=-70, pitch=12), pivot="start of the quay edge at quay level (z = 0); the front looks to -Y, the stone face goes down to -4.4 m")

def _terraces(q, W, seed, drop=4., gaps=()):
    """Lanes, retaining walls, parapets and the two side faces of a block."""
    for t in range(N_T):
        y, z = t * D_T, t * H_T; zl = z - (H_T if t else drop); X = [0.]
        for (tt, a, c) in gaps:
            if tt == t: X += [a, c]
        X.append(W)
        for a, c in zip(X[::2], X[1::2]):
            wallq(q, (a, y), (c, y), zl, z, .35, seed + t)
            if t: parapet(q, a, c, y, z)
        pave(q, 0, W, y, y + D_T, z)
        for x, s in ((0., -1), (W, 1)): P = ((x, y + D_T), (x, y)) if s < 0 else ((x, y), (x, y + D_T)); wallq(q, *P, max(zl, -drop), z, .3, seed + 50 + t)
def _row(q, b, g, seed, t, spans, wide=(2, 5), fl=(2, 4), lit=.13, **k):
    """Fills the spans [(x0, x1)] of terrace t with houses side by side."""
    for x0, x1 in spans:
        x = x0; i = 0; last = (0, '', '')
        while x1 - x > 5.9:
            n = int(min((x1 - x) // 3, g.integers(*wide))); n = max(2, n); dy = g.random() * 1.0; hip = n > 3 and g.random() < .35
            while True:          # neighbours never share height and roof or height and wall
                w, r, f_ = WALLS[int(g.integers(8))], ROOFS[int(g.integers(7))], int(g.integers(*fl)) + (g.random() < .3)
                if f_ != last[0] or (w != last[1] and r != last[2]): break
            last = (f_, w, r)
            house(q, (x + 1.5 * n, t * D_T + ST + dy, t * H_T), 0, n, 7.6 - .4 * dy, f_, w, r, key_seed(seed, t, x, i), drop=.3, chim=1 + int(g.random() < .5), lit=lit, bal=.35, awn=.12, dorm=int(g.random() < .4) * (n - 1), side=(int(g.random() < .5), int(g.random() < .5)), hip=hip, pitch=.36 + .2 * g.random()); x += 3 * n + (0 if g.random() < .6 else .8 + 1.4 * g.random()); i += 1
    q.at((0, 0, 0))
def _bedline(q, x0, x1, y, z, tint=.3): q.box(x0, x1, y, y + .5, z, z + .5, "green", tint, .2)
BLOCK = [("block start", (0, 0, 0), (-1, 0, 0)), ("block end", (W_B, 0, 0), (1, 0, 0)), ("next row", (0, N_T * D_T, N_T * H_T), (0, 1, 0))]
PIV = "start corner of the lowest lane (z = 0); the ground goes down to -4 m in front; the hill climbs towards +Y"
def block_dense(seed):
    """Dense quarter: four rows of houses and one long stair."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); G = [(1, 38.2, 41.0), (2, 17.2, 20.0), (3, 38.2, 41.0)]; _terraces(q, W_B, seed, gaps=G)
    for t, a, c in G: steps(q, a, c, t * D_T - 7.4, t * D_T, (t - 1) * H_T, t * H_T); wallq(q, (a, t * D_T), (a, t * D_T - 7.4), (t - 1) * H_T, t * H_T - 1.5, .3, t); wallq(q, (c, t * D_T - 7.4), (c, t * D_T), (t - 1) * H_T, t * H_T - 1.5, .3, t)
    for t, S_ in enumerate((((.4, 37.8), (41.4, 59.6)), ((.4, 16.8), (20.4, 59.6)), ((.4, 37.8), (41.4, 59.6)), ((.4, 24.6), (30.2, 59.6)))): _row(q, b, g, seed, t, S_)
    q.out(b); scrub(b, [(g.uniform(1, 59), t * D_T + (g.uniform(.6, 1.0) if g.random() < .45 else g.uniform(10.9, 11.6)), t * H_T) for t in range(N_T) for _ in range(7)], seed + 77); [tree(b, (x, t * D_T + y, t * H_T), h, r, key_seed(seed, x, t)) for x, t, y, h, r in ((26.2, 3, 6.4, 7.5, 2.5), (28.8, 3, 9., 6.4, 2.1), (3.4, 2, 1.6, 5., 1.5), (55., 1, 1.6, 4.6, 1.4), (12., 0, 1.5, 4.8, 1.5), (47., 3, 1.6, 4.4, 1.4), (33., 2, 1.6, 4.8, 1.5))]
    return out(b, (W_B, N_T * D_T, 0), BLOCK, "Hillside quarter of 60 x 48 m that climbs 20 m in four terraces: rows of houses, lanes, one stair. The three hillside blocks fit side by side and one above the other (0, 48, 20).", 180, dict(az=-66, pitch=16), pivot=PIV)
def block_square(seed):
    """Quarter around a small square with trees and a meeting house."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); G = [(1, 6.0, 8.8), (2, 46.0, 48.8), (3, 6.0, 8.8)]; _terraces(q, W_B, seed, gaps=G)
    for t, a, c in G: steps(q, a, c, t * D_T - 7.4, t * D_T, (t - 1) * H_T, t * H_T); wallq(q, (a, t * D_T), (a, t * D_T - 7.4), (t - 1) * H_T, t * H_T - 1.5, .3, t); wallq(q, (c, t * D_T - 7.4), (c, t * D_T), (t - 1) * H_T, t * H_T - 1.5, .3, t)
    _row(q, b, g, seed, 0, ((9.2, 59.6),), lit=.18); _row(q, b, g, seed, 1, ((.4, 13.), (49.2, 59.6))); _row(q, b, g, seed, 2, ((9.2, 24.), (40., 59.6))); _row(q, b, g, seed, 3, ((.4, 5.6 + .8), (9.4, 27.4), (33., 59.6)))
    house(q, (32, 2 * D_T + 1.6, 2 * H_T), 0, 5, 9.4, 3, "lime", "slate", seed + 5, drop=.3, chim=2, hip=True, lit=.4, bal=0, awn=0, dorm=3, sc=1.02, side=(1, 1)); q.at((0, 0, 0)); q.box(30.6, 33.4, 2 * D_T + 5, 2 * D_T + 7.8, 2 * H_T + 11.4, 2 * H_T + 14.2, "timber", .8); q.cone((32, 2 * D_T + 6.4, 2 * H_T + 14.2), 2.3, .08, 2.6, "copper", 8, .3)
    q.cone((29, D_T + 6.2, H_T), 1.7, 1.7, .55, "p_lime", 12, .7); q.cone((29, D_T + 6.2, H_T + .55), .34, .22, 1.5, "copper", 6, .4); [q.box(x, x + 1.8, D_T + 9.9, D_T + 10.4, H_T, H_T + .45, "timber", .6) for x in (18., 25., 36., 42.)]
    q.out(b); scrub(b, [(g.uniform(1, 59), t * D_T + (g.uniform(.6, 1.0) if g.random() < .45 else g.uniform(10.9, 11.6)), t * H_T) for t in range(N_T) for _ in range(7)], seed + 77); [tree(b, (x, D_T + y, H_T), 7. + 1.5 * g.random(), 2.7, key_seed(seed, x)) for x, y in ((16.5, 4.6), (22.6, 8.4), (35.4, 8.2), (41.2, 4.4), (46., 9.))]; tree(b, (30.2, 3 * D_T + 7, 3 * H_T), 8., 2.4, seed + 9)
    return out(b, (W_B, N_T * D_T, 0), BLOCK, "Hillside quarter with a square under trees, a fountain and a meeting house with a wooden lantern on its roof. Same size and joints as the other hillside blocks.", 180, dict(az=-66, pitch=16), pivot=PIV)
def block_gardens(seed):
    """Upper quarter: villas between kitchen gardens, a glasshouse and cypresses."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); G = [(1, 26.0, 28.6), (2, 26.0, 28.6), (3, 26.0, 28.6)]; _terraces(q, W_B, seed, gaps=G)
    for t, a, c in G: steps(q, a, c, t * D_T - 7.4, t * D_T, (t - 1) * H_T, t * H_T); wallq(q, (a, t * D_T), (a, t * D_T - 7.4), (t - 1) * H_T, t * H_T - 1.5, .3, t); wallq(q, (c, t * D_T - 7.4), (c, t * D_T), (t - 1) * H_T, t * H_T - 1.5, .3, t)
    _row(q, b, g, seed, 0, ((.4, 18.), (29., 41.))); _row(q, b, g, seed, 1, ((8.4, 18.), (47., 59.6)), wide=(3, 5)); _row(q, b, g, seed, 2, ((.4, 11.), (33.4, 46.)), wide=(3, 5)); _row(q, b, g, seed, 3, ((14., 24.6), (50., 59.6)), wide=(3, 5), fl=(2, 3))
    for t, x0, x1 in ((0, 43., 58.6), (1, 30., 45.), (2, 48., 59.), (3, 30., 48.)): [_bedline(q, x0, x1, t * D_T + 4.4 + 1.25 * i, t * H_T, .2 + .15 * (i % 3)) for i in range(5)]
    y, z = 2 * D_T + 4.2, 2 * H_T; q.box(12.6, 23.8, y, y + 5, z, z + .7, "p_lime", .5); q.quad([(12.6, y, z + .7), (23.8, y, z + .7), (23.8, y, z + 2.4), (12.6, y, z + 2.4)], "glass", 0, 11.25); q.quad([(12.4, y - .15, z + 2.4), (24., y - .15, z + 2.4), (24., y + 2.5, z + 4.1), (12.4, y + 2.5, z + 4.1)], "glass", 0, 11.25, 0, 1, .7); q.quad([(24., y + 5.15, z + 2.4), (12.4, y + 5.15, z + 2.4), (12.4, y + 2.5, z + 4.1), (24., y + 2.5, z + 4.1)], "glass", 0, 11.25); q.quad([(23.8, y + 5, z + .7), (12.6, y + 5, z + .7), (12.6, y + 5, z + 2.4), (23.8, y + 5, z + 2.4)], "glass", 0, 11.25)
    for x, s in ((12.6, -1), (23.8, 1)): P = [(x, y + 5, z + .7), (x, y, z + .7), (x, y, z + 2.4), (x, y + 5, z + 2.4)] if s < 0 else [(x, y, z + .7), (x, y + 5, z + .7), (x, y + 5, z + 2.4), (x, y, z + 2.4)]; q.quad(P, "glass", 0, 5.25); q.tri(P[3], P[2], (x, y + 2.5, z + 4.1), "glass", 0, 5.25, 2.6)
    q.out(b); scrub(b, [(g.uniform(1, 59), t * D_T + (g.uniform(.6, 1.0) if g.random() < .45 else g.uniform(10.9, 11.6)), t * H_T) for t in range(N_T) for _ in range(11)], seed + 77); [tree(b, (x, t * D_T + y, t * H_T), h, r, key_seed(seed, x, t), kd) for x, t, y, h, r, kd in ((21.4, 0, 6., 9., 1.3, "cypress"), (23.6, 0, 7., 8., 1.2, "cypress"), (3.4, 1, 6., 7., 2.6, "round"), (21.6, 1, 5., 9.5, 1.3, "cypress"), (24., 2, 9., 0.1, .1, "round"), (30.6, 2, 7., 8., 1.2, "cypress"), (4., 3, 5., 7.5, 2.7, "round"), (9.6, 3, 7., 6.5, 2.4, "round"), (49., 3, 5., 9., 1.3, "cypress")) if h > 1]
    return out(b, (W_B, N_T * D_T, 0), BLOCK, "Looser quarter for the upper part of the town: single houses, vegetable beds, a glasshouse, cypresses. Same size and joints as the other hillside blocks.", 180, dict(az=-66, pitch=16), pivot=PIV)

def _edge(seed, sg):
    """End of the town, 44 m: the terraces run out into the natural slope. sg = 1: at the +X end of a block, -1: at its -X end (the layout is mirrored, the houses are different ones)."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); L = 44.; X_ = np.r_[0., 4., 8., 12., 16., 20., 25., 30., 37., L]; ys = sorted({round(v, 3) for t in range(N_T) for v in (t * D_T, t * D_T + .02, t * D_T + 4, t * D_T + 8, (t + 1) * D_T)}); Y_ = A(ys); mx = lambda x: x if sg > 0 else -x
    step = A([H_T * min(N_T - 1, math.floor(y / D_T - 1e-4)) if y > .01 else 0. for y in ys]); step[0] = 0.; step = A([H_T * min(N_T - 1, math.floor((y - .01) / D_T)) if y > 0 else 0. for y in ys]); lin = A([y * RISE - 2. for y in ys]); f = sstep(6., 34., X_)[:, None]; Z = step[None] * (1 - f) + lin[None] * f; n = fbm3(np.c_[(X_[:, None] * .07 + 0 * Z).ravel(), (Y_[None] * .07 + 0 * Z).ravel(), 0 * Z.ravel()] + 3.3, seed % 991, 3).reshape(Z.shape); Z = Z + n * 1.6 * f; Z[:, -1] = np.where(X_ > 8, Z[:, -1], Z[:, -1]); XX, YY = np.meshgrid(X_, Y_, indexing="ij"); YY = YY + 0.
    XX = np.r_[XX, XX[-1:]]; YY = np.r_[YY, YY[-1:]]; Z = np.r_[Z, Z[-1:] - 8.]; XX = np.c_[XX[:, :1], XX]; YY = np.c_[YY[:, :1], YY]; Z = np.c_[Z[:, :1] - 6., Z]          # skirts at the free end and in front
    if sg < 0: XX, YY, Z = -XX[::-1], YY[::-1], Z[::-1]
    ground(b, XX, YY, Z, tint=.5)
    def zat(x, y): return float(np.interp(x, X_, [np.interp(y, Y_, r) for r in (Z[:-1] if sg > 0 else Z[::-1][:-1])[:, 1:]]))
    for t in range(N_T):
        x1 = 21. - 3 * (t % 2); y, z = t * D_T, t * H_T; a, c = ((0., y - .06), (x1, y - .06)) if sg > 0 else ((-x1, y - .06), (0., y - .06)); wallq(q, a, c, z - (H_T if t else 4.), z, .35, seed + t)
        if t: q.box(min(a[0], c[0]), max(a[0], c[0]), y - .06, y + .34, z, z + .9, "p_lime", .5, .5)
        k = 2 if t in (0, 2) else 1; x = .6
        for i in range(k):
            m = int(g.integers(2, 4)); house(q, (mx(x + 1.5 * m), y + ST + g.random(), z - .15 - (.5 if i else 0)), sg * (3 * i), m, 7.2, int(g.integers(2, 4)), WALLS[int(g.integers(8))], ROOFS[int(g.integers(7))], key_seed(seed, t, i), drop=3., chim=1, lit=.14, side=(1, 1), awn=0, pitch=.4); x += 3 * m + 1.2
        q.at((0, 0, 0))
    T = [(24, 5), (30, 9), (37, 4), (27, 16), (34, 19), (40, 14), (17, 19), (24, 27), (31, 30), (38, 27), (41, 36), (22, 40), (28, 43), (35, 40), (18.5, 44)]
    q.out(b)
    for i, (x, y) in enumerate(T): x += g.normal() * .8; h = 5.5 + 3.5 * g.random(); tree(b, (mx(x), y, zat(x, y) - .3), h, h * (.36 + .06 * g.random()), key_seed(seed, "t", i), "cypress" if i in (4, 9) else "round")
    return out(b, None, [("block", (0, 0, 0), (-sg, 0, 0)), ("next row", (0, N_T * D_T, N_T * H_T), (0, 1, 0))], "Edge of the town, 44 x 48 m: the terraces end in a wooded slope. Goes on the %s of a hillside block." % ("+X end" if sg > 0 else "-X end"), 180, dict(az=-70, pitch=16), pivot="corner that meets the lowest lane of the block (z = 0); the piece runs to %s" % ("+X" if sg > 0 else "-X"))
def edge_right(seed): return _edge(seed, 1)
def edge_left(seed): return _edge(seed, -1)

def gable_shed(q, x0, x1, y0, y1, z, h, rise, wall, roof, seed, ground_="ground", tint=.5, e=.4):
    """Plain building with the ridge along Y and its gable to the front; one bay of windows per 3 m."""
    g = np.random.default_rng(seed); w, d = x1 - x0, y1 - y0; xm = (x0 + x1) / 2; n = max(1, round(h / 3.)); k = max(1, round(w / 3)); kd = max(1, round(d / 3)); pl = PLAIN[wall]
    for i in range(n):
        za, zb = z + h * i / n, z + h * (i + 1) / n; u = 3 * int(g.integers(8)); r = ground_ if i == 0 else wall
        q.quad([(x0, y0, za), (x1, y0, za), (x1, y0, zb), (x0, y0, zb)], r, u, u + 3 * k, 0, 1, tint); q.quad([(x1, y1, za), (x0, y1, za), (x0, y1, zb), (x1, y1, zb)], wall, u, u + 3 * k, 0, 1, tint); u = 3 * int(g.integers(8)); q.quad([(x1, y0, za), (x1, y1, za), (x1, y1, zb), (x1, y0, zb)], wall, u, u + 3 * kd, 0, 1, tint); q.quad([(x0, y1, za), (x0, y0, za), (x0, y0, zb), (x0, y1, zb)], wall, u, u + 3 * kd, 0, 1, tint)
    zt = z + h; zr = zt + rise; q.gable((x0, y0, zt), (x1, y0, zt), (xm, y0, zr), pl, tint); q.gable((x1, y1, zt), (x0, y1, zt), (xm, y1, zr), pl, tint)
    s = rise / (w / 2); ur = 3 * int(g.integers(8)); a, c = y0 - .3, y1 + .3; ze = zt - s * e; th = .16
    q.quad([(x1 + e, a, ze + th), (x1 + e, c, ze + th), (xm, c, zr + th), (xm, a, zr + th)], roof, ur, ur + c - a, 0, 1, tint); q.quad([(x0 - e, c, ze + th), (x0 - e, a, ze + th), (xm, a, zr + th), (xm, c, zr + th)], roof, ur, ur + c - a, 0, 1, tint)
    for y, t in ((a, 1), (c, -1)):
        for xa, za, xb, zb in ((x0 - e, ze, xm, zr), (xm, zr, x1 + e, ze)): P = [(xa, y, za), (xb, y, zb), (xb, y, zb + th), (xa, y, za + th)]; q.quad(P if t > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, w / 2, 0, 1, .4)
    for x, t in ((x1 + e, 1), (x0 - e, -1)): P = [(x, a, ze), (x, c, ze), (x, c, ze + th), (x, a, ze + th)]; q.quad(P if t > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, d, 0, 1, .4)
    for x, xr, t in ((x1 + e, xm, 1), (x0 - e, xm, -1)): P = [(xr, a, zr), (xr, c, zr), (x, c, ze), (x, a, ze)]; q.quad(P if t > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, d, 0, 1, .15)
    return zr
def warehouses(seed):
    """Five gabled warehouses of brick and stone on the quay, 54 m, with hoist beams and big doors."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); L = 54.; wallq(q, (0, 0), (L, 0), -4.4, -.35, .3, 7); q.box(0, L, -.12, .9, -.35, 0, "p_lime", .75, .4); pave(q, 0, L, .9, 34, 0, .3); x = .5
    for i, (w, h, r, wl, rf) in enumerate(((11, 9., 5., "rose", "slate"), (9, 9., 4.4, "lime", "clay"), (13, 6., 5., "grey", "slate"), (9, 12., 4.6, "rose", "clay"), (11, 9., 5.2, "lime", "slate"))):
        y0 = 9.5 + (.0, .6, .0, .3, .8)[i]; zr = gable_shed(q, x, x + w - .3, y0, y0 + 22, 0, h, r, wl, rf, key_seed(seed, i), tint=.3 + .12 * i); xm = x + (w - .3) / 2; zt = h + r * .42
        q.box(xm - .75, xm + .75, y0 - .04, y0 + .02, h - 1.9, h - .1, "green", .3); q.box(xm - .09, xm + .09, y0 - 1.7, y0, zt, zt + .22, "timber", .3); q.beam((xm, y0 - 1.5, zt), (xm, y0 - 1.5, zt - 4.4), .04, "copper", .1); q.box(xm - .45, xm + .45, y0 - 1.9, y0 - 1.1, zt - 5.2, zt - 4.4, "timber", .8) if i in (0, 3) else None; [q.box(x + 1.2 + 3.4 * k, x + 3.4 + 3.4 * k, y0 - .06, y0 + .02, .0, 2.9, "green", .2 + .3 * k) for k in range(int((w - 2) // 3.4))]; x += w
    for i in range(7): x = 3 + 7.4 * i + 2 * g.random(); y = 4 + 2.5 * g.random(); q.box(x, x + 1.5, y, y + 1.3, 0, 1.0 + .6 * (i % 2), "timber", .5 + .4 * g.random()); q.cone((x + 2.3, y + .5, 0), .36, .36, 1., "timber", 7, .3)
    wallq(q, (L, 34), (0, 34), -1, 0, .3, 9); q.out(b)
    return out(b, (54., 34., 0), [("row start", (0, 0, 0), (-1, 0, 0)), ("row end", (L, 0, 0), (1, 0, 0))], "Five gabled warehouses behind the quay edge, hoist beams under the gables, crates on the quay. Joins the quay row on the same quay line.", 120, dict(az=-68, pitch=14), pivot="start of the quay edge at quay level (z = 0); the front looks to -Y")

def council_hall(seed):
    """Public building on a height: open arcade in front, copper roof with a lantern."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); W, D = 30., 15.; q.box(-17, 17, -5.2, 17, -4, .0, "p_lime", .5, .5, k=1, v=(0, 1)); steps(q, -5, 5, -9.2, -5.2, -1.6, 0, 6); [wallq(q, *P, -4, -.02, .4, 4) for P in (((-17, -5.24), (-5, -5.24)), ((5, -5.24), (17, -5.24)))]
    for i, (row, z0, z1) in enumerate((("ground", 0, 4.4), ("lime", 4.4, 8.6), ("lime", 8.6, 12.4))):
        for P, L in ((((-15, 0), (15, 0)), 30), (((15, 0), (15, D)), 15), (((15, D), (-15, D)), 30), (((-15, D), (-15, 0)), 15)): u = 3 * int(g.integers(8)); (a, c) = P; q.quad([(*a, z0), (*c, z0), (*c, z1), (*a, z1)], row if i or L == 30 else "lime", u, u + L, 0, 1, .6)
    # arcade: seven openings between piers
    for i in range(8): x = -14.4 + i * 28.8 / 7; q.box(x - .42, x + .42, -3.6, -2.8, 0, 3.6, "p_lime", .7, .3)
    q.box(-15, 15, -3.7, -2.7, 3.6, 4.5, "p_lime", .75, .3, bottom=True); q.quad([(-15.2, -3.9, 4.5), (15.2, -3.9, 4.5), (15.2, 0, 5.3), (-15.2, 0, 5.3)], "roof", 0, 30, 0, 1, .3); q.box(-15.3, 15.3, -.3, D + .3, 12.4, 12.9, "p_lime", .8, .3, bottom=True)
    P = [(-15.6, -.6), (15.6, -.6), (15.6, D + .6), (-15.6, D + .6)]; R_ = [(-7, 7.5), (7, 7.5)]; z0, z1 = 12.9, 17.6; q.quad([(*P[0], z0), (*P[1], z0), (*R_[1], z1), (*R_[0], z1)], "roof", 0, 24, 0, 1, .35); q.quad([(*P[2], z0), (*P[3], z0), (*R_[0], z1), (*R_[1], z1)], "roof", 0, 24, 0, 1, .3); q.tri((*P[1], z0), (*P[2], z0), (*R_[1], z1), "roof", 0, 15, 7.5, .25); q.tri((*P[3], z0), (*P[0], z0), (*R_[0], z1), "roof", 0, 15, 7.5, .25)
    q.cone((0, 7.5, 16.6), 2.5, 2.4, 3.4, "p_lime", 8, .8, k=1); q.cone((0, 7.5, 20.0), 2.0, 1.9, 2.6, "glass", 8, .9); q.cone((0, 7.5, 22.6), 2.6, .12, 2.6, "roof", 8, .4); q.beam((0, 7.5, 25.1), (0, 7.5, 27.), .12, "copper", .2)
    for i in range(8): a = (i + .5) * math.pi / 4; c, s = math.cos(a) * 1.86, math.sin(a) * 1.86; t = V(-math.sin(a), math.cos(a), 0) * .42; p = V(c, s + 7.5, 20.5); q.glow([p - t, p + t, p + t + (0, 0, 1.5), p - t + (0, 0, 1.5)])
    for i in range(6): c = -15 + (int(g.integers(10)) + .5) * 3; z = 4.4 if i % 2 else 8.6; h_ = 4.2 if i % 2 else 3.8; q.glow([(c - .4, -.03, z + h_ * .31), (c + .4, -.03, z + h_ * .31), (c + .4, -.03, z + h_ * .75), (c - .4, -.03, z + h_ * .75)])
    q.out(b); [tree(b, (x, y, -4.), h, 2.8 if k == "round" else 1.5, key_seed(seed, x), k) for x, y, h, k in ((-20.8, 1, 9.5, "round"), (21., 2, 9., "round"), (-19.8, 11, 14, "cypress"), (19.9, 12, 13, "cypress"))]
    return out(b, None, [], "Council hall as a landmark above the roofs: arcade, copper-green hipped roof, lit lantern, 27 m to the tip. No emblem and no writing.", 150, dict(az=-62, pitch=12), pivot="middle of the front wall at hall floor (z = 0); podium goes down to -4 m; the front looks to -Y")

def farm(seed):
    """Farm on the slope: house, barn, granary on posts, cart shed, orchard."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); house(q, (0, 0, 0), 0, 5, 8, 2, "lime", "clay", seed, drop=3., chim=2, lit=.3, bal=0, awn=0, side=(1, 1), pitch=.5); q.at((14.5, 13, 0), 90); gable_shed(q, -5, 5, -8, 8, 0, 5.2, 3.6, "lime", "slate", seed + 1); q.box(-5, 5, -8, 8, -3, 0, "p_lime", .4, .6); q.at((-13.5, 9, 0), -12)
    for x, y in ((-2, -2), (2, -2), (2, 2), (-2, 2)): q.box(x - .22, x + .22, y - .22, y + .22, -2, 1.1, "p_lime", .5)
    q.box(-2.6, 2.6, -2.6, 2.6, 1.1, 3.6, "timber", .7, .3, bottom=True); [q.tri((x0, y0, 3.6), (x1, y1, 3.6), (0, 0, 6.6), "slate", 0, 6, 3, .6) for (x0, y0), (x1, y1) in (((-3.1, -3.1), (3.1, -3.1)), ((3.1, -3.1), (3.1, 3.1)), ((3.1, 3.1), (-3.1, 3.1)), ((-3.1, 3.1), (-3.1, -3.1)))]; q.quad([(-3.1, 3.1, 3.6), (3.1, 3.1, 3.6), (3.1, -3.1, 3.6), (-3.1, -3.1, 3.6)], "timber", 0, 6, 0, 1, .2)
    q.at((0, 0, 0)); [q.box(x, x + 9.2, -7.2, -6.8, -2.5, .9, "p_lime", .5, .5) for x in (-17., -7.4, 2.2)]; [q.box(-17 + 1.4 * i, -16.3 + 1.4 * i, -6.2, -1.2, -.3, .5, "green", .2 + .2 * (i % 3)) for i in range(6)]
    X, Y = np.meshgrid(np.linspace(-26, 26, 14), np.linspace(-13, 28, 12), indexing="ij"); r = np.maximum(np.abs(X) / 26, np.abs(Y - 7.5) / 20.5); Z = -.06 - 3.2 * sstep(.72, 1., r) + .25 * fbm3(np.c_[X.ravel() * .2, Y.ravel() * .2, 0 * X.ravel()], 41, 2).reshape(X.shape) * sstep(.5, .8, r); ground(b, X, Y, Z); q.out(b)
    [tree(b, (x, y, -.2), 5. + 2 * g.random(), 2.1, key_seed(seed, x, y)) for x, y in ((-19, 18), (-13, 20), (-7, 18.5), (-1, 20), (5, 18.6), (-20, 24), (-14, 25.4), (21, -3))]; [tree(b, (x, -5.2, -.2), 9.5 + g.random(), 1.35, key_seed(seed, x), "cypress") for x in (9.6, 12.4)]
    return out(b, None, [], "Farm for the slopes outside the town: stone house, barn, granary on posts, vegetable beds, orchard on a mound of 52 x 41 m with its rim 3 m down.", 120, dict(az=-60, pitch=18), pivot="middle of the front wall of the house at yard level (z = 0)")
