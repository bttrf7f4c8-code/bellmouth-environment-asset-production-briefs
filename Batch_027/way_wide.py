"""Wide service-route versions, ORRA-1102 to 1115 and 1119, 1120 (1101 is in Batch_011)."""
from way_base import *
from orra_vault import lining
from way_narrow import rosette_fern

KW = .30                                                                                    # heavy kerb: 0.30 m wide, 0.12 m high like the older kerbs
def rutz(y, c=.74, w=.17): return np.exp(-((np.abs(y) - c) / w) ** 2)

@lean(.75)
def cart_flags(seed):
    b = PBuf(); L, W = 4., 4.; T0, T1 = .56, .92; zf = lambda x, y: 0 * np.asarray(x) - .006 * (np.abs(np.asarray(y)) > T0) * (np.abs(np.asarray(y)) < T1); bedz(b, 0, L, -W / 2, W / 2, lambda x, y: 0 * x, .5, d=.030, skirt=.20)
    for s in (-1, 1): longstones(b, L, *sorted((s * (T0 + .004), s * (T1 - .004))), zf, key_seed(seed, "t", s), .78, 1.25, BASALT, wet=.18, moss=.08, dome=-.005, n=20)
    P = []
    for y0, y1, hs in ((-T0, T0, (.40, .36, .36)), (T1, W / 2, (.38, .36, .34)), (-W / 2, -T1, (.34, .36, .38))):
        k = (y1 - y0) / sum(hs); y = y0
        for i, h in enumerate(hs): P += [(rect(a, c, y, y + h * k), sid) for a, c, _, _, sid in courses(L, [1.], .42, .86, key_seed(seed, "f", y0, i), 0)]; y += h * k
    lay_slabs(b, P, thick=.055, joint=.010, moss=.18, wet=.08, chips=.008, amp=.0024); even(b, .5)
    return res(b, [box_hull(0, L, -W / 2, W / 2, -.22, 0)], clips=tile_clips(0, L), module=(4, 4, 0), tiles=("x",), connections=run_con(L, 0., ("left edge", (2, 2, 0), (0, 1, 0)), ("right edge", (2, -2, 0), (0, -1, 0))), pivot="start of the run on the centre line, z = 0 at the walking surface", view=dict(WV, az=-160, eye=2.3, fill=.70, ground_z=-.05), close=dict(at=(1.6, -.5, 0), dist=1.9, az=-145, pitch=28), notes="Paved service road 4.0 m wide: pale flags with two tracks of long dark granite for cart wheels, 1.48 m apart (middle to middle), worn 6 mm deep. The stones run on from piece to piece, so it repeats every 4 m along X. Kerbs of ORRA-0107 cover the outer 0.16 m.")

@lean(.75)
def tram_crossing(seed):
    b = PBuf(); L, W = 4., 4.; GA = .76; zf = lambda x, y: -.010 * np.exp(-((np.abs(np.asarray(y)) - 1.35) / .3) ** 2) + 0 * np.asarray(x); hx = 1.02; R_ = [s * (GA + .050) / 2 for s in (-1, 1)]; cor = [(y - .042, y + .090) if y < 0 else (y - .090, y + .042) for y in R_]
    for i, y in enumerate(R_): groove_rail(b, [(x, y, 0) for x in np.linspace(0, L, 25)], 1 if y < 0 else -1, key_seed(seed, "r", i))
    lanes = [(-W / 2, cor[0][0]), (cor[0][1], cor[1][0]), (cor[1][1], W / 2)]; wet = lambda x, y: .45 + .35 * math.exp(-((abs(y) - 1.35) / .35) ** 2)
    for k, (y0, y1) in enumerate(lanes):
        bedz(b, 0, L, y0, y1, zf, .25, wet=.6, skirt=.16)
        for x0, x1, n, kk in ((0, L / 2 - hx - .16, 6, 0), (L / 2 + hx + .16, L, 6, 1)): setts(b, x0, x1, n, y0, y1, zf, key_seed(seed, k, kk), .15, .24, wetf=wet, moss=.14)
        lay_slabs(b, [(rect(a, c, y, y + h), key_seed(seed, "w", k, i, j)) for i, (y, h) in enumerate(zip(np.r_[0, np.cumsum(split_len(y1 - y0, .36, .60, np.random.default_rng(key_seed(seed, "wy", k))))][:-1] + y0, split_len(y1 - y0, .36, .60, np.random.default_rng(key_seed(seed, "wy", k))))) for j, (a, c) in enumerate(((L / 2 - hx, L / 2 - hx + 2 * hx * (.56 if i % 2 else .44)), (L / 2 - hx + 2 * hx * (.56 if i % 2 else .44), L / 2 + hx)))], thick=.05, joint=.009, moss=.12, wet=.35, chips=.007, amp=.002, zfn=lambda x, y: zf(x, y))
        for e in (L / 2 - hx - .16, L / 2 + hx): g = PBuf(); longstones(g, y1 - y0, 0, .16, lambda x, y: 0., key_seed(seed, "e", k, e), .30, .55, wet=.3); g = PBuf(); [sett(g, inset_poly(rect(e, e + .16, a, c), .004), 0., LIME, key_seed(seed, "e", k, e, a), n=12, rr=.012, moss=.15, wet=.3, tilt=.004) for a, c in zip(*(lambda q: (q[:-1], q[1:]))(y0 + np.r_[0, np.cumsum(split_len(y1 - y0, .30, .55, np.random.default_rng(key_seed(seed, "q", k, e))))]))]; b.merge(g)
    even(b, .5); return res(b, [box_hull(0, L, -W / 2, W / 2, -.18, 0)], clips=tile_clips(0, L), module=(4, 4, 0), tiles=("x",), connections=run_con(L, 0., ("walk left", (2, 2, 0), (0, 1, 0)), ("walk right", (2, -2, 0), (0, -1, 0))), pivot="start of the run on the centre line of street and track, z = 0 at the street surface and the rail head", view=dict(WV, az=-150, eye=2.4, fill=.70, ground_z=-.05), close=dict(at=(2., -.35, 0), dist=1.8, az=-140, pitch=26), notes="Pedestrian crossing over a tram street: pale flagged strip 2.04 m wide between two stone edges, wet setts before and after, grooved rails flush with the street (gauge 0.76 m). Fits between StreetTrack_InSetts pieces of ORRA-0913 and road tiles 4 m wide; people cross along Y.")

