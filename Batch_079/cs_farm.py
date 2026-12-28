"""Field channel between dry stone walls, straight and with a sluice and drop, each with its water. After the concept picture of the farm.

Section (flow +X, z = 0 at field level): clear width 1.0 m, walls 0.42 m wide and 0.16-0.30 m above the field, bed at z = -0.85, water at z = -0.48. Behind the sluice of the drop piece bed and water lie 0.42 m lower."""
from go_base import *
from geo_kit import smin, smax
from orra_fittings import BRASS
from orra_rooms import wheel
from water_parts import fern
W2, WT, BED, WAT, DROP = .50, .42, -.85, -.48, .42; LIFT = .15          # LIFT: the sluice gate stands open by this much, the water shoots out below it
def bedline(x, d): return BED + .10 * n2(x, 0 * np.asarray(x, float), .8, 9401, 2) * ss(0, .8, x) * ss(4., 3.2, x) - d * ss(2.12, 2.32, x)
def outer(x, y, d): w = ss(0, .6, x) * ss(4., 3.4, x); return .05 * n2(x, y, 1.1, 9402, 3) * w + .05 * ss(1.05, 1.25, np.abs(y)) * w
def section(X, Y, d):
    q = np.abs(Y); return np.where(q < W2 + .10, bedline(X, d) + .16 * ss(.22, .52, q), outer(X, Y, d))
def course(x0, x1, g, lo=.24, hi=.60):
    """Lengths of the stones of one course."""
    x = [x0]
    while x1 - x[-1] > hi + lo * .5: x.append(x[-1] + g.uniform(lo, hi))
    if x1 - x[-1] > hi: x.append((x[-1] + x1) / 2)
    return np.r_[x, x1] if x1 - x[-1] > .02 else A(x)
def drywall(b, side, d, seed, x0=0., x1=4.):
    """Dry wall of roughly squared stones: courses of changing height on both faces, broad cap stones, earth core behind them."""
    g = np.random.default_rng(seed); ST = dict(r=.030, step=(.075, .06, .06), amp=.016, freq=5., chips=.030, bow=.006); mats = (WG, LIME, WG, WG)
    def face(y, dep, z0, z1, xa, xb, k0, out):
        n = max(1, int(round((z1 - z0) / .185))); zs = z0 + (z1 - z0) * np.r_[0, np.cumsum(g.uniform(.75, 1.25, n))]; zs = z0 + (zs - z0) * (z1 - z0) / (zs[-1] - z0)
        for i in range(n):
            xs = course(xa, xb, g)
            for q, (u, v) in enumerate(zip(xs[:-1], xs[1:])):
                h = zs[i + 1] - zs[i]; o = g.uniform(-.022, .022) * out; t = g.uniform(-.045, .045); wet = .75 if zs[i] < WAT - (d if u > 2.2 else 0) + .05 and out < 0 else .1
                block(b, (v - u - .006, dep + g.uniform(-.02, .03), h - .004), ((u + v) / 2, y + o, (zs[i] + zs[i + 1]) / 2), rot("x", t) @ rot("z", g.uniform(-.05, .05)), mats[int(g.integers(4))], key_seed(seed, k0, i, q), wet=wet, moss=.75 if g.random() < .45 else .25, **ST)
    yin, yout = side * (W2 + .10), side * (W2 + WT - .10); si = side
    if d: face(yin, .20, BED - .08, .035, x0, 2.15, "i", -1); face(yin, .20, BED - d - .08, .035, 2.15, x1, "j", -1)
    else: face(yin, .20, BED - .08, .035, x0, x1, "i", -1)
    face(yout, .20, -.10, .035, x0, x1, "o", 1); xs = course(x0, x1, g, .30, .72)
    for q, (u, v) in enumerate(zip(xs[:-1], xs[1:])): h = g.uniform(.10, .17); block(b, (v - u - .008, WT + g.uniform(-.03, .07), h), ((u + v) / 2, side * (W2 + WT / 2) + g.uniform(-.015, .015), .035 + h / 2 - .008), rot("x", g.uniform(-.05, .05)) @ rot("z", g.uniform(-.06, .06)), mats[int(g.integers(4))], key_seed(seed, "c", q), moss=.8 if g.random() < .5 else .3, **dict(ST, r=.040, step=(.08, .07, .05)))
