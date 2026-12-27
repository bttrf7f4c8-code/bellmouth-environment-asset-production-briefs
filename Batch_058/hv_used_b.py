"""Rooms in daily use, ORRA-2311 to 2320: cushions, shelves, curtains and small things with the traces of the day."""
from hv_base import *
from hv_used_a import specs, open_book, thrown

def usheet(b, G, UV, t, mat, seed, wet=0.):
    """Sheet of thickness t under the grid G with its own texture coordinates (a picture that covers the whole piece once)."""
    G, UV = A(G, float), A(UV, float); n, m = G.shape[:2]; d0, d1 = np.gradient(G, axis=0), np.gradient(G, axis=1); N = np.cross(d0, d1); N /= np.linalg.norm(N, axis=2)[..., None]; V = np.vstack([G.reshape(-1, 3), (G - N * t).reshape(-1, 3)]); uv = np.vstack([UV.reshape(-1, 2)] * 2); I = np.arange(n * m).reshape(n, m); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = [q, q[:, ::-1] + n * m]
    rim = np.r_[I[:-1, 0], I[-1, :-1], I[::-1, -1][:-1], I[0, ::-1][:-1]]; nx = np.roll(rim, -1); F.append(np.stack([rim + n * m, nx + n * m, nx, rim], 1)); F = np.vstack(F); U = uv[F].copy(); k = len(F) - len(rim); c = UV.reshape(-1, 2).mean(0); U[k:, :2] = c + (U[k:, :2] - c) * .985
    return b.add(V, F, U, vcol(V, seed, .35), mat)
def flat_cap(b, c, R, seed, mat=CHECK):
    """Flat cap hung on a hook by its band: crown towards the room, peak down."""
    q = PBuf(); a = np.linspace(0, 2 * np.pi, 49); prof = [(1.00, 0.), (1.10, .16), (1.12, .30), (.98, .46), (.66, .56), (.30, .59), (.012, .60)]
    G = A([[(R * k * math.cos(t), R * k * 1.12 * math.sin(t), R * z * (1 + .10 * math.sin(t))) for k, z in prof] for t in a]); sheet(q, G, mat, seed, .0032); tube(q, np.stack([R * np.cos(a[:-1]), R * 1.12 * np.sin(a[:-1]), 0 * a[:-1] + .003], 1), .0052, mat, 6, seed + 1, closed=True)
    t = np.linspace(-np.pi * .80, -np.pi * .20, 21); P = A([[(R * k * math.cos(u), R * 1.12 * k * math.sin(u) - (k - .97) * R * .5, .006 - (k - .97) * R * .55) for k in (.97, 1.12, 1.28)] for u in t]); sheet(q, P, mat, seed + 2, .0042); blob(q, (0, 0, R * .60), (.009, .009, .006), mat, seed + 3, 1, 0)
    return b.merge(q.xform(rot("x", 1.30), A(c, float)))
def frame_(b, c, w, h, y, prof, mat, seed, pic, crop, M=None, board=True):
    """Framed picture around c in the plane y; M turns it about its lower edge."""
    q = PBuf(); frame_ring(q, w, h, prof, mat, seed, 0., (0, h / 2)); e = .003; picture(q, [(-w / 2 - e, -e), (w / 2 + e, -e), (w / 2 + e, h + e), (-w / 2 - e, h + e)], -.0012, pic, crop, seed + 1)
    if board: o = prof[-1][0] * .7; prism(q, [(-w / 2 - .012, -.012), (w / 2 + .012, -.012), (w / 2 + .012, h + .012), (-w / 2 - .012, h + .012)], (A([0, .0042, 0]), XZY), .003, PINE, seed + 2)
    lo = min(float(v[:, 2].min()) for v in q.V); q.xform(t=(0, 0, -lo)); return b.merge(q.xform(np.eye(3) if M is None else M, A([c[0], y, c[1]])))
FP1 = [(0, 0), (.022, 0), (.025, .004), (.022, .012), (.012, .014), (.004, .008), (0, .006)]
FP2 = [(0, 0), (.034, 0), (.038, .006), (.034, .016), (.022, .017), (.012, .011), (.004, .010), (0, .006)]

# ---------------------------------------------------------------- 2311 bench cushion with two hollows
@lean(.6)
def sat_in_cushion(seed):
    b = PBuf(); L, D, H = 1.36, .50, .120; s = lambda *k: key_seed(seed, *k); E = superell(L / 2, D / 2, 7., 90); pads(b, E, H, s("c"), CLAYL, (0, 0, 0), .012, .036, SLATEL, ((-.34, -.02, .185, .046), (.27, .01, .175, .036), (-.04, 0., .06, .010), (.60, .10, .10, .008)), 180, 20)
    top = lambda x, y: H + .010 - .046 * math.exp(-((x + .34) ** 2 + (y + .02) ** 2) / .185 ** 2) - .036 * math.exp(-((x - .27) ** 2 + (y - .01) ** 2) / .175 ** 2)
    lay(b, lambda x, y: top(x, y) + .004 + .0025 * math.sin(x * 23 + y * 7) + .002 * math.sin(y * 31), np.linspace(-.66, -.50, 10), np.linspace(-.20, .22, 22), KNIT, s("kn"), .007); q = PBuf(); blob(q, (0, 0, 0), (.044, .044, .044), KNIT, s("yb"), 3, .004); a = np.arange(26) * 2 * np.pi / 26; gg = np.random.default_rng(seed + 5)
    for k in range(9): B = basis(unit(gg.normal(0, 1, 3))); h_ = gg.uniform(-.45, .45) * .045; r_ = math.sqrt((.0448) ** 2 - h_ * h_); tube(q, B[:, 2] * h_ + np.cos(a)[:, None] * B[:, 0] * r_ + np.sin(a)[:, None] * B[:, 1] * r_, .0026, KNIT, 5, s("yw", k), closed=True)
    b.merge(q.xform(t=(-.06, .10, top(-.06, .10) + .043))); P = [(-.51, .10), (-.42, .15), (-.28, .13), (-.18, .16), (-.09, .12)]; tube(b, [(x, y, top(x, y) + .004) for x, y in path(3, [(x, y, 0) for x, y in P], 0, 24)[:, :2]], .0021, KNIT, 5, s("yt"))
    for k, (x0, y0, x1, y1) in enumerate(((-.68, .19, -.42, .215), (-.66, .235, -.41, .175))): p0, p1 = A([x0, y0, top(x0, y0) + .017 + .003 * k]), A([x1, y1, top(x1, y1) + .016 + .005 * k]); rod(b, p0, p1, .0024, OILED, s("nd", k), 10); blob(b, p0, (.0055,) * 3, OILED, s("nb", k), 1, 0)
    q = PBuf(); cushion(q, (0, 0, 0), .40, .36, .115, s("sm"), CHECK, SLATEL, rot("z", -.35) @ rot("x", .16), 2.7, .010); b.merge(q.xform(t=(.52, .02, H + .046)))
    return res(b, [box_hull(-L / 2, L / 2, -D / 2, D / 2, 0, H - .015)], pivot="centre of the underside, on the seat of a bench; the back is on +Y (Unreal: -Y)", view=dict(HV, **small(.12, 58, .86, .42, az=-112)), close=dict(at=(-.30, -.06, .10), dist=.95, az=-112, pitch=24), notes="Bench cushion that two people sit on every day: two hollows, an old check cushion pushed into the corner, a piece of knitting with its ball of wool. 1.36 x 0.50 m, 13 cm thick. One mesh.")