@lean(.75)
def grass_centre_road(seed):
    b = PBuf(); L, W = 4., 3.6; g = np.random.default_rng(seed); yd = -2.10; ditch = lambda Y_: np.exp(-(np.abs(Y_ - yd) / .24) ** 3)
    zf = lambda X_, Y_: (.045 * np.exp(-(Y_ / .34) ** 2) - .038 * rutz(Y_) + .014 * pnoise_xy(X_, Y_, L, 10, 2811, 3, L)) * sstep(1.8, 1.5, np.abs(Y_)) - .34 * ditch(Y_) - .02 * sstep(-1.7, -1.9, Y_) + .012 * pnoise_xy(X_, Y_, L, 8, 2812, 2, L) * (Y_ < -1.6); c = PBuf(); col_ = lambda X_, Y_, Z_: np.stack([np.clip(.55 * rutz(Y_, .74, .12) * np.clip(.4 + pnoise_xy(X_, Y_, L, 5, 2813, 2, L), 0, 1) + .50 * np.exp(-(np.abs(Y_ - yd) / .13) ** 3), 0, 1), np.clip(.8 * np.exp(-(Y_ / .30) ** 2) + .7 * sstep(1.35, 1.75, np.abs(Y_)), 0, 1), .2 + .2 * ditch(Y_), .5 + 0 * X_], -1)
    field(c, -2, 2, -1.70, W / 2, .085, zf, core.GRAVEL, col_, skirt=.16); field(c, -2, 2, -2.55, -1.70, .085, zf, core.EARTH, col_, skirt=.16); scatter_pebbles(c, 360, L, 3.3, zf, key_seed(seed, "p"), .008, .034, dens=lambda x, y: .15 + .85 * (1 - math.exp(-((abs(y) - .74) / .20) ** 2)) * (abs(y) > .34), moss=.15)
    P = [(g.uniform(-1.97, 1.97), g.normal(0, .15)) for _ in range(62)] + [(g.uniform(-1.97, 1.97), g.uniform(1.52, 1.78)) for _ in range(26)] + [(g.uniform(-1.97, 1.97), yd + g.choice([-1, 1]) * g.uniform(.20, .42)) for _ in range(48)]; tufts(c, [(x, y, float(zf(np.array([x]), np.array([y]))[0]) - .006) for x, y in P], seed, (.06, .22), n=(9, 15), R=.055)
    for k in range(9): x, y = g.uniform(-1.9, 1.9), yd + g.uniform(-.06, .06); blob(c, (x, y, -.33), (g.uniform(.06, .11), g.uniform(.05, .09), g.uniform(.03, .06)), LIME, key_seed(seed, "d", k), 3, amp=.14, facet=.26, wet=.7, moss=.4)
    b.merge(c.xform(np.eye(3), (2, 0, 0)))
    return res(b, [box_hull(0, L, -1.72, W / 2, -.16, .006), box_hull(0, L, -2.55, -1.72, -.5, -.30)], clips=tile_clips(0, L), module=(4, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at the road edges", view=dict(WV, az=-155, eye=2.3, fill=.74, ground_z=-.52), close=dict(at=(2, -1.5, 0), dist=2.2, az=-140, pitch=24), notes="Service road of rolled gravel 3.6 m wide with a strip of grass in the middle, two wheel ruts and an open ditch on the -Y side (0.36 m deep, middle at y = -2.10). The grass has wind data. Repeats every 4 m.")

@lean(.75)
def rut_track(seed):
    b = PBuf(); L, W, S_ = 4., 3., .06; g = np.random.default_rng(seed); zf = lambda X_, Y_: (.040 * np.exp(-(Y_ / .40) ** 2) - .075 * rutz(Y_, .72, .15) + .030 * rutz(Y_, 1.05, .12) + .022 * pnoise_xy(X_, Y_, L, 9, 2821, 3, L)) * sstep(1.5, 1.2, np.abs(Y_)); c = PBuf()
    field(c, -2, 2, -W / 2, W / 2, .080, zf, core.EARTH, lambda X_, Y_, Z_: np.stack([np.clip(.85 * rutz(Y_, .72, .12) * np.clip(.35 + 1.3 * pnoise_xy(X_, Y_, L, 5, 2822, 2, L), 0, 1), 0, 1), np.clip(.55 * np.exp(-(Y_ / .28) ** 2) + .8 * sstep(1.15, 1.45, np.abs(Y_)), 0, 1), .25 + 0 * X_, .5 + 0 * X_], -1), skirt=.14); scatter_pebbles(c, 170, L, W, zf, key_seed(seed, "p"), .008, .045, dens=lambda x, y: .2 + .8 * (abs(y) < 1.2), moss=.2)
    for x, y0, y1 in ((-1.0, -1.45, 1.40), (1.0, -1.42, 1.45)):                             # two logs side by side with a gutter between them, set at an angle
        dx = .42
        for o, r in ((-.095, .062), (.095, .058)): bar(c, (x + o - dx, y0, .012 - r * .75), (x + o + dx, y1, .012 - r * .75), r, key_seed(seed, x, o), TIMBER, 11, .010, .06, moss=.25)
        [bar(c, (x + s * .175 - dx + 2 * dx * f, y0 + (y1 - y0) * f, -.30), (x + s * .175 - dx + 2 * dx * f, y0 + (y1 - y0) * f, .035), .022, key_seed(seed, x, s, f), TIMBER, 7, .003) for s in (-1, 1) for f in (.08, .92)]
    P = [(g.uniform(-1.97, 1.97), g.choice([-1, 1]) * g.uniform(1.22, 1.46)) for _ in range(52)] + [(g.uniform(-1.97, 1.97), g.normal(0, .12)) for _ in range(20)]; tufts(c, [(x, y, float(zf(np.array([x]), np.array([y]))[0]) - .006) for x, y in P if min(abs(x + 1 - .42 * y / 1.4), abs(x - 1 - .42 * y / 1.4)) > .22], seed, (.07, .26), n=(9, 15), R=.055); b.merge(c.xform(np.eye(3), (2, 0, 0)))
    return res(b, [box_hull(0, L, -W / 2, W / 2, -.18, -.012)], clips=tile_clips(0, L), module=(4, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at both side edges", view=dict(WV, az=-155, eye=2.3, fill=.74, ground_z=-.20), close=dict(at=(1, -.6, 0), dist=2.0, az=-140, pitch=26), notes="Farm track of packed earth, 3.0 m wide, with deep cart ruts and two slanting log gutters that lead rain water off the track (towards -Y at the lower end). Made for slopes: turn it about its start edge by up to 8 degrees.")

@lean(.75)
def cart_steps(seed):
    b = PBuf(); g = np.random.default_rng(seed); n, T, H, W = 6, .62, .125, 3.2; rw = .36; ry = .74; sl = H / T; pads = []; xs_ = [i * T for i in range(n + 1)]
    lanes = [(-W / 2, -ry - rw / 2), (-ry + rw / 2, ry - rw / 2), (ry + rw / 2, W / 2)]
    for i in range(n):
        for k, (y0, y1) in enumerate(lanes):
            y = y0
            for j, w in enumerate(split_len(y1 - y0, .46, .80, g) if y1 - y0 > .9 else [y1 - y0]): block(b, (w - .010, .34, H + .06), (i * T + .17 + g.uniform(-.004, .004), y + w / 2, (i + 1) * H - (H + .06) / 2 + g.uniform(-.003, .003)), rot("z", math.pi / 2), LIME, key_seed(seed, i, k, j), r=.020, step=.07, amp=.006, freq=6, chips=.016, moss=.4, wet=.2, grime=.6); y += w; pads += [(i * T + .34 + g.uniform(-.01, .03), y - g.uniform(0, w), (i + 1) * H - .004) for _ in range(2)]
            setts(b, i * T + .345, (i + 1) * T, 2, y0 + .002, y1 - .002, lambda x, y, z=(i + 1) * H: z - .004, key_seed(seed, "p", i, k), .15, .23, wetf=lambda x, y: .2, moss=.35)
        for s in (-1, 1):
            q0, q1 = A([i * T, s * ry, i * H + .012]), A([(i + 1) * T, s * ry, (i + 1) * H + .012]); u = unit(np.cross(q1 - q0, Y)); u = u if u[2] > 0 else -u; e = unit(q1 - q0) * .003; beam(b, q0 + e - u * .09, q1 - e - u * .09, rw - .012, .18, BASALT, key_seed(seed, "r", i, s), up=u, r=.014, step=.10, amp=.003, chips=.010, moss=.12, wet=.2, grime=.5)
    prism(b, ccw([(.03, -.25), (n * T, -.25), (n * T, n * H - .10), (.0 + .03, -.02)]), frame((0, -W / 2 + .03, 0), (0, -1, 0)), W - .06, GRIT, 4, grime=.8); moss_pads(b, pads, seed, .016, .055); [side_face(b, n * T, W / 2 + .19, q, lambda x: x * sl - .15, key_seed(seed, "sf", q)) for q in (-1, 1)]
    for s in (-1, 1):
        x = -.05
        for k, l in enumerate(split_len(n * T + .10, .55, .95, np.random.default_rng(key_seed(seed, "c", s)))): block(b, (l - .010, .22, .46), (x + l / 2, s * (W / 2 + .115), (x + l / 2) * sl + .02), rot("y", -math.atan(sl)), LIME, key_seed(seed, "ck", s, k), r=.022, step=.08, amp=.006, chips=.016, moss=.45, wet=.15, grime=.6); x += l
    even(b, .7); weather(b, .3, .4, .3, seed); L = n * T
    return res(b, [[(x, y, z) for y in (-W / 2, W / 2) for x, z in ((-T * .2, 0), (0, .02), (L, n * H + .01), (L, -.25), (-T * .2, -.05))]] + [[(x, s * w, z) for w in (W / 2, W / 2 + .23) for x, z in ((-.05, .22), (L + .05, n * H + .26), (L + .05, -.2), (-.05, -.2))] for s in (-1, 1)], module=(round(L, 3), 0, round(n * H, 3)), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(L, 3), 0, round(n * H, 3)), (1, 0, 0))], pivot="foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-155, eye=2.1, fill=.76, ground_z=-.02), close=dict(at=(1.4, -.7, .3), dist=2.2, az=-150, pitch=22), notes="Stepped street for people and hand carts, 3.2 m wide: 6 low steps of 0.125 m with 0.62 m paved treads, two dark granite ramps for the wheels 1.48 m apart. Slope 11.4 degrees. Chain by placing the next pivot at `top`. Collision is one ramp.")

def _kerb(b, L, seed, lo=.70, hi=1.10, iron=True):
    x = 0.
    for k, l in enumerate(split_len(L, lo, hi, np.random.default_rng(seed))): block(b, (l - .008, KW, .34), (x + l / 2, -KW / 2, .12 - .17), mat=LIME, seed=key_seed(seed, k), r=.020, step=(.09, .06, .07), amp=.0035, freq=7, chips=.014, moss=.20, grime=.55, wet=.1); x += l
    if iron:
        P = [(x, -KW - .003, .078) for x in np.linspace(.004, L - .004, 13)]; sweep(b, P, Z, -Y, .072, .012, IRON, key_seed(seed, "i"), 8, 6., .7); sweep(b, [(x, -KW + .030, .1225) for x in np.linspace(.004, L - .004, 13)], Y, Z, .072, .010, IRON, key_seed(seed, "j"), 8, 6., .7); [bolt(b, (x, -KW + .036, .127), (0, 0, 1), .011, k) for k, x in enumerate(np.arange(.18, L, .36))]
    return b
@lean(.8)
def heavy_kerb(seed, R=0., a=math.pi / 8):
    L = R * a if R else 2.; b = _kerb(PBuf(), L, seed); f = bent(R) if R else (lambda V: A(V, float)); b = b if not R else PBuf().merge(b.deform(f)); weather(b, .3, .25, .2, seed); n = 4
    e = f(A([(L, 0, 0)]))[0]; dr = (math.cos(a), math.sin(a), 0) if R else (1, 0, 0); hulls = [[tuple(v) for v in f(A([(x, y, z) for x in (L * i / n, L * (i + 1) / n) for y in (-KW, 0) for z in (-.22, .125)]))] for i in range(n)]
    return res(b, hulls, module=None if R else (2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4)), tuple(np.round(dr, 4)))], pivot="start of the run, back edge on y = 0, tangent along +X, z = 0 at the road", view=dict(WV, az=-118, eye=1.5, fill=.84), close=dict(at=(.7, -.2, .1), dist=1.3, az=-120, pitch=24), notes=("Arc of 22.5 degrees with a back edge radius of 6.0 m, pavement inside the bend; four pieces make a quarter circle. " if R else "Straight 2 m. ") + "Heavy kerb for service roads and quays: stones 0.30 m wide, 0.12 m high, the road edge shod with a riveted iron angle against wheels.")

