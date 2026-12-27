"""V5, ORRA-2201 to 2220: the farm in the wet months. Rain covers, drained beds, puddles, storm guys."""
from agri_base import *

def _cloth(b, G, seed, t=.0045, mat=OILCLOTH, grime=.45): return cloth(b, G, t, mat, seed, grime)
def _hem(b, P, seed, r=.007, mat=ROPE): return tube(b, P, r, mat, 6, seed)
def _drip(b, k=.5, moss=.4, top=.5): return b.paint(lambda V, C: C + np.stack([k * sstep(top, 0, V[:, 2]), moss * sstep(top * .6, 0, V[:, 2]) * (.5 + noise3(V * 5, 3)), .25 * sstep(top, 0, V[:, 2]), 0 * V[:, 0]], 1))

# ------------------------------------------------------------------ 2201 plank bed with a hood
@lean(.75)
def rain_bed(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, H, z0 = 2.4, 1.10, .50, .09; K = {**KIT, "step": (.2, .06, .06)}
    for i in range(26): blob(b, (g.uniform(-.18, L + .18), g.choice([-.13, W + .13]) + g.uniform(-.09, .09), .012), (g.uniform(.03, .06), g.uniform(.03, .05), .030), LIME if i % 3 else BASALT, key_seed(seed, "g", i), 1, .22, wet=.5, moss=.3)
    prism(b, rect(-.22, L + .22, -.26, W + .26), ((0, 0, .016), np.eye(3)), .12, GRAVEL, seed, grime=.6, wet=.4)
    for x in (.06, L / 2, L - .06): [block(b, (.20, .16, .10), (x, y, .045), mat=LIME, seed=key_seed(seed, "f", x, y), r=.014, step=.06, amp=.004, chips=.008, moss=.4, wet=.3) for y in (.05, W - .05)]
    for s, y in ((-1, .0), (1, W)):                                                              # double skin: boards outside, boards inside, air between
        for k in range(3): beam(b, (-.03, y, z0 + (k + .5) * .137), (L + .03, y, z0 + (k + .5) * .137), .030, .131, TIMBER, key_seed(seed, "s", y, k), **K)
        beam(b, (.03, y - s * .075, z0 + .205), (L - .03, y - s * .075, z0 + .205), .026, .40, TIMBER, key_seed(seed, "i", y), **K); beam(b, (-.05, y - s * .035, H + .012), (L + .05, y - s * .035, H + .012), .150, .030, TIMBER, key_seed(seed, "c", y), **K)
    for x in (0., L):
        for k in range(3): beam(b, (x, .02, z0 + (k + .5) * .137), (x, W - .02, z0 + (k + .5) * .137), .030, .131, TIMBER, key_seed(seed, "e", x, k), **K)
        beam(b, (x, .085, H + .012), (x, W - .085, H + .012), .12, .030, TIMBER, key_seed(seed, "ce", x), **K)
    for x in (.0, L / 2, L): beam(b, (x, -.034, z0 - .02), (x, -.034, H - .004), .085, .045, TIMBER, key_seed(seed, "p", x), up=Y, **K)
    for i, x in enumerate((.62, 1.78)): q = PBuf(); pipe(q, (x, .10, .185), (x, -.125, .160), .021, .016, COPPER, seed + i); lathe(q, [(0, 0), (.040, 0), (.040, .005), (.022, .012), (0, .012)], (x, -.016, .173), -Y, 16, COPPER, seed, closed=False); b.merge(q); block(b, (.24, .22, .06), (x, -.20, .030), mat=LIME, seed=key_seed(seed, "sp", i), r=.018, step=.06, amp=.004, moss=.5, wet=.8)
    zf = soil_box(b, .02, L - .02, .085, W - .085, H - .07, seed)
    for r_, y in enumerate((.26, .52, .80)):
        for i, x in enumerate(np.arange(.22, L - .1, .30)): c = (x + g.normal(0, .015), y + g.normal(0, .015), on(zf, x, y) - .005); (lettuce(b, key_seed(seed, r_, i), c, .115) if r_ == 0 else chard(b, key_seed(seed, r_, i), c, .30) if r_ == 1 else leek(b, key_seed(seed, r_, i), c, .36, 7))
    a = np.linspace(0, math.pi / 2 + .12, 12); hood = lambda x, o=0.: np.stack([0 * a + x, W + .02 + o * np.cos(a) - .92 * (1 - np.cos(a)), H + .03 + (.86 + o) * np.sin(a)], 1)       # ribs like the hood of a pram, open to the front
    for i, x in enumerate(np.linspace(.04, L - .04, 5)): tube(b, hood(x), .0125, WILLOW, 8, key_seed(seed, "h", i), amp=.0008)
    e = hood(0)[-1]; bar(b, (-.05, e[1], e[2] - .012), (L + .05, e[1], e[2] - .012), .017, seed + 5, TIMBER, 9, .004); bar(b, (-.02, W + .02, H + .045), (L + .02, W + .02, H + .045), .016, seed + 6, TIMBER, 9, .004); xs = np.linspace(-.06, L + .06, 25); sag = lambda x: .018 * np.abs(np.sin(np.pi * (x - .04) / ((L - .08) / 4))) ** .8
    G = np.stack([hood(x, .018) - np.c_[0 * a, np.cos(a) * sag(x), np.sin(a) * sag(x)] for x in xs]); v = np.stack([xs, 0 * xs + e[1] - .10, e[2] - .10 + .012 * np.sin(xs * 9)], 1); G = np.concatenate([G, v[:, None]], 1); _cloth(b, G, seed); _hem(b, v - Z * .003, seed); [lash(b, (x, e[1], e[2] - .01), X, .025, key_seed(seed, "t", x), 3) for x in np.linspace(.3, L - .3, 4)]
    for s in (-1, 1): x = 0. if s < 0 else L; tube(b, path(seed, [(x, e[1], e[2] - .02), (x + s * .03, e[1] - .10, e[2] - .35), (x + s * .02, -.05, H + .02)], .01, 10), .005, ROPE, 5, seed + s); [beam(b, (x, y0, H + .03), (x, y1, z1), .024, .030, TIMBER, key_seed(seed, "st", s, y0), **K) for y0, y1, z1 in ((.50, .28, e[2] - .04),)]
    for i in range(12): beam(b, (.10 + i * (L - .2) / 11, -.64, .052), (.10 + i * (L - .2) / 11, -.30, .052), .115, .022, TIMBER, key_seed(seed, "d", i), wet=.4, **K)
    [beam(b, (0, y, .024), (L, y, .024), .050, .036, TIMBER, key_seed(seed, "du", y), wet=.5, **K) for y in (-.57, -.37)]
    _drip(b, .45, .5, .45); return res(b, [box_hull(-.06, L + .06, -.06, W + .06, 0, H + .03), box_hull(0, L, -.64, -.30, 0, .063)] + [[(x, y, z) for x in (-.06, L + .06) for y, z in ((W + .06, H + .03), (W + .06, H + .42), (W - .24, H + .85), (e[1] - .1, e[2] + .03), (e[1] - .1, e[2] - .04))]], pivot="front left corner of the bed at ground level", view=dict(FV, fill=.80), close=dict(at=(.75, .1, .65), dist=1.5), notes="Vegetable bed for the rainy season, 2.4 x 1.1 m, 0.53 m high: double board walls on stone feet in a gravel strip, copper drain spouts, and a waxed hood on bent ribs that is open to the front. A duckboard lies along the -Y side.")

# ------------------------------------------------------------------ 2202 fan bed under a rain spout
@lean(.8)
def herb_fan(seed):
    b = PBuf(); g = np.random.default_rng(seed); R0, R1, a0, a1 = .46, 1.55, math.radians(202), math.radians(338); P = lambda r, a, z=0.: A([r * math.cos(a), r * math.sin(a), z]); n = 5; zs = lambda r: .40 - .16 * (r - R0) / (R1 - R0)
    def ring(R, z0, z1, w, m, key, lo=0):
        for i in range(m): u, v = a0 + (a1 - a0) * i / m, a0 + (a1 - a0) * (i + 1) / m; c = (u + v) / 2; ln = 2 * R * math.sin((v - u) / 2); block(b, (ln - .008, w, z1 - z0), P(R, c, (z0 + z1) / 2), rot("z", c + math.pi / 2), LIME, key_seed(seed, key, i), r=.016, step=.065, amp=.005, chips=.012, moss=.30, wet=.25, grime=.6)
    ring(R1 - .06, -.04, .17, .13, 9, "a"); ring(R1 - .07, .172, .30, .14, 8, "b"); ring(R0 + .02, -.02, .34, .10, 5, "c")
    for i in range(n + 1):                                                                      # spokes: stones on edge fall outwards
        a = a0 + (a1 - a0) * i / n; m = 3
        for k in range(m): r0, r1 = R0 + .06 + (R1 - R0 - .19) * k / m, R0 + .06 + (R1 - R0 - .19) * (k + 1) / m; r = (r0 + r1) / 2; block(b, (r1 - r0 - .008, .085, .36), P(r, a, zs(r) - .13 + .02 * (k == 0)), rot("z", a), LIME, key_seed(seed, "sp", i, k), r=.014, step=.065, amp=.004, chips=.010, moss=.35, wet=.2, grime=.6)
    for i in range(n):
        u, v = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; A_, R_ = np.meshgrid(np.linspace(u + .02, v - .02, 7), np.linspace(R0 + .05, R1 - .11, 12), indexing="ij"); X_, Y_ = R_ * np.cos(A_), R_ * np.sin(A_); G = np.stack([X_, Y_, zs(R_) - .055 + .022 * noise3(np.stack([X_, Y_, 0 * X_], -1).reshape(-1, 3) * 6, 3).reshape(X_.shape)], -1); sheet(b, G[::-1], SOIL, key_seed(seed, "so", i), .02, wet=.35); m = (u + v) / 2
        for j, (r, da) in enumerate(((.72, 0.), (.98, .13), (1.02, -.13), (1.27, .06), (1.30, -.18))):
            c = P(r, m + da * (.9 if i % 2 else 1.1), zs(r) - .06); s = key_seed(seed, "h", i, j)
            if i == 0: mound(b, s, c, .13, .17, ("creeper", "orchard"), .050, .036, 26, 6)
            elif i == 1: blades(b, np.tile(c, (46, 1)) + np.c_[g.normal(0, .035, (46, 2)), np.zeros(46)], g.uniform(0, 6.28, 46), g.uniform(.03, .45, 46), g.uniform(.1, .7, 46), g.uniform(.18, .28, 46), .005, CELL["succulent"], s, 3); at(b, c, spires, s, (0, 0, 0), .06, (.22, .30), 5, "petal_purple", "stalk_green")
            elif i == 2: rosette(b, s, 12, .12, .062, "shade", FINE, (.12, 1.15), .3, .07, center=c, cup=.2, droop=.3)
            elif i == 3: mound(b, s, c, .12, .13, ("shrub", "creeper"), .024, .020, 48, 8, LEAF2)
            else: rosette(b, s, 10, .15, .055, "dock", LEAF8, (.10, 1.0), .35, .08, center=c, cup=.2, droop=.35, stalkcell="stalk_red")
    # pillar with a spout over a bowl of pebbles
    for k, (h, w) in enumerate(((.24, .34), (.30, .30), (.28, .27))): z = sum((.24, .30, .28)[:k]); block(b, (w, w * .9, h - .006), (0, .16, z + h / 2), mat=LIME, seed=key_seed(seed, "pi", k), r=.016, step=.06, amp=.004, chips=.010, moss=.4, wet=.3, grime=.6)
    block(b, (.36, .33, .07), (0, .16, .855), mat=LIME, seed=seed + 4, r=.018, step=.06, amp=.004, chips=.010, moss=.5, wet=.4); sp = PBuf(); block(sp, (.15, .34, .10), (0, -.07, .72), mat=LIME, seed=seed + 5, r=.014, step=.04, amp=.002, chips=.006, wet=.6, moss=.4); sp.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .055 * np.clip(1 - np.abs(V[:, 0]) / .052, 0, 1) ** .6 * (V[:, 2] > .74) * (V[:, 1] < .06)]); b.merge(sp)
    lathe(b, [(0, .02), (.30, .02), (.375, .16), (.385, .34), (.375, .355), (.325, .355), (.315, .30), (.25, .22), (0, .21)], (0, -.235, 0), n=30, mat=LIME, seed=seed + 6, closed=False, moss=.35, wet=.6); q = PBuf(); g2 = np.random.default_rng(seed + 7)
    for k in range(64): a, r = k * 2.39996, .275 * math.sqrt((k + .5) / 64); s = g2.uniform(.030, .046); blob(q, (r * math.cos(a), -.235 + r * math.sin(a), .285 + .02 * (1 - r / .28) + g2.uniform(-.008, .008)), (s, s * .8, s * .6), (LIME, BASALT, SAND)[k % 3], key_seed(seed, "pb", k), 1, .16, wet=.9, moss=.1)
    b.merge(q); prism(b, [(.29 * math.cos(t), -.235 + .29 * math.sin(t)) for t in np.linspace(0, 6.283, 25)[:-1]], ((0, 0, .272), np.eye(3)), .03, GRAVEL, seed, wet=1.)
    s = np.linspace(0, 1, 9); W_ = np.stack([np.stack([u * (.040 - .012 * s) + .002 * np.sin(s * 14), -.235 - .008 + .003 * np.cos(s * 11 + u), .705 - .39 * s], 1) for u in np.linspace(-1, 1, 5)]); sheet(b, W_[::-1], WATER, seed, .006)
    ferns(b, [(.24, .34, 0), (-.26, .32, 0), (.33, .10, .0)], seed, 6, .24); _drip(b, .55, .6, .5); hs = [[tuple(P(r, a, z)) for r in (R0 + .02, R1) for a in (a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n) for z in (0, .31)] for i in range(n)]
    return res(b, hs + [box_hull(-.18, .18, -.02, .33, 0, .89), disc_hull(.39, 0, .355, 10, (0, -.235)), box_hull(-.08, .08, -.25, 0, .66, .78)], pivot="centre of the fan at the foot of the pillar, ground level", view=dict(FV, az=-104, eye=1.8, fill=.82), close=dict(at=(0, -.35, .5), dist=1.6), notes="Fan-shaped herb bed for wet ground, radius 1.55 m, opening to -Y. Five wedges fall outwards between stones on edge, so rain never stands. Water from the wall behind enters the pillar, leaves by the stone spout and seeps away in a bowl of pebbles. The falling water is part of the mesh (own material slot).")

# ------------------------------------------------------------------ 2203 ridges after a week of rain
def _wet_ground(L=4.):
    """Ridges of ORRA-0203, washed lower in the middle and cut by one cross drain."""
    def own(x, y): r = ridges(x, y); d = np.exp(-((x - 2.62 - .06 * np.sin(y * 5)) / .10) ** 4); low = r - .022 * sstep(.02, .09, r); return low * (1 - d) + np.minimum(low, -.075) * d
    return between(own, ridges, L, .4)
