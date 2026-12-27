"""V4, ORRA-1701 to 1720: crops ripening, tools and farm buildings in daily use."""
from agri_base import *

# ------------------------------------------------------------------ 1701 log crib with a leaning lattice of squashes
@lean(.62)
def crib_bed(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, r = 2.4, 1.3, .062; y0, y1 = 0., W; ez = lambda k: r + .115 * k
    for k in range(4):
        for y in (y0 + r, y1 - r): bar(b, (-.13 + g.normal(0, .02), y, ez(k)), (L + .13 + g.normal(0, .02), y, ez(k)), r * g.uniform(.95, 1.04), key_seed(seed, "l", k, y), TIMBER, 12, .006, .08, 10, moss=.12)
        for x in (.06, L - .06): bar(b, (x, y0 - .13 + g.normal(0, .02), ez(k) - .0575), (x, y1 + .13 + g.normal(0, .02), ez(k) - .0575), r * .98, key_seed(seed, "s", k, x), TIMBER, 12, .005, .08, 8, moss=.12)
    block(b, (L - .20, W - .20, .36), (L / 2, W / 2, .18), mat=SOIL, seed=seed, r=.01, step=.4, amp=0.); zf = soil_box(b, .10, L - .10, r * 1.6, W - r * 1.6, .40, seed)
    for x in (.16, L - .16): bar(b, (x, W + .52, -.25), (x, W + .52, 1.62), .036, key_seed(seed, "p", x), TIMBER, 10, .010); bar(b, (x, .30, .36), (x, W + .66, 1.76), .032, key_seed(seed, "r", x), TIMBER, 10, .012); lash(b, (x, W + .52, 1.575), (0, 1.02, 1.05), .055, key_seed(seed, "w", x), 4)
    dy, dz = W + .36, 1.40; u = unit([0, dy, dz]); nn = np.cross(X, u); O = A([0, .30, .36]); S = math.hypot(dy, dz); at_ = lambda x, s, h=0.: A([x, 0, 0]) + O + u * s + nn * h
    rails = []
    for i, s in enumerate(np.linspace(.42, S - .12, 7)): rails.append((at_(.05 + g.uniform(-.05, .03), s, .042), at_(L - .05 + g.uniform(-.03, .05), s + g.normal(0, .02), .042))); bar(b, *rails[-1], .017, key_seed(seed, "c", i), TIMBER, 8, .012); [lash(b, at_(x, s, .036), nn, .024, key_seed(seed, "k", i, x), 2, .004) for x in (.16, L - .16)]
    for i, x in enumerate(np.linspace(.45, L - .45, 6)): bar(b, at_(x, .34, .072), at_(x + g.normal(0, .04), S - .04, .072), .012, key_seed(seed, "v", i), TIMBER, 7, .012)
    st = []                                                                                    # stems climb from the soil over the lattice
    for i, x in enumerate((.42, .95, 1.50, 1.98)):
        q = [A([x, .34, on(zf, x, .34) - .02]), at_(x + .02, .25, .10)]; w = x
        for s in np.linspace(.55, S * g.uniform(.86, .98), 7): w = np.clip(w + g.uniform(-.24, .24), .12, L - .12); q.append(at_(w, s, .105 + g.uniform(0, .02)))
        q = path(key_seed(seed, "st", i), q, .02, 34); limb(b, q, np.linspace(.010, .004, 34), ATLAS, key_seed(seed, "m", i), seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.06, .10), sway=(0, .1)); st.append(q)
    st = np.vstack([q[5:] for q in st]); n = 150; root = st[g.integers(0, len(st), n)]; p = root + np.c_[g.normal(0, .10, n), g.normal(0, .08, n), g.normal(0, .02, n)]; up = nn * 1. + Z * .5; tip = p + (up * g.uniform(.07, .17, n)[:, None]) + np.c_[g.normal(0, .07, (n, 2)), 0 * p[:, 0]]; spikes(b, root, tip, .0042, CELL["stalk_green"], .3, .2, 0., seed); a = g.uniform(0, 6.283, n); d = np.c_[np.cos(a), np.sin(a), -.15 + 0 * a]; R = g.uniform(.13, .22, n)
    leaves(b, tip - nrm(d) * (R * .15)[:, None], nrm(d), up + g.normal(0, .25, (n, 3)), R, R * 1.05, CELL["creeper"], LEAF_HEART, .30, up, .5, .18, .5, g.random(n), g.random(n), curl=.18)
    for i in range(7): k = int(g.integers(0, n)); flower(b, tip[k] + up * .03, up, .055, 5, "fruit_gold", key_seed(seed, "f", i), .2)
    for i, (x, s, k, R_) in enumerate(((.45, 1.05, "squash", .135), (.98, .78, "gourd", .080), (1.34, 1.45, "squash", .120), (1.72, 1.05, "gourd", .085), (2.05, 1.55, "squash", .110), (.72, 1.72, "gourd", .072), (1.62, 1.86, "squash", .100))):
        h = R_ * (.72 if k == "squash" else 1.70); r0, r1 = min(rails, key=lambda r: abs((r[0] - O) @ u - s)); t = r0 + (r1 - r0) * (x - r0[0]) / (r1[0] - r0[0]); c = t - Z * (.17 + h); fruit(b, c, R_, k, key_seed(seed, "q", i), "fruit_gold" if i % 3 else "succulent", 3, Z); tube(b, [t + nn * .020 + u * .010, t + nn * .010 - u * .021, t - Z * .08, c + Z * h * .95], .005, ROPE, 5, seed + i); lash(b, t, X, .021, key_seed(seed, "ql", i), 2, .004)
    [at(b, (x, y, on(zf, x, y) - .01), rosette, key_seed(seed, "lo", x), 5, .17, .16, "creeper", LEAF_HEART, (.3, 1.1), .3, .10) for x, y in ((.35, .22), (1.25, .25), (2.1, .20), (.75, .8), (1.75, .85))]
    weather(b, .35, .5, .25, seed); H = [box_hull(-.13, L + .13, -.13, W + .13, 0, .48)] + [box_hull(x - .05, x + .05, W + .46, W + .58, 0, 1.6) for x in (.16, L - .16)] + [[tuple(at_(x, s, h)) for x in (.04, L - .04) for s in (.3, S) for h in (0, .16)]]
    return res(b, H, pivot="front left corner of the crib at ground level", view=dict(FV, fill=.78), close=dict(at=(.9, .9, 1.05), dist=1.6), notes="Bed of notched round logs, 2.4 x 1.3 m and 0.48 m high, seven log rounds. A lattice of poles leans from the soil over the back edge and carries four squash plants; the fruit hangs below it, where it can be cut standing behind the bed. Leaves carry wind data.")

# ------------------------------------------------------------------ 1702 low garden wall with lavender behind it
WL = 3. * math.pi / 4
def _lav_wall(b, L, seed, bend_=None):
    """Front wall 0.46 m high with a coping, bed 0.62 m deep, low kerb at the back. Joints on both ends match from piece to piece."""
    q = PBuf(); wall_face(q, frame((0, 0, 0), (0, -1, 0)), courses(L, [.15, .13, .12], .24, .44, key_seed(9, "lw"), 0, 0.), depth=.14, moss=.22, spacing=.06, rr=.016, dome=.010, amp=.005, chips=.010); wall_face(q, frame((0, .24, 0), (0, 1, 0)), courses(L, [.15, .13, .12], .24, .44, key_seed(9, "lb"), 0, 0., True, -L), depth=.10, moss=.1, spacing=.09)
    prism(q, rect(.001, L - .001, .05, .20), ((0, 0, .395), np.eye(3)), .42, GRIT, 3, grime=.8); n = max(3, int(round(L / .56))); g = np.random.default_rng(seed)
    for i in range(n): block(q, (L / n - .008, .30, .065), (L * (i + .5) / n, .12, .4325), mat=LIME, seed=key_seed(seed, "c", i), r=.016, step=(.07, .06, .06), amp=.004, chips=.010, moss=.30, grime=.6)
    for i in range(m := int(round(L / .40))): block(q, (L / m - .009, .11, .24), (L * (i + .5) / m, .90, .07), mat=LIME, seed=key_seed(seed, "k", i), r=.014, step=(.08, .06, .06), amp=.004, chips=.010, moss=.35, grime=.6)
    zs = lambda x, y: .335 - .19 * sstep(.35, .82, y) + .016 * pnoise_xy(x, y, L, 9, 4, 2) + .008 * pnoise_xy(x, y, L, 26, 5, 1); field(q, 0, L, .22, .87, .075, zs, SOIL, lambda x, y, z: np.stack([.2 + 0 * x, 0 * x, .35 + 0 * x, .5 + 0 * x], -1))
    if bend_: q.deform(bend_)
    b.merge(q); f = bend_ or (lambda V: V); return lambda x, y: tuple(f(A([[x, y, on(zs, x, y) - .01]]))[0])
def _lavender(b, P, seed):
    g = np.random.default_rng(seed)
    for i, p in enumerate(P): R = g.uniform(.15, .19); mound(b, key_seed(seed, "m", i), p, R, R * 1.25, ("pale", "needle_dwarf"), .055, .0085, 42, 7, LEAF2); at(b, (p[0], p[1], p[2] + R * .55), spires, key_seed(seed, "s", i), (0, 0, 0), R * 1.05, (.20, .36), 22, "petal_purple", "stalk_green")