@lean(.8)
def bollard_corner(seed):
    R = 2.; a = math.pi / 2; L = R * a; b = PBuf().merge(_kerb(PBuf(), L, seed, .50, .80).deform(bent(R))); P = []; w = lambda th, r: r * (1 + .02 * np.sin(3 * th + 1) + .012 * np.sin(5 * th))
    for k, t in enumerate((.12, .5, .88)):
        q = bent(R)(A([(L * t, .30, 0)]))[0]; P.append(q); lathe(b, [(0, .02), (.170, .02), (.172, .16), (.150, .22), (.128, .60), (.142, .68), (.150, .72), (.138, .80), (.090, .865), (.040, .885), (0, .888)], (q[0], q[1], .10), Z, 26, LIME, key_seed(seed, k), closed=False, rfn=w, moss=.2, grime=.5); lathe(b, [(.124, .53), (.144, .53), (.144, .585), (.124, .585)], (q[0], q[1], .10), Z, 28, IRON, seed, closed=True, grime=.7)
    for k in range(2):
        p, q = P[k], P[k + 1]; d = unit(q - p); c0, c1 = p + d * .150 + Z * .655, q - d * .150 + Z * .655; [loop(b, c + d * (.018 if i == 0 else -.018), .024, .0065, np.cross(Z, d), IRON, seed, 18, 7) for i, c in enumerate((c0, c1))]; t = np.linspace(0, 1, 15); a0, a1 = c0 + d * .040 - Z * .012, c1 - d * .040 - Z * .012; G = a0 + (a1 - a0) * t[:, None] - Z * (.17 * (1 - (2 * t - 1) ** 2))[:, None]; chain(b, [tuple(x) for x in G], .0085, key_seed(seed, "ch", k))
    n = 6; y0, y1 = 0., .62; polys = [(ccw(bent(R)(A([(x, y, 0.) for x, y in ((L * i / n, ya), (L * (i + .5) / n, ya), (L * (i + 1) / n, ya), (L * (i + 1) / n, yb), (L * (i + .5) / n, yb), (L * i / n, yb))]))[:, :2]), key_seed(seed, "f", i, j)) for i in range(n) for j, (ya, yb) in enumerate(((0., .31), (.31, .62)))]; lay_slabs(b, polys, z=.12, thick=.055, joint=.010, moss=.2, chips=.007, amp=.002); G = A([[bent(R)(A([(L * u, v, .075)]))[0] for v in (.01, .30, .61)] for u in np.linspace(.002, .998, 13)]); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn[2] > 0 else G[:, ::-1], .16, GRIT, 3, grime=.8); weather(b, .3, .25, .2, seed)
    f = bent(R); hulls = [[tuple(v) for v in f(A([(x, y, z) for x in (L * i / 6, L * (i + 1) / 6) for y in (-KW, .62) for z in (-.22, .12)]))] for i in range(6)] + [disc_hull(.17, .12, .98, 8, tuple(q[:2])) for q in P]
    return res(b, hulls, connections=[("kerb start", (0, 0, 0), (-1, 0, 0)), ("kerb end", (2, 2, 0), (0, 1, 0))], pivot="start of the arc, back edge of the kerb on y = 0, tangent along +X, z = 0 at the road", view=dict(WV, az=-62, eye=1.8, fill=.86), close=dict(at=(1.5, .5, .5), dist=1.7, az=-60, pitch=14), notes="Street corner of a service road: quarter circle of the heavy kerb (back edge radius 2.0 m), two rings of flags and three stone bollards with chains that keep carts off the pavement. Ends continue with HeavyKerb_Straight2m.")

@lean(.75)
def cart_entry(seed):
    b = PBuf(); L, D, x0, x1 = 4.4, 1.10, .85, 3.55; g = np.random.default_rng(seed); top = lambda x: float(np.clip((abs(x - L / 2) - (x1 - x0) / 2) / .45, 0, 1)); zf = lambda x, y: .12 * top(x) + (1 - top(x)) * (.022 + (.12 - .022) * np.clip(y / D, 0, 1))
    zv = lambda X_, Y_: np.vectorize(zf)(X_, Y_); field(b, .0, L, .0, D, .22, lambda X_, Y_: zv(X_, Y_) - .016, JOINT, lambda X_, Y_, Z_: np.stack([.1 + 0 * X_, .35 + 0 * X_, .35 + 0 * X_, .5 + 0 * X_], -1), skirt=.24); setts(b, .0, L, 32, .0, D, zf, seed, .15, .24, moss=.12)
    q = [0.] + list(np.cumsum(split_len(L, .52, .86, np.random.default_rng(key_seed(seed, "k")))))
    for k, (a, c) in enumerate(zip(q[:-1], q[1:])): t = PBuf(); block(t, (c - a - .008, .16, .30), ((a + c) / 2, -.08, -.03), mat=LIME, seed=key_seed(seed, "kb", k), r=.016, step=(.06, .05, .05), amp=.0035, chips=.012, moss=.2, wet=.12); b.merge(t.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (np.array([zf(x, 0.) for x in V[:, 0]]) - .12) * np.clip((V[:, 2] + .18) / .30, 0, 1)]))
    for s, x in ((-1, .28), (1, L - .28)): t = PBuf(); w = lambda th, r: r * (1 + .035 * np.sin(3 * th + 1) + .02 * np.sin(5 * th)); lathe(t, [(0, -.20), (.180, -.20), (.182, .04), (.160, .18), (.128, .42), (.100, .52), (.055, .57), (0, .582)], n=24, mat=LIME, seed=key_seed(seed, "g", s), closed=False, rfn=w, moss=.3, grime=.5); b.merge(t.xform(rot("y", s * .05), (x, .24, .12)))
    even(b, .5); weather(b, .3, .25, .2, seed)
    return res(b, [box_hull(0, .45, -.16, D, -.2, .12), box_hull(L - .45, L, -.16, D, -.2, .12), [(x, y, z) for x in (x0, x1) for y, zt in ((-.16, .018), (0, .022), (D, .12)) for z in (-.2, zt)]] + [[(xa, y, z) for y, zt in ((-.16, .018), (D, .12)) for z in (-.2, zt)] + [(xb, y, z) for y in (-.16, D) for z in (-.2, .12)] for xa, xb in ((x0, .45), (x1, L - .45))] + [disc_hull(.17, .1, .70, 8, (x, .24)) for x in (.28, L - .28)], module=(L, 0, 0), connections=[("kerb start", (0, 0, 0), (-1, 0, 0)), ("kerb end", (L, 0, 0), (1, 0, 0)), ("yard", (L / 2, D, .12), (0, 1, 0)), ("road", (L / 2, -.16, 0), (0, -1, 0))], pivot="kerb line: back edge of the kerb on y = 0, start of the piece at x = 0, z = 0 at the road", view=dict(WV, az=-118, eye=1.9, fill=.80), close=dict(at=(.8, .2, .1), dist=1.8, az=-125, pitch=22), notes="Entrance for carts across a pavement: 2.7 m wide sett ramp with slanting flanks, lowered kerb with a 22 mm lip, two guard stones. It takes 4.4 x 1.1 m out of the pavement; kerb profile 0.16 x 0.12 m like ORRA-0107.")

