"""Wet coastal versions, ORRA-1601 to 1620: water is led off, caught or held back on purpose."""
from way_more import *
from orra_vault import lining

@lean(.7)
def sea_road(seed):
    b = PBuf(); L, W, gw = 4., 2., .235; a = math.radians(58); d = A([math.cos(a), math.sin(a)]); n = A([math.sin(a), -math.cos(a)]); c0 = float(n @ (2., 0.)); dist = lambda x, y: np.asarray(x) * n[0] + np.asarray(y) * n[1] - c0
    ends = lambda x: sstep(0, .7, np.asarray(x, float)) * sstep(4., 3.3, np.asarray(x, float)); zf = lambda x, y: ends(x) * (.022 - .070 * np.exp(-(np.abs(dist(x, y)) / .62) ** 1.7)) + R1.road_undulation(np.asarray(x, float) - 2., np.asarray(y, float))
    wet = lambda x, y: .10 + .62 * math.exp(-(abs(float(dist(x, y))) / .5) ** 2); bedz(b, 0, L, -W, W, lambda x, y: zf(x, y) - .055 * sstep(gw + .03, gw - .04, np.abs(dist(x, y))), .05, wet=.3, d=.016)
    cobb(b, L, .150, 101, zf, [[(n, c0 - gw), ((0, 1), W), ((0, -1), W)], [(-n, -c0 - gw), ((0, 1), W), ((0, -1), W)]], n=8, wetf=wet, matf=lambda x, y: BASALT if (int(x * 977 + y * 577) % 11) == 0 else SETT, calm_rim=True)
    g = np.random.default_rng(seed); s0, s1 = -W / d[1] - .35, W / d[1] + .35
    for side in (-1, 1):
        s = s0 + (.0 if side < 0 else -.18)
        while s < s1:
            l = g.uniform(.34, .56); e, f_ = (s + .004, s + l - .004), sorted((side * .004, side * (gw - .004))); p = A([(2., 0.) + d * u + n * v for u, v in ((e[0], f_[0]), (e[1], f_[0]), (e[1], f_[1]), (e[0], f_[1]))]); p = ccw(p); p = clip_poly(p, (0, 1), W); p = clip_poly(p, (0, -1), W) if p is not None else None; s += l
            if p is None or poly_area(p) < .008: continue
            c = poly_centroid(p); t = PBuf(); core.stone(t, p - c, core.GROUND, 0, .07, LIME, key_seed(seed, side, s), .05, rr=.010, dome=-.004, amp=.003, corner=.014, tilt=0., chips=.008, back=False, moss=.45, wet=.65); b.merge(t.deform(lambda V: np.c_[V[:, 0] + c[0], V[:, 1] + c[1], V[:, 2] - .016 + zf(V[:, 0] + c[0], V[:, 1] + c[1]) - .022 * (1 - np.clip(np.abs(dist(V[:, 0] + c[0], V[:, 1] + c[1])) / gw, 0, 1))]))
    even(b); b.paint(lambda V, C: C + np.stack([0 * V[:, 0], .30 * np.exp(-(dist(V[:, 0], V[:, 1]) / .32) ** 2), .22 * np.exp(-(dist(V[:, 0], V[:, 1]) / .3) ** 2), 0 * V[:, 0]], 1))
    g0 = lambda y, o: 2. + (y * d[0] / d[1]) + o / math.sin(a); hulls = []
    for o0, o1, z0, z1 in ((-1.0, -.10, .015, -.075), (-.10, .10, -.080, -.080), (.10, 1.0, -.075, .015)): hulls.append([(g0(y, o), y, z) for y in (-W, W) for o, zt in ((o0 * .62, z0), (o1 * .62, z1)) for z in (zt, -.2)])
    hulls += [[(x, y, z) for y in (-W, W) for x, zt in ((x0 if y < 0 else x1, .015), (xe, .0)) for z in (zt, -.2)] for x0, x1, xe in ((g0(-W, -.62), g0(W, -.62), 0.), (g0(-W, .62), g0(W, .62), L))]
    return res(b, hulls, clips=tile_clips(0, L, -W, W), module=(4, 0, 0), tiles=("x",), connections=run_con(L, 0., ("gutter mouth", (g0(W, 0), W, -.09), (0, 1, 0))), pivot="start of the run on the centre line, z = 0 at both ends", view=dict(WV, az=-150, eye=2.6, fill=.62, ground_z=-.10), close=dict(at=(2., 0, -.03), dist=2.0, az=-150, pitch=30),
        notes="Road 4 m wide whose paving falls from both ends to a gutter that crosses it at 58 degrees, 90 mm deep and wide enough for a cart wheel to roll through without a jolt. Water leaves at (3.25, 2.0). Both ends are level, so it goes between the pieces of ORRA-0101, 2101 and 2601. Mirror it with scale Y = -1 for the other direction.")

@lean(.8)
def pierced_walk(seed):
    b = PBuf(); L, W, h = 2., 1., .15; zf = lambda x, y: -.018 * (1 - np.clip(np.abs(np.asarray(y, float)) / W, 0, 1)) + 0 * np.asarray(x, float); field(b, 0, L, -W, W, .12, lambda X_, Y_: zf(X_, Y_) - .024 - .10 * (np.abs(Y_) < h - .01), GRIT, lambda X_, Y_, Z_: np.stack([.3 + .6 * (np.abs(Y_) < h), .35 + 0 * X_, .6 + .3 * (np.abs(Y_) < h), .5 + 0 * X_], -1), skirt=.10, ys=np.r_[np.linspace(-W, -h, 8), np.linspace(-h + .012, h - .012, 3), np.linspace(h, W, 8)])
    for s in (-1, 1): P = rows_(L, h, W, (.36, .27, .22), .36, .74, key_seed(4821, s)); P = [(p if s > 0 else ccw(p * (1, -1)), i) for p, i in P]; flags(b, P, zf, wet=.2, moss=.25)
    x = 0.
    for k, l in enumerate((.68, .64, .68)): pierced(b, x + .004, x + l - .004, -h + .004, h - .004, -.020, 3, .062, .026, .075, key_seed(seed, "p", k), mat=GREY, wet=.6, moss=.35); x += l
    b.paint(lambda V, C: C + np.stack([.45 * np.exp(-(V[:, 1] / .34) ** 2), .22 * np.exp(-(V[:, 1] / .3) ** 2), .2 * np.exp(-(V[:, 1] / .25) ** 2), 0 * V[:, 0]], 1)); even(b, .55)
    return res(b, [box_hull(0, L, -W, -.3, -.12, -.005), box_hull(0, L, -.3, .3, -.14, -.016), box_hull(0, L, .3, W, -.12, -.005)], clips=tile_clips(0, L, -W, W), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at both side edges (place at z = 0.12 behind a kerb)", view=dict(WV, az=-155, eye=2.1, fill=.66, ground_z=-.13), close=dict(at=(1., 0, -.03), dist=1.2, az=-140, pitch=34),
        notes="Pavement 2 m wide that falls 18 mm to a middle row of pierced stones over a covered drain. The slots are 52 mm wide and 124 mm long, across the walking direction. Dark drain bed included, no hole needed in the ground. Meets ORRA-0102 at the outer edges.")

@lean(.7)
def dry_table(seed):
    b = PBuf(); L, W = 4., 2.; X0, X1, d0 = 1.02, 2.98, .30; pr = lambda x: .050 * sstep(X0, X0 + .26, x) * sstep(X1, X1 - .26, x) - .018 * sstep(.35, X0 - .1, x) * sstep(X0 + .10, X0, x) - .018 * sstep(3.65, X1 + .1, x) * sstep(X1 - .10, X1, x); zf = lambda x, y: pr(np.asarray(x, float)) + 0 * np.asarray(y, float); wt = lambda x, y: .25 + .4 * float(sstep(.1, .75, x) * sstep(3.9, 3.25, x)) + .15 * math.sin(3 * y + x)
    for a, c in ((0, X0 - d0), (X1 + d0, L)): bedz(b, a, c, -W, W, zf, .12, wet=.6); setts(b, a, c, 5, -W, W, zf, key_seed(4831, "s"), .16, .24, wetf=wt, moss=.16, k=9)
    bedz(b, X0, X1, -W, W, zf, .10, wet=.15)
    for k, (a, c) in enumerate(((X0 - d0, X0), (X1, X1 + d0))): bardrain(b, a, c, -W, W, key_seed(seed, "d", k), z=-.016, along="y", mat=GREY, wet=.6)
    cols = [(X0, X0 + .26)] + pairs(np.linspace(X0 + .26, X1 - .26, 4)) + [(X1 - .26, X1)]; P = []
    for k, (a, c) in enumerate(cols):
        y = -W
        for l in split_len(2 * W, .42, .80, np.random.default_rng(key_seed(4832, k))): P.append((rect(a, c, y, y + l), key_seed(4832, k, y))); y += l
    flags(b, P, zf, wet=.10, moss=.14, thick=.06); g = np.random.default_rng(seed)
    for k in range(11): y = -W + (k + .5) * 2 * W / 11; [block(b, (.20, .020, .010), (x, y + g.normal(0, .003), float(pr(x)) + .003), rot("y", -s * .19), LIME, key_seed(seed, "rib", k, x), r=.004, step=(.1, .03, .03), amp=.0006, chips=.003, grime=.3) for x, s in ((X0 + .13, 1), (X1 - .13, -1))]
    even(b, .5)
    return res(b, [box_hull(0, X0 - d0, -W, W, -.18, -.006), box_hull(X0 - d0, X0, -W, W, -.18, -.016), box_hull(X1, X1 + d0, -W, W, -.18, -.016), box_hull(X1 + d0, L, -W, W, -.18, -.006), [(x, y, z) for y in (-W, W) for x, z in ((X0, -.18), (X1, -.18), (X0, -.005), (X1, -.005), (X0 + .26, .05), (X1 - .26, .05))]], clips=tile_clips(0, L, -W, W), module=(4, 0, 0), tiles=("x",), connections=run_con(L, 0., ("walk left", (2, W, .05), (0, 1, 0)), ("walk right", (2, -W, .05), (0, -1, 0))), pivot="start of the run on the centre line of the road, z = 0 at both ends", view=dict(WV, az=-150, eye=2.7, fill=.62, ground_z=-.04), close=dict(at=(1.05, 0, .0), dist=1.8, az=-160, pitch=28),
        notes="Crossing that stays dry: a flagged table 1.44 m wide and 50 mm high between two drains of stone bars (26 mm gaps, 0.30 m wide) that catch the water of the street on both sides. Side slopes 1:5 over 0.26 m with grip ribs for wheels. People cross along Y; put lowered kerbs (ORRA-1609 or 0109) at both ends.")

def _rubble_z(X_, Y_, end=False):
    X_, Y_ = np.asarray(X_, float), np.asarray(Y_, float); base = -.075 * np.clip((Y_ + 2) / 3.4, 0, 1) ** 1.2; rill = 0 * X_
    for k in range(3): xc = -1.35 + k * 1.33; u = (Y_ + 1.5) / 2.9; q = (X_ - xc - .55 * u - .07 * np.sin(5 * u + k) + 2) % 4 - 2; rill = rill - .042 * np.exp(-(q / (.055 + .05 * u)) ** 2) * sstep(0., .35, u) * sstep(1.08, .9, u)
    z = base + rill + .010 * pnoise_xy(X_, Y_, 4., 6, 4841, 3, 4.) * sstep(-2., -1.7, Y_) - .07 * sstep(1.28, 1.40, Y_) * sstep(2.0, 1.92, Y_)
    if end: k = sstep(-.6, 1.9, X_); z = z * (1 - k) + gravel_z(X_, Y_) * k
    return z
@lean(.75)
def rubble_lane(seed, end=False):
    c = PBuf(); g = np.random.default_rng(seed); zf = lambda X_, Y_: _rubble_z(X_, Y_, end); xe = .55 if end else 2.
    field(c, -2, 2, -2, 2, .05, zf, core.GRAVEL, lambda X_, Y_, Z_: np.stack([.10 + .65 * sstep(-.03, -.10, Z_) + .3 * sstep(.4, 1.3, Y_), .55 * sstep(-1.4, -1.9, Y_) * np.clip(.6 + pnoise_xy(X_, Y_, 4., 9, 4842, 2, 4.), 0, 1), .2 + .35 * sstep(-.02, -.09, Z_), .5 + 0 * X_], -1), skirt=.12); scatter_pebbles(c, 260, 4., 3.2, zf, key_seed(4843), .008, .034, dens=lambda x, y: .3 + .7 * float(sstep(-.4, 1.2, y)))
    k = 0; ed = pairs(cuts(4., .36, .62, 4844)) if not end else pairs(np.r_[cuts(2.5, .36, .62, 4844)])
    for a, e in ed:                                                                                # edging slabs on both sides of the trench
        for y, w, h in ((1.345, .085, .05), (1.955, .085, .11)): r = np.random.default_rng(key_seed(4845, k)); k += 1; block(c, (e - a - .012, w + r.uniform(-.01, .01), .26), ((a + e) / 2 - 2, y, -.09 + h / 2 - .13 + .045 + r.uniform(-.008, .008)), rot("x", r.uniform(-.03, .03)), LIME, key_seed(4846, k), r=.016, step=(.07, .05, .07), amp=.006, chips=.012, moss=.45, wet=.35, grime=.6)
    q = 0
    for lay in range(2):                                                                            # the washed stones in the trench
        x = -2.
        while x < xe - .10:
            for y in np.linspace(1.45, 1.85, 3 + lay):
                r = np.random.default_rng(key_seed(4847, lay, q)); q += 1; s = r.uniform(.050, .078); px, py = x + r.uniform(-.02, .02) + (.06 if lay else 0), y + r.uniform(-.03, .03); pz = -.150 + lay * .060 + r.uniform(-.01, .012); rad = (s * r.uniform(.95, 1.3), s, s * r.uniform(.6, .85)); mt = (LIME, LIME, BASALT, GREY)[int(r.integers(4))]
                for ox in ((0, 4.) if not end and px < -1.86 else (0, -4.) if not end and px > 1.86 else (0,)): blob(c, (px + ox, py, pz), rad, mt, key_seed(4848, lay, q), 1 + lay, amp=.14, freq=1.4, facet=.30, wet=.45, moss=.22 if lay else .4, grime=.6, spin=False)
            x += .125
    if end:                                                                                         # headstone with the pipe that takes the water on
        block(c, (.20, .74, .42), (.62, 1.65, -.16), mat=LIME, seed=key_seed(seed, "h"), r=.022, step=.06, amp=.006, chips=.016, moss=.4, wet=.3, grime=.6); core_ = PBuf(); lathe(core_, [(.085, 0), (.118, 0), (.118, .05), (.085, .05)], (.522, 1.65, -.055), -X, 28, core.IRON, 3, grime=.9); lathe(core_, [(0, .0), (.086, .0), (.086, .03), (0, .03)], (.522, 1.65, -.055), -X, 24, GRIT, 3, closed=False, grime=1., wet=1.); c.merge(core_)
    P = [(x, y, float(np.ravel(zf(np.array([x]), np.array([y])))[0])) for x, y in [(g.uniform(-1.92, 1.92), g.uniform(-1.97, -1.62)) for _ in range(16)] + ([(g.uniform(-1.9, xe - .1), g.choice([1.27, 1.98])) for _ in range(9)])]; tufts(c, P, seed, (.06, .20)); b = PBuf().merge(c.xform(np.eye(3), (2, 0, 0))); wetzone(b, -.06, -.16, .35, .15, .2)
    hs = [[(x, y, z) for x in (0, 4) for y, zt in ((-2, 0.), (1.30, -.078)) for z in (zt, -.25)], box_hull(0, 4, 1.30, 2., -.3, -.07)] if not end else [[(x, y, z) for x, y, zt in ((0, -2, 0.), (0, 1.3, -.078), (4, -2, 0.), (4, 1.3, -.005)) for z in (zt, -.25)], box_hull(0, 2.5, 1.30, 2., -.3, -.07), box_hull(2.5, 2.74, 1.27, 2.0, -.3, .05), [(x, y, z) for x, zt in ((2.74, -.05), (4, -.01)) for y in (1.3, 2.) for z in (zt, -.3)]]
    return res(b, hs, clips=tile_clips(0, 4, -2, 2.0), module=(4, 0, 0), tiles=() if end else ("x",), connections=run_con(4), pivot="start of the run on the centre line, z = 0 at the high side edge (y = -2)", view=dict(WV, az=-150, eye=2.7, fill=.62, ground_z=-.16), close=dict(at=(1.6, 1.2, -.05), dist=2.2, az=-140, pitch=26),
        notes=("Last piece of the drained lane: the trench stops at a headstone with an iron pipe and the surface turns into the profile of ORRA-0104_GravelLane at x = 4. " if end else "Lane on wet ground: the whole surface falls 75 mm to one side, rain has cut three rills into it, and a trench 0.6 m wide filled with washed stones between edging slabs takes the water away. Repeats every 4 m. ") + "The end piece leads over to ORRA-0104 and 2604; the start of another run is the same piece turned by 180 degrees and mirrored.")