def lavender_wall(seed):
    b = PBuf(); L = 2.; f = _lav_wall(b, L, seed); g = np.random.default_rng(seed); _lavender(b, [f(x + g.normal(0, .02), .50 + .07 * (-1) ** i) for i, x in enumerate(np.arange(.20, L, .32))], seed); weather(b, .4, .5, .2, seed)
    return res(b, [box_hull(0, L, -.03, .27, 0, .465), box_hull(0, L, .27, .955, 0, .25)], module=(L, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="start of the front face at ground level", view=dict(FV), close=dict(at=(1., .1, .5), dist=1.3), notes="Straight piece of the lavender wall, 2 m long and 0.95 m deep; the wall is 0.46 m high. Same section as the curved piece ORRA-1702.")
@lean(.8)
def lavender_curve(seed):
    b = PBuf(); f = _lav_wall(b, WL, seed, bent(3.)); g = np.random.default_rng(seed); _lavender(b, [f(x + g.normal(0, .02), .50 + .08 * (-1) ** i) for i, x in enumerate(np.arange(.20, WL - .1, .34))], seed)
    m = bent(3.); on_ = lambda x, y, z: tuple(m(A([[x, y, z]], float))[0]); basket(b, on_(1.05, .12, .462), .115, .165, .13, seed, 14, .008, .4, .72, .17)
    for i in range(26): a = g.normal(.4, .25); c = A(on_(1.05, .12, .575)) + (g.normal(0, .05), g.normal(0, .03), g.uniform(-.01, .02)); d = A([math.cos(a), math.sin(a), g.normal(.12, .08)]); limb(b, [c - d * .16, c, c + d * .13], .0016, ATLAS, i, seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.08, .2)); sprigs(b, [c + d * q for q in np.linspace(.12, .20, 7)], np.tile(d, (7, 1)), 5, .012, .016, .009, ("petal_purple",), i, None, LEAF2)
    c = A(on_(1.62, .10, .470)); R_ = rot("z", .75); [tube(b, [c + R_ @ A(p) for p in ((.0, 0, .008), (-.06, s * .010, .008), (-.10, s * .040, .008), (-.165, s * .030, .008), (-.175, s * .008, .008))], .0055, IRON, 6, seed) for s in (-1, 1)]; [prism(b, [(0, -.010), (.13, -.002), (.13, .002), (0, .010)], (c + (0, 0, .010 - .004 * i), R_ @ rot("z", .10 * (2 * i - 1))), .0035, IRON, seed + i, grime=.3) for i in (0, 1)]
    weather(b, .4, .5, .2, seed); a = np.linspace(0, math.pi / 4, 4); H = [[on_(3 * q, y, z) for q in (a[i], a[i + 1]) for y in r for z in (0, h)] for i in range(3) for r, h in (((-.03, .27), .465), ((.27, .955), .25))]; e = bow_ends(m, WL)
    return res(b, H, module=(round(float(e[0][0]), 4), round(float(e[0][1]), 4), 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", e[0], e[1])], pivot="start of the front face at ground level", view=dict(FV, az=-100), close=dict(at=on_(1.15, .1, .5), dist=1.3), notes="Low limestone wall that follows a garden path round a bend: 45 degrees, front face on a radius of 3 m, turning left. Lavender in flower behind the coping; a cutting basket and shears lie on the wall. The end is turned 45 degrees; the straight piece continues both ends.")

# ------------------------------------------------------------------ 1703 potatoes in flower on the ridges of ORRA-0203
@lean(.8)
def potato_strip(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W = 4., 3.6; own = lambda x, y: ridges(x, y) + .035 * np.exp(-((y - .6 * np.round(y / .6)) / .13) ** 2); zf = between(own, ridges, L, .3); field(b, 0, L, -W / 2, W / 2, .058, zf, SOIL, lambda x, y, z: np.stack([.30 * sstep(.0, -.09, z), .10 * sstep(.02, -.08, z), np.clip(.35 - 3 * z, 0, 1), .5 + 0 * x], -1)); clods(b, 60, .1, L - .1, -W / 2 + .1, W / 2 - .1, zf, seed, (.010, .026))
    for r_ in range(-2, 3):
        for k in range(10):
            x, y = .2 + k * .4 + g.normal(0, .03), r_ * .6 + g.normal(0, .02); z = on(zf, x, y); R = g.uniform(.17, .22); H = g.uniform(.34, .46); n = 24; a = g.uniform(0, 6.283, n); u = g.uniform(0, 1, n) ** .5; d = np.stack([np.cos(a) * u, np.sin(a) * u, np.sqrt(1 - u * u * .85)], 1); c = A([x, y, z]); p = c + d * [R, R, H * .78]
            for j in range(4): q = arc(c - Z * .03, a[j], g.uniform(.05, .35), g.uniform(0, .4), H * .85, 5); limb(b, q, np.linspace(.006, .003, 5), ATLAS, key_seed(seed, r_, k, j), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.10, .2), sway=(0, .4))
            sprigs(b, p, nrm(d + [0, 0, .3]), 5, .13, .078, .049, ("orchard", "creeper"), key_seed(seed, "s", r_, k), (c + Z * H * .3, (R, R, H)), LEAF4, shade=.30, droop=.25)
            if g.random() < .75:
                for j in range(int(g.integers(1, 4))): f = c + A([g.normal(0, R * .5), g.normal(0, R * .5), H * g.uniform(1.02, 1.16)]); spikes(b, [f - Z * .12], [f], .0022, CELL["stalk_green"], .2, .5, 0., j); [flower(b, f + g.normal(0, .016, 3), UP + g.normal(0, .5, 3), .017, 5, "petal_cream" if (r_ + k) % 4 else "petal_purple", key_seed(seed, r_, k, j, m), .25, LEAF2) for m in range(3)]
    return res(b, module=(L, W, 0), tiles=("x",), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="middle of the start edge, at mean ground level", view=dict(FV, eye=2.3, ground_z=-.09, fill=.86), close=dict(at=(1.7, -.5, .3), dist=1.8), notes="Earthed-up potatoes in flower: five planted ridges, 4 x 3.6 m. Ridge spacing 0.6 m and both end profiles are those of ORRA-0203, so the strips join along X. No collision: use the landscape below it.")

# ------------------------------------------------------------------ 1704 edge of the mowing
@lean(.8)
def scythe_edge(seed):
    b = PBuf(); g = np.random.default_rng(seed); L = 3.; field(b, 0, L, -L / 2, L / 2, .075, stubble_ground, SOIL, lambda x, y, z: np.stack([.1 + 0 * x, 0 * x, np.clip(.3 - 6 * z, 0, 1), .5 + 0 * x], -1)); ys = -1.4 + .2 * np.arange(15); stubble_rows(b, 0, L, ys[:9], stubble_ground, seed, .075)
    for i, y in enumerate(ys[9:]):
        n = (76, 40, 30, 27, 27, 36)[i]; x = (np.arange(n) + g.uniform(.1, .9, n)) * L / n; grain_stems(b, np.c_[x, y + g.normal(0, .035, n)], key_seed(seed, "g", i), h=(.86, 1.04), leaf=i == 0, segs=6 if i == 0 else 4, awns=2 if i < 1 else 1)
    for k, y0 in enumerate((-.95, .02)):                                                         # swaths: all ears point the same way
        n = 165; x = g.uniform(-.0, L, n); q = PBuf(); lie = lambda h: .035 + .085 * np.exp(-(h / .22) ** 2); T, D = [], []
        for i in range(n):
            u = g.normal(0, .11); y = y0 + u; a = math.pi / 2 + g.normal(0, .16) + math.pi; d = A([math.cos(a), math.sin(a), 0]); ln = g.uniform(.62, .80); c0 = A([np.clip(x[i], .10, L - .10), y + .34, 0]); t = np.linspace(0, 1, 4); P = c0 + d * (t * ln)[:, None]; P[:, 2] = stubble_ground(P[:, 0], P[:, 1]) + lie(P[:, 1] - y0) * g.uniform(.35, 1.15) + .012; limb(q, P, np.linspace(.0040, .0024, 4), ATLAS, key_seed(seed, k, i), seg=3, cell=CELL["grass_dry"], k_sp=99, sp=(.25, .5)); T.append(P[-1]); D.append(unit(P[-1] - P[-2] - Z * .02))
        T, D = A(T), A(D); e = np.concatenate([T + D * s for s in (-.015, .02, .055)]); sprigs(q, e, np.tile(D, (3, 1)), 4, .008, .028, .016, ("grass_dry", "seedhead"), seed + k, None, LEAF2, sway=.0, shade=.12, probs=(.8, .2)); needles(q, e[::2], np.tile(D, (3, 1))[::2], 2, .08, .0024, "grass_dry", seed + 2 + k, spread=.35, sway=0.); b.merge(q)
    straw_bits(b, seed + 1, 160, .1, L - .1, -L / 2 + .1, .35, lambda x, y: stubble_ground(x[None], y[None])[0])
    clear_ends(b, L); return res(b, module=(L, L, 0), tiles=("x",), pivot="middle of the start edge, at mean ground level", view=dict(FV, eye=1.9, ground_z=-.02, fill=.84), close=dict(at=(1.4, .05, .15), dist=1.6), notes="Edge of the mowing, 3 x 3 m: standing grain on the +Y side, fresh stubble with two swaths on the -Y side, all ears laid towards -Y. Repeats along X; the stubble side meets ORRA-0204, whose ground and row spacing it keeps. No collision.")

# ------------------------------------------------------------------ 1705 maize
def _maize(b, seed, H, cobs=2, dry=.25):
    g = np.random.default_rng(seed); az = g.uniform(0, 6.28); lean_ = g.uniform(.0, .06); c = arc((0, 0, -.03), g.uniform(0, 6.28), lean_, .06, H * .86, 9); limb(b, c, np.linspace(.017, .008, 9), ATLAS, seed, seg=6, cell=CELL["stalk_green"], k_sp=99, sp=(.10, .2), sway=(0, .45)); n = 11; s = np.linspace(.10, .97, n); P = np.stack([np.interp(s, np.linspace(0, 1, 9), c[:, k]) for k in range(3)], 1); a = az + np.arange(n) * np.pi + g.normal(0, .28, n); ln = np.interp(s, [0, .45, 1], [.50, .86, .42]) * g.uniform(.88, 1.1, n)
    for lo, hi, cell in ((0, 3, "grass_dry"), (3, n, "grass_river")): blades(b, P[lo:hi], a[lo:hi], g.uniform(.22, .42, hi - lo), g.uniform(1.5, 2.3, hi - lo), ln[lo:hi], .092, CELL[cell], seed + lo, 7, twist=.22, shade=.25, wprof=lambda t: np.interp(t, [0, .08, .35, .75, 1], [.30, .75, 1., .62, 0]))
    for k in range(cobs):
        i = 4 + k * 2; p = P[i]; h = A([math.cos(a[i]), math.sin(a[i]), 0]); d = unit(h * .42 + Z); q = PBuf(); L = .21; lathe(q, [(0, 0), (.019, .01), (.030, .06), (.029, .13), (.019, .19), (0, L)], n=9, mat=HUSK, seed=seed + k, closed=False); b.merge(q.xform(basis(d), p + h * .030)); r = 7; w = np.arange(r) * 2 * np.pi / r; B = basis(d); o = np.cos(w)[:, None] * B[:, 0] + np.sin(w)[:, None] * B[:, 1]; leaves(b, p + h * .030 + o * .024 + d * .01, nrm(np.tile(d, (r, 1)) + o * g.uniform(.0, .22, r)[:, None]), o, g.uniform(.20, .27, r), .060, CELL["grass_river" if k else "grass_dry"], LEAF8, -.05, o, .4, .1, .3, 0., g.random(r)); e = p + h * .030 + d * L; blades(b, np.tile(e, (12, 1)), g.uniform(0, 6.28, 12), g.uniform(0, .7, 12), g.uniform(1., 2.2, 12), .09, .004, CELL["seedhead"], seed + 9, 3)
    e = c[-1]; spikes(b, [c[-2]], [e + Z * .20], .005, CELL["grass_dry"], .2, .5, 0., seed); t = 8; w = g.uniform(0, 6.28, t); q = np.stack([arc(e + Z * g.uniform(0, .12), x_, g.uniform(.25, .7), .5, .22, 6) for x_ in w]); D = np.gradient(q, axis=1); sprigs(b, q.reshape(-1, 3), D.reshape(-1, 3), 4, .02, .020, .007, ("grass_dry",), seed + 3, None, LEAF2, sway=.6); [limb(b, x_, .0014, ATLAS, i, seg=3, cell=CELL["grass_dry"], k_sp=99, sp=(.1, .2), sway=(.45, .6)) for i, x_ in enumerate(q)]
def maize_row(seed):
    b = PBuf(); g = np.random.default_rng(seed); [at(b, (x + g.normal(0, .02), g.normal(0, .03), 0), _maize, key_seed(seed, i), g.uniform(1.95, 2.25), 1 + (i % 3 > 0)) for i, x in enumerate(np.arange(.14, 2., .286))]
    return res(b, module=(2, 0, 0), pivot="start of the row at ground level", view=dict(FV, fill=.84), close=dict(at=(.9, 0, 1.15), dist=1.4), notes="Tall broad-leaved grain with ripe cobs, seven plants in a 2 m row, about 2.2 m high. The lowest leaves are dry. Stands on the `ridge` points of ORRA-0203 or on any ground; the row spacing should be 0.6 m or more. Leaves carry wind data. No collision.")
HUSK = tint_instance(STRAW, "GreenHusk", (.72, .86, .50), False)

# ------------------------------------------------------------------ 1706 knee-high grain with a wheel hoe between the rows
def _knee(b, seed, L=2., ys=(-.15, .15), H=(.34, .50)):
    g = np.random.default_rng(seed)
    for y in ys:
        n = int(L * 34); x = np.repeat((np.arange(n) + g.uniform(.2, .8, n)) * L / n, 5); m = len(x); r = np.stack([x + g.normal(0, .008, m), y + g.normal(0, .016, m), np.full(m, -.02)], 1); blades(b, r, g.uniform(0, 6.283, m), g.uniform(.03, .38, m), g.uniform(.5, 1.5, m), g.uniform(*H, m), .013, CELL["grass_river"], key_seed(seed, y), 4, shade=.30)
        k = int(L * 22); x = g.uniform(.02, L - .02, k); P = np.stack([x, y + g.normal(0, .015, k), np.zeros(k)], 1); top = P + np.c_[g.normal(0, .03, (k, 2)), g.uniform(.30, .44, k)]; spikes(b, P, top, .005, CELL["stalk_green"], .3, .5, 0., seed)
def knee_grain(seed):
    b = PBuf(); _knee(b, seed); return res(b, module=(2, 0, 0), pivot="middle between the two rows, at ground level", view=dict(FV, fill=.8), close=dict(at=(.9, 0, .3), dist=1.), notes="Two rows of knee-high young grain, 0.3 m apart, 2 m long and up to 0.48 m high. Repeat along X. No collision.")
@lean(.75)
def wheel_hoe(seed):
    b = PBuf(); _knee(b, seed); q = PBuf(); g = np.random.default_rng(seed); R = .21; iron_wheel(q, (0, 0, R), R, .032, seed, 8);
    for s in (-1, 1): flat(q, [(.02, s * .040, R), (-.10, s * .046, R - .01), (-.30, s * .060, R + .02), (-.42, s * .075, R + .06)], .008, .034, seed, Y); bar(q, (-.30, s * .060, R + .015), (-1.18, s * .23, .93), .0165, key_seed(seed, "h", s), OILED, 9, .006, .1); [bolt(q, p, (0, s, 0), .008, seed) for p in ((-.12, s * .052, R - .008), (-.33, s * .072, R + .035))]; lathe(q, [(0, 0), (.020, .01), (.021, .11), (.017, .13), (0, .13)], (-1.10, s * .214, .865), unit((-.88, s * .17, .715)), 10, LEATHER, seed, closed=False)
    rod(q, (0, -.052, R), (0, .052, R), .011, IRON, seed); beam(q, (-.62, -.115, .470), (-.62, .115, .470), .026, .026, OILED, seed, **KIT); rod(q, (-.86, -.158, .665), (-.86, .158, .665), .008, IRON, seed)
    beam(q, (-.24, -.095, R - .010), (-.24, .095, R - .010), .030, .022, IRON, seed, r=.003, amp=.0004, step=.1)
    for s in (-1, 1): flat(q, [(-.24, s * .080, R - .015), (-.25, s * .082, .11), (-.235, s * .080, .028)], .020, .006, seed, Y); prism(q, ccw([(-.17, s * .080), (-.29, s * .105), (-.31, s * .098), (-.31, s * .020), (-.285, s * .020)]), ((0, 0, .024), rot("y", -.06)), .005, IRON, seed + s, grime=.3)
    b.merge(q.xform(t=(1.42, 0, 0))); return res(b, [box_hull(.2, 1.62, -.24, .24, 0, .45), box_hull(.2, .65, -.26, .26, .45, .98)], pivot="middle between the two rows, at ground level", view=dict(FV, fill=.8), close=dict(at=(1.2, 0, .3), dist=1.2), notes="Two rows of knee-high young grain, 0.3 m apart, 2 m long, with an iron-wheeled hand hoe standing between them. Use it once per field and the plain pair for the rest of the rows.")

# ------------------------------------------------------------------ 1707 kale on bare stems
def _frilled(n=7):
    """Long leaf with a waved, lobed edge."""
    t = np.linspace(.10, .92, n); w = np.interp(t, [0, .3, .62, .85, 1], [.16, .40, .50, .38, .12]) * (1 + .16 * (-1) ** np.arange(n)); T = [(0, 0, 0)]; F = []
    for k in range(n): T += [(t[k], -w[k], .07 * (-1) ** k), (t[k], 0, 0), (t[k], w[k], -.07 * (-1) ** k)]
    T.append((1, 0, -.04)); F += [(0, 2, 1), (0, 3, 2)]; m = len(T) - 1
    for k in range(n - 1): i = 1 + 3 * k; F += [(i, i + 1, i + 4), (i, i + 4, i + 3), (i + 1, i + 2, i + 5), (i + 1, i + 5, i + 4)]
    i = 1 + 3 * (n - 1); F += [(i, i + 1, m), (i + 1, i + 2, m)]; return A(T, float), np.array(F)[:, ::-1]
FRILL = _frilled()
def _kale(b, seed, H):
    g = np.random.default_rng(seed); c = arc((0, 0, -.04), g.uniform(0, 6.28), g.uniform(.0, .10), g.uniform(-.1, .12), H, 9); limb(b, c, np.linspace(.024, .015, 9), ATLAS, seed, seg=8, cell=CELL["twig"], k_sp=99, sp=(.05, .1), sway=(0, .18), shape=lambda s, th: 1 + .10 * np.sin(s * 95 + th) ** 2, tip="stalk_green"); m = 30; s = np.linspace(.15, .80, m); f = lambda s: np.stack([np.interp(s, np.linspace(0, 1, 9), c[:, k]) for k in range(3)], 1); P = f(s); a = np.arange(m) * 2.39996; o = np.c_[np.cos(a), np.sin(a), 0 * a]; spikes(b, P + o * .014, P + o * .034 + Z * .008, .013, CELL["stalk_green"], .4, .1, 0., seed)          # scars of picked leaves
    top = c[-1]; rosette(b, seed + 1, 26, .27, .13, "pale", FRILL, (.06, 1.05), .30, .10, center=top - Z * .10, cup=.30, droop=.30, sizes=(.45, 1.15), jitter=.25); w = 6; a = np.arange(w) * 2.4 + g.uniform(0, 6.28); q = f(np.linspace(.60, .92, w)); o = np.c_[np.cos(a), np.sin(a), 0 * a]; t = q + o * .085 + Z * .03; spikes(b, q, t, .008, CELL["stalk_green"], .3, .2, 0., seed); leaves(b, t, nrm(o - Z * .35), UP, g.uniform(.20, .27, w), .125, CELL["dead_tan" if seed % 4 == 0 else "pale"], FRILL, .4, UP, .4, .2, .4, 0., g.random(w), curl=.25)
@lean(.8)
def kale_row(seed):
    b = PBuf(); g = np.random.default_rng(seed); [at(b, (x + g.normal(0, .02), g.normal(0, .025), 0), _kale, key_seed(seed, i), g.uniform(.46, .78)) for i, x in enumerate((.20, .60, 1.0, 1.4, 1.8))]
    for i in range(4): a = g.uniform(0, 6.28); leaves(b, [(g.uniform(.2, 1.8), g.uniform(-.25, .25), .012)], [(math.cos(a), math.sin(a), 0)], UP, .20, .12, CELL["dead_tan"], FINE, .12, UP, .4, .2, .0, 0., [g.random()], curl=.2)
    return res(b, module=(2, 0, 0), pivot="start of the row at ground level", view=dict(FV, fill=.84), close=dict(at=(.95, 0, .62), dist=1.3), notes="Tall kale picked from below for weeks: five bare scarred stems with leafy crowns, 2 m row, about 1 m high. Stands on the `ridge` points of ORRA-0203. Leaves carry wind data. No collision.")

# ------------------------------------------------------------------ 1708 beans on strings between two high masts
@lean(.75)
def bean_strings(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, H = 4., 3.35; zt = lambda x: 3.18 - .10 * np.sin(np.pi * np.clip(x / L, 0, 1)); zb = .10
    for x, s in ((0, -1), (L, 1)):
        lathe(b, [(0, -.35), (.058, -.35), (.056, 1.2), (.044, H - .04), (.030, H), (0, H + .004)], (x, 0, 0), Z, 12, TIMBER, key_seed(seed, x), closed=False, rfn=lambda th, r: r * (1 + .05 * np.sin(2 * th + 1))); band(b, .046, H - .24, H - .20, .005, seed, (x, 0, 0)); band(b, .054, .06, .11, .005, seed, (x, 0, 0))
        a = A([x + s * 1.05, 0, 0.]); d = unit(A([x, 0, H - .22]) - a); tube(b, [(x + s * .044, 0, H - .22), a + d * .20], .0055, ROPE, 6, seed); bar(b, a + A([s * .05, 0, .16]), a - A([s * .05, 0, .28]), .024, key_seed(seed, "p", x), TIMBER, 9, .004); wrap(b, a + d * .13, d, .026, .0055, 4, .012, seed); wrap(b, (x + s * .0, 0, H - .22), Z, .050, .0055, 2, .012, seed)
    X_ = np.linspace(.03, L - .03, 30); tube(b, np.stack([X_, 0 * X_, zt(X_)], 1), .0062, ROPE, 6, seed); tube(b, np.stack([X_, 0 * X_, zb + 0 * X_], 1), .0050, ROPE, 6, seed + 1); Q = []; n = 13
    for i in range(n):
        x = .32 + i * (L - .64) / (n - 1); y = .16 * (-1) ** i; p1 = A([x, 0, zt(x)]); p0 = A([x + .02, y * .30, zb - .005]); tube(b, [p0, p1], .0028, ROPE, 5, key_seed(seed, i)); lash(b, p1 + Z * .002, X, .008, key_seed(seed, "k", i), 3, .0028); q = np.linspace(0, 1, 9)[:, None]; Q.append(p0 + (p1 - p0) * q)
    vines(b, Q, key_seed(seed, "v"), 33, "creeper", (.080, .118), .012, 6, .0, .99, True, 26); g2 = np.random.default_rng(seed + 5)
    for i in range(18): q = Q[int(g2.integers(0, n))]; p0 = q[int(g2.integers(3, 8))]; p = p0 + g2.normal(0, .05, 3); limb(b, np.vstack([p0, arc(p, g2.uniform(0, 6.28), 2.6, .3, g2.uniform(.18, .26), 6)]), .0060 * A([.25, .40, .95, 1, .95, .8, .3]), ATLAS, i, seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.04, .06), sway=(.4, .6))
    for i in range(n): p = Q[i][0]; limb(b, [(p[0], p[1], -.03), (p[0], p[1], .05), p + Z * .02], .0055, ATLAS, i, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .02))
    a, c = A([2.62, -.92, 0]), A([2.36, -.16, 2.30]); u = A([.24, 0, 0]); [bar(b, a + u * s, c + u * s * .45, .024, key_seed(seed, "r", s), PINE, 9, .006, .1) for s in (-1, 1)]; bar(b, (2.36, .92, 0), c + (0, .02, .02), .024, seed + 7, PINE, 9, .008, .1); rod(b, c - u * .60, c + u * .60, .012, IRON, seed)
    for k in range(6): t = (k + .85) / 7; m = a + (c - a) * t; w = 1 - .55 * t; bar(b, m - u * w * 1.14, m + u * w * 1.14, .0155, key_seed(seed, "s", k), PINE, 8, .002, .04)
    basket(b, a + (c - a) * .10 + (.95, .16, -.225), .15, .21, .24, seed, 14, .009, .5, 1., "ears"); [limb(b, arc(a + (c - a) * .10 + (.95 + g.normal(0, .06), .16 + g.normal(0, .06), .02 + .004 * i), g.uniform(0, 6.28), 1.45, .2, .17, 5), .0062 * A([.5, 1, 1, .8, .3]), ATLAS, i, seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.04, .06)) for i in range(16)]
    weather(b, .2, .3, .15, seed)
    return res(b, [box_hull(x - .06, x + .06, -.06, .06, 0, H) for x in (0, L)] + [[tuple(p) for q in (a, c) for s in (-1.2, 1.2) for p in (q + u * s * (1 if q is a else .5), q + u * s * (1 if q is a else .5) + (0, .05, 0))], bar_hull((2.36, .92, 0), c, .06, .06), box_hull(.25, L - .25, -.10, .10, .05, 3.1)], pivot="foot of the first mast at ground level", view=dict(FV, fill=.86), close=dict(at=(2.3, -.2, 1.55), dist=1.9), notes="Runner beans on strings, two masts 3.35 m high and 4 m apart with a tight upper and lower line, guyed to pegs. Thirteen strings carry the plants. A three-legged picking ladder and a basket stand on the -Y side. Leaves carry wind data; the leaf wall has one thin collision hull.")