@lean(.8)
def deep_channel(seed, cover=True):
    b = PBuf(); L, hi, t, D = 2., .25, .16, .46; g = np.random.default_rng(seed)
    for s in (-1, 1): longstones(b, L, *sorted((s * hi, s * (hi + t))), lambda x, y: 0., key_seed(seed, "e", s), .55, .95, moss=.25, wet=.15, dome=-.001, depth=.10); wall_face(b, frame((0, s * hi, 0), (0, -s, 0)), courses(L, [.17, .15, .14], .34, .62, key_seed(seed, "w", s), 0, -D, True, 0 if s > 0 else -L), depth=.14, moss=.5, wet=.6, joint=.012); block(b, (L - .001, t - .05, D - .05), (L / 2, s * (hi + t / 2 + .015), -D / 2 - .03), mat=GRIT, seed=2, r=.004, step=.5, amp=0., grime=.9)
    longstones(b, L, -hi - .05, hi + .05, lambda x, y: -D + .012, key_seed(seed, "f"), .50, .85, moss=.35, wet=.95, dome=-.010); block(b, (L - .001, 2 * hi + 2 * t - .04, .08), (L / 2, 0, -D - .055), mat=GRIT, seed=2, r=.004, step=.5, amp=0., grime=.9)
    if cover:
        e = np.linspace(0, L, 6)
        for k, (a, c) in enumerate(zip(e[:-1], e[1:])): p = inset_poly(rect(a, c, -hi - .085, hi + .085), .006); sg = PBuf(); core.stone(sg, p, core.GROUND, 0, .085, LIME, key_seed(seed, "c", k), .05, rr=.014, dome=-.002, amp=.003, freq=7, corner=.014, tilt=.006, chips=.008, back=True, moss=.2, wet=.1); b.merge(sg.xform(np.eye(3), (0, 0, .083 + g.uniform(-.003, .003)))); [loop(b, ((a + c) / 2 + 0, y, .086), .030, .006, Y, IRON, seed, 18, 6, squash=1.) if k == 2 else None for y in (-.16, .16)]
    even(b, .5); weather(b, .25, .3, .1, seed)
    return res(b, [box_hull(0, L, *sorted((s * hi, s * (hi + t))), -D - .1, 0) for s in (-1, 1)] + [box_hull(0, L, -hi, hi, -D - .1, -D + .01)] + ([box_hull(0, L, -hi - .08, hi + .08, 0, .085)] if cover else []), clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L) + [("water", (L / 2, 0, -D + .13), (0, 0, 1))], pivot="start of the run on the centre line, z = 0 at the street", view=dict(WV, az=-140, eye=1.7, fill=.86, ground_z=-.001, ground=False), close=dict(at=(1, 0, 0), dist=1.5, az=-140, pitch=30),
        notes="Deep street channel for a service road: 0.50 m wide and 0.45 m deep between long edge stones. " + ("Closed with five stone covers 85 mm thick, the middle one with two lifting rings; carts can cross. " if cover else "Open version; put a water surface at the point `water`. ") + "Cut the street at 0.82 m width. Open and covered pieces follow each other in any order.")

@lean(.9)
def twin_grate(seed):
    b = PBuf(); hx, hy, sx, sy, D = .62, .31, .82, .47, .55; g = np.random.default_rng(seed)
    for y in (-1, 1): sett(b, inset_poly(rect(-sx, 0, *sorted((y * hy, y * sy))), .003), 0, LIME, key_seed(seed, "a", y), n=22, rr=.012, tilt=.002, depth=.12, wet=.3, moss=.2); sett(b, inset_poly(rect(0, sx, *sorted((y * hy, y * sy))), .003), 0, LIME, key_seed(seed, "b", y), n=22, rr=.012, tilt=.002, depth=.12, wet=.3, moss=.2)
    for x in (-1, 1): sett(b, inset_poly(rect(*sorted((x * hx, x * sx)), -hy, hy), .003), 0, LIME, key_seed(seed, "c", x), n=20, rr=.012, tilt=.002, depth=.12, wet=.3, moss=.2)
    for x in (-1, 0, 1): beam(b, (x * (hx - .02), -hy + .003, -.028), (x * (hx - .02), hy - .003, -.028), .036, .052, IRON, seed + x, up=Z, **IK)
    for y in (-1, 1): beam(b, (-hx + .003, y * (hy - .02), -.028), (hx - .003, y * (hy - .02), -.028), .034, .052, IRON, seed + y, up=Z, **IK)
    for k, xc in enumerate((-.300, .300)):
        for y in (-1, 1): beam(b, (xc - .275, y * .262, -.022), (xc + .275, y * .262, -.022), .030, .036, IRON, key_seed(seed, k, y), up=Z, **IK)
        for x in (-1, 1): beam(b, (xc + x * .260, -.245, -.022), (xc + x * .260, .245, -.022), .030, .036, IRON, key_seed(seed, k, x, "x"), up=Z, **IK)
        for i in range(7): x = xc - .213 + i * .071; t = np.linspace(-.250, .250, 17); flat(b, np.stack([x + .014 * np.sin(t * 2 * np.pi / .25), t, 0 * t - .021], 1), .034, .013, key_seed(seed, k, i), Z, IRON, 17)
        beam(b, (xc - .25, 0, -.030), (xc + .25, 0, -.030), .022, .026, IRON, key_seed(seed, k, "m"), up=Z, **IK); s = -1 if k == 0 else 1; [lathe(b, [(0, -.045), (.011, -.045), (.011, .045), (0, .045)], (xc + s * .286, y, -.012), Y, 12, IRON, seed, closed=False) for y in (-.16, .16)]; loop(b, (xc - s * .235, 0, .001), .024, .0055, X, IRON, seed, 18, 6)
    for s, ax in ((1, 0), (-1, 0), (1, 1), (-1, 1)):
        O, n_, w = ((s * hx, 0, 0), (-s, 0, 0), hy) if ax == 0 else ((0, s * hy, 0), (0, -s, 0), hx); prism(b, rect(-w - .02, w + .02, -D, -.06), frame(O, n_), .08, GRIT, key_seed(seed, "p", s, ax), wet=.8, grime=1.)
    prism(b, rect(-hx - .02, hx + .02, -hy - .02, hy + .02), ((0, 0, -D + .06), np.eye(3)), .10, GRIT, 5, wet=1., grime=1.); lathe(b, [(0, 0), (.105, 0), (.112, .010), (.128, .26), (.134, .27), (.128, .272), (.108, .02), (0, .018)], (.28, 0, -D + .06), Z, 26, IRON, seed, closed=False, grime=.9); weather(b, .4, .25, .1, seed)
    return res(b, [box_hull(-sx, sx, -sy, sy, -D, 0)], connections=[("water in", (0, 0, 0), (0, 0, 1)), ("outlet", (sx, 0, -.35), (1, 0, 0))], pivot="centre of the frame, z = 0 at the street", view=dict(WV, az=-125, eye=1.3, fill=1.0, ground_z=-.001, ground=False), close=dict(at=(.0, 0, 0), dist=1.2, az=-120, pitch=38), notes="Large street drain: two hinged cast grates with wavy bars and lifting rings in a stone surround of 1.64 x 0.94 m, pit 0.5 m deep with a silt bucket. The grates are part of the mesh and do not open. Cut the street to the outer size.")

