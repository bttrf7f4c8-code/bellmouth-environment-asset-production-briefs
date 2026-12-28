"""Narrow steps between the bakery and the next house, as in the street picture: eleven worn treads one metre wide between low side walls of town stone, black iron rails with rolled ends. Built like the wider flight of Batch_084."""
from np_base import *
from way_base import *
from np_base import small
from town_stone import TOWN
CAT = "Roads, stairs and bridges"
RI, GO, WD, NS = .172, .29, 1.02, 11                                                          # rise, going, clear width, number of rises
BLACK = tint_instance("M_BM_IronPaintGreen", "Black", (.52, .40, .42), False)
SKS = dict(r=.020, step=(.26, .19, .19), amp=.005, chips=.016)
def _rail(b, y, x0, z0, x1, z1, seed, level=.0, mat=BLACK):
    """Hand rail on flat iron, square bars, posts let into the stone; both ends rolled over."""
    d = unit(A([x1 - x0, 0, z1 - z0])); h = .92; p0, p1 = A([x0, y, z0 + h]), A([x1, y, z1 + h]); roll = lambda c, s: [c + A([s * (.050 + .046 * math.sin(a)), 0, -.046 + .046 * math.cos(a)]) for a in np.linspace(0, 4.4, 14)]
    P = [q for q in roll(p0, -1)][::-1] + [p0 + d * t for t in np.linspace(.03, np.linalg.norm(p1 - p0) - .03, 16)] + ([p1 + A([t, 0, 0]) for t in np.linspace(.05, level, 5)] if level else []); e = p1 + A([level, 0, 0]); P += roll(e, 1); tube(b, path(seed, P, 0, 120), .021, mat, 14, key_seed(seed, "h"), grime=.5)
    beam(b, p0 - Z * .10 + d * .02, p1 - Z * .10 - d * .02, .012, .034, mat, key_seed(seed, "t"), up=Y, **KG); beam(b, p0 - Z * .78 + d * .02, p1 - Z * .78 - d * .02, .012, .034, mat, key_seed(seed, "l"), up=Y, **KG)
    if level: beam(b, p1 - Z * .10, e - Z * .10, .012, .034, mat, key_seed(seed, "t2"), up=Y, **KG); beam(b, p1 - Z * .78, e - Z * .78, .012, .034, mat, key_seed(seed, "l2"), up=Y, **KG)
    L_ = x1 - x0; n = int(round(L_ / .125)); posts = {0, n // 2, n}
    for i in range(n + 1):
        q = p0 + (p1 - p0) * i / n
        if i in posts: beam(b, q - Z * (h + .06), q - Z * .015, .032, .032, mat, key_seed(seed, "p", i), up=X, **KG); lathe(b, [(0, -.004), (.045, -.004), (.045, .010), (.026, .026), (0, .026)], q - Z * (h - .004), Z, 16, mat, key_seed(seed, "f", i), closed=False)
        else: beam(b, q - Z * .775, q - Z * .105, .013, .013, mat, key_seed(seed, "b", i), up=X, **KG)
    if level: [beam(b, p1 + A([t, 0, -.775]), p1 + A([t, 0, -.105]), .013, .013, mat, key_seed(seed, "bl", t), up=X, **KG) for t in np.arange(.125, level - .06, .125)]; beam(b, e - Z * (h + .06), e - Z * .015, .032, .032, mat, key_seed(seed, "pe"), up=X, **KG); lathe(b, [(0, -.004), (.045, -.004), (.045, .010), (.026, .026), (0, .026)], e - Z * (h - .004), Z, 16, mat, key_seed(seed, "fe"), closed=False)
    lathe(b, [(0, 0), (.016, 0), (.020, .010), (.034, .034), (.030, .058), (0, .070)], p0 + A([.0, 0, .017]), Z, 16, mat, key_seed(seed, "k"), closed=False)
def lane_steps(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); X0 = 2 * GO; top = NS * RI; XE = NS * GO + 1.10; yw = WD / 2; Hx = []
    for i in range(NS):                                                                       # treads: single long stones, hollowed in the middle
        x, z = i * GO, (i + 1) * RI; w = WD - .012; low = i < 2; parts = [(-yw + .006, yw - .006)] if i % 5 != 3 else [(-yw + .006, .16), (.17, yw - .006)]
        if low: e = (.24, .12)[i]; parts = [(-yw - e, yw + .05)]
        for k, (a, c) in enumerate(parts): block(b, (GO + .14 if not low else GO + .16, c - a, RI - .004), (x + GO / 2 + .05, (a + c) / 2, z - RI / 2 - .002), mat=TOWN, seed=s("t", i, k), **SKS, moss=.22 if i > 1 else .35, wet=.05, grime=.6, wfn=None) if False else block(b, (GO + .14, c - a, RI - .004), (x + GO / 2 + .05, (a + c) / 2, z - RI / 2 - .002), mat=TOWN, seed=s("t", i, k), **SKS, moss=.25, grime=.6)
    def worn(V): return np.stack([V[:, 0], V[:, 1], V[:, 2] - .024 * np.exp(-(V[:, 1] / .30) ** 2) * (V[:, 2] > .05)], 1)
    b.deform(worn); xl = NS * GO                                                                # landing slabs
    for k, (a, c) in enumerate(((0, .56), (.56, 1.10))): [block(b, (c - a - .010, q - p - .010, .12), (xl + (a + c) / 2 + .02, (p + q) / 2, top - RI * 0 - .062), mat=TOWN, seed=s("ld", k, j), **SKS, moss=.2, grime=.5) for j, (p, q) in enumerate(((-yw, .12 - .2 * k), (.12 - .2 * k, yw)))]
    prism(b, [(.10, 0), (XE - .01, 0), (XE - .01, top - .11), (xl + .02, top - .11)] + [q for i in range(NS - 1, 0, -1) for q in ((i * GO + .16, (i + 1) * RI - .12), (i * GO + .16, i * RI - .06))] + [(.10, .05)], (A([0, -yw + .03, 0]), np.stack([X, Z, -Y], 1)), WD - .06, GRIT, 5, grime=.9)
    for e in (-1, 1):                                                                         # side walls with a stepped foot and a sloping coping
        y0 = e * (yw + .13); x0 = X0 + .02; fr = frame((0, e * (yw + .26), 0), (0, e, 0)); us = -1 if e > 0 else 1; line = lambda x: np.clip((x - X0) / GO, 0, NS - 2) * RI + 2 * RI + .02
        def clip(p, us=us):
            x_ = us * p[:, 0]
            sl = RI / GO; k = 2 * RI + .02 - X0 * sl; n_ = np.array([-us * sl, 1.]); p = clip_poly(p, n_, k); return clip_poly(p, (0, 1), top + .015) if p is not None else None
        st = [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in courses(XE - x0, [.30, .27, .28, .26, .27, .26, .27, .26, .27], .42, .85, s("w", e), 0, 0, False, x0)]; wall_face(b, fr, st, depth=.13, clip=clip, moss=.35, rr=.018, dome=.012, min_area=.010, spacing=.12, mat=TOWN)
        if e < 0 or True: fi = frame((0, e * yw, 0), (0, -e, 0)); ui = -us; sti = [(min(ui * a, ui * c), max(ui * a, ui * c), z0, z1, i) for a, c, z0, z1, i in courses(XE - x0, [.30, .27, .28, .26, .27, .26, .27, .26, .27], .42, .85, s("wi", e), 0, 0, False, x0)]; wall_face(b, fi, sti, depth=.10, clip=lambda p: clip(p, ui), moss=.15, rr=.016, dome=.008, min_area=.010, spacing=.15, mat=TOWN)
        P = [(x0 + .03, 0), (XE - .01, 0), (XE - .01, top - .01), (NS * GO - .02, top - .01), (x0 + .03, 2 * RI - .01)]; prism(b, P if e > 0 else P, (A([0, y0 - .10, 0]), np.stack([X, Z, -Y], 1)), .20, GRIT, 7, grime=.9)
        n = 6; q0, q1 = A([X0 - .02, y0, 2 * RI + .075]), A([NS * GO + .02, y0, top + .075]); d = q1 - q0; ang = math.atan2(d[2], d[0]); L_ = np.linalg.norm(d)
        for i in range(n): c = q0 + d * (i + .5) / n; block(b, (L_ / n - .010, .34, .12), c, rot("y", -ang), TOWN, s("cp", e, i), **SKS, moss=.4, grime=.6)
        block(b, (XE - NS * GO - .01, .34, .12), ((NS * GO + XE) / 2 + .02, y0, top + .078), mat=TOWN, seed=s("ce", e), **SKS, moss=.35); block(b, (.27, .30, 2 * RI + .06), (x0 - .02 + .12, y0, RI + .03), mat=TOWN, seed=s("bl", e), **SKS, moss=.45)
        fz = lambda x: (x - X0) * RI / GO + 2 * RI + .135; xa, xb = X0 + .10, NS * GO - .10; _rail(b, y0, xa, fz(xa), xb, fz(xb), s("r", e), level=XE - xb - .12)
        Hx += [[(x, y0 + j * .15, z) for j in (-1, 1) for x, z in ((X0, -.45), (XE, -.45), (XE, top + .14), (NS * GO, top + .14), (X0, 2 * RI + .14))], [(x, y0 + j * .03, z + k) for j in (-1, 1) for x, z in ((xa, fz(xa)), (xb, fz(xb))) for k in (0, .95)], box_hull(xb, XE - .1, y0 - .03, y0 + .03, top + .14, top + 1.1)]
    for e in (-1, 1):                                                                         # footing: two courses that show only where the street falls away beside the flight
        for c in range(2):
            xs = np.linspace(X0 + .02, XE - .01, 7 + c); [block(b, (q - p_ - .010, .25, .225), ((p_ + q) / 2, e * (yw + .115), -.125 - .235 * c), mat=TOWN, seed=s("ft", e, c, i), **SKS, moss=.35, wet=.1, grime=.7) for i, (p_, q) in enumerate(zip(xs[:-1], xs[1:]))]
    weather(b, .10, .16, .12, seed)
    return res(b, Hx + [box_hull(i * GO, XE, -yw - ((.24, .12)[i] if i < 2 else 0), yw + (.05 if i < 2 else 0), i * RI, (i + 1) * RI) for i in range(NS)], module=(round(XE, 3), 0, round(top, 3)), pivot="middle of the lowest step's front edge on the street; the flight climbs towards +X", view=dict(ground_z=0., az=-152, eye=1.7, fill=.92), close=dict(at=(1.1, -.3, 1.0), dist=2.9, az=-150, pitch=10), connections=[("street", (0, 0, 0), (-1, 0, 0)), ("upper lane", (round(XE, 3), 0, round(top, 3)), (1, 0, 0))], notes=f"Narrow steps between the bakery and the next house: {NS} rises of {RI * 100:.1f} cm, {top:.2f} m up, 1.02 m clear width, treads worn hollow, side walls of town stone that reach 0.47 m below the lowest step, so that the flight can stand on a falling street, black iron rails with rolled ends. A wider flight of the same build is ORRA-1120_LaneSteps_IronRails_2m45 in Batch_084.")
ROWS = ((1120, "LaneSteps_NarrowBlackRails_1m9", lane_steps),)
