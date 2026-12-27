"""ORRA-0035 to 0040: balconies, gallery bay, louvred screen, exterior stairs. Wall face at y = 0, building behind it, z = 0 finished floor, street 0.15 m lower."""
from kit_top import *
ZS = -.15

def splat(b, fr, u, prof, t, w=0., mat=TIMBER, seed=0, grime=.45, moss=0.):
    """Board sawn to a symmetrical outline. prof = [(height, half width)] from bottom to top, front face at w, thickness t."""
    O, R = fr; P = np.asarray(prof, float); n = len(P); r = np.random.default_rng(seed); o = r.random(2); L_ = np.c_[u - P[:, 1], P[:, 0]]; Q = np.c_[u + P[:, 1], P[:, 0]]; V = np.vstack([np.c_[X, np.full(n, z)] for z in (w, w - t) for X in (L_, Q)]); i = np.arange(n - 1); T = TILE_M[mat]; g = lambda a, c: np.stack([a * n + i, c * n + i, c * n + i + 1, a * n + i + 1], 1)
    F = np.vstack([g(0, 1), g(3, 2), g(2, 0), g(1, 3), [[2 * n, 3 * n, n, 0], [n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1]]]); U = np.stack([V[:, 1] + V[:, 2] * .7, V[:, 0] + V[:, 2]], 1) / T + o; b.add(V @ R.T + O, F, U[F], [0, moss, grime * r.uniform(.6, 1.3), r.random()], mat); return b
def curve(p0, p1, p2, n=9): t = np.linspace(0, 1, n)[:, None]; p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2)); return p0 * (1 - t) ** 2 + 2 * p1 * t * (1 - t) + p2 * t ** 2
def rail_hull(ctx, p0, p1, h, t=.05): p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = unit((p1 - p0) * (1, 1, 0)); n = np.array([-d[1], d[0], 0]) * t; ctx.hulls.append([tuple(p + s * n + (0, 0, z)) for p in (p0, p1) for s in (-1, 1) for z in (0, h)])
def handrail(b, p0, p1, seed, w=.075, h=.050, **k): ts(b, p0, p1, w, h, TIMBER, seed, checks=1, r=.014, wear=.006, step=.35, **k)
def floor_boards(b, x0, x1, y0, y1, z, seed, along="u", t=.034, nails=(), moss=.1):
    """Deck boards with open joints and iron stains where they are nailed."""
    r = np.random.default_rng(seed); A, B_ = (y0, y1) if along == "u" else (x0, x1); xs = np.r_[A, A + np.cumsum(split_len(B_ - A, .13, .19, r))]
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): j = r.uniform(-.0015, .0015); e = (x0, x1, a + .003, c - .003) if along == "u" else (a + .003, c - .003, y0, y1); tb(b, FL, *e, z - t, z + j, TIMBER, key_seed(seed, i), along, checks=int(r.random() < .3), step=.6, fix=nails, r=.005, wear=.004, moss=moss * r.uniform(.2, 1.6), grime=.45)

# ---------------------------------------------------------------- 0037 gallery bay, 0038 screen
GD, GPY, GT = 2.0, -1.86, .33                              # deck depth, post line, roof slope
GZ = lambda y: 2.62 + (y + 2.28) * GT                      # top of the roof boarding
def groof(ctx, x0, x1, seed, raft):
    b = ctx.b; pl = Plane((x0, -2.28, 2.62 - DECK * math.sqrt(1 + GT * GT)), (1, 0), (0, 1), GT); fr = cov(pl); cl = 2.28 / pl.c; W = x1 - x0; boards(b, fr, 0, W, 0, cl - .015, -.034, -.006, "u", key_seed(seed, "bd"), .15, .22, cheap=True); roofing(b, fr, rect(0, W, -.05, cl - .03), "shingle", key_seed(seed, "sh"), .45, .05)
    for k, x in enumerate(raft): tb(b, fr, x - x0 - .04, x - x0 + .04, .04, cl - .03, -DECK - .10, -.034, TIMBER, key_seed(seed, "rf", k), "v", checks=1, step=.6)
    slab_hull(ctx, pl, rect(0, W, 0, cl)); f = frame((x0, -.004, 0), (0, -1, 0)); zf = GZ(0) + .02; drape(b, f, 0, W, zf - .02, zf + .15, .004, LEAD, key_seed(seed, "up"), nu=max(3, int(W * 4)), nv=3, amp=.004); drape(b, fr, 0, W, cl - .19, cl + .018, .034, LEAD, key_seed(seed, "apr"), nu=max(3, int(W * 5)), nv=4, amp=.006, fn=lambda X, Y: -.012 * np.clip((cl - .02 - Y) / .15, 0, 1)); return pl

# ---------------------------------------------------------------- 0039 quarter-turn timber stair
def flight(ctx, p0, d, n, rise, going, w, seed, first=True, side=(1, 1)):
    """Boards housed in two strings. p0 = foot of the first riser on the centre line, d = direction of ascent. n risers, n - 1 treads."""
    b = ctx.b; p0, d = np.asarray(p0, float), np.r_[unit(d), 0.]; s = np.array([-d[1], d[0], 0]); R = np.stack([d, s, (0, 0, 1)], 1); r = np.random.default_rng(seed); G = lambda k: p0 + d * going * k + (0, 0, rise * k)
    for k in range(1, n): c = p0 + d * (going * (k - .5) + -.018) + (0, 0, rise * k - .020); tim(b, (w - .02, going + .030, .040), c, R @ np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]) @ rot("x", 0) @ rot("y", r.normal(0, .0025)), TIMBER, key_seed(seed, "t", k), r=.008, wear=.011, step=.18, checks=int(r.random() < .4), moss=.10, grime=.45, fix=(-w / 2 + .06, w / 2 - .06))
    sl = math.atan2(rise, going)
    for q in (-1, 1): e = s * q * (w / 2 + .012); lo = G(0) + e + d * .02 + (0, 0, .07) + (0 if first else .42) * (d * going + (0, 0, rise)); hi = G(n - 1) + e + d * .03 + (0, 0, .07); ts(b, lo, hi, .050, .265, TIMBER, key_seed(seed, "st", q), step=.45, checks=2, r=.008, moss=.08, fix=(.25, np.linalg.norm(hi - lo) - .25))
    ctx.hulls.append([tuple(p + s * q * w / 2) for q in (-1, 1) for p in (G(0) + (0, 0, 0), G(0) + d * .02 + (0, 0, rise * .98), G(n - 1) + (0, 0, rise * .55), G(n - 1), G(n - 1) - (0, 0, .30), G(0) + d * .4)])
    return G
def slat_rail(ctx, a, c, seed, h=.95, gap=.125, w=.034):
    """Handrail with plain rods between two raking rails; a and c are points on the walking line."""
    b = ctx.b; a, c = np.asarray(a, float), np.asarray(c, float); handrail(b, a + (0, 0, h), c + (0, 0, h), key_seed(seed, "h"), w=.066, h=.055); d = c - a; L_ = np.linalg.norm(d[:2]); ts(b, a + (0, 0, .135), c + (0, 0, .135), .036, .060, TIMBER, key_seed(seed, "l"), checks=0, step=.8); n = max(1, int(round(L_ / gap)))
    for k in range(n): p = a + d * (k + .5) / n; ts(b, p + (0, 0, .150), p + (0, 0, h - .020), .021, .030, TIMBER, key_seed(seed, "r", k), up=np.r_[unit(d[:2]), 0], checks=0, step=2., r=.004)
    rail_hull(ctx, a, c, h, .03)