@lean(.8)
def pier_wall(seed):
    b = PBuf(); L = 3.; pw = .46; g = np.random.default_rng(seed)
    x = pw; T = .34; H = .44; wall_face(b, frame((0, -T / 2, 0), (0, -1, 0)), [(max(a, pw - .01), c, z0, z1, i) for a, c, z0, z1, i in courses(L - pw, [.20, .18, .16], .30, .58, key_seed(seed, "f"), 0, -.10, False, pw)], depth=.15, moss=.35); wall_face(b, frame((0, T / 2, 0), (0, 1, 0)), courses(L - pw, [.20, .18, .16], .30, .58, key_seed(seed, "b"), 0, -.10, False, -L), depth=.15, moss=.35); block(b, (L - pw + .02, T - .10, .53), (pw + (L - pw) / 2 - .01, 0, .165), mat=GRIT, seed=2, r=.004, step=.5, amp=0., grime=.8)
    for a, c, _, _, sid in courses(L - pw, [1.], .62, .98, key_seed(seed, "c"), 0, 0, False, pw): block(b, (c - a - .008, T + .10, .10), ((a + c) / 2, g.uniform(-.004, .004), H + .05), mat=LIME, seed=sid, r=.020, step=.08, amp=.005, chips=.014, moss=.45)
    z = -.12
    for j, h in enumerate((.30, .26, .28, .24)): block(b, (pw - .006 - (.0 if j else -.05), pw - .006 - (.0 if j else -.05), h - .006), (pw / 2, 0, z + h / 2), rot("z", math.pi / 2 * j), LIME, key_seed(seed, "p", j), r=.020, step=.075, amp=.005, chips=.016, moss=.3, wet=.1); z += h
    block(b, (pw + .14, pw + .14, .10), (pw / 2, 0, z + .05), mat=LIME, seed=key_seed(seed, "cap"), r=.022, step=.08, amp=.004, chips=.014, moss=.4); lathe(b, [(0, 0), (.17, 0), (.165, .02), (.095, .045), (.085, .06), (.120, .10), (.142, .16), (.142, .20), (.120, .26), (.075, .305), (.02, .318), (0, .318)], (pw / 2, 0, z + .098), Z, 28, LIME, seed, closed=False, moss=.3, grime=.5, rfn=lambda th, r: r * (1 + .012 * np.sin(3 * th)))
    zr = (.70, .90)
    for z_ in zr: tube(b, [(pw - .03, 0, z_), (L + .03, 0, z_)], .026, GIRON, 14, seed); [lathe(b, [(0, -.012), (.052, -.012), (.052, 0), (.036, .012), (.030, .03), (0, .03)], (x_, 0, z_), X * s, 18, GIRON, seed, closed=False) for x_, s in ((pw + .008, 1), (L - .008, -1))]
    for x_ in (pw + (L - pw) / 3, pw + 2 * (L - pw) / 3):
        lathe(b, [(0, 0), (.055, 0), (.055, .012), (.030, .03), (.024, .06), (.022, zr[1] - H - .10), (0, zr[1] - H - .10)], (x_, 0, H + .098), Z, 18, GIRON, seed, closed=False); [lathe(b, [(0, -.044), (.026, -.038), (.044, -.014), (.044, .014), (.026, .038), (0, .044)], (x_, 0, z_), Z, 18, GIRON, seed, closed=False) for z_ in zr]
    ground_wet(b, .1); weather(b, .3, .35, .3, seed)
    return res(b, [box_hull(-.02, pw + .02, -pw / 2 - .02, pw / 2 + .02, -.12, 1.40), box_hull(pw, L, -.22, .22, -.12, .55), box_hull(pw, L, -.04, .04, .55, .94)], module=(3, 0, 0), connections=run_con(L), pivot="start of the run on the middle line of the wall, z = 0 at grade; the pier stands at the start", view=dict(WV, az=-118, eye=1.5, fill=.84), close=dict(at=(.6, 0, .8), dist=1.6, az=-128, pitch=8), notes="Low wall along a promenade or terrace: stone pier with a ball on top every 3 m, plinth wall 0.54 m high, two green iron pipe rails with ball joints. Close the end of a run with one more pier (the next piece cut short) or a house wall.")

@lean(.75)
def arch_wall(seed):
    b = PBuf(); L, H, T = 4., 4.2, .9; Rr = 1.38; cx = 2.; sp = 1.75; z0 = -.25; hs = [.30, .28, .29, .27, .28, .26, .27, .25, .26, .24, .25, .24, .23, .23, .24]; hs = [h * ((sp - z0) / sum(hs[:6]) if i < 6 else (H - sp) / sum(hs[6:])) for i, h in enumerate(hs)]; tc = tangent_clip(cx, sp, Rr + .17); rec = .42; g = np.random.default_rng(seed)
    def clip(p):
        c = poly_centroid(p); d = min((c[0] - cx) % L, (cx - c[0]) % L)
        if c[1] < sp:
            if d < Rr - .02 and np.all(np.abs(p[:, 0] - cx) < Rr + .02): return None
            return clip_poly(p, (1, 0), cx - Rr) if c[0] < cx else clip_poly(p, (-1, 0), -(cx + Rr))
        return tc(p) if np.hypot(c[0] - cx, c[1] - sp) < Rr + .9 else p
    st = courses(L, hs, .36, .74, key_seed(seed, "f"), 0, z0); st = [q for q in st] ; wall_face(b, frame((0, 0, 0), (0, -1, 0)), st, depth=.28, clip=clip, moss=.35, rr=.020, dome=.014, min_area=.010, spacing=.045); arch_ring(b, frame((0, 0, 0), (0, -1, 0)), cx, sp, Rr, Rr + .34, 0, math.pi, 19, .34, key_seed(seed, "a"), moss=.2)
    lining(b, cx, sp, Rr, 0, math.pi, .315, rec + .02, key_seed(seed, "v"), 17, shift=0., front=(-.021, None, .34), moss=.25, wet=.2)
    for s in (-1, 1): wall_face(b, frame((cx + s * Rr, 0, 0), (-s, 0, 0)), courses(rec - .10, hs[:6], .26, .5, key_seed(seed, "j", s), 0, z0, False, .12 if s < 0 else -(rec + .02)), depth=.2, moss=.35, wet=.25, clip=lambda p: clip_poly(p, (0, 1), sp + .02))
    wall_face(b, frame((0, rec, 0), (0, -1, 0)), courses(2 * Rr + .1, [h * .9 for h in hs[:13]], .28, .56, key_seed(seed, "r"), 0, z0, False, cx - Rr - .05), depth=.2, moss=.55, wet=.35, spacing=.05, clip=lambda p: p if np.hypot(max(0., abs(poly_centroid(p)[0] - cx)), max(0., poly_centroid(p)[1] - sp)) < Rr + .25 else None)
    prism(b, rect(.001, L - .001, z0, H - .02), frame((0, rec + .16, 0), (0, -1, 0)), T - rec - .16, GRIT, 3, grime=.9)
    for x0, x1 in ((.001, cx - Rr - .02), (cx + Rr + .02, L - .001)): prism(b, rect(x0, x1, z0, sp + .3), frame((0, .10, 0), (0, -1, 0)), rec, GRIT, 4, grime=.9)
    n = 15; t = np.linspace(0, math.pi, n + 1)
    for t0, t1 in zip(t[:-1], t[1:]): q = [(cx + (Rr + .10) * math.cos(v), sp + (Rr + .10) * math.sin(v)) for v in (t0, t1)]; prism(b, ccw([q[0], (q[0][0], H + .010), (q[1][0], H + .010), q[1]]), frame((0, .10, 0), (0, -1, 0)), rec, GRIT, 5, grime=.9)
    for x0, x1 in ((.001, cx - Rr - .09), (cx + Rr + .09, L - .001)): prism(b, rect(x0, x1, sp + .28, H + .010), frame((0, .10, 0), (0, -1, 0)), rec, GRIT, 5, grime=.9)
    longs = courses(L, [1.], .60, 1.0, key_seed(seed, "cop"), 0, 0); [block(b, (c - a - .008, .62, .14), ((a + c) / 2, .20, H + .07), mat=LIME, seed=sid, r=.022, step=.09, amp=.005, chips=.016, moss=.5) for a, c, _, _, sid in longs]; [block(b, (c - a - .006, .126, .12), ((a + c) / 2, -.077, H - .42), mat=LIME, seed=sid + 1, r=.018, step=.09, amp=.004, chips=.012, moss=.4) for a, c, _, _, sid in courses(L, [1.], .55, .9, key_seed(seed, "str"), 0, 0)]
    block(b, (2.1, .42, .10), (cx, .20, .46), mat=LIME, seed=key_seed(seed, "seat"), r=.02, step=.09, amp=.004, chips=.014, moss=.25); [block(b, (.24, .34, .42), (cx + s * .78, .22, .20), mat=LIME, seed=key_seed(seed, "sb", s), r=.02, step=.08, amp=.005, chips=.014, moss=.4, wet=.2) for s in (-1, 1)]
    ground_wet(b, .5, .45); weather(b, .3, .45, .35, seed); r = np.random.default_rng(key_seed(seed, "iv"))
    for k in range(13):                                                                     # creepers over the coping
        x = r.uniform(.15, 3.85); ln = r.uniform(.5, 1.7) * (1 if abs(x - 1.0) < .8 else .65); q = path(k, [(x, .30, H + .13), (x + r.normal(0, .05), .02, H + .19), (x + r.normal(0, .08), -.19, H + .02), (x + r.normal(0, .12), -.13, H - ln * .5), (x + r.normal(0, .18), -.08, H - ln)], .02, 16); limb(b, q, np.linspace(.0050, .0015, len(q)), BARK_OAK, k, seg=5); m = np.repeat(np.arange(2, len(q)), 5); sprigs(b, q[m] + r.normal(0, .035, (len(m), 3)) * [1, .5, 1], nrm_rows(np.c_[r.normal(0, 1, len(m)), -np.abs(r.normal(.5, .3, len(m))), r.normal(-.2, .5, len(m))]), 4, .07, .060, .046, ["creeper", "ivy"], key_seed(seed, "sp", k), upk=.4)
    return res(b, [box_hull(0, cx - Rr, 0, T, z0, H + .13), box_hull(cx + Rr, L, 0, T, z0, H + .13), box_hull(cx - Rr, cx + Rr, rec, T, z0, H + .13), box_hull(cx - Rr, cx + Rr, 0, T, sp + Rr, H + .13), box_hull(cx - 1.05, cx + 1.05, 0, rec, 0, .51)] + [[(cx + s * Rr * q, y, z) for y in (0, rec) for q, z in ((1, sp), (math.cos(.8), sp + Rr * math.sin(.8)), (1, sp + Rr), (.0, sp + Rr))] for s in (-1, 1)], clips=tile_clips(0, L, cap=True), module=(4, 0, 0), tiles=("x",), connections=run_con(L, 0., ("upper terrace", (2, .5, H + .14), (0, 1, 0))), pivot="start of the run, front face on y = 0, z = 0 at the lower terrace; upper terrace on +Y at z = 4.34", view=dict(WV, az=-112, eye=1.8, fill=.84), close=dict(at=(2., 0, 1.3), dist=3.2, az=-108, pitch=4), notes="High terrace wall with one blind arch and a stone seat per 4 m bay, 4.2 m plus coping, 0.9 m thick. Climbers hang over the edge and have wind data. The back is plain and is meant to be buried.")