def _bundle(b, x0, x1, y, z, R, seed, n=17):
    r = np.random.default_rng(seed); xs = np.linspace(x0, x1, 9)
    for i in range(n):
        t, q = i * 2.4, R * math.sqrt((i + .5) / n) * .92; rr = r.uniform(.011, .017); ph = r.uniform(0, 6.28); w = np.sin(np.pi * (xs - x0) / (x1 - x0)) * .010; tube(b, np.stack([xs, y + q * math.cos(t) + w * np.sin(xs * 5 + ph), z + q * math.sin(t) + w * np.cos(xs * 4 + ph)], 1), rr, TIMBER, 6, key_seed(seed, i), caps=False, amp=.0025, freq=9, moss=.25, wet=.35, grime=.7); v = b.V[-1]; m = len(v) // 9; v[-m:, 1:] = v[:m, 1:]                      # both ends alike, so bundles run on
    for x in np.linspace(x0, x1, 5)[:-1] + (x1 - x0) / 8: wrap(b, (x, y, z), X, R + .012, .007, 2.0, .018, key_seed(seed, "w", x), TIMBER)
@lean(.85)
def fascine_path(seed):
    b = PBuf(); L, W, zg = 2., 1.3, -.42; g = np.random.default_rng(seed); zf = lambda X_, Y_: R1.earth_z(X_ - 1, Y_) * sstep(.80, .60, np.abs(Y_)) - .035 * sstep(.52, .74, np.abs(Y_))
    field(b, 0, L, -.76, .76, .035, zf, core.EARTH, lambda X_, Y_, Z_: np.stack([.55 * sstep(-.02, -.055, Z_) + .15, .45 * sstep(.42, .70, np.abs(Y_)), .2 + 0 * X_, .5 + 0 * X_], -1), skirt=.10); prism(b, rect(.001, L - .001, -.66, .66), ((0, 0, -.10), np.eye(3)), .42, core.EARTH, 3, wet=.7, grime=.8)
    for s in (-1, 1):
        for k, (y, z, R) in enumerate(((.755, -.085, .088), (.845, -.255, .100))): _bundle(b, 0, L, s * y, z, R, key_seed(4851, s, k))
        for k, x in enumerate((.25, .92, 1.58)): y = s * (.960 + g.uniform(-.01, .01)); bar(b, (x, y + s * .05, -.80), (x + g.normal(0, .02), y - s * .075, .035 + g.uniform(-.03, .04)), .034, key_seed(seed, "p", s, k), TIMBER, 9, .006, .15, moss=.35, wet=.2, grime=.7)
        field(b, 0, L, .60 if s > 0 else -1.30, 1.30 if s > 0 else -.60, .10, lambda X_, Y_: zg + .03 * pnoise_xy(X_, Y_, L, 5, 4853, 2, L) - .05 * sstep(1.05, 1.28, np.abs(Y_)), core.EARTH, lambda X_, Y_, Z_: np.stack([.9 + 0 * X_, .3 + 0 * X_, .5 + 0 * X_, .4 + 0 * X_], -1), skirt=.30)
    tufts(b, [(g.uniform(.08, 1.92), s * g.uniform(.99, 1.24), zg - .02) for s in (-1, 1) for _ in range(9)], seed, (.28, .55), ("grass_river", "grass_coast"), (8, 15), .05); tufts(b, [(g.uniform(.08, 1.92), s * g.uniform(.60, .68), -.03) for s in (-1, 1) for _ in range(6)], seed + 1, (.06, .14)); wetzone(b, -.15, -.40, .45, .25, .3)
    return res(b, [box_hull(0, L, -.70, .70, -.6, -.022), *[[(x, s * y, z) for x in (0, L) for y, z in ((.68, -.02), (.80, -.02), (.95, -.25), (.95, -.6), (.68, -.6))] for s in (-1, 1)]], clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 like the side edges of ORRA-0105; marsh ground at z = -0.42", view=dict(WV, az=-145, eye=1.7, fill=.70, ground_z=-.47), close=dict(at=(1, -.75, -.08), dist=1.6, az=-130, pitch=20),
        notes="Trodden path 1.3 m wide on a low bank over marsh: two layers of tied brushwood bundles hold each side, with stakes driven in front. The path surface carries on the wear line of ORRA-0105_EarthPath_A. Reaches 0.6 m below the path so it can stand in shallow water. The grass has wind data.")

@lean(.7)
def runnel_steps(seed):
    b = PBuf(); g = np.random.default_rng(seed); n, T, H, Y0, Y1 = 8, .36, .16, -.98, .62; L = n * T; pads = steps(b, 0, 0, n, T, H, Y0, Y1, seed, moss=.45, wet=.35); flight_core(b, 0, 0, n, T, H, Y0, Y1 + .55, -.40)
    for i in range(n):                                                                              # stepped runnel: one hollowed stone per step
        x, z = i * T, (i + 1) * H; c = PBuf(); block(c, (T + .055, .34, .20), (x + T / 2 + .018, .795, z - .115), mat=LIME, seed=key_seed(seed, "r", i), r=.014, step=(.05, .034, .07), amp=.004, chips=.010, moss=.5, wet=.8, grime=.6)
        b.merge(c.deform(lambda V, x=x, z=z: np.c_[V[:, :2], V[:, 2] - .075 * np.clip(np.sin(np.pi * np.clip((V[:, 1] - .655) / .28, 0, 1)), 0, 1) ** .7 * (V[:, 2] > z - .10) * (.62 + .38 * np.sin(np.pi * np.clip((V[:, 0] - x + .01) / T, 0, 1)))]))
        block(b, (T + .02, .15, .34), (x + T / 2, 1.045, z - .06), rot("z", g.uniform(-.01, .01)), LIME, key_seed(seed, "c", i), r=.018, step=(.07, .05, .07), amp=.005, chips=.014, moss=.4, wet=.25, grime=.55); pads += [(x + g.uniform(.03, .33), .985, z + .01), (x + g.uniform(.03, .33), .62, z)]
    [block(b, (.36, .50, .22), (x, .87, z), mat=LIME, seed=key_seed(seed, "e", k), r=.018, step=.06, amp=.005, chips=.012, moss=.45, wet=.7) for k, (x, z) in enumerate(((-.19, -.145),))]; moss_pads(b, pads, seed, .014, .045)
    for y, t in ((Y0 + .02, -1), (1.10, 1)): side_face(b, L, abs(y - .02) if t < 0 else y, t, lambda x: x / T * H + (.0 if t < 0 else .02), key_seed(seed, "f", t), z0=-.40, wet=.2)
    P = [(-.10, 0.), (1.44, 4 * H), (2.80, 8 * H)]; Pt = []
    for k, (x, z) in enumerate(P):                                                                  # stone posts with a chain on the open side
        t = PBuf(); octa(t, .105, -.02, .92, key_seed(seed, "o", k), LIME, .03, moss=.35, wet=.1); [block(t, (.27, .27, q1 - q0 - .008), (0, .0, (q0 + q1) / 2), mat=LIME, seed=key_seed(seed, "pb", k, q0), r=.018, step=.07, amp=.005, chips=.012, moss=.4, wet=.2, grime=.55) for q0, q1 in pairs(np.linspace(-z - .40, .0, 2 + int((z + .4) / .36)))]; lathe(t, [(0, .92), (.075, .92), (.110, .945), (.112, .985), (.07, 1.03), (0, 1.045)], n=8, mat=LIME, seed=k, closed=False, moss=.3); b.merge(t.xform(np.eye(3), (x, Y0 - .13, z))); Pt.append(A([x, Y0 - .13, z + .80]))
    for p, q in zip(Pt[:-1], Pt[1:]): u = unit(q - p); [ring_bolt(b, c + s * u * .10, s * u, key_seed(seed, "rb", c[0], s), .034, .007) for c, s in ((p, 1), (q, -1))]; chainline(b, p + u * .165 - Z * .03, q - u * .165 - Z * .03, .13, .0085, key_seed(seed, "ch", p[0]))
    ferns(b, [(.30, 1.14, -.05), (1.62, 1.14, .52), (2.5, 1.12, .95)], seed, 7, .24); weather(b, .35, .5, .3, seed); b.paint(lambda V, C: C + np.stack([.6 * np.exp(-((V[:, 1] - .80) / .13) ** 4), .25 * np.exp(-((V[:, 1] - .80) / .18) ** 4), 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [flight_hull(0, 0, n, T, H, Y0, .98, -.40), [(x, y, z) for y in (.97, 1.12) for x, z in ((0, .27), (L, n * H + .11), (L, -.4), (0, -.4))]] + fence_hulls([(P[0][0], Y0 - .13, 0), (P[1][0], Y0 - .13, P[1][1]), (P[2][0], Y0 - .13, P[2][1])], .95, .10, -.4), module=(round(L, 3), 0, round(n * H, 3)), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(L, 3), 0, round(n * H, 3)), (1, 0, 0))], pivot="foot of the flight on the walking line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-192, eye=2.0, fill=.88, ground_z=-.02), close=dict(at=(1.1, .6, .55), dist=1.8, az=-172, pitch=30),
        notes="Steps 1.6 m wide (y -0.98 to 0.62), 8 risers of 0.16 m, treads 0.36 m, with a stepped water runnel along the wall side: every step has a hollowed stone that spills into the next. Octagonal posts and a chain guard the open side. The foot slab leads the water to a drain or gutter. Chain flights at the point `top`. Water is not modelled, only the wet surface. Collision is one ramp through the nosings.")

def _scupper(b, L, seed, mouths):
    """Gutter and kerb with openings through the kerb, straight along X."""
    kd_bed(b, L, 0, int(L / .25) | 1)
    for k, (a, c) in enumerate(pairs(cuts(L, .40, .52, seed))): gutter(b, a, c, key_seed(seed, "g", k))
    x = 0.; m = .42
    for j, xm in enumerate(list(mouths) + [None]):
        e = xm - m / 2 if xm is not None else L; [kerb(b, x + a, x + c, key_seed(seed, "k", j, a)) for a, c in pairs(cuts(e - x, .38, .60, key_seed(seed, "kc", j)))]
        if xm is None: break
        kerb(b, e, xm + m / 2, key_seed(seed, "li", j), z0=.052, r=.012, mat=GREY); [kerb(b, *q, key_seed(seed, "ft", j, q[0]), z0=-.16, h=.050, r=.008, mat=GREY) for q in ((e, e + .062), (xm + m / 2 - .062, xm + m / 2))]; rod(b, (xm + .004, CH + .045, -.05), (xm + .004, CH + .045, .058), .012, core.IRON, 3)
        prism(b, rect(e + .05, xm + m / 2 - .05, KD - .035, KD - .006), ((0, 0, .054), np.eye(3)), .20, GRIT, 5, grime=1., wet=1.); prism(b, rect(e + .05, xm + m / 2 - .05, CH - .01, KD - .034), ((0, 0, -.052), np.eye(3)), .10, GRIT, 6, grime=1., wet=1.); x = xm + m / 2
    damp(b); [b.paint(lambda V, C, q=q: C + np.stack([0 * V[:, 0], .35 * np.exp(-((V[:, 0] - q) / .26) ** 4) * (V[:, 2] < .06), .35 * np.exp(-((V[:, 0] - q) / .22) ** 4) * (V[:, 2] < .06), 0 * V[:, 0]], 1)) for q in mouths]; calm(b); return b
@lean(.85)
def scupper_kerb(seed, R=0.):
    a = math.pi / 4; L = (R + KD) * a if R else 2.; b = _scupper(PBuf(), L, 4871 if not R else seed, (L / 2,) if R else (1.,)); f = bent(R + KD) if R else (lambda V: A(V, float)); e, d = bow_ends(f, L)
    if R: b.deform(f)
    return res(b, kd_hulls(L, f, 4 if R else 1), module=None if R else (2, 0, 0), tiles=() if R else ("x",), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", e, d), ("pavement", tuple(np.round(f(A([(L / 2, KD, KH)]))[0], 4)), tuple(np.round((-math.sin(a / 2), math.cos(a / 2), 0), 4)) if R else (0, 1, 0))], pivot=KDP + ("; tangent along +X" if R else ""), view=dict(WV, az=-112, eye=1.4, fill=.92, ground_z=-.20), close=dict(at=tuple(f(A([(L / 2, .30, .02)]))[0]), dist=1.1, az=-105, pitch=24),
        notes=("45 degree bend with the pavement inside, back edge radius 3.0 m; two pieces make a right angle. " if R else "Straight 2 m. ") + "Kerb and gutter with a mouth through the kerb, 0.30 m wide and 50 mm high under a grey lintel stone: the gutter empties behind the kerb instead of through a grate in the road. Same section as ORRA-1610_KerbDrain, so the pieces mix.")

