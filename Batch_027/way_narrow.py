"""Narrow footpath versions, ORRA-0601 to 0620 (0602 and 0610 are in Batch_011)."""
from way_base import *

@lean(.8)
def lane_cobble(seed):
    b = PBuf(); L, W = 2., 1.6; zf = lambda x, y: -.042 * (1 - np.abs(y) / .8) + .006 * pnoise_xy(np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float)), L, 3, 2701, 2, L).reshape(np.shape(x + y)); z0 = lambda x, y: float(np.ravel(zf(np.array([x]), np.array([y])))[0])
    bedz(b, 0, L, -W / 2, W / 2, zf, .1, wet=.2); w = lambda x, y: .10 + .55 * math.exp(-(abs(y) / .28) ** 2); cells(b, L, .13, W / 2, .138, key_seed(seed, 1), z0, wetf=w); cells(b, L, -W / 2, -.13, .138, key_seed(seed, 2), z0, wetf=w); longstones(b, L, -.125, .125, lambda x, y: z0(x, y) - .006, key_seed(seed, "g"), .30, .52, wet=.55, moss=.35, dome=-.009); even(b)
    return res(b, [box_hull(0, L, *q, -.16, z) for q, z in (((-.8, -.4), -.012), ((-.4, .4), -.032), ((.4, .8), -.012))], clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at both side edges", view=dict(WV, az=-160, eye=2.0, fill=.66, ground_z=-.10), close=dict(at=(1., 0, -.03), dist=1.5, az=-150, pitch=30), notes="Lane paving 1.6 m wide that falls to a line of long gutter stones in the middle, 42 mm deep. For lanes without pavements: both edges lie at z = 0 against the house walls. Repeats every 2 m.")

@lean(.8)
def stepping_stones(seed):
    b = PBuf(); L, W = 2., 2.4; zf = lambda x, y: -.030 * (1 - (np.asarray(y) / 1.2) ** 2) + 0 * np.asarray(x); Y_ = (-.74, 0., .74); g = np.random.default_rng(seed); bedz(b, 0, L, -W / 2, W / 2, zf, .15, wet=.6)
    setts(b, 0, L, 15, -W / 2, W / 2, zf, seed, .15, .24, wetf=lambda x, y: .35 + .5 * math.exp(-(y / .6) ** 2), skip=lambda x, y: abs(x - 1) < .23 and min(abs(y - q) for q in Y_) < .15, moss=.2); even(b)
    for k, y in enumerate(Y_): hx, hy = .33 + g.uniform(-.03, .03), .235 + g.uniform(-.02, .02); p = A([(math.cos(t) * hx * (1.05 + g.uniform(-.06, .06)), math.sin(t) * hy * (1.05 + g.uniform(-.06, .06))) for t in np.arange(10) * math.pi / 5]); p = np.sign(p) * np.abs(p / (hx, hy)) ** .62 * (hx, hy); t = PBuf(); core.stone(t, p, core.GROUND, 0, .24, LIME, key_seed(seed, k), .040, rr=.034, dome=.010, amp=.008, freq=6, corner=.05, tilt=.012, chips=.018, back=False, moss=.30, wet=.15); b.merge(t.xform(np.eye(3), (1 + g.uniform(-.04, .04), y, .118)))
    return res(b, [box_hull(0, L, -1.2, 1.2, -.18, -.012)] + [box_hull(.70, 1.30, y - .21, y + .21, -.02, .118) for y in Y_], clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L, 0., ("walk left", (1, 1.2, .12), (0, 1, 0)), ("walk right", (1, -1.2, .12), (0, -1, 0))), pivot="start of the run on the centre line of the lane, z = 0 at the lane edges", view=dict(WV, az=-140, ground_z=-.05), close=dict(at=(1, 0, .05), dist=1.7, az=-120, pitch=24),
        notes="Crossing for a lane that carries rain water: three worn stepping stones level with a 0.12 m pavement, gaps of 0.28 m for cart wheels, wet setts between them.")

@lean(.8)
def gravel_walk(seed):
    b = PBuf(); L, W = 2., 1.2; g = np.random.default_rng(seed); zf = lambda X_, Y_: .016 * (1 - (Y_ / .6) ** 2) + .010 * pnoise_xy(X_, Y_, L, 5, 2741, 3, L); c = PBuf()
    field(c, -1, 1, -W / 2 - .01, W / 2 + .01, .06, zf, core.GRAVEL, lambda X_, Y_, Z_: np.stack([.12 + 0 * X_, .55 * sstep(.38, .60, np.abs(Y_)), .2 + 0 * X_, .5 + 0 * X_], -1), skirt=.10); scatter_pebbles(c, 150, L, 1.12, zf, key_seed(seed, "p"), .007, .022, moss=.1); b.merge(c.xform(np.eye(3), (1, 0, 0)))
    for s in (-1, 1):
        y = s * .618; beam(b, (.002, y, -.030), (L - .002, y, -.030), .030, .17, TIMBER, key_seed(seed, "e", s), up=Z, r=.007, step=.10, amp=.003, chips=.006, moss=.45, grime=.7)
        for x in (.12, 1.0, 1.88): bar(b, (x, y + s * .036, -.28), (x + g.normal(0, .008), y + s * .038, .072 + g.uniform(-.01, .015)), .019, key_seed(seed, x, s), TIMBER, 8, .003, .05)
    weather(b, .3, .4, .3, seed); tufts(b, [(g.uniform(.06, 1.94), s * g.uniform(.655, .72), -.03) for s in (-1, 1) for _ in range(9)], seed, (.07, .19)); tufts(b, [(g.uniform(.1, 1.9), s * .575, .0) for s in (-1, 1) for _ in range(4)], seed + 1, (.04, .10))
    return res(b, [box_hull(0, L, -.6, .6, -.12, .010)], clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at the walking surface", view=dict(WV, az=-150, ground_z=-.03), close=dict(at=(1, -.55, .02), dist=1.3, az=-140, pitch=22), notes="Garden walk 1.2 m wide: rolled gravel between timber edging boards on pegs. The boards stand 55 mm above the gravel. Lay it into the terrain with grass at z = -0.03.")

@lean(.8)
def grass_path(seed):
    b = PBuf(); L, W = 2., 1.7; g = np.random.default_rng(seed); yc = lambda x: .075 * np.sin(np.pi * np.asarray(x)); d = lambda x, y: np.abs(y - yc(x)); zf = lambda X_, Y_: (-.055 * np.exp(-(d(X_, Y_) / .27) ** 4) + .022 * np.exp(-((d(X_, Y_) - .42) / .12) ** 2) + .012 * pnoise_xy(X_, Y_, L, 6, 2751, 3, L)) * sstep(.86, .60, np.abs(Y_)); c = PBuf()
    field(c, -1, 1, -W / 2, W / 2, .055, zf, core.EARTH, lambda X_, Y_, Z_: np.stack([.40 * np.exp(-(d(X_, Y_) / .25) ** 4) * np.clip(.4 + 1.3 * pnoise_xy(X_, Y_, L, 4, 2752, 2, L), 0, 1), .85 * sstep(.28, .50, d(X_, Y_)), .2 + 0 * X_, .5 + 0 * X_], -1), skirt=.10); scatter_pebbles(c, 70, L, W, zf, key_seed(seed, "p"), .006, .034, dens=lambda x, y: .15 + .85 * math.exp(-(abs(y - float(yc(x))) / .42) ** 4), moss=.2); P = []
    while len(P) < 84:
        x, y = g.uniform(-.98, .98), g.uniform(-W / 2 + .03, W / 2 - .03); q = float(d(x, y))
        if q > .30 and g.random() < min(1, (q - .26) * 3.2): P.append((x, y, float(zf(np.array([x]), np.array([y]))[0])))
    tufts(c, P, seed, (.07, .24), n=(9, 16), R=.055); [at(c, (x, y, 0), flower_tuft, key_seed(seed, "f", i)) for i, (x, y) in enumerate(((-.62, .66), (.18, -.68), (.74, .60)))]; b.merge(c.xform(np.eye(3), (1, 0, 0)))
    return res(b, [box_hull(0, L, -.85, .85, -.12, -.010)], clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at both side edges", view=dict(WV, az=-155, eye=2.0, ground_z=-.12, fill=.70), close=dict(at=(1, .1, .02), dist=1.6, az=-150, pitch=24), notes="Trodden line half a metre wide between grass and small flowers. It swings 75 mm to each side and starts and ends in the middle, so pieces follow each other in any order. The grass has wind data.")
def flower_tuft(b, seed): tuft(b, seed, 14, .05, .16, "grass_river", .006, .6); P = disc(seed, 5, .06)[0]; g = np.random.default_rng(seed); [_bloom(b, p, g, seed, i) for i, p in enumerate(P)]
def _bloom(b, p, g, seed, i): e = p + A([g.normal(0, .02), g.normal(0, .02), .15]); limb(b, [p, p + Z * .08 + [0, .01, 0], e], [.0014, .0012, .001], seed=i, cell=CELL["stalk_green"], seg=4); ball(b, e, .009, ("petal_cream", "petal_purple")[seed % 2], i, 1, .6)

@lean(.8)
def slab_steps(seed):
    b = PBuf(); g = np.random.default_rng(seed); n, T, H, W = 7, .34, .17, .92; pads = []
    for i in range(n):
        d = T + .11; fx = g.uniform(-.012, .015); block(b, (W + g.uniform(-.04, .05), d, H + .055), (i * T + fx + d / 2, g.uniform(-.02, .02), (i + 1) * H - (H + .055) / 2 + g.uniform(-.005, .004)), rot("z", math.pi / 2 + g.uniform(-.025, .025)) @ rot("x", g.uniform(-.012, .012)), LIME, key_seed(seed, i), r=.024, step=.055, amp=.009, freq=5, chips=.018, moss=g.uniform(.35, .7), wet=.25, grime=.6)
        pads += [(i * T + T + g.uniform(-.03, .0), g.uniform(-.45, .45), (i + 1) * H) for _ in range(9)] + [(i * T + g.uniform(.03, .32), s * g.uniform(.36, .45), (i + 1) * H) for s in (-1, 1) for _ in range(3)]
    moss_pads(b, pads, seed, .016, .055); sl = math.atan2(H, T)
    for s in (-1, 1):
        x = -.02
        for k, l in enumerate(split_len(n * T + .10, .34, .58, np.random.default_rng(key_seed(seed, "sd", s)))): xm = x + l / 2; block(b, (l - .015, .075 + g.uniform(-.01, .015), .46), (xm, s * (W / 2 + .065), xm / T * H + .02 + g.uniform(-.03, .03)), rot("x", s * .05) @ rot("y", -sl * .9 + g.uniform(-.04, .04)), LIME, key_seed(seed, "sl", s, k), r=.020, step=.07, amp=.008, chips=.014, moss=.5, wet=.2, grime=.6); x += l
    prism(b, A([(0, -.30), (n * T, -.30), (n * T, n * H - .20), (.0, -.05)]), frame((0, -W / 2 + .03, 0), (0, -1, 0)), W - .06, core.EARTH, 5, grime=.6); [side_face(b, n * T, W / 2 + .015, q, lambda x: x / T * H - .14, key_seed(seed, "sf", q)) for q in (-1, 1)]; weather(b, .3, .5, .3, seed)
    for k, (x, s) in enumerate(((.45, 1), (1.35, -1), (1.95, 1))): at(b, (x, s * .64, x / T * H - .05), rosette_fern, key_seed(seed, "f", k))
    return res(b, [[(x, y, z) for y in (-.5, .5) for x, z in ((-.34, 0), (0, H), ((n - 1) * T, n * H), (n * T, n * H), (n * T, -.3), (-.34, -.05))]], module=(n * T, 0, n * H), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(n * T, 3), 0, round(n * H, 3)), (1, 0, 0))], pivot="foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-152, fill=.86, ground_z=-.02), close=dict(at=(.9, 0, .5), dist=1.5, az=-158, pitch=20),
        notes="Garden steps 0.92 m wide, one block per step: 7 risers of 0.17 m, treads 0.34 m, slabs on edge at the sides, moss in the corners. Chain by placing the next pivot at the point `top`. Collision is one ramp through the nosings.")
