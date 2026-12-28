"""Shared helpers of the small-craft (V2) and cargo (V3) harbour kit.

HARBOUR DATUM, the same as in ORRA-0081..0100: z = 0 quay walking surface, high water -0.9, mean water -1.6, low water -2.4, sea bed reference -4.0.
Runs start at x = 0 and go along +X, water on -Y, land on +Y. Floating pieces have their own z = 0 at the waterline."""
from nw_base import *
import harbor_kit as hk
from harbor_kit import chain, lbar, pile, fronds, barnacles, clusters, wall_growth, pile_growth, tide, streaks, lobox, shakes, bar_hull, nails, coursed, ledge, cask, cleat, slab_grid, band, disc_hull, gear, angle_in, box_truss, armour, grooved_stone, loop, pipe, BLEACH, WEED, HIGH, MEAN, LOW, BED, DEEP
from concept_iron import *
HRED, HGLASS, logwood, hplate = hk.PAINT, hk.GLASS, hk.turned, hk.plate
V = lambda *a: np.array(a, float)

def bracket(b, fr, out, t, seed, mat=TIMBER, ang=None):
    """Shaped board with any outline: both faces cut into triangles, edge band round it. ang = direction of the grain in the outline (None: upright on the faces only)."""
    from mathutils.geometry import tessellate_polygon
    from mathutils import Vector
    Q = ccw(out); n = len(Q); O, R = fr; T = TILE_M[mat]; r = np.random.default_rng(seed); o = r.random(2); c = [0, .05, .5 * r.uniform(.7, 1.3), r.random()]; f = np.array([w for w in tessellate_polygon([[Vector((*q, 0)) for q in Q]])]); e = Q[f]; k = (e[:, 1, 0] - e[:, 0, 0]) * (e[:, 2, 1] - e[:, 0, 1]) - (e[:, 1, 1] - e[:, 0, 1]) * (e[:, 2, 0] - e[:, 0, 0]); f[k < 0] = f[k < 0][:, ::-1]; f = f[np.abs(k) > 1e-9]; u = (Q[:, ::-1] if ang is None else np.stack([Q @ (math.cos(ang), math.sin(ang)), Q @ (-math.sin(ang), math.cos(ang))], 1)) / T + o
    for w, g in ((0., f), (-t, f[:, ::-1])): b.add(np.c_[Q, np.full(n, w)] @ R.T + O, g, u[g], c, mat)
    i = np.arange(n); j = (i + 1) % n; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1))]; V = np.stack([np.c_[Q, 0 * i][i], np.c_[Q, 0 * i - t][i], np.c_[Q, 0 * i - t][j], np.c_[Q, 0 * i][j]], 1).reshape(-1, 3); U = np.stack([np.c_[0 * i, s[i]], np.c_[0 * i - t, s[i]], np.c_[0 * i - t, s[i + 1]], np.c_[0 * i, s[i + 1]]], 1) / T + o
    if ang is not None:                                    # along the long edges the grain runs with the edge, only the two ends keep it across
        q = (Q[j] - Q[i]) @ (math.cos(ang), math.sin(ang)); l = np.abs(q) > .5 * np.linalg.norm(Q[j] - Q[i], axis=1); U[l] = U[l][..., ::-1]
    b.add(V @ R.T + O, np.arange(4 * n).reshape(-1, 4), U, c, mat)

def turned_prof(P, n=2):
    P = np.asarray(P, float)
    for _ in range(n): P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2), P[-1:]])
    return [tuple(p) for p in P]