@lean(.8)
def cargo_deck(seed):
    b = PBuf(); L, W = 3., 4.; g = np.random.default_rng(seed); n = 17; w = L / n
    for i in range(n): x = (i + .5) * w; beam(b, (x, -W / 2 + g.uniform(-.012, .008), -.030 + g.uniform(-.002, .002)), (x, W / 2 + g.uniform(-.008, .012), -.030), w - .008, .060, TIMBER, key_seed(seed, i), up=Z, r=.007, step=.12, amp=.003, chips=.008, moss=.10, grime=.55); nails(b, [(x + e, y, .001) for y in (-1.5, 0, 1.5) for e in (-.04, .04)], seed=i)
    for y in (-1.5, 0., 1.5): xs = np.linspace(.001, L - .001, 5); ibar(b, [(x, y, -.185) for x in xs], Y, .25, .14, key_seed(seed, "j", y), .010, .014, GIRON, 0.)
    ibar(b, [(1.5, y, -.45) for y in np.linspace(-1.85, 1.85, 5)], X, .28, .16, key_seed(seed, "x"), .012, .016, GIRON, .20, .009); zf_ = -3.4
    for y in (-1.5, 1.5):
        lathe(b, [(0, zf_), (.105, zf_), (.105, -.72), (.18, -.69), (.20, -.61), (.20, -.59), (0, -.59)], (1.5, y, 0), Z, 20, GIRON, key_seed(seed, "p", y), closed=False, grime=.7, along=False); [lathe(b, [(.104, z), (.135, z), (.135, z + .05), (.104, z + .05)], (1.5, y, 0), Z, 20, GIRON, seed, closed=True) for z in (-1.3, -2.6)]
        s = np.sign(y); brace(b, [(1.5, y - s * .10, -1.25), (1.5, y - s * .32, -.92), (1.5, y - s * .70, -.68), (1.5, y - s * 1.0, -.615)], .06, .07, GIRON, key_seed(seed, "k", y), 8, 6., .5)
    for a, c in (((1.5, -1.42, -1.25), (1.5, 1.42, -2.62)), ((1.5, 1.42, -1.25), (1.5, -1.42, -2.62))): rod(b, a, c, .014, GIRON, seed, 9)
    lathe(b, [(0, -.03), (.07, -.03), (.07, .03), (0, .03)], (1.5, 0, -1.935), X, 18, GIRON, seed, closed=False)
    for y in (-.33 - .025, .33 + .025): beam(b, (.002, y, .014), (L - .002, y, .014), .050, .030, IRON, key_seed(seed, "r", y), up=Z, r=.006, step=.3, amp=.0005, grime=.5); [bolt(b, (x, y + e, .003), (0, 0, 1), .010, 1) for x in (.4, 1.2, 2.0, 2.8) for e in (-.040, .040)]
    y = W / 2 - .10
    for x in (.75, 2.25): lathe(b, [(0, 0), (.070, 0), (.070, .012), (.034, .03), (.028, .06), (.026, .92), (0, .92)], (x, y, 0), Z, 18, GIRON, seed, closed=False); [lathe(b, [(0, -.046), (.028, -.040), (.047, -.015), (.047, .015), (.028, .040), (0, .046)], (x, y, z), Z, 18, GIRON, seed, closed=False) for z in (.50, .95)]
    for z in (.50, .95): tube(b, [(.0, y, z), (L, y, z)], .024, GIRON, 12, seed, caps=False)
    beam(b, (.003, -W / 2 + .11, .085), (L - .003, -W / 2 + .11, .085), .19, .17, TIMBER, key_seed(seed, "cb"), up=Z, r=.012, step=.16, amp=.004, chips=.012, grime=.6); weather(b, .3, .25, .3, seed)
    b.paint(lambda V, C: C + np.stack([.6 * sstep(-.9, -1.8, V[:, 2]), .6 * sstep(-1.0, -1.9, V[:, 2]), .4 * sstep(-.9, -1.9, V[:, 2]), 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, L, -W / 2, W / 2, -.31, 0), box_hull(0, L, -W / 2 + .01, -W / 2 + .21, 0, .17), box_hull(0, L, y - .04, y + .04, 0, 1.)] + [disc_hull(.12, zf_, -.6, 8, (1.5, q)) for q in (-1.5, 1.5)] + [box_hull(1.4, 1.6, -1.85, 1.85, -.6, -.31)], clips=tile_clips(0, L, cap=True), module=(3, 0, 0), tiles=("x",), connections=run_con(L, 0., ("cart rails", (0, 0, .029), (-1, 0, 0))), pivot="start of the run on the centre line, z = 0 at the deck", view=dict(WV, az=-124, eye=2.2, fill=.80, ground_z=-1.6), close=dict(at=(1.5, 1., .4), dist=2.4, az=-140, pitch=16), notes="Cargo boardwalk 4.0 m wide on a green iron frame: joists, cross beam and two screw piles per 3 m bay, rails for a hand trolley (0.66 m between the rails), pipe railing on the land side, curb beam on the water side. Piles reach z = -3.4.")