def rosette_fern(b, seed, n=9, L=.30, cell="fern"):
    g = np.random.default_rng(seed); a = np.arange(n) * 2 * math.pi / n + g.normal(0, .25, n); [leaf_blade(b, k, a_, L * g.uniform(.7, 1.15), cell) for k, a_ in enumerate(a)]
def leaf_blade(b, k, a, L, cell):
    P = arc((0, 0, 0), a, .35, 1.1, L, 7); d = nrm_rows(np.gradient(P, axis=0)); m = np.repeat(np.arange(1, 7), 2); s = np.tile([-1., 1.], 6); q = A([-math.sin(a), math.cos(a), 0.]); limb(b, P, [.0022] * 5 + [.0012] * 2, seed=k, cell=CELL["stalk_green"], seg=4); leaves(b, P[m] , nrm_rows(d[m] * .5 + s[:, None] * q), nrm_rows(np.cross(d[m], q) * -1 + Z), L * (.36 - .042 * m), L * (.15 - .015 * m), CELL[cell])

def _edge(b, lens, seed, R=0.):
    x = 0.
    for k, l in enumerate(lens): g = np.random.default_rng(key_seed(seed, k)); t = .052 + g.uniform(-.008, .012); h = .32; block(b, (l - .012, t, h), (x + l / 2, -t / 2 + g.uniform(-.006, .004), .088 + g.uniform(-.018, .016) - h / 2), rot("x", g.uniform(-.05, .05)) @ rot("y", g.uniform(-.03, .03)), LIME, key_seed(seed, k, "b"), r=.017, step=(.035, .03, .04), amp=.0065, freq=9, chips=.012, moss=.45, wet=.15, grime=.6); x += l
    return b
@lean(.9)
def edge_stones(seed, R=0.):
    a = math.pi / 4; L = R * a if R else 1.; b = _edge(PBuf(), split_len(L - .002, .20, .36, np.random.default_rng(seed)), seed)
    if R: b = PBuf().merge(b.deform(bent(R))); e = bent(R)(A([(L, 0, 0)]))[0]; dr = (math.cos(a), math.sin(a), 0)
    else: e, dr = (1, 0, 0), (1, 0, 0)
    f = (lambda q: bent(R)(A(q, float))) if R else (lambda q: A(q, float)); hulls = [[tuple(v) for v in f([(x, y, z) for x in (x0, x0 + L / 3) for y in (-.06, 0) for z in (-.2, .088)])] for x0 in (0, L / 3, 2 * L / 3)]; weather(b, .3, .45, .4, seed)
    return res(b, hulls, module=None if R else (1, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4)), tuple(np.round(dr, 4)))], pivot="start of the run, back edge on y = 0, tangent along +X, z = 0 at the path", view=dict(WV, az=-118, eye=1.2, fill=.92), close=dict(at=(.4, .05, .05), dist=1.0, az=-120, pitch=22), notes=("45 degree arc of radius 1.0 m, the bed lies inside the bend; two pieces make a right angle. " if R else "Straight metre. ") + "Thin slabs set on edge as a border for garden paths and lane corners, 80 mm high. Lighter than the kerb stones of ORRA-0107 and only for places without carts.")