SX = lambda x, t=.0: (np.array([x, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))       # frame of a side view: u = distance from the wall, v = height, normal -X

def half_round(b, prof, kx, ky, seed, mat=LIME, na=25, stones=1, moss=.1, grime=.5, wet=0., gap=.006):
    """Courses of a half-round stone body in front of the wall: prof = [(radius, z)], plan ellipse kx, ky; cut into stones by fine joints."""
    P = np.asarray(prof, float); r = np.random.default_rng(seed); e = np.linspace(math.pi, 2 * math.pi, stones + 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; T = TILE_M[mat]; R0 = P[:, 0].max()
    for q in range(stones):
        m = max(5, int(round(na / stones)) + 1); g = gap / 2 / max(R0 * min(kx, ky), .05); a = np.linspace(e[q] + (g if q else 0), e[q + 1] - (g if q < stones - 1 else 0), m); n = len(P); A, I = np.meshgrid(a, np.arange(n)); rr = P[I, 0]; V = np.stack([rr * kx * np.cos(A), rr * ky * np.sin(A), P[I, 1]], -1).reshape(-1, 3); V[:, :2] *= (1 + .010 * (noise3(V * 5 + seed % 31, 4)[:, None] - .5)) if len(V) else 1; V[:, 1] = np.minimum(V[:, 1], 0); u = np.r_[0, np.cumsum(np.hypot(np.diff(R0 * kx * np.cos(a)), np.diff(R0 * ky * np.sin(a))))]; o = r.random(2)
        i, j = [x.ravel() for x in np.meshgrid(np.arange(n - 1), np.arange(m - 1), indexing="ij")]; F = np.stack([i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j], 1); U = np.stack([np.stack([u[y], s[x]], 1) for x, y in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))], 1) / T + o; C = np.stack([np.full(n * m, wet), np.clip(moss * (.4 + 1.2 * noise3(V * 6 + 3, 3)), 0, 1), np.clip(grime * (.5 + noise3(V * 5, 8)), 0, 1), np.full(n * m, r.random())], 1); b.add(V, F, U, C, mat)
        for c, rev in ((0, False), (m - 1, True)):         # sides of the joints
            w = V.reshape(n, m, 3)[:, c]; inn = w * (.80, .80, 1); W = np.vstack([w, inn]); k = np.arange(n - 1); f = np.stack([k, k + 1, k + 1 + n, k + n], 1); f = f[:, ::-1] if rev else f; uv = np.c_[np.r_[s, s], np.r_[0 * s, 0 * s + .15]] / T; (b.add(W, f, uv[f], [wet, moss, .8, .5], mat) if 0 < (q if c == 0 else q + 1) < stones else None)

def baluster(b, p, seed, z0, z1):
    h = z1 - z0; pr = turned_prof([(.050, .10), (.030, .15), (.036, .20), (.058, .33), (.062, .42), (.048, .56), (.030, .72), (.026, .80), (.038, .84), (.036, .88)]); bx(b, FL, p[0] - .058, p[0] + .058, p[1] - .058, p[1] + .058, z0, z0 + .10 * h, LIME, seed, "w", r=.005, grime=.55, moss=.15); lathe(b, [(r_, z * h) for r_, z in pr], (p[0], p[1], z0), n=14, mat=LIME, seed=seed, grime=.5, moss=.08); bx(b, FL, p[0] - .050, p[0] + .050, p[1] - .050, p[1] + .050, z1 - .11 * h, z1, LIME, seed + 1, "w", r=.005, grime=.6)

def planks(b, x0, x1, y0, y1, seed, along="v", z=0., t=.045, lo=.14, hi=.20, gap=.006, joists=(), mat=BLEACH, rag=0., r=.006, moss=.12):
    """Weathered deck: single planks with top at z, grain along u (x) or v (y); nails over the joists; rag = uneven ends in metres."""
    g = np.random.default_rng(seed); A, B_ = (x0, x1) if along == "v" else (y0, y1); s = np.r_[A, A + np.cumsum(split_len(B_ - A, lo, hi, g))]; N = []
    for k, (a, c) in enumerate(zip(s[:-1], s[1:])):
        e0, e1 = g.uniform(-rag, rag, 2) if rag else (0, 0); dz = g.uniform(-.004, .002); w = (a + gap / 2, c - gap / 2); e = (*w, y0 + e0, y1 + e1) if along == "v" else (x0 + e0, x1 + e1, *w)
        tb(b, FL, *e, z - t + dz, z + dz, mat, key_seed(seed, "pk", k), along, checks=0, step=.7, r=r, wear=.004, grime=g.uniform(.3, .8), moss=moss if g.random() < .3 else 0.)
        for j in joists:
            for q in (.25, .75): p = a + (c - a) * q + g.uniform(-.008, .008); N.append((p, j + g.uniform(-.008, .008), z + dz) if along == "v" else (j + g.uniform(-.008, .008), p, z + dz))
    if N: nails(b, N, seed=seed)
    return s