@lean(.75)
def cart_hairpin(seed):
    b = PBuf(); g = np.random.default_rng(seed); R0, R1, H, La = .95, 3.95, 1.1, 3.0; P = lambda r, a, z: A([r * math.cos(a), r * math.sin(a), z]); za = lambda a: H * sstep(-1.45, 1.45, a); nz_ = lambda x, y: .016 * noise3(np.stack([np.ravel(x) * 1.6, np.ravel(y) * 1.6, 0 * np.ravel(x)], 1), 7).reshape(np.shape(x)); Rm = (R0 + R1) / 2; prof = lambda r: -.030 * np.exp(-((np.abs(r - Rm) - .74) / .16) ** 2) + .02 * np.exp(-((r - Rm) / .4) ** 2)
    aa, rr = np.linspace(-math.pi / 2, math.pi / 2, 45), np.linspace(R0 - .02, R1 + .02, 24); A_, R_ = np.meshgrid(aa, rr, indexing="ij"); X_, Y_ = R_ * np.cos(A_), R_ * np.sin(A_); Gc = np.stack([X_, Y_, za(A_) + prof(R_) + nz_(X_, Y_)], -1)
    def surf(G, k):
        nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); G = G if nn[2] > 0 else G[:, ::-1]; nx, ny = G.shape[:2]; V = G.reshape(-1, 3); I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); uv = V[:, :2] / TILE_M[core.GRAVEL]; r_ = np.hypot(np.maximum(V[:, 0], 0), V[:, 1]); e = np.clip(1 - np.abs(np.abs(r_ - Rm) - .74) / .22, 0, 1); C = np.stack([.45 * e, np.clip(.75 * sstep(.35, .1, np.minimum(r_ - R0, R1 - r_)) + .35 * np.exp(-((r_ - Rm) / .3) ** 2), 0, 1), .2 + 0 * e, .5 + 0 * e], 1); b.add(V, F, uv[F], C, core.GRAVEL)
    surf(Gc, 0)
    for s in (-1, 1): xs, rs = np.linspace(-La, 0, 16), rr; X_, R_ = np.meshgrid(xs, rs, indexing="ij"); surf(np.stack([X_, s * R_, (H if s > 0 else 0) + prof(R_) + nz_(X_, s * R_) * np.clip((X_ + La) / .4, 0, 1) + 0 * X_], -1), s)
    for i in range(300):
        r = g.uniform(R0 + .15, R1 - .15); u = g.uniform(-La, R1 * math.pi / 2)
        if abs(abs(r - Rm) - .74) < .14 and g.random() < .8: continue
        s = g.choice([-1, 1]); q = A([u, s * r, H if s > 0 else 0]) if u < 0 else P(r, a_ := g.uniform(-1.55, 1.55), float(za(a_))); q[2] += float(prof(r)) + .004; sz = g.uniform(.009, .030); blob(b, q, (sz * 1.2, sz, sz * .7), LIME if g.random() < .75 else BASALT, key_seed(seed, "pb", i), 2, amp=.16, flat_bottom=-.45, facet=.26, grime=.9)
    m = 21                                                                                   # outer kerb of rough stones, guard stones between them
    for i in range(m): a = -math.pi / 2 + math.pi * (i + .5) / m; l = (R1 + .16) * math.pi / m; z = float(za(a)); hh = .62; block(b, (.30 + g.uniform(-.03, .03), l - .02, hh), P(R1 + .16, a, z + .17 - hh / 2 + g.uniform(-.02, .02)), rot("z", a) @ rot("x", math.atan(float(za(a + .05) - za(a - .05)) / (.1 * (R1 + .16)))), LIME, key_seed(seed, "k", i), r=.030, step=.09, amp=.012, chips=.020, moss=.45, wet=.12, grime=.6)
    for i, a in enumerate(np.linspace(-1.25, 1.25, 5)): t = PBuf(); lathe(t, [(0, -.25), (.175, -.25), (.178, .04), (.150, .30), (.120, .56), (.085, .66), (.04, .69), (0, .692)], n=22, mat=LIME, seed=key_seed(seed, "g", i), closed=False, rfn=lambda th, r, i=i: r * (1 + .045 * np.sin(3 * th + i) + .02 * np.sin(5 * th)), moss=.35, grime=.5); b.merge(t.xform(rot("x", g.uniform(-.05, .05)) @ rot("y", g.uniform(-.05, .05)), P(R1 + .52, a, float(za(a)) + .08)))
    hw = [.24, .22, .23, .20, .21, .19]                                                   # middle: retaining wall between the two arms, round nose at the bend
    ztop = lambda u: H + .12; fr = frame((0, -R0, 0), (0, -1, 0)); st = courses(La, hw, .28, .60, key_seed(seed, "mw"), 0, -.15, False, -La); wall_face(b, fr, [q for q in st if q[2] < H + .02], depth=.26, moss=.45, rr=.022, dome=.014, wet=.15)
    nseg = 13
    for i in range(nseg):
        a = -math.pi / 2 + math.pi * (i + .5) / nseg; z = float(za(a - math.pi / 2 / nseg)) - .16; l = (R0 - .02) * math.pi / nseg
        for j, h in enumerate(hw + [.2]):
            zc = -.15 + sum((hw + [.2])[:j]) + h / 2
            if zc + h / 2 < z or zc - h / 2 > H + .02: continue
            block(b, (.24, l - .010, h - .008), P(R0 - .12, a, zc), rot("z", a), LIME, key_seed(seed, "n", i, j), r=.022, step=.08, amp=.008, chips=.014, moss=.45, wet=.12, grime=.6)
    prism(b, rect(-La + .001, 0, -.2, H + .10), frame((0, -R0 + .10, 0), (0, -1, 0)), 2 * R0 - .12, core.EARTH, 5, grime=.6); lathe(b, [(R0 - .10, -.2), (R0 - .10, H + .096), (0, H + .096)], (0, 0, 0), Z, 28, core.EARTH, 6, closed=False); block(b, (.02, .02, .02), (0, 0, H - .1), mat=GRIT, seed=1, r=.002, step=.5, amp=0.)
    for x in np.arange(-La, -.1, .52): block(b, (.50, .34, .13), (x + .26, -R0 + .12, H + .11 + g.uniform(-.008, .008)), rot("z", g.uniform(-.02, .02)), LIME, key_seed(seed, "cp", x), r=.022, step=.08, amp=.007, chips=.016, moss=.5)
    for i in range(9): a = -math.pi / 2 + math.pi * (i + .5) / 9; block(b, (.34, (R0 - .10) * math.pi / 9 - .012, .13), P(R0 - .12, a, H + .11), rot("z", a), LIME, key_seed(seed, "cn", i), r=.022, step=.08, amp=.007, chips=.016, moss=.5)
    weather(b, .25, .45, .35, seed); G_ = [(g.uniform(-2.9, .3), g.uniform(-.55, .55), H + .09) for _ in range(46)] + [tuple(P(R1 + g.uniform(.34, .8), a, float(za(a)) - .02)) for a in g.uniform(-1.5, 1.5, 30)] + [(g.uniform(-2.9, 0), s * (R1 - .02), (H if s > 0 else 0)) for s in (-1, 1) for _ in range(8)]; tufts(b, G_, seed, (.12, .34), n=(10, 18), R=.07); [at(b, (x, y, H + .08), mound, key_seed(seed, "m", i), (0, 0, 0), .30, .34, ["shrub", "hedge"], .055, .034, 60) for i, (x, y) in enumerate(((-2.2, .1), (-1.0, -.12), (.1, .1)))]
    hulls = [box_hull(-La, 0, -R1, -R0, -.2, 0), box_hull(-La, 0, R0, R1, H - .2, H), box_hull(-La, 0, -R0, R0, -.2, H + .17), disc_hull(R0, -.2, H + .17, 12)]; e = np.linspace(-math.pi / 2, math.pi / 2, 13)
    hulls += [[tuple(P(r, a, float(za(a)) - d)) for r in (R0 - .1, R1 + .02) for a in (p, q) for d in (0, .25)] for p, q in zip(e[:-1], e[1:])] + [[tuple(P(r, a, float(za(a)) + d)) for r in (R1 + .02, R1 + .32) for a in (p, q) for d in (-.4, .17)] for p, q in zip(e[:-1], e[1:])]
    return res(b, hulls, connections=[("lower road", (-La, -Rm, 0), (-1, 0, 0)), ("upper road", (-La, Rm, H), (-1, 0, 0))], pivot="centre of the bend, z = 0 at the lower road; the hillside lies towards -X", view=dict(WV, az=-38, eye=3.6, fill=.72, ground_z=-.05), close=dict(at=(.9, 0, 1.), dist=3.4, az=-30, pitch=16), notes="Hairpin for carts: gravel road 3.0 m wide that turns round a planted wall end and climbs 1.1 m in the bend; both arms are level and leave towards -X, 4.9 m apart. Rough kerb and five guard stones on the outside. Steepest place in the wheel tracks about 11 degrees.")

