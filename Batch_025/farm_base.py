"""Shared parts of the farm set: garden helpers of Batch_009, joinery, glass vaults and cast posts of Batch_024."""
from farm_iron import *
CAT = "Farms, orchards and gardens"
FV = dict(az=-122, eye=1.55, fill=.72)
X, Y, Z = np.eye(3)

def oval(a, c): return lambda t: a * c / np.sqrt((c * np.cos(t)) ** 2 + (a * np.sin(t)) ** 2)

def straw_bits(b, seed, n, x0, x1, y0, y1, zf, L=(.05, .22), r=.0032):
    g = np.random.default_rng(seed); x, y = g.uniform(x0, x1, n), g.uniform(y0, y1, n); a = g.uniform(0, 6.283, n); e = g.normal(0, .10, n); d = np.stack([np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)], 1); s = nrm(np.cross(np.tile(Z, (n, 1)), d)); return lobox(b, np.stack([g.uniform(*L, n), np.full(n, r * 1.6), np.full(n, r)], 1), np.stack([x, y, zf(x, y) + .006], 1), np.stack([d, s, np.cross(d, s)], 2), STRAW, seed, .0004, .3)

def tool(b, kind, seed):
    """Hand tools standing on their head: working end at z = 0, handle up."""
    L = dict(spade=1.10, fork=1.15, rake=1.65, hoe=1.50, scythe=1.60, broom=1.35)[kind]
    if kind == "scythe":
        q = path(seed, [(0, 0, .02), (.03, 0, .55), (-.05, 0, 1.1), (.02, 0, L)], 0, 16); tube(b, q, .016, TIMBER, 9, seed); [rod(b, (-.01 if z < 1 else -.04, 0, z), (-.01 - .02, -.13, z + .02), .012, TIMBER, seed) for z in (.72, 1.18)]; t = np.linspace(0, 1, 12); c = np.stack([.05 + .72 * t, -.02 - 0 * t, .03 - .17 * t ** 1.8], 1); w = .062 * (1 - t ** 3) + .006; G = np.stack([c, c + np.stack([0 * t, .012 * np.ones(12), -w], 1)], 1); sheet(b, G, IRON, seed, .004, grime=.35); return tube(b, [(0, 0, .06), (.02, 0, .02), (.07, -.01, .02)], .010, IRON, 7, seed)
    s0 = dict(spade=.27, fork=.26, rake=.03, hoe=.05, broom=.24)[kind]; bar(b, (0, 0, s0), (0, 0, L), .0155, seed, TIMBER, 10, .004)
    if kind in ("spade", "fork"): beam(b, (-.055, 0, L), (.055, 0, L), .026, .028, TIMBER, seed, r=.010, step=.03, amp=.001)
    if kind == "spade": u, v = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(0, 1, 8), indexing="ij"); G = np.stack([u * .088 * (1 - .14 * (1 - v) ** 3), .020 * u * u - .012 * v + .01, .015 + .27 * v - .012 * (1 - np.abs(u)) * (1 - v)], -1); sheet(b, G, IRON, seed, .004, grime=.4); lathe(b, [(0, .24), (.020, .24), (.021, .40), (.016, .41), (0, .41)], n=10, mat=IRON, seed=seed, closed=False)
    if kind == "fork": tube(b, [(-.085, 0, .24), (0, 0, .262), (.085, 0, .24)], .009, IRON, 7, seed); [tube(b, [(x, 0, .24), (x, -.012, .12), (x * 1.04, -.004, .0)], A([.0065, .0058, .003]), IRON, 6, seed) for x in (-.085, -.028, .028, .085)]; lathe(b, [(0, .25), (.019, .25), (.020, .38), (0, .385)], n=10, mat=IRON, seed=seed, closed=False)
    if kind == "rake": beam(b, (-.30, 0, .035), (.30, 0, .035), .035, .030, TIMBER, seed, **KIT); [rod(b, (-.27 + i * .06, -.005, .035), (-.27 + i * .06, -.075, .030), .0055, TIMBER, seed, 7) for i in range(10)]; [tube(b, [(s * .16, 0, .045), (s * .06, 0, .16), (0, 0, .27)], .005, WILLOW, 6, seed) for s in (-1, 1)]
    if kind == "hoe": u, v = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(0, 1, 4), indexing="ij"); sheet(b, np.stack([u * (.055 + .025 * v), -.015 - .13 * v, .055 - .035 * v], -1), IRON, seed, .004, grime=.4); tube(b, [(0, 0, .12), (0, -.005, .07), (0, -.03, .055)], .009, IRON, 7, seed)
    if kind == "broom": g = np.random.default_rng(seed); a = g.uniform(0, 6.283, 80); r = np.sqrt(g.random(80)); p0 = np.stack([np.cos(a) * r * .02, np.sin(a) * r * .02, np.full(80, .42)], 1); p1 = np.stack([np.cos(a) * r * .11, np.sin(a) * r * .055, g.uniform(0, .04, 80)], 1); [tube(b, [q0, (q0 + q1) / 2 + [0, 0, 0], q1], .0035, WILLOW, 5, i) for i, (q0, q1) in enumerate(zip(p0, p1))]; [wrap(b, (0, 0, z), Z, r_, .003, 4, .006, seed) for z, r_ in ((.37, .031), (.30, .043))]
    return b