@lean(.8)
def wet_strip(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W = 4., 3.6; zf = _wet_ground(); field(b, 0, L, -W / 2, W / 2, .055, zf, SOIL, lambda x, y, z: np.stack([.35 + .6 * sstep(.02, -.045, z), .22 * sstep(-.01, -.05, z), np.clip(.35 - 3 * z, 0, 1), .5 + 0 * x], -1)); clods(b, 60, .1, L - .1, -W / 2 + .1, W / 2 - .1, zf, seed, (.012, .030), .55)
    for r_ in range(-2, 3):
        for k in range(16):
            x = .13 + k * .25 + g.normal(0, .02); y = r_ * .6 + g.normal(0, .02)
            if abs(x - 2.62) < .17 or (r_ == 0 and k in (3, 4)) or (r_ == 1 and k > 13): continue
            leek(b, key_seed(seed, r_, k), (x, y, on(zf, x, y) - .01), g.uniform(.36, .52), 8)
    for i, (x, y, ln, a) in enumerate(((1.0, -.30, 1.90, .02), (2.98, -.30, 1.94, -.015))):                                       # boards to walk on, on cross pieces in one furrow
        d = A([math.cos(a), math.sin(a), 0]); c = A([x, y, .062]); beam(b, c - d * ln / 2, c + d * ln / 2, .235, .038, TIMBER, key_seed(seed, "b", i), wet=.5, moss=.1, **{**KIT, "bow": .004}); [beam(b, c + d * s * ln * .36 + (0, -.24, -.042), c + d * s * ln * .36 + (0, .24, -.042), .085, .046, TIMBER, key_seed(seed, "s", i, s), wet=.6, **KIT) for s in (-1, 1)]
    hand(b, "spade", (2.55, .52, .03), leaning((0, 0, 0), 1.10, 1.045, 1.9), seed)
    return res(b, module=(L, W, 0), tiles=("x",), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="middle of the start edge, at mean ground level", view=dict(FV, eye=2.3, ground_z=-.14, fill=.86), close=dict(at=(2.2, -.3, .1), dist=1.8), notes="Leek ridges after heavy rain, 4 x 3.6 m: washed ridges, a drain cut across them and boards laid in one furrow (top at 0.08 m). End profiles are those of ORRA-0203, so the strips join along X. The standing water is a separate mesh. No collision: use the landscape below it.")
def wet_strip_water(seed):
    b = PBuf(); L, W, z = 4., 3.6, -.040; zf = _wet_ground(); q = PBuf(); field(q, .0, L, -W / 2, W / 2, .08, lambda x, y: z + 0 * x, WATER); V, F, U = q.V[0], q.F[0], q.U[0]; k = (zf(V[:, 0], V[:, 1]) < z + .014)[F].any(1); b.add(V, F[k], U[k], q.C[0], WATER)
    return res(b, module=(L, W, 0), tiles=("x",), pivot="same as ORRA-2203_RidgeStrip_StandingWater", view=dict(ground=False, refs=False, fill=1.0, eye=2.3), notes="Standing water for the wet ridges, level 4 cm below the pivot, following furrows and cross drain. Same position and rotation as the ground piece.")

# ------------------------------------------------------------------ 2204 stubble with a straw path
RUTS = ((-.98, .16), (.96, .15))
def _rut_ground(x, y, L=3.):
    e = sstep(.0, .55, np.minimum(x, L - x)); r = sum(np.exp(-((y - y0 - .05 * np.sin(x * 2.1 + y0)) / w) ** 4) for y0, w in RUTS); lip = sum(np.exp(-((np.abs(y - y0 - .05 * np.sin(x * 2.1 + y0)) - w - .07) / .055) ** 2) for y0, w in RUTS); tread = .010 * np.sin(x * 48) * r; return stubble_ground(x, y) + e * (-.082 * r + .030 * lip + tread)
@lean(.8)
def straw_causeway(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 3.; field(b, 0, L, -L / 2, L / 2, .06, _rut_ground, SOIL, lambda x, y, z: np.stack([.35 + .6 * sstep(-.01, -.05, z), .10 * sstep(-.02, -.06, z), np.clip(.3 - 6 * z, 0, 1), .5 + 0 * x], -1)); ys = -1.4 + .2 * np.arange(15); out = lambda x, y: abs(y) > .42 and all(abs(y - y0 - .05 * math.sin(x * 2.1 + y0)) > w + .03 or min(x, L - x) < .28 for y0, w in RUTS); stubble_rows(b, 0, L, ys, _rut_ground, seed, .070, out)
    for i in range(11): x = .14 + i * .272; ln = g.uniform(.80, .96); bar(b, (x + g.normal(0, .02), -ln / 2, .006), (x + g.normal(0, .02), ln / 2, .008), g.uniform(.016, .024), key_seed(seed, "p", i), TIMBER, 7, .010)          # brushwood under the straw
    n = 2300; x, y = g.uniform(.02, L - .02, n), np.clip(g.normal(0, .20, n), -.46, .46); a = g.normal(0, .55, n) + (g.random(n) < .3) * 1.57; e = g.normal(0, .12, n); d = np.stack([np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)], 1); ln = np.minimum(g.uniform(.10, .34, n), 2 * (np.minimum(x, L - x) - .005) / np.maximum(np.abs(d[:, 0]), .05)); s = nrm(np.cross(np.tile(Z, (n, 1)), d)); h = .052 * np.exp(-(y / .34) ** 4); lobox(b, np.stack([ln, np.full(n, .0062), np.full(n, .0040)], 1), np.stack([x, y, _rut_ground(x, y) + h * g.uniform(.45, 1.1, n) + .010], 1), np.stack([d, s, np.cross(d, s)], 2), STRAW, seed, .0004, .35)
    field(b, 0, L, -.44, .44, .055, lambda x, y: _rut_ground(x, y) + .054 * np.exp(-(y / .36) ** 6) + .012 * pnoise_xy(x, y, L, 40, 5, 1, L) - .006, STRAW, lambda x, y, z: np.stack([.25 + 0 * x, 0 * x, .45 + 0 * x, .5 + 0 * x], -1)); straw_bits(b, seed + 1, 200, .1, L - .1, -1.4, 1.4, lambda x, y: _rut_ground(x, y))
    return res(b, module=(L, L, 0), tiles=("x",), pivot="middle of the start edge, at mean ground level", view=dict(FV, eye=1.9, ground_z=-.17, fill=.84), close=dict(at=(1.2, -.3, .05), dist=1.5), notes="Stubble in the wet season, 3 x 3 m: a path of straw over brushwood runs along X between two deep wheel ruts. Repeats along X; both sides keep the ground and rows of ORRA-0204. The water in the ruts is a separate mesh. No collision.")
def causeway_water(seed):
    b = PBuf(); L, z = 3., -.040
    for y0, w in RUTS: q = PBuf(); field(q, .10, L - .10, y0 - .26, y0 + .26, .05, lambda x, y: z + .0009 * np.sin(x * 17 + y * 13), WATER); V, F, U = q.V[0], q.F[0], q.U[0]; k = (_rut_ground(V[:, 0], V[:, 1]) < z + .012)[F].any(1); b.add(V, F[k], U[k], q.C[0], WATER)
    return res(b, module=(L, L, 0), pivot="same as ORRA-2204_StubblePatch_StrawCauseway", view=dict(ground=False, refs=False, fill=1.0, eye=1.9), notes="Puddles for the two wheel ruts, level 4 cm below the pivot. Same position and rotation as the ground piece.")

# ------------------------------------------------------------------ 2205 grain flattened by a storm
def laid_grain(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, n = 2., 340; x = np.sort(g.uniform(.02, L - .02, n)); K, D_, PH, BR = [], [], [], []
    for i in range(n):
        f = g.random(); up = noise3(A([[x[i] * 1.7, 3., 1.]]), 7)[0]; t = np.clip(g.normal(.62 - .45 * up, .16), .08, 1.); az = -1.15 + .5 * math.sin(x[i] * 3.1) + g.normal(0, .28); c = arc((x[i], g.normal(.05, .075), -.02), az, .12 + .35 * t, 1.15 * t + .30, g.uniform(.86, 1.06), 7, .9); c[:, 2] = np.maximum(c[:, 2], .02 + .05 * g.random()); limb(b, c, np.linspace(.0027, .0014, 7), ATLAS, key_seed(seed, i), seg=3, cell=CELL["grass_dry"], k_sp=99, sp=(.12, .22), sway=(0, .35), phase=f); e = c[-1]; T = nrm(c[-1] - c[-2]); q_ = nrm(T - Z * g.uniform(.3, .9)); q = np.linspace(0, 1, 7)[:, None]; ear = e + (T * (1 - q * .5) + q_ * q * .5) * q * .095; ear[:, 2] = np.maximum(ear[:, 2], .015); K.append(ear); D_.append(np.gradient(ear, axis=0)); PH.append(np.full(7, f)); BR.append(c[[2, 4]])
    k = np.concatenate(K); d = nrm(np.concatenate(D_)); ph = np.concatenate(PH); sprigs(b, k, d, 4, .006, .021, .0105, ("grass_dry", "seedhead"), seed + 1, None, LEAF2, sway=.35, phase=ph, shade=.12, probs=(.7, .3)); needles(b, k[1::2], d[1::2], 2, .085, .0022, "grass_dry", seed + 2, spread=.35, sway=.4, phase=ph[1::2]); r = np.concatenate(BR); blades(b, r, g.uniform(-2.2, -.2, len(r)), g.uniform(.6, 1.1, len(r)), g.uniform(.7, 1.6, len(r)), g.uniform(.16, .30, len(r)), .011, CELL["grass_dry"], seed + 3, 4)
    m = 26; x = g.uniform(.05, L - .05, m); [at(b, (q, g.uniform(-.55, .10), 0), rosette, key_seed(seed, "w", i), 6, .09, .035, "creeper" if i % 3 else "dock", LEAF_LONG, (.5, 1.2), .3, .0) for i, q in enumerate(x)]
    b.paint(lambda V, C: C + np.stack([.35 * sstep(.35, 0, V[:, 2]), 0 * V[:, 0], .15 * sstep(.3, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return res(b, module=(2, 0, 0), pivot="start of the row at ground level", view=dict(FV, fill=.80), close=dict(at=(1., -.3, .3), dist=1.3), notes="Ripe grain laid flat by wind and rain, one 2 m row falling towards -Y, 0.3 to 0.7 m high with weeds coming through. Rows 0.3 m apart cover each other. Stands on any ground. No collision.")

# ------------------------------------------------------------------ 2206 crowned lands with water furrows
def _crown(x, y, L=3., W=3.6):
    u = (np.asarray(y) + W / 2) % 1.2 - .6; k = .075 * np.cos(np.pi * u / 1.2) - .02; f = -.115 * np.exp(-((np.abs(u) - .6) / .13) ** 4); return k + f + .012 * pnoise_xy(x, y, L, 9, 31, 2, Ly=W) + .007 * pnoise_xy(x, y, L, 33, 32, 1, Ly=W)
@lean(.8)
def crowned_beds(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W = 3., 3.6; field(b, 0, L, -W / 2, W / 2, .06, _crown, SOIL, lambda x, y, z: np.stack([.25 + .7 * sstep(.0, -.07, z), .25 * sstep(-.03, -.08, z), np.clip(.35 - 3 * z, 0, 1), .5 + 0 * x], -1)); clods(b, 40, .1, L - .1, -W / 2 + .1, W / 2 - .1, _crown, seed, (.010, .024), .55)
    for c in (-1.2, 0., 1.2):
        for r_ in range(5):
            y = c + (r_ - 2) * .19; n = int(L * 27); x = np.repeat((np.arange(n) + g.uniform(.15, .85, n)) * L / n, 4); m = len(x); yy = y + g.normal(0, .012, m); blades(b, np.stack([x + g.normal(0, .006, m), yy, _crown(x, yy) - .01], 1), g.uniform(0, 6.283, m), g.uniform(.03, .40, m), g.uniform(.2, 1.1, m), g.uniform(.15, .25, m), .0085, CELL["grass_river"], key_seed(seed, c, r_), 3, shade=.30)
    return res(b, module=(L, W, 0), tiles=("x", "y"), pivot="middle of the start edge, at mean ground level", view=dict(FV, eye=2.2, ground_z=-.18, fill=.86), close=dict(at=(1.2, -.45, .05), dist=1.6), notes="Winter grain on three crowned beds, 3 x 3.6 m: each bed is 0.9 m wide, rises 6 cm in the middle and sheds rain into deep water furrows 1.2 m apart. Repeats in both directions. Its profile differs from the 0.6 m ridges of ORRA-0203: leave a headland between them. The water is a separate mesh. No collision.")
def crowned_water(seed):
    b = PBuf(); L, W, z = 3., 3.6, -.075; q = PBuf(); field(q, 0, L, -W / 2, W / 2, .06, lambda x, y: z + 0 * x, WATER); V, F, U = q.V[0], q.F[0], q.U[0]; k = (_crown(V[:, 0], V[:, 1]) < z + .012)[F].any(1); b.add(V, F[k], U[k], q.C[0], WATER)
    return res(b, module=(L, W, 0), tiles=("x", "y"), pivot="same as ORRA-2206_YoungGrain_CrownedBeds", view=dict(ground=False, refs=False, fill=1.0, eye=2.2), notes="Water in the furrows between the crowned beds, level 7.5 cm below the pivot. Same position and rotation as the ground piece; repeats in both directions.")

# ------------------------------------------------------------------ 2207 lettuces under a low waxed tunnel
TH, TW = .52, .46                                                                             # height and half width of the tunnel
def _tun(t): return A([TW * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .8, TH * np.abs(np.sin(t)) ** .8])
def _tunnel_rows(b, seed, L):
    g = np.random.default_rng(seed)
    for r_, y in enumerate((-.21, .0, .21)):
        for i, x in enumerate(np.arange(.13 + .06 * (r_ % 2), L - .05, .27)): lettuce(b, key_seed(seed, r_, i), (x + g.normal(0, .012), y + g.normal(0, .012), .012), g.uniform(.095, .125)) if (r_ + i) % 5 else rosette(b, key_seed(seed, r_, i), 15, .12, .085, "dock", FINE, (.08, 1.1), .4, .02, center=(x, y, .012), cup=.25, droop=.3)
    field(b, 0, L, -.52, .52, .08, lambda x, y: .012 + .030 * np.exp(-(y / .42) ** 6) - .030 + .010 * pnoise_xy(x, y, L, 11, 6, 2) + .006 * pnoise_xy(x, y, L, 34, 7, 1), SOIL, lambda x, y, z: np.stack([.2 + .4 * sstep(.40, .5, np.abs(y)), 0 * x, .3 + 0 * x, .5 + 0 * x], -1))
def _tunnel_cloth(b, seed, xs, up, amp=1.):
    """Waxed sheet over the hoops; on the -Y side it is rolled up to the angle `up`."""
    t = np.linspace(-.02, np.pi - up, 21); n = len(xs); G = np.zeros((n, 21, 3))
    for i, x in enumerate(xs): k = np.abs(np.sin(np.pi * x / .5)) ** .7; p = np.stack([_tun(max(q, .0)) for q in t]); r = 1 + .014 / TH - .045 * k * amp * np.sin(np.clip(t, 0, np.pi)); G[i] = np.c_[np.full(21, x), p[:, 0] * r, p[:, 1] * r + .004]
    G[:, 0, 2] = .012; _cloth(b, G, seed); return G
@lean(.85)
def waxed_tunnel(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 2.; _tunnel_rows(b, seed, L); xs = np.linspace(0, L, 33); up = 1.02; G = _tunnel_cloth(b, seed, xs, up)
    for i in range(4): x = i * .5; t = np.linspace(-.35, np.pi + .35, 22); P = np.stack([np.r_[x, _tun(np.clip(q, 0, np.pi))] - Z * .30 * max(0, -q, q - np.pi) for q in t]); tube(b, P, .0105, WILLOW, 7, key_seed(seed, "h", i), amp=.0006)
    e = G[:, -1]; rl = e + np.c_[0 * xs, 0 * xs - .012, 0 * xs - .022]; tube(b, rl, .034, OILCLOTH, 9, seed, amp=.004, freq=22); [wrap(b, (x, e[0, 1] - .012, np.interp(x, xs, e[:, 2]) - .022), X, .036, .0035, 2, .009, key_seed(seed, "t", x)) for x in (.25, 1.25)]
    for i, x in enumerate(np.arange(.10, L, .22)): s = g.uniform(.055, .085); blob(b, (x + g.normal(0, .02), TW + .045 + g.normal(0, .015), .030), (s, s * .75, .045), LIME if i % 3 else BASALT, key_seed(seed, "st", i), 1, .18, wet=.5, moss=.3)
    return res(b, [box_hull(0, L, -.30, TW + .10, 0, TH + .03)], module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="start of the row, middle of the bed, at ground level", view=dict(FV, fill=.80), close=dict(at=(.95, -.25, .2), dist=1.2), notes="Three rows of lettuce on a low bed under a waxed tunnel, 2 m long, 1 m wide and 0.54 m high. The sheet is held down by stones at the back and rolled up on the -Y side for picking. Repeats along X; close the ends with ORRA-2207 End.")
@lean(.85)
def tunnel_end(seed):
    b = PBuf(); g = np.random.default_rng(seed); n = 13; xs = np.linspace(0, .62, n); t = np.linspace(0, np.pi - 1.02, 21); k = 1 - (xs / .62) ** 1.7 * .97; G = np.zeros((n, 21, 3))
    for i, x in enumerate(xs): p = np.stack([_tun(q) for q in t]); r = 1 + .014 / TH; w = .010 * np.sin(t * 13) * (x / .62) * k[i]; G[i] = np.c_[np.full(21, x), p[:, 0] * r * (.10 + .90 * k[i]), np.maximum(p[:, 1] * r * k[i] + .004 + w, .008 + .004 * np.sin(t * 9) * (x > .5))]
    _cloth(b, G, seed); e = G[:, -1]; tube(b, e + np.c_[0 * xs, 0 * xs - .010, 0 * xs - .014 * k], .034 * (.35 + .65 * k), OILCLOTH, 9, seed, amp=.004, freq=22); t = np.linspace(-.35, np.pi + .35, 22); P = np.stack([np.r_[0., _tun(np.clip(q, 0, np.pi))] - Z * .30 * max(0, -q, q - np.pi) for q in t]); tube(b, P, .0105, WILLOW, 7, seed, amp=.0006)
    peg(b, (.80, 0, .015), (.35, 0, 1), .30, .016, seed); tube(b, path(seed, [(.60, 0, .025), (.70, .01, .040), (.79, 0, .055)], 0, 8), .0055, ROPE, 6, seed); wrap(b, (.61, 0, .024), X, .034, .0045, 3, .011, seed); [blob(b, (x, y, .028), (.07, .055, .042), LIME, key_seed(seed, x), 1, .18, wet=.5, moss=.3) for x, y in ((.12, TW + .03), (.34, TW - .08))]
    return res(b, [[(0, -TW, 0), (0, TW, 0), (0, -.3, TH), (0, .3, TH), (.66, -.05, 0), (.66, .05, 0), (.66, 0, .05)]], connections=[("start", (0, 0, 0), (-1, 0, 0))], pivot="end of the row, middle of the bed, at ground level", view=dict(FV, az=-60, fill=.70), close=dict(at=(.3, 0, .2), dist=1.1), notes="End of the waxed tunnel: the sheet is drawn together and tied to a peg. Goes to the +X end of a row; turned by 180 degrees it would put the rolled side at the back, so mirror it (scale Y by -1) for the start of a row.")

# ------------------------------------------------------------------ 2208 beans drying under a lean-to roof
@lean(.75)
def bean_rack(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, D = 2.6, 1.15; zf, zb = 2.16, 1.70; K = {**KIT, "step": (.2, .06, .06)}
    for x in (.12, L - .12):
        beam(b, (x, 0, -.35), (x, 0, zf), .085, .085, TIMBER, key_seed(seed, "f", x), up=X, **K); beam(b, (x, D, -.35), (x, D, zb), .085, .085, TIMBER, key_seed(seed, "b", x), up=X, **K); beam(b, (x, -.22, zf + .045 + .22 * .4), (x, D + .24, zb + .045 - .24 * .4), .060, .085, TIMBER, key_seed(seed, "r", x), **K); beam(b, (x, .02, zf - .52), (x, .50, zf - .175), .055, .055, TIMBER, key_seed(seed, "k", x), **K); [block(b, (.24, .24, .09), (x, y, .012), rot("z", .1), LIME, key_seed(seed, "s", x, y), r=.016, step=.06, amp=.005, moss=.45, wet=.3) for y in (0, D)]
    for y, z in ((0, zf - .055), (D, zb - .055)): beam(b, (-.08, y, z), (L + .08, y, z), .075, .090, TIMBER, key_seed(seed, "p", y), **K)
    dn = unit([0, D + .46, (zb - zf) * (D + .46) / D]); O = A([-.16, -.25, zf + .100 + .25 * .4]); S = (D + .52) / dn[1]; [beam(b, O + dn * s - Z * .004, O + X * (L + .32) + dn * s - Z * .004, .050, .024, TIMBER, key_seed(seed, "bt", s), up=np.cross(dn, X) * -1, **K) for s in np.linspace(.06, S - .10, 6)]; shake_roof(b, O, X, dn, L + .32, S, 6, key_seed(seed, "sh"), lo=.11, hi=.21, moss=.55)
    Q = []; n = 8
    for i in range(n):                                                                          # poles lean out below the roof, beans hang clear of the leaves
        x = .32 + i * (L - .64) / (n - 1); p0, p1 = A([x + g.normal(0, .02), .86, -.08]), A([x + g.normal(0, .02), .06, zf - .12]); q = np.linspace(0, 1, 9)[:, None]; C_ = p0 + (p1 - p0) * q; bar(b, p0, p1 + (p1 - p0) * .03, .0125, key_seed(seed, "c", i), TIMBER, 8, .004); Q.append(C_)
    bar(b, (.02, .075, zf - .13), (L - .02, .075, zf - .13), .018, seed + 3, TIMBER, 8, .006); bar(b, (.02, .48, 1.02), (L - .02, .48, 1.02), .016, seed + 4, TIMBER, 8, .006); [lash(b, (Q[i][0, 0], .48, 1.02), (0, -1, 1), .026, key_seed(seed, "l", i), 2) for i in range(n)]
    vines(b, Q, key_seed(seed, "v"), 34, "creeper", (.075, .105), .020, 6, .04, .97, False, 8)
    for i in range(n):
        for j in range(9): t = g.uniform(.25, .97); p0 = A([np.interp(t, np.linspace(0, 1, 9), Q[i][:, k]) for k in range(3)]); p = p0 + A([g.normal(0, .03), -.045 - g.uniform(0, .04), -.02]); limb(b, np.vstack([p0, arc(p, -1.57 + g.normal(0, .5), 2.75, .3, g.uniform(.15, .24), 6)]), .0068 * A([.22, .35, .95, 1, .95, .8, .3]), ATLAS, key_seed(seed, i, j), seg=5, cell=CELL["stalk_green" if j % 3 else "grass_dry"], k_sp=99, sp=(.04, .06), sway=(.1, .3))
    basket(b, (1.9, -.42, 0), .15, .21, .24, seed, 14, .009, .5, 1., "ears"); [limb(b, arc((1.9 + g.normal(0, .06), -.42 + g.normal(0, .06), .19 + .003 * i), g.uniform(0, 6.28), 1.45, .2, .17, 5), .0066 * A([.5, 1, 1, .8, .3]), ATLAS, i, seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.04, .06)) for i in range(18)]; lathe(b, [(0, .17), (.195, .17), (.195, .176), (0, .18)], (1.9, -.42, 0), n=16, mat=WILLOW, seed=seed, closed=False)
    for i in range(7): block(b, (.30, .20, .07), (.18 + i * .375, D + .33 + g.normal(0, .02), .006), rot("z", g.normal(0, .08)), LIME, key_seed(seed, "dr", i), r=.018, step=.06, amp=.005, moss=.5, wet=.8)
    _drip(b, .5, .5, .4); return res(b, [box_hull(x - .05, x + .05, y - .05, y + .05, 0, z) for x in (.12, L - .12) for y, z in ((0, zf), (D, zb))] + [[(x, y, z + dz) for x in (-.16, L + .16) for y, z in ((-.25, zf + .18), (D + .26, zb - .02)) for dz in (0, .09)], [(x, y, z) for x in (.25, L - .25) for y, z in ((.98, 0), (.80, 0), (.12, zf - .2), (-.06, zf - .2))]], pivot="front left corner line, foot of the front posts at ground level", view=dict(FV, fill=.84), close=dict(at=(1.2, .1, 1.35), dist=1.7), notes="Beans in a wet summer: eight poles lean outwards under a shake roof, 2.6 x 1.2 m and 2.4 m high, so the pods hang free and dry. The roof falls to the back and drips on a row of flat stones. Leaves carry wind data; the leaning plants have one collision hull.")

# ------------------------------------------------------------------ 2209 cane row under a ridge of waxed cloth
@lean(.8)
def cane_canopy(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 2.4; K = {**KIT, "step": (.2, .06, .06)}; zf = lambda x, y: .24 * np.exp(-(y / .30) ** 4) + .085 * np.exp(-((np.abs(y) - .74) / .10) ** 2) - .06 * sstep(.80, .90, np.abs(y)) + .018 + .012 * pnoise_xy(x, y, L, 10, 8, 2) + .007 * pnoise_xy(x, y, L, 36, 9, 1); field(b, 0, L, -.95, .95, .07, zf, SOIL, lambda x, y, z: np.stack([.2 + .7 * sstep(.08, .02, z), .3 * sstep(.60, .80, np.abs(y)), np.clip(.35 - 1.2 * z, 0, 1), .5 + 0 * x], -1))
    beam(b, (0, 0, -.45), (0, 0, 2.10), .080, .080, TIMBER, seed, up=X, **K); beam(b, (0, -.52, 1.70), (0, .52, 1.70), .060, .070, TIMBER, seed + 1, **K); [beam(b, (0, s * .04, 1.36), (0, s * .36, 1.665), .045, .045, TIMBER, key_seed(seed, "k", s), **K) for s in (-1, 1)]; beam(b, (0, 0, 2.125), (L, 0, 2.125), .050, .050, TIMBER, seed + 2, **K); [beam(b, (0, s * .53, 1.700), (L, s * .53, 1.700), .040, .050, TIMBER, key_seed(seed, "e", s), **K) for s in (-1, 1)]
    xs = np.linspace(0, L, 25); v = np.linspace(-1, 1, 19)
    G = np.stack([np.stack([0 * v + x, v * .70, 2.158 - .40 * np.abs(v) * 1.12 - .035 * np.sin(np.pi * np.abs(v)) * np.abs(math.sin(math.pi * x / .8)) + .004 * np.sin(x * 2 * np.pi / .4)], 1) for x in xs]); _cloth(b, G, seed); [_hem(b, G[:, k] + (0, 0, -.004), seed + k, .0065) for k in (0, -1)]
    for s, k in ((-1, 0), (1, -1)):
        for i, x in enumerate((.3, 1.1, 1.9)): p = A([x, s * .70, np.interp(x, xs, G[:, k, 2])]); cords(b, [p], [(x, s * .545, 1.705)], .004, key_seed(seed, "c", s, i)); wrap(b, (x, s * .53, 1.70), X, .035, .004, 3, .009, key_seed(seed, "w", s, i))
    for z in (.72, 1.18): [tube(b, [(0, s * .055, z), (L / 2, s * .062, z - .010), (L, s * .055, z)], .0028, IRON, 5, key_seed(seed, z, s)) for s in (-1, 1)]; [staple(b, (0, s * .042, z), (0, s, 0), .03, seed) for s in (-1, 1)]
    for i, x in enumerate(np.arange(.10, L, .165)): raspberry(b, key_seed(seed, i), g.uniform(1.25, 1.62), (x + g.normal(0, .03), g.normal(0, .035), on(zf, x, 0) - .02), None, 8 if i % 2 else 5)
    return res(b, [box_hull(-.04, .04, -.04, .04, 0, 2.13), box_hull(0, L, -.10, .10, 0, 1.4), [(x, y, z) for x in (0, L) for y, z in ((-.71, 1.68), (.71, 1.68), (0, 2.17), (0, 2.10), (-.71, 1.65), (.71, 1.65))]], module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="foot of the first post at ground level", view=dict(FV, fill=.84), close=dict(at=(1.0, -.1, 1.15), dist=1.6), notes="Red-berried canes on an earth ridge with a ditch on both sides, under a ridge-shaped waxed cloth on T-posts. Module 2.4 m along X with one post per piece; finish the row with one more post of ORRA-2209 End. 2.2 m high, cloth edge at 1.7 m. Leaves carry wind data.")
@lean(.8)
def canopy_end(seed):
    b = PBuf(); K = {**KIT, "step": (.2, .06, .06)}; beam(b, (0, 0, -.45), (0, 0, 2.10), .080, .080, TIMBER, seed, up=X, **K); beam(b, (0, -.52, 1.70), (0, .52, 1.70), .060, .070, TIMBER, seed + 1, **K); [beam(b, (0, s * .04, 1.36), (0, s * .36, 1.665), .045, .045, TIMBER, key_seed(seed, "k", s), **K) for s in (-1, 1)]; [block(b, (.12, .055, .055), (.03, y, z), mat=TIMBER, seed=key_seed(seed, y), **K) for y, z in ((0, 2.125), (-.53, 1.70), (.53, 1.70))]
    a = A([1.15, 0, .02]); tube(b, [(.02, 0, 2.02), a], .0055, ROPE, 6, seed); peg(b, a + (.01, 0, .01), (.40, 0, 1), .34, .018, seed); [wrap(b, (0, 0, z), Z, .052, .0055, 2, .012, seed) for z in (2.02,)]; [wrap(b, (0, 0, z), Z, .058, .0028, 2, .006, seed) for z in (.72, 1.18)]; _drip(b, .4, .5, .4)
    return res(b, [box_hull(-.04, .04, -.04, .04, 0, 2.15), box_hull(-.04, .04, -.55, .55, 1.62, 1.76)], connections=[("start", (0, 0, 0), (-1, 0, 0))], pivot="foot of the post at ground level", view=dict(FV, fill=1.08), close=dict(at=(0, 0, 1.8), dist=1.2), notes="Last post of the covered cane row, with a guy rope to a peg 1.15 m further along +X.")

# ------------------------------------------------------------------ 2210 young tree guyed against the gales
@lean(.85)
def storm_guys(seed):
    b = PBuf(); g = np.random.default_rng(seed); zf = lambda x, y: .26 * np.exp(-(np.hypot(x, y) / .62) ** 4) + .085 * np.exp(-((np.hypot(x, y) - 1.13) / .11) ** 2) + .014 + .02 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 4, 3).reshape(x.shape) * (np.hypot(x, y) < 1.3); th = np.linspace(0, 2 * np.pi, 41); rr = np.linspace(0, 1.36, 20); T_, R_ = np.meshgrid(th, rr, indexing="ij"); X_, Y_ = R_ * np.cos(T_), R_ * np.sin(T_); zz = zf(X_, Y_) * np.clip((1.36 - R_) / .25, 0, 1) - .02 * (R_ > 1.33); V = np.stack([X_, Y_, zz], -1).reshape(-1, 3); I = np.arange(V.shape[0]).reshape(41, 20); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); F = fan(F, V); b.add(V, F, (V[:, :2] / TILE_M[SOIL])[F], np.stack([.25 + .6 * sstep(.06, .02, V[:, 2]) * (R_.ravel() < 1.2), .45 * sstep(.95, 1.1, R_.ravel()), .3 + 0 * V[:, 0], .5 + 0 * V[:, 0]], 1), SOIL)
    trunk = path(seed, [(0, 0, .10), (.03, .01, .65), (.10, .02, 1.25), (.20, .0, 1.85), (.36, -.02, 2.42)], .015, 20); limb(b, trunk, np.interp(np.linspace(0, 1, 20), [0, .08, .6, 1], [.060, .042, .030, .008]), BARK_OAK, seed, seg=10, moss=.4, rough=.10, sway=(0, .35)); P, D = [], []
    for i in range(13):
        z = 1.22 + i * .088; k = np.interp(z, trunk[:, 2], np.arange(20)); r0 = A([np.interp(k, np.arange(20), trunk[:, c]) for c in range(3)]); a = i * 2.39996 + 1.; h = A([math.cos(a) * .75 + .55, math.sin(a) * .8, .42]); L = (.95 - .045 * i) * g.uniform(.85, 1.1); q = path(key_seed(seed, i), [r0, r0 + h * L * .45, r0 + h * L * .8 + X * .14 * L, r0 + h * L + X * .36 * L - Z * .08 * L], .02, 11); limb(b, q, np.linspace(.014 - .0006 * i, .003, 11), BARK_OAK, key_seed(seed, "b", i), seg=5, moss=.2, sway=(.1, .6), phase=i / 13)
        for j in range(3, 11): n = 4; P.append(q[j] + g.normal(0, .02, (n, 3))); D.append(nrm(g.normal(0, .55, (n, 3)) + X * .85 + Z * .15))
    P, D = np.vstack(P), np.vstack(D); sprigs(b, P, D, 7, .16, .070, .036, ("orchard", "birch"), key_seed(seed, "l"), (A([.35, 0, 1.85]), (.9, .7, .8)), LEAF4, shade=.22, droop=.15, sway=.85)
    zc = 1.16; c = A([np.interp(zc, trunk[:, 2], trunk[:, k]) for k in range(3)]); lathe(b, [(.036, -.045), (.052, -.048), (.056, 0), (.052, .048), (.036, .045)], c, unit(trunk[11] - trunk[8]), 16, LEATHER, seed, grime=.6)                         # padded collar
    hu = []
    for i, a in enumerate((math.pi, math.pi / 3, -math.pi / 3)):
        e = A([1.72 * math.cos(a), 1.72 * math.sin(a), .03]); d = unit(e - c); o = c + A([math.cos(a), math.sin(a), 0]) * .062; loop(b, o + d * .012, .020, .0045, unit(np.cross(d, Z)), IRON, key_seed(seed, i), 16, 6); m = o + (e - o) * .78; tube(b, [o + d * .03, m], .0062, ROPE, 7, key_seed(seed, "r", i)); block(b, (.13, .030, .018), m, np.stack([d, unit(np.cross(Z, d)), np.cross(d, unit(np.cross(Z, d)))], 1), TIMBER, key_seed(seed, "t", i), r=.005, step=.05); [tube(b, [m + unit(np.cross(Z, d)) * s * .012, e + unit(np.cross(Z, d)) * s * .010], .0055, ROPE, 6, key_seed(seed, "q", i, s)) for s in (-1, 1)]; peg(b, e + (math.cos(a) * .012, math.sin(a) * .012, .0), (math.cos(a) * .45, math.sin(a) * .45, 1), .46, .024, key_seed(seed, "p", i)); hu.append(bar_hull(tuple(c), tuple(e), .05, .05))
    for i in range(13): a = i * 2 * np.pi / 13 + .1; s = g.uniform(.09, .13); blob(b, (.74 * math.cos(a), .74 * math.sin(a), .040), (s, s * .8, s * .55), LIME if i % 4 else BASALT, key_seed(seed, "st", i), 1, .18, moss=.45, wet=.35, facet=.1)
    ferns(b, [(-.40, -.25, .20), (.26, .38, .20)], seed, 7, .22); tufts(b, [(1.12 * math.cos(a), 1.12 * math.sin(a), .085) for a in g.uniform(0, 6.28, 9)], seed, (.10, .20), n=(7, 12))
    return res(b, [disc_hull(.80, -.02, .20, 10), box_hull(-.05, .12, -.06, .08, .2, 1.3)] + hu, pivot="foot of the trunk at ground level", view=dict(FV, fill=.84), close=dict(at=(.05, -.1, 1.1), dist=1.4), notes="Young orchard tree in an exposed place, 2.7 m high, leaning and combed by the wind towards +X. It stands on a mound with a ring of stones and a drain round it; a leather collar and three ropes with wooden tighteners run to pegs 1.72 m away. Leaves carry wind data.")

# ------------------------------------------------------------------ 2211 rubble channel with an overflow
RL, RF, RW = 3., .03, .42                                                                     # length, fall, clear width
def _bed(x): return .10 - RF * x / RL
@lean(.72)
def rubble_channel(seed):
    b = PBuf(); g = np.random.default_rng(seed); zt = lambda x: .42 - RF * x / RL; q = PBuf(); notch = (1.18, 1.82)
    for s in (-1, 1):                                                                           # two dry walls with a hidden core of clay
        for j, (h, w) in enumerate(((.17, .25), (.15, .21))):
            x = 0.; z = (0, .17)[j]
            while x < RL - .01:
                l = g.uniform(.20, .40); l = RL - x if RL - x - l < .14 else l
                if s < 0 and j == 1 and x + l > notch[0] and x < notch[0] - .02: l = notch[0] - x
                if s < 0 and j == 1 and x >= notch[0] - .02 and x < notch[1] - .02: x = notch[1]; continue
                for d, k in ((RW / 2 + w * .36, 0), (RW / 2 + .36 - w * .10 - .05 * j, 1)): block(q, (l - g.uniform(.006, .014), w * (.76 if k == 0 else .62), h - g.uniform(.004, .010)), (x + l / 2, s * (d + g.uniform(-.008, .012)), z + h / 2), rot("z", g.normal(0, .02)) @ rot("y", g.normal(0, .010)), LIME if g.random() < .85 else BASALT, key_seed(seed, s, j, k, round(x * 100)), r=.024, step=.08, amp=.009, chips=.016, moss=.45, wet=.35, grime=.6)
                x += l
        x = 0.
        while x < RL - .01:                                                                    # rough coping, missing over the overflow
            l = g.uniform(.30, .52); l = RL - x if RL - x - l < .20 else l
            if s < 0 and x + l > notch[0] and x < notch[0] - .02: l = notch[0] - x
            if s < 0 and x >= notch[0] - .02 and x < notch[1] - .02: x = notch[1]; continue
            block(q, (l - .010, .40 + g.uniform(-.02, .02), .10), (x + l / 2, s * (RW / 2 + .185), .37), rot("z", g.normal(0, .012)), LIME, key_seed(seed, "c", s, round(x * 100)), r=.024, step=.08, amp=.008, chips=.016, moss=.5, wet=.25, grime=.6); x += l
        prism(q, rect(.001, RL - .001, RW / 2 + .07, RW / 2 + .29) if s > 0 else rect(.001, notch[0], -RW / 2 - .29, -RW / 2 - .07), ((0, 0, .32), np.eye(3)), .32, SOIL, 5, grime=.8, wet=.4)
    prism(q, rect(notch[1], RL - .001, -RW / 2 - .29, -RW / 2 - .07), ((0, 0, .32), np.eye(3)), .32, SOIL, 5, grime=.8, wet=.4); prism(q, rect(notch[0] - .01, notch[1] + .01, -RW / 2 - .30, -RW / 2 - .06), ((0, 0, .165), np.eye(3)), .16, SOIL, 6, grime=.8, wet=.4)
    pv = rows_(RL, -RW / 2 - .02, RW / 2 + .02, (1, 1.2, 1), .22, .40, seed); flags(q, pv, z=.10, thick=.08, wet=.85, moss=.3, joint=.014, amp=.004)
    prism(q, rect(.001, RL - .001, -RW / 2 - .06, RW / 2 + .06), ((0, 0, .085), np.eye(3)), .09, GRIT, 4, grime=1., wet=.9)
    for i, (y0, y1, z, n) in enumerate(((-RW / 2 - .33, -RW / 2 + .01, .205, 2), (-RW / 2 - .55, -RW / 2 - .26, .125, 2), (-RW / 2 - .82, -RW / 2 - .50, .045, 3))):                                # three spill steps
        w = notch[1] - notch[0] + (0, .10, .24)[i]
        for k in range(n): block(q, (w / n - .008, y1 - y0, .10), (1.5 - w / 2 + w * (k + .5) / n, (y0 + y1) / 2, z - .05), rot("x", .03), LIME, key_seed(seed, "sp", i, k), r=.018, step=.07, amp=.006, chips=.012, moss=.35, wet=.8, grime=.6)
    [block(q, (.12, .34, .38), (x, -RW / 2 - .19, .28), mat=LIME, seed=key_seed(seed, "ch", x), r=.020, step=.07, amp=.006, chips=.014, moss=.45, wet=.3) for x in (notch[0] - .02, notch[1] + .02)]
    q.deform(lambda V: np.c_[V[:, :2], V[:, 2] - RF * V[:, 0] / RL * sstep(0, .08, V[:, 2])]); b.merge(q)
    ferns(b, [(.35, -.60, .0), (2.55, -.62, .0), (2.2, .60, 0)], seed, 7, .24); tufts(b, [(x, s * (RW / 2 + .43), .0) for x, s in zip(g.uniform(.1, RL - .1, 16), [1, -1] * 8) if s > 0 or abs(x - 1.5) > .55], seed, (.10, .22), n=(7, 13)); b.paint(lambda V, C: C + np.stack([.6 * ((np.abs(V[:, 1]) < RW / 2 + .02) & (V[:, 2] < _bed(V[:, 0]) + .13)), .15 * (np.abs(V[:, 1]) < RW / 2 + .02), 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, RL, RW / 2, RW / 2 + .40, 0, .41), box_hull(0, notch[0] + .03, -RW / 2 - .40, -RW / 2, 0, .41), box_hull(notch[1] - .03, RL, -RW / 2 - .40, -RW / 2, 0, .41), box_hull(0, RL, -RW / 2, RW / 2, 0, _bed(RL)), box_hull(notch[0], notch[1], -RW / 2 - .30, -RW / 2, 0, .19), box_hull(1.13, 1.87, -RW / 2 - .55, -RW / 2 - .30, 0, .115)], module=(RL, 0, -RF), connections=[("start", (0, 0, _bed(0)), (-1, 0, 0)), ("end", (RL, 0, _bed(RL)), (1, 0, 0))], pivot="start of the channel, ground level below its centre line", view=dict(FV, fill=.82), close=dict(at=(1.45, -.45, .25), dist=1.6), notes="Rubble channel for storm water, 3 m long, above ground between two dry walls: clear width 0.42 m, floor at 0.10 m, falls 3 cm along +X. In the middle of the -Y side the wall drops to a low sill, and three broad steps carry the overflow down. Place the next one at (3, 0, -0.03). Connection height = channel floor. Water comes as a separate mesh.")
def rubble_water(seed):
    b = PBuf(); zw = lambda x: _bed(x) + .128; hw = RW / 2 + .012; field(b, 0, 0, 0, 0, 1, lambda x, y: zw(x) + .0022 * np.sin(x * 17 + y * 15) + .0014 * np.sin(x * 31 - y * 23), WATER, xs=np.linspace(0, RL, 46), ys=np.linspace(-hw, hw, 9)); s = np.linspace(0, 1, 23); y = -RW / 2 - .86 * s; f = -RF * .5
    z = np.interp(s, [0, .10, .37, .42, .63, .68, .97, 1.], [.128 + .10, .222, .218, .140, .136, .060, .054, -.01]) + f; hw_ = np.interp(s, [0, .1, .37, .42, 1.], [.31, .265, .255, .28, .38]); G = np.stack([np.stack([1.5 + u * hw_, y, z + .003 * np.sin(u * 8 + s * 20) - .006 * u * u], 1) for u in np.linspace(-1, 1, 11)]); sheet(b, G, WATER, seed, .006)
    return res(b, module=(RL, 0, -RF), pivot="same as ORRA-2211_RubbleChannel_Spillway", view=dict(ground=False, refs=False, fill=1.1), notes="High water for the rubble channel, 0.13 m above its floor, with the overflow running down the three steps. Same position and rotation as the channel. Flow runs along +X and over the sill.")

# ------------------------------------------------------------------ 2212 roof that catches rain for a trough
@lean(.72)
def rain_catcher(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, D, zb, zf = 2.3, 1.35, 2.22, 1.86; K = {**KIT, "step": (.2, .06, .06)}; sl = (zb - zf) / D
    for x in (.12, L - .12):
        for y, z in ((0, zf), (D, zb)): beam(b, (x, y, .02), (x, y, z), .090, .090, TIMBER, key_seed(seed, "p", x, y), up=X, **K); block(b, (.26, .26, .10), (x, y, .015), rot("z", .08), LIME, key_seed(seed, "s", x, y), r=.018, step=.06, amp=.005, moss=.45, wet=.3)
        beam(b, (x, -.20, zf + .045 - .20 * sl), (x, D + .20, zb + .045 + .20 * sl), .060, .085, TIMBER, key_seed(seed, "r", x), **K); beam(b, (x, .02, zf - .46), (x, .42, zf - .02), .055, .055, TIMBER, key_seed(seed, "k", x), **K)
    for y, z in ((0, zf - .05), (D, zb - .05)): beam(b, (-.05, y, z), (L + .05, y, z), .075, .085, TIMBER, key_seed(seed, "h", y), **K)
    up = unit([0, D + .40, sl * (D + .40)]); dn = -up; O = A([-.14, D + .22, zb + .096 + .22 * sl]); S = (D + .40) / up[1]; [beam(b, O + dn * s - Z * .004, O + X * (L + .28) + dn * s - Z * .004, .050, .024, TIMBER, key_seed(seed, "bt", s), up=np.cross(X, dn) * -1, **K) for s in np.linspace(.08, S - .06, 6)]; shake_roof(b, O, X, dn, L + .28, S, 6, key_seed(seed, "sh"), lo=.11, hi=.21, moss=.55)
    ye, ze = -.27, zf - .020; t = np.linspace(np.pi * 1.02, np.pi * 1.98, 9); G = np.stack([np.stack([0 * t + x, ye + .062 * np.cos(t), ze + .010 + .062 * np.sin(t) - .022 * (x + .16) / (L + .30)], 1) for x in np.linspace(-.16, L + .14, 9)]); cloth(b, G, .004, COPPER, seed); [prism(b, [(ye + .062 * math.cos(q), .010 + .062 * math.sin(q)) for q in t], (A([x, 0, ze - .022 * (x > 1)]), np.stack([Y, Z, X], 1)), .004, COPPER, seed) for x in (-.156, L + .14)]
    [flat(b, [(x, -.17, zf - .045), (x, ye + .070, ze + .015), (x, ye + .045, ze - .040), (x, ye, ze - .062), (x, ye - .050, ze - .035), (x, ye - .068, ze + .010)], .028, .005, key_seed(seed, "gb", x), X) for x in (.12, L / 2, L - .12)]
    xc = L - .35; pipe(b, (xc, ye, ze - .055), (xc, ye, ze - .105), .024, .019, COPPER, seed); chain(b, [(xc, ye, ze - .10 - i * .031) for i in range(int((ze - .10 - .42) / .031))], .0045, seed)                                   # rain chain down into the trough
    H = .46; x0, x1 = .55, L - .10; yt = -.30                                                      # long trough hollowed from one trunk, on two stones
    th = np.linspace(-1.75, 1.75, 15); xs = np.linspace(x0, x1, 15); R_ = lambda x: .215 + .010 * np.sin(x * 4 + 1); o = np.stack([np.stack([0 * th + x, yt + R_(x) * np.sin(th) * (1 + .03 * np.sin(5 * th + x * 2)), .28 - R_(x) * np.cos(th) * .90], 1) for x in xs]); sheet(b, o, TIMBER, seed + 3, .050, grime=.6, moss=.35, wet=.3)
    for x in (x0 + .025, x1 - .025): prism(b, [(yt + .200 * math.sin(q), .28 - .20 * math.cos(q) * .90) for q in th], (A([x + .025, 0, 0]), np.stack([Y, Z, X], 1)), .05, TIMBER, key_seed(seed, "e", x), wet=.2)
    [block(b, (.22, .46, .12), (x, yt, .030), rot("z", .06), LIME, key_seed(seed, "ts", x), r=.020, step=.07, amp=.006, chips=.012, moss=.5, wet=.4) for x in (x0 + .28, x1 - .28)]; field(b, x0 + .055, x1 - .055, yt - .172, yt + .172, .07, lambda x, y: .272 + .0016 * np.sin(x * 21 + y * 17) + .004 * np.exp(-((x - xc) ** 2 + (y - ye) ** 2) / .004) * np.cos(np.hypot(x - xc, y - ye) * 90), WATER)
    pipe(b, (x0 + .03, yt, .235), (x0 - .13, yt, .220), .022, .016, COPPER, seed); g2 = np.random.default_rng(seed + 3)
    for k in range(42): a, r = k * 2.39996, .34 * math.sqrt((k + .5) / 42); s = g2.uniform(.035, .060); blob(b, (x0 - .30 + r * math.cos(a) * .9, yt + r * math.sin(a), .015 + .018 * (1 - r / .34)), (s, s * .8, s * .55), (LIME, BASALT, SAND)[k % 3], key_seed(seed, "pb", k), 1, .16, wet=.6, moss=.3)
    basket(b, (.62, .55, .0), .15, .21, .24, seed, 14, .009, .5, 1., "ears"); can(b, (1.05, .62, 0), -.8, seed, GIRON, .27, .115); can(b, (1.45, .80, 0), 2.6, seed + 1, COPPER, .24, .10); ferns(b, [(L + .12, -.12, 0), (.16, -.34, 0), (1.35, -.62, 0)], seed, 8, .28); _drip(b, .5, .5, .4)
    return res(b, [box_hull(x - .05, x + .05, y - .05, y + .05, 0, z) for x in (.12, L - .12) for y, z in ((0, zf), (D, zb))] + [[(x, y, z + dz) for x in (-.14, L + .14) for y, z in ((-.20, zf + .02), (D + .22, zb + .12)) for dz in (0, .11)], box_hull(x0, x1, yt - .24, yt + .24, 0, .44), box_hull(-.16, L + .14, ye - .07, ye + .07, zf - .10, zf)], pivot="front left corner line, foot of the front posts at ground level", view=dict(FV, fill=.84), close=dict(at=(xc - .2, -.3, .55), dist=1.6), notes="Rain roof for a garden without a spring, 2.3 x 1.35 m: shakes fall to a copper gutter, a rain chain leads the water into a trough cut from one trunk, and the overflow seeps into a patch of pebbles. Clear height 1.75 m at the front, 2.1 m at the back. Water in the trough is part of the mesh (own material slot).")

# ------------------------------------------------------------------ 2213 crossed rails on stone feet
@lean(.85)
def cross_rail(seed):
    b = PBuf(); g = np.random.default_rng(seed); K = {**KIT, "step": (.14, .05, .05)}
    for i, x in enumerate((.0, 1.)):
        for s in (-1, 1): beam(b, (x + s * .026, -s * .47, .115), (x + s * .026, s * .20, 1.20), .052, .100, TIMBER, key_seed(seed, "x", i, s), up=(0, 1, 0), **K); block(b, (.27, .23, .16), (x + s * .02, -s * .50, .055), rot("z", g.normal(0, .08)), LIME, key_seed(seed, "f", i, s), r=.022, step=.06, amp=.007, chips=.014, moss=.5, wet=.3, grime=.6)
        bolt(b, (x + .053, 0, .875), X, .011, seed); bolt(b, (x - .053, 0, .875), -X, .011, seed); beam(b, (x, -.355, .30), (x, .355, .30), .044, .060, TIMBER, key_seed(seed, "t", i), **K)
    rail(b, (0, 0, .985), (2., 0, .985), .075, .100, key_seed(seed, "r"), bow=.003, chips=.004, amp=.003)
    for s in (-1, 1): beam(b, (0, s * .066, 1.078), (2., s * .066, 1.078), .165, .024, TIMBER, key_seed(seed, "c", s), up=(0, s * .46, 1), **{**K, "bow": .0}); [rail(b, (0, s * y, z), (2., s * y, z), .036, .080, key_seed(seed, "l", s, z), bow=.003, amp=.003) for y, z in ((.355, .375), (.200, .640))] if s < 0 else rail(b, (0, .275, .505), (2., .275, .505), .036, .080, key_seed(seed, "l", s), bow=.003, amp=.003)
    tufts(b, [(q, g.uniform(-.55, .55), 0) for q in g.uniform(.1, 1.9, 9)], seed, (.08, .20), n=(6, 11)); _drip(b, .5, .6, .35)
    return res(b, [[(x + d, y, z) for d in (-.06, .06) for y, z in ((-.60, 0), (.60, 0), (-.15, 1.14), (.15, 1.14))] for x in (0, 1.)] + [box_hull(0, 2., -.12, .12, .40, 1.12), box_hull(0, 2., -.38, .30, .26, .70)], module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="fence line under the first pair of crossed timbers, at ground level", view=dict(FV, az=-128, fill=.80), close=dict(at=(.15, -.05, .9), dist=1.3), notes="Fence for soft, wet ground: nothing is dug in. Crossed timbers stand on stones every metre and carry a rail with a small pitched cover, 1.2 m high, module 2 m. Rails stop at x = 0 and 2 m; the last piece needs ORRA-2213 End.")
@lean(.85)
def cross_end(seed):
    b = PBuf(); g = np.random.default_rng(seed); K = {**KIT, "step": (.14, .05, .05)}
    for s in (-1, 1): beam(b, (s * .026, -s * .47, .115), (s * .026, s * .20, 1.20), .052, .100, TIMBER, key_seed(seed, "x", s), up=(0, 1, 0), **K); block(b, (.27, .23, .16), (s * .02, -s * .50, .055), rot("z", g.normal(0, .08)), LIME, key_seed(seed, "f", s), r=.022, step=.06, amp=.007, chips=.014, moss=.5, wet=.3, grime=.6); beam(b, (0, s * .066, 1.078), (.14, s * .066, 1.078), .165, .024, TIMBER, key_seed(seed, "c", s), up=(0, s * .46, 1), **K)
    [bolt(b, (s * .053, 0, .875), (s, 0, 0), .011, seed) for s in (-1, 1)]; beam(b, (0, -.355, .30), (0, .355, .30), .044, .060, TIMBER, key_seed(seed, "t"), **K); rail(b, (0, 0, .985), (.16, 0, .985), .075, .100, seed + 1, bow=0.); [rail(b, (0, y, z), (.13, y, z), .036, .080, key_seed(seed, "l", z), bow=0., amp=.002) for y, z in ((-.355, .375), (-.200, .640), (.275, .505))]; _drip(b, .5, .6, .35)
    return res(b, [[(d, y, z) for d in (-.06, .06) for y, z in ((-.60, 0), (.60, 0), (-.15, 1.14), (.15, 1.14))]], connections=[("start", (0, 0, 0), (-1, 0, 0))], pivot="fence line under the crossed timbers, at ground level", view=dict(FV, fill=.70), close=dict(at=(0, 0, .9), dist=1.2), notes="Last pair of crossed timbers with the rail ends; closes the fence on stone feet at its +X end.")

# ------------------------------------------------------------------ 2214 wattle on a sill with a straw cap
def straw_cap(b, x0, x1, y0, z, half, drop, seed, n=520, core_=True):
    """Small ridge of thatch along X: straws laid over a pole, combed down on both sides, two rods pegged along it."""
    g = np.random.default_rng(seed); L = x1 - x0; u = np.linspace(-1, 1, 11); xs = np.linspace(x0, x1, max(5, int(L / .12) + 1)); per = lambda x: .006 * np.sin((x - x0) * 2 * np.pi / L * 5) + .004 * np.sin((x - x0) * 2 * np.pi / L * 9 + 1)
    prof = lambda v: z + .055 - drop * np.abs(v) ** 1.35
    if core_: G = np.stack([np.stack([0 * u + x, y0 + u * half, prof(u) + per(x) - .022], 1) for x in xs]); cloth(b, G, .036, STRAW, seed, .5)
    m = n; s = g.choice([-1, 1], m); x = g.uniform(x0 + .005, x1 - .005, m); v0 = g.uniform(0, .45, m); ln = g.uniform(.16, .30, m) * half / .22; v1 = np.minimum(v0 + ln / (half * 1.25), g.uniform(1.0, 1.14, m)); p0 = np.stack([x, y0 + s * v0 * half, prof(v0) + .004], 1); p1 = np.stack([np.clip(x + g.normal(0, .018, m), x0, x1), y0 + s * v1 * half, prof(v1) + .002 + g.uniform(-.006, .008, m)], 1); d = p1 - p0; l = np.linalg.norm(d, axis=1); d = d / l[:, None]; q = nrm(np.cross(np.tile(Z, (m, 1)), d)); lobox(b, np.stack([l, np.full(m, .010), np.full(m, .006)], 1), (p0 + p1) / 2, np.stack([d, q, np.cross(d, q)], 2), STRAW, seed, .0006, .35, wet=.15)
    for s_ in (-1, 1): t = np.linspace(x0, x1, 21); tube(b, np.stack([t, y0 + s_ * half * .46 + .004 * np.sin((t - x0) * 2 * np.pi / L * 3), 0 * t + prof(.46) + .016], 1), .0062, WILLOW, 6, seed + s_); [tube(b, [(x_, y0 + s_ * half * .46 - .012, prof(.46) - .02), (x_, y0 + s_ * half * .46 - .012, prof(.46) + .022), (x_ + .004, y0 + s_ * half * .46 + .012, prof(.46) + .022), (x_ + .004, y0 + s_ * half * .46 + .012, prof(.46) - .02)], .0035, WILLOW, 5, seed) for x_ in np.arange(x0 + .16, x1 - .05, .32)]
    return b
def wattle(b, x0, x1, y0, z0, z1, n, seed, r=.0088, mat=WILLOW, matf=None, stakes=True, dip=None):
    """Woven panel along X between n upright stakes; the wave starts and ends on the same side, so panels of the same n join."""
    g = np.random.default_rng(seed); L = x1 - x0; xs = x0 + (np.arange(n) + .5) * L / n; m = int((z1 - z0) / (r * 1.78)); t = np.linspace(x0, x1, n * 4 + 1); dz = dip or (lambda x: 0 * x)
    if stakes: [bar(b, (x, y0, z0 - .06), (x + g.normal(0, .003), y0, z1 + .05 + g.uniform(-.01, .02) + float(dz(x))), .0125, key_seed(seed, "s", i), TIMBER, 8, .003) for i, x in enumerate(xs)]
    for j in range(m):
        z = z0 + (j + .5) * (z1 - z0) / m; f = (z - z0) / (z1 - z0); y = y0 + (1 if j % 2 else -1) * .0165 * np.cos((t - x0) / L * n * np.pi + np.pi / 2); q = np.stack([t, y, z + .0018 * np.sin((t - x0) / L * 2 * np.pi * 2 + j) + dz(t) * f], 1); m_ = matf(j, z) if matf else mat; tube(b, q, r * g.uniform(.86, 1.10), m_, 5, key_seed(seed, "r", j), grime=.5, moss=.12)
    return b
@lean(.8)
def thatch_wattle(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 2.; K = {**KIT, "step": (.2, .06, .06)}
    for i, x in enumerate((.0, .5, 1., 1.5)): block(b, (.30, .24, .17), (x + (0 if i else .075) + g.normal(0, .01), g.normal(0, .01), .055), rot("z", g.normal(0, .06)), LIME, key_seed(seed, "f", i), r=.024, step=.06, amp=.007, chips=.014, moss=.55, wet=.35, grime=.6)
    beam(b, (0, 0, .180), (L, 0, .180), .105, .085, TIMBER, seed + 1, moss=.2, **K); beam(b, (0, 0, 1.225), (L, 0, 1.225), .070, .055, TIMBER, seed + 2, **K); beam(b, (0.045, 0, .20), (0.045, 0, 1.22), .090, .085, TIMBER, seed + 3, up=X, **K); beam(b, (1.0, 0, .20), (1.0, 0, 1.22), .060, .075, TIMBER, seed + 4, up=X, **K)
    for a, c in ((.095, .965), (1.035, 1.995)): wattle(b, a, c, 0, .24, 1.17, 8, key_seed(seed, "w", a), .0095)
    beam(b, (.045, .045, .86), (.045, .72, .02), .070, .060, TIMBER, seed + 5, **K); block(b, (.24, .22, .10), (.045, .74, .018), mat=LIME, seed=seed + 6, r=.018, step=.06, amp=.005, moss=.5); straw_cap(b, 0, L, 0, 1.235, .21, .135, seed, 620)
    tufts(b, [(q, g.uniform(-.25, .25), 0) for q in g.uniform(.1, 1.9, 10)], seed, (.08, .18), n=(6, 11)); _drip(b, .5, .6, .45)
    return res(b, [box_hull(0, L, -.055, .055, 0, 1.18), box_hull(0, L, -.21, .21, 1.10, 1.31), bar_hull((.045, .06, .84), (.045, .72, .03), .07, .06)], module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="fence line at the first post, ground level", view=dict(FV, fill=.80), close=dict(at=(.6, -.05, .95), dist=1.3), notes="Woven fence for rainy places, 1.3 m high, module 2 m: the willow panels stand on a sill beam on stones, clear of the mud, under a small ridge of thatch. One raking prop per piece on the +Y side. A post with corner stop of any other fence can close the +X end.")

# ------------------------------------------------------------------ 2215 gate over a stone sill
GW = 2.86                                                                                     # clear width between the stone posts
@lean(.8)
def sill_gate(seed):
    b = PBuf(); g = np.random.default_rng(seed); xh, xl = -.29, GW + .17
    for i, x in enumerate((xh, xl)):
        q = PBuf(); block(q, (1.92, .34, .30), mat=LIME, seed=key_seed(seed, "p", i), r=.030, step=(.075, .07, .07), amp=.010, chips=.022, moss=.45, wet=.2, grime=.6, taper=.10); b.merge(q.xform(np.array([[0, 1., 0], [0, 0, 1.], [1., 0, 0]]), (x, 0, .56)))
    for k, (x0, x1) in enumerate(((-.13, .68), (.68, 1.41), (1.41, 2.14), (2.14, GW))):                                                       # sill: big flags with slots between them, falling to both sides
        for s in (-1, 1): block(b, (x1 - x0 - .035, .50, .14), ((x0 + x1) / 2, s * .255, -.052), rot("x", -s * .030), LIME, key_seed(seed, "s", k, s), r=.016, step=.08, amp=.004, chips=.010, moss=.25, wet=.45, grime=.6)
    prism(b, rect(-.13, GW, -.49, .49), ((0, 0, -.045), np.eye(3)), .10, GRIT, seed, grime=1., wet=.9)
    for z in (.42, 1.10): rod(b, (xh + .10, 0, z), (.002, 0, z), .016, IRON, seed); rod(b, (.0, 0, z - .025), (.0, 0, z + .075), .013, IRON, seed); lathe(b, [(0, 0), (.040, 0), (.036, .010), (0, .012)], (xh + .150, 0, z), X, 14, IRON, seed, closed=False)
    zl = 1.02; xf = xl - .15; block(b, (.012, .10, .14), (xf, 0, zl), mat=IRON, seed=seed, r=.002, step=.05, amp=.0004); flat(b, [(xf - .002, -.030, zl - .04), (xf - .055, -.030, zl - .035), (xf - .062, -.030, zl + .03)], .030, .008, seed, Y); [bolt(b, (xf - .006, y, zl + dz), -X, .008, seed) for y, dz in ((-.035, .05), (.035, .05), (.035, -.05))]
    [ferns(b, [(x, y, 0)], key_seed(seed, "fe", x), 7, .22) for x, y in ((xh - .10, -.26), (xl + .12, .24))]; tufts(b, [(x, y, 0) for x, y in ((xh - .22, .1), (xh + .02, -.28), (xl + .22, -.08), (xl, .28))], seed, (.1, .2), n=(8, 13)); _drip(b, .5, .5, .5)
    return res(b, [box_hull(xh - .15, xh + .15, -.17, .17, 0, 1.52), box_hull(xl - .15, xl + .15, -.17, .17, 0, 1.52), box_hull(-.13, GW, -.50, .50, -.10, .016)], connections=[("fence_start", (xh, 0, 0), (-1, 0, 0)), ("fence_end", (xl, 0, 0), (1, 0, 0)), ("hinge", (0, 0, .15), (0, -1, 0))], pivot="hinge line at ground level; the opening runs to +X", view=dict(FV, fill=.80), close=dict(at=(.1, -.1, 1.0), dist=1.5), notes="Gateway for a track that is often under water: two rough stone posts, 3.0 m apart, and a sill of flags with drain slots, crowned in the middle and less than 2 cm above the ground. The leaf is a separate mesh for the point `hinge`.")
@lean(.8)
def sill_leaf(seed):
    b = PBuf(); W, H = 2.80, 1.10; K = {**KIT, "step": (.2, .06, .06)}; [beam(b, (x, .0, z0), (x, .0, H + e), .075, .095, TIMBER, key_seed(seed, "s", x), up=X, **K) for x, z0, e in ((.075, .02, .12), (W - .05, .05, .0))]
    for i, (z, h) in enumerate(((.10, .10), (.56, .085), (H - .05, .10))): beam(b, (.11, .0, z), (W - .09, .0, z), .050, h, TIMBER, key_seed(seed, "r", i), **K)
    n = 15; w = (W - .20) / n
    for i in range(n): x = .115 + (i + .5) * w; beam(b, (x, -.036, .055 + .012 * math.sin(i * 2.2)), (x, -.036, H - .012), .020, w - .010, TIMBER, key_seed(seed, "b", i), up=X, **K); nails(b, [(x, -.047, z) for z in (.10, .56, H - .05)], (0, -1, 0), .0055, seed)
    beam(b, (.14, .038, .14), (W - .14, .038, H - .10), .030, .090, TIMBER, seed + 1, **K); beam(b, (.03, -.010, H + .022), (W - .01, -.010, H + .022), .150, .040, TIMBER, seed + 2, **K)
    for z in (.27, .95): beam(b, (.0, -.052, z), (.82, -.052, z), .008, .050, IRON, key_seed(seed, "h", z), r=.002, step=.12, amp=.0004, grime=.7); lathe(b, [(.0145, -.030), (.026, -.030), (.026, .030), (.0145, .030)], (0, 0, z), Z, 16, IRON, seed); flat(b, [(.020, -.012, z), (.030, -.045, z), (.06, -.053, z)], .050, .008, seed, Z); [bolt(b, (x, -.056, z), (0, -1, 0), .009, seed) for x in (.10, .36, .62, .78)]
    beam(b, (W - .30, -.056, .87), (W + .055, -.056, .87), .012, .036, IRON, seed + 3, r=.002, step=.1, amp=.0004); [staple(b, (x, -.047, .87), (0, -1, 0), .05, key_seed(seed, "st", x)) for x in (W - .22, W - .06)]; rod(b, (W - .15, -.060, .87), (W - .15, -.115, .87), .008, IRON, seed); _drip(b, .5, .5, .35)
    return res(b, [box_hull(.0, W, -.06, .06, .02, H + .04)], pivot="hinge axis, 0.15 m above the ground; the leaf points to +X", view=dict(FV, fill=.66, ground_z=-.15), close=dict(at=(.3, -.05, .75), dist=1.4), notes="Closely boarded gate leaf, 2.8 x 1.1 m, that hangs 15 cm above a wet sill, with a drip board along the top, long strap hinges and a sliding bolt. Goes on the point `hinge` of ORRA-2215. Turns round local Z.")

# ------------------------------------------------------------------ 2216 half boarded seed house
SL, SD, SZ = 2.70, 1.90, .42                                                                  # length, depth, height of the plinth
RY, RZ, FZ, BZ = 1.18, 2.72, 1.52, 2.06                                                          # ridge depth and height, front and back eaves
@lean(.72)
def boarded_house(seed):
    b = PBuf(); g = np.random.default_rng(seed); K = {**KIT, "step": (.2, .06, .06), "chips": .003}; d0, d1 = SL - 1.02, SL - .06                                   # door on the +X part of the front
    seg = [((0, 0, 0), (d0 - .04, 0, 0)), ((SL, SD, 0), (0, SD, 0)), ((0, SD, 0), (0, 0, 0)), ((SL, 0, 0), (SL, SD, 0))]
    for i, (p, q) in enumerate(seg): face(b, p, q, [.15, .14, .13], key_seed(seed, "f", i), .24, .44, 0., depth=.09, moss=.45, wet=.25)
    for i, (x0, x1, y0, y1) in enumerate(((.02, d0 - .06, .02, .20), (.02, SL - .02, SD - .20, SD - .02), (.02, .20, .20, SD - .20), (SL - .115, SL - .02, .02, SD - .20))): prism(b, rect(x0, x1, y0, y1), ((0, 0, SZ - .004), np.eye(3)), SZ + .06, GRIT, seed + i, grime=.6)
    pl = lambda p, q, k, w=.10, h=.09: beam(b, p, q, w, h, TIMBER, key_seed(seed, "pl", k), **K); pl((-.02, .06, SZ + .045), (d0 - .04, .06, SZ + .045), 0); pl((-.02, SD - .06, SZ + .045), (SL + .02, SD - .06, SZ + .045), 1); pl((.06, .11, SZ + .045), (.06, SD - .11, SZ + .045), 2); pl((SL - .06, .11, SZ + .045), (SL - .06, SD - .11, SZ + .045), 3)
    z0 = SZ + .09; post = lambda x, y, a, c, k, w=.075: beam(b, (x, y, a), (x, y, c), w, w, TIMBER, key_seed(seed, "po", k), up=X, **K)
    for k, (x, y, a, c) in enumerate(((.05, .05, z0, FZ), (d0 - .04, .05, 0., 2.18), (SL - .04, .05, 0., 2.18), (.05, SD - .05, z0, BZ), (SL - .05, SD - .05, z0, BZ), (.05, RY, z0, RZ - .05), (SL - .05, RY, z0, RZ - .05), (.82, .05, z0, FZ))): post(x, y, a, c, k)
    # the glazed front roof stops at the door, where a boarded dormer gives headroom
    pl((-.06, .05, FZ + .035), (d0 - .02, .05, FZ + .035), 4, .09, .07); pl((-.10, SD - .05, BZ + .035), (SL + .10, SD - .05, BZ + .035), 5, .09, .07); pl((-.12, RY, RZ), (SL + .12, RY, RZ), 6, .06, .12); pl((d0 - .08, .05, 2.205), (SL + .02, .05, 2.205), 7, .09, .06)
    sl = (RZ - FZ - .07) / (RY - .05); G = lambda x, y, o=0.: A([x, y, FZ + .075 + (y - .05) * sl + o]); n = 3; xg = np.linspace(.0, d0 - .06, n + 1)
    for i, x in enumerate(xg): beam(b, G(x, -.10), G(x, RY - .01), .045, .060, GIRON, key_seed(seed, "ri", i), r=.004, step=.2, amp=.0005, grime=.4)
    for i in range(n): pane(b, [tuple(G(xg[i] + .01, -.08, .026)), tuple(G(xg[i + 1] - .01, -.08, .026)), tuple(G(xg[i + 1] - .01, RY - .03, .026)), tuple(G(xg[i] + .01, RY - .03, .026))], key_seed(seed, "pg", i)); xm = (xg[i] + xg[i + 1]) / 2; beam(b, G(xm, -.08, .010), G(xm, RY - .02, .010), .022, .034, GIRON, key_seed(seed, "rm", i), r=.003, step=.2, amp=.0005, grime=.4)
    [beam(b, G(.02, y, .006), G(d0 - .08, y, .006), .030, .024, GIRON, key_seed(seed, "gp", y), r=.003, step=.2, amp=.0005, grime=.4) for y in (.42, .80)]
    for i, (a, c) in enumerate(((.09, .785), (.855, d0 - .08))):                                                                # front lights
        pane(b, [(a, .05, z0 + .01), (c, .05, z0 + .01), (c, .05, FZ), (a, .05, FZ)], key_seed(seed, "fl", i)); [beam(b, ((a + c) / 2, .05, z0), ((a + c) / 2, .05, FZ), .026, .024, TIMBER, key_seed(seed, "fm", i), up=X, **K), beam(b, (a, .05, (z0 + FZ) / 2), (c, .05, (z0 + FZ) / 2), .024, .024, TIMBER, key_seed(seed, "fh", i), **K)]
    top = lambda y: (FZ + .05 + (y - .05) * sl) if y < RY else BZ + .05 + (SD - .05 - y) * (RZ - BZ - .04) / (SD - .05 - RY)
    for sx, x in ((-1, .0), (1, SL)):                                                           # gables: boards at the back, glass in the front part
        ys = np.linspace(.88, SD, 8)
        for i in range(7): y = (ys[i] + ys[i + 1]) / 2; beam(b, (x - sx * .010, y, z0 - .03), (x - sx * .010, y, top(y) - .01), .022, ys[1] - ys[0] - .004, PINE if i in (2, 3) and sx < 0 else TIMBER, key_seed(seed, "gb", sx, i), up=Y, **K); beam(b, (x + sx * .008, ys[i], z0 - .03), (x + sx * .008, ys[i], top(ys[i] + .01) - .02), .014, .038, TIMBER, key_seed(seed, "gs", sx, i), up=Y, **K)
        xp = x - sx * .05
        if sx < 0: pane(b, [(xp, .09, z0), (xp, .87, z0), (xp, .87, top(.87) - .03), (xp, .09, top(.09) - .03)], seed + 11); beam(b, (xp, .48, z0), (xp, .48, top(.48) - .02), .026, .024, TIMBER, seed + 12, up=X, **K); beam(b, (xp, .87, z0), (xp, .87, top(.87) - .02), .050, .050, TIMBER, seed + 13, up=X, **K); beam(b, (xp, .06, FZ - .02), (xp, .88, FZ - .02), .030, .026, TIMBER, seed + 14, **K)
        else:
            for i in range(4): y = .10 + (i + .5) * .195; beam(b, (x - sx * .010, y, z0 - .03), (x - sx * .010, y, 2.19 if y < .52 else top(y) + .02), .022, .191, TIMBER, key_seed(seed, "ge", i), up=Y, **K)
    for i in range(14): x = (i + .5) * SL / 14; beam(b, (x, SD + .010, z0 - .03), (x, SD + .010, BZ + .02), .022, SL / 14 - .004, TIMBER, key_seed(seed, "bb", i), up=X, **K); beam(b, (i * SL / 14 + .001, SD + .028, z0 - .03), (i * SL / 14 + .001, SD + .028, BZ), .014, .038, TIMBER, key_seed(seed, "bs", i), up=X, **K) if i else None
    dn = unit([0, SD + .18 - RY, -(RZ - BZ - .02) * (SD + .18 - RY) / (SD - .05 - RY)]); S = (SD + .18 - RY) / dn[1]; [beam(b, A([x, RY, RZ + .015]), A([x, RY, RZ + .015]) + dn * S, .050, .070, TIMBER, key_seed(seed, "rb", x), **K) for x in np.linspace(.0, SL, 5)]; shake_roof(b, A([-.14, RY - .02, RZ + .058]), X, dn, SL + .28, S, 5, key_seed(seed, "sh"), lo=.10, hi=.20, moss=.6)
    dd = unit([0, -RY - .10, -(RZ - 2.235) * (RY + .10) / (RY - .05)]); S2 = (RY + .10) / -dd[1]; shake_roof(b, A([SL + .14, RY + .01, RZ + .062]), -X, dd, SL + .14 - d0 + .10, S2, 6, key_seed(seed, "sd"), lo=.10, hi=.20, moss=.5); [beam(b, A([x, RY, RZ + .010]), A([x, RY, RZ + .010]) + dd * S2, .045, .070, TIMBER, key_seed(seed, "rd", x), **K) for x in (d0 - .02, (d0 + SL) / 2, SL)]
    ch = [(RY - .02, RZ - .02), (.05, 2.20), (.05, FZ + .08)]; prism(b, [(y, z) for y, z in ch], (A([d0 - .055, 0, 0]), np.stack([Y, Z, X], 1)), .018, TIMBER, seed + 15, uvang=math.pi / 2)                   # cheek of the dormer
    beam(b, (-.16, RY, RZ + .092), (SL + .16, RY, RZ + .092), .20, .018, COPPER, seed + 16, r=.004, step=.2, amp=.001)
    t = np.linspace(np.pi * 1.02, np.pi * 1.98, 9); ye, ze = -.150, FZ - .020; Gt = np.stack([np.stack([0 * t + x, ye + .052 * np.cos(t), ze + .010 + .052 * np.sin(t) - .016 * (1 - x / d0)], 1) for x in np.linspace(-.12, d0 - .10, 7)]); cloth(b, Gt, .004, COPPER, seed); [prism(b, [(ye + .052 * math.cos(q), .010 + .052 * math.sin(q)) for q in t], (A([x, 0, ze - (.016 if x < 0 else .0)]), np.stack([Y, Z, X], 1)), .004, COPPER, seed) for x in (-.116, d0 - .10)]
    [flat(b, [(x, .005, ze - .02), (x, ye + .062, ze + .010), (x, ye + .036, ze - .036), (x, ye, ze - .058), (x, ye - .042, ze - .032), (x, ye - .058, ze + .010)], .026, .005, key_seed(seed, "gb", x), X) for x in (.05, .80, d0 - .16)]
    cpipe(b, path(seed, [(-.06, ye, ze - .05), (-.06, ye, ze - .12), (-.17, ye + .02, ze - .30), (-.23, ye + .10, ze - .42), (-.23, ye + .10, ze - .60)], 0, 26), .024, seed); barrel(b, (-.34, .02, 0), .26, .74, seed, 16, .12, head=(True, False), mat=TIMBER); lathe(b, [(0, .645), (.238, .645), (.238, .648), (0, .65)], (-.34, .02, 0), n=24, mat=WATER, seed=seed, closed=False)
    flags(b, [(p + (.20, 0), k) for p, k in rows_(SL - .31, .19, SD - .19, (1, 1.2, 1, 1.1), .34, .56, seed)], z=.012, thick=.06, wet=.2, moss=.1, joint=.012, amp=.002); flags(b, [(rect(d0, SL - .08, -.02, .19), 5)], z=.012, thick=.06, wet=.3, moss=.1, joint=.006, amp=.002); prism(b, rect(.18, SL - .10, .02, SD - .18), ((0, 0, -.006), np.eye(3)), .08, GRIT, seed, grime=1.)
    for k in range(4): beam(b, (.12, .24 + k * .125, .78), (d0 - .14, .24 + k * .125, .78), .115, .022, TIMBER, key_seed(seed, "st", k), **K)
    [beam(b, (x, .17, .755), (x, .69, .755), .05, .035, TIMBER, key_seed(seed, "sb", x), **K) for x in (.24, .84, d0 - .26)]; [beam(b, (x, .66, .0), (x, .66, .738), .045, .045, TIMBER, key_seed(seed, "sl", x), up=X, **K) for x in (.24, .84, d0 - .26)]
    beam(b, (.12, SD - .30, 1.22), (SL - .12, SD - .30, 1.22), .20, .024, TIMBER, seed + 21, **K); [beam(b, (x, SD - .005, 1.00), (x, SD - .38, 1.20), .035, .035, TIMBER, key_seed(seed, "br", x), **K) for x in (.4, 1.35, 2.3)]
    for i, (x, y, z, r, h) in enumerate(((.30, .34, .791, .062, .12), (.30, .56, .791, .055, .10), (.48, .42, .791, .068, .14), (1.42, .36, .791, .060, .12), (1.38, .58, .791, .055, .10), (.5, SD - .30, 1.232, .07, .15), (.72, SD - .30, 1.232, .06, .12), (1.6, SD - .30, 1.232, .07, .15), (1.8, SD - .28, 1.232, .055, .11))):
        vessel(b, (x, y, z), r, h, .006, TERRA, key_seed(seed, "po", i))
        if y < 1: lathe(b, [(0, h - .02), (r * .88, h - .02), (0, h - .012)], (x, y, z), n=12, mat=SOIL, seed=seed, closed=False); at(b, (x, y, z + h - .02), rosette, key_seed(seed, "pp", i), 9, .085, .055, ("creeper", "pale", "dock", "orchard", "creeper")[i], LEAF8, (.15, 1.0), .3, .07)
    for i in range(2): t_ = PBuf(); [beam(t_, (-.22, s * .13, .03), (.22, s * .13, .03), .014, .06, TIMBER, key_seed(seed, "ty", i, s), **K) for s in (-1, 1)]; [beam(t_, (s * .22, -.13, .03), (s * .22, .13, .03), .014, .06, TIMBER, key_seed(seed, "tx", i, s), **K) for s in (-1, 1)]; field(t_, -.215, .215, -.125, .125, .05, lambda x, y: .044 + .004 * np.sin(x * 40) * np.sin(y * 37), SOIL); g2 = np.random.default_rng(i); seedlings(t_, A([(x + g2.normal(0, .005), y + g2.normal(0, .005)) for x in np.arange(-.18, .19, .058) for y in (-.085, -.028, .028, .085)]), lambda x, y: .044 + 0 * x, key_seed(seed, "sd", i), "creeper", (.026, .046)); b.merge(t_.xform(rot("z", .03), (.92, .30 + i * .28, .791)))
    [flat(b, [(d0 - .065, .0060, z), (d0 - .020, .0050, z), (d0 + .002, -.052, z)], .050, .008, key_seed(seed, "pt", z), Z) for z in (.262, 1.062, 1.982)]                                    # hinge plates on the door post
    _drip(b, .45, .5, .5); b.paint(lambda V, C: C * np.where(((V[:, 0] > .17) & (V[:, 0] < SL - .10) & (V[:, 1] > .10) & (V[:, 1] < SD - .17))[:, None], [.35, .1, 1, 1], [1, 1, 1, 1])); door = box_hull(d0 - .10, d0 - .01, 0, .10, 0, 2.2)
    H = [box_hull(0, d0 - .04, -.03, .20, 0, SZ + .09), box_hull(0, SL, SD - .20, SD + .03, 0, SZ + .09), box_hull(-.03, .20, .20, SD - .20, 0, SZ + .09), box_hull(SL - .115, SL + .03, .10, SD - .20, 0, SZ + .09), box_hull(0, d0 - .04, .01, .10, SZ, FZ + .05), box_hull(0, SL, SD - .10, SD + .03, SZ, BZ + .05), box_hull(-.02, .09, .05, SD, SZ, 2.10), box_hull(SL - .09, SL + .02, .05, SD, SZ, 2.10), door, box_hull(SL - .08, SL, .0, .10, 0, 2.2), box_hull(d0 - .1, SL + .02, .0, .10, 2.175, 2.26)] + [[(x, y, z + dz) for x in (-.14, d0 - .02) for y, z in ((-.12, FZ - .07), (RY, RZ - .03)) for dz in (0, .12)], [(x, y, z + dz) for x in (-.14, SL + .14) for y, z in ((RY, RZ), (SD + .18, BZ - .10)) for dz in (0, .11)], [(x, y, z + dz) for x in (d0 - .06, SL + .14) for y, z in ((RY, RZ - .02), (-.10, 2.17)) for dz in (.03, .12)], box_hull(.12, d0 - .14, .17, .71, 0, .80), box_hull(.12, SL - .12, SD - .41, SD - .10, 1.05, 1.24), disc_hull(.29, 0, .74, 8, (-.34, .02)), box_hull(0, SL, -.04, SD, -.08, .012)]
    return res(b, H, connections=[("door_hinge", (round(d0 + .002, 4), -.045, .012), (0, -1, 0))], pivot="front left corner of the plinth at ground level", view=dict(FV, fill=.84), close=dict(at=(.7, -.1, 1.2), dist=2.0), notes="Seedling house for a windy, wet place, 2.7 x 1.9 m, ridge 2.8 m: glass only to the front, boards and shakes on the weather side. The uneven roof rises over the door on the +X side; rain runs through a copper gutter and pipe into a barrel. Bench with pots and trays inside, headroom 2.1 m from the door to the back wall. The door leaf is a separate mesh for the point `door_hinge`; opening 0.90 x 2.16 m. It turns outwards by up to 90 degrees.")
@lean(.8)
def boarded_leaf(seed):
    b = PBuf(); W, H = .895, 2.10; K = {**KIT, "step": (.2, .06, .06), "chips": .003}; n = 5
    for i in range(n): beam(b, ((i + .5) * W / n, 0, .012), ((i + .5) * W / n, 0, H if i in (0, 4) else 1.24), .026, W / n - .003, TIMBER, key_seed(seed, "b", i), up=X, **K)
    [beam(b, (.02, .026, z), (W - .02, .026, z), .024, .10, TIMBER, key_seed(seed, "l", z), **K) for z in (.24, 1.18, H - .06)]; beam(b, (.10, .026, .32), (W - .10, .026, 1.10), .022, .085, TIMBER, seed + 1, **K); beam(b, (.17, 0, H - .05), (W - .17, 0, H - .05), .026, .10, TIMBER, seed + 2, **K); pane(b, [(.17, 0, 1.23), (W - .17, 0, 1.23), (W - .17, 0, H - .09), (.17, 0, H - .09)], seed); beam(b, (W / 2, 0, 1.23), (W / 2, 0, H - .09), .022, .022, TIMBER, seed + 3, up=X, **K); beam(b, (.17, 0, 1.66), (W - .17, 0, 1.66), .020, .022, TIMBER, seed + 4, **K)
    beam(b, (.01, -.030, .10), (W - .01, -.030, .10), .045, .060, TIMBER, seed + 5, up=(0, -.5, 1), **K); [strap_hinge(b, (0, -.013, z), X, -Y, .52, key_seed(seed, "h", z)) for z in (.30, 1.10, 2.02)]; tube(b, path(seed, [(W - .075, -.013, .98), (W - .075, -.060, .99), (W - .075, -.062, 1.08), (W - .075, -.013, 1.09)], 0, 16), .007, IRON, 7, seed); beam(b, (W - .14, .044, 1.0315), (W + .012, .044, 1.0315), .014, .030, IRON, seed + 6, r=.002, step=.1, amp=.0003); [staple(b, (x, .040, 1.03), (0, 1, 0), .045, key_seed(seed, "s", x)) for x in (W - .11, W - .03)]; _drip(b, .4, .4, .35)
    return res(b, [box_hull(0, W, -.04, .045, .01, H)], pivot="hinge axis at floor level; the leaf points to +X", view=dict(FV, fill=1.14), close=dict(at=(.6, 0, 1.05), dist=1.2), notes="Board door of the seedling house with a four-pane light and a weather board, 0.9 x 2.1 m. Turns round local Z and opens outwards.")

# ------------------------------------------------------------------ 2217 lidded compost box
@lean(.8)
def lid_compost(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, D, hf, hb, z0 = 1.80, 1.05, .74, 1.04, .13; K = {**KIT, "step": (.2, .06, .06)}; sl = (hb - hf) / D
    for x in (.10, L / 2, L - .10): [block(b, (.24, .22, .15), (x, y, .050), rot("z", g.normal(0, .06)), LIME, key_seed(seed, "f", x, y), r=.020, step=.06, amp=.006, chips=.012, moss=.5, wet=.4) for y in (.10, D - .10)]
    for y in (.10, D - .10): beam(b, (-.02, y, z0 + .035), (L + .02, y, z0 + .035), .10, .075, TIMBER, key_seed(seed, "s", y), wet=.2, **K)
    for i in range(9): beam(b, ((i + .5) * L / 9, .02, z0 + .088), ((i + .5) * L / 9, D - .02, z0 + .088), L / 9 - .018, .026, TIMBER, key_seed(seed, "fl", i), wet=.3, **K)
    zb = z0 + .102; H_ = lambda y: hf + y * sl
    for x in (.04, L / 2, L - .04): [beam(b, (x, y, zb - .02), (x, y, H_(y) - .006), .070, .070, TIMBER, key_seed(seed, "p", x, y), up=X, **K) for y in (.04, D - .04)]
    n = 4; h = (hf - zb) / n
    for k in range(n): beam(b, (0, -.008, zb + (k + .5) * h), (L, -.008, zb + (k + .5) * h), .026, h - .014, TIMBER, key_seed(seed, "fr", k), **K) if k < 2 else beam(b, (0, -.008, zb + (k + .5) * h), (L / 2, -.008, zb + (k + .5) * h), .026, h - .014, TIMBER, key_seed(seed, "fr", k, 1), **K)
    for x in (.0, L):
        for k in range(6): z = zb + (k + .5) * h; y0 = max(.0, (z + h / 2 - hf) / sl) if z + h / 2 > hf else 0.; beam(b, (x, y0 + .008, z), (x, D - .008, z), .026, h - .014, TIMBER, key_seed(seed, "sd", x, k), **K) if y0 < D - .15 else None
    [beam(b, (.0, D + .008, zb + (k + .5) * h), (L, D + .008, zb + (k + .5) * h), .026, h - .014, TIMBER, key_seed(seed, "bk", k), **K) for k in range(6)]; [beam(b, (L / 2, .08, zb + (k + .5) * h), (L / 2, D - .08, zb + (k + .5) * h), .024, h - .010, TIMBER, key_seed(seed, "md", k), **K) for k in range(4)]
    for k in range(2): beam(b, (L / 2 + .045 + .08 * k, -.34 - .0268 * k, .0), (L / 2 + .063 + .08 * k, .0265 - .0268 * k, .80), .024, h - .014, TIMBER, key_seed(seed, "lo", k), up=X, **K)                                          # two front boards taken out and leant on the box
    zt = lambda x: hf - .10 if x < L / 2 else .50; f = lambda x, y: zt(float(np.mean(x))) - .22 * (y < .25) * (np.mean(x) > L / 2) * (1 - y / .25) + .045 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 6, 3).reshape(x.shape) + .025 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 17, 4).reshape(x.shape)
    for a, c in ((.03, L / 2 - .015), (L / 2 + .015, L - .03)): field(b, a, c, .02, D - .02, .045, f, SOIL, lambda x, y, z: np.stack([.45 + 0 * x, .1 + 0 * x, .4 + 0 * x, .5 + 0 * x], -1)); m = 46; x, y = g.uniform(a + .05, c - .05, m), g.uniform(.05, D - .06, m); [at(b, (x[i], y[i], on(f, x[i], y[i]) + .008), rosette, key_seed(seed, "le", a, i), 3, .07, .045, ("dead_tan", "dead_brown", "creeper", "dead_brown", "pale")[i % 5], LEAF4, (.9, 1.5), .1, .0) for i in range(m)]; prism(b, rect(a, c, .02, D - .02), ((0, 0, zt((a + c) / 2) - .27), np.eye(3)), .05, SOIL, seed, grime=1.)
    e = unit([0, 1., sl]); nn = unit(np.cross(X, e)); O = A([0, -.09, H_(-.09) + .030]); S = (D + .20) / e[1]
    def lid(q, w, key):                                                                       # local: x along the box, y up the slope from the hinge edge downwards
        m = 4; [beam(q, ((i + .5) * w / m, 0, .014), ((i + .5) * w / m, S, .014), w / m - .002, .026, TIMBER, key_seed(seed, key, i), **K) for i in range(m)]; [beam(q, ((i + 1) * w / m, .01, .034), ((i + 1) * w / m, S - .01, .034), .045, .014, TIMBER, key_seed(seed, key, "c", i), **K) for i in range(m - 1)]; [beam(q, (.02, y, -.018), (w - .02, y, -.018), .070, .034, TIMBER, key_seed(seed, key, "b", y), **K) for y in (.22, S - .30)]; return q
    R1 = np.stack([X, e, nn], 1); b.merge(lid(PBuf(), L / 2 + .07, "l1").xform(R1, O - X * .08)); hy = O + e * S; a_ = math.radians(52); e2 = -(rot("x", -a_) @ e); R2 = np.stack([-X, e2, unit(np.cross(-X, e2))], 1); b.merge(lid(PBuf(), L / 2 + .07, "l2").xform(R2, hy + X * (L + .08)))
    p0 = A([L + .034, .50, H_(.50) - .06]); p1 = hy + e2 * S * .52 + X * (L + .034); beam(b, p0, p1 - unit(p1 - p0) * .03, .026, .034, TIMBER, seed + 7, up=X, **K); [flat(b, [(x, D + .026, H_(D) - .13), (x, D + .026, H_(D) - .035), tuple(hy + X * x - nn * .010)], .038, .008, key_seed(seed, "ha", x), X) for x in (1.12, 1.68)]; [rod(b, tuple(hy + X * (x - .05)), tuple(hy + X * (x + .05)), .010, IRON, seed) for x in (.12, .70, 1.12, 1.68)]
    # the brown water runs off the floor into a gutter and a jar
    yg = -.085; t = np.linspace(np.pi * 1.02, np.pi * 1.98, 9); G = np.stack([np.stack([0 * t + x, yg + .048 * np.cos(t), z0 + .045 - .045 * x / L + .048 * np.sin(t)], 1) for x in np.linspace(-.02, L + .14, 7)]); cloth(b, G, .004, COPPER, seed); [flat(b, [(x, .05, z0 - .012), (x, yg + .02, z0 - .014 - .045 * x / L), (x, yg - .040, z0 + .012 - .045 * x / L)], .026, .005, key_seed(seed, "g", x), X) for x in (.3, 1.1, 1.6)]
    vessel(b, (L + .13, yg - .02, -.16), .115, .24, .010, GLAZE, seed + 8); lathe(b, [(0, .045), (.105, .045), (.105, .048), (0, .05)], (L + .13, yg - .02, 0), n=20, mat=WATER, seed=seed, closed=False)
    hand(b, "fork", (.42, -.30, .015), leaning((0, 0, 0), 1.15, 1.02, 1.55), seed, 0.); _drip(b, .5, .6, .45)
    return res(b, [[(x, y, z) for x in (-.09, L + .09) for y, z in ((-.10, 0), (D + .05, 0), (-.10, H_(-.09) + .06), (D + .12, H_(D + .1) + .06))], [tuple(hy + X * x + e2 * s + unit(np.cross(-X, e2)) * h_) for x in (L / 2 - .01, L + .08) for s in (0, S) for h_ in (0, .05)]], pivot="front left corner of the box at ground level", view=dict(FV, fill=.80), close=dict(at=(1.3, .1, .75), dist=1.6), notes="Compost box for rainy months, two chambers, 1.8 x 1.05 m on stone feet: sloping lids with cover strips keep the rain out, one is propped open and two front boards are out. A copper gutter under the slatted floor leads the brown water into a glazed jar let into the ground.")

# ------------------------------------------------------------------ 2218 stone shelter with a turf roof
@lean(.68)
def turf_shelter(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, D, T, hb, hf = 3.0, 1.75, .40, 1.72, 2.20; K = {**KIT, "step": (.2, .07, .07)}; sl = (hf - hb) / D
    def leaf_(q, x0, x1, H, key, wb=T, wt=T - .04): return drystone(q, x0, x1, H, key_seed(seed, key), wb, wt, moss=.42, step=.15, big=1.28, cut=min(H, hb))
    q = PBuf(); leaf_(q, 0, L, hb, "b"); b.merge(q.xform(t=(0, D - T / 2, 0)))
    for x, key in ((T / 2, "l"), (L - T / 2, "r")):                                               # side walls, their top follows the roof
        q = PBuf(); leaf_(q, 0, D - T + .02, hf - .02, key); R_ = np.array([[0, -1., 0], [1., 0, 0], [0, 0, 1.]]); q.xform(R_, (x, 0, 0)); b.merge(trim(q, lambda V: hf - .03 - V[:, 1] * sl))
    for x in (T + .08, L / 2 + .06, L - T - .08): block(b, (.24, .24, .12), (x, .08, .030), mat=LIME, seed=key_seed(seed, "s", x), r=.018, step=.06, amp=.005, moss=.4, wet=.3); bar(b, (x, .08, .06), (x, .08, hf - .06), .062, key_seed(seed, "p", x), TIMBER, 12, .012)
    bar(b, (.05, .08, hf + .005), (L - .05, .08, hf + .005), .070, seed + 1, TIMBER, 12, .010, .05); [bar(b, (x, -.24, hf + .125 + .24 * sl), (x + g.normal(0, .02), D + .10, hb + .105 - .10 * sl), .046, key_seed(seed, "r", x), TIMBER, 10, .008) for x in np.linspace(.16, L - .16, 7)]
    u = unit([0, D + .40, -(D + .40) * sl]); nn = unit(np.cross(X, u)); nn = nn if nn[2] > 0 else -nn; O = A([-.08, -.28, hf + .178 + .28 * sl]); S = (D + .40) / u[1]; m = 12; [beam(b, O + u * (i + .5) * S / m, O + u * (i + .5) * S / m + X * (L + .16), S / m - .006, .026, TIMBER, key_seed(seed, "bd", i), up=nn, **K) for i in range(m)]
    for y0, k in ((-.30, 0), (D + .13, 1)): p = A([-.10, y0, hf + .235 - y0 * sl]); beam(b, p, p + X * (L + .20), .050, .150, TIMBER, key_seed(seed, "k", k), up=nn, moss=.3, **K)                   # boards that hold the turf
    xs, ss = np.linspace(-.10, L + .10, 33), np.linspace(.0, S - .02, 21); X_, S_ = np.meshgrid(xs, ss, indexing="ij"); hh = .085 + .020 * noise3(np.stack([X_, S_, 0 * X_], -1).reshape(-1, 3) * 3, 3).reshape(X_.shape) + .012 * noise3(np.stack([X_, S_, 0 * X_], -1).reshape(-1, 3) * 11, 4).reshape(X_.shape); edge = np.minimum(np.minimum(X_ + .10, L + .10 - X_) / .12, 1); hh = .016 + (hh - .016) * np.clip(edge, 0, 1) ** .5; Gt = O + X * (X_ + .08)[..., None] + u * S_[..., None] + nn * hh[..., None]; V = Gt.reshape(-1, 3); I = np.arange(len(V)).reshape(33, 21); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V, F, (np.stack([X_.ravel(), S_.ravel()], 1) / TILE_M[MOSS])[F], [.2, .55, .35, .5], MOSS)
    n = 880; x, s = g.uniform(-.08, L + .08, n), g.uniform(.02, S - .04, n); k = noise3(np.stack([x * 1.6, s * 1.6, 0 * x], 1), 5) > -.45; x, s = x[k], s[k]; i_, j_ = np.clip(((x + .10) / (L + .20) * 32).round().astype(int), 0, 32), np.clip((s / (S - .02) * 20).round().astype(int), 0, 20); P = Gt[i_, j_]; m = len(x)
    for c, lo, hi, w in (("grass_coast", .07, .20, .0075), ("grass_river", .06, .16, .0085)): z = g.random(m) < .55 if c == "grass_coast" else g.random(m) < .45; blades(b, P[z] - nn * .01, g.uniform(0, 6.283, z.sum()), g.uniform(.05, .7, z.sum()), g.uniform(.3, 1.4, z.sum()), g.uniform(lo, hi, z.sum()), w, CELL[c], key_seed(seed, c), 3)
    e = np.linspace(-.05, L + .05, 80); blades(b, np.stack([e, 0 * e + D + .16, 0 * e + hb + .12], 1), g.normal(1.57, .4, 80), g.uniform(.9, 1.3, 80), g.uniform(1.2, 1.9, 80), g.uniform(.14, .28, 80), .007, CELL["grass_coast"], seed + 5, 3); e = np.linspace(-.05, L + .05, 110); blades(b, np.stack([e, 0 * e - .31, 0 * e + hf + .25], 1), g.normal(-1.57, .5, 110), g.uniform(.7, 1.2, 110), g.uniform(1.2, 2.0, 110), g.uniform(.12, .26, 110), .007, CELL["grass_coast"], seed + 6, 3)
    [at(b, tuple(Gt[int(a), int(c)]), rosette, key_seed(seed, "w", a, c), 7, .07, .035, "succulent", LEAF8, (.3, 1.3), .2, .0) for a, c in zip(g.integers(2, 31, 14), g.integers(2, 18, 14))]
    yb = D - T - .02; beam(b, (T, yb - .02, 1.42), (L - T, yb - .02, 1.42), .035, .10, TIMBER, seed + 11, **K)                            # peg rail with tools, a shelf, dry floor
    for i, x in enumerate(np.linspace(T + .18, L - T - .18, 8)): rod(b, (x, yb - .03, 1.43), (x, yb - .15, 1.465), .011, TIMBER, key_seed(seed, "pg", i))
    for i, (k, x) in enumerate((("rake", T + .30), ("spade", T + .60), ("fork", T + .86), ("hoe", T + 1.12), ("broom", T + 1.36))): hand(b, k, (x, yb - .34, .035), unit((.015 * (i - 2), .27, 1.36)), key_seed(seed, "t", i))
    can(b, (L - T - .36, yb - .22, .030), 2.5, seed, GIRON, .27, .115); basket(b, (L - T - .30, yb - .62, .030), .16, .22, .26, seed, 12, .0112, .3, 1., "ears"); coil(b, (T + .18 + 6 * (L - 2 * T - .36) / 7, yb - .085, 1.318), .13, .009, 4, 1, seed, np.stack([X, Z, -Y], 1))
    flags(b, [(p + (T - .03, 0), k) for p, k in rows_(L - 2 * T + .06, .24, D - T + .03, (1, 1.2, 1.1), .38, .62, seed)], z=.030, thick=.07, moss=.15, wet=.2, joint=.014, amp=.003); prism(b, rect(T - .02, L - T + .02, .20, D - T + .04), ((0, 0, .012), np.eye(3)), .10, GRIT, seed, grime=1.); x = T - .03; i = 0
    while x < L - T: w = g.uniform(.40, .60); w = L - T + .03 - x if L - T - x - w < .25 else w; block(b, (w - .010, .34, .10), (x + w / 2, .07 + g.uniform(-.015, .015), -.020), mat=LIME, seed=key_seed(seed, "th", i), r=.016, step=.08, amp=.004, chips=.012, moss=.35, wet=.4); x += w; i += 1
    for i in range(9): block(b, (.33, .18, .08), (.18 + i * .335, -.34 + g.normal(0, .012), -.012), rot("z", g.normal(0, .06)), LIME, key_seed(seed, "dr", i), r=.018, step=.07, amp=.005, chips=.012, moss=.5, wet=.8)
    ferns(b, [(-.10, .30, 0), (L + .08, .55, 0), (-.08, 1.2, 0), (.12, -.10, 0)], seed, 8, .28); _drip(b, .45, .5, .6)
    H = [box_hull(0, T, 0, D, 0, hb + .1), box_hull(L - T, L, 0, D, 0, hb + .1), box_hull(0, L, D - T, D, 0, hb)] + [box_hull(x - .06, x + .06, .02, .14, 0, hf) for x in (T + .08, L / 2 + .06, L - T - .08)] + [[(x, y, z + dz) for x in (-.10, L + .10) for y, z in ((-.32, hf + .12 + .32 * sl), (D + .16, hb + .06)) for dz in (0, .22)], [(x, y, z) for x in (T + .15, T + 1.5) for y, z in ((yb - .38, .03), (yb, .03), (yb - .08, 1.55), (yb, 1.55))], box_hull(T, L - T, .20, D - T, -.05, .030)]
    return res(b, H, connections=[("front", (L / 2, -.20, 0), (0, -1, 0))], pivot="front left corner of the side wall at ground level", view=dict(FV, fill=.84, eye=4.4), close=dict(at=(1.1, .5, 1.3), dist=2.2), notes="Tool shelter for a hillside or coast garden, 3.0 x 1.75 m: three dry-stone walls, round timber posts and a roof of living turf that falls to the back. Tools stand dry at a peg rail; a drip gutter of flat stones runs along the front. Headroom 2.05 m under the front beam and 1.8 m at the back wall. Grass carries wind data.")

# ------------------------------------------------------------------ 2219 fruit hamper under waxed cloth
@lean(.85)
def waxed_hamper(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, H, z0 = .78, .50, .40, .085; K = {**KIT, "step": (.2, .05, .05)}
    for i in range(7): beam(b, (-.50 + i * 1.0 / 6, -.34, .066), (-.50 + i * 1.0 / 6, .34, .066), .115, .020, TIMBER, key_seed(seed, "d", i), wet=.4, **K)
    [beam(b, (-.58, y, .028), (.58, y, .028), .055, .055, TIMBER, key_seed(seed, "r", y), wet=.5, **K) for y in (-.26, .26)]
    per = []; r = .10; hx, hy = L / 2, W / 2
    for cx, cy, a0 in ((hx - r, -hy + r, -np.pi / 2), (hx - r, hy - r, 0), (-hx + r, hy - r, np.pi / 2), (-hx + r, -hy + r, np.pi)): per += [(cx + r * math.cos(a0 + q), cy + r * math.sin(a0 + q)) for q in np.linspace(0, np.pi / 2, 5)]
    per = A(per + per[:1]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(per, axis=0), axis=1))]; n = 26; f = lambda u: np.stack([np.interp(u % 1 * s[-1], s, per[:, k]) for k in range(2)], 1); u = np.arange(n * 4) / (n * 4); P = f(u); N = np.stack([np.gradient(np.r_[P[-1:, 1], P[:, 1], P[:1, 1]])[1:-1], -np.gradient(np.r_[P[-1:, 0], P[:, 0], P[:1, 0]])[1:-1]], 1); N /= np.linalg.norm(N, axis=1)[:, None]
    m = 26
    for j in range(m): z = z0 + (j + .5) * H / m; w = (1 if j % 2 else -1) * .011 * np.cos(np.arange(n * 4) * np.pi / 2); tube(b, np.c_[P * (.94 + .06 * z / H) + N * w[:, None], z + .0012 * np.sin(np.arange(n * 4) * .7 + j)], .0082, WILLOW, 5, key_seed(seed, "w", j), closed=True, grime=.5)
    for i in range(n): p = P[i * 4]; tube(b, [(p[0] * .945, p[1] * .945, z0), (p[0], p[1], z0 + H + .012)], .0075, WILLOW, 5, key_seed(seed, "s", i))
    [tube(b, np.c_[P * 1.004 + N * (.008 * np.cos(np.arange(n * 4) * .9 + ph))[:, None], z0 + H + .010 + .008 * np.sin(np.arange(n * 4) * .9 + ph)], .0085, WILLOW, 6, seed + i, closed=True) for i, ph in enumerate((0, 2.09, 4.19))]; prism(b, P[::4] * .94, ((0, 0, z0 + .012), np.eye(3)), .012, WILLOW, seed)
    prism(b, P[::4] * .95, ((0, 0, z0 + H - .075), np.eye(3)), .02, STOVE, seed)
    for iy, y in enumerate(np.arange(-.185, .19, .074)):
        for ix, x in enumerate(np.arange(-.325, .33, .074)):
            if x < -.10: continue
            fruit(b, (x + g.normal(0, .006) + .02 * (iy % 2), y + g.normal(0, .005), z0 + H - .030 + g.uniform(-.006, .012)), g.uniform(.036, .040), "apple", key_seed(seed, "a", ix, iy), "fruit_red" if g.random() < .7 else "fruit_gold", 2, unit(g.normal(0, .5, 3) + [0, 0, 1.]))
    ex, ey = hx + .030, hy + .030; xs = np.r_[-ex - .16, -ex - .10, -ex - .05, -ex - .015, -ex, -ex + .03, np.linspace(-ex + .08, .06, 9)]; yq = np.r_[np.linspace(0, ey - .04, 6), ey - .012, ey, ey + .016, ey + .06, ey + .11, ey + .17]; ys = np.r_[-yq[:0:-1], yq]; G = np.zeros((len(xs), len(ys), 3))      # waxed cloth over half the fruit, turned back on itself in the middle
    for i, x in enumerate(xs):
        for j, y in enumerate(ys): dx, dy = max(0., -x - ex), max(0., abs(y) - ey); d = max(dx, dy); crown = .012 * math.sin(x * 21 + 1) * math.sin(y * 17) + .030 * (1 - (y / ey) ** 2) if d == 0 else 0.; G[i, j] = (x if dx == 0 else -ex - .004 - dx * .10 - .012 * math.sin(y * 26) * min(1, dx * 9), y if dy == 0 else math.copysign(ey + .004 + dy * .10 + .012 * math.sin(x * 24) * min(1, dy * 9), y), z0 + H + .040 + crown - d * .97)
    _cloth(b, G, seed, .004, WAXED); a = np.linspace(-np.pi / 2, np.pi / 2, 7); e = G[-1]; F_ = np.stack([np.stack([e[:, 0] + .024 * math.cos(q) - (.10 * t_ if t_ > 0 else 0), e[:, 1], e[:, 2] + .020 + .020 * math.sin(q) + .004 * np.sin(ys * 30) * t_], 1) for q, t_ in [(q, 0) for q in a] + [(np.pi / 2, .5), (np.pi / 2, 1.), (np.pi / 2, 1.5)]]); _cloth(b, F_, seed + 1, .004, WAXED)
    zz = z0 + .25; q = [(hy + .066, zz - .03), (hy + .062, zz + .10), (hy + .046, z0 + H + .034), (hy + .010, z0 + H + .058), (.12, z0 + H + .076)]; tube(b, path(seed, [(-.20, -y, z) for y, z in q] + [(-.20, 0, z0 + H + .082)] + [(-.20, y, z) for y, z in q[::-1]], 0, 48), .0062, ROPE, 6, seed); [wrap(b, (-.20, s_ * (hy + .064), zz - .03), Z, .012, .005, 3, .011, seed) for s_ in (-1, 1)]
    for s_ in (-1, 1): tube(b, path(seed, [(s_ * (hx + .004), -.11, z0 + .24), (s_ * (hx + .030), -.09, z0 + .31), (s_ * (hx + .034), .0, z0 + .33), (s_ * (hx + .030), .09, z0 + .31), (s_ * (hx + .004), .11, z0 + .24)], 0, 16), .010, WILLOW, 7, seed + s_)
    [fruit(b, (x, y, .112), .037, "apple", key_seed(seed, "x", x), "fruit_red", 2, unit(d)) for x, y, d in ((.47, -.24, (.4, .1, .9)), (.50, .10, (-.8, .3, .4)))]; _drip(b, .3, .3, .2)
    return res(b, [box_hull(-.58, .58, -.34, .34, 0, .08), box_hull(-hx - .06, hx + .03, -hy - .05, hy + .05, .08, z0 + H + .08)], pivot="centre of the duckboard at ground level", view=dict(FV, fill=.72, eye=1.15), close=dict(at=(.05, -.05, .5), dist=1.1), notes="Oblong willow hamper full of apples, 0.78 x 0.50 m, standing on a duckboard clear of the wet grass. A waxed cloth is tied over one half and folded back over the other. 0.55 m high.")

# ------------------------------------------------------------------ 2220 bales under a tarpaulin
def split(q, k):
    """Cuts the quads of a cloth into triangles along the diagonal that joins corners k apart, so the fold stays one straight line."""
    for i, (F, U, M) in enumerate(zip(q.F, q.U, q.M)):
        w = (F[:, 3] >= 0) & (np.abs(F[:, 3] - F[:, 1]) == k); F = np.where(w[:, None], F[:, [1, 2, 3, 0]], F); U = np.where(w[:, None, None], U[:, [1, 2, 3, 0]], U); r = F[:, 3] >= 0
        q.F[i] = np.vstack([np.c_[F[:, :3], np.full(len(F), -1)], np.c_[F[r][:, [0, 2, 3]], np.full(r.sum(), -1)]]); q.U[i] = np.concatenate([U[:, [0, 1, 2, 2]], U[r][:, [0, 2, 3, 3]]]); q.M[i] = np.concatenate([M, M[r]])
    return q
@lean(.8)
def tarp_bales(seed):
    b = PBuf(); g = np.random.default_rng(seed); z0 = .16; K = {**KIT, "step": (.2, .06, .06)}
    for y in (-.62, .0, .62): beam(b, (-1.02, y, .055), (1.02, y, .055), .13, .11, TIMBER, key_seed(seed, "s", y), wet=.4, moss=.2, **K)
    for i in range(9): beam(b, (-.96 + i * .24, -.74, .130), (-.96 + i * .24, .74, .130), .13, .040, TIMBER, key_seed(seed, "b", i), wet=.3, **K)
    for k in range(3):
        for i in range(2):
            for j in range(3 if k < 2 else 2): c = (-.475 + i * .95, (-.475 + j * .475) if k < 2 else (-.24 + j * .48), z0 + k * .365); bale(b, (c[0] + g.normal(0, .012), c[1] + g.normal(0, .010), c[2]), g.normal(0, .018) + (np.pi if (i + j) % 2 else 0), key_seed(seed, "h", k, i, j), (.93, .465, .37))
    zt = z0 + 3 * .365 + .020; hx, hy = .99, .52; f = lambda y: zt - np.interp(np.abs(y), [0, .50, .60, .78, .90], [0, .005, .05, .335, .72])                       # sheet over the top row, hanging down over the shoulders of the second
    xs, ys = np.linspace(-1.14, 1.14, 39), np.linspace(-.92, .92, 41); G = np.zeros((39, 41, 3)); RX = (-.62, .10)
    def spot(x, y, lift=0.):                                                                     # place of the sheet point (x, y) on the stack; lift moves it off the surface
        ex = max(0., abs(x) - hx); k = math.prod(1 - math.exp(-((x - q) / .13) ** 2) for q in RX); fold = .024 * abs(math.sin(x * 11 + (2 if y > 0 else 0))) * k * np.clip((abs(y) - .52) / .3, 0, 1); side = np.clip((abs(y) - .52) / .08, 0, 1)
        return A([math.copysign(hx + ex * .30 + lift * min(1, ex * 20), x) if ex else x, y + math.copysign(fold + lift * side, y), float(f(y)) + .010 * math.sin(x * 7) * math.cos(y * 5) - ex * 2.4 - (.02 if ex else 0) + .016 * math.sin(x * 9 + 1.3) * np.clip((abs(y) - .75) / .15, 0, 1) + lift * (1 - side)])
    p0, dl = A([.46, -.92]), unit(A([.68, .52])); nl = A([-dl[1], dl[0]])                          # fold line of the loose corner in the flat sheet
    for i, x in enumerate(xs):
        yf = p0[1] + (x - p0[0]) * dl[1] / dl[0]; jf = int(np.abs(ys - yf).argmin())           # a grid point of every column lies on the fold
        for j, y in enumerate(ys): y = yf if j == jf and abs(ys[jf] - yf) < .03 else y; h = float((A([x, y]) - p0) @ nl); G[i, j] = spot(x, y) if h >= 0 else spot(x - 2 * h * nl[0], y - 2 * h * nl[1], .016 + .05 * min(1, -h * 3))
    t = PBuf(); cloth(t, G, .005, WAXED, seed, .45); b.merge(split(t, 42))
    for x in RX: y_ = np.linspace(-.90, .90, 41); P = np.stack([0 * y_ + x, y_ + np.sign(y_) * .030 * np.clip((np.abs(y_) - .50) / .1, 0, 1), f(y_) + .026 - .012 * np.clip((np.abs(y_) - .5) / .1, 0, 1)], 1); tube(b, P, .0085, ROPE, 7, key_seed(seed, "r", x)); [(tube(b, [tuple(P[-1 if s > 0 else 0]), (x + .01, s * .995, .52), (x, s * .98, .32)], .0075, ROPE, 6, seed + s), wrap(b, (x, s * .98, .30), X, .055, .0065, 2, .014, seed + s), blob(b, (x, s * .985, .235), (.115, .085, .085), LIME, key_seed(seed, "w", x, s), 2, .14, wet=.4, moss=.35)) for s in (-1, 1)]
    straw_bits(b, seed + 3, 70, -1.3, 1.3, -1.25, 1.1, lambda x, y: 0 * x, (.06, .2)); _drip(b, .45, .4, .3)
    return res(b, [box_hull(-1.02, 1.02, -.78, .78, 0, z0 + .75), box_hull(-1.0, 1.0, -.55, .55, z0 + .75, zt + .05)] + [box_hull(x - .11, x + .11, s * .985 - .08, s * .985 + .08, .15, .32) for x in (-.62, .10) for s in (-1, 1)], pivot="centre of the stack at ground level", view=dict(FV, fill=.80), close=dict(at=(.55, -.5, 1.0), dist=1.7), notes="Sixteen hay bales on a raised slatted floor under a waxed tarpaulin, 2.1 x 1.9 m and 1.35 m high. The sheet is held by two ropes with hanging stones; one corner has come loose and shows the bales.")