# ---------------------------------------------------------------- 2312 stepped shelf
@lean(.55)
def step_shelf(seed):
    b = PBuf(); D, u, t = .30, .350, .022; W = 3 * u + t; s = lambda *k: key_seed(seed, *k); hs = (4, 3, 1); hz, z0 = .335, .07; yf = -D; xw = [-W / 2 + t / 2 + i * u for i in range(4)]; tops = [z0 + h * hz for h in hs]
    for i, (x, zt) in enumerate(zip(xw, [tops[0], tops[0], tops[1], tops[2]])): beam(b, (x, yf / 2 - .004, 0), (x, yf / 2 - .004, zt - .0005), D - .012, t, OILED, s("w", i), up=X, **OK)
    for i, h in enumerate(hs):
        for lv in range(h + 1): top = lv == h; x0 = xw[i] + t / 2 - (t if top and i == 0 else 0); x1 = xw[i + 1] - t / 2 + (t if top else 0); beam(b, (x0 + .0005, yf / 2 - .004, z0 + lv * hz + t / 2), (x1 - .0005, yf / 2 - .004, z0 + lv * hz + t / 2), D - (.004 if top else .014), t, OILED, s("s", lv, i), **OK)
        boards(b, (xw[i + 1] - t / 2 + .010, -.0065, z0 + .001), (xw[i] + t / 2 - .010, -.0065, z0 + .001), Z, tops[i] - z0 + .010, s("b", i), PINE, (.12, .18), .010)
    beam(b, (xw[0] + t / 2, yf + .030, .033), (xw[3] - t / 2, yf + .030, .033), .018, .064, OILED, s("pl"), **OK)
    fl = lambda lv: z0 + lv * hz + t + .0008; yb = yf + .055; [shelf_books(b, xw[i] + t / 2 + x0, xw[i] + t / 2 + x1, yb, fl(lv), .285, s("bk", lv, i), le, .19) for lv, i, x0, x1, le in ((0, 0, .004, .318, False), (0, 1, .004, .22, True), (1, 0, .004, .25, True), (1, 1, .09, .322, False), (2, 0, .10, .318, False), (3, 0, .004, .19, True))]
    for x, lv, ds in ((xw[2] + .17, 0, (3, 6, 1, 4)), (xw[1] + .165, 2, (5, 2, 0))): [book(b, (x + .070 - .006 * (i % 3), -.235 + .01 * (i % 2), fl(lv) + .0155 + .0315 * i), rot("z", .06 * (i % 3) - .05) @ np.stack([Z, X, Y], 1), .20 - .01 * (i % 2), .14, .031, d, s("pb", lv, i)) for i, d in enumerate(ds)]
    cup(b, (xw[2] + .11, -.13, fl(1)), .040, .078, s("cp"), CREAM, 2.6, None, 28); specs(b, (xw[2] + .23, -.17, fl(1)), .5, s("sp")); open_book(b, (xw[1] + .17, -.168, fl(3)), .7, s("ob"), True, 1.); flowerpot(b, (xw[0] + .10, -.15, fl(4)), .058, .105, s("fp")); trail(b, s("iv"), (xw[0] + .10, -.15, fl(4) + .092), .050, 9, (.18, .42), side=-1.75); jug(b, (xw[0] + .26, -.13, fl(4)), .048, .15, s("jg"), SLATEB, .6)
    q = PBuf(); folded(q, (0, 0, 0), .24, .18, .10, 4, s("fo"), FLAX, .003); b.merge(q.xform(t=(xw[0] + .29, -.15, fl(3))))
    return res(b, [box_hull(xw[i] - t / 2, xw[i + 1] + t / 2, yf, 0, 0, tops[i] + t) for i in range(3)], pivot="wall plane at floor level, middle of the unit; it faces -Y (Unreal: +Y)", view=dict(HV, eye=1.4, fill=.84), close=dict(at=(.05, -.2, .75), dist=1.25, az=-112, pitch=12), notes="Bookshelf that goes down in steps, for a wall under a slope or beside a stair: 1.07 x 0.30 m, 1.43 m at its high end. Books standing, leaning and in piles, one left open, spectacles, a cup, a plant and folded linen.")