def weave(b, prof, H, n, seed, r=.006, mat=WILLOW, z0=.0, layers=None):
    """Basket wall: n stakes and rods woven round them. prof(t) -> radius at height fraction t."""
    th = np.arange(n) * 2 * np.pi / n; tt = np.linspace(0, 1, 7); [tube(b, np.stack([prof(tt) * math.cos(a), prof(tt) * math.sin(a), z0 + tt * H], 1), r * .85, mat, 5, i) for i, a in enumerate(th)]; m = layers or int(H / (r * 1.9)); a = np.linspace(0, 2 * np.pi, n * 4 + 1)[:-1]
    for j in range(m): t = (j + .5) / m; R = prof(A([t]))[0] + (1 if j % 2 else -1) * r * 1.45 * np.cos(a * n / 2) if n % 2 == 0 else prof(A([t]))[0]; tube(b, np.stack([R * np.cos(a), R * np.sin(a), np.full(len(a), z0 + t * H) + .0015 * np.sin(a * 3 + j)], 1), r, mat, 5, key_seed(seed, j), closed=True, grime=.5)
    return b

def rim(b, R, z, r, seed, mat=WILLOW, sq=1.): [tube(b, np.stack([(R + .008 * np.cos(14 * a + p)) * np.cos(a), (R + .008 * np.cos(14 * a + p)) * np.sin(a) * sq, z + .008 * np.sin(14 * a + p)], 1), r, mat, 6, seed + i, closed=True, grime=.5) for a in [np.linspace(0, 2 * np.pi, 113)[:-1]] for i, p in enumerate((0, 2.09, 4.19))]

def bale(b, c, yaw, seed, S=(.92, .46, .37)):
    t = PBuf(); g = np.random.default_rng(seed); block(t, S, (0, 0, S[2] / 2), mat=STRAW, seed=seed, r=.035, step=.055, amp=.013, freq=11, bow=.012, grime=.35); h = S[2]
    for y in (-.115, .115): e, d = S[0] / 2 + .004, .012; tube(t, path(seed, [(-e, y, .02), (-e, y, h - .02), (-e + .03, y, h + d * .2), (0, y, h - .003), (e - .03, y, h + d * .2), (e, y, h - .02), (e, y, .02), (e - .03, y, -.0), (0, y, .004), (-e + .03, y, 0), (-e, y, .02)], 0, 60), .0042, ROPE, 5, seed, grime=.6)
    n = 150; s = g.integers(0, 5, n); u, v = g.uniform(-.48, .48, n), g.uniform(-.47, .47, n); P = np.where(s[:, None] == 0, np.stack([u * S[0], v * S[1], np.full(n, h)], 1), np.where(s[:, None] == 1, np.stack([u * S[0], np.full(n, -S[1] / 2), (v + .5) * h], 1), np.where(s[:, None] == 2, np.stack([u * S[0], np.full(n, S[1] / 2), (v + .5) * h], 1), np.where(s[:, None] == 3, np.stack([np.full(n, -S[0] / 2), u * S[1], (v + .5) * h], 1), np.stack([np.full(n, S[0] / 2), u * S[1], (v + .5) * h], 1))))); N = A([(0, 0, 1), (0, -1, 0), (0, 1, 0), (-1, 0, 0), (1, 0, 0)], float)[s]; d = nrm(N * g.uniform(.15, .8, n)[:, None] + nrm(np.cross(N, g.normal(0, 1, (n, 3))))); q = nrm(np.cross(d, N)); lobox(t, np.stack([g.uniform(.05, .13, n), np.full(n, .0045), np.full(n, .0032)], 1), P + d * .02, np.stack([d, q, np.cross(d, q)], 2), STRAW, seed, .0004, .25)
    return b.merge(t.xform(rot("z", yaw), c))