@lean(.9)
def guard_corner(seed):
    b = PBuf(); g = np.random.default_rng(seed)
    for k, l in enumerate((.46, .36)):
        x0 = .20 + (.0 if k == 0 else .46)
        for ax in (0, 1): c = (-(x0 - .20 + l / 2) - .02, -.075, .045) if ax == 0 else (.075, (x0 - .20 + l / 2) + .02, .045); block(b, (l - .008, .145, .19), c, np.eye(3) if ax == 0 else rot("z", math.pi / 2), LIME, key_seed(seed, k, ax), r=.018, step=.05, amp=.005, chips=.014, moss=.35, wet=.15, grime=.6)
    t = PBuf(); wob = lambda th, r: r * (1 + .035 * np.sin(3 * th + 1) + .02 * np.sin(5 * th)); lathe(t, [(0, -.22), (.195, -.22), (.198, .02), (.180, .14), (.150, .34), (.128, .50), (.112, .575), (.080, .615), (.040, .632), (0, .634)], n=26, mat=LIME, seed=seed, closed=False, rfn=wob, moss=.3, grime=.5); lathe(t, [(.158, .272), (.176, .272), (.171, .322), (.150, .322)], n=30, mat=IRON, seed=seed, closed=True, rfn=wob, grime=.7); b.merge(t.xform(rot("z", -math.pi / 4) @ rot("y", -.10), (.145, -.145, 0))); weather(b, .35, .35, .3, seed)
    return res(b, [box_hull(-.84, 0, -.15, 0, -.05, .14), box_hull(0, .15, 0, .84, -.05, .14), disc_hull(.18, -.1, .63, 8, (.12, -.12))], connections=[("house corner", (0, 0, 0), (0, 0, -1)), ("kerb left", (-.84, 0, 0), (-1, 0, 0)), ("kerb right", (0, .84, 0), (0, 1, 0))], pivot="outer corner of the house at lane level; walls run along -X and +Y", view=dict(WV, az=-42, eye=1.5, fill=.95), close=dict(at=(.1, -.1, .35), dist=1.2, az=-50, pitch=14), notes="Corner of a lane without a pavement: a leaning guard stone with an iron band keeps cart hubs off the house corner, with low foot stones along both walls.")

@lean(.9)
def groove_ramp(seed):
    b = PBuf(); L, x0, x1, yt, yb = 1.6, .30, 1.30, .62, -.16; n = 8; P0, P1 = A([0, yb, .014]), A([0, yt, .118]); d = unit(P1 - P0); w = np.linalg.norm(P1 - P0) / n; up = np.cross(X, d); up = up if up[2] > 0 else -up
    for i in range(n): c = P0 + d * w * (i + .5) - up * .05; beam(b, c + X * x0, c + X * x1, w - .011, .10, LIME, key_seed(seed, "s"), up=up, r=.006, step=(.09, .03, .05), amp=.002, chips=.004, moss=.12, wet=.15, grime=.5)
    prism(b, ccw([(yb + .01, -.10), (yt - .01, -.10), (yt - .01, .098), (yb + .01, -.006)]), frame((x1 - .01, 0, 0), (1, 0, 0)), x1 - x0 - .02, GRIT, 3, grime=.9)
    for s, xa, xb in ((-1, 0, .175), (1, L - .175, L)):
        block(b, (.300 - .008, .16, .30), ((.15 if s < 0 else L - .15), -.08, -.03), mat=LIME, seed=key_seed(seed, "k", s), r=.016, step=.045, amp=.0035, chips=.014, moss=.2, wet=.1); block(b, (.120, yt - .006, .24), ((.238 if s < 0 else L - .238), yt / 2, .001), mat=LIME, seed=key_seed(seed, "c", s), r=.014, step=.05, amp=.003, chips=.010, moss=.25, wet=.1); lay_slabs(b, [(rect(xa, xb, 0, yt), key_seed(seed, "f", s))], z=.12, thick=.06, joint=.008, moss=.2, chips=.007, amp=.002); prism(b, ccw(rect(xa + .004, xb - .004, .004, yt - .004)), ((0, 0, .075), np.eye(3)), .16, GRIT, 2, grime=.8)
    even(b, .5); return res(b, [box_hull(0, x0, yb, yt, -.18, .12), box_hull(x1, L, yb, yt, -.18, .12), [(x, y, z) for x in (x0, x1) for y, zt in ((yb, .012), (yt, .118)) for z in (-.18, zt)]], module=(L, 0, 0), connections=[("kerb start", (0, 0, 0), (-1, 0, 0)), ("kerb end", (L, 0, 0), (1, 0, 0)), ("pavement", (L / 2, yt, .12), (0, 1, 0)), ("road", (L / 2, yb, 0), (0, -1, 0))], pivot="kerb line: back edge of the kerb on y = 0, start of the piece at x = 0, z = 0 at the road", view=dict(WV, az=-122, eye=1.5, fill=.92), close=dict(at=(.8, .1, .06), dist=1.2, az=-125, pitch=26), notes="Dropped kerb for hand carts and wheelchairs, 1.0 m clear: one grooved ramp stone of 7.6 degrees between two cheek stones. It takes 1.6 x 0.62 m out of the pavement; same kerb profile as ORRA-0107 (0.16 wide, 0.12 high).")

@lean(.9)
def rose_drain(seed):
    b = PBuf(); h = .225; R = .158; sq = lambda t, r: np.where(r > .5, (r - 1 + h) / np.maximum(np.abs(np.cos(t)), np.abs(np.sin(t))), r); lathe(b, [(R + .012, -.10), (R + .012, -.030), (R + .018, -.004), (R + .030, .0), (.988, -.006), (1., -.016), (1., -.12)][::-1], n=48, mat=LIME, seed=seed, closed=False, rfn=sq, moss=.25, wet=.25, grime=.5)
    lathe(b, [(R - .014, -.040), (R + .008, -.040), (R + .008, -.006), (R + .003, -.002), (R - .014, -.002)], n=40, mat=IRON, seed=seed, closed=True, grime=.6); lathe(b, [(0, -.038), (.026, -.038), (.026, -.004), (.014, .0), (0, .001)], n=20, mat=IRON, seed=seed, closed=False)
    P = lambda r, a: A([r * math.cos(a), r * math.sin(a), -.017])
    for k in range(8):
        a = k * math.pi / 4
        for s in (-1, 1): flat(b, [P(.020, a), P(.055, a + s * .36), P(.100, a + s * .30), P(.132, a + s * .12), P(.150, a)], .026, .009, key_seed(seed, k, s), Z, IRON, 12)
    lathe(b, [(0, -.32), (R + .035, -.32), (R + .035, -.06), (R + .010, -.05), (R + .010, -.30), (0, -.30)], n=32, mat=GRIT, seed=seed, closed=False, wet=.95, grime=1.); weather(b, .4, .3, .2, seed)
    return res(b, [box_hull(-h, h, -h, h, -.30, 0)], pivot="centre of the stone, z = 0 at the walking surface", connections=[("water in", (0, 0, 0), (0, 0, 1))], view=dict(WV, az=-120, eye=.9, fill=1.05, ground_z=-.001, ground=False), close=dict(at=(0, 0, 0), dist=.75, az=-115, pitch=42), notes="Small lane drain: a rosette grate of eight leaves in a stone 0.45 m square, dark pit 0.30 m deep. It sits in the gutter line of ORRA-0601 or in any paving; cut a hole of 0.45 m or let it lie 3 mm proud.")

