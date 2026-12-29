"""White freight aeroplane with a nose wheel: body, one-piece wing with struts, propeller, and the view from the pilot's seat.

The nose points to +X, +Y is the left side, z = 0 is the ground. No letters, figures or signs anywhere."""
from af_base import *
from af_base import osweep as sweep          # elliptic or square section along a line: (b, P, U, V, w, h, mat, seed, n, power)
CAT = "Vehicles and travel"
def tex_rubber(out, n=512):
    """Old tyre rubber: dark grey, dusty, finely crazed (same as in Batch_071)."""
    lo, mid, fine = fbm(n, 3, 6, 4, 7111), fbm(n, 16, 50, 4, 7112), fbm(n, 90, 90, 3, 7113); finish(out, "TyreRubber", .5, ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, (.028, .027, .026)), (.5, (.050, .048, .045)), (1, (.105, .100, .090))]), mid * .3 + fine * .3, .80 + .08 * mid, ao_px=(2, 5))
RUB = register_material("M_BM_TyreRubber", .5, tex_rubber); IK = dict(r=.003, step=.05, amp=.0004, chips=0., grime=.35)
def af(n=15, t=.14, m=.04, x0=.0015, x1=1.):
    """Wing section as a ring: upper side from the trailing edge forward, lower side back again. Returns (share of the chord, height)."""
    c = x0 + (x1 - x0) * (1 - np.cos(np.linspace(0, np.pi, n))) / 2; y = 5 * t * (.2969 * np.sqrt(c) - .1260 * c - .3516 * c ** 2 + .2843 * c ** 3 - .1015 * c ** 4); p = .4; k = np.where(c < p, m / p ** 2 * (2 * p * c - c * c), m / (1 - p) ** 2 * (1 - 2 * p + 2 * p * c - c * c)); return np.r_[c[::-1], c], np.r_[(k + y)[::-1], k - y]