def quadwall(b, P0, P1, Q1, Q0, seed, vs=(.45, .90), n=1, mat=None, post=.060, t=.050, bars=0, glass=True, pmat=None, r=.045, wins=True, hbar=0):
    """Joinery wall over four corners (P bottom, Q top; P0 to P1 runs to the right seen from outside), may lean and taper: panel below vs[0], lights up to vs[1], head board above."""
    mat = mat or VARN; pmat = pmat or mat; P0, P1, Q0, Q1 = (A(q, float) for q in (P0, P1, Q0, Q1)); f = lambda a, v: (P0 * (1 - a) + P1 * a) * (1 - v) + (Q0 * (1 - a) + Q1 * a) * v; e = unit(P1 - P0); w_ = unit(np.cross(P1 - P0, (Q0 + Q1) / 2 - (P0 + P1) / 2)); K = {**KV, "r": .006}; L = np.linalg.norm(P1 - P0); H = np.linalg.norm(f(.5, 1) - f(.5, 0)); k = post / 2 / L
    for i in range(n + 1): a = np.clip(i / n, k, 1 - k); beam(b, f(a, 0), f(a, 1), t, post, mat, key_seed(seed, "p", i), up=e, **K)
    for j, v in enumerate((.0, vs[0], vs[1], 1.) if vs[1] < .97 else (0., vs[0], 1.)):
        v_ = np.clip(v, .032 / H, 1 - .032 / H)
        if j == 1 and v * H < .064: continue                          # the rail would lie in the bottom rail
        beam(b, f(0, v_), f(1, v_), t + .008, .064, mat, key_seed(seed, "r", j), up=unit(f(.5, 1) - f(.5, 0)), **K)
    def quad(a0, a1, v0, v1, off, th, m, key): c = A([f(a0, v0), f(a1, v0), f(a1, v1), f(a0, v1)]); u = np.cross(w_, e); p = np.stack([(c - c[0]) @ e, (c - c[0]) @ u], 1); prism(b, p, (c[0] + w_ * off, np.stack([e, u, w_], 1)), th, m, key_seed(seed, key, a0))
    for i in range(n):
        a0, a1 = i / n, (i + 1) / n; quad(a0, a1, 0, vs[0], .010, .022, pmat, "lo")
        if vs[1] < .97: quad(a0, a1, vs[1], 1, .010, .022, pmat, "hi")
        if glass: quad(a0 + k, a1 - k, vs[0], vs[1], .002, .005, PANE, "gl")
        [beam(b, f(a0 + (a1 - a0) * (j + 1) / (bars + 1), vs[0]), f(a0 + (a1 - a0) * (j + 1) / (bars + 1), vs[1]), t * .5, .024, mat, key_seed(seed, "b", i, j), up=e, **K) for j in range(bars)]; [beam(b, f(a0, vs[0] + (vs[1] - vs[0]) * (j + 1) / (hbar + 1)), f(a1, vs[0] + (vs[1] - vs[0]) * (j + 1) / (hbar + 1)), t * .5, .024, mat, key_seed(seed, "hb", i, j), **K) for j in range(hbar)]
    return f