@lean(.8)
def slab_culvert(seed):
    b = PBuf(); g = np.random.default_rng(seed); hx, hy, zb, o = .98, .62, -.84, .31; hs = [.22, .20, .19]; fl = []
    for sy in (-1, 1):
        us = 1 if sy < 0 else -1; st = []
        for ci, h in enumerate(hs):
            for sx in (-1, 1):
                x = o
                for k, l in enumerate(split_len(hx - o, .26, .44, np.random.default_rng(key_seed(seed, "j", ci, sx, sy)))): a, c = us * sx * x, us * sx * (x + l); st.append((min(a, c), max(a, c), zb + sum(hs[:ci]), zb + sum(hs[:ci + 1]), key_seed(seed, "j", ci, sx, sy, k))); x += l
        wall_face(b, frame((0, sy * hy, 0), (0, sy, 0)), st, depth=.24, moss=.45, rr=.024, dome=.016, joint=.016, wet=.2)
    for sx in (-1, 1): wall_face(b, frame((sx * o, 0, 0), (-sx, 0, 0)), courses(2 * hy - .04, hs, .30, .5, key_seed(seed, "in", sx), 0, zb, False, -hy + .02), depth=.2, moss=.4, wet=.6); block(b, (hx - o - .10, 2 * hy - .12, .62), (sx * (hx + o + .02) / 2, 0, zb + .31), mat=GRIT, seed=3, r=.004, step=.5, amp=0., grime=.9)
    y = -hy - .05
    for k, l in enumerate(split_len(2 * hy + .10, .36, .50, np.random.default_rng(seed))): block(b, (1.36 + g.uniform(-.10, .10), l - .012, .185), (g.uniform(-.03, .03), y + l / 2, -.105 + g.uniform(-.006, .006)), rot("z", g.uniform(-.01, .01)), LIME, key_seed(seed, "lid", k), r=.026, step=.07, amp=.009, freq=5, chips=.018, moss=.35, wet=.1, grime=.6); y += l
    for sx in (-1, 1): lay_slabs(b, [(q, i) for q, i in [(rect(*sorted((sx * .70, sx * (hx + .0))), -hy + .02 + a * .4, -hy + .02 + (a + 1) * .4), key_seed(seed, "p", sx, a)) for a in range(3)]], z=-.012, thick=.07, moss=.3); prism(b, ccw(rect(*sorted((sx * .66, sx * (hx - .01))), -hy + .05, hy - .05)), ((0, 0, -.07), np.eye(3)), .16, GRIT, 4, grime=.8)
    bed = lambda X_, Y_: zb + .02 - .05 * np.exp(-(X_ / .2) ** 2) + .02 * noise3(np.stack([np.ravel(X_) * 4, np.ravel(Y_) * 4, 0 * np.ravel(X_)], 1), 5).reshape(np.shape(X_)); field(b, -.62, .62, -1.35, 1.35, .10, bed, GRIT, lambda X_, Y_, Z_: np.stack([.85 * np.exp(-(X_ / .35) ** 2), .3 + 0 * X_, .7 + 0 * X_, .4 + 0 * X_], -1), skirt=.2)
    for k in range(34): y = g.choice([-1, 1]) * g.uniform(.0 if k % 3 == 0 else .66, 1.30); x = g.uniform(-.24, .24) if abs(y) < .64 else g.uniform(-.58, .58); s = g.uniform(.05, .12) * (1.4 if abs(x) > .3 else 1); blob(b, (x, y, float(bed(np.array([x]), np.array([y]))[0]) + s * .2), (s * 1.2, s, s * .7), LIME, key_seed(seed, "st", k), 3, amp=.14, facet=.28, wet=.7 * math.exp(-(x / .3) ** 2) + .1, moss=.35, grime=.6)
    weather(b, .3, .5, .3, seed); [at(b, (x, y, zb + .05), rosette_fern, key_seed(seed, "f", i)) for i, (x, y) in enumerate(((-.62, -.78), (.70, .80)))]; tufts(b, [(sx * g.uniform(.5, .95), sy * g.uniform(.70, .95), zb + .02) for sx in (-1, 1) for sy in (-1, 1) for _ in range(4)], seed, (.12, .32))
    return res(b, [box_hull(-hx, hx, -hy - .04, hy + .04, -.20, -.008)] + [box_hull(*sorted((s * o, s * hx)), -hy, hy, zb - .1, -.2) for s in (-1, 1)] + [box_hull(-.62, .62, -1.35, 1.35, zb - .2, zb)], module=(2 * hx, 0, 0), connections=[("path start", (-hx, 0, 0), (-1, 0, 0)), ("path end", (hx, 0, 0), (1, 0, 0)), ("water in", (0, 1.35, zb), (0, 1, 0)), ("water out", (0, -1.35, zb), (0, -1, 0))], pivot="centre of the crossing on the path axis, z = 0 at the walking surface", view=dict(WV, az=-66, eye=1.5, fill=.90, ground_z=zb), close=dict(at=(0, -.6, -.45), dist=1.7, az=-72, pitch=8),
        notes="A footpath over a brook on three big lintel slabs: opening 0.62 m wide and 0.61 m high, open right through. Path 1.3 m wide along X, water along Y at z = -0.84. Set the banks against the ends of the front walls.")