def channel(seed, d, note, extra=None):
    b = PBuf(); g = np.random.default_rng(seed); z = lambda x, y: section(np.asarray(x, float), np.asarray(y, float), d); ys = [(-1.35, -.92), (-.58, .58), (.92, 1.35)]
    for ya, yb in ys: ground(b, 0, 4, ya, yb, .10, z, (GRASS, EARTH, RPEB), (lambda c, n: np.zeros(len(c), int) + 2) if ya > -.9 and yb < .9 else (lambda c, n: np.where(n2(c[:, 0], c[:, 1], 1.4, 9403) > .16, 1, 0)), lambda V, N, *a: vcol(V[:, 0], np.where(V[:, 2] < WAT + .1, .7, .1), .4, .45, .5), skirt=.12)
    for s in (-1, 1): drywall(b, s, d, key_seed(seed, "w", s)); block(b, (4.0, WT - .24, .02 - BED + d + .1), (2., s * (W2 + WT / 2), (.02 + BED - d - .1) / 2), np.eye(3), EARTH, 5 + s, r=.004, step=.2, amp=0., wet=.5)
    scatter(b, 60, key_seed(seed, "p") % 99991, (.1, 3.9, -.42, .42), z, .025, .075, sub=2, wet=.8); P = [(g.uniform(.1, 3.9), s * g.uniform(.94, 1.33)) for s in (-1, 1) for _ in range(46)] + [(g.uniform(.1, 3.9), s * (W2 + g.uniform(.10, .34))) for s in (-1, 1) for _ in range(9)]
    tufts(b, [(x, y, (z_at(z, x, y) if abs(y) > .9 else .06) - .02) for x, y in P], key_seed(seed, "t") % 99991, H=(.08, .26)); [fern(b, (x, s * (W2 + .03), -.10), key_seed(seed, "f", x) % 99991, 8, .22) for x, s in ((.7, 1), (2.9, -1), (3.5, 1))]
    H = [box_hull(a, c, min(s * W2, s * (W2 + WT)), max(s * W2, s * (W2 + WT)), BED - .5, .18) for s in (-1, 1) for a, c in ((0, 2), (2, 4))] + [box_hull(0, 2.2, -W2, W2, BED - .25, BED), box_hull(2.2, 4, -W2, W2, BED - .25 - d, BED - d)] + [box_hull(0, 4, *sorted((s * .92, s * 1.35)), -.3, .02) for s in (-1, 1)]
    if extra: H += extra(b, g)
    wd = WAT - d; return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), ((4, 0, 0), (1, 0, 0), False)], hulls=H, sharp=60., module=(4, 0, 0) if not d else None, water_level=WAT, pivot="upstream end on the channel centre line, z = 0 at field level; flow is +X", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", (4, 0, -d), (1, 0, 0)), ("water_level", (0, 0, WAT), (1, 0, 0))], view=dict(ring=False, az=-128, pitch=24, fill=.92, ground_z=-.35), close=dict(at=(2.2, 0, .1), dist=2.6, pitch=26, az=-40 if d else -120), notes=note)
def straight(seed): return channel(79501, 0., "Field channel 1.0 m wide between low dry stone walls, 4 m long, water 0.37 m deep. Ends are cut flat and carry the same section, so pieces join in a row; grass verges of 0.4 m on both sides. The dressed channel with timber sides is ORRA-1211_SluiceChannel_Straight.")
def gate(b, g):
    K = lambda *k: key_seed(79600, *k); H = []; SK_ = dict(r=.018, step=(.12, .10, .10), amp=.007, chips=.014, moss=.4)
    for s in (-1, 1):
        for k, (z0, z1) in enumerate(((BED - .45, -.35), (-.35, .16), (.16, .62), (.62, .92))): block(b, (.30 - .01 * k, .30 - .01 * k, z1 - z0 - .008), (2.05, s * (W2 + .10), (z0 + z1) / 2), rot("z", .03 * math.sin(k * 3 + s)), LIME, K("p", s, k), **SK_)
        H.append(box_hull(1.90, 2.20, *sorted((s * (W2 - .05), s * (W2 + .25))), BED - .4, .92))
    T_ = dict(r=.007, amp=.002, grime=.6); beam(b, (2.05, -W2 - .30, 1.00), (2.05, W2 + .30, 1.00), .17, .15, TIMBER, K("b"), **T_)
    for i in range(3): beam(b, (2.05, -W2 + .035, BED + LIFT + .17 * i + .085), (2.05, W2 - .035, BED + LIFT + .17 * i + .085), .055, .164, TIMBER, K("g", i), up=Z, wet=.7, **T_)
    for y in (-.26, .26): beam(b, (2.012, y, BED + LIFT + .04), (2.012, y, BED + LIFT + .48), .07, .024, TIMBER, K("v", y), up=X, **T_)
    rod(b, (2.05, 0, BED + LIFT + .43), (2.05, 0, 1.36), .017, IRON, K("r"), 12); lathe(b, [(0, 0), (.060, 0), (.060, .016), (.034, .030), (.030, .062), (0, .062)], (2.05, 0, 1.075), Z, 18, BRASS, K("n")); wheel(b, (2.05, 0, 1.30), Z, .21, K("w"), 5, BRASS, .014, .034); [lathe(b, [(0, 0), (.032, 0), (.032, .006), (.020, .020), (0, .024)], (2.05 - .0, y, 1.075), Z, 10, IRON, K("m", y)) for y in (-.48, .48)]
    for i, (x, y, r) in enumerate(((2.62, -.22, .15), (2.55, .20, .13), (2.95, .05, .11), (3.2, -.28, .13), (2.4, .02, .10))): rock(b, x, y, BED - DROP, r, K("x", i), whole=True, moss=.3, wet=.8, mat=LIME)
    block(b, (.34, 1.02, .14), (2.22, 0, BED - .04), np.eye(3), LIME, K("sill"), wet=.9, **SK_); return H + [box_hull(1.95, 2.15, -W2 - .3, W2 + .3, .92, 1.08), box_hull(2.02, 2.08, -W2, W2, BED + LIFT, BED + LIFT + .51), box_hull(1.84, 2.26, -.21, .21, 1.27, 1.33)]