@lean(.9)
def gully_corner(seed):
    b = PBuf(); R, s0 = 1., .40; q = R * math.pi / 2; L = 2 * s0 + q; m = .46                              # mouth half length along the back edge
    def f(V): V = A(V, float); u = np.clip(V[:, 0] - s0, 0, q); t = u / R; e = V[:, 0] - s0 - u; r_ = R - V[:, 1]; return np.c_[s0 + r_ * np.sin(t) + e * np.cos(t), R - r_ * np.cos(t) + e * np.sin(t), V[:, 2]]
    c = L / 2
    for a, e in ((0, c - m), (c + m, L)): [kerb(b, a + u, a + v, key_seed(seed, "k", a, u), y0=-KW, z0=-.18) for u, v in pairs(cuts(e - a, .26, .44, key_seed(seed, "c", a)))]
    xs = np.linspace(c - m, c + m, 13)
    sheet_ = lambda P, t, sd: b.merge(slab_grid(PBuf(), np.stack([np.stack([xs, 0 * xs + y, 0 * xs + z], 1) for y, z in P], 1), t, GIRON, sd, grime=.6)); sheet_([(-.155, .090), (-.150, .112), (-.128, .1235), (-.05, .1245), (.10, .1245), (.20, .1245)][::-1], .012, 5)
    prism(b, rect(c - m + .015, c + m - .015, -.13, -.155 + .01), ((0, 0, -.055), np.eye(3)), .11, LIME, 6, wet=.7, grime=.8); [beam(b, (c - m + .004 + i * (2 * m - .008) / 6, -.142, -.06), (c - m + .004 + i * (2 * m - .008) / 6, -.142, .105), .020, .030, GIRON, key_seed(seed, "b", i), up=Y, **KG) for i in range(7)]; [sweep(b, np.stack([xs, 0 * xs - .142, 0 * xs + z], 1), Y, Z, .032, .018, GIRON, key_seed(seed, "h", z), 6, 5., .6) for z in (-.050, .093)]
    for y0, y1, z0, z1 in ((-.125, .19, -.55, -.60), (.185, .195, -.60, .112)): prism(b, rect(c - m + .02, c + m - .02, y0, y1), ((0, 0, z1 if z1 > z0 else z0), np.eye(3)), abs(z1 - z0), GRIT, 7, wet=1., grime=1.)
    for x in (c - m + .012, c + m - .024): prism(b, rect(x, x + .012, -.125, .19), ((0, 0, .110), np.eye(3)), .70, GRIT, 8, wet=.8, grime=1.)
    prism(b, rect(c - m + .02, c + m - .02, -.128, -.122), ((0, 0, -.16), np.eye(3)), .42, GRIT, 9, wet=1., grime=1.); nails(b, [(x, y, .1245) for x in xs[::2] for y in (-.10, .18)], Z, .008, seed, GIRON); [lathe(b, [(0, 0), (.016, 0), (.016, .003), (0, .004)], (x, .05, .1238), Z, 10, core.IRON, 1, closed=False) for x in (c - .1, c + .1)]; tube(b, [(c - .08, .05, .118), (c - .072, .05, .150), (c - .03, .05, .158), (c + .03, .05, .158), (c + .072, .05, .150), (c + .08, .05, .118)], .007, core.IRON, 8, 2)
    b.paint(lambda V, C: C + np.stack([.35 * sstep(.05, -.02, V[:, 2]), .35 * sstep(.05, 0, V[:, 2]) * (V[:, 1] < -.1), .3 * sstep(.06, 0, V[:, 2]), 0 * V[:, 0]], 1)); b.deform(f); e, d = bow_ends(f, L); xq = np.r_[0, s0, np.linspace(s0, s0 + q, 7)[1:], L]
    return res(b, [[tuple(p) for p in f(A([(x, y, z) for x in (a, c_) for y in (-KW, 0) for z in (-.2, KH)]))] for a, c_ in zip(xq[:-1], xq[1:])], module=None, connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", e, d)], pivot="start of the first leg, back edge (pavement side) on y = 0, z = 0 road level; road on -Y", view=dict(WV, az=-60, eye=1.4, fill=.86, ground_z=-.19), close=dict(at=tuple(f(A([(c, -.12, .04)]))[0]), dist=1.1, az=-45, pitch=26),
        notes="Street corner with a back edge radius of 1.0 m and legs of 0.4 m. A cast hood 0.92 m long sits in the bend; road water runs in between its seven bars into a dark chamber (included, 0.6 m deep: cut the ground or keep the road tile clear of it). The lifting plate lies on the pavement side, 4 mm above z = 0.12. Kerb section of ORRA-0107, so straight and curved kerbs go on from both ends.")

@lean(.8)
def bridged_cut(seed):
    b = PBuf(); L, D = 2.4, 1.70; fl = .50; top = lambda x: KH * np.maximum(sstep(fl, .04, x), sstep(L - fl, L - .04, x)); zf = lambda x, y: np.minimum(KH, np.maximum(top(np.asarray(x, float)), KH * np.clip((np.asarray(y, float) - CH) / (D - CH), 0, 1))); s = seed
    kd_bed(b, L)
    for k, (a, c) in enumerate(pairs(np.r_[0, cuts(L, .40, .50, 4891)[1:]])): gutter(b, a, c, key_seed(s, "g", k))
    for k, (a, c) in enumerate(pairs(np.r_[0, fl, cuts(L - 2 * fl, .4, .52, 4892)[1:] + fl, L])): kerb(b, a, c, key_seed(s, "k", k), top=lambda x: np.maximum(zf(x, CH + .08), .004))
    damp(b); bedz(b, 0, L, KD, D, lambda X_, Y_: zf(X_, Y_), .10, d=.016, wet=.1); P = rows_(L, KD, D, (.42, .36, .42), .36, .62, 4893); flags(b, P, zf, thick=.05, wet=.1, moss=.14); x0, x1 = fl + .02, L - fl - .02
    for k in range(5):                                                                              # herringbone ribs, open to the gutter
        y = KD + .12 + k * .16
        for sg in (-1, 1): p0, p1 = A([L / 2 + sg * .02, y + .10]), A([L / 2 + sg * .56, y - .05]); beam(b, (*p0, float(zf(*p0)) + .004), (*p1, float(zf(*p1)) + .004), .026, .012, LIME, key_seed(s, "v", k, sg), r=.005, step=(.12, .02, .02), amp=.0006, chips=.003, grime=.3)
    for k, (a, c) in enumerate(pairs(np.linspace(x0, x1, 3))):                                         # slotted plates over the gutter
        [beam(b, (a + .004, y, .001), (c - .004, y, .001), .046 if e else .030, .014, core.IRON, key_seed(s, "p", k, y), r=.002, step=.2, amp=.0005, grime=.7) for y, e in ((.030, 1), (.090, 0), (.150, 0), (.210, 0), (.270, 0), (.312, 1))]; [beam(b, (x, .008, -.010), (x, .334, -.010), .030, .012, core.IRON, key_seed(s, "q", k, x), r=.002, step=.2, amp=.0005, grime=.8) for x in np.linspace(a + .02, c - .02, 5)]; nails(b, [(x, y, .008) for x in (a + .02, c - .02) for y in (.030, .312)], Z, .007, s + k)
    even(b, .5); hulls = kd_hulls(fl) + kd_hulls(fl, x0=L - fl) + [box_hull(fl, L - fl, 0, CH, -.18, .007)] + [[(x, y, z) for x in (fl, L - fl) for y, zt in ((CH, .002), (D, KH)) for z in (zt, -.18)]] + [[(x, y, z) for x, y, zt in ((xe, KD, KH), (xe, D, KH), (xi, KD, .012), (xi, D, KH)) for z in (zt, -.18)] for xe, xi in ((0, fl), (L, L - fl))]
    return res(b, hulls, clips=tile_clips(0, L, 0, D), module=(2.4, 0, 0), connections=run_con(L, 0., ("pavement", (1.2, D, KH), (0, 1, 0)), ("road", (1.2, 0, 0), (0, -1, 0))), pivot=KDP + ", the ramp ends at y = 1.7", view=dict(WV, az=-118, eye=1.8, fill=.80, ground_z=-.17), close=dict(at=(1.2, .45, .03), dist=1.6, az=-110, pitch=32),
        notes="Lowered kerb with the gutter running on under it: two slotted iron plates carry feet and wheels over the water, then a ramp 1.4 m wide climbs 0.12 m in 1.36 m (1:11) with herringbone ribs that shed rain to the gutter. The kerb flares down over 0.5 m on each side. Ends fit ORRA-1610_KerbDrain and 1607_ScupperKerb.")

@lean(.8)
def vee_channel(seed, pot=True):
    b = PBuf(); L, h, dp = 2., .42, .115; al = math.atan(dp / h); zf = lambda x, y: -dp * (1 - np.clip(np.abs(np.asarray(y, float)) / h, 0, 1)) + 0 * np.asarray(x, float); hole_ = (.70, 1.30)
    segs = [(0, hole_[0]), (hole_[1], L)] if pot else [(0, L)]; [prism(b, [(-h - .06, -.03), (-h - .06, -.25), (h + .06, -.25), (h + .06, -.03), (0, -dp - .03)], frame((a, 0, 0), (-1, 0, 0)), c - a, GRIT, 3, wet=.6, grime=.9) for a, c in segs]
    for s in (-1, 1):
        for i, (a, c) in enumerate(segs):
            for k, (u, v) in enumerate(pairs(cuts(c - a, .34, .56, key_seed(4901, s, i, pot)))): g = np.random.default_rng(key_seed(seed, s, i, k)); w = math.hypot(h, dp); block(b, (v - u - .008, w - .008, .085), (a + (u + v) / 2, s * h / 2 + s * .0425 * math.sin(al), -dp / 2 - .0425 * math.cos(al) + g.uniform(-.002, .003)), rot("x", s * al + g.uniform(-.008, .008)), LIME, key_seed(seed, "s", s, i, k), r=.012, step=(.08, .07, .08), amp=.0045, chips=.011, moss=.4, wet=.35, grime=.55)
        for k, (u, v) in enumerate(pairs(cuts(L, .20, .36, key_seed(4902, s)))): g = np.random.default_rng(key_seed(4903, s, k)); block(b, (v - u - .010, .115, .22), ((u + v) / 2, s * (h + .065), -.103 + g.uniform(-.006, .008)), rot("x", g.uniform(-.03, .03)), LIME, key_seed(4904, s, k), r=.018, step=(.06, .05, .07), amp=.006, chips=.012, moss=.4, wet=.15, grime=.55)
    if pot:                                                                                         # square pot that keeps the sand, half covered by a lifted plate
        x0, x1 = hole_; z = -.055; F_ = [((x0, x0 + .10), (-h, h)), ((x1 - .10, x1), (-h, h)), ((x0 + .10, x1 - .10), (-h, -h + .14)), ((x0 + .10, x1 - .10), (h - .14, h))]
        for k, (qx, qy) in enumerate(F_): c = PBuf(); block(c, (qx[1] - qx[0] - .006, qy[1] - qy[0] - .006, .245), (sum(qx) / 2, sum(qy) / 2, -.1275), mat=GREY, seed=key_seed(seed, "p", k), r=.014, step=(.05, .05, .12), amp=.003, chips=.010, moss=.35, wet=.7, grime=.6); b.merge(c.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (V[:, 2] > -.13) * np.maximum(zf(V[:, 0], V[:, 1]) * (np.abs(V[:, 0] - 1) > .19), -.09) * np.clip((V[:, 2] + .13) / .12, 0, 1)]))
        field(b, x0 + .09, x1 - .09, -h + .13, h - .13, .05, lambda X_, Y_: -.225 + .035 * np.exp(-((X_ - .9) / .15) ** 2) + .012 * pnoise_xy(X_, Y_, 2., 14, 4905, 2, 2.), JOINT, lambda X_, Y_, Z_: np.stack([1 + 0 * X_, .1 + 0 * X_, .5 + 0 * X_, .3 + 0 * X_], -1)); g = PBuf(); block(g, (.44, .30, .012), (0, 0, 0), mat=core.IRON, seed=5, r=.003, step=.06, amp=.001, grime=.7); [block(g, (.40, .012, .008), (0, y, .008), mat=core.IRON, seed=6, r=.002, step=.2, amp=.0004, grime=.6) for y in np.linspace(-.12, .12, 7)]; ring_bolt(g, (.12, 0, .004), Z, 7, .036, .007); b.merge(g.xform(rot("z", .04), (1.0, -.14, .004)))
    weather(b, .3, .35, .3, seed); b.paint(lambda V, C: C + np.stack([.6 * np.exp(-(V[:, 1] / .16) ** 2), .15 * np.exp(-(V[:, 1] / .2) ** 2), .2 * np.exp(-(V[:, 1] / .14) ** 2), 0 * V[:, 0]], 1))
    g = np.random.default_rng(seed); tufts(b, [(g.uniform(.1, 1.9), s * g.uniform(.53, .56), -.02) for s in (-1, 1) for _ in range(5)], seed, (.05, .15), n=(7, 12), R=.035)
    hv = lambda a, c: [[(x, s * y, z) for x in (a, c) for y, z in ((0, -dp - .004), (h, -.003), (h, -.3), (0, -.3))] for s in (-1, 1)] + [box_hull(a, c, *sorted((s * h, s * (h + .12))), -.3, .004) for s in (-1, 1)]
    hulls = hv(0, L) if not pot else hv(0, .70) + hv(1.30, L) + [box_hull(.70, 1.30, -h - .12, .01, -.25, .012), box_hull(.70, 1.30, .01, h + .12, -.25, -.03)]
    return res(b, hulls, clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the line of the water, z = 0 at both edges", view=dict(WV, az=-140, eye=1.7, fill=.80, ground_z=-.245), close=dict(at=(1., .05, -.06), dist=1.4, az=-125, pitch=36),
        notes=("Open channel of two leaning rows of slabs, 0.84 m wide and 115 mm deep, with a square pot in the middle where the sand settles; an iron plate with a lifting ring covers half of it. " if pot else "The same channel without the pot, for longer runs. ") + "For roads without kerbs, at the foot of banks and beside gravel lanes; both edges end flush with the ground in a row of small border stones, overall 1.08 m. Ends match from piece to piece.")

@lean(.8)
def dome_gully(seed):
    b = PBuf(); S, r0 = .36, .175; dz = lambda r: -.055 * np.clip((S * .92 - r) / (S * .92 - r0), 0, 1) ** 1.3
    for k in range(4):                                                                              # four stones around a round throat
        a0, a1 = k * math.pi / 2 + .012, (k + 1) * math.pi / 2 - .012; t = np.linspace(a0, a1, 13); sq = lambda u: S / np.maximum(np.abs(np.cos(u)), np.abs(np.sin(u))); q = np.linspace(0, 1, 7); G = np.stack([np.stack([np.cos(t) * (r0 + (sq(t) - .006 - r0) * u), np.sin(t) * (r0 + (sq(t) - .006 - r0) * u)], 1) for u in q]); R_ = np.hypot(G[..., 0], G[..., 1]); Z_ = dz(R_) + .003 * noise3(np.c_[G.reshape(-1, 2) * 9, np.full(7 * 13, k * 3.)], 5).reshape(R_.shape); Z_[0] -= .008; Z_[-1] -= .008; Z_[:, 0] -= .006; Z_[:, -1] -= .006; slab_grid(b, np.concatenate([G, Z_[..., None]], -1), .16, GREY if k == 2 else LIME, key_seed(seed, k), .45, .30, .5); from_above(b, LIME, key_seed(seed, 'uv', k))
    lathe(b, [(r0 - .004, -.158), (r0 + .010, -.158), (r0 + .010, -.050), (r0 - .004, -.050)], n=32, mat=GRIT, seed=3, grime=1., wet=.9); lathe(b, [(0, -.158), (r0, -.158), (r0, -.140), (0, -.130)], n=24, mat=GRIT, seed=4, closed=False, grime=1., wet=1.)
    lathe(b, [(r0 - .030, -.062), (r0 + .012, -.062), (r0 + .014, -.044), (r0 - .004, -.038), (r0 - .022, -.044)], n=48, mat=GIRON, seed=5, grime=.7)
    for i in range(14): a = i * 2 * math.pi / 14; P = [(math.cos(a) * u, math.sin(a) * u, z) for u, z in ((r0 - .010, -.050), (r0 - .012, .000), (r0 - .045, .055), (r0 - .110, .088), (.034, .095))]; tube(b, path(seed, P, 0, 11), .0085, GIRON, 7, key_seed(seed, "r", i), grime=.6)
    lathe(b, [(0, .084), (.038, .084), (.044, .092), (.040, .103), (.018, .109), (0, .110)], n=20, mat=GIRON, seed=6, closed=False); loop(b, (0, 0, .040), r0 - .034, .0075, Z, GIRON, 7, 40, 7)
    b.paint(lambda V, C: C + np.stack([.35 * sstep(.36, .2, np.hypot(V[:, 0], V[:, 1])), .2 * sstep(.36, .2, np.hypot(V[:, 0], V[:, 1])) * (V[:, 2] < .0), .2 * sstep(.3, .18, np.hypot(V[:, 0], V[:, 1])), 0 * V[:, 0]], 1))
    [blob(b, (x, y, z), (.030, .018, .003), MOSS, k, 2, amp=.4, grime=.6) for k, (x, y, z) in enumerate(((.17, .10, -.036), (-.19, .06, -.034), (.05, -.20, -.036)))]
    return res(b, [box_hull(-S, S, -S, S, -.158, -.012), disc_hull(.16, -.05, .10, 10)], module=(.72, .72, 0), connections=[(nm, (S * x, S * y, 0), (x, y, 0)) for nm, x, y in (("x-", -1, 0), ("x+", 1, 0), ("y-", 0, -1), ("y+", 0, 1))], pivot="centre of the grate, z = 0 at the outer edge of the stones", view=dict(WV, az=-125, eye=1.2, fill=.92, ground_z=-.155), close=dict(at=(0, 0, .02), dist=.9, az=-120, pitch=38),
        notes="Gully for yards, squares and the ends of channels: four stones dished 55 mm to a round throat, with a domed grate of 14 bars that stays open when leaves collect around it. It stands 0.11 m high, so it belongs beside walls and in corners, not in the wheel line. 0.72 x 0.72 m; dark throat included, 0.16 m deep over all.")

