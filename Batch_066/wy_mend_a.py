"""Older signs with replaced panels or restored, first half: ORRA-2981 to 2990 (V6). What was sound was kept; every new part is meant to be seen."""
from wy_base import *

@lean(.75)
def welcome_stele(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = 1.36, .34; K = dict(r=.030, step=.055, amp=.0085, chips=.018); block(b, (W + .34, D + .34, .32), (0, 0, .04), mat=LIME, seed=s("pl"), moss=.5, **K)
    z = .20; block(b, (W, D, .62), (0, 0, z + .31), mat=LIME, seed=s("b0"), moss=.30, **K); z += .624
    block(b, (W + .006, D + .006, .50), (0, -.002, z + .25), mat=LNEW, seed=s("b1"), r=.008, step=.06, amp=.0016, chips=.002, grime=.25); z1 = z; z += .504                # the renewed course: sharp edges, paler stone
    P = ccw([(-W / 2, z), (W / 2, z), (W / 2, z + .40), (.42, z + .60), (0, z + .68), (-.36, z + .62), (-W / 2 + .06, z + .30)]); stone(b, A(P), (A([0, -D / 2, 0]), XZY), 0, D, LIME, s("b2"), .040, .028, .003, .005, 13., .022, 0., .012, True, 0., .25, .7, None, .012)           # old head, one shoulder broken off long ago
    y = -D / 2 - .002; civic(b, (.02, -D / 2 - .001, z + .325), .215, s("cv"), BROWNCOP)
    if not blank: word(b, "WELCOME TO", (0, -D / 2 - .005, z1 + .375), .078, s("w1"), BRASS, fit=.86); word(b, "BELLMOUTH", (0, -D / 2 - .005, z1 + .180), .195, s("w2"), BRASS, fit=1.20)
    for e in (-1, 1): [cramp(b, (e * (W / 2 + .0005), dy, q - .085), (e * (W / 2 + .0005), dy, q + .085), s("cr", e, q, dy), X * e, .026) for q in (z1 - .002, z - .002) for dy in (-.07, .08)]
    raised(b, plane((0, y + .0015, .20 + .31)), [(-.50 + .02 * i, .02 * math.sin(i * .5)) for i in range(51)], .012, .003, s("rv"), LEAD, 0., 6, .0004)         # lead run into an old crack
    weather(b, .5, .75, .6, seed); cobbles(b, s("cb"), ((-.98, -.20, .13), (.96, .16, .11), (.62, -.42, .08)), .6); tufts(b, s("g"), ((-.86, -.30), (.88, -.20), (-.20, -.42), (.70, .40), (-.60, .40)), .26)
    return res(b, [box_hull(-W / 2 - .17, W / 2 + .17, -D / 2 - .17, D / 2 + .17, 0, .20), box_hull(-W / 2, W / 2, -D / 2, D / 2, .2, z + .3), [(x, yy, q) for yy in (-D / 2, D / 2) for x, q in ((-W / 2 + .05, z + .3), (W / 2, z + .3), (W / 2, z + .4), (0, z + .69), (-.36, z + .62))]], pivot=GND, view=dict(SV, fill=.90, az=-114), close=dict(at=(0, -.18, z1 + .30), dist=1.55, az=-106, pitch=4), notes="Old welcome stone of the district, 2 m high: the head with the civic mark and the foot are original, the course between them had crumbled and was cut anew; the paler stone shows it. Iron cramps at the sides, an old crack run full of lead. " + ("New course without letters." if blank else "Bronze letters: WELCOME TO BELLMOUTH."))

@lean(.75)
def coop_transom(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = .92; top = lambda x: .46 + .055 * (x / 1.05) ** 2; side = lambda z: 1.06 * math.sin(np.clip((z + .50) / .92, 0, 1) * np.pi / 2) ** .62
    zz = np.linspace(-.44, .50, 25); O = [(side(q), q) for q in zz] + [(x, top(x)) for x in np.linspace(side(.50), -side(.50), 17)[1:-1]] + [(-side(q), q) for q in zz[::-1]]; n = 6; h = (.52 + .44) / n; yb = -.075; t = .036       # stern of a retired boat, its curve kept
    mats = (HULLG, HULLG, TNEW, HULLG, HULLG, WAX)
    for i in range(n): z0, z1 = -.44 + h * i + .0015, -.44 + h * (i + 1) - .0015; v = np.linspace(0, 1, 5); u = np.linspace(-1, 1, 41); y = yb + t / 2 - (.001 if i == 2 else 0); slab_grid(b, A([[(q * side(w), y, w if i < n - 1 else z0 + (top(q * side(w)) - z0) * f) for f, w in zip(v, z0 + (z1 - z0) * v)] for q in u]), t, mats[i], s("pk", i), grime=.5 if i != 2 else .2)
    for x in (-.66, 0, .66): beam(b, (x, yb + t + .020, -.36), (x, yb + t + .020, .44), .070, .040, OILED, s("bt", x), up=Y, **SGK); [bolt(b, (x + d, yb, -.44 + h * (i + .5)), -Y, .0065, s("nl", x, i, d)) for i in range(n) for d in (-.018, .018) if side(-.44 + h * (i + .5)) > abs(x) + .05]
    T_ = A([(x, yb - .010, z) for x, z in O]); tube(b, T_, .0145, VARN, 8, s("rm"), closed=True)
    if not blank: word(b, "HARBOR", (0, yb, .278), .118, s("w1"), WAX, fit=1.05); mixword(b, "COOPERATIVE", (0, yb, .118), .108, s("w2"), (WAX,) * 4 + (BRASS,) + (WAX,) * 6, fit=1.50)
    pict(b, "fish", (0, yb - .001, -.040), .24, s("fi"), HULLG, w=.070, t=.007); [strap(b, (e * .30, yb - .0005, -.255), (e * .30, yb - .0005, -.015), -Y, .045, s("sp", e), .006, IRON, 4, .009) for e in (-1, 1)]
    block(b, (.060, .014, .26), (0, yb - .007, -.300), mat=IRON, seed=s("gd"), r=.003, step=.05, amp=.0008, grime=.6); [pipe(b, (0, yb - .034, q - .022), (0, yb - .034, q + .022), .021, .012, IRON, s("ge", q), 18) for q in (-.375, -.225)]                 # rudder irons stayed where they were
    for x in (-.66, .66): block(b, (.085, .030, .085), (x, -.014, .445), mat=IRON, seed=s("wl", x), r=.004, step=.04, amp=.0006, grime=.5)
    beam(b, (-.80, -.013, .36), (.80, -.013, .36), .024, .070, OILED, s("wb"), **SGK)
    return res(b, [[(x, y, q) for y in (yb - .02, 0) for x, q in ((-side(-.40), -.44), (side(-.40), -.44), (-side(-.15), -.15), (side(-.15), -.15), (-1.05, .50), (1.05, .50))]], pivot=WALL + ", middle of the board", view=dict(SV, **hung(.03, 48, .98, .10, az=-112)), close=dict(at=(-.20, yb, .06), dist=1.35, az=-104, pitch=2), notes="Sign of the harbour cooperative made from the stern of a retired boat, 2.1 m wide: green planks under a cream sheer strake, one replaced by new timber, the rudder irons still in place. " + ("No letters." if blank else "Painted wooden letters HARBOR COOPERATIVE; one of them was lost and replaced in brass."))

@lean(.8)
def market_splice(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); foot(b, 0, 0, .42, .15, s("ft")); scarf_post(b, 0, 0, .10, .42, 2.62, .115, s("po"), TIMBER, TNEW, None, 2, IRON, .40); pyramid(b, (0, 0, 2.615), .115, .070, s("pc"), COPPER, .022, .012); strap(b, (-.0585, 0, 1.25), (-.0585, 0, 1.45), -X, .03, s("cs"), .005, IRON, 2, .007)
    zc = 2.18; L, h, t = 1.18, .30, .034; x0 = .085; P = [(x0 + L / 2 + x, z) for x, z in arrowpts(L, h, .17)]; q = PBuf(); xs = x0 + L - .34                        # old board, its broken tip replaced
    for i, (a, m) in enumerate(((-1, REDP), (1, TNEW))): slab(q, clip_poly(ccw(P), (-a, 0), -a * xs - .0008), FRONT(-t / 2 + (.0010 if i else 0)), t, m, s("ab", i), .004, grime=.5 - .3 * i)
    for z in (-.075, .075): [beam(q, (x0 - .105, e * (t / 2 + .003), z), (x0 + .30, e * (t / 2 + .003), z), .006, .034, IRON, s("ir", z, e), up=Z, **SI) for e in (-1, 1)]; [dome_boss(q, (x, e * (t / 2 + .006), z), (0, e, 0), .0075, s("ib", z, e, x), IRON) for x in (x0 + .05, x0 + .25) for e in (-1, 1)]
    for e in (-1, 1):
        n = (0, e, 0); y = e * t / 2
        for z in (-.082, .082): bowtie(q, (xs, y, z), n, X, .085, .040, s("bk", e, z), OILED)
        if not blank: mixword(q, "MARKET", (x0 + .60 if e < 0 else x0 + .58, y, 0), .140, s("w", e), (WAX, WAX, WAX, WAX, WAX, KCOP) if e < 0 else (KCOP, WAX, WAX, WAX, WAX, WAX), (.05,) * 6, n, fit=.66, tilts=(0, 0, 0, 0, .03, 0))
        pict(q, "basket", (x0 + .175, y, .002), .150, s("pc", e), WAX, n, w=.075, t=.006)
    b.merge(q.xform(rot("y", .022), A([0, 0, zc]))); knee(b, .050, zc - .158, .36, .36, .050, s("kn"), TNEW); weather(b, .5, .65, .4, seed); tufts(b, s("g"), ((-.30, -.10), (.28, .14), (.04, -.30)), .22)
    return res(b, [box_hull(-.21, .21, -.21, .21, 0, .15), box_hull(-.062, .062, -.062, .062, .15, 2.70), [(x, y, zc + z) for y in (-.03, .03) for x, z in P]], pivot=GND + "; the arrow points along +X", view=dict(SV, fill=.92, az=-112), close=dict(at=(.55, 0, zc), dist=1.55, az=-104, pitch=0), notes="Market sign that has been mended more than once: the rotten foot of the post was cut away and new oak scarfed on with two iron bands, the broken arrow tip renewed and held by dovetail keys, a new brace fitted. " + ("Board without letters." if blank else "MARKET on both sides; one letter per side is a copper replacement."))

@lean(.75)
def crossing_slab(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, D = .98, 1.16, .20; yb = -.03; block(b, (W + .26, .56, .26), (0, 0, .03), mat=LIME, seed=s("ft"), r=.030, step=.055, amp=.0075, chips=.016, moss=.55); z0 = .15
    O = ccw([(-W / 2, z0), (W / 2, z0), (W / 2, z0 + .84)] + [(W / 2 * math.cos(a), z0 + .84 + .30 * math.sin(a)) for a in np.linspace(.12, np.pi - .12, 15)] + [(-W / 2, z0 + .84)]); nn = unit(A([.62, 1.])); c0 = nn @ A([.05, z0 + .56])                  # the break runs slanting through the slab
    lo = clip_poly(O, nn, c0 - .0035); hi = clip_poly(O, -nn, -(c0 + .0035)); P0 = A([0, -D / 2, 0]); T0 = R0 = np.eye(3)
    stone(b, A(lo), (P0, XZY), 0, D, LIME, s("lo"), .040, .010, .0025, .004, 13., .012, 0., .012, True, 0., .35, .6, None, .010)
    q = PBuf(); stone(q, A(hi), (P0, XZY), 0, D, LIME, s("hi"), .040, .010, .0025, .004, 13., .012, 0., .012, True, 0., .25, .7, None, .010); y = -D / 2 - .003; b.merge(q)
    e = A([-nn[1], nn[0]]); C = A([.05, z0 + .56]); g = [C + e * t for t in np.linspace(-.545, .545, 23)]; g = [p for p in g if abs(p[0]) < W / 2 - .01]; raised(b, plane((0, y + .0035, 0)), g, .010, .0035, s("jt"), LEAD, 0., 6, .0006)
    for t in (-.40, .40): p = C + e * t; a, c = p - nn * .085, p + nn * .085; cramp(b, (a[0], y, a[1]), (c[0], y, c[1]), s("cr", t), -Y, .030)
    pict(b, "bridge", (-.03, y, z0 + .86), .34, s("br"), LEAD, w=.075, t=.005)
    if not blank: word(b, "RIVER", (.02, y, z0 + .335), .118, s("w1"), LEAD, fit=.62, t=.005); word(b, "CROSSING", (.02, y, z0 + .155), .118, s("w2"), LEAD, fit=.80, t=.005)
    pict(b, "arrow", (.27, y, z0 + .545), .19, s("ar"), BRASS, w=.10, t=.006); weather(b, .6, .8, .5, seed); cobbles(b, s("cb"), ((-.66, -.18, .10), (.68, .10, .12), (.34, -.40, .07)), .6); tufts(b, s("g"), ((-.60, .12), (.58, -.24), (-.14, -.36)), .28)
    return res(b, [box_hull(-W / 2 - .13, W / 2 + .13, -.28, .28, 0, .16), [(x, yy, z) for yy in (-D / 2, D / 2) for x, z in ((-W / 2, z0), (W / 2, z0), (W / 2, z0 + .84), (-W / 2, z0 + .84), (.26, z0 + 1.10), (-.26, z0 + 1.10))]], pivot=GND, view=dict(SV, fill=.92, az=-114), close=dict(at=(.05, -D / 2, z0 + .56), dist=1.15, az=-104, pitch=3), notes="River-crossing stone that once broke in two: joined with lead and two iron cramps and set on a new foot, the mended break runs straight between picture and writing. A brass arrow was added later. " + ("No words." if blank else "Lead letters: RIVER CROSSING."))

@lean(.8)
def gatepost_boards(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = 1.92; prism(b, ccw([(-.13, 0), (.13, 0), (.125, H - .16), (0, H - .06), (-.125, H - .20)]), (A([0, -.12, -.12]), XZY), .24, SILVER, s("po"), np.pi / 2, grime=.6)
    for z in (.62, 1.34): beam(b, (.128, -.05, z), (.128, .05, z), .012, .060, IRON, s("hp", z), up=Z, **IP); rod(b, (.150, 0, z - .012), (.150, 0, z + .085), .0135, IRON, s("pn", z), 14); beam(b, (.128, 0, z), (.158, 0, z), .040, .024, IRON, s("pa", z), up=Z, **IP)          # pintles of the gate that is gone
    [beam(b, (-.133, e * .127, z), (.133, e * .127, z), .007, .046, IRON, s("bd", e, z), up=Z, **SI) for e in (-1, 1) for z in (.24,)]; [beam(b, (e * .1335, -.130, .24), (e * .1335, .130, .24), .0065, .046, IRON, s("be", e), up=Z, **SI) for e in (-1, 1)]
    for i, (z, L, d, k, m) in enumerate(((1.60, .92, 1, "barley", TNEW), (1.36, .74, -1, "leaf", TNEW), (1.12, .84, 1, "basket", OCHRE))):
        y = -.150; q = PBuf(); t = .026; P = [(x * d + d * (L / 2 - .20), v) for x, v in arrowpts(L, .185, .11)]; slab(q, ccw(P), FRONT(y + t - .004), t, m, s("bo", i), .003, grime=.25 if m == TNEW else .55); col = REDP if m == TNEW else WAX
        pict(q, k, (d * .02, y - .0045, 0), .125, s("pc", i), col, w=.085, t=.005); [raised(q, plane((d * (.17 + .055 * j), y - .0045, 0)), [(0, -.045), (0, .045)], .016, .004, s("tk", i, j), col) for j in range((2, 1, 4)[i])]; [bolt(q, (d * (-.095), y - .004, v), -Y, .0065, s("bt", i, v)) for v in (-.055, .055)]; b.merge(q.xform(rot("y", (.012, -.020, .035)[i]), A([0, 0, z])))
    [dome_boss(b, (.02 + .03 * i, -.120, .86 + .012 * (i % 2)), -Y, .0055, s("on", i), IRON) for i in range(3)]          # nails of a board that fell off long ago
    weather(b, .55, .85, .5, seed); tufts(b, s("g"), ((-.24, -.12), (.25, .10), (.02, -.28), (-.10, .27), (.17, -.22)), .34); cobbles(b, s("cb"), ((-.20, .18, .07), (.22, -.14, .06)), .7)
    return res(b, [box_hull(-.13, .13, -.13, .13, 0, H - .16), box_hull(-.60, .78, -.165, -.12, 1.0, 1.72)], pivot=GND + "; two boards point along +X, one along -X", view=dict(SV, fill=.92, az=-112), close=dict(at=(.10, -.15, 1.36), dist=1.35, az=-104, pitch=3), notes="An old gate post kept as a farm sign, 1.7 m high; the pintles still show where the gate hung. Two of the three boards are new, the ochre one is from the earlier sign. Pictures for grain, vegetables and the farm shop; the strokes count the minutes in fives.")

@lean(.8)
def trail_paint(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); H = 1.46; r = .088; pr = lambda z: r * (1 - .07 * z / H) * (1 + .03 * math.sin(z * 5)); q = PBuf(); rows = [(pr(z), z) for z in np.linspace(-.12, H, 24)]; lathe(q, [(0, -.12)] + rows + [(r * .70, H + .035), (0, H + .060)], n=34, mat=SILVER, seed=s("po"), closed=False, along=True, grime=.55); b.merge(q)
    bands_ = ((1.12, .175, WAX, 6.283, 0.), (1.135, .090, REDP, 4.3, -.4), (.985, .060, OCHRE, 3.4, .9), (.905, .050, WAX, 2.2, -.5))                          # older coats show under the newest band
    for i, (z, h, m, ang, a0) in enumerate(bands_):
        n = max(8, int(ang * 9)); u = np.linspace(-ang / 2, ang / 2, n) + a0 - np.pi / 2; v = np.linspace(0, 1, 7); e = np.stack([np.interp(np.arange(n), np.linspace(0, n - 1, max(4, n // 6)), g.uniform(-.006, .006, max(4, n // 6))) for _ in (0, 1)], 1); full = ang > 6.2; e[-1] = e[0] if full else e[-1]
        G = np.array([[((pr(zz) + .0011 * (1 + i)) * math.cos(a), (pr(zz) + .0011 * (1 + i)) * math.sin(a), zz) for zz in (z - h / 2 + e[j, 0] + (h + e[j, 1] - e[j, 0]) * v)] for j, a in enumerate(u)]); sheet(b, G, m, s("bn", i), .0013)
    lathe(b, [(0, 0), (.080, 0), (.082, .004), (.078, .010), (0, .010)], (0, -pr(1.31) + .003, 1.315), -Y, 34, KCOP, s("ds"), closed=False); pict(b, "peak", (0, -pr(1.31) - .0070, 1.312), .118, s("pk"), ENAM, w=.090, t=.004)       # disc of the present trail club
    a = 2.35; d = A([math.cos(a), math.sin(a), 0]); p = lambda z: d * (pr(z) + .031); beam(b, p(0) - Z * .12, p(.66) + Z * .0, .058, .058, TNEW, s("sk"), up=d, **SW)            # new stake beside the rotten foot
    for z in (.20, .52): wrap(b, (d[0] * .016, d[1] * .016, z), Z, pr(z) + .040, .0045, 5, .0095, s("wr", z), IRON)
    weather(b, .55, .85, .55, seed); cobbles(b, s("cb"), ((-.20, -.13, .09), (.21, -.05, .08), (.04, -.24, .07), (-.06, .23, .09), (.18, .18, .07)), .6); tufts(b, s("g"), ((-.26, .08), (.28, -.18), (-.12, -.27)), .28)
    return res(b, [disc_hull(.092, 0, H + .05, 8), box_hull(-.13, -.02, .02, .13, 0, .68)], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(0, 0, 1.12), dist=.95, az=-100, pitch=4), notes="Trail post that generations have marked: a white ring, over it a red band and under it the remains of older ochre and white paint, a copper disc with the peak from the present keepers. The rotten foot is splinted with a new oak stake and iron wire. 1.5 m high.")

@lean(1.)
def lane_oddtiles(seed, digits="27"):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H = .335, .275; block(b, (W + .030, .016, H + .030), (0, -.008, 0), mat=TNEW, seed=s("bk"), r=.004, step=(.05, .02, .04), amp=.0008, grime=.4); y = -.016
    [beam(b, (-W / 2 - .034, -.018, e * (H / 2 + .024)), (W / 2 + .034, -.018, e * (H / 2 + .024)), .036, .024, (OILED, TNEW)[e > 0], s("fh", e), up=Y, **SW) for e in (-1, 1)]; [beam(b, (e * (W / 2 + .024), -.0185, -H / 2 - .012), (e * (W / 2 + .024), -.0185, H / 2 + .012), .035, .024, OILED, s("fv", e), up=Y, **SW) for e in (-1, 1)]
    digit_tile(b, digits[0], (-.056, y, .046), s("d0")); ch = digits[1]; c = A([.050, y, .046]); block(b, (.094, .012, .150), c + [0, -.006, 0], mat=TERRA, seed=s("d1"), r=.004, step=(.03, .02, .04), amp=.0010, grime=.35); ch.strip() and word(b, ch, c + [0, -.012, 0], .100, s("w1"), ENAM, t=.0060, w=.170, tilt=.02)                                      # replaced by the potter next door, unglazed, by hand
    small_tiles = ((-.138, .046, .060, .150, SLATEB), (.134, .083, .058, .076, CREAM), (.134, .006, .058, .070, GLAZE)) + tuple((-.136 + .0680 * i, -.082, .063, .096, (CREAM, SLATEB, CREAMW, GLAZE, CREAM)[i]) for i in range(5))
    [block(b, (w, .011, h), (x, y - .0055, z), rot("y", ((i * 7) % 5 - 2) * .006), m, s("st", i), r=.0035, step=(.03, .02, .04), amp=.0004, grime=.35) for i, (x, z, w, h, m) in enumerate(small_tiles)]
    pict(b, "leaf", (0, y - .0112, -.082), .054, s("lf"), GREEN, w=.10, t=.003)
    raised(b, plane((-.136, y - .0110, -.082)), [(-.026, .030), (-.008, .012), (-.012, -.006), (.012, -.036)], .0016, .0008, s("cr"), BLACKP, 0., 6)                             # hairline crack in an old tile
    [dome_boss(b, (e * (W / 2 + .024), -.031, z * (H / 2 + .024)), -Y, .0050, s("sc", e, z), BRASS) for e in (-1, 1) for z in (-1, 1)]
    return res(b, [box_hull(-W / 2 - .045, W / 2 + .045, -.036, 0, -H / 2 - .042, H / 2 + .042)], pivot=WALL + ", middle of the plate", view=dict(SV, **hung(0, 60, .98, .06, az=-108)), close=dict(at=(.05, y, .02), dist=.42, az=-102, pitch=3), notes="House number of odd tiles, 0.42 m wide: only one digit of the old glazed pair is left, the other was made anew by hand in red clay; the rest of the frame is filled with spare tiles. " + ("Without digits, for own numbers." if not digits.strip() else "Shows " + digits + "."))

@lean(.6)
def map_restored(seed, sheet_=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); PX = .78; ZC, W, H = 1.40, 1.34, .86
    beam(b, (-PX, 0, -.10), (-PX, 0, 2.18), .11, .11, SILVER, s("p0"), up=Y, **SW); scarf_post(b, PX, 0, -.10, .34, 2.18, .11, s("p1"), SILVER, TNEW, None, 2, IRON, .36)
    for z, m in ((ZC - H / 2 - .055, SILVER), (ZC + H / 2 + .055, TNEW)): beam(b, (-PX + .055, 0, z), (PX - .055, 0, z), .070, .090, m, s("ra", z), up=Y, **SW)
    n = 5; hh = (H + .024) / n
    for i in range(n): z = ZC - H / 2 - .012 + hh * (i + .5); beam(b, (-PX + .054, .018, z), (PX - .054, .018, z), hh - .0015, .024, (SILVER, TNEW, SILVER, SILVER, SILVER)[i], s("bb", i), up=Y, **SW)
    if sheet_: card(b, (0, .002, ZC), W - .10, H - .08, s("mp"), (0, -1, 0), MAPSHEET, .003)
    f = -.020; [beam(b, (-PX + .056, f, ZC + e * (H / 2 - .010)), (PX - .056, f, ZC + e * (H / 2 - .010)), .030, .044, VARN, s("fh", e), up=Y, **VW) for e in (-1, 1)]; [beam(b, (e * (PX - .078), f - .0005, ZC - H / 2 + .010), (e * (PX - .078), f - .0005, ZC + H / 2 - .010), .029, .044, VARN, s("fv", e), up=Y, **VW) for e in (-1, 0, 1)]
    for e in (-1, 1): block(b, (PX - .110, .004, H - .062), (e * (PX - .078) / 2, f - .001, ZC), mat=PANE, seed=s("gl", e), r=.0008, step=.4, amp=0.)
    [raised(b, plane((0, f - .0030, 0)), P, .0085, .0010, s("tp", i), LEAD, 0., 6) for i, P in enumerate((((.40, ZC + .39), (.47, ZC + .22), (.44, ZC + .06)), ((.47, ZC + .22), (.68, ZC + .10))))]                    # lead tape over a cracked pane
    for e in (-1, 1): beam(b, (e * PX, -.40, 2.02), (e * PX, .40, 2.02), .060, .050, SILVER, s("tb", e), up=Z, **SW); [beam(b, (e * PX, .055 * d, 1.72), (e * PX, .300 * d, 2.00), .045, .045, (SILVER, TNEW)[e > 0 and d < 0], s("kn", e, d), up=X, **SW) for d in (-1, 1)]
    zr, k = 2.30, .50; gable(b, -PX - .20, PX + .20, 0., .52, zr, k, s("rf"), SILVER, SILVER, .55); u, nn = unit([0, -1, -k]), unit([0, -k, 1]); O = A([0, 0, zr]); fr = lambda x, d, h: (A([x, 0, 0]) + O + u * d + nn * h, np.stack([X, -u, nn], 1))
    slab(b, rect(-.17, .17, -.16, .16), fr(-.47, .34, .052), .0022, KCOP, s("pt"), .0006, grime=.4); [dome_boss(b, A([-.47 + x, 0, 0]) + O + u * (.34 + d) + nn * .052, nn, .0055, s("pn", x, d), BRASS) for x in (-.15, 0, .15) for d in (-.14, .14)]            # copper patch over a hole in the shakes
    shakes(b, A([.20, 0, zr]) + u * .22 + nn * .030, X, u, .56, .30, s("ns"), TNEW, .13, (.08, .15), 0.)                                                                          # a field of new shakes
    weather(b, .5, .75, .5, seed); tufts(b, s("g"), ((-PX - .16, -.10), (PX + .14, .12), (-PX + .10, -.20)), .30); cobbles(b, s("cb"), ((PX + .18, -.12, .08), (PX - .16, .16, .09), (-PX - .15, .16, .07)), .5)
    return res(b, [box_hull(e * PX - .06, e * PX + .06, -.06, .06, 0, 2.18) for e in (-1, 1)] + [box_hull(-PX, PX, -.05, .05, ZC - H / 2 - .10, ZC + H / 2 + .10), [(x, y, z) for x in (-PX - .22, PX + .22) for y, z in ((0, zr + .08), (-.55, zr - .30), (.55, zr - .30), (0, zr - .06))]], pivot=GND, view=dict(SV, fill=.90, az=-112), close=dict(at=(.25, 0, ZC + .10), dist=1.45, az=-104, pitch=3), notes="District map stand that has been kept going for a long time: one post with a new foot, one new board and top rail, a cracked pane held by lead tape, a copper patch and a field of new shakes on the mossy roof. 2.4 m high. " + ("The map is a separate sheet with its picture on UV 0 to 1." if sheet_ else "Without the map sheet, 1.24 x 0.78 m; put your own in front of the boards."))

@lean(.8)
def berth_renumbered(seed, no="6", old="4"):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H = .94, .44; y = -.066
    for e, m in ((1, HULLG), (-1, TNEW)): z = e * H / 4; block(b, (W, .040, H / 2 - .003), (0, y + .020, z), mat=m, seed=s("pl", e), r=.007, step=(.12, .03, .05), amp=.0016, chips=.005, grime=.55 if e > 0 else .25)      # upper plank old, lower one new
    for x in (-.36, .36): beam(b, (x, -.013, -H / 2 - .06), (x, -.013, H / 2 + .06), .070, .026, OILED, s("bt", x), up=Y, **SW); [bolt(b, (x, y, z), -Y, .0085, s("bo", x, z)) for z in (-.165, -.055, .055, .165)]
    if old: word(b, old, (-.22, y, .118), .150, s("w0"), WAX, t=.0022, w=.150); raised(b, plane((-.22, y - .0022, .118)), [(-.082, -.050), (.082, .058)], .020, .0030, s("x0"), REDP, 0., 6)                              # the old number, struck out
    P = [(.165 * math.cos(a), .165 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 41)[:-1]]; slab(b, P, FRONT(y - .008, .150, 0), .0085, ENAM, s("ds"), .002, grime=.3); outline(b, [(x * .90, z * .90) for x, z in P], y - .008, s("ol"), SBLUE, .010, .003, (0, -1, 0), (.150, 0, 0)); no.strip() and word(b, no, (.150, y - .008, 0), .205, s("w1"), SBLUE, t=.005)
    [dome_boss(b, (.150 + .148 * math.cos(a), y - .008, .148 * math.sin(a)), -Y, .0052, s("sc", a), BRASS) for a in np.arange(4) * np.pi / 2 + .785]
    pict(b, "wave", (-.22, y - .002, -.115), .19, s("wv"), REDP, w=.085, t=.004); tube(b, path(0, [(W / 2 - .045, y + .004, .165), (W / 2 - .02, y - .012, .06), (W / 2 - .05, y - .010, -.10), (W / 2 - .045, y + .004, -.165)], 0, 16), .0075, ROPETAR, 7, s("rp"))
    return res(b, [box_hull(-W / 2, W / 2, -.082, 0, -H / 2 - .06, H / 2 + .06)], pivot=WALL + ", middle of the board", view=dict(SV, **hung(0, 52, .98, .06, az=-112)), close=dict(at=(-.05, y, .02), dist=.85, az=-104, pitch=3), notes="Berth board made of one old and one new ship's plank, 0.94 m wide. The old painted number is struck out in red, the valid one stands on an enamel disc screwed over it. " + ("Without numbers, for your own." if not no.strip() else "Old " + old + ", now " + no + "."))

@lean(.6)
def ferry_fields(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, z0, z1 = 1.10, .74, 2.02
    for e in (-1, 1): beam(b, (e * (W / 2 + .045), 0, -.08), (e * (W / 2 + .045), 0, 2.31), .090, .100, TIMBER, s("po", e), up=Y, **UW); foot(b, e * (W / 2 + .045), 0, .30, .10, s("ft", e))
    for z, m in ((z0 - .040, TNEW), (z1 + .040, TIMBER)): beam(b, (-W / 2, 0, z), (W / 2, 0, z), .080, .080, m, s("ra", z), up=Y, **UW)
    n = 9; [beam(b, (-W / 2 + W * (i + .5) / n, .018, z0), (-W / 2 + W * (i + .5) / n, .018, z1), W / n - .002, .020, TIMBER if i != 6 else TNEW, s("bk", i), up=Y, **SW) for i in range(n)]
    y = .006; h = (z1 - z0 - .36) / 5                                                                                              # five time fields: three enamel ones renewed, two painted boards left
    zt = z1 - .185; slab(b, rrect(W / 2 - .015, .165, .010, 3)[0], FRONT(y - .006, 0, zt), .010, P_CREAM, s("hd"), .002, 0., grime=.4); pict(b, "ferry", (-.37, y - .006, zt), .24, s("fe"), SBLUE, w=.075, t=.004); blank or word(b, "RIVER FERRY", (.12, y - .006, zt), .105, s("w1"), SBLUE, fit=.62, t=.004)
    for i in range(5):
        z = z1 - .36 - h * (i + .5); new = i in (0, 2, 3); m = ENAM if new else P_GREEN; ink = SBLUE if new else WAX; slab(b, rrect(W / 2 - .015, h / 2 - .005, .008, 3)[0], FRONT(y - (.005 if new else .003), 0, z), .009 if new else .007, m, s("fd", i), .0016, 0., grime=.2 if new else .6); yy = y - (.005 if new else .003)
        sdisc(b, (-.44, yy + .001, z), (0, -1, 0), .046, .004, ink, s("dc", i), 28, .001); pict(b, "drop" if i % 2 else "arrow", (-.44, yy - .0035, z), .056, s("pc", i), ENAM if new else P_GREEN, w=.11, t=.002)
        for j in range(4): slotcard(b, -.255 + .215 * j, z, yy, .175, .092, s("sl", i, j), BRASS)                                       # card holders for the crossing times
    ya, za, yb, zb = .24, 2.420, -.32, 2.270; hood(b, -W / 2 - .22, W / 2 + .22, ya, za, yb, zb, s("rf"), COPPER, n=3); u = unit([0, yb - ya, zb - za]); nn = unit([0, za - zb, ya - yb]); nn = nn if nn[2] > 0 else -nn
    slab(b, rect(-.13, .13, -.12, .12), (A([.20, (ya + yb) / 2 - .06, (za + zb) / 2 - .016]) + nn * .0055, np.stack([X, -u, nn], 1)), .0022, KCOP, s("pt"), .0006); [dome_boss(b, A([.20 + x, (ya + yb) / 2 - .06, (za + zb) / 2 - .016]) + u * d + nn * .0055, nn, .0055, s("pn", x, d), BRASS) for x in (-.11, .11) for d in (-.10, 0, .10)]
    for e in (-1, 1): x = e * (W / 2 + .045); beam(b, A([x, ya - .03, za - .040]), A([x, yb + .04, zb - .032]), .060, .055, (TNEW, TIMBER)[e > 0], s("ar", e), up=nn, **UW); beam(b, (x, -.046, 2.02), (x, -.235, 2.255), .042, .042, (TNEW, TIMBER)[e > 0], s("kn", e), up=X, **UW)
    weather(b, .5, .7, .45, seed); tufts(b, s("g"), ((-.74, -.12), (.76, .08), (-.46, .16)), .24)
    return res(b, [box_hull(e * (W / 2 + .045) - .05, e * (W / 2 + .045) + .05, -.055, .055, 0, 2.30) for e in (-1, 1)] + [box_hull(-W / 2, W / 2, -.045, .045, z0 - .08, z1 + .08), [(x, y, z + d) for x in (-W / 2 - .22, W / 2 + .22) for y, z in ((ya, za), (yb, zb)) for d in (-.03, .015)]], pivot=GND, view=dict(SV, fill=.90, az=-112), close=dict(at=(-.10, 0, 1.55), dist=1.35, az=-104, pitch=3), notes="Ferry timetable stand, 2.4 m high: the old timber frame with one new rail and one new board; three of the five rows carry new enamel fields, two are still the painted ones. Every row has a sign for the direction and four card holders for the times. The cards are empty. " + ("No words." if blank else "Letters: RIVER FERRY."))