@lean(.75)
def lamp_landing(seed):
    b = PBuf(); g = np.random.default_rng(seed); W, T, H, n, D = 4.2, .36, .155, 4, 2.6; xl = n * T; X1 = 2 * xl + D; lz = n * H; L = []; pads = []
    def flight(x0, z0, k0):
        for i in range(n):
            y = -W / 2; zt = z0 + (i + 1) * H
            for k, w in enumerate(split_len(W, .62, 1.05, g)): block(b, (w - .008, T + .06, H + .03), (x0 + i * T + (T + .06) / 2, y + w / 2, zt - (H + .03) / 2 + g.uniform(-.002, .002)), rot("z", math.pi / 2), LIME, key_seed(seed, k0, i, k), r=.018, step=.08, amp=.004, freq=6, chips=.012, moss=.22, wet=.12, grime=.5); y += w; pads.append((x0 + i * T + T, y - .02, zt))
    flight(0, 0, 0); flight(xl + D, lz, 1); lay = []; ys = np.r_[0, np.cumsum(split_len(W, .42, .62, np.random.default_rng(key_seed(seed, "y"))))] - W / 2
    for j, (a, c) in enumerate(zip(ys[:-1], ys[1:])): xs = xl + .06 + np.r_[0, np.cumsum(split_len(D - .06, .55, .95, np.random.default_rng(key_seed(seed, "x", j))))]; lay += [(rect(p, q, a, c), key_seed(seed, "f", j, i)) for i, (p, q) in enumerate(zip(xs[:-1], xs[1:]))]
    lay_slabs(b, lay, z=lz, thick=.07, moss=.2); prism(b, ccw([(.02, -.25), (X1, -.25), (X1, 2 * lz - .16), (xl + D + .02, lz - .03), (xl + .02, lz - .03), (.02, -.03)]), frame((0, -W / 2 + .02, 0), (0, -1, 0)), W - .04, GRIT, 4, grime=.8); moss_pads(b, pads, seed, .014, .045); pw = .52; [side_face(b, X1 - .2, W / 2 + .30, q, lambda x: float(lz * np.clip(x / xl, 0, 1) + lz * np.clip((x - xl - D) / xl, 0, 1)) - .20, key_seed(seed, "sf", q), h=.21, lo=.36, hi=.7, x0=.1) for q in (-1, 1)]
    top = lambda x: lz * np.clip(x / xl, 0, 1) + lz * np.clip((x - xl - D) / xl, 0, 1)
    for s in (-1, 1):
        yw = s * (W / 2 + .19)
        for x0, x1 in ((.10, xl + .02), (xl + pw - .02, xl + D - pw + .02), (xl + D - .02, X1 - .10)):            # sloping and level cheek walls
            m = max(2, int(round((x1 - x0) / .62))); e = np.linspace(x0, x1, m + 1)
            for i, (a, c) in enumerate(zip(e[:-1], e[1:])):
                z0_, z1_ = float(top(a)), float(top(c)); q = PBuf(); hh = .92; block(q, (c - a - .008, .30, hh), ((a + c) / 2, yw, hh / 2 - .26), mat=LIME, seed=key_seed(seed, "ch", s, x0, i), r=.020, step=.10, amp=.005, chips=.014, moss=.3, wet=.1); a_, c_ = a + .04 * (i == 0), c - .04 * (i == m - 1); block(q, (c_ - a_, .25, hh - .02), ((a_ + c_) / 2, yw, hh / 2 - .235), mat=GRIT, seed=key_seed(seed, "cb", s, x0, i), r=.003, step=.5, amp=0., grime=.8); block(q, (c - a - .006, .40, .11), ((a + c) / 2, yw, .705), mat=LIME, seed=key_seed(seed, "cc", s, x0, i), r=.022, step=.09, amp=.004, chips=.014, moss=.4); b.merge(q.deform(lambda V: np.c_[V[:, :2], V[:, 2] + np.interp(V[:, 0], (a, c), (z0_, z1_))]))
        for k, x in enumerate((xl + pw / 2, xl + D - pw / 2)):
            z = lz - .30
            block(b, (pw - .05, pw - .05, 1.17), (x, yw, z + .585), mat=GRIT, seed=key_seed(seed, "cp", s, k), r=.003, step=.6, amp=0., grime=.8)
            for j, h in enumerate((.42, .38, .36)): block(b, (pw - .004, pw - .004, h - .006), (x, yw, z + h / 2), rot("z", math.pi / 2 * j), LIME, key_seed(seed, "pi", s, k, j), r=.020, step=.09, amp=.005, chips=.016, moss=.25); z += h
            block(b, (pw + .14, pw + .14, .11), (x, yw, z + .055), mat=LIME, seed=key_seed(seed, "pc", s, k), r=.024, step=.09, amp=.004, chips=.014, moss=.35)
            if k == 0: lathe(b, [(0, 0), (.13, 0), (.13, .02), (.075, .05), (.045, .10), (.034, .16), (.030, .95), (.045, .97), (.045, 1.0), (.028, 1.02), (.026, 1.14), (.06, 1.18), (.06, 1.20), (0, 1.20)], (x, yw, z + .11), Z, 22, GIRON, key_seed(seed, "lp", s), closed=False); hexlamp(b, (x, yw, z + 1.31), .15, .36, key_seed(seed, "l", s), 6, COPPER, GIRON); L.append(("light %s" % ("left" if s > 0 else "right"), (x, yw, round(z + 1.50, 3)), (0, 0, 1)))
            else: lathe(b, [(0, 0), (.16, 0), (.16, .03), (.09, .07), (.10, .10), (.20, .20), (.265, .33), (.28, .38), (.265, .40), (.235, .385), (.20, .34), (0, .33)], (x, yw, z + .11), Z, 32, TERRA, key_seed(seed, "ur", s), closed=False, grime=.5); at(b, (x, yw, z + .11 + .35), mound, key_seed(seed, "pl", s), (0, 0, 0), .27, .30, ["succulent", "shrub"], .070, .032, 70)
    weather(b, .3, .35, .3, seed); wl = lambda s: sorted((s * (W / 2 + .04), s * (W / 2 + .34)))
    return res(b, [[(x, y, z) for y in (-W / 2, W / 2) for x, z in ((-T, 0), (xl - T, lz), (xl, lz), (xl, -.25), (-T, -.05))], box_hull(xl, xl + D, -W / 2, W / 2, -.2, lz), [(x, y, z) for y in (-W / 2, W / 2) for x, z in ((xl + D - T, lz), (X1 - T, 2 * lz), (X1, 2 * lz), (X1, lz - .3), (xl + D - T, lz - .1))]] + [h for s in (-1, 1) for h in ([(x, y, z) for y in wl(s) for x, z in ((.10, .76), (xl, lz + .76), (xl, -.2), (.1, -.25))], box_hull(xl, xl + D, *wl(s), 0, lz + .76), [(x, y, z) for y in wl(s) for x, z in ((xl + D, lz + .76), (X1 - .1, 2 * lz + .76), (X1 - .1, lz - .2), (xl + D, lz - .2))], *[box_hull(x - .33, x + .33, s * (W / 2 + .19) - .33, s * (W / 2 + .19) + .33, lz - .3, lz + .97) for x in (xl + pw / 2, xl + D - pw / 2)], disc_hull(.10, lz + .97, lz + 2.9, 6, (xl + pw / 2, s * (W / 2 + .19))), disc_hull(.27, lz + .97, lz + 1.7, 8, (xl + D - pw / 2, s * (W / 2 + .19))))], module=(round(X1, 3), 0, round(2 * lz, 3)), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(X1, 3), 0, round(2 * lz, 3)), (1, 0, 0))] + L, pivot="foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-148, eye=2.2, fill=.78), close=dict(at=(2., 1.6, 1.5), dist=2.8, az=-150, pitch=8),
        notes="Public stair 4.2 m wide with a landing of 2.6 m between two flights of four steps (0.155 m rise, 0.36 m tread, 1.24 m in all). Stone cheek walls, four pillars: two with green lanterns, two with planted clay urns.")