# ------------------------------------------------------------------ 1612 to 1620
@lean(.62)
def tide_outfall(seed):
    b = PBuf(); W, ZT, Zb, r0, cz = 1.7, 1.75, -.55, .42, .50; hs = fit([.28, .26, .30, .24, .27, .25, .26, .24, .20], ZT - Zb); D = .55
    mface(b, "-y", 0., -W, W, hs, .34, .66, key_seed(seed, "f"), Zb, clip=hole(0, cz, r0 + .20), depth=.24, moss=.45, wet=.3); fr = frame((0, 0, 0), (0, -1, 0)); arch_ring(b, fr, 0, cz, r0 + .03, r0 + .23, math.radians(-40), math.radians(220), 13, .30, key_seed(seed, "r"), proud=.035, moss=.45, wet=.35)
    for s in (-1, 1): a = np.linspace(-math.pi / 2, math.pi / 2, 13); prism(b, ccw([(0, Zb)] + [(s * (W - .02), Zb), (s * (W - .02), ZT - .01), (0, ZT - .01)] + [(s * math.cos(t) * (r0 + .06), cz + math.sin(t) * (r0 + .06)) for t in a[::-1]]), frame((0, .10, 0), (0, -1, 0)), D - .10, GRIT, 3, grime=.9, wet=.4)
    for x in (-W, W): mface(b, "-x" if x < 0 else "+x", x, 0, D, hs, .3, .5, key_seed(seed, "s", x), Zb, depth=.12, moss=.4, wet=.25)
    lathe(b, [(r0 - .01, -.04), (r0 + .030, -.04), (r0 + .030, .95), (r0 - .01, .95)], (0, -.06, cz), Y, 40, core.IRON, 5, grime=1., wet=.7); lathe(b, [(r0 - .012, -.075), (r0 + .085, -.075), (r0 + .092, -.068), (r0 + .092, -.036), (r0 - .012, -.036)], (0, -.045, cz), Y, 48, GIRON, 6, grime=.7); lathe(b, [(0, .80), (r0, .80), (r0, .83), (0, .83)], (0, 0, cz), Y, 32, GRIT, 7, closed=False, grime=1., wet=1.)
    [bolt(b, (math.cos(t) * (r0 + .055), -.120, cz + math.sin(t) * (r0 + .055)), (0, -1, 0), .012, k) for k, t in enumerate(np.arange(14) * 2 * math.pi / 14 + .11) if not 1.0 < t < 2.2]
    for s in (-1, 1): block(b, (.050, .13, .13), (s * .20, -.155, cz + r0 + .115), mat=GIRON, seed=8, **{**KG, "step": .05, "r": .006}); lathe(b, [(0, 0), (.016, 0), (.016, .012), (0, .016)], (s * .225, -.185, HINGE_Z), X * s, 10, core.IRON, 3, closed=False)
    coping(b, 2 * W + .10, -.06, D + .05, ZT, .13, key_seed(seed, "cp"), 0, .6, .95, x0=-W - .05, moss=.45, periodic=False)
    for s in (-1, 1):                                                                               # wing walls that run down to the shore
        top = lambda y: 1.30 + .62 * (y + .30) if y < -.30 else 1.30; Y0 = -1.65; wh = fit([.30, .27, .29, .25, .26, .24, .24], 1.30 - Zb)
        mface(b, "+x" if s < 0 else "-x", s * 1.22, Y0, -.005, wh, .30, .58, key_seed(seed, "wi", s), Zb, clip=under(top), depth=.17, moss=.5, wet=.35); mface(b, "-x" if s < 0 else "+x", s * W, Y0, -.005, wh, .30, .58, key_seed(seed, "wo", s), Zb, clip=under(top), depth=.17, moss=.4, wet=.2); mface(b, "-y", Y0, *sorted((s * 1.22, s * W)), fit([.3, .3, .3, .2], top(Y0) - Zb), .2, .5, key_seed(seed, "we", s), Zb, depth=.16, moss=.5, wet=.4)
        prism(b, ccw([(Y0 + .04, Zb), (0, Zb), (0, 1.28), (-.30, 1.28), (Y0 + .04, top(Y0) - .02)]), (A([s * 1.46 + .15, 0, 0]), np.stack([Y, Z, X], 1)), .30, GRIT, 4, grime=.9)
        stonerow(b, (s * 1.46, -.32, 1.40), (s * 1.46, -.01, 1.40), .56, .11, key_seed(seed, "w1", s), .3, .5, moss=.4); stonerow(b, (s * 1.46, Y0 - .03, top(Y0 - .03) + .10), (s * 1.46, -.33, top(-.33) + .11), .56, .11, key_seed(seed, "w2", s), .4, .6, moss=.45)
    P = rows_(2.42, -1.9, -.06, (.5, .6, .45, .5), .5, .9, key_seed(seed, "ap"), False, -1.21); flags(b, P, lambda x, y: -.03 + .035 * (np.abs(x) / 1.2) ** 2 + .05 * (y + .06) / 1.8, thick=.16, wet=.7, moss=.55, rr=.018, amp=.005); bed_box(b, -1.2, 1.2, -1.88, 0, -.12, .38, seed=9, wet=.8)
    zf = ZT + .13; A0 = .46                                                                         # winch frame: two iron cheeks, drum, wheel, chain to the flap
    for s in (-1, 1): prism(b, ccw([(-.20, 0), (.30, 0), (.12, A0 + .06), (-.02, A0 + .06)]), (A([s * .24 + .006, 0, zf]), np.stack([Y, Z, X], 1)), .012, GIRON, 4, grime=.6); lbar(b, (s * .24, -.22, zf + .0005), (s * .24, .32, zf + .0005), .06, .008, X * s, 3, GIRON); [bolt(b, (s * .275, y, zf + .008), Z, .012, 2) for y in (-.16, .26)]
    rod(b, (-.34, .05, zf + A0), (.52, .05, zf + A0), .017, core.IRON, 5); lathe(b, [(0, -.20), (.085, -.20), (.085, -.185), (.045, -.18), (.045, .18), (.085, .185), (.085, .20), (0, .20)], (0, .05, zf + A0), X, 24, GIRON, 6, closed=False); [loop(b, (x, .05, zf + A0), .054, .009, X, core.IRON, 3, 20, 6) for x in np.linspace(-.05, .05, 5)]; wheel(b, (.54, .05, zf + A0), X, .24, 7, 6, GIRON, .013, .032); cog(b, (-.31, .05, zf + A0), X, .080, 12, .02, 9)
    p0, p1 = A([.0, -.005, zf + A0 - .02]), A(CHAIN_TOP); chain(b, p0 + (p1 - p0) * np.linspace(0, 1, 8)[:, None], .0075, 5); block(b, (.10, .05, .03), (0, -.085, zf + .004), mat=core.IRON, seed=4, r=.006, step=.05, amp=.001)
    wetzone(b, 1.05, -.2, .35, .55, .3); streak(b, [(0, -.1, .1, .7, .5)]); tufts(b, [(s * 1.80, y, .02) for s in (-1, 1) for y in (-.5, -1.0, -1.5)], seed, (.12, .3)); ferns(b, [(-1.12, -.12, .0), (1.10, -.2, .0)], seed, 6, .22)
    return res(b, [box_hull(-W, -.44, 0, D, Zb, ZT), box_hull(.44, W, 0, D, Zb, ZT), box_hull(-.44, .44, 0, D, .94, ZT), box_hull(-W - .05, W + .05, -.06, D + .05, ZT, ZT + .13), box_hull(-.3, .3, -.2, .3, zf, zf + .7)] + [[(s * x, y, z) for x in (1.20, W) for y, z in ((0, Zb), (0, 1.40), (-.3, 1.40), (Y0, Zb), (Y0, top(Y0) + .10))] for s in (-1, 1)] + [box_hull(-1.21, 1.21, -1.9, 0, Zb, -.03)],
        connections=[("outfall", (0, -1.9, 0), (0, -1, 0)), ("wall left", (-W, 0, 0), (-1, 0, 0)), ("wall right", (W, 0, 0), (1, 0, 0)), ("flap hinge", HINGE, (0, -1, 0))], pivot="centre of the opening at the face of the headwall, z = 0 water bed; water leaves along -Y", view=dict(WV, az=-122, eye=2.1, fill=.80, ground_z=-.10), close=dict(at=(0, -.2, .75), dist=2.3, az=-120, pitch=14),
        notes="Drain mouth below the high water line: a round iron pipe 0.84 m wide in a headwall 3.4 m wide with raking wing walls, a stone apron and a hand winch on the coping. The hinged flap is the companion ORRA-1612_Outfall_TideFlap_Flap, put its pivot on the connection `flap hinge`. The hanging chain is ORRA-1612_Outfall_TideFlap_Chain on the same point. The pipe is dark and closed after 0.8 m.")
HINGE_Z = 1.055; HINGE = (0, -.185, HINGE_Z); CHAIN_TOP = (0, -.105, 1.90)
@lean(1.)
def tide_flap(seed):
    b = PBuf(); c = (0, .012, -.555); R = .485; lathe(b, [(0, .062), (R * .45, .054), (R * .85, .026), (R - .04, .018), (R - .02, .030), (R, .026), (R, 0), (0, 0)][::-1], c, -Y, 52, GIRON, seed, closed=False, grime=.7)
    for k in range(6): a = k * math.pi / 3 + math.pi / 6; d = A([math.cos(a), 0, math.sin(a)]); q = np.linspace(.05, R - .04, 8)[:, None]; h = .066 - .040 * (q / R) ** 2; sweep(b, A(c) + d * q - Y * (h - .004), np.cross(d, Y), Y, .022, .034, GIRON, key_seed(seed, k), 6, 5., .6)
    lathe(b, [(0, .05), (.055, .05), (.060, .062), (.052, .078), (.02, .088), (0, .09)], c, -Y, 20, GIRON, 4, closed=False)
    for s in (-1, 1): beam(b, (s * .13, -.012, -.60), (s * .13, -.012, .0), .055, .018, GIRON, 5, up=Y, **KG); [bolt(b, (s * .13, -.0575, z), (0, -1, 0), .013, 2) for z in (-.22, -.42)]; beam(b, (s * .13, -.030, -.56), (s * .13, -.030, -.14), .050, .055, GIRON, 6, up=Y, **KG); lathe(b, [(.017, -.034), (.034, -.034), (.034, .034), (.017, .034)], (s * .13, 0, 0), X, 18, GIRON, 7)
    rod(b, (-.215, 0, 0), (.215, 0, 0), .0155, core.IRON, 8, 14); loop(b, (0, -.100, -.835), .036, .009, X, core.IRON, 9, 20, 8); bolt(b, (0, -.052, -.815), (0, -1, 0), .015, 2); wetzone(b, -.5, -1.05, .5, .55, .3); weather(b, .3, .2, .1, seed)
    return res(b, [box_hull(-.44, .44, -.075, .012, -1.0, -.10)], module=None, connections=[("hinge", (0, 0, 0), (0, 1, 0))], pivot="middle of the hinge pin; closed position hangs straight down, opens by turning about X (front swings to -Y)", view=dict(WV, az=-118, eye=1.0, fill=.90, ground_z=-1.05), close=dict(at=(.1, -.05, -.25), dist=.95, az=-115, pitch=10), notes="Cast flap 0.97 m across for ORRA-1612_Outfall_TideFlap. Range 0 (closed) to 75 degrees. In the pictures of the headwall it stands 14 degrees open.")
@lean(1.)
def flap_chain(seed):
    b = PBuf(); p, q = A(CHAIN_TOP) - A(HINGE), rot("x", math.radians(-14)) @ A([0, -.100, -.835]); q = q + unit(p - q) * .028; chain(b, p + (q - p) * np.linspace(0, 1, 22)[:, None], .0075, 5); wetzone(b, -.1, -.9, .5, .4, .3)
    return res(b, [[(x, float(c[1]) + e, float(c[2])) for x in (-.03, .03) for e in (-.03, .03) for c in (p, q)]], module=None, connections=[("hinge", (0, 0, 0), (0, 1, 0))], pivot="hinge pin of the flap, same point as ORRA-1612_Outfall_TideFlap_Flap", view=dict(WV, az=-60, eye=1.0, fill=1.08, ground_z=-1.10), close=dict(at=(0, .04, .55), dist=.7, az=-50, pitch=8), notes="Chain between the winch and the ring of ORRA-1612_Outfall_TideFlap_Flap. Straight and of the right length for the flap 14 degrees open, as in the pictures. Hide it while the flap stands at another angle.")

SWP, SWT = .85, 1.30
def _curl(z): return .34 * np.clip((A(z, float) - .42) / .74, 0, 1) ** 2.3
def _seaface(b, L, seed, x0=0., var=0):
    hs = fit([.25, .23, .25], .424 + .30); st = courses(L, hs, .34, .62, 4931, var, -.30, True, x0); mface(b, "-y", 0., x0, x0 + L, hs, .34, .62, 4931, -.30, st=st, depth=.24, moss=.3, wet=.2)
    g = PBuf()
    for a, c, _, _, sid in courses(L, [1.], .46, .80, 4932, var, 0, True, x0): block(g, (c - a - .010, .42, SWT - .426), ((a + c) / 2, .21, (SWT + .426) / 2), mat=LIME, seed=sid, r=.020, step=(.08, .07, .065), amp=.005, chips=.012, moss=.2, wet=.12, grime=.5)
    b.merge(g.deform(lambda V: np.c_[V[:, 0], V[:, 1] - _curl(V[:, 2]) * np.clip(1 - V[:, 1] / .42, 0, 1), V[:, 2] - .022 * np.clip(1 - V[:, 1] / .3, 0, 1.5) * (V[:, 2] > .9)]))
    prism(b, rect(x0 + .002, x0 + L - .002, .10, .60), ((0, 0, SWP - .10), np.eye(3)), SWP + .19, GRIT, 3, grime=.9); return b
@lean(.8)
def sea_wall(seed):
    b = PBuf(); L = 2.; _seaface(b, L, seed); P = [(rect(a, c, .428, .80), sid) for a, c, _, _, sid in courses(L, [1.], .5, .85, 4933)]; flags(b, P, z=SWP, thick=.09, wet=.2, moss=.3)
    for k, x in enumerate((.5, 1.5)):                                                                 # drain slots from the promenade
        block(b, (.30, .05, .13), (x, .005, .22), mat=GREY, seed=key_seed(4934, k), r=.012, step=.04, amp=.002, chips=.006, wet=.7, moss=.4); block(b, (.20, .02, .055), (x, -.012, .215), mat=GRIT, seed=5, r=.002, step=.2, amp=0, wet=1., grime=1.)
        [rod(b, (x + dx, -.024, .188), (x + dx, -.024, .242), .007, core.IRON, 3, 6) for dx in (-.05, 0, .05)]
        block(b, (.26, .10, .075), (x, .405, SWP + .036), mat=GRIT, seed=6, r=.003, step=.2, amp=0, wet=1., grime=1.); [block(b, (.05, .115, .085), (x + s * .135, .400, SWP + .040), mat=GREY, seed=key_seed(4935, k, s), r=.008, step=.05, amp=.002, chips=.005, wet=.4, moss=.4) for s in (-1, 1)]; block(b, (.33, .118, .045), (x, .400, SWP + .103), mat=GREY, seed=key_seed(4936, k), r=.008, step=.05, amp=.002, chips=.005, moss=.3)
    streak(b, [(.5, -.02, .20, .55, .10), (1.5, -.02, .20, .55, .10)]); wetzone(b, .34, -.10, .50, .55, .30); b.paint(lambda V, C: C + np.stack([.1 * sstep(.6, 1.1, V[:, 2]) * (V[:, 1] < .0), 0 * V[:, 0], .35 * np.exp(-((V[:, 2] - .46) / .05) ** 2) * (V[:, 1] < .05), 0 * V[:, 0]], 1))
    hv = [[(x, y, z) for x in (0, L) for y, z in p] for p in ([(-.01, -.3), (-.02, .55), (.42, .55), (.42, -.3)], [(-.02, .55), (-.16, .95), (.42, .95), (.42, .55)], [(-.16, .95), (-.35, 1.16), (-.35, SWT), (.42, SWT), (.42, .95)])] + [box_hull(0, L, .42, .80, SWP - .2, SWP)]
    return res(b, hv, clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L, 0., ("promenade", (1, .8, SWP), (0, 1, 0))), pivot="start of the run (x = 0), foot of the face on y = 0, z = 0 beach level; promenade on +Y at z = 0.85", view=dict(WV, az=-128, eye=1.7, fill=.82, ground_z=-.02), close=dict(at=(1., -.1, .75), dist=1.9, az=-140, pitch=8),
        notes="Low sea wall whose top stones curl 0.34 m towards the water to throw waves back. 1.30 m high from the beach, 0.45 m above the promenade: a seat on the land side. Slots at the foot of the seat let spray water out at two drains per piece. Weed line and salt line are painted in vertex colour. Repeats every 2 m.")