def drop(seed): return channel(79601, DROP, "Field channel with a sluice between stone posts: timber gate, iron screw rod, brass hand wheel on a timber beam. Behind the gate the channel falls 0.42 m; the next piece stands at (4, 0, -0.42), so bring the field down with it. The gate is part of the mesh and stands 0.15 m open, so the water runs out below it over a stone sill.", gate)
def water_straight(seed): return _wat(0., "ORRA-1211_FieldChannel_DryStone4m")
def _wat(d, title):
    b = Buf(); x = np.linspace(0, 2.03 if d else 4., 41 if d else 81); y = np.linspace(-W2 - .06, W2 + .06, 25); X_, Y_ = np.meshgrid(x, y, indexing="ij"); w = ss(0, .5, X_) * ss(x[-1] + .01, x[-1] - .5, X_); nz = n2(X_, Y_, 2.2, 9501, 2); water(b, X_, Y_, WAT + .006 * nz * w, 0 * X_ + BED, np.stack([X_, Y_], -1), .35, .10 * np.clip(nz, 0, 1) * w, full=.6, keep_all=True)
    if d:
        P = [(2.00, BED + LIFT - .004, .10), (2.07, BED + LIFT - .012, .25), (2.15, BED + .125, .50), (2.25, BED + .105, .70), (2.34, BED + .085, .85), (2.41, BED + .055, 1.), (2.46, BED + .010, 1.), (2.50, WAT - d - .02, 1.)]; sheet_path(b, P, lambda S_, Q: (S_ + .02 * n2(Q * 2, S_, 2., 9502), Q * (W2 - .06)), 41, 9503, steep=.6); x = np.linspace(2.36, 4., 55); X_, Y_ = np.meshgrid(x, y, indexing="ij"); r = X_ - 2.50; bo = np.exp(-np.clip(np.abs(r - .10) / .22, 0, 9) ** 2); st = n2(X_ * .8, Y_ * 2.4, 2.2, 9504, 3); f = np.clip(bo * (.8 + .6 * st) + .75 * np.exp(-np.clip(r, 0, 9) / .7) * ss(.0, .3, st), 0, 1) * ss(4., 3.7, X_); w = ss(4.01, 3.5, X_); nz = n2(X_, Y_, 4., 9505, 2)
        water(b, X_, Y_, WAT - d + w * (.035 * bo * (1 + nz) + .008 * nz), 0 * X_ + BED - d, np.stack([X_, Y_], -1), .45 + .4 * bo, f, full=.6, keep_all=True)
    return wres(b, "same origin as " + title, WAT, [("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", (4, 0, -d), (1, 0, 0))], "Water of the field channel at z = -0.48" + (", the jet below the open gate and the white water at its foot; behind the gate the water stands at z = -0.90." if d else "."), module=None if d else (4, 0, 0), view=dict(az=-35 if d else -150, eye=3.4, refs=False, grnd=False), close=dict(at=(2.0, 0, -.45), dist=2.6, pitch=48, az=-20))
def water_drop(seed): return _wat(DROP, "ORRA-1211_FieldChannel_SluiceDrop")