# ------------------------------------------------------------------ 1709 fruit cage
def berry_bush(b, seed, R, H, fruit_=70, cell="fruit_red", n=120):
    """Fruit bush: several stems, leafy twigs, berries hanging in short strings."""
    g = np.random.default_rng(seed); tips, D = [], []
    for i in range(9):
        a = i * 2.39996 + g.normal(0, .2); q = arc((.03 * math.cos(a), .03 * math.sin(a), -.03), a, g.uniform(.12, .55), g.uniform(.15, .55), H * g.uniform(.78, 1.05), 9); limb(b, q, np.linspace(.0085, .003, 9), BARK_OAK, key_seed(seed, i), seg=5, k_sp=99, sp=(.08, .2), sway=(0, .3)); s = g.uniform(.30, 1, n // 9); p = np.stack([np.interp(s, np.linspace(0, 1, 9), q[:, k]) for k in range(3)], 1); o = g.normal(0, 1, p.shape) * [1, 1, .5] + np.c_[np.cos(a) + 0 * s, np.sin(a) + 0 * s, .4 + 0 * s] * .5; tips.append(p); D.append(nrm(o))
    P, D = np.vstack(tips), np.vstack(D); k = P[:, 2] > .16; P, D = P[k], D[k]; sprigs(b, P, D, 6, .16, .062, .050, ("bramble", "orchard"), key_seed(seed, "l"), (A([0, 0, H * .55]), (R, R, H * .6)), LEAF4, shade=.26)
    for i in g.choice(len(P), min(len(P), fruit_ // 5), False):
        t = P[i] + D[i] * .10; [ball(b, t + (g.normal(0, .010), g.normal(0, .010), -.018 * j), .0085, cell, key_seed(seed, i, j), 1, phase=float(g.random())) for j in range(5)]
    return b
@lean(.75)
def berry_cage(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, H = 2.4, 1.5, 1.86; hy = W / 2; K = dict(step=(.2, .05, .05), r=.005, amp=.0016, chips=.004, grime=.5)
    for x in (.03, L - .03):
        for y in (-hy, hy): beam(b, (x, y, -.3), (x, y, H), .055, .055, TIMBER, key_seed(seed, x, y), up=X, **K)
        beam(b, (x, -hy - .06, H + .022), (x, hy + .06, H + .022), .050, .044, TIMBER, key_seed(seed, "c", x), **K); [beam(b, (x, y, H - .30), (x, y - s * .30, H - .003), .030, .035, TIMBER, key_seed(seed, "b", x, s), **K) for s, y in ((-1, -hy + .02), (1, hy - .02))]
    for y in (-hy, hy): beam(b, (-.08, y, H + .066), (L + .08, y, H + .066), .046, .044, TIMBER, key_seed(seed, "l", y), **K); beam(b, (.055, y, .10), (L - .055, y, .10), .030, .070, TIMBER, key_seed(seed, "f", y), **K)
    zt = H + .092; net(b, (0, -hy, zt), X, Y, L, W, .115, .0021, seed, -.07); net(b, (0, hy + .030, .06), X, Z, L, H, .115, .0021, seed + 1, .03, n0=Y); [net(b, (x, -hy, .06), Y, Z, W, H, .115, .0021, seed + 2 + int(x), .03, n0=(s, 0, 0)) for x, s in ((-.002, -1), (L + .002, 1))]
    t = np.linspace(0, 1, 26); q = np.stack([L * t, 0 * t - hy - .045, H - .02 - .05 * np.abs(np.sin(4 * np.pi * t))], 1); tube(b, q, .050 + .010 * np.sin(t * 40), ROPE, 9, seed, amp=.012, freq=30)                             # front net rolled up under the rail
    for i in range(5): x = .15 + i * (L - .3) / 4; lash(b, (x, -hy - .025, H - .02 - .05 * abs(math.sin(4 * math.pi * x / L))), X, .075, key_seed(seed, "t", i), 2, .004)
    [cords(b, [(x, y, H + .068)], [(x + g.normal(0, .02), y + .02, H + .060)], .004, i) for i, (x, y) in enumerate(((.4, -hy), (1.2, -hy), (2., hy)))]
    [at(b, (x, .06, 0), berry_bush, key_seed(seed, "u", x), .42, 1.18, 110) for x in (.62, 1.72)]; basket(b, (1.16, -hy - .28, 0), .14, .19, .17, seed, 14, .009, .3, 1., .26); q = np.random.default_rng(seed + 8); [ball(b, (1.16 + r_ * math.cos(a), -hy - .28 + r_ * math.sin(a), .148 + q.uniform(-.008, .012)), .0125, "fruit_red", i, 1, sway=0.) for i, (a, r_) in enumerate(zip(q.uniform(0, 6.28, 110), np.sqrt(q.random(110)) * .165))]
    lathe(b, [(0, .130), (.165, .130), (.165, .134), (0, .136)], (1.16, -hy - .28, 0), n=18, mat=WILLOW, seed=seed, closed=False); weather(b, .3, .4, .2, seed)
    return res(b, [box_hull(x - .03, x + .03, y - .03, y + .03, 0, H) for x in (.03, L - .03) for y in (-hy, hy)] + [box_hull(-.02, L + .02, hy, hy + .06, 0, H + .1), box_hull(-.02, .03, -hy, hy, 0, H + .1), box_hull(L - .03, L + .02, -hy, hy, 0, H + .1), box_hull(-.08, L + .08, -hy, hy, H, H + .1), box_hull(.25, 2.1, -.35, .45, 0, 1.1)], pivot="front left corner line of the cage, middle of its depth, at ground level", view=dict(FV, fill=.80), close=dict(at=(.75, -.2, 1.0), dist=1.5), notes="Fruit cage 2.4 x 1.5 m and 1.95 m high: timber frame under a cord net with a mesh of 11.5 cm. The front net is rolled up under the rail for picking; two red-berried bushes stand inside, a full basket in front. The cords are geometry, no masked texture.")

# ------------------------------------------------------------------ 1710 laden young pear on forked props
@lean(.8)
def propped_pear(seed):
    b = PBuf(); g = np.random.default_rng(seed); trunk = path(seed, [(0, 0, -.12), (.03, .02, .45), (-.02, .0, .95), (.02, -.02, 1.45), (.0, .02, 2.05), (.04, 0, 2.55)], .02, 22); limb(b, trunk, np.interp(np.linspace(0, 1, 22), [0, .06, .5, 1], [.085, .056, .042, .012]), BARK_OAK, seed, seg=12, moss=.35, rough=.12, sway=(0, .2)); P, D, load, props = [], [], [], []
    B_ = [(200, 1.02, 1.25, -.10), (-55, 1.12, 1.35, -.18), (75, 1.20, 1.18, -.06), (150, 1.62, .95, .05), (10, 1.55, 1.0, -.02), (-110, 1.75, .85, .10), (55, 2.05, .70, .25), (240, 2.15, .62, .25), (-30, 2.3, .5, .3)]
    for i, (a, z, L, sag) in enumerate(B_):
        a = math.radians(a) + g.normal(0, .08); k = np.interp(z, trunk[:, 2], np.arange(22)); r0 = trunk[int(k)]; h = A([math.cos(a), math.sin(a), 0]); q = path(key_seed(seed, i), [r0, r0 + h * L * .35 + Z * .30 * L, r0 + h * L * .72 + Z * (.36 * L + sag * .3), r0 + h * L + Z * (.22 * L + sag)], .03, 15); limb(b, q, np.linspace(.026 if i < 3 else .019, .005, 15), BARK_OAK, key_seed(seed, "b", i), seg=7, moss=.25, rough=.10, sway=(.02, .35), phase=i / 9)
        for j in range(4, 15):
            T = unit(q[min(j + 1, 14)] - q[j - 1]); n = 5 if i < 6 else 4; o = nrm(np.cross(np.tile(T, (n, 1)), g.normal(0, 1, (n, 3)))); d = nrm(o + T * .5 + Z * .25); P.append(q[j] + g.normal(0, .012, (n, 3))); D.append(d)
            if j % 2 == 0:
                w = q[j] + o[0] * .22 + Z * .05; limb(b, [q[j], (q[j] + w) / 2 + Z * .02, w], [.005, .004, .002], BARK_OAK, key_seed(seed, i, j), seg=4, k_sp=99, sp=(.08, .2), sway=(.2, .4)); P.append(w + g.normal(0, .02, (3, 3))); D.append(nrm(g.normal(0, 1, (3, 3)) + o[0]))
        nf = (12, 13, 12, 9, 9, 6, 4, 3, 2)[i]
        for j in range(nf): t = g.uniform(.30, .98); p = np.array([np.interp(t * 14, np.arange(15), q[:, c]) for c in range(3)]) + A([g.normal(0, .05), g.normal(0, .05), 0]); r = g.uniform(.036, .046); fruit(b, p - Z * (.07 + r * 1.2), r, "pear", key_seed(seed, i, j, "f"), "fruit_gold" if g.random() < .75 else "succulent", 2, unit(g.normal(0, .15, 3) + Z))
        if i in (0, 1, 2): props.append((q[10], h, a))
    P, D = np.vstack(P), np.vstack(D); sprigs(b, P, D, 7, .15, .072, .042, ("orchard", "creeper"), key_seed(seed, "l"), (A([0, 0, 1.75]), (1.2, 1.2, 1.2)), LEAF4, shade=.24, droop=.2)
    for i, (p, h, a) in enumerate(props):                                                     # each prop: pole with a natural fork that holds the bough on a pad of cloth
        f = p + A([h[0] * .38, h[1] * .38, 0]); f[2] = -.06; d = unit(p - f); L = np.linalg.norm(p - f); s = unit(np.cross(d, h)) ; e = p - d * .14; bar(b, f, e, .027, key_seed(seed, "p", i), TIMBER, 10, .010, .15); [limb(b, [e - d * .05, e + s * k * .035 + d * .04, e + s * k * .058 + d * .15, e + s * k * .060 + d * .22], [.024, .020, .017, .014], TIMBER, key_seed(seed, "q", i, k), seg=8, tip="dead_tan", k_sp=99, sp=(.05, .1)) for k in (-1, 1)]; T = unit(np.cross(s, d)); lathe(b, [(.0, -.055), (.032, -.055), (.036, 0), (.032, .055), (0, .055)], p - d * .004, T, 12, JUTE, seed + i, closed=False)
    weather(b, .25, .45, .2, seed)
    return res(b, [box_hull(-.07, .07, -.07, .07, 0, 1.9)] + [bar_hull(tuple(p + A([h[0] * .38, h[1] * .38, -p[2]])), tuple(p), .06, .06) for p, h, a in props], pivot="foot of the trunk at ground level", view=dict(FV, fill=.86), close=dict(at=(-.75, -.45, 1.25), dist=1.6), notes="Young pear tree in full crop, about 3.1 m high and 2.5 m wide. Three natural forked poles with sacking pads hold up the heaviest boughs. Leaves carry wind data; collision covers trunk and props only.")

# ------------------------------------------------------------------ 1711 board channel with three shutters
CL, CF, CW, CD = 3., .03, .34, .24                                                            # length, fall, clear width, clear depth
def _floor(x): return .30 - CF * x / CL
@lean(.8)
def shutter_channel(seed):
    b = PBuf(); g = np.random.default_rng(seed); t = .028; K = {**TM, "step": (.2, .06, .06), "r": .005}; q = PBuf(); gates = (.56, 1.50, 2.44); w = .20
    for i, y in enumerate((-CW / 4, CW / 4)): beam(q, (0, y, .30 - t / 2), (CL, y, .30 - t / 2), CW / 2 - .003 + .02, t, TIMBER, key_seed(seed, "f", i), **K)
    for k, (z0, z1) in enumerate(((.301, .421), (.424, .541))): beam(q, (0, CW / 2 + t / 2, (z0 + z1) / 2), (CL, CW / 2 + t / 2, (z0 + z1) / 2), t, z1 - z0, TIMBER, key_seed(seed, "b", k), **K)
    xs = [0.] + [v for x in gates for v in (x - w / 2, x + w / 2)] + [CL]; beam(q, (0, -CW / 2 - t / 2, .5095), (CL, -CW / 2 - t / 2, .5095), t, .063, TIMBER, key_seed(seed, "t"), **K); [beam(q, (a, -CW / 2 - t / 2, .389), (c, -CW / 2 - t / 2, .389), t, .176, TIMBER, key_seed(seed, "a", i), **K) for i, (a, c) in enumerate(zip(xs[::2], xs[1::2]))]
    for x in (.0, .98, 1.98):                                                                   # collars on low trestles; the first one covers the joint to the piece before
        for s in (-1, 1): beam(q, (x, s * (CW / 2 + t + .032), -.24), (x, s * (CW / 2 + t + .032), .60), .066, .060, TIMBER, key_seed(seed, "p", x, s), up=X, **K)
        beam(q, (x, -CW / 2 - t - .11, .238), (x, CW / 2 + t + .11, .238), .070, .066, TIMBER, key_seed(seed, "s", x), **K); beam(q, (x, -CW / 2 - t - .10, .625), (x, CW / 2 + t + .10, .625), .070, .046, TIMBER, key_seed(seed, "c", x), **K)
    for i, (x, up) in enumerate(zip(gates, (.150, .0, .045))):
        yf = -CW / 2 - t
        for s in (-1, 1): beam(q, (x + s * (w / 2 + .024), yf - .020, .275), (x + s * (w / 2 + .024), yf - .020, .80), .044, .040, TIMBER, key_seed(seed, "g", i, s), up=X, **K)
        beam(q, (x - w / 2 - .06, yf - .020, .815), (x + w / 2 + .06, yf - .020, .815), .048, .034, TIMBER, key_seed(seed, "h", i), **K); beam(q, (x, yf - .017, .305 + up), (x, yf - .017, .585 + up), .018, w - .008, PINE if i == 1 else TIMBER, key_seed(seed, "sh", i), up=X, **{**K, "r": .003}); beam(q, (x, yf - .017, .575 + up), (x, yf - .017, .790 + up), .020, .034, PINE if i == 1 else TIMBER, key_seed(seed, "st", i), up=X, **K); rod(q, (x - .055, yf - .017, .775 + up), (x + .055, yf - .017, .775 + up), .010, IRON, seed)
        if up: rod(q, (x, yf - .052, .69), (x, yf + .004, .69), .006, IRON, seed); tube(q, path(seed, [(x, yf - .050, .69), (x + .02, yf - .055, .62), (x + .05, yf - .046, .58)], 0, 8), .0025, ROPE, 5, seed)
        beam(q, (x, yf - .01, .286), (x, yf - .24, .262), w + .02, .020, TIMBER, key_seed(seed, "l", i), **K); [beam(q, (x + s * (w / 2 + .004), yf - .01, .312), (x + s * (w / 2 + .004), yf - .23, .288), .016, .044, TIMBER, key_seed(seed, "m", i, s), **K) for s in (-1, 1)]
        for j in range(3): block(b, (g.uniform(.15, .22), g.uniform(.14, .20), .07), (x + (j - 1) * .17, yf - .34 + g.uniform(-.03, .03), .010), rot("z", g.uniform(-.3, .3)), LIME, key_seed(seed, "o", i, j), r=.020, step=.05, amp=.006, chips=.010, moss=.5, wet=.6 if i == 0 else .3, grime=.6)
    q.deform(lambda V: np.c_[V[:, :2], V[:, 2] - CF * V[:, 0] / CL * sstep(.0, .24, V[:, 2])]); b.merge(q); weather(b, .5, .7, .30, seed); b.paint(lambda V, C: C + np.stack([.75 * ((np.abs(V[:, 1]) < CW / 2 + .001) & (V[:, 2] < _floor(V[:, 0]) + .15) & (V[:, 2] > _floor(V[:, 0]) - .01)), 0 * V[:, 0], 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [box_hull(-.04, CL, -CW / 2 - .05, CW / 2 + .10, 0, .64)] + [box_hull(x - .13, x + .13, -.28, -.18, .24, .83) for x in gates], module=(CL, 0, -CF), connections=[("start", (0, 0, _floor(0)), (-1, 0, 0)), ("end", (CL, 0, _floor(CL)), (1, 0, 0))], pivot="start of the channel, ground level below its centre line", view=dict(FV, fill=.8), close=dict(at=(.62, -.2, .52), dist=1.25), notes="Board channel on low trestles, 3 m long, clear width 0.34 m, falls 3 cm along +X. Three sliding shutters let the water out on the -Y side: the first is up, the second shut (new board), the third a crack open. Place the next one at (3, 0, -0.03); its first collar covers the joint. Connection height = channel floor. Water comes as a separate mesh.")
def shutter_water(seed):
    b = PBuf(); z = lambda x, y: _floor(x) + .128 + .0016 * np.sin(x * 21 + y * 17) + .0011 * np.sin(x * 9 - y * 25); hw = CW / 2 - .002; field(b, 0, 0, 0, 0, 1, z, WATER, xs=np.linspace(0, CL, 46), ys=np.linspace(-hw, hw, 9)); yf = -CW / 2 - .028; s = np.linspace(0, 1, 13); py = np.interp(s, [0, .22, .62, 1], [-hw, yf - .02, yf - .245, yf - .34]); pz = np.interp(s, [0, .22, .62, .72, .86, 1], [.128, .075, .034, .015, -.10, -.235]) + _floor(.56)
    G = np.stack([np.stack([.56 + u * (.094 - .016 * s ** 2) + .003 * np.sin(s * 14 + u * 5), py, pz + .003 * np.cos(u * 9 + s * 11)], 1) for u in np.linspace(-1, 1, 7)]); sheet(b, G, WATER, seed, .004); q = np.linspace(0, 1, 7); t = np.stack([2.44 + 0 * q, np.interp(q, [0, .5, 1], [yf + .0, yf - .235, yf - .30]), _floor(2.44) + np.interp(q, [0, .5, .7, 1], [.020, .001, -.06, -.23])], 1); H = np.stack([t + X * u * .05 + Z * .002 * np.sin(q * 9 + u) [:, None] for u in np.linspace(-1, 1, 4)]); sheet(b, H, WATER, seed + 1, .003)
    return res(b, module=(CL, 0, -CF), pivot="same as ORRA-1711_BoardChannel_ThreeShutters", view=dict(ground=False, refs=False, fill=1.1), notes="Water for the board channel: level 0.13 m above the floor, a stream through the open shutter and a trickle through the third. Same position and rotation as the channel. Flow runs along +X.")

# ------------------------------------------------------------------ 1712 green tank with a rail for cans
@lean(.75)
def can_rail(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, H, z0 = 1.50, .66, .62, .46
    for x in (.24, L - .24):
        for j, (h, w) in enumerate(((.23, .40), (.225, .36))): [block(b, (w / 2 - .005, W - .04 + g.uniform(-.01, .01), h - .006), (x + s * w / 4, 0, sum((.23, .225)[:j]) + h / 2), mat=LIME, seed=key_seed(seed, x, j, s), r=.016, step=.07, amp=.005, chips=.012, moss=.35, grime=.6) for s in (-1, 1)]
    KI_ = dict(r=.004, step=.16, amp=.0008, grime=.45); block(b, (L, W, H), (L / 2, 0, z0 + H / 2), mat=GIRON, seed=seed, **KI_)
    for x in (.012, L / 2, L - .012):
        for s in (-1, 1): beam(b, (x, s * (W / 2 + .003), z0), (x, s * (W / 2 + .003), z0 + H), .006, .050, GIRON, key_seed(seed, "r", x, s), up=X, r=.002, step=.2, amp=0.); nails(b, [(x + dx, s * (W / 2 + .006), z) for z in np.arange(z0 + .04, z0 + H - .02, .068) for dx in ((-.013, .013) if x == L / 2 else (0,))], (0, s, 0), .0075, seed, GIRON)
    for z in (z0 + .022, z0 + H - .022):
        for s in (-1, 1): beam(b, (-.008, s * (W / 2 + .006), z), (L + .008, s * (W / 2 + .006), z), .012, .044, GIRON, key_seed(seed, "h", z, s), r=.002, step=.3, amp=0.); nails(b, [(x, s * (W / 2 + .012), z) for x in np.arange(.06, L - .03, .092)], (0, s, 0), .0075, seed, GIRON); beam(b, (-.006 if s < 0 else L + .006, -W / 2, z), (-.006 if s < 0 else L + .006, W / 2, z), .012, .044, GIRON, key_seed(seed, "e", z, s), r=.002, step=.3, amp=0.)
    for i in range(4): beam(b, (.10 + i * .185, -W / 2 - .02, z0 + H + .013), (.10 + i * .185, W / 2 + .02, z0 + H + .013), .178, .024, TIMBER, key_seed(seed, "l", i), **KIT)
    [beam(b, (.03, y, z0 + H + .034), (.73, y, z0 + H + .034), .06, .020, TIMBER, key_seed(seed, "m", y), **KIT) for y in (-.18, .18)]; prism(b, rect(.76, L - .03, -W / 2 + .03, W / 2 - .03), ((0, 0, z0 + H + .0015), np.eye(3)), .004, STOVE, seed); field(b, .775, L - .045, -W / 2 + .045, W / 2 - .045, .08, lambda x, y: z0 + H + .004 + .0012 * np.sin(x * 23 + y * 11), WATER)
    for s in (-1, 1): beam(b, (.755, s * (W / 2 - .014), z0 + H + .009), (L, s * (W / 2 - .014), z0 + H + .009), .030, .018, GIRON, key_seed(seed, "k", s), r=.003, step=.3, amp=0.)
    [beam(b, (x, -W / 2 + .001, z0 + H + .009), (x, W / 2 - .001, z0 + H + .009), .028, .017, GIRON, key_seed(seed, "kx", x), r=.003, step=.3, amp=0.) for x in (L - .014, .765)]
    tube(b, path(seed, [(L - .26, W / 2 + .09, -.10), (L - .26, W / 2 + .09, z0 + H + .02), (L - .26, W / 2 + .06, z0 + H + .15), (L - .26, W / 2 - .06, z0 + H + .17), (L - .26, W / 2 - .13, z0 + H + .11), (L - .26, W / 2 - .13, z0 + H + .05)], 0, 40), .019, COPPER, 12, seed, grime=.4); [band(b, .020, 0, .022, .005, seed, (L - .26, W / 2 + .09, z), Z, 16, BRASS) for z in (.30, z0 + .40)]; beam(b, (L - .26, W / 2 + .012, z0 + .41), (L - .26, W / 2 + .085, z0 + .41), .022, .010, BRASS, seed, r=.002, step=.1, amp=0.)
    for x in (.42, 1.08): tap(b, (x, -W / 2 - .010, z0 + .10), (0, -1, 0), key_seed(seed, "t", x), BRASS, 1.25)
    [block(b, (w - .008, .42, .10), (x + w / 2, -W / 2 - .13, .020), mat=LIME, seed=key_seed(seed, "s", x), r=.016, step=.07, amp=.004, chips=.010, moss=.35, wet=.4, grime=.6) for x, w in ((0, .74), (.74, .76))]
    can(b, (.42, -W / 2 - .16, .070), -2.2, seed, GIRON, .27, .115)
    [beam(b, (x, .10, -.30), (x, .10, 1.10), .075, .075, TIMBER, key_seed(seed, "rp", x), up=X, **KIT) for x in (L + .20, L + 1.20)]; bar(b, (L + .12, .10, 1.135), (L + 1.28, .10, 1.135), .030, seed, TIMBER, 12, .005); beam(b, (L + .10, -.02, .36), (L + 1.30, -.02, .36), .20, .030, TIMBER, seed + 2, **KIT); [beam(b, (x, -.10, .33), (x, .12, .33), .045, .035, TIMBER, key_seed(seed, "rb", x), **KIT) for x in (L + .20, L + 1.20)]
    for i, (x, m) in enumerate(((L + .44, COPPER), (L + .72, GIRON), (L + 1.0, GIRON))):                                # cans hang by their bow handles from iron hooks
        q = PBuf(); can(q, (0, 0, 0), -math.pi / 2 + (.1, -.12, .05)[i], key_seed(seed, "c", i), m, (.24, .27, .22)[i], (.10, .115, .095)[i]); h = (.24, .27, .22)[i]; b.merge(q.xform(np.eye(3), (x, .035, 1.012 - h - .102))); tube(b, path(seed, [(x, .10, 1.165), (x, .066, 1.150), (x, .058, 1.06), (x, .040, 1.012), (x, .018, 1.022), (x, .016, 1.05)], 0, 18), .0055, IRON, 7, seed + i)
    can(b, (L + .95, -.02, .375), -1.9, seed + 9, COPPER, .20, .085); [at(b, (x, y, 0), mound, key_seed(seed, "mi", x), (0, 0, 0), R, R * 1.3, ("creeper", "orchard"), .05, .035, 26, 6) for x, y, R in ((L + .02, -.38, .15), (-.10, -.30, .12), (1.28, -.60, .10), (.75, .12, .11))]
    weather(b, .5, .6, .30, seed); streak(b, [(x, -W / 2 - .10, z0 + .08, .5, .03) for x in (.42, 1.08)], .5, .3)
    return res(b, [box_hull(-.02, L + .02, -W / 2 - .02, W / 2 + .02, 0, z0 + H + .05), box_hull(0, L, -.68, -W / 2, 0, .07), box_hull(L + .10, L + 1.30, -.13, .15, 0, 1.17)], pivot="front left corner line of the tank, middle of its depth, at ground level", view=dict(FV, fill=.84), close=dict(at=(L + .30, -.1, .85), dist=1.5), notes="Garden filling place: riveted green tank 1.5 x 0.66 m on stone piers, copper feed pipe, two brass taps, half cover of boards, and a rail with hanging watering cans. The open half shows water at the brim.")

# ------------------------------------------------------------------ 1713 rail fence with a step stile
def _rails(b, seed, skip=False):
    """Mortised post at x = 0 and three cleft rails that reach into the post of the next piece."""
    g = np.random.default_rng(seed); K = {**KIT, "step": (.14, .05, .05)}; beam(b, (0, 0, -.45), (0, 0, 1.17), .115, .085, TIMBER, key_seed(seed, "p"), up=X, **K); lathe(b, [(0, 1.165), (.055, 1.165), (.050, 1.185), (0, 1.205)], (0, 0, 0), n=8, mat=TIMBER, seed=seed, closed=False)
    for i, z in enumerate((.30, .66, 1.02)): rail(b, (-.05, .012 * (-1) ** i, z + g.normal(0, .006)), (1.95, -.012 * (-1) ** i, z + g.normal(0, .006)), .050, .095 if i < 2 else .085, key_seed(seed, "r", i))
def _fence(b, note, hulls=(), **k): return res(b, [box_hull(-.05, .05, -.06, .06, 0, 1.2), box_hull(0, 2., -.05, .05, .24, 1.08)] + list(hulls), module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="foot of the first post at ground level", view=dict(FV, fill=.8), notes=note, **k)
@lean(.85)
def rail_fence(seed):
    b = PBuf(); _rails(b, seed); weather(b, .35, .7, .35, seed); return _fence(b, "Plain length of the rail fence: one mortised post and three cleft rails, module 2 m, 1.2 m high. The rails end inside the post of the next piece.", close=dict(at=(.1, 0, .9), dist=1.2))
@lean(.85)
def step_stile(seed):
    b = PBuf(); _rails(b, seed); K = {**KIT, "step": (.14, .05, .05)}
    for i, (z, dx) in enumerate(((.26, .0), (.56, .40))): x = .82 + dx; plank(b, (x, -.62 + .10 * i, z), (x, .62 - .10 * i, z), .24, .048, key_seed(seed, "s", i), TIMBER, amp=.002); [beam(b, (x, y, -.35), (x, y, z - .022), .085, .070, TIMBER, key_seed(seed, "l", i, y), up=X, **K) for y in (-.45 + .08 * i, .45 - .08 * i)]; [nails(b, [(x + dx_, y, z + .0235) for dx_ in (-.05, .05)], Z, .006, seed) for y in (-.45 + .08 * i, .45 - .08 * i)]
    beam(b, (1.44, -.085, -.45), (1.44, -.085, 1.72), .080, .070, TIMBER, key_seed(seed, "h"), up=X, **K); lathe(b, [(0, 0), (.034, 0), (.046, .03), (.038, .065), (0, .078)], (1.44, -.085, 1.715), n=12, mat=TIMBER, seed=seed, closed=False); [bolt(b, (1.44, -.125, z), (0, -1, 0), .011, seed) for z in (.66, 1.02)]
    [block(b, (.44, .30, .09), (.86 + .1 * s, s * .86, -.028), rot("z", .1 * s), LIME, key_seed(seed, "t", s), r=.022, step=.06, amp=.006, chips=.012, moss=.4, grime=.6) for s in (-1, 1)]; weather(b, .35, .7, .35, seed); b.paint(lambda V, C: C - np.stack([0 * V[:, 0], .5 * (V[:, 2] > .2) * (V[:, 0] > .65) * (V[:, 0] < 1.36) * (np.abs(V[:, 1]) > .08), .25 * (V[:, 0] > .65) * (V[:, 0] < 1.36), 0 * V[:, 0]], 1))
    return _fence(b, "Rail fence with a stile: two broad step boards run through the fence at 0.28 and 0.58 m, with a tall hand post beside them. Module 2 m, joins the plain length. People can climb over in both directions, animals cannot.", [box_hull(.70 + .4 * i, .94 + .4 * i, -.62 + .1 * i, .62 - .1 * i, z - .05, z + .024) for i, z in ((0, .26), (1, .56))] + [box_hull(1.40, 1.48, -.13, -.04, 0, 1.79)], close=dict(at=(1.05, -.1, .7), dist=1.5))

# ------------------------------------------------------------------ 1714 living willow
@lean(.8)
def willow_lattice(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, H, n = 2., 1.46, 8; p = L / n; P, D, F = [], [], []; rise = 3 * p                 # every rod leans over three spacings, so the lattice repeats
    for s in (-1, 1):
        for i in range(n):
            x0 = (i + .5) * p; t = np.linspace(0, 1, 15); pts = np.stack([x0 + s * rise * t * 1.02, s * .013 + .010 * np.sin(np.pi * t * 6 + (i % 2) * np.pi) * s, -.18 + (H + .18) * t], 1); sh = lambda q, k: q + X * k * L
            r = np.linspace(.0165, .0095, 15); f = i / n
            for k in (-1, 0, 1):
                q = sh(pts, k); ins = (q[:, 0] >= -1e-6) & (q[:, 0] <= L + 1e-6)
                if ins.sum() < 2: continue
                a, e = np.argmax(ins), len(ins) - 1 - np.argmax(ins[::-1]); m = q[a:e + 1]; rr = r[a:e + 1]
                if a > 0: u = (0 - q[a - 1, 0]) / (q[a, 0] - q[a - 1, 0]) if q[a - 1, 0] < 0 else (L - q[a - 1, 0]) / (q[a, 0] - q[a - 1, 0]); m = np.vstack([q[a - 1] + (q[a] - q[a - 1]) * u, m]); rr = np.r_[rr[0], rr]
                if e < 14: u = (0 - q[e, 0]) / (q[e + 1, 0] - q[e, 0]) if q[e + 1, 0] < 0 else (L - q[e, 0]) / (q[e + 1, 0] - q[e, 0]); m = np.vstack([m, q[e] + (q[e + 1] - q[e]) * u]); rr = np.r_[rr, rr[-1]]
                if np.linalg.norm(m[-1] - m[0]) > .05: tube(b, m, rr, LIVE, 8, key_seed(seed, s, i), amp=.0014, freq=20, moss=.12)
            top = pts[-1] - X * L * math.floor(pts[-1, 0] / L); w = 5
            for j in range(w): h = g.uniform(.22, .52); a = g.uniform(0, 6.28); q = arc(top - Z * g.uniform(.0, .18) - X * s * .02, a, g.uniform(.05, .30), g.uniform(.1, .5), h, 7); limb(b, q, np.linspace(.0050, .0018, 7), LIVE, key_seed(seed, s, i, j), seg=4, k_sp=99, sp=(.08, .2), sway=(.05, .5), phase=f); u = np.linspace(.12, 1, 7); m = np.stack([np.interp(u, np.linspace(0, 1, 7), q[:, k]) for k in range(3)], 1); P.append(m); D.append(nrm(np.gradient(m, axis=0) + g.normal(0, .25, m.shape))); F.append(np.full(7, f))
            for z in g.uniform(.12, .85, 3): c = np.array([np.interp(z, t, pts[:, k]) for k in range(3)]); c[0] %= L; o = unit([g.normal(0, .5), g.choice([-1, 1]), .8]); P.append(c[None] + o * .01); D.append(o[None]); F.append(np.full(1, f))
    P, D, F = np.vstack(P), np.vstack(D), np.concatenate(F); sprigs(b, P, D, 5, .10, .085, .017, ("willow",), key_seed(seed, "l"), None, LEAF4, shade=.2, phase=F, droop=.2)
    for k in range(2): x = np.linspace(0, L, 41); tube(b, np.stack([x, .018 * np.sin(2 * np.pi * x / (2 * p) + k * np.pi), H - .06 + .012 * np.cos(2 * np.pi * x / (2 * p) + k * np.pi)], 1), .0095, LIVE, 7, seed + k, amp=.0008)
    for k in (2, 3, 4, 5):                                                                    # ties sit where two rods cross
        for i in range(n):
            if (i + k) % 2: lash(b, ((i + (.5 if k % 2 == 0 else 0)) * p, 0, -.18 + (H + .18) * k / 6.12), Y, .021, key_seed(seed, "t", i, k), 2, .0036) if i or k % 2 == 0 else None
    x = np.linspace(.1, L - .1, 14); tufts(b, [(q, g.normal(0, .06), 0) for q in x], seed, (.08, .2), n=(6, 11), R=.05); weather(b, .3, .5, .3, seed)
    return res(b, [box_hull(0, L, -.04, .04, 0, H + .1)], module=(L, 0, 0), tiles=("x",), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], pivot="start of the fence line at ground level", view=dict(FV, fill=.82), close=dict(at=(.9, 0, 1.1), dist=1.3), notes="Fence of living willow: sixteen rods planted at a slant in both directions, tied where they cross, bound along the top and shooting into leaf. Lattice 1.46 m high, shoots up to 1.9 m, module 2 m; the pattern repeats without a post. Leaves carry wind data.")
LIVE = tint_instance(WILLOW, "Living", (.62, .74, .46), False)

# ------------------------------------------------------------------ 1715 barrier with a counterweight
PX, PZ = 3.35, 1.06                                                                          # distance of the rest post, height of the axis
@lean(.85)
def pole_gate(seed):
    b = PBuf(); K = {**KIT, "step": (.14, .05, .05)}
    for s in (-1, 1): beam(b, (0, s * .125, -.55), (0, s * .125, 1.20), .150, .090, TIMBER, key_seed(seed, "p", s), up=Y, **K); prism(b, [(-.045, .92), (.045, .92), (.045, 1.215), (0, 1.235), (-.045, 1.215)], (A([0, -.1745 if s < 0 else .1685, 0]), np.stack([X, Z, -Y], 1)), .006, IRON, seed); [bolt(b, (0, s * .1795, z), (0, s, 0), .010, seed) for z in (.96, 1.17)]
    for z in (.18, .62): beam(b, (0, -.080, z), (0, .080, z), .110, .100, TIMBER, key_seed(seed, "c", z), **K)
    rod(b, (0, -.20, PZ), (0, .20, PZ), .014, IRON, seed); [lathe(b, [(.0, 0), (.026, 0), (.026, .012), (0, .014)], (0, s * .186, PZ), (0, s, 0), 12, IRON, seed, closed=False) for s in (-1, 1)]
    for s in (-1, 1): beam(b, (0, s * .125, .72), (-.62, s * .125, -.10), .085, .070, TIMBER, key_seed(seed, "b", s), **K); beam(b, (PX, s * .085, -.50), (PX, s * .085, 1.16), .120, .060, TIMBER, key_seed(seed, "r", s), up=Y, **K)
    beam(b, (PX, -.060, .905), (PX, .060, .905), .110, .190, TIMBER, seed + 4, **K); beam(b, (PX, -.058, .25), (PX, .058, .25), .100, .110, TIMBER, seed + 5, **K); tube(b, path(seed, [(PX, -.118, 1.12), (PX, -.150, 1.11), (PX, -.152, 1.00), (PX - .01, -.138, .86)], 0, 14), .0045, ROPE, 5, seed); rod(b, (PX, -.165, .845), (PX, -.105, .865), .009, IRON, seed)
    [block(b, (g_[0], g_[1], .10), (x, y, -.012), rot("z", a), LIME, key_seed(seed, "s", x, y), r=.022, step=.07, amp=.007, chips=.012, moss=.4, grime=.6) for x, y, g_, a in ((.02, -.32, (.40, .26), .1), (.0, .33, (.36, .24), -.1), (PX, -.28, (.36, .26), -.08), (PX + .02, .28, (.34, .26), .12))]; weather(b, .4, .7, .35, seed)
    return res(b, [box_hull(-.06, .06, s * .125 - .055, s * .125 + .055, 0, 1.23) for s in (-1, 1)] + [bar_hull((0, s * .125, .72), (-.62, s * .125, -.05), .08, .08) for s in (-1, 1)] + [box_hull(PX - .06, PX + .06, -.13, .13, 0, 1.17)], connections=[("fence_start", (0, 0, 0), (-1, 0, 0)), ("fence_end", (PX, 0, 0), (1, 0, 0)), ("pole_axis", (0, 0, PZ), (0, -1, 0))], pivot="middle below the pole axis, at ground level", view=dict(FV, fill=.8), close=dict(at=(.0, -.1, .95), dist=1.4), notes="Fixed part of the counterweighted field gate: a braced double post with the axis and a forked rest post 3.35 m along +X; clear way 3.2 m. Put the pole (separate mesh) on the point `pole_axis`, 1.06 m high. Shown here with the pole down.")
@lean(.85)
def gate_pole(seed):
    b = PBuf(); g = np.random.default_rng(seed); q = path(seed, [(-1.05, 0, .03), (0, 0, .0), (1.6, 0, .015), (3.55, 0, -.005)], .012, 26); tube(b, q, np.interp(q[:, 0], [-1.05, 0, 3.55], [.082, .070, .040]), TIMBER, 13, seed, amp=.003, freq=6)
    [band(b, .0735, x - .022, x + .022, .006, seed, (0, 0, .0), X, 20) for x in (-.105, .105)]; pipe(b, (0, -.0785, 0), (0, .0785, 0), .026, .015, IRON, seed)
    for k, (x, R) in enumerate(((-.62, .20), (-.87, .22))): lathe(b, [(.080, -.10), (R, -.095), (R + .012, -.05), (R + .010, .05), (R - .005, .095), (.080, .10)], (x, 0, .015), X, 20, LIME, key_seed(seed, k), rfn=lambda th, r: r * (1 + .03 * np.sin(3 * th + k * 2) + .015 * np.sin(8 * th))); band(b, R + .014, -.022, .022, .007, seed, (x, 0, .015), X, 30)
    rod(b, (-1.0, -.12, .03), (-1.0, .12, .03), .011, IRON, seed)
    for i, x in enumerate((.55, 1.15, 1.75, 2.35, 2.95)): bar(b, (x, 0, .0), (x + .02, 0, -.66), .017, key_seed(seed, "d", i), TIMBER, 8, .004)
    bar(b, (.42, 0, -.60), (3.10, 0, -.60), .025, seed + 3, TIMBER, 9, .010); bar(b, (.42, .020, -.31), (3.10, .020, -.31), .019, seed + 4, TIMBER, 9, .010); [lash(b, (x + .01, 0, -.60), (1, 0, 1), .034, key_seed(seed, "l", i), 3) for i, x in enumerate((.55, 1.15, 1.75, 2.35, 2.95))]; tube(b, path(seed, [(3.42, 0, -.04), (3.42, .02, -.24), (3.43, 0, -.42)], 0, 9), .006, ROPE, 6, seed); weather(b, .1, .3, -.5, seed); C_ = box_hull(-1.02, -.48, -.235, .235, -.22, .25)
    return res(b, [C_, box_hull(-.48, 3.55, -.075, .075, -.075, .085), box_hull(.42, 3.10, -.04, .04, -.68, -.07)], pivot="pole axis; the pole points to +X", view=dict(FV, fill=.62, ground_z=-PZ), close=dict(at=(-.5, 0, 0), dist=1.5), notes="Pole of the field gate with two stone weights and a light hurdle under it. Turns round local Y: positive angles in Unreal terms lift the free end; it opens to about 75 degrees. The light end weighs down gently, a rope hangs from the tip.")

# ------------------------------------------------------------------ 1716 eight-sided seed house
OR, OH = 1.42, 2.20                                                                           # corner radius, eaves height
def _oct(R, z=0.): return [A([R * math.cos(a), R * math.sin(a), z]) for a in (np.arange(8) - .5) * math.pi / 4 - math.pi / 2]
@lean(.75)
def octagon_house(seed):
    b = PBuf(); g = np.random.default_rng(seed); c0 = _oct(OR); K = dict(r=.004, step=.2, amp=.0005, grime=.4); up = lambda p, z: A([p[0], p[1], z]); out = [unit(c0[i] + c0[(i + 1) % 8]) for i in range(8)]
    rin = OR - .17 / math.cos(math.pi / 8)
    for i in range(1, 8):
        p, q = c0[i], c0[(i + 1) % 8]; face(b, p, q, [.17, .15, .14], key_seed(seed, "w", i), .26, .46, 0., depth=.09, moss=.35); k1 = 1 - .014 / OR; poly = A([p * k1, q * k1, q * (rin + .012) / OR, p * (rin + .012) / OR])[:, :2]; prism(b, inset_poly(ccw(poly), .0005), ((0, 0, .455), np.eye(3)), .47, GRIT, i, grime=.6); stone(b, inset_poly(ccw(A([p * 1.02, q * 1.02, q * (rin - .02) / OR, p * (rin - .02) / OR])[:, :2]), .003), ((0, 0, .52), np.eye(3)), depth=.062, mat=LIME, seed=key_seed(seed, "c", i), spacing=.07, rr=.010, dome=.002, amp=.002, moss=.25)
    for i, p in enumerate(c0): z0 = .52 if i not in (0, 1) else .0; beam(b, up(p * .985, z0), up(p * .985, OH), .056, .056, GIRON, key_seed(seed, "p", i), up=unit(p), **K); lathe(b, [(0, 0), (.050, 0), (.050, .02), (.034, .035), (0, .035)], up(p * .985, z0), n=12, mat=GIRON, seed=seed, closed=False)
    zt = 3.04; Rt = .36; ct = _oct(Rt)
    for i in range(8):
        p, q = c0[i] * .985, c0[(i + 1) % 8] * .985; beam(b, up(p, OH), up(q, OH), .050, .070, GIRON, key_seed(seed, "e", i), **K); beam(b, up(ct[i], zt), up(ct[(i + 1) % 8], zt), .040, .060, GIRON, key_seed(seed, "t", i), **K); beam(b, up(p * 1.03, OH + .010), up(ct[i], zt + .005), .044, .060, GIRON, key_seed(seed, "h", i), **K); m0, m1 = (p + q) / 2, (ct[i] + ct[(i + 1) % 8]) / 2; beam(b, up(m0 * 1.02, OH + .018), up(m1, zt + .012), .022, .036, GIRON, key_seed(seed, "m", i), **K); pane(b, [up(p * 1.035, OH + .012), up(q * 1.035, OH + .012), up(ct[(i + 1) % 8] * .99, zt + .012), up(ct[i] * .99, zt + .012)], key_seed(seed, "g", i))
        if i:
            e = q - p; pane(b, [up(p, .52), up(q, .52), up(q, OH - .02), up(p, OH - .02)], key_seed(seed, "w", i)); [beam(b, up(p + e * k / 3, .52), up(p + e * k / 3, OH - .03), .030, .020, GIRON, key_seed(seed, "v", i, k), up=out[i], **K) for k in (1, 2)]; [beam(b, up(p + e * .02, z), up(q - e * .02, z), .034, h, GIRON, key_seed(seed, "x", i, z), **K) for z, h in ((.545, .050), (1.32, .026), (1.76, .026))]
        for k in range(4): z = zt + .055 + k * .062; a_, b_ = ct[i] * .97, ct[(i + 1) % 8] * .97; prism(b, [(0, 0), (np.linalg.norm(b_ - a_), 0), (np.linalg.norm(b_ - a_), .062), (0, .062)], (up(a_, z), np.stack([unit(b_ - a_), unit(unit(out[i]) * -.55 + Z), np.cross(unit(b_ - a_), unit(unit(out[i]) * -.55 + Z))], 1)), .006, GIRON, key_seed(seed, "l", i, k))
        beam(b, up(ct[i] * .97, zt), up(ct[i] * .97, zt + .32), .030, .030, GIRON, key_seed(seed, "lp", i), up=unit(ct[i]), **K)
    lathe(b, [(0, zt + .30), (.46, zt + .30), (.47, zt + .315), (.30, zt + .40), (.12, zt + .52), (.05, zt + .60), (0, zt + .60)], n=8, mat=COPPER, seed=seed, closed=False); lathe(b, [(0, 0), (.030, 0), (.018, .03), (.018, .07), (.045, .11), (.045, .14), (.016, .18), (.008, .30), (0, .31)], (0, 0, zt + .59), n=14, mat=GIRON, seed=seed, closed=False)
    for R0, R1, m in ((.0, .40, 1), (.40, .82, 8), (.82, rin * math.cos(math.pi / 8) * 1.055, 8)):                                   # paved floor in rings
        if m == 1: stone(b, A(_oct(R1 - .004))[:, :2], ((0, 0, .012), np.eye(3)), depth=.06, mat=LIME, seed=seed, spacing=.09, rr=.008, dome=.001, amp=.0014); continue
        for i in range(8): a, c = _oct(1.)[i], _oct(1.)[(i + 1) % 8]; mid = (a + c) / 2; [stone(b, inset_poly(ccw(A([u * R0, v * R0, v * R1, u * R1])[:, :2]), .004), ((0, 0, .012), np.eye(3)), depth=.06, mat=LIME, seed=key_seed(seed, "fl", R0, i, k), spacing=.09, rr=.008, dome=.001, amp=.0014) for k, (u, v) in enumerate(((a, mid), (mid, c)) if (i + int(R0 * 10)) % 2 else ((a, c),))]
    prism(b, A(_oct(rin + .02))[:, :2], ((0, 0, -.004), np.eye(3)), .10, GRIT, seed, grime=.9); p, q = c0[0], c0[1]; block(b, (np.linalg.norm(q - p) - .004, .22, .10), (0, p[1] + .09, -.038), mat=LIME, seed=seed + 3, r=.012, step=.09, amp=.002, chips=.005)
    for i in (2, 3, 4, 5, 6):                                                                 # staging along five sides
        p, q = c0[i] * (rin - .02) / OR, c0[(i + 1) % 8] * (rin - .02) / OR; r_ = .60
        for k in range(4): s0 = 1 - (1 - r_) * (k + .5) / 4 * .82; beam(b, up(p * s0, .80 + .0012 * (i % 2)), up(q * s0, .80 + .0012 * (i % 2)), .085, .022, TIMBER, key_seed(seed, "st", i, k), **{**KIT, "step": (.2, .06, .06), "chips": .003})
        beam(b, up(p * .985, .770), up(p * .685, .770), .050, .040, TIMBER, key_seed(seed, "br", i), **KIT); beam(b, up(p * .72, .0), up(p * .72, .752), .045, .045, TIMBER, key_seed(seed, "lg", i), up=unit(p), **KIT)
        m = (p + q) / 2; e = unit(q - p); yaw = math.atan2(e[1], e[0]); o = unit(m)
        if i == 6: beam(b, up(q * .72, .0), up(q * .72, .752), .045, .045, TIMBER, key_seed(seed, "lg2", i), up=unit(q), **KIT); beam(b, up(q * .985, .770), up(q * .685, .770), .050, .040, TIMBER, key_seed(seed, "br2", i), **KIT)
        if i % 2 == 0 or i == 3:
            c = m * .88; t = PBuf(); [beam(t, (-.24, s * .13, .030), (.24, s * .13, .030), .014, .060, TIMBER, key_seed(seed, "ty", i, s), **KIT) for s in (-1, 1)]; [beam(t, (s * .24, -.13, .030), (s * .24, .13, .030), .014, .060, TIMBER, key_seed(seed, "tx", i, s), **KIT) for s in (-1, 1)]; field(t, -.235, .235, -.125, .125, .05, lambda x, y: .044 + .004 * np.sin(x * 40) * np.sin(y * 37), SOIL); g2 = np.random.default_rng(i); seedlings(t, A([(x + g2.normal(0, .005), y + g2.normal(0, .005)) for x in np.arange(-.20, .21, .058) for y in (-.085, -.028, .028, .085)]), lambda x, y: .044 + 0 * x, key_seed(seed, "sd", i), "creeper" if i != 4 else "dock", (.026, .046)); b.merge(t.xform(rot("z", yaw), up(c, .811)))
        else:
            for k in range(4): c = m * .87 + e * (k - 1.5) * .19; h = .12 + .02 * (k % 2); vessel(b, up(c, .811), .062, h, .006, TERRA, key_seed(seed, "po", i, k)); lathe(b, [(0, h - .02), (.054, h - .02), (0, h - .012)], up(c, .811), n=12, mat=SOIL, seed=seed, closed=False); at(b, up(c, .811 + h - .02), rosette, key_seed(seed, "pl", i, k), 9, .085, .055, ("creeper", "pale", "dock", "orchard")[k], LEAF8, (.15, 1.0), .3, .08)
    weather(b, .4, .5, .3, seed); b.paint(lambda V, C: C * np.stack([1 - .8 * (np.hypot(V[:, 0], V[:, 1]) < rin * .93), 1 - .95 * (np.hypot(V[:, 0], V[:, 1]) < rin * .93), 0 * V[:, 0] + 1, 0 * V[:, 0] + 1], 1))
    H = [[tuple(up(v, z)) for v in (c0[i] * 1.02, c0[(i + 1) % 8] * 1.02, c0[(i + 1) % 8] * rin / OR, c0[i] * rin / OR) for z in (0, .53)] for i in range(1, 8)] + [[tuple(up(v, z)) for v in (c0[i] * 1.0, c0[(i + 1) % 8] * 1.0, c0[(i + 1) % 8] * .95, c0[i] * .95) for z in (.53, OH)] for i in range(1, 8)] + [[tuple(up(v, z)) for v in (c0[i] * (rin - .02) / OR, c0[(i + 1) % 8] * (rin - .02) / OR, c0[(i + 1) % 8] * .58, c0[i] * .58) for z in (.0, .82)] for i in (2, 3, 4, 5, 6)] + [[tuple(up(v, z)) for v, z in ((c0[i] * 1.03, OH - .03), (c0[(i + 1) % 8] * 1.03, OH - .03), (c0[i] * 1.03, OH + .05), (c0[(i + 1) % 8] * 1.03, OH + .05), (ct[i], zt), (ct[(i + 1) % 8], zt), (ct[i], zt + .05), (ct[(i + 1) % 8], zt + .05))] for i in range(8)] + [disc_hull(.47, zt, zt + .62), [tuple(up(v, z)) for v in c0 for z in (-.06, .012)]]
    h_ = c0[0] * .985; return res(b, H, connections=[("door_hinge", (round(float(h_[0]) + .034, 4), round(float(h_[1]), 4), .012), (0, -1, 0))], pivot="centre of the floor at ground level", view=dict(FV, az=-112, fill=.84), close=dict(at=(.10, .45, .95), dist=2.3, az=-93, pitch=13), notes="Eight-sided green house for seedlings, 2.8 m across the corners, eaves at 2.2 m, top of the finial 3.9 m. Limestone plinth, green iron frame, a vented lantern with copper cap. Staging with seed trays along five sides leaves a standing circle inside. Door opening 1.0 m wide and 2.1 m high on the -Y side; the leaf is a separate mesh for the point `door_hinge`. Glass is its own material slot.")
@lean(.8)
def octagon_leaf(seed):
    b = PBuf(); W, H = .985, 2.10; K = dict(r=.004, step=.2, amp=.0005, grime=.4); [beam(b, (x, 0, .012), (x, 0, H), .036, .056, GIRON, key_seed(seed, "s", x), up=X, **K) for x in (.028, W - .028)]; [beam(b, (.05, 0, z), (W - .05, 0, z), .034, h, GIRON, key_seed(seed, "r", z), **K) for z, h in ((.050, .076), (.62, .056), (H - .026, .052))]; [beam(b, (x, 0, .64), (x, 0, H - .04), .024, .018, GIRON, key_seed(seed, "m", x), up=X, **K) for x in (W / 2,)]
    [beam(b, (.05, 0, z), (W - .05, 0, z), .022, .018, GIRON, key_seed(seed, "h", z), **K) for z in (1.12, 1.62)]; block(b, (W - .10, .010, .54), (W / 2, .004, .345), mat=GIRON, seed=seed, r=.002, step=.2, amp=.0008, grime=.4); pane(b, [(.05, 0, .63), (W - .05, 0, .63), (W - .05, 0, H - .04), (.05, 0, H - .04)], seed)
    q = [(W - .028, -.018, 1.04), (W - .028, -.066, 1.04), (W - .050, -.072, 1.04), (W - .16, -.070, 1.03)]
    for s in (1, -1): p = A(q) * [1, s, 1]; tube(b, path(seed, p, 0, 14), .008, BRASS, 9, seed); lathe(b, [(0, 0), (.026, 0), (.024, .006), (0, .008)], p[0], (0, -s, 0), 14, BRASS, seed, closed=False)
    for i in range(3): scroll(b, (W * (.25 + .25 * i), -.006, .345), X, Z, .095, 1.4, .006, seed + i, GIRON)
    [lathe(b, [(0, -.05), (.012, -.05), (.012, .05), (0, .05)], (.0, -.012, z), Z, 12, IRON, seed) for z in (.25, 1.12, 1.90)]; weather(b, .3, .2, .2, seed)
    return res(b, [box_hull(0, W, -.022, .022, .01, H)], pivot="hinge axis at floor level; the leaf points to +X", view=dict(FV, fill=1.14), close=dict(at=(.7, 0, 1.0), dist=1.2), notes="Door leaf of the eight-sided seed house, 0.99 x 2.1 m: green iron, glass above, plate with three scrolls below, brass handles. Turns round local Z and opens outwards.")

# ------------------------------------------------------------------ 1717 turning barrel for compost
@lean(.8)
def compost_drum(seed):
    b = PBuf(); g = np.random.default_rng(seed); zc, R, L = .92, .40, .92; K = {**KIT, "step": (.14, .05, .05)}; barrel(b, (-L / 2, 0, zc), R, L, seed, 20, .06, hoops=(.05, .20, .80, .95), mat=TIMBER, M=basis(X))
    for s in (-1, 1):
        x = s * (L / 2 + .10); top = A([x, 0, zc + .10]); [beam(b, (x, y, .0), top + (0, y * .10, 0), .080, .075, TIMBER, key_seed(seed, "l", s, y), up=X, **K) for y in (-.52, .52)]; beam(b, (x - s * .075, -.40, .27), (x - s * .075, .40, .27), .060, .085, TIMBER, key_seed(seed, "t", s), **K); block(b, (.10, .20, .11), (x, 0, zc + .055), mat=TIMBER, seed=key_seed(seed, "h", s), **K); beam(b, (x, -.115, zc + .115), (x, .115, zc + .115), .105, .010, IRON, seed, r=.002, step=.1, amp=0.); [bolt(b, (x, y, zc + .121), Z, .010, seed) for y in (-.075, .075)]
    for y in (-.44, .44): beam(b, (-L / 2 - .19, y * .98, .115), (L / 2 + .19, y * .98, .115), .060, .080, TIMBER, key_seed(seed, "s", y), **K)
    rod(b, (-L / 2 - .19, 0, zc), (L / 2 + .24, 0, zc), .017, IRON, seed); [lathe(b, [(0, 0), (.080, 0), (.080, .008), (.034, .012), (.034, .040), (0, .040)], (s * (L / 2 - .020), 0, zc), (s, 0, 0), 20, IRON, seed, closed=False) for s in (-1, 1)]
    xk = L / 2 + .235; tube(b, path(seed, [(xk - .02, 0, zc), (xk + .012, 0, zc - .02), (xk + .014, .0, zc - .24), (xk + .03, 0, zc - .26), (xk + .17, 0, zc - .26)], 0, 26), .014, IRON, 9, seed); lathe(b, [(0, 0), (.017, 0), (.021, .05), (.017, .11), (0, .112)], (xk + .055, 0, zc - .26), X, 12, OILED, seed, closed=False)
    T_ = lambda a, x, r: A([x, r * math.cos(a), zc + r * math.sin(a)])                                                       # hatch on the front, seen from -Y
    aa = math.pi + .45; rr = R + .012; G = np.stack([[T_(aa + da, x, rr + .006) for da in np.linspace(-.33, .33, 7)] for x in np.linspace(-.19, .19, 5)]); sheet(b, G, PINE, seed, .022); [ribbon(b, [T_(aa + da, x, rr + .021) for da in np.linspace(-.36, .36, 11)], [T_(aa + da, 0, 1.) - (0, 0, zc) for da in np.linspace(-.36, .36, 11)], .034, .005, IRON, key_seed(seed, "hs", x)) for x in (-.13, .13)]; p = T_(aa - .30, 0, rr + .024); n_ = T_(aa - .30, 0, 1.) - (0, 0, zc); staple(b, p, n_, .05, seed); [bolt(b, T_(aa + d, x, rr + .024), T_(aa + d, 0, 1.) - (0, 0, zc), .008, seed) for d in (-.22, .22) for x in (-.13, .13)]
    hay_ = PBuf(); blob(hay_, (.02, -.06, -.02), (.46, .30, .15), SOIL, seed, 3, .20, 3., flat_bottom=0., grime=.5); b.merge(hay_); straw_bits(b, seed, 90, -.36, .40, -.28, .16, lambda x, y: .02 + .12 * np.sqrt(np.clip(1 - ((x - .02) / .46) ** 2 - ((y + .06) / .30) ** 2, 0, 1)), (.04, .12)); [at(b, (x, y, z), rosette, key_seed(seed, "le", x), 5, .07, .045, c, LEAF4, (.8, 1.4), .1, .0) for x, y, z, c in ((-.12, -.18, .115, "dead_tan"), (.18, -.16, .115, "dead_brown"), (.05, -.05, .15, "creeper"), (-.28, -.05, .09, "dead_brown"))]
    weather(b, .4, .6, .35, seed); return res(b, [[tuple(basis(X) @ A(p) + (0, 0, zc)) for p in disc_hull(R + .04, -L / 2, L / 2, 8)]] + [[(s * (L / 2 + .05), y, z) for y, z in ((-.56, 0), (.56, 0), (-.10, zc + .12), (.10, zc + .12))] + [(s * (L / 2 + .15), y, z) for y, z in ((-.56, 0), (.56, 0), (-.10, zc + .12), (.10, zc + .12))] for s in (-1, 1)] + [box_hull(-.44, .48, -.36, .24, 0, .14)], pivot="centre of the trestle at ground level", view=dict(FV, fill=.78), close=dict(at=(.05, -.38, .92), dist=1.3), notes="Compost barrel on a trestle: a staved drum 0.92 m long turns on an iron axle with a crank on the +X side; the strapped hatch faces -Y, finished compost lies under it. 1.35 m high. The drum is part of the mesh.")

# ------------------------------------------------------------------ 1718 field hut on wheels
@lean(.7)
def wheel_hut(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W, zf, zw = 2.50, 1.60, .66, 2.42; hy = W / 2; K = {**KIT, "step": (.22, .07, .07), "chips": .004}
    for y in (-.52, .52): beam(b, (-.06, y, zf - .125), (L + .06, y, zf - .125), .090, .130, TIMBER, key_seed(seed, "ch", y), **K)
    for x in (.10, L / 2, L - .10): beam(b, (x, -hy, zf - .035), (x, hy, zf - .035), .080, .055, TIMBER, key_seed(seed, "cb", x), **K)
    for i in range(9): w = W / 9; beam(b, (0, -hy + (i + .5) * w, zf + .004), (L, -hy + (i + .5) * w, zf + .004), w - .004, .024, TIMBER, key_seed(seed, "fl", i), **K)
    for x in (.42, L - .42):                                                                    # axles and iron wheels
        beam(b, (x, -.56, zf - .245), (x, .56, zf - .245), .085, .110, TIMBER, key_seed(seed, "ax", x), **K); rod(b, (x, -hy - .06, zf - .270), (x, hy + .06, zf - .270), .021, IRON, seed); [iron_wheel(b, (x, s * (hy + .02), .390), .390, .075, key_seed(seed, "wh", x, s), 10, Y) for s in (-1, 1)]
    [flat(b, [(L - .47, s * .14, zf - .307), (L - .36, s * .135, zf - .306), (L - .05, s * .10, zf - .25), (L + .30, s * .06, zf - .24), (L + .62, s * .022, zf - .30)], .05, .012, seed, Z) for s in (-1, 1)]; loop(b, (L + .67, 0, zf - .30), .045, .012, Z, IRON, seed)
    for (x, y) in ((.035, -hy + .035), (L - .035, -hy + .035), (.035, hy - .035), (L - .035, hy - .035)): beam(b, (x, y, zf), (x, y, zw), .070, .070, TIMBER, key_seed(seed, "po", x, y), up=X, **K)
    def clad(p, e, n_, w, top, holes, key):                                                   # upright boards with cover strips; holes = (x0, x1, z0, z1)
        m = max(2, int(round(w / .20))); s = w / m
        for i in range(m):
            x = (i + .5) * s; parts = [(zf - .055, top(x))]
            for hx0, hx1, h0, h1 in holes:
                if hx0 - .01 < x < hx1 + .01: parts = [q for a_, c_ in parts for q in ((a_, min(c_, h0)), (max(a_, h1), c_)) if q[1] - q[0] > .04]
            for j, (a_, c_) in enumerate(parts): beam(b, p + e * x + Z * a_ + n_ * .012, p + e * x + Z * c_ + n_ * .012, .024, s - .004, GREEN, key_seed(seed, key, i, j), up=e, **K)
            x = i * s
            if i:
                parts = [(zf - .055, top(x))]
                for hx0, hx1, h0, h1 in holes:
                    if hx0 + .02 < x < hx1 - .02: parts = [q for a_, c_ in parts for q in ((a_, min(c_, h0)), (max(a_, h1), c_)) if q[1] - q[0] > .04]
                [beam(b, p + e * x + Z * a_ + n_ * .031, p + e * x + Z * c_ + n_ * .031, .014, .040, GREEN, key_seed(seed, key, "s", i, j), up=e, **K) for j, (a_, c_) in enumerate(parts)]
    m_ = L / 12; win = (m_ * 9, m_ * 11, 1.34, 1.94); door = (m_ * 4, m_ * 8, zf - .06, 2.30)
    clad(A([0, -hy, 0]), X, -Y, L, lambda x: zw, [win, door], "f"); clad(A([L, hy, 0]), -X, Y, L, lambda x: zw, [], "b"); rise = lambda y: .30 * (1 - (y / (hy + .02)) ** 2); clad(A([0, hy, 0]), -Y, -X, W, lambda y: zw + rise(y - hy) - .02, [], "l"); clad(A([L, -hy, 0]), Y, X, W, lambda y: zw + rise(y - hy) - .02, [(W * .375, W * .625, 1.45, 1.95)], "r")
    for y in (-hy + .035, hy - .035): beam(b, (.07, y, zw - .035), (L - .07, y, zw - .035), .060, .070, TIMBER, key_seed(seed, "pl", y), **K)
    ym = np.linspace(-hy - .16, hy + .16, 25); roof = lambda y: zw + .30 * (1 - (y / (hy + .02)) ** 2) + .012; xs = np.linspace(-.14, L + .14, 5)
    for i, (a_, c_) in enumerate(zip(xs[:-1], xs[1:])): G = np.stack([np.stack([0 * ym + x, ym, roof(ym) + .008 * (i % 2)], 1) for x in np.linspace(a_ - .02, c_ + .02, 4)]); cloth(b, G, .006, COPPER, key_seed(seed, "rf", i), .45)                 # four copper sheets, lapped and nailed
    [ribbon(b, np.stack([0 * ym + x, ym, roof(ym) + .018], 1)[1:-1], np.stack([0 * ym, .60 * ym / hy ** 2, 0 * ym + 1], 1)[1:-1], .030, .010, COPPER, key_seed(seed, "rs", x)) for x in xs[1:-1]]
    for x in np.linspace(.0, L, 5): y_ = np.linspace(-hy - .10, hy + .10, 13); sweep(b, np.stack([0 * y_ + x, y_, roof(y_) - .030], 1), X, nrm_rows(np.stack([0 * y_, .60 * y_ / hy ** 2, 0 * y_ + 1], 1)), .045, .045, TIMBER, key_seed(seed, "rb", x), 6, 6., .5)
    for s in (-1, 1): beam(b, (-.13, s * (hy + .135), roof(hy + .135) - .030), (L + .13, s * (hy + .135), roof(hy + .135) - .030), .022, .085, GREEN, key_seed(seed, "fa", s), **K)
    x0, x1, z0, z1 = win; [beam(b, (x, -hy - .020, z0), (x, -hy - .020, z1), .050, .045, WHITE, key_seed(seed, "wj", x), up=X, **K) for x in (x0 + .022, x1 - .022)]; [beam(b, (x0 - e, -hy - .022 - d, z), (x1 + e, -hy - .022 - d, z), .050 + 2 * d, .045, WHITE, key_seed(seed, "wr", z), **K) for z, e, d in ((z0 + .015, .05, .025), (z1 - .022, .0, .0))]; beam(b, ((x0 + x1) / 2, -hy - .015, z0), ((x0 + x1) / 2, -hy - .015, z1), .024, .024, WHITE, seed, up=X, **K); beam(b, (x0 + .03, -hy - .015, (z0 + z1) / 2), (x1 - .03, -hy - .015, (z0 + z1) / 2), .022, .022, WHITE, seed + 1, **K); pane(b, [(x0 + .03, -hy - .004, z0 + .02), (x1 - .03, -hy - .004, z0 + .02), (x1 - .03, -hy - .004, z1 - .03), (x0 + .03, -hy - .004, z1 - .03)], seed)
    ry0, ry1 = -hy + W * .375, -hy + W * .625; [beam(b, (L + .020, y, 1.45), (L + .020, y, 1.95), .050, .040, WHITE, key_seed(seed, "ej", y), up=Y, **K) for y in (ry0 + .02, ry1 - .02)]; [beam(b, (L + .022, ry0, z), (L + .022, ry1, z), .050, .040, WHITE, key_seed(seed, "er", z), **K) for z in (1.47, 1.93)]; pane(b, [(L + .006, ry0 + .02, 1.47), (L + .006, ry1 - .02, 1.47), (L + .006, ry1 - .02, 1.93), (L + .006, ry0 + .02, 1.93)], seed + 5)
    a_, c_, d0, d1 = door; [beam(b, (x, -hy - .020, zf + .017), (x, -hy - .020, d1), .056, .050, WHITE, key_seed(seed, "dj", x), up=X, **K) for x in (a_ + .025, c_ - .025)]; beam(b, (a_, -hy - .020, d1 - .024), (c_, -hy - .020, d1 - .024), .056, .048, WHITE, seed + 6, **K)
    wd = c_ - a_ - .11; mid = zf + .92                                                      # stable door: lower half shut, upper half folded back against the wall
    q = PBuf()
    for i in range(4): beam(q, ((i + .5) * wd / 4, 0, .012), ((i + .5) * wd / 4, 0, mid - zf - .03), .026, wd / 4 - .003, HULLG, key_seed(seed, "dl", i), up=X, **K)
    [beam(q, (.02, .026, z), (wd - .02, .026, z), .024, .080, HULLG, key_seed(seed, "db", z), **K) for z in (.16, .74)]; strap_hinge(q, (0, -.013, .20), X, -Y, .40, seed); strap_hinge(q, (0, -.013, .74), X, -Y, .40, seed + 1); beam(q, (-.0, -.01, mid - zf - .015), (wd, -.01, mid - zf - .015), .075, .028, HULLG, seed + 3, **K); b.merge(q.xform(t=(a_ + .055, -hy + .010, zf + .017)))
    q = PBuf(); hu = d1 - .055 - mid - .02
    for i in range(4): beam(q, ((i + .5) * wd / 4, 0, 0), ((i + .5) * wd / 4, 0, hu), .026, wd / 4 - .003, HULLG, key_seed(seed, "du", i), up=X, **K)
    [beam(q, (.02, .025, z), (wd - .02, .025, z), .022, .075, HULLG, key_seed(seed, "dv", z), **K) for z in (.12, hu - .12)]; [strap_hinge(q, (0, -.013, z), X, -Y, .36, key_seed(seed, "ds", z)) for z in (.14, hu - .14)]; b.merge(q.xform(rot("z", math.radians(-166)), (a_ + .048, -hy - .075, mid + .025)))
    for j, z in enumerate((zf + .55, zf + 1.02)): beam(b, (.10, hy - .15, z), (L - .10, hy - .15, z), .22, .024, TIMBER, key_seed(seed, "sh", j), **K); [beam(b, (x, hy - .02, z - .10), (x, hy - .24, z - .020), .028, .035, TIMBER, key_seed(seed, "sb", j, x), **K) for x in (.4, 1.3, 2.2)]
    for i, x in enumerate((.95, 1.15, 1.36, 1.58, 1.80)): vessel(b, (x, hy - .15, zf + 1.032), .055 + .012 * (i % 2), .11 + .03 * (i % 3), .006, TERRA if i % 3 else GLAZE, key_seed(seed, "pt", i))
    for i, (k, x) in enumerate((("rake", .40), ("hoe", .66), ("spade", 1.90), ("fork", 2.12))): hand(b, k, (x, hy - .42, zf + .02), unit((.03 * (i - 1), .30, 1.)), key_seed(seed, "tl", i))
    st = [(.44, -.17), (.21, -.40)]                                                          # two open steps hang from the floor
    [beam(b, (a_ + .04, -hy + y, z), (c_ - .04, -hy + y, z), .20, .034, TIMBER, key_seed(seed, "tr", z), **K) for z, y in st]; [beam(b, (x, -hy - .02, zf - .02), (x, -hy - .52, .02), .034, .15, TIMBER, key_seed(seed, "sg", x), **K) for x in (a_ + .055, c_ - .055)]
    pipe(b, (.48, .42, roof(.42) - .05), (.48, .42, roof(.42) + .52), .055, .048, IRON, seed); lathe(b, [(0, .005), (.105, 0), (.02, .075), (0, .08)], (.48, .42, roof(.42) + .56), Z, 18, IRON, seed, closed=False); [rod(b, (.48 + .05 * math.cos(a), .42 + .05 * math.sin(a), roof(.42) + .49), (.48 + .06 * math.cos(a), .42 + .06 * math.sin(a), roof(.42) + .60), .005, IRON, seed) for a in (.5, 2.6, 4.7)]; lathe(b, [(.056, 0), (.115, 0), (.115, .008), (.060, .035)], (.48, .42, roof(.42) - .002), Z, 20, COPPER, seed)
    [block(b, (.16, .10, .10), (x + s * .330, sy * (hy + .02), .045), mat=TIMBER, seed=key_seed(seed, "ck", x, s, sy), **KIT) for x, s in ((.42, -1), (L - .42, 1)) for sy in (-1, 1)]
    weather(b, .45, .6, .45, seed); H = [box_hull(0, L, -hy, hy, zf - .06, zf + .017), box_hull(0, a_, -hy - .04, -hy + .05, zf, zw), box_hull(c_, L, -hy - .04, -hy + .05, zf, zw), box_hull(a_, c_, -hy - .04, -hy + .05, zf, mid), box_hull(a_, c_, -hy - .04, -hy + .05, d1 - .05, zw), box_hull(0, L, hy - .05, hy + .04, zf, zw), box_hull(-.04, .05, -hy, hy, zf, zw), box_hull(L - .05, L + .04, -hy, hy, zf, zw), box_hull(-.14, L + .14, -hy - .16, hy + .16, zw - .10, zw + .10), box_hull(-.14, L + .14, -.55, .55, zw + .10, zw + .33), box_hull(-.05, L + .05, -.58, .58, .28, zf - .06), box_hull(.1, L - .1, hy - .27, hy - .05, zf + .5, zf + 1.05)] + [box_hull(x - .39, x + .39, s * (hy + .02) - .05, s * (hy + .02) + .05, 0, .78) for x in (.42, L - .42) for s in (-1, 1)] + [box_hull(a_ + .04, c_ - .04, -hy + y - .10, -hy + y + .10, z - .02, z + .017) for z, y in st]
    return res(b, H, pivot="front left corner of the hut at ground level", view=dict(FV, fill=.86), close=dict(at=(1.10, -.9, 1.5), dist=2.1), notes="Tool hut on four iron wheels, 2.5 x 1.6 m, floor at 0.67 m, roof 2.75 m high under four lapped copper sheets. The lower half of the split door is shut, the upper half is folded back; two hanging steps, shelves, pots and tools inside. A drawbar points to +X. The wheels are part of the mesh; the lower door half blocks the way in.")

# ------------------------------------------------------------------ 1719 back basket full of pears
@lean(.9)
def back_basket(seed):
    b = PBuf(); g = np.random.default_rng(seed); H = .62; q = PBuf(); weave(q, lambda t: .125 + .095 * A(t, float) ** .8, H, 20, seed, .0078); rim(q, .222, H, .009, seed); lathe(q, [(0, .004), (.128, .004), (.128, .022), (0, .022)], n=20, mat=WILLOW, seed=seed, closed=False); wrap(q, (0, 0, H * .42), Z, .125 + .095 * .42 ** .8 + .006, .0065, 3, .012, seed, WILLOW)
    q.deform(lambda V: np.c_[V[:, 0] * 1.12, np.where(V[:, 1] > 0, V[:, 1] * .62, V[:, 1]), V[:, 2]])                          # flat towards the wearer's back (+Y)
    for i in range(24): a, r_ = i * 2.39996, .185 * math.sqrt((i + .5) / 24); y = r_ * math.sin(a); fruit(q, (r_ * math.cos(a) * 1.12, y * (.60 if y > 0 else 1.), H - .012 + .030 * (1 - r_ / .19) + g.uniform(-.006, .008)), g.uniform(.034, .040), "pear", key_seed(seed, "p", i), "fruit_gold" if i % 4 else "succulent", 2, unit(g.normal(0, .8, 3) + [0, 0, .4]))
    prism(q, [(.19 * math.cos(a) * 1.10, .185 * math.sin(a) * (.62 if math.sin(a) > 0 else 1)) for a in np.linspace(0, 6.283, 19)[:-1]], ((0, 0, H - .045), np.eye(3)), .02, STOVE, seed); at(q, (.10, -.10, H + .02), rosette, seed, 4, .085, .045, "orchard", LEAF4, (.6, 1.2), .2, .0); at(q, (-.12, .02, H + .015), rosette, seed + 1, 3, .08, .042, "orchard", LEAF4, (.7, 1.3), .2, .0)
    for s in (-1, 1):                                                                        # shoulder straps on the flat side
        P = path(seed, [(s * .070, .122, H - .06), (s * .085, .178, H - .02), (s * .110, .235, H - .18), (s * .115, .215, H - .38), (s * .095, .115, .12)], 0, 24); N = A([0, 1, .25]) + np.stack([0 * P[:, 0], 0 * P[:, 0], np.linspace(1., -.8, 24)], 1); ribbon(q, P, N, .038, .005, LEATHER, seed + s); buckle(q, P[15] + A([0, .010, .0]), unit(P[16] - P[14]), unit(N[15]), .024, seed); [dome_boss(q, P[k] + A([0, .004, 0]), (0, 1, .1), .007, seed + k) for k in (0, 23)]
    b.merge(q); fruit(b, (.36, -.10, .036), .037, "pear", seed + 31, "fruit_gold", 2, unit((.9, .3, .1))); fruit(b, (.30, .10, .035), .036, "pear", seed + 32, "fruit_gold", 2, unit((-.4, .8, .1))); at(b, (.33, .02, .004), rosette, seed + 3, 2, .08, .042, "orchard", LEAF4, (1.4, 1.5), .0, .0)
    return res(b, [[(x * f, y * (.62 if y > 0 else 1.) * f, z) for f, z in ((.62, 0), (1., H + .05)) for x, y in ((-.26, 0), (.26, 0), (-.17, .20), (.17, .20), (-.17, -.21), (.17, -.21))], box_hull(-.14, .14, .12, .24, .1, H)], pivot="centre of the bottom of the basket", view=dict(FV, fill=.70, eye=1.1), close=dict(at=(0, -.05, .55), dist=.95), notes="Tall basket for the back, 0.62 m high, round towards the picker's hands and flat on the side that lies against the back (+Y), with two leather shoulder straps. Heaped with ripe pears; two have rolled out beside it.")

# ------------------------------------------------------------------ 1720 hay sledge
@lean(.8)
def hay_sledge(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, W = 2.30, 1.05; hy = W / 2; K = {**KIT, "step": (.16, .05, .05)}
    for s in (-1, 1):
        q = path(seed, [(-L / 2, s * hy * .84, .075), (0, s * hy * .84, .065), (L / 2 - .30, s * hy * .84, .075), (L / 2 + .02, s * hy * .84, .20), (L / 2 + .16, s * hy * .84, .46)], .0, 26); T_ = nrm_rows(np.gradient(q, axis=0)); sweep(b, q, Y, np.cross(T_, Y), .075, .125, TIMBER, key_seed(seed, "r", s), 8, 6., .6); sweep(b, q[:21] - np.cross(T_[:21], Y) * .066, Y, np.cross(T_[:21], Y), .060, .009, IRON, seed + s, 6, 6., .7)
        for x in (-.92, -.30, .32, .86): beam(b, (x, s * hy * .84, .11), (x, s * hy * .84, .31), .070, .055, TIMBER, key_seed(seed, "u", x, s), up=X, **K)
        beam(b, (-L / 2 + .02, s * hy * .84, .335), (L / 2 - .02, s * hy * .84, .335), .075, .060, TIMBER, key_seed(seed, "t", s), **K); [(bar(b, (x, s * (hy * .84 + .046), .29), (x + .02, s * (hy + .11), .98), .022, key_seed(seed, "st", x, s), TIMBER, 9, .002), flat(b, [(x + dx, s * (hy * .84 + dy), .335) for dx, dy in ((-.062, .039), (-.028, .041), (-.022, .081), (.024, .081), (.030, .041), (.064, .039))], .030, .005, key_seed(seed, "sb", x, s), Z)) for x in (-.95, .92)]
    for i, x in enumerate(np.linspace(-L / 2 + .10, L / 2 - .10, 7)): beam(b, (x, -hy - .06, .383), (x, hy + .06, .383), .085, .040, TIMBER, key_seed(seed, "c", i), **K)
    bar(b, (L / 2 + .135, -hy * .98, .40), (L / 2 + .135, hy * .98, .40), .030, seed + 2, TIMBER, 10, .004)
    parts = PBuf()                                                                            # load: overlapping lumps, thrown on in layers
    for i, (x, y, z, rx, ry, rz) in enumerate(((-.60, 0, .56, .56, .60, .34), (.10, .02, .57, .60, .62, .35), (.66, -.02, .55, .46, .57, .32), (-.40, .05, .90, .55, .50, .30), (.28, -.04, .93, .56, .50, .30), (-.08, .0, 1.22, .52, .38, .25))): hay(parts, (x, y, z), (rx, ry, rz), key_seed(seed, "h", i), 210, .13, floor=.405 if i < 3 else None, sub=3)
    b.merge(parts); V = np.vstack(parts.V); [taut(b, V, 0, x, hy * .80, .345, .0085, key_seed(seed, "rp", x), .06) for x in (-.55, .42)]; tube(b, path(seed, [(L / 2 + .135, -hy * .55, .40), (L / 2 + .42, -hy * .35, .20), (L / 2 + .80, .02, .028), (L / 2 + .42, hy * .40, .13), (L / 2 + .135, hy * .55, .40)], .02, 40), .011, ROPE, 8, seed); [wrap(b, (L / 2 + .135, s * hy * .55, .40), Y, .036, .011, 3, .023, seed + s) for s in (-1, 1)]
    straw_bits(b, seed + 4, 110, -1.35, 1.1, -.95, .95, lambda x, y: 0 * x, (.08, .24)); hand(b, "rake", (-.98, -hy - .24, .035), leaning((0, 0, 0), 1.65, 1.30, 1.45), seed + 6, 0.); weather(b, .3, .4, .25, seed)
    return res(b, [box_hull(-L / 2, L / 2 + .05, -hy - .08, hy + .08, 0, .80), box_hull(-1.0, .95, -.55, .55, .80, 1.15), box_hull(-.6, .42, -.36, .36, 1.15, 1.45)], pivot="centre of the sledge at ground level", view=dict(FV, fill=.80), close=dict(at=(.45, -.4, .75), dist=1.6), notes="Hay sledge for wet meadows: two shod runners, cross pieces and four stakes, 2.5 m long, loaded 1.45 m high with loose hay under two ropes. The draw rope lies in front (+X), a wooden rake leans on the load. The sledge and its load are one mesh.")