def cast_post(b, x, y, z0, h, seed, r=.042, mat=GIRON, n=22):
    """Slender cast post with foot, two collars and a small capital."""
    return lathe(b, [(0, 0), (r * 2.4, 0), (r * 2.4, .018), (r * 1.7, .045), (r * 1.45, .16), (r * 1.75, .18), (r * 1.75, .205), (r * 1.2, .225), (r, .30), (r * .95, .95), (r * 1.35, .97), (r * 1.35, 1.005), (r * .95, 1.025), (r * .78, h - .24), (r * 1.25, h - .22), (r * 1.25, h - .195), (r * .85, h - .18), (r * 1.05, h - .10), (r * 1.7, h - .03), (r * 1.7, h), (0, h)], (x, y, z0), Z, n, mat, seed, closed=False)
def glass_vault(b, xs, prof, seed, bars=1, rib=(.075, .050), pitch=.16, every=3):
    """Glazed roof: riveted ribs along the curve prof (y, z) at every x of xs, glazing bars and purlins between them, glass above the bars."""
    P2 = A(prof, float); T2 = np.gradient(P2, axis=0); N2 = np.stack([-T2[:, 1], T2[:, 0]], 1); N2 /= np.linalg.norm(N2, axis=1)[:, None]; N2 = N2 if N2[:, 1].mean() > 0 else -N2; at_ = lambda x, o: np.stack([0 * P2[:, 0] + x, P2[:, 0] + N2[:, 0] * o, P2[:, 1] + N2[:, 1] * o], 1)
    for i, x in enumerate(xs): ibar(b, at_(x, 0), X, rib[0], rib[1], key_seed(seed, "rb", i), .009, .010, GIRON, pitch, .007)
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        for k in range(bars): x = a + (c - a) * (k + 1) / (bars + 1); Q = at_(x, rib[0] / 2 - .012); sweep(b, Q, X, nrm_rows(np.cross(np.gradient(Q, axis=0), X)), .022, .030, GIRON, key_seed(seed, "gb", i, k), 6, 6., .4)
        G = np.stack([at_(x, rib[0] / 2 + .009) for x in (a + .004, (a + c) / 2, c - .004)], 0); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn[2] > 0 else G[:, ::-1], .005, PANE, key_seed(seed, "gl", i))
    for j in range(0, len(P2), every): p = at_(0, 0)[j]; beam(b, (xs[0], p[1], p[2]), (xs[-1], p[1], p[2]), .024, .040, GIRON, key_seed(seed, "pu", j), **KG)
    return at_
def pwall(b, o, d, n, L, z0, z1, holes, seed, h=.18, t=.050, top=None, mat=TIMBER):
    """Wall of horizontal planks: o = foot of the wall axis, d = direction, n = outward normal. holes = (u0, u1, za, zb). top = (list of (normal2d, dist)) clips planks against the roof."""
    k = int(math.ceil((z1 - z0) / h - 1e-6)); o, d, n = A(o, float), A(d, float), A(n, float); fr = np.stack([d, Z, n], 1); fr = fr if np.linalg.det(fr) > 0 else None
    for i in range(k):
        a, e = z0 + i * h, min(z1, z0 + (i + 1) * h); cuts = [0.] + [v for u0, u1, za, zb in sorted(holes) if za < e - .01 and zb > a + .01 for v in (u0, u1)] + [L]
        for j in range(0, len(cuts), 2):
            u0, u1 = cuts[j], cuts[j + 1]
            if u1 - u0 < .03: continue
            P = A([(u0, a + .002), (u1, a + .002), (u1, e - .002), (u0, e - .002)], float); Q = P
            for nn, dd in (top or ()): Q = clip_poly(Q, A(nn, float), dd)
            if Q is None or len(Q) < 3: continue
            if len(Q) == 4 and np.allclose(Q, P): c0 = o + d * u0 + Z * (a + e) / 2; beam(b, c0, c0 + d * (u1 - u0), t, e - a - .003, mat, key_seed(seed, i, j), up=Z, **TM); continue
            prism(b, [tuple(q) for q in Q], (o + n * t / 2, fr), t, mat, key_seed(seed, i, j))
    return b