def line(b, p0, p1, sag, r=.011, seed=0, n=14, mat=ROPE):
    """Hanging rope between two points."""
    t = np.linspace(0, 1, n)[:, None]; P = V(*p0) * (1 - t) + V(*p1) * t; P[:, 2] -= 4 * sag * (t * (1 - t))[:, 0]; return tube(b, P, r, mat, 7, seed, amp=.0006, grime=.5)
def wraps(b, c, R, r, turns, seed, axis=(0, 0, 1), pitch=1.9, mat=ROPE):
    """Rope wound round a post or barrel."""
    B = basis(axis); n = int(turns * 16); t = np.linspace(0, turns, n); a = t * 2 * np.pi; P = V(*c) + (np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]) * (R + r * .85) + (t * r * pitch)[:, None] * B[:, 2]; return tube(b, P, r, mat, 7, seed, amp=.0008, grime=.55)
def coil(b, c, R, r, turns, seed, layers=2):
    """Coiled line lying on a deck."""
    n = int(turns * 18); t = np.linspace(0, turns, n); a = t * 2 * np.pi; q = np.random.default_rng(seed); rr = R - (t % (turns / layers)) * r * 2.05; z = r + (t // (turns / layers + 1e-9)) * r * 1.8 + .003 * np.sin(a * .7); return tube(b, V(*c) + np.stack([rr * np.cos(a), rr * np.sin(a), z], 1), r, ROPE, 7, seed, amp=.001, grime=.55)
def growth(b, p0, p1, r, seed, n=18, nb=60, **k): return pile_growth(b, p0, p1, r, seed, n=n, nb=nb, **k)
def strap(b, fr, u0, u1, v0, v1, w, seed, t=.008, bolts=2, along="v"):
    """Iron strap on a face with bolts."""
    O, R = fr; flat(b, fr, rect(u0, u1, v0, v1), w + t, t, seed=seed, grime=.75)
    for k in range(bolts): q = (k + .5) / bolts; p = V((u0 + u1) / 2, v0 + (v1 - v0) * q, w + t) if along == "v" else V(u0 + (u1 - u0) * q, (v0 + v1) / 2, w + t); bolt(b, R @ p + O, R[:, 2], .012, key_seed(seed, k))
def bare_iron(b, k=.18):
    """Iron rusts instead of growing algae: less green on it than on timber and stone."""
    i = [q for q, m in enumerate(b.mats) if m == IRON]
    if i:
        Q, F, U, C, M = b.arrays(); t = np.zeros(len(Q), bool)
        for q in range(4): s = (F[:, q] >= 0) & np.isin(M, i); t[F[s, q]] = True
        C[t, 1] *= k; n = 0
        for j, c in enumerate(b.C): b.C[j] = C[n:n + len(c)]; n += len(c)
def hdone(ctx, off=0., bleach=1., wet=True, spots=(), **k):
    """Tide paint, rust runs, then the usual finish."""
    if wet: ctx.b.paint(tide(off, bleach))
    bare_iron(ctx.b)
    if spots: ctx.b.paint(streaks(list(spots)))
    return done(ctx, **k)
def masonry_box(b, x0, x1, y0, y1, z0, z1, seed): bx(b, FL, x0, x1, y0, y1, z0, z1, GRIT, seed, r=0, grime=.9)
def cap_row(b, p0, p1, w, h, seed, lo=.7, hi=1.2, r=.020, moss=.15, mat=LIME, grime=.5):
    """Row of coping stones; p0-p1 = centre line of the top face."""
    p0, p1 = V(*p0), V(*p1); L_ = np.linalg.norm(p1 - p0); d = (p1 - p0) / L_; up = V(0, 0, 1); y = unit(np.cross(up, d)); z = np.cross(d, y); s = 0.; g = np.random.default_rng(seed)
    for i, l in enumerate(split_len(L_, lo, hi, g)): hew(b, (l - .008, w, h), p0 + d * (s + l / 2) - z * h / 2, np.stack([d, y, z], 1), mat, key_seed(seed, i), r=r, amp=.005, chips=.020, moss=moss * g.uniform(.3, 1.6), grime=grime); s += l