@lean(.8)
def dry_wall(seed):
    b = PBuf(); L, T = 2., .42; hs = [.17, .15, .16, .12, .11, .10]; z0 = -.12; walls(b, L, hs, .13, .40, seed, z0, T, .19, joint=.018, moss=.4, rr=.026, dome=.018, proud=.014, chips=.014); H = z0 + sum(hs)
    for a, c, _, _, sid in courses(L, [1.], .065, .125, key_seed(seed, "cop"), 0, 0): r = np.random.default_rng(sid); h = r.uniform(.15, .26); block(b, (c - a - .006, T - .02 + r.uniform(-.05, .04), h), ((a + c) / 2, T / 2 + r.uniform(-.015, .015), H + h / 2 - .02), rot("y", .16 + r.uniform(-.05, .05)) @ rot("z", r.uniform(-.05, .05)), LIME, sid, r=.020, step=.06, amp=.009, chips=.014, moss=.55, grime=.6)
    block(b, (L - .001, T - .16, .06), (L / 2, T / 2, H + .005), mat=GRIT, seed=1, r=.004, step=.5, amp=0., grime=.9); ground_wet(b, .1); weather(b, .3, .5, .4, seed)
    return res(b, [box_hull(0, L, 0, T, -.12, H + .17)], clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run, front face on y = 0, z = 0 at grade", view=dict(WV, az=-118, eye=1.5, fill=.84), close=dict(at=(1., 0, .5), dist=1.4, az=-112, pitch=8), notes="Free-standing garden wall laid dry, both sides faced, 0.42 m thick and 0.87 m high, with a coping of upright leaning stones. No mortar bed: small gaps show the dark core.")

@lean(.8)
def flying_steps(seed):
    b = PBuf(); L, H, T = 3., 1.8, .50; hs = [.24, .22, .23, .20, .21, .19, .18, .17, .16]; k_ = 1.98 / sum(hs); hs = [h * k_ for h in hs]; z0 = -.18; g = np.random.default_rng(seed); bt = .07; n = 8
    walls(b, L, hs, .20, .50, seed, z0, T, .24, batter=bt, back=False, core=False, joint=.016, moss=.4, rr=.022, dome=.016, proud=.010); prism(b, ccw([(.07 + bt * z0, z0), (T + .10, z0), (T + .10, H - .01), (.07 + bt * H, H - .01)]), frame((L - .001, 0, 0), (1, 0, 0)), L - .002, GRIT, 3, grime=.85)
    for i in range(n): z = (i + 1) * H / (n + 1); x = .42 + i * .27; pr = .62 + g.uniform(-.02, .03); block(b, (.31 + g.uniform(-.015, .02), pr + .30, .115), (x, bt * z - pr / 2 + .15, z - .0575), rot("z", g.uniform(-.02, .02)) @ rot("x", .012), LIME, key_seed(seed, "st", i), r=.022, step=.06, amp=.007, freq=6, chips=.016, moss=.35, wet=.12, grime=.55)
    y0 = bt * H; coping(b, L, y0 - .06, y0 + .40, H, .10, key_seed(seed, "c"), lo=.45, hi=.78, moss=.45); ground_wet(b, .2); weather(b, .3, .45, .35, seed); [at(b, (x, bt * z - .01, z), rosette_fern, i, 7, .20) for i, (x, z) in enumerate(((.25, 1.25), (2.72, .52)))]; tufts(b, [(g.uniform(.05, 2.95), g.uniform(-.10, -.03), 0) for _ in range(12)], seed, (.10, .26))
    return res(b, [[(x, y + bt * z, z) for x in (0, L) for z in (z0, H + .1) for y in (0, T)]] + [[(.42 - .16 - .27, y, 0) for y in (-.62, 0)] + [(.42 + (n - 1) * .27 + .155, y, z) for y in (-.62, .1) for z in (H * n / (n + 1) - .12, H * n / (n + 1))] + [(.26, y, z) for y in (-.62, .05) for z in (.08, .2)]], clips=tile_clips(0, L, cap=True), module=(3, 0, 0), tiles=("x",), connections=run_con(L, 0., ("upper terrace", (2.65, .20, 1.9), (0, 1, 0))), pivot="start of the run, foot of the face on y = 0, z = 0 at the lower terrace; upper terrace at z = 1.8 on +Y", view=dict(WV, az=-116, eye=1.7, fill=.88), close=dict(at=(1.4, -.2, .9), dist=2., az=-112, pitch=8),
        notes="Terrace wall 1.8 m high with eight stone steps that stick out of the face: rise 0.20 m, run 0.27 m, 0.62 m wide, the coping is the ninth step. Collision of the stair is one ramp. Ends match from piece to piece; for a wall without steps use ORRA-0114 or repeat this one with a different length.")

@lean(.8)
def duck_walk(seed):
    b = PBuf(); L = 2.; g = np.random.default_rng(seed)
    for k, y in enumerate((-.142, .142)): beam(b, (.004, y, -.025), (L - .004, y, -.025), .268, .050, TIMBER, key_seed(seed, "p", k), up=Z, r=.007, step=.08, amp=.004, chips=.008, bow=.006, moss=.30, grime=.6); nails(b, [(x, y + q, .001) for x in (.5, 1.5) for q in (-.07, .07)], seed=k)
    for x in (.5, 1.5):
        beam(b, (x, -.34, -.095), (x, .59, -.095), .10, .085, TIMBER, key_seed(seed, "c", x), up=Z, r=.008, step=.08, amp=.004, chips=.01, moss=.3, grime=.7)
        for y, zt in ((-.27, -.055), (.545, 1.0)): bar(b, (x + (.075 if y > 0 else .07) , y, -.85), (x + (.075 if y > 0 else .07) + g.normal(0, .012), y + (.02 if y > 0 else 0), zt), .040 if y < 0 else .034, key_seed(seed, x, y), TIMBER, 10, .006, .12, moss=.25); bolt(b, (x + (.075 if y > 0 else .07), y - .038, -.095), (0, -1, 0), .008, seed)
        wrap(b, (x + .075, .562, .885), Z, .044, .007, 5, .013, key_seed(seed, "w", x))
    bar(b, (.003, .52, .90), (L - .003, .52, .90), .023, key_seed(seed, "r"), TIMBER, 9, .010, .0, moss=.1); weather(b, .4, .45, .4, seed); b.paint(lambda V, C: C + np.stack([.5 * sstep(-.10, -.5, V[:, 2]), .5 * sstep(-.12, -.45, V[:, 2]), .3 * sstep(-.1, -.5, V[:, 2]), 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, L, -.28, .28, -.14, 0), box_hull(0, L, .48, .59, .02, .95)], clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at the plank tops", view=dict(WV, az=-128, eye=1.6, fill=.84, ground_z=-.35), close=dict(at=(.6, 0, .0), dist=1.5, az=-130, pitch=18), notes="Plank walk through reeds and wet meadow: two planks on driven posts, 0.55 m wide, one pole as a hand rail 0.52 m beside the middle, so a player capsule passes. Posts reach z = -0.85; the wet ground may lie between -0.2 and -0.6.")

@lean(.8)
def clapper(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 5.6; X_ = (0., 1.92, 3.70, L); W = 1.02
    for k, (a, c) in enumerate(zip(X_[:-1], X_[1:])): t = PBuf(); block(t, (c - a - .02, W + g.uniform(-.08, .08), .215), (0, 0, 0), mat=LIME, seed=key_seed(seed, k), r=.045, step=.085, amp=.020, freq=2.6, chips=.026, bow=.012, moss=.35, wet=.08, grime=.5); t.deform(lambda V: np.c_[V[:, 0], V[:, 1] * (1 + .06 * np.sin(V[:, 0] * 2.6 + k)), V[:, 2]]); b.merge(t.xform(rot("z", g.uniform(-.018, .018)), ((a + c) / 2, g.uniform(-.03, .03), -.108 + (.022 if k == 1 else 0))))
    for i, x in enumerate(X_[1:3]):
        z = -1.35
        for j, h in enumerate((.32, .27, .24, .21, .13)):
            s = 1.10 - j * .035; ny = 2 if j in (1, 3) else 1
            for q in range(ny): l = (1.34 - j * .04) / ny; block(b, (.62 * s, l - .012, h - .006), (x + g.uniform(-.02, .02), (q - (ny - 1) / 2) * l + g.uniform(-.02, .02), z + h / 2), rot("z", g.uniform(-.05, .05)), LIME, key_seed(seed, i, j, q), r=.040, step=.08, amp=.014, freq=4, chips=.024, moss=.5, wet=.4, grime=.7)
            z += h
        blob(b, (x, .86, -1.20), (.24, .30, .26), LIME, key_seed(seed, "cut", i), 4, amp=.12, facet=.30, moss=.7, wet=.6)
    for s, x in ((-1, .16), (1, L - .16)):
        z = -1.35
        for j, h in enumerate((.42, .38, .34)): block(b, (.52, 1.26 + .06 * j, h - .008), (x + s * .04 * j, g.uniform(-.03, .03), z + h / 2), rot("z", g.uniform(-.03, .03)), LIME, key_seed(seed, "ab", s, j), r=.036, step=.09, amp=.013, freq=4, chips=.022, moss=.5, wet=.3, grime=.7); z += h
    ground_wet(b, -.55, .6); weather(b, .25, .55, .4, seed)
    return res(b, [box_hull(0, L, -.5, .5, -.23, 0)] + [box_hull(x - .34, x + .34, -.7, .7, -1.35, -.2) for x in X_[1:3]] + [box_hull(*q, -.65, .65, -1.35, -.2) for q in ((-.12, .45), (L - .45, L + .12))], module=(L, 0, 0), connections=run_con(L), pivot="start of the span on the centre line, z = 0 path level at both ends", view=dict(WV, az=-112, eye=1.5, fill=.86, ground_z=-1.05), close=dict(at=(1.9, -.4, -.3), dist=2.2, az=-118, pitch=6), notes="Old foot bridge of three single slabs on two stacked piers, 1.0 m wide, 5.6 m long, without a rail. Openings 1.3 and 1.1 m wide; stream bed at z = -1.05 to -1.35, about 0.8 m headroom for the water.")

@lean(.8)
def wire_bridge(seed):
    b = PBuf(); L, zt = 10., 1.95; hy = .40; zd = lambda x: .16 * (1 - (2 * np.asarray(x, float) / L - 1) ** 2); zc = lambda x: .98 + .84 * (2 * np.asarray(x, float) / L - 1) ** 2 + .0 * np.asarray(x, float); yc = lambda x: hy + .06 * (2 * np.asarray(x, float) / L - 1) ** 2; g = np.random.default_rng(seed); N = 11
    for i in range(N):
        x = .0 + L * i / (N - 1); x = min(max(x, .06), L - .06); z = float(zd(x)); beam(b, (x, -hy - .07, z - .082), (x, hy + .07, z - .082), .055, .055, GIRON, key_seed(seed, "x", i), up=Z, **KG)
        for s in (-1, 1): p, q = (x, s * hy, z - .11), (x, s * float(yc(x)), float(zc(x))); rod(b, p, q, .0065, IRON, seed, 7); lathe(b, [(0, -.018), (.013, -.018), (.013, 0), (0, 0)], (x, s * hy, z - .11), Z, 6, IRON, seed, closed=False); lathe(b, [(.0, -.03), (.020, -.03), (.026, 0), (.020, .03), (0, .03)], (x, s * float(yc(x)), float(zc(x))), X, 10, IRON, seed, closed=False)
    xs = np.linspace(-.12, L + .12, 34); bays = np.linspace(0, L, 6)
    for k, y in enumerate((-.215, 0, .215)):
        cut = [0.] + [q for q in ((2., 5., 8.) if k == 1 else (3.4, 6.8))] + [L]
        for j, (a, c) in enumerate(zip(cut[:-1], cut[1:])): q = np.linspace(a + .003, c - .003, max(4, int((c - a) / .45))); G = np.stack([np.stack([q, 0 * q + y + e, zd(q) - .0275 + g.uniform(-.001, .001)], 1) for e in (-.103, .103)], 1); slab_grid(b, G, .050, TIMBER, key_seed(seed, "pl", k, j), moss=.2, grime=.5)
    for s in (-1, 1):
        q = np.linspace(0, L, 31); C_ = np.stack([q, s * yc(q), zc(q)], 1); e0, e1 = A([-1.55, s * .62, -.02]), A([L + 1.55, s * .62, -.02]); tube(b, np.vstack([e0, C_[0] + (-.10, 0, .03), C_, C_[-1] + (.10, 0, .03), e1]), .0125, IRON, 8, key_seed(seed, "c", s), grime=.6)
        for h in (.42, .84): w = np.linspace(0, L, 25); tube(b, np.stack([w, s * (hy + .012 + (yc(w) - hy) * np.clip(h / np.maximum(zc(w) - zd(w), .1), 0, 1)), zd(w) + h], 1), .0055, IRON, 6, key_seed(seed, "h", s, h), grime=.5)
        for x, d in ((-.10, -1), (L + .10, 1)):
            foot, head = A([x + d * .02, s * .62, -.30]), A([x, s * .455, zt - .06]); beam(b, foot, head, .075, .075, GIRON, key_seed(seed, "t", s, x), up=X, **KG); beam(b, (x - .16 + d * .02, s * .62, -.30), (x + .16 + d * .02, s * .62, -.30), .26, .04, GIRON, seed, up=Z, **KG); lathe(b, [(0, -.05), (.05, -.05), (.05, -.03), (.034, 0), (.05, .03), (.05, .05), (0, .05)], (x, s * .455, zt - .10), Y, 16, IRON, seed, closed=False)
            block(b, (.62, .52, .50), (x + d * 1.62, s * .62, -.14), rot("z", g.uniform(-.06, .06)), LIME, key_seed(seed, "an", s, x), r=.035, step=.08, amp=.010, chips=.022, moss=.4, grime=.6); loop(b, (x + d * 1.47, s * .62, .12), .038, .011, Y, IRON, seed)
    for x in (-.10, L + .10): beam(b, (x, -.50, zt - .02), (x, .50, zt - .02), .07, .07, GIRON, seed, up=Z, **KG); [curl(b, [(x, s * .43, 1.52), (x, s * .36, 1.72), (x, s * .20, 1.86), (x, 0, 1.90)], .010, seed, GIRON, 12, .9) for s in (-1, 1)]; block(b, (.86, 1.70, .38), (x + (-.16 if x < 0 else .16), 0, -.24), mat=LIME, seed=key_seed(seed, "sill", x), r=.03, step=.09, amp=.008, chips=.02, moss=.35, grime=.6)
    weather(b, .3, .3, .3, seed); e = np.linspace(0, L, 6)
    return res(b, [[(x, y, float(zd(x)) - q) for x in (a, c) for y in (-.33, .33) for q in (0, .12)] for a, c in zip(e[:-1], e[1:])] + [[(x, s * w, float(zd(x)) + q) for x in (a, c) for w in (hy, hy + .05) for q in (0, .9)] for s in (-1, 1) for a, c in zip(e[:-1], e[1:])] + [box_hull(*q, -.86, .86, -.43, -.05) for q in ((-.69, .17), (L - .17, L + .69))] + [box_hull(x - .06, x + .06, *sorted((s * .44, s * .66)), -.05, zt) for x in (-.1, L + .1) for s in (-1, 1)] + [box_hull(x - .32, x + .32, s * .62 - .28, s * .62 + .28, -.4, .12) for x in (-1.72, L + 1.72) for s in (-1, 1)], module=(L, 0, 0), connections=run_con(L), pivot="start of the deck on the centre line, z = 0 at both ends", view=dict(WV, az=-140, eye=2.2, fill=.70, ground_z=-.9), close=dict(at=(.2, 0, 1.1), dist=2.6, az=-150, pitch=6),
        notes="Light wire bridge for one person at a time: 10 m between two green iron frames, three planks, 0.66 m wide, two hand wires on each side. The deck rises 0.16 m in the middle. Static mesh; it does not swing. Anchor stones stand 1.7 m behind the frames.")

def _gable(b, x0, x1, hy, ze, zr, seed, over=.34, ends=(False, False)):
    """Shake roof along X over a passage; eaves at y = +/-(hy + over)."""
    s_ = (zr - ze) / hy; ln = math.hypot(hy + over, s_ * (hy + over))
    for s in (-1, 1): shakes(b, (x0, 0, zr + .045), X, (0, s * 1., -s_), x1 - x0, ln, key_seed(seed, "sh", s), TIMBER, .19, (.10, .19), .4); [beam(b, (x0 + .002, s * hy * q, zr - s_ * hy * q - .01), (x1 - .002, s * hy * q, zr - s_ * hy * q - .01), .055, .040, TIMBER, key_seed(seed, "l", s, q), up=Z, **TM) for q in (.22, .62, 1.02, 1.36)]
    beam(b, (x0 + .002, 0, zr + .075), (x1 - .002, 0, zr + .075), .15, .045, TIMBER, key_seed(seed, "rg"), up=Z, **TM)
def _walkframe(b, x, hy, seed, zp=2.22, zr=2.98, w=.13, knee=True):
    for s in (-1, 1): beam(b, (x, s * hy, -.30), (x, s * hy, zp), w, w, TIMBER, key_seed(seed, "p", x, s), up=X, **TM); beam(b, (x, s * (hy + .30), zp + .02 - .30 * (zr - zp) / hy + .06), (x, 0, zr - .06), .08, .10, TIMBER, key_seed(seed, "r", x, s), up=X, **TM)
    beam(b, (x, -hy - .22, zp + .06), (x, hy + .22, zp + .06), .12, .15, TIMBER, key_seed(seed, "t", x), up=Z, **TM)
    if knee: [brace(b, [(x, s * hy, 1.60), (x, s * (hy - .10), 1.86), (x, s * (hy - .30), 2.08), (x, s * (hy - .52), 2.20)], .075, .085, TIMBER, key_seed(seed, "b", x, s), 8, 6., .5) for s in (-1, 1)]
def _walkdeck(b, x0, x1, hy, seed):
    n = int(round((x1 - x0) / .172)); g = np.random.default_rng(seed); w = (x1 - x0) / n
    for i in range(n): x = x0 + (i + .5) * w; beam(b, (x, -hy - .04 + g.uniform(-.01, .01), -.022 + g.uniform(-.002, .002)), (x, hy + .04, -.022), w - .007, .044, TIMBER, key_seed(seed, i), up=Z, r=.006, step=.10, amp=.003, chips=.006, moss=.10, grime=.55)
    for s in (-1, 1): beam(b, (x0 + .002, s * (hy - .16), -.165), (x1 - .002, s * (hy - .16), -.165), .16, .24, TIMBER, key_seed(seed, "g", s), up=Z, **TM)
def _walkside(b, x0, x1, hy, seed, h=.92):
    for s in (-1, 1):
        n = max(2, int(round((x1 - x0) / .165))); w = (x1 - x0) / n; g = np.random.default_rng(key_seed(seed, s)); beam(b, (x0, s * hy, h + .03), (x1, s * hy, h + .03), .13, .055, TIMBER, key_seed(seed, "h", s), up=Z, **TM)
        for z in (.18, .74): beam(b, (x0, s * hy, z), (x1, s * hy, z), .05, .08, TIMBER, key_seed(seed, "m", s, z), up=Z, **TM)
        for i in range(n): x = x0 + (i + .5) * w; beam(b, (x, s * (hy + .038), .05), (x, s * (hy + .038), h), w - .010, .022, TIMBER, key_seed(seed, "b", s, i), up=Y, r=.004, step=.12, amp=.002, chips=.004, grime=.5)
@lean(.7)
def covered_bay(seed):
    b = PBuf(); L, hy = 2., .80; _walkframe(b, .075, hy, seed); _walkdeck(b, 0, L, hy - .10, seed); _walkside(b, .145, L - .002, hy, seed); [beam(b, (.002, s * hy, 2.27), (L - .002, s * hy, 2.27), .12, .12, TIMBER, key_seed(seed, "pl", s), up=Z, **TM) for s in (-1, 1)]; _gable(b, 0, L, hy, 2.22, 2.98, seed); weather(b, .25, .4, .3, seed)
    return res(b, [box_hull(0, L, -.80, .80, -.28, 0), [(x, y, z) for x in (0, L) for y, z in ((-1.14, 1.92), (1.14, 1.92), (-1.14, 2.02), (1.14, 2.02), (0, 3.1), (0, 2.9))]] + [box_hull(0, L, *sorted((s * .74, s * .88)), 0, .96) for s in (-1, 1)] + [box_hull(0, .15, *sorted((s * .73, s * .87)), 0, 2.25) for s in (-1, 1)], module=(2, 0, 0), tiles=("x",), clips=tile_clips(0, L, cap=True), connections=run_con(L), pivot="start of the bay on the centre line, z = 0 at the deck", view=dict(WV, az=-130, eye=1.7, fill=.86, ground_z=-.30), close=dict(at=(.6, 0, 1.6), dist=2.4, az=-150, pitch=-4), notes="Repeating 2 m bay of the covered foot bridge: clear width 1.47 m, headroom 2.2 m, two 0.16 x 0.24 m beams below. As a bridge it carries about 6 m between supports by eye; that is a look, not a calculation.")
@lean(.7)
def covered_entry(seed):
    b = PBuf(); L, hy = 1.8, .80; _walkframe(b, .30, hy, seed, w=.17); _walkdeck(b, .16, L, hy - .10, seed); _walkside(b, .39, L - .002, hy, seed); [beam(b, (.02, s * hy, 2.27), (L - .002, s * hy, 2.27), .12, .12, TIMBER, key_seed(seed, "pl", s), up=Z, **TM) for s in (-1, 1)]; _gable(b, 0, L, hy, 2.22, 2.98, seed)
    for i, y in enumerate(np.arange(-.66, .67, .165)): zt = 2.98 - .95 * abs(y) - .03; beam(b, (.225, y, 2.36), (.225, y, zt - .05), .155, .024, TIMBER, key_seed(seed, "g", i), up=X, r=.004, step=.12, amp=.002, grime=.5)
    for s in (-1, 1): beam(b, (.03, s * 1.16, 2.98 - .95 * 1.16 + .03), (.03, 0, 2.98 + .055), .035, .17, TIMBER, key_seed(seed, "v", s), up=(0, s * .69, .72), **TM); block(b, (.62, .50, 1.05), (.30, s * (hy + .36), .18), mat=LIME, seed=key_seed(seed, "pi", s), r=.03, step=.08, amp=.008, chips=.02, moss=.4, grime=.55); block(b, (.72, .60, .11), (.30, s * (hy + .36), .755), mat=LIME, seed=key_seed(seed, "ca", s), r=.02, step=.08, amp=.005, chips=.014, moss=.5)
    block(b, (.52, 2.2, .40), (-.10, 0, -.215), mat=LIME, seed=key_seed(seed, "th"), r=.024, step=.08, amp=.006, chips=.018, moss=.25, wet=.1); hook(b, (.225, -.0, 2.24), seed, .07, .006); lp = hexlamp(b, (.205, 0, 1.76), .085, .22, seed, 6, COPPER, IRON); weather(b, .25, .4, .3, seed)
    return res(b, [box_hull(-.36, .16, -1.1, 1.1, -.4, -.012), box_hull(.16, L, -.80, .80, -.28, 0), [(x, y, z) for x in (0, L) for y, z in ((-1.14, 1.92), (1.14, 1.92), (-1.14, 2.02), (1.14, 2.02), (0, 3.1), (0, 2.9))]] + [box_hull(.22, L, *sorted((s * .72, s * .88)), 0, .96) for s in (-1, 1)] + [box_hull(.21, .39, *sorted((s * .71, s * .89)), 0, 2.25) for s in (-1, 1)] + [box_hull(-.06, .66, *sorted((s * .86, s * 1.46)), -.3, .81) for s in (-1, 1)], connections=run_con(L, 0., ("light", (.205, 0, 1.88), (0, 0, -1))), pivot="outer edge of the portal on the centre line, z = 0 at the deck; the bridge goes on along +X", view=dict(WV, az=-152, eye=1.7, fill=.84, ground_z=-.30), close=dict(at=(.2, 0, 1.9), dist=2.2, az=-160, pitch=0), notes="Entrance of the covered foot bridge: boarded gable, barge boards, two stone cheeks, threshold stone and a small lantern. Follow with CoveredWalk_Bay2m; the same piece turned by 180 degrees closes the other end.")

@lean(.8)
def switch_logs(seed):
    b = PBuf(); g = np.random.default_rng(seed); R0, R1, n, H = .22, 1.42, 5, .16; a0, a1 = -math.pi / 2, math.pi / 2; e = np.linspace(a0, a1, n + 1); P = lambda r, a, z: A([r * math.cos(a), r * math.sin(a), z])
    def slab(r0, r1, a, c, z, k):
        aa = np.linspace(a, c, 7); rr = np.linspace(r0, r1, 8); G = np.array([[P(r, q, z + .012 * float(noise3(A([[r * 3, q * 3, z]]), 8)[0]) - .012 * math.sin(math.pi * (r - r0) / (r1 - r0))) for r in rr] for q in aa]); slab_grid(b, G[::-1] if np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0])[2] < 0 else G, .20, core.EARTH, key_seed(seed, k), wet=.12, moss=.25, grime=.4)
    for k in range(n): z = (k + .0) * H + (0 if k == 0 else 0); slab(R0 - .08, R1, e[k], e[k + 1], z - .10, k)
    for k in range(1, n): a = e[k]; z = k * H; logp = [P(r, a, z - .058) for r in (R0 - .10, .75, R1 + .10)]; bar(b, logp[0], logp[-1], .062, key_seed(seed, "l", k), TIMBER, 11, .008, .04, moss=.4); [bar(b, P(r, a - .055 / r * 1.2, z - .32), P(r, a - .055 / r * 1.2, z + .0), .018, key_seed(seed, "p", k, r), TIMBER, 7, .003) for r in (.50, 1.20)]
    for y0, z, s in ((-(R0 + R1) / 2, 0., 0), ((R0 + R1) / 2, (n - 1) * H, 1)):
        w = (R1 - R0) + .08; ys = y0 - (.0 if s else 0); G = np.array([[(x, ys + v, z - .10 + .010 * math.sin(3 * x + 5 * v)) for v in np.linspace(-w / 2, w / 2, 7)] for x in np.linspace(-1.10, .02, 8)]); slab_grid(b, G, .20, core.EARTH, key_seed(seed, "arm", s), wet=.12, moss=.25, grime=.4)
    bar(b, (.0, 0, -.30), (.0, 0, 1.75), .075, key_seed(seed, "post"), TIMBER, 12, .010, .08, moss=.3)
    m = 13
    for i in range(m):
        a = a0 + .02 + (a1 - a0 - .04) * (i + .5) / m; zg = min(n - 1, int((a - a0) / (a1 - a0) * n)) * H; l = (R1 + .15) * (a1 - a0) / m; z = -.35
        while z < zg + .16: h = g.uniform(.15, .22); block(b, (.24 + g.uniform(-.03, .03), l - .012, h - .008), P(R1 + .15 + g.uniform(-.015, .015), a + g.uniform(-.01, .01), z + h / 2), rot("z", a) @ rot("x", g.uniform(-.04, .04)), LIME, key_seed(seed, "w", i, z), r=.024, step=.07, amp=.010, chips=.016, moss=.5, wet=.15, grime=.6); z += h
    for i, x in enumerate(np.arange(-1.0, 0, .30)): z = -.10; [block(b, (.29, .20, .17), (x + .15, g.uniform(-.01, .01), z + j * .175 + .08), rot("z", g.uniform(-.04, .04)), LIME, key_seed(seed, "m", i, j), r=.022, step=.07, amp=.009, chips=.015, moss=.45, grime=.6) for j in range(4)]
    weather(b, .25, .5, .4, seed); tufts(b, [tuple(P(R1 + .32, a, -.02)) for a in g.uniform(a0, a1, 14)] + [(g.uniform(-1, -.1), .05, .60) for _ in range(5)], seed, (.12, .30)); [at(b, tuple(P(R1 + .30, a, -.03)), rosette_fern, i) for i, a in enumerate((-1.1, .3, 1.2))]
    hulls = [[tuple(P(r, a, z)) for r in (.15, R1) for a in (e[k], (e[k] + e[k + 1]) / 2, e[k + 1]) for z in (k * H - .25, k * H)] for k in range(n)] + [box_hull(-1.1, 0, -R1 - .04, -.14, -.25, 0), box_hull(-1.1, 0, .10, R1 + .04, .30, (n - 1) * H), box_hull(-1., 0, -.10, .10, -.1, .58), disc_hull(.08, -.3, 1.75, 6)] + [[tuple(P(r, a, z)) for r in (R1 + .03, R1 + .27) for a in np.linspace(a0 + math.pi * q / 6, a0 + math.pi * (q + 1) / 6, 3) for z in (-.35, min(n - 1, int((q + .5) / 6 * n)) * H + .18)] for q in range(6)]; ym = round((R0 + R1) / 2, 3)
    return res(b, hulls, connections=[("lower path", (-1.1, -ym, 0), (-1, 0, 0)), ("upper path", (-1.1, ym, round((n - 1) * H, 3)), (-1, 0, 0))], pivot="turning post on the ground, z = 0 at the lower path; the hillside lies towards -X", view=dict(WV, az=-122, eye=2.3, fill=.62), close=dict(at=(.6, 0, .4), dist=2.2, az=-30, pitch=18), notes="Hairpin of a footpath, 1.2 m wide: five earth steps held by logs turn round an old post and climb 0.64 m; low dry stone edge on the outside. Lower and upper path both leave towards -X, 1.64 m apart.")

@lean(.8)
def bench_landing(seed):
    b = PBuf(); g = np.random.default_rng(seed); W, T, H, n, D = 1.2, .30, .165, 4, 1.7; x = 0.; z = 0.; xl = n * T; X1 = 2 * n * T + D; pads = []
    def flight(x0, z0, k0):
        for i in range(n):
            y = -W / 2; ws = split_len(W, .48, .76, g); zt = z0 + (i + 1) * H; d = T + .06
            for k, w in enumerate(ws): block(b, (w - .010, d, H + .03), (x0 + i * T + d / 2, y + w / 2, zt - (H + .03) / 2 + g.uniform(-.003, .003)), rot("z", math.pi / 2), LIME, key_seed(seed, k0, i, k), r=.018, step=.06, amp=.005, freq=6, chips=.014, moss=.30, wet=.15, grime=.55); y += w; pads.extend([(x0 + i * T + T - g.uniform(0, .02), y - g.uniform(0, w), zt) for _ in range(2)])
    flight(0, 0, 0); flight(xl + D, n * H, 1); lz = n * H; lay_slabs(b, [(rect(a, c, y, y + h), key_seed(seed, "fl", j, i)) for j, (y, h) in enumerate(((-.60, .42), (-.18, .40), (.22, .38))) for i, (a, c) in enumerate(zip(*(lambda e: (e[:-1], e[1:]))(np.r_[xl + .06, xl + .06 + np.cumsum(split_len(D - .06, .45, .75, np.random.default_rng(key_seed(seed, j))))])))], z=lz, thick=.07, moss=.25)
    prism(b, ccw([(0.02, -.25), (X1, -.25), (X1, 2 * n * H - .045), (xl + D + .02, lz - .03), (xl + .02, lz - .03), (.02, -.03)]), frame((0, -W / 2 + .02, 0), (0, -1, 0)), W - .04, GRIT, 4, grime=.8); [side_face(b, X1, W / 2 - .008, q, lambda x: (min(x / T * H, lz) if x < xl + D else lz + (x - xl - D) / T * H) - (.03 if x < xl or x > xl + D else .06), key_seed(seed, "sf", q)) for q in (-1, 1)]; moss_pads(b, pads, seed, .012, .04)
    y0 = W / 2; bx0, bx1 = xl + .12, xl + D - .12                    # niche with a seat on the wall side
    for x_ in (bx0 + .10, bx1 - .10): block(b, (.15, .36, .40), (x_, y0 + .19, lz + .20), mat=LIME, seed=key_seed(seed, "bl", x_), r=.02, step=.06, amp=.005, chips=.012, moss=.3)
    block(b, (bx1 - bx0 + .02, .44, .085), ((bx0 + bx1) / 2, y0 + .20, lz + .44), mat=LIME, seed=key_seed(seed, "seat"), r=.022, step=.07, amp=.004, chips=.012, moss=.2, grime=.45); wall_face(b, frame((0, y0 + .42, 0), (0, -1, 0)), courses(D, [.21, .19, .20, .18, .18], .24, .46, key_seed(seed, "bk"), 0, lz - .02, False, xl), depth=.20, moss=.3, rr=.018, dome=.010); block(b, (D - .02, .16, .97), (xl + D / 2, y0 + .56, lz + .465), mat=GRIT, seed=2, r=.004, step=.5, amp=0.)
    for x_, k in ((xl + .06, 0), (xl + D - .06, 1)): z_ = lz - .02; [block(b, (.12, .46, h - .008), (x_, y0 + .23, z_ + sum((.32, .30, .32)[:j]) + h / 2), mat=LIME, seed=key_seed(seed, "ch", k, j), r=.016, step=.06, amp=.004, chips=.012, moss=.3) for j, h in enumerate((.32, .30, .333))]; block(b, (.088, .42, .95), (x_, y0 + .23, z_ + .495), mat=GRIT, seed=key_seed(seed, "cb", k), r=.003, step=.5, amp=0., grime=.8)      # mortar in the bed joints
    lay_slabs(b, [(rect(xl + .12, xl + D - .12, y0 - .0, y0 + .42), key_seed(seed, "nf"))], z=lz, thick=.06, moss=.3); prism(b, ccw(rect(xl, xl + D, y0 - .02, y0 + .62)), ((0, 0, lz - .05), np.eye(3)), .5, GRIT, 2, grime=.8); block(b, (D + .10, .62, .10), (xl + D / 2, y0 + .32 + .10, lz + .985), mat=LIME, seed=key_seed(seed, "cop"), r=.02, step=.08, amp=.005, chips=.014, moss=.45)
    hr = [(.12, -W / 2 + .06, .92), (xl + .05, -W / 2 + .06, lz + .90), (xl + D - .05, -W / 2 + .06, lz + .90), (X1 - .10, -W / 2 + .06, 2 * lz + .90)]; tube(b, A(hr), .019, GIRON, 10, seed)
    for p, zg in zip((hr[0], hr[1], ((hr[1][0] + hr[2][0]) / 2, hr[1][1], hr[1][2]), hr[2], hr[3]), (H, lz, lz, lz, 2 * lz)): lathe(b, [(0, 0), (.030, 0), (.030, .012), (.014, .03), (.012, p[2] - zg - .03), (.026, p[2] - zg - .012), (.030, p[2] - zg), (.026, p[2] - zg + .020), (0, p[2] - zg + .03)], (p[0], p[1], zg), Z, 12, GIRON, seed, closed=False)
    weather(b, .3, .4, .3, seed); at(b, (xl + .22, y0 + .02, lz), rosette_fern, seed, 7, .18)
    return res(b, [[(x_, y, z_) for y in (-.6, .6) for x_, z_ in ((-.30, 0), (xl - T, lz), (xl, lz), (xl, -.25), (-.3, -.05))], box_hull(xl, xl + D, -.6, y0 + .02, -.2, lz), [(x_, y, z_) for y in (-.6, .6) for x_, z_ in ((xl + D - T, lz), (X1 - T, 2 * lz), (X1, 2 * lz), (X1, lz - .3), (xl + D - T, lz - .1))], box_hull(xl + .12, xl + D - .12, y0 - .02, y0 + .42, lz, lz + .48), box_hull(xl, xl + D, y0 + .42, y0 + .72, lz - .2, lz + 1.03), box_hull(xl, xl + .12, y0, y0 + .46, lz, lz + .94), box_hull(xl + D - .12, xl + D, y0, y0 + .46, lz, lz + .94), box_hull(.1, X1 - .08, -.58, -.52, 0, .02)][:-1] + [bar_hull(hr[i], hr[i + 1], .05, .05) for i in range(3)], module=(round(X1, 3), 0, round(2 * lz, 3)), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(X1, 3), 0, round(2 * lz, 3)), (1, 0, 0))], pivot="foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade; house wall side on +Y", view=dict(WV, az=-128, eye=2.2, fill=.80), close=dict(at=(2.0, .5, 1.1), dist=2.3, az=-112, pitch=8),
        notes="Lane stair 1.2 m wide with a resting place: 4 steps, a landing of 1.7 m with a stone seat in a wall niche, 4 steps. Rise 0.165 m, total 1.32 m. The niche needs 0.72 m of depth behind the wall line at y = 0.6; iron hand rail on the open side.")