@lean(.8)
def sea_pier(seed):
    b = PBuf(); S, D0, D1, H = 1.0, -.42, .80, 1.46; hs = fit([.27, .24, .26, .22, .25, .24, .22], H + .30)
    for o, pos, a0, a1 in (("-y", D0, 0, S), ("+y", D1, 0, S), ("-x", 0, D0, D1), ("+x", S, D0, D1)): mface(b, o, pos, a0, a1, hs, .32, .60, key_seed(seed, o), -.30, depth=.16, moss=.32, wet=.15)
    prism(b, rect(.06, S - .06, D0 + .06, D1 - .06), ((0, 0, H - .02), np.eye(3)), H + .28, GRIT, 3, grime=.9); c = PBuf(); block(c, (S + .12, D1 - D0 + .12, .26), (S / 2, (D0 + D1) / 2, H + .13), mat=LIME, seed=key_seed(seed, "cap"), r=.020, step=.07, amp=.005, chips=.016, moss=.4, grime=.5); b.merge(c.deform(lambda V: np.c_[V[:, :2], V[:, 2] - np.clip((V[:, 2] - H) / .26, 0, 1) * .14 * np.maximum(np.abs(V[:, 0] - S / 2) / .56, np.abs(V[:, 1] - (D0 + D1) / 2) / .67) ** 1.0]))
    lathe(b, [(0, 0), (.055, 0), (.060, .02), (.045, .05), (.075, .10), (.085, .15), (.06, .20), (0, .215)], (S / 2, (D0 + D1) / 2, H + .245), Z, 20, LIME, 4, closed=False, moss=.2); ring_bolt(b, (S / 2, D0 - .004, .80), -Y, 5, .10, .014); wetzone(b, .34, -.10, .45, .55, .30); streak(b, [(S / 2, D0, .74, .5, .05)], .1, .1)
    return res(b, [box_hull(0, S, D0, D1, -.3, H), box_hull(-.06, S + .06, D0 - .06, D1 + .06, H, H + .14), box_hull(.3, .7, -.01, .39, H + .14, H + .44)], module=(1, 0, 0), connections=run_con(1.), pivot="start of the run (x = 0), z = 0 beach level, same reference as ORRA-1613_SeaWall_CurledCoping", view=dict(WV, az=-128, eye=1.7, fill=.80, ground_z=-.02), close=dict(at=(.5, -.42, .85), dist=1.5, az=-120, pitch=10), notes="Pillar 1.0 m long that closes the curled wall at its ends, at steps and at changes of direction. Square on all four sides, with a mooring ring towards the water.")

HL, HU, HB_, HST = 1.72, 3.20, .62, fit([.29, .27, .30, .26, .28, .32], 1.62 + .10)
def _harbour(b, L, seed, gap=None):
    """Two tier wall: lower face on y = 0 up to 1.6, planted ledge, upper face on y = 0.62 up to 3.0. gap = (x0, x1) leaves the cascade open."""
    lo, up = fit([.30, .27, .29, .26, .28, .30, .2], 1.60 + .30), fit([.28, .26, .29, .25, .27, .26], 3.036 - 1.35)
    def split(p):
        if not gap: return [p]
        return [q for q in (clip_poly(p, (1, 0), gap[0]), clip_poly(p, (-1, 0), -gap[1])) if q is not None]
    for pos, hs, z0, sd in ((0., lo, -.30, 4941), (HB_, up, 1.35, 4942)):
        S_ = courses(L, hs, .36, .70, sd, 0, z0); fr = frame((0, pos, 0), (0, -1, 0))
        for a, c, q0, q1, i in S_:
            for m, p in enumerate(split(rect(a, c, q0, q1))): r = np.random.default_rng(i); p = inset_poly(p, .006 * r.uniform(.7, 1.4)); p is not None and poly_area(p) > .007 and core.stone(b, p, fr, r.uniform(-.006, .006), .24, LIME, i, .06, rr=.020, dome=.014, amp=.005, chips=.010, tilt=.02, moss=.35, wet=.15)
    for a, c in ([(0, L)] if not gap else [(0, gap[0]), (gap[1], L)]):
        prism(b, rect(a + .002, c - .002, .10, HB_ + .02), ((0, 0, 1.36), np.eye(3)), 1.66, GRIT, 3, grime=.9); prism(b, rect(a + .002, c - .002, HB_ + .10, 1.36), ((0, 0, 3.0), np.eye(3)), 3.30, GRIT, 4, grime=.9)
        pr = not gap; (coping(b, c - a, -.05, .27, HL - .12, .12, 4943, 0, .5, .85, x0=a, moss=.45, periodic=pr), coping(b, c - a, HB_ - .06, 1.40, HU - .16, .16, 4944, 0, .55, .95, x0=a, moss=.4, periodic=pr)); field(b, a + .001, c - .001, .265, HB_ - .002, .08, lambda X_, Y_: 1.50 + .05 * pnoise_xy(X_ * 1., Y_, 2., 5, 4945, 2, 2.) + .05 * (Y_ - .27) / .35, core.EARTH, lambda X_, Y_, Z_: np.stack([.3 + 0 * X_, .7 + 0 * X_, .4 + 0 * X_, .5 + 0 * X_], -1), skirt=.08)
        g = np.random.default_rng(key_seed(seed, a)); X0, X1 = a + .15, c - .15; ferns(b, [(x, g.uniform(.36, .52), 1.50) for x in np.arange(X0, X1, .42)], key_seed(seed, "f", a), 7, .24); tufts(b, [(g.uniform(X0, X1), g.uniform(.33, .55), 1.50) for _ in range(int((c - a) * 4))], key_seed(seed, "t", a), (.10, .26)); [creeper(b, [(x, .36, 1.48), (x, .28, 1.64), (x + .04, -.07, 1.74), (x + .02, -.075, 1.50), (x + g.uniform(-.12, .12), -.07, 1.50 - g.uniform(.3, .6))], key_seed(seed, "c", x), 12) for x in np.arange(X0 + .25, X1, .9)]
    return b