# ---------------------------------------------------------------- 2313 louvred screen with clothes
@lean(.5)
def dressing_screen(seed):
    b = PBuf(); w, h, t = .52, 1.66, .026; s = lambda *k: key_seed(seed, *k); yaw = (-.46, .58, -.40); P = [A([0., 0, 0])]
    for a in yaw: P.append(P[-1] + A([math.cos(a), math.sin(a), 0]) * (w + .006))
    mid = (P[0] + P[-1]) / 2; place = lambda q, k: b.merge(q.xform(rot("z", yaw[k]), P[k] + A([math.cos(yaw[k]), math.sin(yaw[k]), 0]) * .003 - mid))
    for k in range(3):
        q = PBuf(); fr = face((0, -t / 2, 0), (0, -1, 0)); q2 = PBuf(); louvre(q2, fr, .0, w, .56, h, P_GREEN, s("lv", k), .050, t, .036); q.merge(q2)                                          # louvres above, a solid panel below
        for u in (.025, w - .025): upright(q, fr, u, .0, .5595, .050, t, P_GREEN, s("u", k, u))
        rail(q, fr, .050, w - .050, .125, .070, t - .001, P_GREEN, s("r0", k)); rail(q, fr, .050, w - .050, .535, .048, t - .001, P_GREEN, s("r1", k)); prism(q, [(.046, .155), (w - .046, .155), (w - .046, .516), (.046, .516)], (A([0, -.005, 0]), XZY), .010, P_GREEN, s("pn", k), uvang=np.pi / 2); prism(q, [(.095, .205), (w - .095, .205), (w - .095, .466), (.095, .466)], (A([0, -.0095, 0]), XZY), .005, P_GREEN, s("pf", k), uvang=np.pi / 2)
        place(q, k)
    for j in (1, 2):
        c = P[j] - mid; [rod(b, c + A([0, 0, z]), c + A([0, 0, z + .075]), .0060, BRASS, s("hg", j, z), 10) for z in (.20, .80, 1.42)]
    def hang(k, x0, x1, L1, L2, m, sd, tt=.004, **kw): q = PBuf(); over(q, x0, x1, 0., h - .010, L1, L2, m, sd, t / 2 + .003, tt, **kw); place(q, k)
    hang(0, .06, .40, .62, .40, SAGEL, s("c0"), amp=.012, folds=2.2); hang(1, .10, .47, .34, .66, STRIPE, s("c1"), amp=.010, folds=2.4); hang(2, .05, .17, .88, .70, OCHL, s("c2"), amp=.006, folds=1.3, nx=17); hang(2, .22, .47, .46, .30, KSLATE, s("c3"), .007, amp=.010, folds=1.8)
    q = PBuf()                                                                                                                 # sleeves of the shirt and a belt that hang free
    for x, L_, lean_ in ((.105, .52, -.10), (.465, .47, .08)): sl_ = path(s("sl", x), [(x, -.030, h - .035), (x + lean_ * .10, -.036, h - .16), (x + lean_ * .22, -.034, h - .34), (x + lean_ * .20, -.036, h - L_)], .002, 18); th = np.arange(17) * np.pi / 8; G = A([[p + A([.047 * (1 - .25 * k / 17) * math.cos(a), .010 * math.sin(a) * (1 + .3 * math.sin(k * 1.1)), 0]) for k, p in enumerate(sl_)] for a in th]); sheet(q, G[::-1], STRIPE, s("sv", x), .0022); tube(q, G[:-1, -1], .0030, STRIPE, 5, s("sh", x), closed=True)
    place(q, 1); q = PBuf(); p_ = A([(.445, -.018 - .004 * math.sin(z * 9), h - z) for z in np.linspace(.02, .72, 15)]); T_ = nrm_rows(np.gradient(p_, axis=0)); sweep(q, p_, np.broadcast_to(X, p_.shape), np.cross(T_, X), .026, .0032, LEATHER, s("bl"), 8, 5.); a = [(-.019, -.016), (.019, -.016), (.019, .016), (-.019, .016)]; tube(q, [(.445 + x, -.0225, h - .74 + z) for x, z in a], .0024, BRASS, 6, s("bu"), closed=True); place(q, 0)
    return res(b, [[(P[k + i] - mid + A([sx * math.sin(a), -sx * math.cos(a), z])).tolist() for i in (0, 1) for sx in (-.030, .030) for z in (0, h)] for k, a in enumerate(yaw)], pivot="floor level in the middle of the screen", view=dict(HV, eye=1.35, fill=.84, az=-106), close=dict(at=(-.15, 0, 1.30), dist=1.15, az=-112, pitch=8), notes="Three-leaf screen with louvres above and panels below in dark green paint, 1.45 m wide as it stands, 1.66 m high, with the clothes of the day thrown over it: a dress, a shirt, a scarf, a jumper and a belt. The leaves and the clothes are one mesh in this position.")