def loft(b, S, mat, seed, grime=.25):
    """Closed body through rings of equal point count, with end caps; always outward."""
    S = np.asarray(S, float); m, n = S.shape[:2]; P = S.reshape(-1, 3); I = np.arange(m * n).reshape(m, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4); c = np.concatenate([np.zeros((m, 1)), np.cumsum(np.linalg.norm(np.roll(S, -1, 1) - S, axis=-1), 1)], 1); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S.mean(1), axis=0), axis=1))][:, None] * np.ones((1, n + 1)); G = np.stack([l, c], -1); T = TILE_M[mat]; o = np.random.default_rng(seed).random(2); U = np.stack([G[:-1, :-1], G[1:, :-1], G[1:, 1:], G[:-1, 1:]], 2).reshape(-1, 4, 2) / T + o; Fc, Uc = [], []
    for e in (0, m - 1):
        r = I[e]; k = np.arange(n // 2 - 1); q = np.stack([r[k], r[k + 1], r[n - 2 - k], r[n - 1 - k]], 1); q = q if e == 0 else q[:, ::-1]; nn = np.abs(np.cross(S[e, n // 4] - S[e, 0], S[e, -1 - n // 4] - S[e, 0])); ax = [i for i in range(3) if i != int(nn.argmax())]; Fc.append(q); Uc.append(P[q][..., ax] / T + o)
    F = np.vstack([F, *Fc]); U = np.concatenate([U, *Uc]); a, d = P[F[:, 0]], P[F[:, 2]]; vol = (np.einsum("ij,ij->i", a, np.cross(P[F[:, 1]], d)) + np.einsum("ij,ij->i", a, np.cross(d, P[F[:, 3]]))).sum()
    if vol < 0: F, U = F[:, ::-1], U[:, ::-1]
    return b.add(P, F, U, vcol(P, seed, grime), mat)
def skin(b, G, mat, seed, t=.010, out=None):
    """Sheet around the grid G whose front looks away from the point `out` inside the body."""
    G = np.asarray(G, float); i, j = G.shape[0] // 2, G.shape[1] // 2; i, j = max(i, 1), max(j, 1); n = np.cross(G[i, j - 1] - G[i - 1, j - 1], G[i - 1, j] - G[i - 1, j - 1]); c = G[i, j] - (V(G[i, j][0], 0, 1.45) if out is None else V(*out)); return slab_grid(b, G if n @ c > 0 else G[:, ::-1], t, mat, seed, grime=.28)
def wheel_(b, c, R, w, seed):
    """Balloon tyre on a pressed disc wheel, axle along Y."""
    r = R - w / 2; a = np.linspace(-2.45, 2.45, 15); lathe(b, [(r + w / 2 * math.cos(x), w / 2 * math.sin(x)) for x in a], c, Y, 34, RUB, seed, grime=.6); rr = r + w / 2 * math.cos(2.45); lathe(b, [(0, -w * .24), (.030, -w * .24), (rr * .55, -w * .10), (rr * .90, -w * .30), (rr + .006, -w * .34), (rr + .006, w * .34), (rr * .90, w * .30), (rr * .55, w * .10), (.030, w * .24), (0, w * .24)], c, Y, 26, GIRON, seed + 1)
    lathe(b, [(0, -w * .55), (.034, -w * .55), (.040, -w * .50), (.040, w * .50), (.034, w * .55), (0, w * .55)], c, Y, 16, BRASS, seed + 2)
    for q in np.arange(5) * 2 * np.pi / 5:
        for s in (-1, 1): bolt(b, A(c) + V(math.cos(q) * rr * .30, s * w * .185, math.sin(q) * rr * .30), Y * s, .009, 5)
def instrument(b, y, z, x, R, seed, hand=2.0, ticks=11, span=(-2.3, 2.3), rim=.012, horizon=False):
    """Round dark dial in a brass rim, light strokes and hand, no figures. Looks to -X."""
    c = V(x, y, z); lathe(b, [(R, -.014), (R + rim, -.014), (R + rim, .008), (R + rim * .55, .016), (R - rim * .20, .010), (R - rim * .20, -.002)], c, -X, 40, BRASS, seed, grime=.55); d = lambda a: V(0, -math.sin(a), math.cos(a)); lathe(b, [(0, -.006), (R, -.006), (R, 0), (0, 0)], c, -X, 40, STOVE, seed + 1, grime=.3)
    if horizon:
        for s, m in ((1, BLUE), (-1, OILED)): a = np.linspace(0, np.pi, 19); P = [(R * .93 * math.cos(q), s * R * .93 * math.sin(q)) for q in a]; P = P if s > 0 else P[::-1]; prism(b, P, (c - X * .0045, np.stack([-Y, Z, -X], 1)), .003, m, seed + 3)
        beam(b, c - X * .006 - Y * R * .93, c - X * .006 + Y * R * .93, .003, .0035, PLASTER, 5, up=X, **IK); [beam(b, c - X * .012 + p, c - X * .012 + q, .004, w, BRASS, 6, up=X, **IK) for p, q, w in ((Y * -R * .52, Y * R * .52, R * .055), (Z * -R * .30, Z * R * .72, R * .050))]; lathe(b, [(0, 0), (R * .11, 0), (R * .08, .006), (0, .007)], c - X * .010, -X, 14, BRASS, 7)
        for a in (-1.05, -.7, -.35, 0, .35, .7, 1.05): beam(b, c - X * .006 + d(a) * R * .76, c - X * .006 + d(a) * R * .90, .0025, R * .03, PLASTER, 5, up=X, **IK)
        return b
    for i, a in enumerate(np.linspace(*span, ticks)): k = i % 2 == 0; beam(b, c - X * .0015 + d(a) * R * (.70 if k else .78), c - X * .0015 + d(a) * R * .89, .002, R * (.040 if k else .022), PLASTER, 5, up=X, **IK)
    e = c - X * .006; prism(b, [(-R * .055, -R * .20), (R * .055, -R * .20), (R * .030, R * .55), (0, R * .72), (-R * .030, R * .55)], (e, np.stack([-(Y * math.cos(hand) + Z * math.sin(hand)), d(hand), -X], 1)), .002, WAX, seed); lathe(b, [(0, -.002), (R * .10, -.002), (R * .10, .004), (0, .006)], e, -X, 14, BRASS, 6); return b
AIRW = tint_instance(WHITE, "AirframeWhite", (1.18, 1.22, 1.33), False)
# ---------------------------------------------------------------- lines of the aeroplane, metres
XN, XW, XF, XR, XT, ZN, ZR = 2.50, 1.46, .80, -1.62, -5.30, 1.26, 2.20        # nose plate, foot of the windscreen, front of the roof, back of the cabin, tail post, propeller axis, roof
WLE, WCH, WZ, WL = .92, 1.62, 2.34, 5.70                                      # wing: leading edge, chord, chord line, half span
def curve(*c): P = spline(A(c, float), 240); i = np.argsort(P[:, 0]); return lambda x: np.interp(x, P[i, 0], P[i, 1])
wid = curve((2.50, .330), (2.25, .425), (1.80, .500), (1.46, .545), (.80, .590), (-.60, .595), (-1.62, .535), (-3.0, .315), (-4.3, .155), (-5.30, .045))
zlo = curve((2.50, .960), (2.25, .860), (1.80, .775), (1.2, .720), (.2, .705), (-.9, .730), (-2.0, .880), (-3.6, 1.150), (-5.30, 1.420))
zup = curve((-1.62, 2.175), (-2.3, 1.985), (-3.4, 1.830), (-5.30, 1.745)); zde = curve((2.50, 1.500), (2.25, 1.590), (1.9, 1.655), (1.46, 1.720)); zsi = curve((2.50, 1.235), (1.9, 1.400), (1.46, 1.500), (.8, 1.530), (-1.62, 1.530), (-3., 1.545), (-5.30, 1.580))
ex = lambda x: np.interp(x, [-5.30, -3., -1.62, 1.4, 2.50], [2.1, 2.6, 3.6, 3.5, 2.3])
def low(x, q, s=1, o=0.):
    """Side and belly of the body: q = 0 keel .. 1 window sill."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float)); f = np.clip(q, 0, 1) * np.pi / 2; n = ex(x); z1 = zsi(x); return np.stack([x, s * (wid(x) + o) * np.sin(f) ** (2 / n), z1 - (z1 - zlo(x) + o) * np.clip(np.cos(f), 0, 1) ** (2 / n)], -1)
def top(x, q, s=1, o=0.):
    """Upper half of nose and tail: q = 0 sill .. 1 ridge."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float)); f = np.clip(q, 0, 1) * np.pi / 2; n = np.where(x > 0, 2.35, ex(x) * .9); zt = np.where(x > 0, zde(x), zup(x)); z1 = zsi(x); return np.stack([x, s * (wid(x) + o) * np.clip(np.cos(f), 0, 1) ** (2 / n), z1 + (zt + o - z1) * np.sin(f) ** (2 / n)], -1)
def side_y(x, z): return wid(x) - .050 * np.clip((z - zsi(x)) / .66, 0, 1)
def fair(b, S_, mat, seed, **k): return loft(b, S_, mat, seed, **k)
def plane_body(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); qs = np.linspace(-1, 1, 27)
    def lo(x0, x1, n, mat, nm, o=0., t=.008): X_ = np.linspace(x0, x1, n); return skin(b, np.stack([low(X_, np.full(n, abs(v)), 1 if v >= 0 else -1, o) for v in qs], 1), mat, K(nm), t)
    def up(x0, x1, n, mat, nm, o=0., t=.008): X_ = np.linspace(x0, x1, n); return skin(b, np.stack([top(X_, np.full(n, 1 - abs(v)), 1 if v >= 0 else -1, o) for v in np.linspace(-1, 1, 21)], 1), mat, K(nm), t)
    cuts = [XN, 1.98, XW, .52, -.60, XR]
    for i, (a, c) in enumerate(zip(cuts[:-1], cuts[1:])): lo(a - .002, c + .002, 9, AIRW, f"l{i}", .0015 * (i % 2))
    for i, (a, c) in enumerate(((XN, 1.98), (1.98, XW))): up(a - .002, c + .002, 7, AIRW, f"u{i}", .0015 * (i % 2))
    tail = [XR, -2.5, -3.4, -4.4, XT]
    for i, (a, c) in enumerate(zip(tail[:-1], tail[1:])): lo(a - .002, c + .002, 8, AIRW, f"tl{i}", .0015 * (i % 2)); up(a - .002, c + .002, 8, AIRW, f"tu{i}", .0015 * (i % 2))
    C0 = lambda x: V(x, 0, float((zlo(x) + zsi(x)) / 2) + .15)
    def rowq(x, fn, q0, q1, n, o=.004): P = A([fn(x, v, s, o) for v in np.linspace(q0, q1, n) for s in (-1, 1)]); rivets(b, P, nrm_rows((P - C0(x)) * [0, 1, 1]), .0042, K("rv", x, q0), AIRW)
    for x in [XN - .03, *[c + d for c in cuts[1:-1] for d in (-.022, .022)], XR + .022, *[c + d for c in tail[1:-1] for d in (-.022, .022)]]: rowq(x, low, .10, .98, 22); (x < XR or x > XW) and rowq(x, top, .06, .94, 13)
    for s in (-1, 1):                                                                     # rivet lines along the body and a slate-blue line under the windows
        for q in (.42, .70): X_ = np.arange(-5.0, 2.36, .075); P = low(X_, np.full(len(X_), q), s, .004); rivets(b, P, nrm_rows((P - np.stack([X_, 0 * X_, zlo(X_) * .5 + zsi(X_) * .5], 1)) * [0, 1, 1]), .0036, K("rl", q, s), AIRW)
        X_ = np.linspace(2.44, -5.0, 34); k = np.interp(X_, [-5., -1.6, 2.44], [.30, 1., .55]); skin(b, np.stack([low(X_, .862 + (v - .862) * k, s, .0050) for v in (.815, .862, .905)], 1), BLUE, K("ln", s), .003); skin(b, np.stack([low(X_, .772 + (v - .772) * k, s, .0050) for v in (.762, .782)], 1), BLUE, K("lm", s), .003)
    # nose: rounded face with two openings, exhaust, cowl clips
    n = 5; k = np.linspace(0, 1, n); R0 = [np.vstack([low(XN, np.linspace(0, 1, 13), 1)[:-1], top(XN, np.linspace(0, 1, 11), 1)[:-1], top(XN, np.linspace(1, 0, 11), -1)[:-1], low(XN, np.linspace(1, 0, 13), -1)[:-1]])]; cc = V(0, 0, ZN); G = []
    for t in k: a = t * math.pi / 2; r = R0[0]; sc = 1 - .115 * (1 - math.cos(a)); G.append(np.c_[np.full(len(r), XN + .075 * math.sin(a)), r[:, 1] * sc, ZN + (r[:, 2] - ZN) * sc])
    loft(b, [G[0] - [.004, 0, 0], *G], AIRW, K("no")); xf = XN + .076
    for s in (-1, 1): a = np.linspace(0, 2 * math.pi, 28, endpoint=False); P = [(-s * .185 + .098 * np.sign(math.cos(q)) * abs(math.cos(q)) ** .7, ZN + .012 + .056 * np.sign(math.sin(q)) * abs(math.sin(q)) ** .7) for q in a]; prism(b, P, (V(xf + .001, 0, 0), np.stack([Y, Z, X], 1)), .002, STOVE, K("in", s)); tube(b, [(xf + .001, y, z) for y, z in P], .008, AIRW, 7, K("ir", s), closed=True)
    prism(b, [(-.115, .985), (.115, .985), (.095, 1.085), (-.095, 1.085)], (V(xf + .001, 0, 0), np.stack([Y, Z, X], 1)), .002, STOVE, K("ib")); lathe(b, [(0, 0), (.115, 0), (.115, .030), (.100, .036), (0, .036)], (xf - .004, 0, ZN), X, 30, STEELW, K("sp"))
    for s in (-1, 1): p = low(1.92, .30, s); tube(b, spline(A([p + V(.06, -s * .03, .06), p + V(.0, s * .012, -.05), p + V(-.10, s * .02, -.10), p + V(-.26, s * .02, -.115)]), 12), .026, BROWNCOP, 12, K("ex", s)); [lobox(b, (.050, .018, .008), top(x, .10, s, .006), I3, STEELW, K("cl", x, s), .0003, .4) for x in (2.30, 2.08, 1.74)]
    # cabin: posts, rails, panes, doors
    for s in (-1, 1):
        P = lambda x, z, o=0.: V(x, s * (float(side_y(x, z)) + o), z)
        for x, w in ((XF - .02, .070), (-.28, .055), (-1.00, .055), (XR + .03, .085)): beam(b, P(x, float(zsi(x)) - .02), P(x, ZR), .030, w, AIRW, K("po", x, s), up=X, **IK)
        for z, h in ((None, .050), (ZR - .02, .080)): X_ = np.linspace(XW if z is None else XF, XR + .01, 13); zz = zsi(X_) + .004 if z is None else 0 * X_ + z; Q = np.stack([X_, s * np.array([float(side_y(x, q)) for x, q in zip(X_, zz)]), zz], 1); sweep(b, Q, Z, Y, h, .036, AIRW, K("ra", h, s), 8, 7.)
        for x0, x1 in ((XF - .055, -.252), (-.308, -.972), (-1.028, XR + .075)): skin(b, [[P(x, z) for z in (float(zsi(x)) + .020, ZR - .055)] for x in (x0, x1)], PANE, K("pa", x0, s), .005)
        lowz = lambda x, z, o: (lambda L: V(x, s * float(np.interp(z, L[:, 2], L[:, 1])), z))(low(x, np.linspace(0, 1, 120), 1, o))
        for x0, x1, nm in ((XF - .07, -.24, "f"), (-.32, -1.52, "r")):                       # front door, wide freight door behind it
            if nm == "r" and s < 0: continue
            X_ = np.linspace(x0, x1, 7); zq = np.linspace(.90, 1.505, 8); skin(b, [[lowz(x, min(z, float(zsi(x)) - .012), .0075) for z in zq] for x in X_], AIRW, K("do", s, nm), .008); E = [lowz(x, z, .013) for x, z in [(x0 + (x1 - x0) * i / 12, .912) for i in range(13)] + [(x1, .912 + .58 * i / 8) for i in range(1, 9)]]; tube(b, E, .0035, STOVE, 5, K("dg", s, nm))
            for z in (1.02, 1.40): rod(b, lowz(x0 + .012, z - .05, .018), lowz(x0 + .012, z + .05, .018), .009, STEELW, K("hi", z, s, nm), 8)
            h_ = lowz(x1 + .09, 1.36, .014); lathe(b, [(0, 0), (.024, 0), (.024, .006), (0, .008)], h_, Y * s, 16, STEELW, K("hb", s, nm)); beam(b, h_ + Y * s * .016 - X * .015, h_ + Y * s * .016 + X * .095, .010, .018, STEELW, K("hl", s, nm), up=Z, **IK)
        f = low(.42, .50, s); beam(b, f + V(.02, -s * .03, .03), f + V(-.16, s * .19, -.30), .020, .030, AIRW, K("s1", s), up=X, **IK); lobox(b, (.16, .12, .014), f + V(-.16, s * .20, -.30), I3, STEELW, K("s2", s), .0004, .6)
    pb = lambda v: top(XW, 1 - abs(v), 1 if v >= 0 else -1) + V(-.004, 0, .010); pt_ = lambda v: V(XF + .02, v * .545, ZR - .010 + .025 * (1 - v * v))          # raked screen of two panes with corner lights
    for a, c in ((-1, -.60), (-.60, 0), (0, .60), (.60, 1)): skin(b, [[pb(v) + (pt_(v) - pb(v)) * k for k in (.03, .35, .68, .97)] for v in np.linspace(a, c, 7)], PANE, K("ws", a), .005, out=(.2, 0, 1.4))
    for v in (-1, -.60, 0, .60, 1): d = unit(pt_(v) - pb(v)); beam(b, pb(v) - d * .02, pt_(v) + d * .02, .042 if abs(v) == 1 else .024, .028, AIRW, K("wp", v), up=X, **IK)
    for f in (pb, pt_): Q = A([f(v) for v in np.linspace(-1, 1, 25)]); sweep(b, Q, np.repeat(X[None], 25, 0), nrm_rows(np.cross(np.gradient(Q, axis=0), X)), .040, .022, AIRW, K("wr", f is pb), 8, 5.)
    X_ = np.linspace(XF + .02, XR, 9); skin(b, np.stack([np.stack([X_, v * A([float(side_y(x, ZR)) for x in X_]), ZR + .008 + .030 * (1 - v * v) + 0 * X_], 1) for v in np.linspace(-1, 1, 13)], 1), AIRW, K("rf"), .010)
    skin(b, np.stack([np.stack([np.linspace(XR + .03, XR - .03, 3), v * A([float(side_y(XR, ZR)), float(side_y(XR, ZR)) * .99, .43]), A([ZR + .012, ZR + .002, 2.170]) + .030 * (1 - v * v)], 1) for v in np.linspace(-1, 1, 13)], 1), AIRW, K("rb"), .010)
    # tail: swept fin with a fillet, rudder, tailplane, elevators
    c, h = af(11, .085, 0.); XM = XT - .012; c2, h2 = af(9, .16, 0.)
    fin = [(1.70, -3.70), (1.80, -4.02), (1.95, -4.28), (2.20, -4.46), (2.50, -4.60), (2.75, -4.72), (2.86, -4.80), (2.90, -4.92)]; tr = lambda z: -5.24 - .30 * (z - 1.7) / 1.2; loft(b, [np.stack([a - c * (a - tr(z)), h * .80 * min(a - tr(z), .9) * (1 if i < 6 else .8 if i < 7 else .45), 0 * c + z], 1) for i, (z, a) in enumerate(fin)], AIRW, K("fi"))
    rud = [(1.44, .34), (1.60, .46), (1.90, .47), (2.30, .43), (2.65, .37), (2.84, .28), (2.90, .14)]; loft(b, [np.stack([tr(max(z, 1.7)) - .012 - c2 * w, h2 * w * .55 * (1 if i < 5 else .6), 0 * c2 + z], 1) for i, (z, w) in enumerate(rud)], BLUE, K("ru")); [lobox(b, (.030, .050, .040), (tr(z) - .006, 0, z), I3, STEELW, K("rh", z), .0004, .5) for z in (1.80, 2.25, 2.66)]
    ty = np.r_[0., .35, .75, 1.15, 1.50, 1.66, 1.74]; tl = -4.36 - .16 * ty / 1.7 - .22 * np.clip((ty - 1.45) / .30, 0, 1) ** 2; te = -5.14; ze = 1.64
    for s in (-1, 1):
        loft(b, [np.stack([a - c * (a - te), 0 * c + s * y, ze + h * .80 * (1 if y < 1.6 else .75 if y < 1.7 else .4)], 1) for y, a in zip(ty, tl)], AIRW, K("tp", s)); ey = np.r_[.10, .16, .5, .95, 1.40, 1.64, 1.73]; ew = A([.36, .43, .44, .42, .37, .29, .15]); loft(b, [np.stack([te - .012 - c2 * w, 0 * c2 + s * y, ze + h2 * w * .55 * (1 if y < 1.6 else .6)], 1) for y, w in zip(ey, ew)], AIRW, K("el", s)); [lobox(b, (.030, .050, .036), (te - .006, s * y, ze), I3, STEELW, K("eh", y, s), .0004, .5) for y in (.40, 1.30)]
    tube(b, spline(A([(-4.95, 0, 1.36), (-5.06, 0, 1.22), (-5.22, 0, 1.17), (-5.36, 0, 1.21)]), 10), .013, STEELW, 8, K("sk"))
    # undercarriage: sprung legs, nose fork with a shock tube
    for s in (-1, 1):
        Q = spline(A([(-.52, s * .28, .735), (-.52, s * .60, .690), (-.54, s * .92, .500), (-.55, s * 1.10, .350), (-.55, s * 1.16, .300)]), 16); T_ = nrm_rows(np.gradient(Q, axis=0)); sweep(b, Q, X, np.cross(T_, X), np.linspace(.16, .085, 16), np.linspace(.036, .026, 16), AIRW, K("lg", s), 10, 2.4); rod(b, (-.55, s * 1.12, .295), (-.55, s * 1.34, .295), .022, STEELW, K("ax", s), 12); wheel_(b, (-.55, s * 1.255, .295), .295, .165, K("wh", s)); tube(b, spline(A([(-.55, s * 1.13, .33), (-.58, s * 1.0, .43), (-.58, s * .80, .575), (-.56, s * .55, .72)]), 10), .006, IRON, 6, K("br", s))
    xn = 2.02; ax = V(xn + .10, 0, .245); d = unit(V(-.10, 0, .60)); rod(b, ax + d * .34, V(xn - .02, 0, .92), .034, AIRW, K("n1"), 14); rod(b, ax + d * .27, ax + d * .44, .025, STEELW, K("n2"), 14); block(b, (.085, .185, .050), ax + d * .295, np.stack([np.cross(Y, d), Y, d], 1), AIRW, K("n3"), r=.010, step=.05, amp=.0005); [beam(b, ax + d * .30 + Y * s * .082, ax - d * .02 + Y * s * .082, .050, .016, AIRW, K("n4", s), up=Y, **IK) for s in (-1, 1)]; rod(b, ax - Y * .095, ax + Y * .095, .014, STEELW, K("n5"), 10); wheel_(b, ax, .245, .130, K("nw"))
    p = ax + d * .50; q = ax + d * .33; [(beam(b, p + V(.036, s * .012, 0), (p + q) / 2 + V(.105, s * .012, 0), .012, .018, STEELW, K("t1", s), up=Y, **IK), beam(b, (p + q) / 2 + V(.105, s * .012, 0), q + V(.040, s * .012, 0), .012, .018, STEELW, K("t2", s), up=Y, **IK)) for s in (-1, 1)]
    # wing seats, strut feet, inside: floor, seats, panel, freight
    for s in (-1, 1):
        for x in (.42, -.52): lobox(b, (.10, .040, .125), (x, s * .47, ZR + .062), I3, STEELW, K("wf", x, s), .0005, .5)
        lobox(b, (.16, .050, .080), FOOT * [1, s, 1] + V(0, -s * .030, .0), I3, STEELW, K("sf", s), .0005, .5)
    for x in (1.10, .44, -.22, -.90):                                                        # cross bars from skin to skin that carry the floor
        L_ = low(x, np.linspace(0, 1, 120), 1, 0.); y = float(np.interp(.838, L_[:, 2], L_[:, 1])); beam(b, (x, -y + .002, .838), (x, y - .002, .838), .030, .024, AIRW, K("cb", x), up=Z, **IK)
    beam(b, (1.36, 0, .860), (-1.30, 0, .860), .72, .024, OILED, K("fl"), r=.003, step=.3, amp=.0006, grime=.5); beam(b, (XR + .03, 0, 1.535), (XR + .03, 0, .87), .94, .012, OILED, K("bh"), up=X, r=.003, step=.2, amp=.0006, grime=.5)
    for s in (-1, 1): y = s * .265; pillow_body(b, (.40, y, 1.18), .46, .43, .12, K("se", s), LEATHER); block(b, (.10, .42, .60), (.150, y, 1.45), rot("y", -.16), LEATHER, K("sb", s), r=.035, step=.05, amp=.003, grime=.4); [rod(b, (x, y + e * .17, .865), (x, y + e * .17, 1.165), .013, IRON, K("sl", s, x, e), 7) for x in (.24, .58) for e in (-1, 1)]; w0 = V(1.02, y, 1.45); ring(b, w0, .13, .012, unit(V(-.94, 0, .34)), LEATHER, K("wl", s), 26, 8); rod(b, w0 - V(.0, 0, 0), w0 + V(.25, 0, -.02), .012, STEELW, K("wc", s), 9); lobox(b, (.012, .24, .022), w0, np.stack([unit(V(-.94, 0, .34)), Y, np.cross(unit(V(-.94, 0, .34)), Y)], 1), STEELW, K("wx", s), .0004, .5)
    block(b, (.020, 1.10, .29), (1.27, 0, 1.53), I3, STOVE, K("dp"), r=.006, step=.12); fcrate(b, V(-.72, .20, .875), .64, .44, .40, .05, K("c1")); fcrate(b, V(-.74, -.27, .875), .52, .38, .34, -.05, K("c2")); fcrate(b, V(-.76, .17, 1.28), .50, .36, .24, -.10, K("c3")); b.paint(lambda V_, C: np.c_[C[:, :2], np.clip(C[:, 2] + .30 * sstep(1.15, .70, V_[:, 2]), 0, 1), C[:, 3]])
    H = [box_hull(XW, XN + .11, -.46, .46, .78, 1.66), box_hull(XR, XW, -.59, .59, .71, 1.53), [(x, y, z) for x, w, z in ((XW - .05, .52, 1.55), (XF, .54, 2.22), (XR, .53, 2.22), (XR, .55, 1.50), (XW - .05, .52, 1.52)) for y in (-w, w)], [tuple(p) for x in (XR, -3.2) for s in (-1, 1) for p in (*low(x, A([.15, .6, 1.]), s), *top(x, A([.6, 1.]), s))], [tuple(p) for x in (-3.2, XT) for s in (-1, 1) for p in (*low(x, A([.2, .7, 1.]), s), *top(x, A([.6, 1.]), s))], box_hull(-5.60, -4.35, -1.75, 1.75, 1.60, 1.69), [(x, y, z) for y in (-.05, .05) for x, z in ((-4.0, 1.75), (-4.9, 2.92), (-5.75, 2.92), (-5.75, 1.45))]] + [box_hull(-.87, -.23, *sorted((s * 1.16, s * 1.35)), 0, .60) for s in (-1, 1)] + [box_hull(-.63, -.44, *sorted((s * .5, s * 1.2)), .30, .75) for s in (-1, 1)] + [box_hull(1.86, 2.38, -.10, .10, 0, .92)]
    return res(b, H, pivot="on the ground on the centre line under the wing; the nose points to +X", view=dict(az=-40, eye=1.65, fill=.80), close=dict(at=(1.3, -.5, 1.45), dist=3.2, pitch=9, az=-38), notes="Freight aeroplane of riveted white sheet, standing level on a nose wheel, 8.2 m long, 2.9 m high. Put MailPlane_Wing and MailPlane_Propeller on their connection points. No signs on it.", connections=[("wing", (WLE - .5, 0, WZ), (0, 0, 1)), ("propeller", (XN + .108, 0, ZN), (1, 0, 0))])
FOOT = V(.02, .615, .985)                                                                # foot of the wing strut on the body
def plane_wing(seed):
    """Wing in one piece over the cabin roof, with two struts, flaps and ailerons."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); O = V(WLE - .5, 0, WZ); f1, p1 = af(19, .13, .035), af(17, .13, .035, x1=.745); c, h = f1; dih = lambda y: .018 * abs(y)
    ch = lambda y: np.interp(abs(y), [0, 2.95, 5.2], [WCH, WCH, 1.18]) * (math.sqrt(max(1 - np.clip((abs(y) - 5.35) / (WL + .010 - 5.35), 0, 1) ** 2.2, 0)) if abs(y) > 5.35 else 1.); le = lambda y: WLE - np.interp(abs(y), [0, 2.95, 5.2, WL], [0, 0, .12, .12]) - (np.interp(abs(y), [0, 2.95, 5.2], [WCH, WCH, 1.18]) - ch(y)) * .42
    def sec(y, cc, hh, o=0.): w = max(ch(y), .06); t = 1 - .35 * np.clip((abs(y) - 5.35) / .35, 0, 1); return np.stack([le(y) - cc * w - O[0], 0 * cc + y, dih(y) + hh * w * t + o * np.sign(hh)], 1)
    loft(b, [sec(y, *f1) for y in np.linspace(-.62, .62, 5)], AIRW, K("m"))
    for s in (-1, 1):
        for i, (a, e, (cc, hh)) in enumerate(((.62, 1.75, p1), (1.75, 2.95, p1), (2.95, 4.1, p1), (4.1, 5.20, p1), (5.20, None, f1))):
            Y_ = np.linspace(a + .0015, e - .0015, 4) if e else A([5.2015, 5.35, 5.45, 5.53, 5.60, 5.645, 5.675, 5.695]); loft(b, [sec(s * y, cc, hh, .0008 * (i % 2)) for y in Y_], AIRW, K("s", s, i))
        z0, z1 = np.interp(.765, c[:19][::-1], h[:19][::-1]), np.interp(.765, c[19:], h[19:]); zm, r = (z0 + z1) / 2, (z0 - z1) / 2; a_ = np.linspace(.5, 1.5, 9) * np.pi; u_, d_ = np.linspace(1, .785, 5), np.linspace(.785, 1, 5); ca = np.r_[u_, .768 + r * np.cos(a_) * .55, d_]; ha = np.r_[np.interp(u_, c[:19][::-1], h[:19][::-1]), zm + r * np.sin(a_) * .97, np.interp(d_, c[19:], h[19:])]
        for a, e, nm in ((.635, 2.935, "flap"), (2.965, 5.185, "ail")): loft(b, [sec(s * y, ca, ha) for y in np.linspace(a, e, 6)], AIRW, K(nm, s)); rg = np.linspace(a + .15, e - .15, 4 if nm == "flap" else 3); [lobox(b, (.090, .018, .020), sec(s * y, A([.755]), A([z1 - .004]))[0], I3, STEELW, K("hg", s, y), .0004, .5) for y in rg]; Yk = np.arange(a + .10, e - .05, .16); [rivets(b, A([sec(s * y, A([q]), A([np.interp(q, c[:19][::-1], h[:19][::-1])]))[0] + V(0, 0, .0015) for y in Yk]), np.tile(Z, (len(Yk), 1)), .0036, K("rt", nm, q, s), AIRW) for q in (.88,)]
        for q in (.12, .30, .62): Yk = np.arange(.70, 5.15, .11); P = A([sec(s * y, A([q]), A([np.interp(q, c[:19][::-1], h[:19][::-1])]))[0] + V(0, 0, .0015) for y in Yk]); rivets(b, P, np.tile(Z, (len(P), 1)), .0036, K("ru", q, s), AIRW); P = A([sec(s * y, A([q]), A([np.interp(q, c[19:], h[19:])]))[0] - V(0, 0, .0015) for y in Yk]); rivets(b, P, np.tile(-Z, (len(P), 1)), .0036, K("rd", q, s), AIRW)
        e = sec(s * 2.85, A([.32]), A([np.interp(.32, c[19:], h[19:])]))[0]; f = FOOT * [1, s, 1] - O + V(0, s * .012, 0); d = unit(e - f); sweep(b, [f + d * .02, f + (e - f) * .08, f + (e - f) * .5, f + (e - f) * .93, e + d * .015], X, np.cross(d, X), [.055, .105, .115, .105, .055], [.026, .036, .040, .036, .026], AIRW, K("st", s), 16, 2.); lobox(b, (.13, .070, .022), e - Z * .004, I3, STEELW, K("se", s), .0006, .5); lobox(b, (.10, .040, .060), f, I3, STEELW, K("sl", s), .0006, .5)
        p = sec(s * .95, A([.30]), A([np.interp(.30, c[:19][::-1], h[:19][::-1])]))[0]; lathe(b, [(0, -.004), (.050, -.004), (.050, .005), (.036, .009), (.036, .018), (.030, .022), (0, .022)], p, Z, 20, BRASS, K("fc", s)); t = sec(s * 5.60, A([.10]), A([.0]))[0]; blob(b, t + V(.02, s * .012, 0), (.050, .024, .022), AMBER if s > 0 else GLASS, K("tl", s), 2, amp=.0)
        lobox(b, (.030, .090, .24), V(-.02, s * .47, -.050), I3, STEELW, K("wr", s), .0005, .5) if False else None
    p = sec(-3.7, A([.10]), A([np.interp(.10, c[19:], h[19:])]))[0]; tube(b, [p, p - Z * .10, p + V(.03, 0, -.13), p + V(.24, 0, -.13)], .007, BRASS, 8, K("pi"))
    sx = lambda y, k: [tuple(q) for q in sec(y, *af(5, .13, .035))]; H = [sx(a, 0) + sx(e, 0) for a, e in ((-WL + .02, -2.9), (-2.9, 0.), (0., 2.9), (2.9, WL - .02))]; H += [[tuple(V(x, 0, 0) + q) for x in (-.05, .05) for q in (FOOT * [1, s, 1] - O, sec(s * 2.85, A([.32]), A([-.03]))[0])] + [tuple(V(x, 0, .04) + q) for x in (-.05, .05) for q in (FOOT * [1, s, 1] - O, sec(s * 2.85, A([.32]), A([-.03]))[0])] for s in (-1, 1)]
    return res(b, H, pivot="middle of the wing over the cabin, on the chord line 0.5 m behind the leading edge; the leading edge looks to +X", view=dict(az=-35, eye=1.0, fill=.86, ground_z=-WZ, target_z=-.4), close=dict(at=(.3, -1.6, .02), dist=3.2, pitch=22, az=-20), notes="Wing of the freight aeroplane, 11.4 m across, with flaps, ailerons and one streamlined strut on each side.", connections=[("body", (0, 0, 0), (0, 0, -1))])
def plane_propeller(seed):
    b = PBuf(); R = .98; r = np.r_[.06, .11, .18, .28, .42, .58, .74, .86, .93, .965, R]; w = np.interp(r, [.06, .18, .40, .65, .90, .96, R], [.085, .115, .150, .150, .115, .080, .025]); t = np.interp(r, [.06, .18, .40, .7, R], [.070, .046, .026, .014, .006]); be = np.arctan(1.35 / (2 * np.pi * np.maximum(r, .16))); c, h = af(9, .12, .05); h = h / .085 * .5
    for k in (0, 1):
        M = rot("x", k * np.pi + .52); sec = lambda i, c, h: (lambda le, fr: A([V(0, 0, r[i]) + le * ((.42 - cc) * w[i]) + fr * hh * t[i] for cc, hh in zip(c, h)]) @ M.T)(V(math.sin(be[i]), -math.cos(be[i]), 0), V(math.cos(be[i]), math.sin(be[i]), 0)); j = 7; loft(b, [sec(i, c, h) for i in range(j + 1)], STEELW, key_seed(seed, k), .35); loft(b, [sec(i, c, h) for i in range(j, len(r))], OCHRE, key_seed(seed, k, "t"), .3)
    lathe(b, [(0, -.045), (.118, -.045), (.124, -.038), (.124, .020), (.119, .070), (.104, .130), (.078, .185), (.042, .228), (0, .245)], (0, 0, 0), X, 36, AIRW, key_seed(seed, "sp")); rivets(b, [(-.022, .1245 * math.cos(a), .1245 * math.sin(a)) for a in np.arange(12) * math.pi / 6], [(0, math.cos(a), math.sin(a)) for a in np.arange(12) * math.pi / 6], .0045, key_seed(seed, "r"), STEELW); b.xform(I3, X * .046)
    M = rot("x", .52); H = [[tuple(M @ V(x + .046, y, z)) for x in (-.06, .06) for y in (-.09, .09) for z in sorted((0., s * R))] for s in (-1, 1)]
    return res(b, H, pivot="on the shaft where the propeller meets the engine; turns about X", view=dict(az=-32, eye=.35, fill=.80, ground_z=-ZN), close=dict(at=(.05, .15, .30), dist=1.5, pitch=8, az=-25), notes="1.96 m across, metal blades with ochre tips, round spinner. For a running engine turn it about X or hide it behind a disc effect.", connections=[("shaft", (0, 0, 0), (-1, 0, 0))])
# ---------------------------------------------------------------- the view from the pilot's seat
BRONZE = tint_instance(BROWNCOP, "BoardBronze", (.62, .56, .52), False); COWL = tint_instance(WHITE, "CowlSage", (.36, .50, .42), False); FRAME = GIRON
XB, WB, ZT = .74, .80, -.172                                                             # instrument board: distance from the eye, half width, height of the hood in the middle
hood = lambda y: ZT - .40 * np.abs(np.asarray(y, float)) ** 2.05
def face(b, y, z, R, seed, x=XB, heavy=False, **k):
    """Instrument in a dark bronze collar with four screws."""
    w = .030 if heavy else .016; lathe(b, [(R, -.004), (R + w, -.004), (R + w, .010), (R + w * .72, .016), (R + w * .30, .012), (R, .004)], (x, y, z), -X, 48, BRONZE if not heavy else BRASS, key_seed(seed, "c"), grime=.6); instrument(b, y, z, x - .006, R * .93, key_seed(seed, "i"), rim=R * .075, **k)
    for a in A([.25, .75, 1.25, 1.75]) * math.pi: p = V(x - (.010 if heavy else .0125), y + (R + w * .66) * math.cos(a), z + (R + w * .66) * math.sin(a)); lathe(b, [(0, 0), (.0044, 0), (.0040, .0022), (0, .0030)], p, -X, 9, BRASS, key_seed(seed, "s", a))
def pilot_view(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); zb = -.62; pk = dict(r=.004, step=.08, amp=.0005, chips=0., grime=.45); Ys = np.linspace(-WB, WB, 41)
    # board of five riveted plates
    e = [-WB, -.455, -.105 - .035, .140, .455, WB]
    for i, (a, c) in enumerate(zip(e[:-1], e[1:])):
        q = np.linspace(a + .0012, c - .0012, 9); up_ = [(-y, float(hood(y)) - .030) for y in q[::-1]]; P = [(-c + .0012, zb), (-a - .0012, zb)] + [(-y, float(hood(y)) - .030) for y in q]; prism(b, P, (V(XB + .0015 * (i % 2), 0, 0), np.stack([-Y, Z, -X], 1)), .012, BRONZE, K("pl", i), grime=.55)
        R = [(y, z) for y in (a + .016, c - .016) for z in np.arange(zb + .03, float(hood(y)) - .05, .052)] + [(y, float(hood(y)) - .048) for y in np.linspace(a + .05, c - .05, max(2, int((c - a) / .06)))]; rivets(b, [(XB - .0002, y, z) for y, z in R], np.tile(-X, (len(R), 1)), .0036, K("pr", i), BRONZE)
    face(b, 0, -.292, .082, K(1), heavy=True, horizon=True); face(b, .186, -.300, .062, K(2), hand=1.10); face(b, -.186, -.300, .062, K(3), hand=-.95); face(b, .372, -.345, .066, K(4), hand=.35); face(b, -.372, -.345, .066, K(5), hand=2.1, ticks=13); face(b, .575, -.425, .054, K(6), hand=-.4); face(b, .100, -.475, .040, K(7), hand=.9, ticks=9); face(b, -.100, -.475, .040, K(8), hand=-1.4, ticks=9); face(b, .27, -.475, .044, K(9), hand=-2.0, ticks=9); face(b, -.27, -.475, .044, K(10), hand=.1, ticks=9)
    c0 = V(XB, -.560, -.395); lathe(b, [(0, 0), (.044, 0), (.044, .010), (.034, .016), (.030, .024), (.032, .040), (.026, .046), (0, .048)], c0, -X, 26, BRASS, K("kn"), grime=.6); lathe(b, [(0, 0), (.012, 0), (.012, .010), (0, .012)], c0 - X * .047, -X, 14, BRONZE, K("kc"))
    for y, z in ((-.090, -.222), (.090, -.222), (-.115, -.226), (.115, -.226), (.278, -.262), (-.278, -.262), (.468, -.285), (-.468, -.285)): lathe(b, [(0, 0), (.0095, 0), (.0095, .004), (.006, .010), (0, .012)], (XB, y, z), -X, 14, BRASS, K("bn", y))
    for i, y in enumerate((-.03, 0, .03)): lathe(b, [(0, 0), (.009, 0), (.008, .003), (0, .003)], (XB, y, -.420), -X, 12, BRASS, K("sw", i)); rod(b, (XB, y, -.420), (XB - .022, y, -.412 + .006 * i), .0032, STEELW, K("sx", i), 7); blob(b, (XB - .024, y, -.411 + .006 * i), (.0055,) * 3, BRASS, K("sy", i), 1, amp=.0)
    # hood: bent bronze sheet with a rolled lip, rivets behind the lip, seams
    prof = [(-.030, -.040), (-.038, -.034), (-.040, -.024), (-.036, -.012), (-.026, -.002), (-.010, .003), (.010, .004), (.070, .003), (.150, .000), (.250, -.006)]; G = np.stack([np.stack([0 * Ys + XB + dx, Ys, hood(Ys) + dz], 1) for dx, dz in prof], 1); n0 = np.cross(G[1, 7] - G[0, 7], G[0, 8] - G[0, 7]); slab_grid(b, G if n0[2] > 0 else G[:, ::-1], .004, BRONZE, K("hd"), grime=.5)
    nz = lambda y: unit(V(0, .82 * np.sign(y) * abs(y) ** 1.05, 1.)); P = [(y, dx) for y in np.arange(-.76, .77, .040) for dx in (.022,)] + [(y, dx) for y in (-.52, -.26, .26, .52) for dx in np.arange(.05, .24, .035)]; rivets(b, [V(XB + dx, y, float(hood(y)) + .0055) for y, dx in P], [nz(y) for y, dx in P], .0042, K("hr"), BRONZE)
    for y in (-.505, .505): Q = [V(XB + dx, y, float(hood(y)) + dz + .0025) for dx, dz in prof[4:]]; sweep(b, A(Q), Y, np.tile(nz(y), (len(Q), 1)), .020, .004, BRONZE, K("hs", y), 8, 6.)
    z0 = float(hood(0)) + .004; lathe(b, [(0, 0), (.060, 0), (.060, .006), (.052, .009), (.050, .022), (.054, .026), (.053, .030), (.047, .032), (.044, .046), (.034, .058), (.018, .066), (0, .068)], (XB + .075, 0, z0), Z, 36, BRASS, K("do"), grime=.45); [bolt(b, (XB + .075 + .056 * math.cos(a), .056 * math.sin(a), z0 + .005), Z, .0036, K("db", a), BRASS) for a in np.arange(6) * math.pi / 3 + .2]
    yc = -.262; lathe(b, [(0, 0), (.036, 0), (.036, .006), (.030, .008), (.030, .022), (.033, .025), (.031, .030), (.024, .030), (.023, .024), (0, .024)], (XB + .060, yc, float(hood(yc)) + .001), Z, 28, BRASS, K("cu"), grime=.5)
    yp = .335; n_ = nz(yp); u_ = unit(np.cross(n_, X)); c_ = V(XB + .035, yp, float(hood(yp)) + .0075); beam(b, c_ - u_ * .045, c_ + u_ * .045, .018, .005, BRASS, K("pt"), up=n_, **{**pk, "r": .0015}); [lathe(b, [(0, 0), (.0055, 0), (.0050, .0025), (0, .0035)], c_ + u_ * q + n_ * .002, n_, 10, BRASS, K("pv", q)) for q in (-.034, 0, .034)]
    # nose ahead of the screen: arched sage-green sheets, lapped seams, two rows of rivets at every seam
    fw = lambda x: np.interp(x, [.98, 1.5, 2.2, 2.7], [.66, .62, .52, .38]); fz = lambda x: np.interp(x, [.98, 1.4, 2.0, 2.45, 2.7], [-.205, -.205, -.230, -.275, -.330]); cw = lambda x, v, o=0.: V(x, (fw(x) + o) * math.sin(v * 1.45) / math.sin(1.45), fz(x) + o - (.34 + .04 * (x - .98)) * (1 - math.cos(v * 1.45)) / (1 - math.cos(1.45)))
    vs, xs = [-1, -.64, -.22, .22, .64, 1], [.98, 1.42, 1.90, 2.35, 2.70]
    for i in range(4):
        for j in range(5): skin(b, [[cw(x, v, .002 * ((i + j) % 2)) for v in np.linspace(vs[j] + .0012, vs[j + 1] - .0012, 8)] for x in np.linspace(xs[i] + .001, xs[i + 1] - .001, 6)], COWL, K("cw", i, j), .004, out=(1.7, 0, -1.4))
    skin(b, [[cw(x, v, -.007) for v in np.linspace(-1, 1, 25)] for x in np.linspace(.98, 2.70, 11)], BRONZE, K("cu2"), .003, out=(1.7, 0, -1.4)); PP = [cw(x0 + d, v, .0042) for x0 in xs[1:-1] for d in (-.017, .017) for v in np.linspace(-.97, .97, 45)] + [cw(x, v + d, .0042) for v in vs[1:-1] for d in (-.024, .024) for x in np.linspace(1.01, 2.66, 38)]; rivets(b, PP, [unit(p - V(p[0], 0, -1.1)) for p in PP], .0044, K("cr"), COWL)
    for s in (-1, 1): p = [cw(x, s * .43, .006) for x in (1.50, 1.60, 1.70)]; [lathe(b, [(0, 0), (.013, 0), (.012, .003), (0, .005)], q, unit(q - V(q[0], 0, -1.1)), 14, STEELW, K("cc", s, q[0])) for q in p]
    # window frame: on the left a post bent at half height, on the right a straight one; header with its brass fitting. px(x, y, d) = point of the picture (1000 x 563) at the distance d
    px = lambda x, y, d: V(d, (500 - x) / 667 * d, (281 - y) / 667 * d); FR = dict(r=.004, step=.08, amp=.0005, chips=0., grime=.55)
    for s, B0, M0, T0 in ((1, V(XB + .13, .535, float(hood(.535)) + .010), px(2, 272, .72), px(112, 6, .60)), (-1, px(886, 500, .86), px(938, 250, .72), px(994, -44, .60))):
        for i, (p, q) in enumerate(((B0, M0), (M0, T0))):
            d = unit(q - p); n_ = unit(np.cross(d, V(0, s, 0))); n_ = n_ * -np.sign(n_[0]); m_ = np.cross(d, n_); beam(b, p - d * .010, q + d * .010, .036, .012, FRAME, K("po", i, s), up=n_, **FR); beam(b, p + n_ * -.018, q + n_ * -.018, .014, .036, FRAME, K("pq", i, s), up=n_, **FR); beam(b, p + n_ * .0085, q + n_ * .0085, .018, .006, BRONZE, K("pt", i, s), up=n_, **{**FR, "r": .0015})
            L_ = float(np.linalg.norm(q - p)); [bolt(b, p + d * L_ * t + m_ * .0135 * g + n_ * .0058, n_, .0034, K("pb", i, s, t, g), BRASS) for t in np.linspace(.09, .91, 6) for g in (-1, 1)]
        g_ = unit(-M0); lathe(b, [(0, -.012), (.030, -.012), (.030, .013), (.026, .018), (0, .020)], M0, g_, 22, FRAME, K("mc", s), grime=.5); e1 = unit(np.cross(g_, Z)); e2 = np.cross(g_, e1); [bolt(b, M0 + (e1 * math.cos(a) + e2 * math.sin(a)) * .019 + g_ * .0165, g_, .0034, K("mb", s, a), BRASS) for a in np.arange(5) * 2 * math.pi / 5]
        q0, q1 = B0 + V(-.01, s * .01, -.012), V(-.35, s * .800, -.330); beam(b, q0, q1, .056, .016, FRAME, K("si", s), up=V(0, 1, 0), **FR); beam(b, q0 + V(0, -s * .012, .028), q1 + V(0, -s * .012, .028), .022, .020, BRONZE, K("sj", s), up=Z, **FR); [bolt(b, q0 + (q1 - q0) * t + V(0, -s * .008, -.004), -Y * s, .0046, K("sb", s, t), BRASS) for t in np.linspace(.08, .94, 9)]
        skin(b, [[V(x, s * (y + .004), z) for y, z in ((.800, -.640), (.800, -.50), (.800, -.345))] for x in np.linspace(XB + .02, -.35, 6)], COWL, K("wa", s), .006, out=(0, 0, -.5)); beam(b, M0, V(-.35, M0[1] + s * .10, M0[2] + .02), .034, .014, FRAME, K("mr", s), up=Y, **FR); beam(b, T0, V(-.35, T0[1] + s * .06, T0[2] + .03), .044, .016, FRAME, K("tr", s), up=Y, **FR)
    H = [px(112, 6, .60), px(404, 9, .60), px(994, -44, .60)]                                 # header: two lengths that meet at the fitting
    for i, (p, q) in enumerate(zip(H[:-1], H[1:])): d = unit(q - p); n_ = unit(np.cross(d, X)); n_ = n_ * np.sign(n_[2]); beam(b, p - d * .012, q + d * .012, .060, .016, FRAME, K("he", i), up=n_, **FR); beam(b, p + V(-.030, 0, .012), q + V(-.030, 0, .012), .012, .038, FRAME, K("hf", i), up=n_, **FR); L_ = float(np.linalg.norm(q - p)); [bolt(b, p + d * t - n_ * .008 - X * .008, -n_, .0040, K("hb", i, t), BRASS) for t in np.arange(.035, L_ - .03, .062)]
    lathe(b, [(0, 0), (.028, 0), (.028, .005), (.018, .008), (.012, .011), (.011, .022), (.017, .025), (.019, .038), (.016, .044), (.008, .047), (.006, .056), (0, .057)], H[1] + V(-.004, -.004, -.008), -Z, 22, BRASS, K("ft"), grime=.5)
    b.paint(lambda V_, C: np.c_[C[:, :2], np.clip(C[:, 2] + .15 * noise3(V_ * 6., 7), 0, 1), C[:, 3]])
    return res(b, [box_hull(XB - .04, XB + .25, -WB, WB, -.62, -.18), box_hull(.98, 2.7, -.60, .60, -.62, -.21)], pivot="the pilot's eye: put the piece at the camera, the view goes along +X", view=dict(az=180, eye=0., fill=1.0, ground=False, refs=False, lens=20, bounds=((.5, -.01, -.5), (1.5, .01, 0.)), target_z=-.16), close=dict(at=(XB, .10, -.27), dist=.62, pitch=16, az=165),
               notes="For the view from the seat only: no glass, no back sides, no floor; fits the freight aeroplane or any other cabin. Strokes on the dials, no figures. The hands are fixed; the horizon does not move.", connections=[("eye", (0, 0, 0), (1, 0, 0))])
ROWS = [(1412, "MailPlane_Body", plane_body), (1412, "MailPlane_Wing", plane_wing), (1412, "MailPlane_Propeller", plane_propeller), (1412, "PilotView_BronzeBoard", pilot_view)]