def _hw_hulls(a, c): return [box_hull(a, c, -.03, HB_, -.3, 1.55), box_hull(a, c, -.05, .27, 1.55, HL), box_hull(a, c, HB_ - .04, 1.40, -.3, HU)]
HWP = "start of the run, lower face on y = 0, z = 0 lower grade; upper street at z = 3.2 beyond y = 1.4"
@lean(.75)
def harbour_wall(seed):
    b = _harbour(PBuf(), 2., seed); wetzone(b, .6, -.1, .4, .45, .25); return res(b, _hw_hulls(0, 2.), clips=tile_clips(0, 2., cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(2., 0., ("upper street", (1, 1.4, HU), (0, 1, 0))), pivot=HWP, view=dict(WV, az=-122, eye=1.9, fill=.86, ground_z=-.02), close=dict(at=(1., .1, 1.55), dist=2.1, az=-135, pitch=14), notes="Plain run of the harbour wall beside ORRA-1614_HarbourWall_WaterStair: lower tier 1.7 m, wet planted ledge 0.35 m deep, upper tier to 3.2 m. Plants have wind data. Repeats every 2 m.")
@lean(.66)
def water_stair(seed):
    b = PBuf(); L = 4.; g0, g1 = 1.40, 2.60; _harbour(b, L, seed, (g0, g1)); n, T, H = 11, .165, .27; y0 = -.42; g = np.random.default_rng(seed)
    for x, o in ((g0, "+x"), (g1, "-x")): mface(b, o, x, -.001, 1.38, fit([.28, .27, .29, .27, .28, .27, .28, .27, .28, .27, .28, .24], 3.36), .30, .56, key_seed(seed, "ch", x), -.30, clip=lambda p: clip_poly(p, (0, 1), 1.60) if poly_centroid(p)[0] < HB_ - .02 else p, depth=.10, moss=.55, wet=.45)
    for i in range(n):                                                                              # cascade: hollowed lips, each 0.27 m over the last
        y = y0 + .34 + i * T; z = (i + 1) * H; c = PBuf(); block(c, (g1 - g0 - .012, .26, .20), ((g0 + g1) / 2 + g.uniform(-.004, .004), y + .12, z - .10), mat=GREY if i % 3 == 1 else LIME, seed=key_seed(seed, "l", i), r=.018, step=(.055, .055, .06), amp=.006, chips=.014, moss=.55, wet=.8, grime=.5)
        b.merge(c.deform(lambda V, y=y, z=z: np.c_[V[:, 0], V[:, 1] - .03 * np.exp(-((V[:, 0] - 2) / .3) ** 2) * (V[:, 2] > z - .06), V[:, 2] - (V[:, 2] > z - .03) * .040 * np.exp(-((V[:, 0] - 2) / .34) ** 4)])); block(b, (g1 - g0 - .02, .10, H), (2., y + .13, z - H / 2 - .10), mat=GRIT, seed=5, r=.004, step=.5, amp=0., wet=1., grime=.9)
    for (x, y, sx, sy) in ((2., -.72, 1.72, .22), (1.21, -.36, .20, .54), (2.79, -.36, .20, .54)): block(b, (sx, sy, .58), (x, y, .07), mat=LIME, seed=key_seed(seed, "b", x, y), r=.03, step=.065, amp=.006, chips=.018, moss=.5, wet=.4, grime=.6)
    field(b, 1.30, 2.70, -.63, .10, .07, lambda X_, Y_: .10 + .02 * pnoise_xy(X_, Y_, 4., 9, 4951, 2, 4.), GRIT, lambda X_, Y_, Z_: np.stack([1 + 0 * X_, .35 + 0 * X_, .5 + 0 * X_, .4 + 0 * X_], -1))
    block(b, (1.36, .30, .20), (2., 1.30, 3.105), mat=GREY, seed=key_seed(seed, "sill"), r=.018, step=.07, amp=.005, chips=.012, moss=.4, wet=.5); [beam(b, (1.42 + i * .1055, .86, 3.09), (1.42 + i * .1055, 1.20, 3.09), .024, .04, GIRON, key_seed(seed, "gr", i), **KG) for i in range(12)]; [beam(b, (1.39, y, 3.085), (2.61, y, 3.085), .05, .05, GIRON, 5, **KG) for y in (.85, 1.19)]
    prism(b, rect(g0 - .06, g1 + .06, 1.80, 1.86), ((0, 0, 3.06), np.eye(3)), 1.3, GRIT, 6, grime=1., wet=.6); prism(b, rect(g0 - .06, g1 + .06, 1.38, 1.86), ((0, 0, 3.10), np.eye(3)), .05, GRIT, 7, grime=1., wet=.6); [prism(b, rect(x, x + .06, 1.36, 1.84), ((0, 0, 3.06), np.eye(3)), 1.3, GRIT, 8, grime=1., wet=.6) for x in (g0 - .06, g1)]        # dark throat under the street
    wetzone(b, .7, -.1, .45, .5, .25); b.paint(lambda V, C: C + np.stack([.35 * np.exp(-((V[:, 0] - 2) / .72) ** 6), .30 * np.exp(-((V[:, 0] - 2) / .80) ** 6), .15 * np.exp(-((V[:, 0] - 2) / .72) ** 6), 0 * V[:, 0]], 1)); ferns(b, [(1.408, .015, .55), (2.58, .10, .9), (1.41, .45, 1.55), (2.595, .62, 1.9)], seed + 3, 6, .22)
    st = [[(x, y, z) for x in (g0, g1) for y, z in ((-.05, -.3), (-.05, .30), (1.40, 2.98), (1.40, -.3))]]
    return res(b, _hw_hulls(0, g0) + _hw_hulls(g1, L) + st + [box_hull(1.11, 2.89, -.83, -.61, -.22, .36), box_hull(1.11, 1.31, -.62, -.09, -.22, .36), box_hull(2.69, 2.89, -.62, -.09, -.22, .36), box_hull(1.31, 2.69, -.61, 0, -.22, .11), box_hull(g0, g1, .84, 1.4, 2.9, 3.13)], clips=tile_clips(0, L, cap=True), module=(4, 0, 0), tiles=("x",), connections=run_con(L, 0., ("upper street", (2, 1.4, HU), (0, 1, 0)), ("basin", (2, -.83, 0), (0, -1, 0))), pivot=HWP, view=dict(WV, az=-118, eye=1.9, fill=.88, ground_z=-.02), close=dict(at=(2., -.2, 1.1), dist=2.6, az=-105, pitch=10),
        notes="High harbour wall with a water stair: rain from the upper street falls through an iron grid, over eleven hollowed lips and into a stone basin at the foot. Not a stair for people. Water itself is not modelled (wet stone only); a water sheet can follow the line from (2, 1.1, 3.0) to (2, -0.05, 0.3). Continue on both sides with ORRA-1614_HarbourWall_Plain2m.")

@lean(.85)
def splash_walk(seed):
    b = PBuf(); L, W = 2., 1.; g = np.random.default_rng(seed); n = 18; p = 2 * W / n
    for i in range(n):                                                                              # slats along the run, open gaps for spray
        y = -W + p * (i + .5); e = [0, 2 / 3, 4 / 3, L] if i % 3 == 0 else [0, 4 / 3, L] if i % 3 == 1 else [0, 2 / 3, L]
        for a, c in pairs(e): plank(b, (a + .004, y, -.021), (c - .004, y, -.021 + g.uniform(-.002, .002)), p - .020, .042, key_seed(seed, "s", i, a), moss=.16 if g.random() < .4 else .05, wet=.18, bow=.003); nails(b, [(x, y + s * .024, -.0005) for x in np.clip([a + .045, c - .045], .03, 1.97) for s in (-1, 1)], Z, .0055, key_seed(seed, "n", i, a))
    for x in (.045, 2 / 3, 4 / 3, L - .045): beam(b, (x, -1.0, -.115), (x, 1.0, -.115), .085, .145, TIMBER, key_seed(seed, "j", x), **{**TM, "moss": .2, "wet": .25})
    for y in (-.74, .74): beam(b, (0, y, -.285), (L, y, -.285), .13, .19, TIMBER, key_seed(seed, "st", y), **{**TM, "moss": .2, "wet": .3})
    beam(b, (1., -1.12, -.475), (1., 1.12, -.475), .17, .18, TIMBER, key_seed(seed, "cap"), **{**TM, "moss": .25, "wet": .3})
    for y0, y1 in ((-.80, -1.10), (.80, .80)): bar(b, (1., y1, -2.0), (1., y0, -.40), .112, key_seed(seed, "pl", y0), TIMBER, 14, .008, -.12, moss=.2); band(b, .118, -.62, -.57, .006, 3, O=(1., y0 - (.02 if y0 < 0 else 0), 0))
    beam(b, (1.12, -.86, -1.05), (1.12, .80, -.56), .06, .13, TIMBER, key_seed(seed, "x"), **{**TM, "moss": .3}); [bolt(b, (1.155, y, z), X, .014, 2) for y, z in ((-.80, -1.03), (.76, -.57))]
    for x in (.33, 1.67):                                                                           # wave screen on the sea side (-Y), leaning outwards
        beam(b, (x, -1.03, -.42), (x, -1.16, 1.12), .09, .11, TIMBER, key_seed(seed, "sp", x), up=Y, **TM); beam(b, (x, -1.02, .02), (x, -.80, -.36), .06, .07, TIMBER, key_seed(seed, "sk", x), up=X, **TM)
    e = unit(A([0, -.13, 1.54])); [plank(b, (0.003, *(A([-1.006, .10]) + (e[1] * q, e[2] * q))), (L - .003, *(A([-1.006, .10]) + (e[1] * q, e[2] * q))), .030, .145, key_seed(seed, "w", k), up=e, wet=.3 * (1 - k / 6), moss=.12) for k, q in enumerate((.075, .245, .415, .585, .755))]; [bolt(b, A([x, -.990, .10]) + e * q + Y * .002, Y, .010, 3) for x in (.33, 1.67) for q in (.075, .245, .415, .585, .755)]
    beam(b, (0, -1.105, 1.10), (L, -1.105, 1.10), .16, .045, TIMBER, key_seed(seed, "tr"), up=e, **TM)
    for x in (.33, 1.67): bar(b, (x, .93, -.40), (x, .955, 1.02), .044, key_seed(seed, "rp", x), TIMBER, 11, .003, .06); wrap(b, (x, .954, .93), Z, .052, .012, 3, .024, 4)
    xs = np.linspace(0, L, 21); q = np.where((xs > .33) & (xs < 1.67), .93 - .05 * np.sin(np.pi * (xs - .33) / 1.34), .93 - .02 * np.sin(np.pi * (np.where(xs < 1, xs + .33, xs - 1.67)) / .66)); tube(b, np.stack([xs, 0 * xs + 1.012, q], 1), .017, ROPE, 9, 5, caps=False); tube(b, np.stack([xs, 0 * xs + 1.002, q - .44], 1), .013, ROPE, 8, 6, caps=False)
    wetzone(b, -.7, -1.5, .85, .55, .3); b.paint(lambda V, C: C + np.stack([.35 * sstep(-.3, -1.0, V[:, 1]) * (V[:, 2] < .9), 0 * V[:, 0], 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, L, -W, W, -.2, 0), [(x, y, z) for x in (0, L) for y, z in ((-.955, .02), (-1.03, .02), (-1.075, 1.12), (-1.20, 1.12))]] + fence_hulls([(0, .98, 0), (L, .98, 0)], .98, .045), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at the deck surface; sea side on -Y; piles reach 2.0 m below", view=dict(WV, az=-52, eye=2.2, fill=.70, ground_z=-1.2), close=dict(at=(1., -.6, .1), dist=1.9, az=-50, pitch=26),
        notes="Boardwalk for a coast with breaking waves: narrow slats along the run with 20 mm gaps that let spray through, a leaning board screen 1.1 m high on the sea side and a rope rail on the land side. Clear width 1.9 m. Same deck width and height as ORRA-0115 and ORRA-2115. Slats run along the walking direction, so keep wheels off.")

@lean(.60)
def causeway(seed):
    b = PBuf(); L, W, Zb = 6., 1.40, -1.75; Rr, sp = .56, -1.02; cx = (1.2, 3., 4.8); hs = fit([.25, .24, .26, .23, .25, .24, .20], -.16 - Zb); ar = [(c, sp, Rr, Rr, sp, .20) for c in cx]; g = np.random.default_rng(seed)
    for s in (-1, 1): arched_face(b, W, s, L, ar, hs, Zb, -.16, key_seed(seed, "f", s), depth=.22, moss=.45, wet=.4)
    for c in cx: lining(b, c, sp, Rr, 0, math.pi, -W + .31, W - .31, key_seed(seed, "so", c), w=.40, front=(-W - .026, W + .026, .20), wet=.5, moss=.4)
    for x0, x1 in ((0, cx[0] - Rr), (cx[0] + Rr, cx[1] - Rr), (cx[1] + Rr, cx[2] - Rr), (cx[2] + Rr, L)):
        prism(b, rect(x0 + .06, x1 - .06, -W + .105, W - .105), ((0, 0, sp + .02), np.eye(3)), sp + .02 - Zb, GRIT, 3, wet=.7, grime=.9)
        for x, o in ((x0, "-x"), (x1, "+x")):
            if .1 < x < L - .1: mface(b, o, x, -W + .02, W - .02, fit([.25, .24, .24], sp - Zb), .5, .9, key_seed(seed, "p", x), Zb, depth=.12, moss=.5, wet=.6)
    q = np.unique(np.r_[0, L, [c + Rr * math.cos(t) for c in cx for t in np.linspace(0, math.pi, 9)], [c + k * (Rr + .03) for c in cx for k in (-1, 1)]]); low = lambda x: max([sp] + [sp + math.sqrt(max(0, (Rr + .16) ** 2 - (x - c) ** 2)) for c in cx if abs(x - c) < Rr + .02]); fill_over(b, q, low, lambda x: -.10, -W + .10, W - .10, 5)
    for x, o in ((0, "-x"), (L, "+x")): mface(b, o, x, -W + .02, W - .02, hs, .42, .80, key_seed(seed, "e", x), Zb, depth=.10, moss=.4, wet=.4)
    for c0 in (2.1, 3.9):                                                                             # cutwaters towards the open sea
        c = PBuf(); z = Zb
        for k, h in enumerate(fit([.28, .27, .29, .26], .98)): p = ccw([(-.33, 0), (.33, 0), (.10, -.46), (0, -.54), (-.10, -.46)]); core.stone(c, inset_poly(p, .004), core.GROUND, z + h, h - .006, GREY if k == 1 else LIME, key_seed(seed, "cw", c0, k), .07, rr=.022, dome=.004, amp=.006, chips=.014, back=True, moss=.5, wet=.6); z += h
        core.stone(c, inset_poly(ccw([(-.35, 0), (.35, 0), (.10, -.49), (0, -.57), (-.10, -.49)]), .004), core.GROUND, z + .17, .17, LIME, key_seed(seed, "ct", c0), .06, rr=.03, dome=.03, amp=.006, chips=.014, back=True, moss=.5, wet=.4); b.merge(c.xform(np.eye(3), (c0, -W - .01, 0)))
    P = rows_(L, -W + .24, W - .24, (.34, .40, .44, .40, .34), .55, 1.05, key_seed(4961), False); zf = lambda x, y: .012 * (1 - (np.asarray(y) / 1.2) ** 2) - .012 + 0 * np.asarray(x); flags(b, P, zf, thick=.11, wet=.35, moss=.35, rr=.014, amp=.004); bed_box(b, .001, L - .001, -W + .02, W - .02, -.075, .09, seed=6, wet=.6)
    for s in (-1, 1):                                                                               # kerb blocks with gaps, so that waves run off
        for k, (a, c) in enumerate(((0., .62), (.80, 1.52), (1.70, 2.36), (2.54, 3.28), (3.46, 4.18), (4.36, 5.06), (5.24, 6.))): block(b, (c - a - .01, .27, .33), ((a + c) / 2, s * (W - .115), -.165 + .185), rot("z", g.uniform(-.008, .008)), LIME, key_seed(seed, "k", s, k), r=.030, step=.075, amp=.006, chips=.018, moss=.4, wet=.3, grime=.55)
        [block(b, (.18, .26, .12), (x, s * (W - .12), -.092), mat=GREY, seed=key_seed(seed, "sl", s, x), r=.012, step=.07, amp=.003, chips=.008, moss=.5, wet=.7) for x in (.71, 1.61, 2.45, 3.37, 4.27, 5.15)]
        for x in (1.16, 4.71):                                                                      # guide posts that stay visible at high water
            t = PBuf(); beam(t, (0, 0, -.10), (0, 0, 1.55), .13, .13, TIMBER, key_seed(seed, "gp", x, s), up=X, **{**TM, "moss": .15}); cp_ = PBuf(); lathe(cp_, [(0, 0), (.105, 0), (.105, .02), (.02, .10), (0, .10)], n=4, mat=core.IRON, seed=3, closed=False); t.merge(cp_.xform(rot("z", math.pi / 4), (0, 0, 1.55))); b.merge(t.xform(np.eye(3), (x, s * (W + .035), 0))); [beam(b, (x - .09, s * (W + .10), z), (x + .09, s * (W + .10), z), .012, .045, core.IRON, 4, **IK) for z in (-.02, .13)]; [beam(b, (x + e * .085, s * (W + .10), z), (x + e * .085, s * (W - .06), z), .012, .045, core.IRON, 4, **IK) for z in (.13,) for e in (-1, 1)]
    wetzone(b, -.25, -1.2, .5, .6, .3); weather(b, .3, .3, .2, seed); gate = lambda c: [[(x, y, z) for y in (-W, W) for x, z in ((c + e * Rr, sp), (c + e * (Rr + .30), sp), (c + e * (Rr + .30), -.1), (c + e * .24, -.1), (c + e * .24, sp + .5))] for e in (-1, 1)]
    return res(b, [box_hull(0, L, -W, W, -.24, 0)] + [h for c in cx for h in gate(c)] + [box_hull(x0, x1, -W, W, Zb, sp) for x0, x1 in ((0, .64), (1.76, 2.44), (3.56, 4.24), (5.36, 6.))] + [box_hull(0, L, *sorted((s * (W - .25), s * (W + .02))), 0, .185) for s in (-1, 1)] + [box_hull(x - .07, x + .07, s * (W + .035) - .07, s * (W + .035) + .07, 0, 1.6) for x in (1.16, 4.71) for s in (-1, 1)] + [[(c0 + x, y, z) for x, y in ((-.34, -W), (.34, -W), (0, -W - .56)) for z in (Zb, -.60)] for c0 in (2.1, 3.9)],
        module=(6, 0, 0), tiles=(), connections=run_con(L, 0., ("channel", (3, -W, Zb), (0, -1, 0))), pivot="start of the span on the centre line, z = 0 walking level; foot at z = -1.75", view=dict(WV, az=-128, eye=1.9, fill=.86, ground_z=-1.62), close=dict(at=(2.1, -1.4, -.55), dist=2.6, az=-115, pitch=14),
        notes="Low causeway for a tidal flat: 6 m long, 2.8 m wide (2.3 m clear between the kerbs), three arches 1.12 m wide and 1.33 m high that let the tide through, cutwaters on the sea side. The kerb blocks stand 0.18 m apart so waves run off the deck; tall posts mark the edge when the road is under water. Several pieces follow each other at the flat ends.")

def _aframe(b, x, seed, hz=2.95, w0=1.02, w1=.80):
    for s in (-1, 1):
        for dx in (-.34, .34): lbar(b, (x + dx, s * w0, -.02), (x + dx * .20, s * w1, hz), .075, .009, X * -np.sign(dx), key_seed(seed, dx, s), GIRON)
        for q in (.24, .50, .74): e = .34 * (1 - .80 * q); y = s * (w0 + (w1 - w0) * q); beam(b, (x - e, y, hz * q), (x + e, y, hz * q), .010, .055, GIRON, key_seed(seed, "h", q, s), **KG); nails(b, [(x + k * e * .9, y + s * .006, hz * q) for k in (-1, 1)], Y * s, .010, 3, GIRON)
        q = np.linspace(0, 1, 4)
        for i, (q0, q1) in enumerate(zip((.02, .24, .50), (.24, .50, .74))): e0, e1 = .34 * (1 - .8 * q0), .34 * (1 - .8 * q1); y0, y1 = [s * (w0 + (w1 - w0) * k + .008) for k in (q0, q1)]; k = 1 if i % 2 else -1; beam(b, (x - k * e0, y0, hz * q0), (x + k * e1, y1, hz * q1), .008, .040, GIRON, key_seed(seed, "d", i, s), **KG)
        block(b, (.30, .22, .035), (x, s * w1, hz + .012), mat=GIRON, seed=4, **{**KG, "r": .006}); lathe(b, [(0, -.085), (.075, -.085), (.082, -.06), (.060, -.05), (.060, .05), (.082, .06), (.075, .085), (0, .085)], (x, s * w1, hz + .095), Y, 22, GIRON, 5, closed=False)
        block(b, (.95, .30, .045), (x, s * w0, -.022), mat=GIRON, seed=6, **{**KG, "r": .006}); [bolt(b, (x + dx, s * w0 + dy, .0), Z, .015, 3) for dx in (-.42, .42) for dy in (-.10, .10)]
    for z, h in ((2.52, .10), (2.86, .08)): ibar(b, [(x, y, z) for y in np.linspace(-w1 - .02, w1 + .02, 7)], X, h, .07, key_seed(seed, "t", z), .009, .010, GIRON)
    for s in (-1, 1): brace(b, [(x, s * (w1 + .05), 2.12), (x, s * (w1 - .07), 2.36), (x, s * (w1 - .34), 2.48)], .05, .012, GIRON, 7)
    [beam(b, (x, y0, 2.56), (x, y1, 2.83), .008, .03, GIRON, 8, **KG) for y0, y1 in ((-.6, -.2), (.6, .2), (.2, -.2), (-.2, .2))]
@lean(.75)
def chain_bridge(seed):
    b = PBuf(); L, hw, X0, X1, HT = 9., .66, .55, 8.45, 2.95; cam = lambda x: .20 * (1 - ((np.asarray(x, float) - L / 2) / (L / 2)) ** 2); ys = .80; xs = np.linspace(0, L, 25); pc = lambda x: 1.16 + (HT + .12 - 1.16) * ((np.asarray(x, float) - L / 2) / (X1 - L / 2)) ** 2
    for s in (-1, 1): ibar(b, np.stack([xs, 0 * xs + s * .60, cam(xs) - .125], 1), Y, .17, .085, key_seed(seed, "st", s), .009, .011, GIRON, .25)
    for i in range(27): y = -.572 + i * .044; sweep(b, np.stack([xs, 0 * xs + y, cam(xs) - .018], 1), Y, Z, .0065, .034, GIRON, key_seed(seed, "g", i), 4, 8., .6)
    for x in np.arange(.075, L, .15): rod(b, (x, -.60, float(cam(x)) - .015), (x, .60, float(cam(x)) - .015), .0055, GIRON, 3, 5, 0.)
    H_ = np.linspace(X0 + .79, X1 - .79, 9)
    for x in np.r_[.06, H_, L - .06]: z = float(cam(x)); block(b, (.065, 1.74 if .5 < x < 8.5 else 1.30, .075), (x, 0, z - .247), mat=GIRON, seed=key_seed(seed, "cb", x), **{**KG, "step": .3})
    for s in (-1, 1):
        N = np.r_[X0, H_, X1]; Pz = pc(N); Pz[[0, -1]] = HT + .165
        for k in range(len(N) - 1):                                                                 # eye bars: two flat links and one between them, in turn
            p, q = A([N[k], s * ys, Pz[k]]), A([N[k + 1], s * ys, Pz[k + 1]]); u = unit(q - p)
            for o in ((-.020, .020) if k % 2 else (0.,)): beam(b, p + Y * o + u * .02, q + Y * o - u * .02, .012, .048, GIRON, key_seed(seed, "e", k, o, s), up=np.cross(u, Y), **KG); [lathe(b, [(0, -.0078), (.046, -.0078), (.046, .0078), (0, .0078)], c + Y * o, Y, 18, GIRON, 3, closed=False) for c in (p, q)]
        [rod(b, (x, s * ys - .045, z), (x, s * ys + .045, z), .018, core.IRON, 4, 12) for x, z in zip(N[1:-1], Pz[1:-1])]
        for x, z in zip(N[1:-1], Pz[1:-1]): zc = float(cam(x)); rod(b, (x, s * ys, z - .01), (x, s * ys, zc - .30), .0125, GIRON, key_seed(seed, "hg", x, s), 9); lathe(b, [(0, 0), (.028, 0), (.028, .024), (0, .026)], (x, s * ys, zc - .285), -Z, 6, core.IRON, 2, closed=False); lathe(b, [(0, 0), (.022, 0), (.022, .06), (0, .06)], (x, s * ys, z - .085), Z, 10, GIRON, 2, closed=False)
        for z0, r_ in ((.98, .020), (.52, .013)): q = np.linspace(X0 - .04, X1 + .04, 24); tube(b, np.stack([q, 0 * q + s * (ys - .035), cam(q) + z0], 1), r_, GIRON, 10, key_seed(seed, "r", z0, s))
        for x in H_: zc = float(cam(x)); [lathe(b, [(.0, -.022), (.030, -.012), (.030, .012), (0, .022)], (x, s * (ys - .016), zc + z), Z, 10, GIRON, 2, closed=False) for z in (.98, .52)]
        for x0, xe, k in ((X0, -1.35, 0), (X1, L + 1.35, 1)):                                          # back stays into stone anchors beside the path
            p, q = A([x0, s * ys, HT + .165]), A([xe, s * 1.02, .16]); m = p + (q - p) * .5; u = unit(q - p)
            for a_, c_, oo in ((p, m, (-.02, .02)), (m, q, (0,))): [beam(b, a_ + Y * o + u * .01, c_ + Y * o - u * .01, .012, .048, GIRON, key_seed(seed, "bs", k, s, o), up=np.cross(u, Y), **KG) for o in oo]
            lathe(b, [(0, -.034), (.046, -.034), (.046, .034), (0, .034)], m, Y, 18, GIRON, 3, closed=False); block(b, (.95, .56, .78), (xe + (-.12 if k == 0 else .12), s * 1.06, -.10), mat=LIME, seed=key_seed(seed, "an", k, s), r=.04, step=.09, amp=.008, chips=.022, moss=.45, wet=.2, grime=.55); block(b, (.24, .22, .03), (xe, s * 1.02, .30), mat=GIRON, seed=4, **{**KG, "r": .006}); lathe(b, [(0, -.055), (.050, -.055), (.050, .055), (0, .055)], (xe, s * 1.02, .355), Y, 16, GIRON, 3, closed=False)
    for x0, x1, k in ((-.02, 1.05, 0), (L - 1.05, L + .02, 1)):                                          # stone sills under the towers
        for s in (-1, 1): block(b, (x1 - x0, .52, .62), ((x0 + x1) / 2, s * 1.02, -.355), mat=LIME, seed=key_seed(seed, "sl", k, s), r=.03, step=.10, amp=.007, chips=.018, moss=.4, wet=.2)
        block(b, (.42, 1.50, .34), (x0 + .20 if k == 0 else x1 - .20, 0, -.46), mat=LIME, seed=key_seed(seed, "sm", k), r=.03, step=.10, amp=.007, chips=.018, moss=.4, wet=.2)
    for x in (X0, X1): _aframe(b, x, key_seed(seed, "af", x))
    b.paint(lambda V, C: C + np.stack([.2 * sstep(.1, -.2, V[:, 2]), 0 * V[:, 0], .3 * sstep(.05, -.15, V[:, 2]), 0 * V[:, 0]], 1)); e = np.linspace(0, L, 10); hu = [[(x, y, float(cam(x)) - q) for x in (a, c) for y in (-.60, .60) for q in (0, .1)] for a, c in pairs(e)] + [[(x, s * y, float(cam(x)) + q) for x in (a, c) for y in (.70, .86) for q in (0, 1.02)] for s in (-1, 1) for a, c in pairs(np.linspace(X0, X1, 6))]
    hu += [box_hull(x - .36, x + .36, *sorted((s * .78, s * 1.12)), -.05, 2.9) for x in (X0, X1) for s in (-1, 1)] + [box_hull(x - .06, x + .06, -.8, .8, 2.45, 3.1) for x in (X0, X1)] + [box_hull(a, c, *sorted((s * .77, s * 1.28)), -.66, -.045) for a, c in ((-.02, 1.05), (L - 1.05, L + .02)) for s in (-1, 1)] + [box_hull(x - .48, x + .48, *sorted((s * .78, s * 1.34)), -.49, .30) for x in (-1.47, L + 1.47) for s in (-1, 1)]
    return res(b, hu, module=(9, 0, 0), tiles=(), connections=run_con(L), pivot="start of the span on the centre line, z = 0 path level at both ends", view=dict(WV, az=-128, eye=2.0, fill=.90, ground_z=-.45), close=dict(at=(4.5, -.5, .5), dist=2.6, az=-125, pitch=18),
        notes="Iron footbridge 9 m long hung from chains of flat eye bars over two riveted A frames 3.1 m high. The deck is an open grating of upright bars, so spray and rain fall through; it rises 0.20 m to the middle. Clear width 1.2 m between the stringers, rails at 0.98 m, headroom 2.46 m under the frames. The anchor stones stand beside the path 1.5 m before and behind the span. Static mesh, no sway.")

def _porch_roof(b, x0, x1, seed, ribs, seams):
    R = 1.92; ha = math.asin(1.56 / R); zc = 3.18 - R; n = 25; t = np.linspace(math.pi / 2 - ha, math.pi / 2 + ha, n); xs = np.linspace(x0, x1, max(3, int((x1 - x0) / .25) + 1)); arc_ = lambda r, tt=t: np.stack([r * np.cos(tt), zc + r * np.sin(tt)], 1); a = arc_(R)
    slab_grid(b, np.stack([np.c_[np.full(len(xs), y) * 0 + xs, np.full(len(xs), y), np.full(len(xs), z)] for y, z in a[::-1]], 1), .012, COPPER, key_seed(seed, "cu"), .1, 0., .35)
    for k, x in enumerate(seams): p = arc_(R + .012); sweep(b, np.c_[np.full(n, x), p], X, nrm_rows(np.c_[0 * t, np.cos(t), np.sin(t)]), .022, .034, COPPER, key_seed(seed, "sm", k), 6, 5., .4)
    for k in range(13): tt = math.pi / 2 - ha + (k + .5) * 2 * ha / 13; c = (0, (R - .032) * math.cos(tt), zc + (R - .032) * math.sin(tt)); plank(b, (x0, c[1], c[2]), (x1, c[1], c[2]), 2 * ha * R / 13 - .010, .022, key_seed(seed, "bd", k), up=(0, math.cos(tt), math.sin(tt)))
    for k, x in enumerate(ribs): p = arc_(R - .105); sweep(b, np.c_[np.full(n, x), p], X, nrm_rows(np.c_[0 * t, np.cos(t), np.sin(t)]), .085, .12, TIMBER, key_seed(seed, "rb", k), 8, 7., .5)
    ye, ze = a[0]
    for s in (-1, 1):                                                                               # half round gutter on iron hooks
        gy, gz = s * (ye + .055), ze - .035; q = np.linspace(math.pi, 2 * math.pi, 9); slab_grid(b, np.stack([np.c_[xs, np.full(len(xs), gy + .068 * math.cos(u)), np.full(len(xs), gz + .068 * math.sin(u))] for u in q], 1), .005, COPPER, key_seed(seed, "gt", s), .2, .1, .5); tube(b, np.stack([xs, 0 * xs + gy + s * .068, 0 * xs + gz], 1), .009, COPPER, 7, 3, caps=False)
        for x in ribs: flat(b, [(x + .06, s * (ye - .16), ze + .02), (x + .06, gy - s * .076, gz + .005), (x + .06, gy, gz - .076), (x + .06, gy + s * .080, gz + .012)], .028, .006, key_seed(seed, "hk", x, s), n=14)
    return ye, ze
def _porch_deck(b, x0, x1, seed):
    n = int(round((x1 - x0) / .1667)); g = np.random.default_rng(seed); p = (x1 - x0) / n
    for i in range(n): plank(b, (x0 + p * (i + .5), -1.30, -.022 + g.uniform(-.002, .002)), (x0 + p * (i + .5), 1.30, -.022), p - .012, .044, key_seed(seed, "pk", i), wet=.12, moss=.06); nails(b, [(x0 + p * (i + .5) + e, y, 0) for y in (-1.06, 0, 1.06) for e in (-.03, .03)], Z, .006, key_seed(seed, "n", i))
    for y in (-1.10, 0, 1.10): beam(b, (x0, y, -.180), (x1, y, -.180), .16, .27, TIMBER, key_seed(seed, "bm", y), **{**TM, "moss": .15, "wet": .15})
def _louvres(b, x0, x1, y, z0, z1, seed):
    n = int((z1 - z0) / .125); [plank(b, (x0, y, z0 + (k + .5) * (z1 - z0) / n), (x1, y, z0 + (k + .5) * (z1 - z0) / n), .150, .020, key_seed(seed, k), up=(0, -.68, .73), wet=.2) for k in range(n)]
SPR = dict(WV, az=-140, eye=1.75, fill=.80, ground_z=-.35)
def _porch_side(b, x0, x1, posts, seed):
    for s in (-1, 1): beam(b, (x0, s * 1.20, 2.40), (x1, s * 1.20, 2.40), .13, .15, TIMBER, key_seed(seed, "pl", s), **TM); beam(b, (x0, s * 1.20, .055), (x1, s * 1.20, .055), .10, .09, TIMBER, key_seed(seed, "sl", s), **TM); [beam(b, (x, s * 1.20, .0), (x, s * 1.20, 2.33), .125, .125, TIMBER, key_seed(seed, "po", x, s), up=X, **TM) for x in posts]
    e = [x0] + [q for x in posts for q in (x - .063, x + .063)] + [x1]; sp = [(a, c) for a, c in zip(e[::2], e[1::2]) if c - a > .10]
    for a, c in sp: _louvres(b, a, c, -1.20, .14, 1.62, key_seed(seed, "lv", a)); plank(b, (a, -1.20, 1.66), (c, -1.20, 1.66), .10, .05, key_seed(seed, "lt", a)); [plank(b, (a, 1.20, z), (c, 1.20, z), .06, .085, key_seed(seed, "rl", a, z)) for z in (.98, .54)]
@lean(.8)
def storm_bay(seed):
    b = PBuf(); L = 2.; _porch_deck(b, 0, L, 4971); _porch_side(b, 0, L, (1.,), seed); _porch_roof(b, 0, L, seed, (1.,), (.25, .75, 1.25, 1.75)); [brace(b, [(1., s * 1.13, 1.78), (1., s * 1.05, 2.12), (1., s * .74, 2.44)], .06, .07, TIMBER, 5) for s in (-1, 1)]; weather(b, .2, .2, .1, seed)
    return res(b, [box_hull(0, L, -1.3, 1.3, -.3, 0)] + [box_hull(0, L, *sorted((s * 1.13, s * 1.27)), 0, 1.7 if s < 0 else 1.03) for s in (-1, 1)] + [[(x, y, z) for x in (0, L) for y, z in ((-1.6, 2.3), (1.6, 2.3), (-1.1, 2.95), (1.1, 2.95), (0, 3.2))]], module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the bay on the centre line, z = 0 deck", view=SPR, close=dict(at=(1., -1.0, 1.4), dist=2.4, az=-140, pitch=6), notes="Repeatable bay behind ORRA-1618_StormPorch_BarrelRoof: copper barrel roof with standing seams on a bent rib, louvres on the weather side (-Y), open rail on the lee side, gutters on both eaves. Clear width 2.26 m, headroom 2.3 m at the sides and 3.0 m in the middle. Beams under the deck are 0.32 m deep and need support every 4 m.")
@lean(.7)
def storm_porch(seed):
    b = PBuf(); L = 2.4; X0 = .55; _porch_deck(b, X0, L, key_seed(4972)); _porch_side(b, X0 + .42, L, (2.0,), seed); ye, ze = _porch_roof(b, .10, L, seed, (.18, 1.1, 2.0), (.14, .65, 1.15, 1.65, 2.15)); [brace(b, [(2., s * 1.13, 1.78), (2., s * 1.05, 2.12), (2., s * .74, 2.44)], .06, .07, TIMBER, 5) for s in (-1, 1)]
    flags(b, [(rect(0, .24, -1.10, -.35), 11), (rect(0, .24, -.35, .42), 12), (rect(0, .24, .42, 1.10), 13)], thick=.14, wet=.35, moss=.2); bardrain(b, .245, X0 - .005, -1.10, 1.10, key_seed(seed, "d"), z=-.010, along="y", mat=GREY, wet=.6); bed_box(b, .0, X0, -1.6, 1.6, -.17, .42, seed=5, wet=.5)
    for s in (-1, 1):                                                                               # stone piers with an iron shoe, carrying the front rib
        hs = fit([.31, .28, .30, .27, .29, .28, .29], 2.02 + .45)
        for o, pos, a0, a1 in (("-x", .02, *sorted((s * 1.10, s * 1.62))), ("+x", .96, *sorted((s * 1.10, s * 1.62))), ("+y" if s > 0 else "-y", s * 1.62, .02, .96), ("-y" if s > 0 else "+y", s * 1.10, .02, .96)): mface(b, o, pos, a0, a1, hs, .34, .7, key_seed(seed, o, s), -.45, depth=.12, moss=.28, wet=.15)
        prism(b, rect(.08, .90, *sorted((s * 1.16, s * 1.56))), ((0, 0, 2.0), np.eye(3)), 2.4, GRIT, 3, grime=.9); block(b, (1.02, .60, .13), (.49, s * 1.36, 2.085), mat=LIME, seed=key_seed(seed, "cp", s), r=.018, step=.07, amp=.004, chips=.012, moss=.25); block(b, (.86, .13, .20), (.49, s * 1.22, 2.25), mat=TIMBER, seed=key_seed(seed, "wp", s), **TM)
        y = s * (ye + .055); cpipe(b, [(.62, y, ze - .10), (.62, y, ze - .20), (.62, y + s * .05, ze - .34), (.62, y + s * .05, .22), (.62, y + s * .05, .14), (.58, y + s * .10, .09)], .036, 5, COPPER, 14); [loop(b, (.62, y + s * .05, z), .041, .008, Z, COPPER, 3, 18, 6) for z in (.6, 1.4, 1.95)]; [beam(b, (.62, s * 1.61, z), (.62, y + s * .02, z), .03, .006, core.IRON, 4, **IK) for z in (.6, 1.4)]
    R = 1.92; ha = math.asin(1.56 / R); zc = 3.18 - R; t = np.linspace(math.pi / 2 - ha, math.pi / 2 + ha, 25); sweep(b, np.c_[np.full(25, .085), (R - .05) * np.cos(t), zc + (R - .05) * np.sin(t)], X, nrm_rows(np.c_[0 * t, np.cos(t), np.sin(t)]), .014, .19, COPPER, 7, 6, 8., .5)          # copper front band
    tm = np.linspace(-.92, .92, 9); [plank(b, (.12, y, 2.36), (.12, y, zc + math.sqrt((R - .14) ** 2 - y ** 2)), .20, .024, key_seed(seed, "gb", y), up=X) for y in tm]; yb = np.linspace(-1.12, 1.12, 13); sweep(b, np.stack([0 * yb + .12, yb, 2.32 + .10 * (1 - (yb / 1.12) ** 2)], 1), X, Z, .09, .13, TIMBER, key_seed(seed, "ar"), 8, 7., .5)
    weather(b, .2, .22, .1, seed); wetzone(b, .3, -.1, .3, .25, .2)
    return res(b, [box_hull(0, L, -1.3, 1.3, -.3, 0)] + [box_hull(0, 1.0, *sorted((s * 1.09, s * 1.63)), -.45, 2.35) for s in (-1, 1)] + [box_hull(1.0, L, *sorted((s * 1.13, s * 1.27)), 0, 1.7 if s < 0 else 1.03) for s in (-1, 1)] + [[(x, y, z) for x in (.1, L) for y, z in ((-1.6, 2.33), (1.6, 2.33), (-1.1, 2.95), (1.1, 2.95), (0, 3.2))]], clips=tile_clips(None, L), module=(2.4, 0, 0), connections=[("street", (0, 0, 0), (-1, 0, 0)), ("bays", (L, 0, 0), (1, 0, 0))], pivot="front of the sill on the centre line, z = 0 deck; the bridge goes on along +X", view=dict(SPR, az=-158, fill=.86), close=dict(at=(.3, -.9, 1.7), dist=2.6, az=-158, pitch=4),
        notes="Entrance of a covered bridge on a windy shore: stone piers, a boarded front under a copper band, and a copper barrel roof whose gutters lead through downpipes to the ground. A drain of stone bars across the threshold keeps street water off the deck. Clear width 2.2 m, headroom 2.25 m. Continue with ORRA-1618_StormPorch_BarrelBay2m and close the far end with the same piece turned by 180 degrees.")

HPX, HPR, HPS = 3.2, 1.15, 3.2 * 2 + 1.15 * math.pi
def _hp(s, v, dz=0., rise=1.0):
    """Hairpin map: s along the middle line, v to the left (inner side) -> world."""
    s, v = np.broadcast_arrays(A(s, float), A(v, float)); a = HPR * math.pi; t = np.clip((s - HPX) / HPR, 0, math.pi); r = HPR - v; e0, e1 = np.minimum(s - HPX, 0), np.maximum(s - HPX - a, 0); x = HPX + e0 + r * np.sin(t) - e1; y = -r * np.cos(t); z = rise * np.clip(s / HPS, 0, 1); return np.stack([x, y, z + dz], -1)
@lean(.50)
def rock_hairpin(seed):
    b = PBuf(); g = np.random.default_rng(seed); c = PBuf(); f = lambda V: _hp(V[:, 0], V[:, 1], V[:, 2]); L = HPS; sg = 5.6                                # gutter on the inner side from s = 0 to sg
    n = 40; [bed_box(c, L * i / n, L * (i + 1) / n, -.70, .70, -.045, .16, seed=4) for i in range(n)]; P = rows_(L, -.70, .70, (.40, .52, .46), .42, .74, key_seed(4981), False); P2 = []
    cd = (1.55, 1.85)                                                                              # cross drain under a row of bars
    for p, i in P:
        for q in (clip_poly(p, (1, 0), cd[0]), clip_poly(p, (-1, 0), -cd[1])):
            if q is not None and poly_area(q) > .02: P2.append((q, key_seed(i, q[0][0])))
    flags(c, P2, thick=.08, wet=.15, moss=.3, rr=.014, amp=.004); bardrain(c, cd[0], cd[1], -.80, .72, key_seed(seed, "cd"), z=-.008, along="y", mat=GREY, wet=.5)
    for k, (a, e) in enumerate(pairs(cuts(sg, .30, .50, 4982))):                                       # hewn gutter
        t = PBuf(); block(t, (e - a - .010, .27, .16), ((a + e) / 2, .845, -.055), mat=LIME, seed=key_seed(seed, "gu", k), r=.014, step=(.05, .030, .08), amp=.005, chips=.012, moss=.45, wet=.7, grime=.6); c.merge(t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .070 * np.clip(np.sin(np.pi * np.clip((V[:, 1] - .735) / .22, 0, 1)), 0, 1) ** .8 * (V[:, 2] > -.08)]))
    for k, (a, e) in enumerate(pairs(cuts(L, .28, .50, 4983))): r = np.random.default_rng(key_seed(4984, k)); block(c, (e - a - .012, .20 + r.uniform(-.02, .02), .36), ((a + e) / 2, -.80, -.09 + r.uniform(-.02, .02)), rot("z", r.uniform(-.03, .03)), LIME, key_seed(4985, k), r=.030, step=.055, amp=.010, chips=.020, moss=.5, wet=.2, grime=.6)
    c.deform(f); b.merge(c)
    G = np.stack([np.stack([_hp(s, v, z + .02 * math.sin(s * 3 + v * 7)) for v, z in ((-.80, -.06), (-1.05, -.20), (-1.22, -.62), (-1.25, -1.15))]) for s in np.linspace(0, L, 40)]); slab_grid(b, G[:, ::-1], .05, core.EARTH, 5, .25, .65, .4)                      # earth shoulder outside
    zl, zu = (lambda x: float(_hp(min(x, HPX), 0)[2])), (lambda x: float(_hp(L - min(x, HPX), 0)[2])); k = 0
    for ci in range(6):
        x = 0.
        while x < HPX + .55:
            r = np.random.default_rng(key_seed(4986, ci, k)); k += 1; l = r.uniform(.26, .52); h = .205; xm = x + l / 2; x += l; z0 = zl(xm) - .10 + ci * h
            if z0 > zu(xm) - .02: continue
            block(b, (l - .008, r.uniform(.30, .40), min(h, zu(xm) + .06 - z0) + .01), (xm, .06 + ci * .025 + r.uniform(-.02, .02), z0 + h / 2), rot("z", r.uniform(-.06, .06)) @ rot("x", r.uniform(-.04, .04)), LIME, key_seed(4987, ci, k), r=.030, step=.05, amp=.013, freq=5, chips=.024, moss=.55, wet=.35, grime=.55)
    for k, (s, v, sc) in enumerate(((5.10, .92, .20), (5.55, .94, .16), (6.0, .92, .19), (6.45, .86, .17), (6.9, .84, .16))): p = _hp(s, v, .04); blob(b, p, (sc * 1.2, sc, sc * .9), LIME, key_seed(seed, "rk", k), 4, amp=.12, facet=.32, moss=.6, wet=.4)
    for k, (a, e) in enumerate(pairs(cuts(HPX - .3, .32, .56, 4988))): s0, s1 = L - a, L - e; m = _hp((s0 + s1) / 2, .80, .0); r = np.random.default_rng(key_seed(4989, k)); block(b, (e - a - .012, .24, .30), m + Z * (-.03 + r.uniform(-.015, .02)), rot("y", math.atan(1. / L)) @ rot("z", r.uniform(-.03, .03)), LIME, key_seed(4990, k), r=.03, step=.055, amp=.010, chips=.02, moss=.5, grime=.6)
    prism(b, ccw([(.0, -.35), (HPX, -.2), (HPX + .3, .2), (HPX + .1, .62), (0, .92)]), frame((0, .42, 0), (0, -1, 0)), .30, core.EARTH, 6, wet=.4, grime=.6)
    S_ = np.linspace(2.35, 7.7, 8); Q = [_hp(s, -.80, .05) for s in S_]                                    # iron posts and chain round the outside
    for k, p in enumerate(Q): lathe(b, [(0, -.12), (.050, -.12), (.050, .012), (.024, .030), (.019, .06), (.017, .86), (.030, .875), (.036, .905), (.024, .935), (0, .945)], p, Z, 12, GIRON, k, closed=False)
    for p, q in zip(Q[:-1], Q[1:]): chainline(b, p + Z * .80, q + Z * .80, .10, .0118, key_seed(seed, "c", p[0])); chainline(b, p + Z * .42, q + Z * .42, .08, .0100, key_seed(seed, "c2", p[0]))
    wp = _hp(5.55, .98, .30); streak(b, [(float(wp[0]), float(wp[1]), .75, .6, .22)]); ferns(b, [_hp(5.35, .99, .12), _hp(6.2, .98, .10), (.9, .10, .52), (2.0, .10, .60)], seed, 8, .26); tufts(b, [_hp(g.uniform(.2, L - .2), -g.uniform(.95, 1.06), -.12) for _ in range(26)], seed, (.10, .28)); weather(b, .3, .35, .25, seed)
    hu = []; q = np.r_[0, 1.6, HPX, np.linspace(HPX, L - HPX, 9)[1:], L - 1.6, L]
    for a, e in pairs(q): hu.append([tuple(_hp(s, v, -d)) for s in (a, e) for v in (-.92, .98 if e <= sg + .3 else .92) for d in (0., .5)])
    hu += [[(x, y, z) for x, z0, z1 in ((0, zl(0) - .1, zu(0) + .10), (HPX, zl(HPX) - .1, zu(HPX) + .10)) for y in (-.10, .24) for z in (z0, z1)]]; hu += fence_hulls([tuple(_hp(s, -.80)) for s in S_], .9, .05)
    return res(b, hu, module=None, connections=[("lower path", (0, -HPR, 0), (-1, 0, 0)), ("upper path", (0, HPR, 1.), (-1, 0, 0))], pivot="start of the lower leg on the axis between the legs, z = 0 at the lower joint; both legs leave along -X", view=dict(WV, az=-38, eye=2.6, fill=.78, ground_z=-.06), close=dict(at=(3.4, -.2, .45), dist=2.6, az=-60, pitch=22),
        notes="Tight turn of a flagged path 1.4 m wide that climbs 1.0 m at an even 10 per cent (4.4 m long, 4.4 m deep). Water that seeps out of the rock at the inside of the turn runs down a hewn gutter and crosses the path under stone bars. Posts with two chains guard the outside. The earth shoulder reaches 1.1 m down to sink into the slope.")