# ---------------------------------------------------------------- 2314 curtain pushed to one side
@lean(.55)
def half_drawn_curtain(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, L = 1.36, 1.42; y0 = -.066; sag = lambda x: -.022 * (1 - (2 * x / W) ** 2) - .010 * math.exp(-((x + .30) / .28) ** 2); xs = np.linspace(-W / 2, W / 2, 25); tube(b, [(x, y0, sag(x)) for x in xs], .0060, IRON, 10, s("rd"))
    for sg in (-1, 1): x = sg * (W / 2 - .045); blob(b, (sg * (W / 2 + .004), y0, sag(W / 2)), (.013,) * 3, IRON, s("kn", sg), 2, .001); tube(b, path(s("br", sg), [(x, -.004, -.050), (x, -.030, -.044), (x, y0, -.026), (x, y0 - .012, sag(x) - .004), (x, y0 - .010, sag(x) + .012)], 0, 14), .0052, IRON, 8, s("bk", sg)); plate(b, [A([x + u, -.0005, -.050 + v]) for u, v in ((-.013, -.034), (.013, -.034), (.013, .026), (0, .036), (-.013, .026))], -Y, .0035, IRON, s("pl", sg)); nails(b, [(x, -.0042, -.072), (x, -.0042, -.030)], [(0, -1, 0)] * 2, .0040, s("nl", sg), IRON)
    nf = 9; rx = np.interp(np.linspace(0, 1, nf + 1), [0, .7, 1], [-W / 2 + .10, -.10, .17]); loose = {4, 8}; u = np.linspace(0, 1, nf * 10 + 1); v = np.r_[0, .015, .04, np.linspace(.09, 1, 30)]; ph = 1.3
    def f(p, q):
        """p along the head (one fold between two rings), q down; the cloth fans out a little and hangs through where a ring has gone."""
        i = min(int(p * nf), nf - 1); k = p * nf - i; x = rx[i] + (rx[i + 1] - rx[i]) * k; dip = .016 * math.sin(k * np.pi) + sum(.040 * max(0., 1 - abs(p * nf - j)) for j in loose if j < nf); a = p * nf * 2 * np.pi; am = .016 + .020 * q ** .6; wide = 1 + .22 * q ** 1.5
        return (rx[0] + (x - rx[0]) * wide + .010 * math.sin(a * .5 + 3 * q) * q, y0 + am * math.sin(a + ph) * (1 - .5 * math.exp(-q * 30)) - .012 * q, sag(x) - .030 - dip * (1 - q) - (L - .02 * math.sin(p * 9)) * q)
    G = A([[f(p, q) for q in v] for p in u]); sheet(b, G, STRIPE, s("cl"), .0032); tube(b, G[:, -1], .0044, STRIPE, 6, s("hm")); tube(b, G[:, 0], .0040, STRIPE, 6, s("hd"))
    a = np.arange(16) * np.pi / 8
    for j in range(nf + 1):
        x = float(rx[j]); z = sag(x); tube(b, [(x, y0 + .0135 * math.cos(q), z - .0070 + .0135 * math.sin(q)) for q in a], .0017, BRASS, 6, s("rg", j), closed=True)
        if j not in loose: e = f(j / nf, .004); tube(b, [(x, y0, z - .0200), ((x + e[0]) / 2, (y0 + e[1]) / 2, (z - .020 + e[2]) / 2), e], .0014, BRASS, 5, s("hk", j))
    for x in (.36, .45): tube(b, [(x, y0 + .0135 * math.cos(q), sag(x) - .0070 + .0135 * math.sin(q)) for q in a], .0017, BRASS, 6, s("rf", x), closed=True)                                 # two rings without cloth
    return res(b, [], pivot="wall plane at the height of the rod, middle of the window; the cloth hangs 1.47 m below it", view=dict(HV, **hung(-.70, 50, .88, .10, az=-104)), close=dict(at=(-.20, -.06, -.14), dist=.85, az=-108, pitch=4), notes="Striped curtain pushed to one side of a window: thin iron rod, bent down in the middle, eleven or so brass rings of which two have lost their hooks, so the cloth hangs through there. Rod 1.36 m, cloth 1.45 m long. Set the pivot at the head of a window of up to 1.2 m. No collision.")

# ---------------------------------------------------------------- 2315 cloth in a doorway, hooked up
@lean(.5)
def hooked_door_cloth(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, zt = 1.20, 2.30; y0 = -.055; bar(b, (-W / 2 - .08, y0, zt), (W / 2 + .08, y0, zt), .0140, s("po"), PINE, 14, .0010, .1)
    for sg in (-1, 1): x = sg * (W / 2 + .035); beam(b, (x, -.0005 - .011, zt - .055), (x, -.0005 - .011, zt + .045), .036, .022, OILED, s("bb", sg), up=X, **OK); tube(b, [(x, -.020, zt - .032), (x, y0 - .002, zt - .022), (x, y0 - .020, zt - .008), (x, y0 - .021, zt + .010)], .0055, IRON, 8, s("bh", sg))
    u = np.linspace(0, 1, 121); v = np.r_[np.linspace(0, .04, 4), np.linspace(.065, 1, 50)]; z1 = .030; L_ = zt + .016 - z1; hk = A([-W / 2 - .040, -.070, 1.16])                       # the lower +X corner is carried across to a hook on the -X side
    top_ = lambda p: A([-W / 2 + .02 + (W - .04) * p, y0, zt + .016]); end_ = lambda p: A([-W / 2 + .02, y0, z1]) * (1 - p ** 1.25) + (hk + A([.020, .006, .012])) * p ** 1.25
    def sag_(p):
        """Drop in the middle so that every thread keeps its length."""
        a, e = top_(p), end_(p); q = np.linspace(0, 1, 33); lo, hi = 0., 1.6
        for _ in range(22): m = (lo + hi) / 2; c = a + (e - a) * q[:, None] - Z * (4 * m * q * (1 - q))[:, None]; lo, hi = (m, hi) if np.linalg.norm(np.diff(c, axis=0), axis=1).sum() < L_ else (lo, m)
        return lo
    sg_ = {p: sag_(p) for p in u}
    def f(p, q): a, e = top_(p), end_(p); k = math.sin(min(1., q / .9) * np.pi / 2); w = (.006 + .022 * k) * (1 - .55 * q * p); return a + (e - a) * q - Z * 4 * sg_[p] * q * (1 - q) + A([0, -.034 * p * math.sin(q * np.pi) - .010 * q + w * math.sin(2 * np.pi * 6.5 * p + 1.2 * q), .010 * math.sin(2 * np.pi * 6.5 * p) * q])
    G = A([[f(p, q) for q in v] for p in u]); sheet(b, G, FLAX, s("cl"), .0030); T0, T1 = np.gradient(G, axis=0), np.gradient(G, axis=1); N = np.cross(T0, T1); N /= np.linalg.norm(N, axis=2)[..., None]; N = N * (-1 if N[..., 1].mean() > 0 else 1)
    j0 = [int(np.argmin(np.abs(v - (.855 + .022 * math.sin(p * 9 * 2 * np.pi))))) for p in u]; vv = lambda i, q: np.array([np.interp(q, v, G[i, :, k] + N[i, :, k] * .0030) for k in range(3)])
    band_ = A([[vv(i, q0 + (.985 - q0) * k) for k in np.linspace(0, 1, 9)] for i, q0 in enumerate(.855 + .022 * np.sin(u * 9 * 2 * np.pi))]); sheet(b, band_, SLATEL, s("bd"), .0018); back_ = band_ - np.stack([N[i, np.clip(np.searchsorted(v, np.linspace(q0, .985, 9)), 0, len(v) - 1)] for i, q0 in enumerate(.855 + .022 * np.sin(u * 9 * 2 * np.pi))]) * .0062; sheet(b, back_, SLATEL, s("be"), .0018); line_ = A([G[i, np.argmin(np.abs(v - .80 - .018 * math.sin(p * 9 * 2 * np.pi)))] for i, p in enumerate(u)]); tube(b, line_, .0040, SLATEL, 6, s("ln"))                              # slate wave border, sewn on
    for e, m in ((G[:, -1], FLAX), (G[0], FLAX), (G[-1], FLAX)): tube(b, e, .0036, m, 6, s("he", e[0][0], e[0][2]))
    tube(b, path(s("lp"), [G[-1, -1], hk + A([.004, -.016, .020]), hk + A([-.004, -.010, .014])], 0, 9), .0040, ROPE, 6, s("lo")); beam(b, (hk[0], -.011, 1.10), (hk[0], -.011, 1.20), .034, .022, OILED, s("hb"), up=X, **OK); tube(b, [(hk[0], -.020, hk[2] - .012), (hk[0], -.050, hk[2] - .010), (hk[0], -.074, hk[2] - .002), (hk[0], -.078, hk[2] + .016)], .0045, IRON, 8, s("hk"))
    for k in range(8): x = float(G[int(np.interp((k + .5) / 8, u, np.arange(121))), 0, 0]); tube(b, [(x, y0 + .0190 * math.cos(q), zt + .0185 * math.sin(q)) for q in np.arange(18) * np.pi / 9], .0034, FLAX, 6, s("tl", k), closed=True)
    return res(b, [], pivot="wall plane at floor level, middle of the doorway", view=dict(HV, eye=1.4, fill=.88, az=-100), close=dict(at=(-.30, -.06, 1.15), dist=1.25, az=-108, pitch=4), notes="Linen cloth in a doorway of up to 1.12 x 2.24 m, its lower corner carried across to a hook on the left, which leaves the right part of the doorway open. A border of slate-blue waves is sewn on above the hem. The cloth does not move; no collision.")

# ---------------------------------------------------------------- 2316 worn rug
@lean(.7)
def curled_rug(seed):
    b = PBuf(); L, W = 1.90, 1.20; nx, ny = 77, 49; x, y = np.meshgrid(np.linspace(-L / 2, L / 2, nx), np.linspace(-W / 2, W / 2, ny), indexing="ij"); s = lambda *k: key_seed(seed, *k); n_ = noise3(np.stack([x * 1.7, y * 1.7, 0 * x + 3.], -1).reshape(-1, 3), seed % 97).reshape(x.shape); z = .0095 + .004 * np.clip(n_, 0, 1); z = z + .016 * np.exp(-((x * .94 + y * .34 + .28) / .055) ** 2) * (1 - (2 * y / W) ** 2 * .6)      # a ruck across the middle
    c = A([-L / 2, -W / 2]); d = ((x - c[0]) + (y - c[1])) / math.sqrt(2); R_ = .062; dl = .20; a = np.clip((dl - d) / R_, 0, 3.6); n0 = -1 / math.sqrt(2); sh = np.where(d < dl, (dl - d) - R_ * np.sin(a), 0.); X2 = x - n0 * sh; Y2 = y - n0 * sh; Z2 = z + np.where(d < dl, R_ * (1 - np.cos(a)), 0.)               # corner rolled up
    G = np.stack([X2 + .006 * np.sin(y * 4), Y2 + .005 * np.sin(x * 3 + 1), Z2], -1); UV = np.stack([(x / L + .5) * .994 + .003, (y / W + .5) * .994 + .003], -1); usheet(b, G, UV, .0085, RUGW, s("r"))
    g = np.random.default_rng(seed)
    for sg, i in ((-1, 0), (1, nx - 1)):
        for k in range(46):
            q = (k + .5) / 46; j = q * (ny - 1); j0 = int(j); p = G[i, j0] * (1 - j + j0) + G[i, min(j0 + 1, ny - 1)] * (j - j0) - Z * .004
            if g.random() < .13 or (sg < 0 and q < .22): continue                                                                 # fringes that have been lost
            o = A([sg, g.normal(0, .22), 0]); Lf = g.uniform(.035, .060); tube(b, [p, p + o * Lf * .4 - Z * .0015, A([*(p + o * Lf)[:2], .0022])], [.0024, .0021, .0024], FLAX, 5, s("f", sg, k))
    return res(b, [], pivot="centre on the floor; the short ends with fringes are on the X axis", view=dict(HV, **small(.10, 46, .88, .75, az=-126)), close=dict(at=(-.70, -.38, .03), dist=.95, az=-134, pitch=26), notes="Rug of 1.90 x 1.20 m that is walked on every day: pile worn thin along the path, a ruck across it, one corner curled up 13 cm, gaps in the fringes. One texture shows the whole rug; do not tile it. No collision.")

# ---------------------------------------------------------------- 2317 jug with fading flowers
@lean(.75)
def fallen_petals(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); jug(b, (0, 0, .0030), .066, .205, s("jg"), CREAM, 2.2); top = .185; a = np.arange(60) * 2 * np.pi / 60; r = lambda t: .155 + .006 * np.cos(10 * t); q_ = np.linspace(.07, 1, 9); G = A([[(r(t) * k * math.cos(t), r(t) * k * math.sin(t), .0022 + .0006 * math.sin(9 * t) * k) for k in q_] for t in np.r_[a, a[:1]][::-1]]); sheet(b, G, FLAX, s("dl"), .0016); tube(b, G[:-1, -1], .0024, SAGEL, 5, s("de"), closed=True)                                     # small round cloth
    kinds = ("petal_cream", "petal_red", "petal_cream", "petal_purple"); n = 9
    for k in range(n):
        t = k * GOLD + .4; tired = k % 3 == 0; R_ = .10 + .05 * g.random(); H_ = .16 + .09 * g.random(); p0 = A([-.02 * math.cos(t), -.02 * math.sin(t), .06]); p1 = A([.030 * math.cos(t), .030 * math.sin(t), top + .01]); e = A([R_ * math.cos(t), R_ * math.sin(t), top + H_]); m_ = (p1 + e) / 2 + A([-.02 * math.cos(t), -.02 * math.sin(t), .03]); pts = [p0, p1, m_, e] + ([e + A([.045 * math.cos(t), .045 * math.sin(t), -.012]), e + A([.062 * math.cos(t), .062 * math.sin(t), -.055])] if tired else [])
        c = path(s("st", k), pts, .002, 14); limb(b, c, np.linspace(.0024, .0016, 14), ATLAS, s("li", k), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.07, .15), sway=(0, .5), phase=k / n); d = nrm(c[-1] - c[-2]); m = kinds[k % 4]; npt = 5 if tired else 9; flower(b, c[-1], d, .032, npt, m, s("fl", k), .24, cup=-.25 if tired else .5, wide=.8)
        if not tired: flower(b, c[-1] + d * .004, d, .022, 7, m, s("f2", k), .28, cup=.9, wide=.85)
        for j in range(3): i = 5 + j * 2; o = nrm(A([math.cos(t + 2 * j + 1), math.sin(t + 2 * j + 1), -.35 if tired else .25])); leaves(b, c[i][None], o[None], Z[None], .055, .020, CELL["pale" if tired else "shrub"], LEAF4, .5 if tired else .2, o[None], .5, .15, .5, k / n, g.random(1))
    P = []                                                                                                                      # petals that have dropped
    for k in range(17): t, r_ = g.uniform(0, 6.28), .085 + .125 * g.random() ** .8; P.append((r_ * math.cos(t), r_ * math.sin(t)))
    P = A(P); rr = np.hypot(P[:, 0], P[:, 1]); z = np.where(rr < .150, .0045, .0018)
    for i, m in enumerate(("petal_cream", "petal_red", "petal_purple")): k = np.arange(len(P)) % 3 == i; t = g.uniform(0, 6.28, k.sum()); leaves(b, np.c_[P[k], z[k]], np.stack([np.cos(t), np.sin(t), 0 * t + .05], 1), np.tile(Z, (k.sum(), 1)), .026, .019, CELL[m], LEAF4, .10, np.tile(Z, (k.sum(), 1)), .5, .1, 0., 0., g.random(k.sum()))
    return res(b, [disc_hull(.066, 0, .20, 12)], pivot="on the table top, under the middle of the jug", view=dict(HV, **small(.20, 60, .82, .30, az=-114)), close=dict(at=(.02, -.03, .09), dist=.55, az=-114, pitch=28), notes="Cream jug with garden flowers a few days old: a third of them hang their heads, petals lie on the small cloth and on the table. 0.45 m high. Collision only for the jug.")

# ---------------------------------------------------------------- 2318 picture ledge
@lean(.7)
def ledge_pictures(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = .92, .105; beam(b, (-W / 2, -D / 2, -.010), (W / 2, -D / 2, -.010), D, .020, WHITE, s("lg"), **CK); beam(b, (-W / 2, -D + .006, .008), (W / 2, -D + .006, .008), .012, .016, WHITE, s("lp"), **CK); beam(b, (-W / 2, -.008, -.045), (W / 2, -.008, -.045), .015, .050, WHITE, s("lb"), **CK); [slab(b, [(0, -.020), (-.078, -.020), (-.070, -.034), (-.030, -.052), (-.016, -.068), (0, -.068)], face((x + .009, 0, 0), (1, 0, 0)), .018, WHITE, s("br", x), r=.003) for x in (-.33, .33)]
    lean_ = lambda k: rot("x", -k); z0 = .0008
    frame_(b, (-.245, z0), .30, .225, -.074, FP2, OILED, s("a"), PAINTING, (.04, .10, .96, .90), lean_(.20)); frame_(b, (.085, z0), .165, .215, -.060, FP1, BRASS, s("b"), PICS, (.55, .52, .95, .98), lean_(.17)); frame_(b, (.275, z0), .135, .125, -.080, FP1, GREEN, s("c"), PICS, (.02, .08, .48, .42), lean_(.26) @ rot("z", -.10)); frame_(b, (.215, z0), .22, .26, -.030, FP2, WHITE, s("d"), PICS, (.55, .04, .95, .46), lean_(.08))
    def card(c, w, h, y, crop, sd, M): q = PBuf(); e = .004; picture(q, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], 0., PAPER, (.1, .1, .4, .3), sd, .0008); picture(q, [(-w / 2 + e, e), (w / 2 - e, e), (w / 2 - e, h - e), (-w / 2 + e, h - e)], -.0010, PICS, crop, sd + 1, .0005); b.merge(q.xform(M, A([c[0], y, c[1]])))
    card((-.345, .175), .115, .080, -.0585, (.02, .54, .48, .96), s("p0"), lean_(.20) @ rot("y", -.10)); card((-.165, .185), .080, .110, -.0545, (.58, .54, .92, .96), s("p1"), lean_(.20) @ rot("y", .14)); card((-.015, .0012), .105, .075, -.086, (.02, .08, .48, .42), s("p2"), lean_(.34) @ rot("y", .02))
    q = PBuf(); a = np.linspace(0, 5.2 * np.pi, 120); r_ = .0165 * np.exp(-a / 9.0); tube(q, np.stack([r_ * np.cos(a), r_ * np.sin(a), .0135 + .026 * (1 - np.exp(-a / 7.0))], 1), .0125 * np.exp(-a / 8.0), CREAM, 9, s("sh")); lo = min(float(v[:, 2].min()) for v in q.V); b.merge(q.xform(rot("z", .6), A([.40, -.064, z0 - lo])))
    rnd(b, [(0, 0), (.017, 0), (.023, .010), (.025, .030), (.014, .058), (.011, .070), (.014, .080), (.0125, .080), (.0095, .070), (0, .066)], (-.425, -.060, z0), GREENGLZ, s("vs"), 26); [tube(b, path(s("tw", k), [(-.425, -.060, .060), (-.425 + dx * .4, -.060 + dy * .4, .15), (-.425 + dx, -.060 + dy, h_)], .004, 9), np.linspace(.0016, .0010, 9), ATLAS, 4, s("t", k)) for k, (dx, dy, h_) in enumerate(((-.03, -.01, .21), (.012, .008, .235)))]
    return res(b, [box_hull(-W / 2, W / 2, -D, 0, -.07, .016)], pivot="wall plane at the upper side of the ledge, which faces -Y (Unreal: +Y); hang it at 1.35 m", view=dict(HV, **hung(.10, 54, .90, .10, az=-102)), close=dict(at=(-.10, -.06, .12), dist=.72, az=-104, pitch=8), notes="Narrow shelf with four pictures that lean against the wall, three postcards, two of them tucked into a frame, a shell and a small vase. 0.92 x 0.11 m. The pictures were painted for this project.")

# ---------------------------------------------------------------- 2319 overloaded hooks
@lean(.55)
def loaded_hooks(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W = 1.52; slab(b, [(-W / 2, -.055), (W / 2, -.055), (W / 2, .055), (-W / 2, .055)], (A([0, -.022, 0]), XZY), .022, OILED, s("bd"), r=.007); xs = np.linspace(-.63, .63, 6); [bolt(b, (x, -.022, .0), (0, -1, 0), .007, s("sc", x)) for x in (-.72, .72)]
    for i, x in enumerate(xs): plate(b, [A([x + u, -.0225, v]) for u, v in ((-.012, -.040), (.012, -.040), (.015, 0), (.010, .044), (-.010, .044), (-.015, 0))], -Y, .004, IRON, s("hp", i)); tube(b, path(s("hu", i), [(x, -.026, .012), (x, -.060, .016), (x, -.090, .032), (x, -.104, .062)], 0, 16), np.linspace(.0062, .0046, 16), IRON, 9, s("hv", i)); blob(b, (x, -.104, .067), (.0090,) * 3, IRON, s("hb", i), 2, 0); tube(b, path(s("hl", i), [(x, -.026, -.020), (x, -.052, -.030), (x, -.066, -.020), (x, -.068, -.004)], 0, 14), np.linspace(.0056, .0042, 14), IRON, 9, s("hw", i)); blob(b, (x, -.068, .0005), (.0070,) * 3, IRON, s("hc", i), 2, 0)
    coat(b, (xs[0], -.082, .022), .46, .98, s("c0"), WAXED, .17, .62, True, -.024); coat(b, (xs[1] + .02, -.100, .020), .42, .84, s("c1"), WOOL, .15, .60, True, -.024); coat(b, (xs[3] - .01, -.082, .022), .31, .52, s("c2"), CLAYL, .11, .62, True, -.024); q = PBuf(); over(q, -.045, .045, 0., 0., .62, .46, KSAGE, s("sf"), .012, .006, amp=.010, folds=1.3, nx=15); b.merge(q.xform(rot("z", .35), A([xs[2], -.080, .024])))
    x = xs[5]; th = np.linspace(0, 2 * np.pi, 49); rows = []                                                                     # shopping bag
    for z, hw, d in ((.17, .15, .026), (.185, .155, .032), (.28, .165, .060), (.40, .170, .072), (.47, .160, .062), (.505, .135, .034), (.512, .08, .006)): rows.append([(x + hw * math.cos(t), -.024 - d - .006 + d * math.sin(t) * (1 + .12 * math.sin(6 * t + z * 9)), -z) for t in th])
    G = np.stack(rows, 1)[::-1]; sheet(b, G, STRIPE, s("bg"), .0036); tube(b, G[:-1, 0], .0048, STRIPE, 6, s("bh"), closed=True); [tube(b, path(s("bs", sg), [(x + sg * .085, -.082, -.178), (x + sg * .060, -.080, -.08), (x + sg * .012, -.070, -.006), (x, -.068, -.012 + .009)], .001, 14), .0052, LEATHER, 7, s("bt", sg)) for sg in (-1, 1)]
    c = A([xs[4] + .030, -.090, .012]); tip = c + A([.012, .014, -.80]); hd = c + A([0, 0, -.030]); ax = unit(tip - hd); B = basis(ax); L_ = float(np.linalg.norm(tip - hd)); rod(b, hd + ax * .02, tip, .0052, OILED, s("us"), 10); th = np.arange(65) * 2 * np.pi / 64; G = A([[hd + ax * k * L_ + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * r_ * (1 + .28 * math.sin(8 * t + 2 * k)) for k, r_ in ((.13, .013), (.20, .024), (.40, .030), (.70, .027), (.90, .014), (.955, .008))] for t in th]); n_ = np.cross(G[1, 2] - G[0, 2], G[0, 3] - G[0, 2]); sheet(b, G if n_ @ (G[0, 2] - hd - ax * .4 * L_) > 0 else G[::-1], SLATEL, s("um"), .0022)      # rolled umbrella hung by its crook
    tube(b, [hd + ax * .035] + [hd + A([-.030 * (1 - math.cos(t)), 0, .030 * math.sin(t) + .012]) for t in np.linspace(0, np.pi * 1.1, 13)], .0085, OILED, 10, s("uc")); girdle_ = [hd + ax * .42 * L_ + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * .040 for t in np.arange(20) * np.pi / 10]; tube(b, girdle_, .0028, LEATHER, 6, s("ub"), closed=True); rod(b, tip - ax * .045, tip + ax * .02, .0060, BRASS, s("ut"), 10)
    flat_cap(b, (xs[2] + .010, -.122, -.012), .088, s("cp"), SLATEL)
    return res(b, [box_hull(-.86, .32, -.17, 0, -.95, .06)], pivot="wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.65 m", view=dict(HV, **hung(-.42, 48, .90, .10, az=-108)), close=dict(at=(.15, -.10, -.12), dist=1.1, az=-108, pitch=6), notes="Hook board of a family that has just come in: two coats, a child's jacket, a scarf, a cap, a rolled umbrella and a striped bag on six iron hooks. Board 1.52 m wide, clothes down to 1.0 m below it. One mesh.")

# ---------------------------------------------------------------- 2320 overfull hamper
@lean(.5)
def full_hamper(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); a, k, H = .285, .70, .56; prof = lambda t: a * (.84 + .16 * A(t, float)); oval_weave(b, prof, H, 30, s("we"), k, .0080, WILLOW, 0.); prism(b, [(a * .83 * math.cos(t), a * .83 * k * math.sin(t)) for t in np.arange(32) * np.pi / 16], (A([0, 0, .026]), X3), .014, WILLOW, s("bt")); a1 = float(prof([1.])[0])
    for sg in (-1, 1): twist_handle(b, [(sg * (a1 - .006), -.060, H - .09), (sg * (a1 + .045), -.050, H - .065), (sg * (a1 + .055), 0, H - .050), (sg * (a1 + .045), .050, H - .065), (sg * (a1 - .006), .060, H - .09)], s("hd", sg), .0065, .0065)
    rumple(b, (0, 0, H - .06), a1 * .90, a1 * k * .88, .17, s("r0"), GREYL, 52, .004, .9, .2, .5); rumple(b, (-.09, -.02, H + .045), .17, .13, .11, s("r1"), CHECK, 40, .005, 1.1, 1.0, .5); rumple(b, (.11, .02, H + .035), .15, .12, .10, s("r2"), SAGEL, 40, .004, 1.1, 2.0, .5)
    def spill(x, w, L, m, sd, z0): """Piece that hangs out over the rim."""; y1 = -a1 * k * math.sqrt(max(0., 1 - (x / a1) ** 2)); P = [(y1 + .10, z0 + .030), (y1 + .05, z0 + .036), (y1 + .010, z0 + .026), (y1 - .016, z0 + .006), (y1 - .024, z0 - .03)] + [(y1 - .026 - .004 * math.sin(q * 5), z0 - .03 - q * L) for q in np.linspace(.1, 1, 10)]; P = A(P); G = A([[(x + (u - .5) * w * (1 + .10 * j / 14), P[j, 0] - .009 * (1 + math.sin(u * 13 + j * .15)) * min(1, j / 5), P[j, 1] + .006 * math.sin(u * 9) * (j > 12)) for j in range(len(P))] for u in np.linspace(0, 1, 23)]); sheet(b, G, m, sd, .0036)
    spill(-.13, .16, .30, STRIPE, s("s0"), H + .012); spill(.09, .11, .19, OCHL, s("s1"), H + .012); spill(.205, .085, .27, KNIT, s("sk"), H + .014)
    q = PBuf(); al, kl = a1 + .020, k; E = np.arange(40) * np.pi / 20
    for j in range(13): r_ = .10 + .90 * (j + 1) / 13; R_ = r_ * al; t = np.arange(80) * np.pi / 40; tube(q, np.stack([R_ * np.cos(t), R_ * kl * np.sin(t), .010 + .012 * (1 - r_ ** 2) + .0040 * (1 if j % 2 else -1) * np.cos(10 * t)], 1), .0085, WILLOW, 5, s("lw", j), closed=True)
    for t in np.arange(20) * np.pi / 10: tube(q, [(r_ * al * math.cos(t), r_ * al * kl * math.sin(t), .010 + .012 * (1 - r_ ** 2)) for r_ in np.linspace(.04, 1., 7)], .0052, WILLOW, 5, s("ls", t))
    tube(q, np.stack([al * np.cos(E), al * kl * np.sin(E), 0 * E + .004], 1), .0115, WILLOW, 7, s("lr"), closed=True); twist_handle(q, [(-.05, 0, .022), (-.030, 0, .046), (.030, 0, .046), (.05, 0, .022)], s("lh"), .0052, .0052); M = rot("z", -.30) @ rot("y", -1.27) @ rot("z", np.pi / 2); q.xform(M); lo = min(float(v[:, 2].min()) for v in q.V); T0 = A([a1 + .150, -.035, -lo]); b.merge(q.xform(t=T0))
    q = PBuf(); rumple(q, (0, 0, 0), .10, .07, .045, s("fl"), SPRIG, 28, .0032, 1.6, .4, .5); b.merge(q.xform(t=(-.30, -.27, 0)))
    return res(b, [disc_hull(a, 0, H, 14)], pivot="centre of the basket at floor level; the lid leans on its +X side", view=dict(HV, eye=1.1, fill=.82, az=-112), close=dict(at=(0, -.12, .56), dist=.85, az=-112, pitch=20), notes="Oval willow basket on washing day: heaped higher than its rim, a shirt, a towel and a stocking hanging out, a piece dropped on the floor, the lid leaning beside it. 0.57 x 0.40 m, 0.56 m high, about 0.70 m with the washing. The hull is round and covers the basket only.")