@lean(.62)
def drain_landing(seed):
    b = PBuf(); n, T, H, W = 6, .32, .16, 1.; X0 = n * T; Zl = n * H; D = 2.; pads = steps(b, 0, 0, n, T, H, -W, W, seed, moss=.3, wet=.25); flight_core(b, 0, 0, n, T, H, -W, W, -.35)
    u = PBuf(); steps(u, 0, 0, n, T, H, -W, W, seed + 1, moss=.3, wet=.25); flight_core(u, 0, 0, n, T, H, -W, W, -Zl - .35); u.xform(rot("z", math.pi / 2), (X0 + W, W, Zl)); b.merge(u); moss_pads(b, pads[::2], seed, .012, .04)
    zf = lambda x, y: -.022 * np.clip((np.asarray(y) + 1) / 1.7, 0, 1) + 0 * np.asarray(x); P = rows_(D, -W, .66, (.40, .46, .40, .40), .46, .80, key_seed(seed, "l"), False, X0); flags(b, P, zf, z=Zl, thick=.14, wet=.3, moss=.3); bardrain(b, X0, X0 + D, .67, .97, key_seed(seed, "d"), z=Zl - .024, along="x", mat=GREY, wet=.6); prism(b, rect(X0 + .02, X0 + D, -W + .02, W), ((0, 0, Zl - .13), np.eye(3)), Zl + .22, GRIT, 3, grime=.9, wet=.4)
    WT = 1.05; xw = X0 + D; hs = fit([.27, .25, .28, .24, .26, .25, .27, .24, .25], Zl + WT + .35)                                                               # wall behind the landing with a spout
    mface(b, "-x", xw, -W - .30, W + X0, hs, .34, .62, key_seed(seed, "w"), -.35, depth=.18, moss=.35, wet=.2, clip=lambda p: clip_poly(p, (0, 1), Zl + WT)); mface(b, "+x", xw + .34, -W - .30, W + X0, hs, .34, .62, key_seed(seed, "wb"), -.35, depth=.12, moss=.3, wet=.1); [mface(b, o, y, xw, xw + .34, hs, .3, .5, key_seed(seed, "we", y), -.35, depth=.12, moss=.3) for o, y in (("-y", -W - .30), ("+y", W + X0))]; prism(b, rect(xw + .08, xw + .28, -W - .22, W + X0 - .06), ((0, 0, Zl + WT - .01), np.eye(3)), Zl + WT + .34, GRIT, 4, grime=.9); stonerow(b, (xw + .17, -W - .35, Zl + WT + .12), (xw + .17, W + X0 + .05, Zl + WT + .12), .46, .12, key_seed(seed, "cp"), .55, .85, moss=.35)
    ys, zs = .40, Zl + .72; c = PBuf(); block(c, (.34, .20, .12), (xw - .09, ys, zs), mat=GREY, seed=key_seed(seed, "sp"), r=.016, step=(.03, .025, .04), amp=.003, chips=.008, moss=.35, wet=.8); b.merge(c.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .055 * np.clip(1 - ((V[:, 1] - ys) / .06) ** 2, 0, 1) * (V[:, 2] > zs) + .04 * np.clip((xw - V[:, 0]) / .26, 0, 1) * (V[:, 2] < zs)])); block(b, (.05, .34, .40), (xw - .012, ys, zs + .02), mat=LIME, seed=key_seed(seed, "sb"), r=.014, step=.05, amp=.003, chips=.010, moss=.35, wet=.5); streak(b, [(xw, ys, zs - .04, .75, .10)]); block(b, (.34, .44, .10), (xw - .19, ys + .02, Zl + .012), mat=GREY, seed=key_seed(seed, "sl"), r=.02, step=.05, amp=.004, chips=.01, moss=.4, wet=.9)
    [side_face(b, X0, W + .005 if s > 0 else W + .005, s, lambda x: x / T * H, key_seed(seed, "sf", s), z0=-.35) for s in (-1, 1)]; mface(b, "-y", -W - .005, X0, xw, fit([.27, .25, .28, .26, .25], Zl + .33), .34, .62, key_seed(seed, "lf"), -.35, depth=.14, moss=.4, wet=.2); mface(b, "-x", X0 - .005, W, W + X0, hs, .30, .56, key_seed(seed, "uf"), -.35, depth=.14, moss=.4, wet=.2, clip=under(lambda y: Zl + max(0., (y - W)) / T * H))
    irail(b, [(.08, -W + .10, H), (X0 * .52, -W + .10, 4 * H), (X0 + .10, -W + .10, Zl), (X0 + .95, -W + .10, Zl), (xw - .12, -W + .10, Zl)], key_seed(seed, "r1"), ext=.0); irail(b, [(.08, W - .10, H), (X0 * .52, W - .10, 4 * H), (X0 + .10, W - .10, Zl)], key_seed(seed, "r2")); irail(b, [(X0 + .10, W + .08, Zl + H), (X0 + .10, W + X0 * .52, Zl + 4 * H), (X0 + .10, W + X0 - .10, 2 * Zl)], key_seed(seed, "r3"))
    weather(b, .3, .3, .2, seed); hu = [flight_hull(0, 0, n, T, H, -W, W, -.35), box_hull(X0, xw, -W, W, -.35, Zl - .012), rz(flight_hull(0, 0, n, T, H, -W, W, -Zl - .3), t=(X0 + W, W, Zl)), box_hull(xw - .02, xw + .36, -W - .3, W + X0, -.35, Zl + WT + .12)]
    hu += fence_hulls([(.08, -W + .10, H), (X0 + .10, -W + .10, Zl)]) + fence_hulls([(X0 + .10, -W + .10, Zl), (xw - .12, -W + .10, Zl)]) + fence_hulls([(.08, W - .10, H), (X0 + .10, W - .10, Zl)]) + fence_hulls([(X0 + .10, W + .08, Zl + H), (X0 + .10, W + X0 - .10, 2 * Zl)])
    return res(b, hu, module=None, connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (round(X0 + W, 3), round(W + X0, 3), round(2 * Zl, 3)), (0, 1, 0))], pivot="foot of the lower flight on the centre line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-140, eye=2.3, fill=.86, ground_z=-.02), close=dict(at=(2.7, .4, 1.15), dist=2.5, az=-160, pitch=24),
        notes="Harbour stair with a quarter turn to the left: 6 risers of 0.16 m, a landing of 2 x 2 m, 6 risers more; 1.92 m rise in total. The landing falls to a drain of stone bars at the foot of the upper flight, and a stone spout in the back wall empties beside it. Pipe rails with ball joints, clear width 1.6 m. Mirror with scale Y = -1 for a turn to the right.")
