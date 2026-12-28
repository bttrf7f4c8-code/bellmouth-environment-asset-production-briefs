"""The high-wing aeroplane of Batch_071: body, two wings that fold back, propeller, a cockpit front for the view from the pilot's seat, chocks and steps.

The nose points to +X, +Y is the left side, z = 0 is the ground. She stands level on three wheels. No letters, figures or signs anywhere."""
from sh_base import *
from sh_yard import V, I3, spline

def tex_dope(out, n=1024):
    """Doped linen: fine weave under a cream lacquer, a little dust."""
    w = canvas(n, 7101); lo, mid, fine = fbm(n, 2, 4, 4, 7102), fbm(n, 10, 40, 4, 7103), fbm(n, 160, 160, 2, 7104); w = w[-1] if isinstance(w, tuple) else w; k = np.clip(.5 + .35 * lo + .18 * mid + .10 * fine, 0, 1); finish(out, "DopedLinen", 1., ramp(k, [(0, (.60, .555, .455)), (.5, (.725, .690, .590)), (1, (.800, .775, .690))]), np.asarray(w, np.float32) * .10 + fine * .05, .40 + .10 * mid + .05 * fine, ao_px=(2, 5))
def tex_rubber(out, n=512):
    """Old tyre rubber: dark grey, dusty, finely crazed."""
    lo, mid, fine = fbm(n, 3, 6, 4, 7111), fbm(n, 16, 50, 4, 7112), fbm(n, 90, 90, 3, 7113); finish(out, "TyreRubber", .5, ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, (.028, .027, .026)), (.5, (.050, .048, .045)), (1, (.105, .100, .090))]), mid * .3 + fine * .3, .80 + .08 * mid, ao_px=(2, 5))
DOPE = register_material("M_BM_DopedLinen", 1., tex_dope); RUB = register_material("M_BM_TyreRubber", .5, tex_rubber)

# ---------------------------------------------------------------- lines of the aeroplane, metres
XH, YH, ZW, CH, XLE = -.55, .68, 2.32, 1.75, .59                      # hinge line of the wings (rear spar), chord line, chord, leading edge
ZS, XF, XC, XR, XT, ZN = 1.60, 2.02, 1.30, -1.35, -5.28, 1.29           # window sill, front of the body, foot of the windscreen, back of the cabin, tail post, propeller axis
FOOT = V(XH, .635, .86)                                                # foot of the wing strut, straight under the hinge
def curve(*c): P = spline(A(c, float), 240); i = np.argsort(P[:, 0]); return lambda x: np.interp(x, P[i, 0], P[i, 1])
wid = curve((2.02, .578), (1.5, .612), (.8, .635), (-.3, .640), (-1.35, .605), (-2.6, .43), (-4.0, .25), (-5.28, .060))
zlo = curve((2.02, .722), (1.4, .706), (.4, .70), (-.8, .715), (-2.0, .85), (-3.6, 1.09), (-5.28, 1.34))
zup = curve((-1.35, 2.245), (-2.2, 2.05), (-3.4, 1.88), (-5.28, 1.735)); zde = curve((2.02, 1.862), (1.7, 1.852), (1.30, 1.83)); zsi = curve((2.02, 1.32), (1.62, 1.50), (1.30, 1.60), (0, 1.60), (-1.35, 1.60), (-3., 1.57), (-5.28, 1.54))
ex = lambda x: np.interp(x, [-5.28, -3., -1.35, 1.3, 2.02], [2.2, 2.7, 3.6, 3.3, 2.05])
def low(x, q, s=1, o=0.):
    """Side and bottom of the body: q = 0 keel .. 1 sill."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float)); f = np.clip(q, 0, 1) * np.pi / 2; n = ex(x); w = wid(x) + o; z1 = zsi(x); return np.stack([x, s * w * np.sin(f) ** (2 / n), z1 - (z1 - zlo(x) + o) * np.clip(np.cos(f), 0, 1) ** (2 / n)], -1)
def top(x, q, s=1, o=0.):
    """Upper half of nose and tail: q = 0 sill .. 1 ridge."""
    x, q = np.broadcast_arrays(np.asarray(x, float), np.asarray(q, float)); f = np.clip(q, 0, 1) * np.pi / 2; n = np.where(x > 0, 2.25, ex(x) * .9); zt = np.where(x > 0, zde(x), zup(x)); z1 = zsi(x); return np.stack([x, s * (wid(x) + o) * np.clip(np.cos(f), 0, 1) ** (2 / n), z1 + (zt + o - z1) * np.sin(f) ** (2 / n)], -1)
def side_y(x, z): return wid(x) - .045 * np.clip((z - ZS) / .62, 0, 1)       # cabin wall above the sill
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

def plane_body(seed):
    """Body with tail, undercarriage, engine and cabin; wings and propeller are separate pieces."""
    b = PBuf(); g = np.random.default_rng(seed); K = lambda *k: key_seed(seed, *k); qs = np.linspace(-1, 1, 27)
    def lo(x0, x1, n, mat, nm, o=0., t=.010, q=qs, b=b): X_ = np.linspace(x0, x1, n); return skin(b, np.stack([low(X_, np.full(n, abs(v)), 1 if v >= 0 else -1, o) for v in q], 1), mat, K(nm), t)
    def up(x0, x1, n, mat, nm, o=0., t=.010, q=np.linspace(-1, 1, 21)): X_ = np.linspace(x0, x1, n); return skin(b, np.stack([top(X_, np.full(n, 1 - abs(v)), 1 if v >= 0 else -1, o) for v in q], 1), mat, K(nm), t)
    lo(XF, XC, 7, GIRON, "nl"); up(XF, XC, 7, GIRON, "nu"); lo(XC, XR, 12, DOPE, "cl"); lo(XR, XT, 24, DOPE, "tl"); up(XR, XT, 24, DOPE, "tu")
    # seam strips and rivets on the metal nose, green line along the side, stringers under the linen
    for x in (XF - .03, 1.66, XC): lo(x + .022, x - .022, 2, GIRON, f"s{x}", .010, .004); up(x + .022, x - .022, 2, GIRON, f"t{x}", .010, .004); x < 1.9 and [rivets(b, (P := A([fn(x + e, v, s, .012) for v in np.linspace(.06, .97, 15) for s in (-1, 1)])), nrm_rows((P - V(x, 0, 1.35)) * [0, 1, 1]), .0045, K("r", x, e), GIRON) for e in (-.012, .012) for fn in (low, top)]
    for s in (-1, 1):
        q0, q1 = (.80, .885); X_ = np.linspace(XC - .024, -4.95, 26); k = np.linspace(1, .35, 26); skin(b, np.stack([low(X_, .845 + (v - .845) * k, s, .0075) for v in (q0, .845, q1)], 1), GIRON, K("ln", s), .004)
        for q in (.35, .62): X_ = np.linspace(XC - .03, -5.1, 22); P = low(X_, np.full(22, q), s, .003); N = nrm_rows((P - V(0, 0, 1.45)) * [0, 1, 1]); sweep(b, P, np.cross(np.gradient(P, axis=0), N), N, .016, .010, DOPE, K("sg", q, s), 6, 3.)
    # engine: plate, crankcase, seven cylinders, ring cowl, exhaust
    C = V(XF, 0, ZN); lathe(b, [(0, -.02), (.50, -.02), (.50, .006), (0, .006)], C, X, 36, STOVE, 3); lathe(b, [(0, 0), (.19, 0), (.19, .12), (.21, .14), (.21, .36), (.19, .38), (.16, .46), (.11, .56), (.085, .62), (.085, .70), (.060, .72), (.060, .885), (0, .885)], C, X, 28, STEELW, 4)
    for i in range(7):
        a = i * 2 * np.pi / 7; d = V(0, math.sin(a), math.cos(a)); e = V(0, math.cos(a), -math.sin(a)); O = C + X * .25; P = [(0, .19), (.066, .19)] + [p for k in range(9) for p in ((.066, .205 + k * .021), (.086, .207 + k * .021), (.086, .213 + k * .021), (.066, .215 + k * .021))] + [(.080, .40), (.086, .42), (.078, .455), (.040, .47), (0, .47)]; lathe(b, P, O, d, 16, STEELW, K("cy", i), grime=.7)
        for k in (-1, 1): tube(b, [O + X * (.10 + .02 * k) + e * k * .030 + d * .17, O + X * (.10 + .02 * k) + e * k * .055 + d * .445], .0085, IRON, 6, 5); lobox(b, (.052, .040, .036), O + X * .075 + e * k * .046 + d * .462, basis(d), STEELW, K("rk", i, k), .001, .6)
        tube(b, spline([O - X * .04 + d * .40 + e * .05, O - X * .11 + d * .42 + e * .06, O - X * .155 + d * .40 + e * .07], 7), .026, BROWNCOP, 9, 5)
    ring(b, C + X * .095, .40, .040, X, BROWNCOP, 5, n=36, seg=10); de = V(0, -.40, -.9165); tube(b, spline([C + X * .10 + de * .40, C + X * .105 + de * .52, C + X * .07 + de * .635, C - X * .06 + de * .685, C - X * .45 + de * .69, C - X * .80 + de * .72], 22), .044, BROWNCOP, 12, 6); lathe(b, [(.040, -.010), (.070, -.010), (.070, .004), (.056, .012), (.040, .012)], C + X * .088 + de * .608, unit(de + X * .15), 20, BROWNCOP, 6)
    cp = [(.584, -.03), (.598, -.03), (.606, .10), (.612, .32), (.609, .54), (.590, .67), (.558, .738), (.520, .754), (.486, .730), (.474, .67), (.500, .54), (.562, .20)]; lathe(b, cp, C, X, 52, GIRON, K("co"), grime=.3)
    for x, r in ((.10, .606), (.335, .6118)): a = np.arange(44) * 2 * np.pi / 44; rivets(b, np.stack([0 * a + XF + x, r * np.cos(a), ZN + r * np.sin(a)], 1), np.stack([0 * a, np.cos(a), np.sin(a)], 1), .0045, 5, GIRON)
    for a in (.55, 2.6, 3.7, 5.7): d = V(0, math.cos(a), math.sin(a)); lobox(b, (.16, .030, .014), C + X * .21 + d * .610, np.stack([X, np.cross(d, X), d], 1), BRASS, 6, .0006, .5)
    # cabin frame above the sill: posts, rails, roof, panes
    zr = 2.225
    for s in (-1, 1):
        yy = lambda x, z: s * float(side_y(x, z)); P = lambda x, z, o=0.: V(x, yy(x, z) + s * o, z)
        for x, w in ((.60, .075), (-.10, .055), (-.80, .055), (XR + .03, .075)): beam(b, P(x, ZS - .03), P(x, zr), .034, w, GIRON, K("po", x, s), up=X, **IK)
        for z, h in ((ZS + .004, .050), (zr - .02, .070)): X_ = np.linspace(XC - .02 if z < 2 else .62, XR + .01, 12); Q = np.stack([X_, s * side_y(X_, z), 0 * X_ + z], 1); sweep(b, Q, Z, Y, h, .040, GIRON, K("ra", z, s), 8, 7.)
        for x0, x1 in ((.56, -.07), (-.13, -.77), (-.83, XR + .07)): skin(b, [[P(x, z) for z in (ZS + .02, zr - .045)] for x in (x0, x1)], PANE, K("pa", x0, s), .005)
        prism(b, [(XC - .12, ZS + .024), (.635, ZS + .024), (.635, 2.14)][:: -1 if s < 0 else 1], (V(0, yy(1., 1.8) - s * .004, 0), np.stack([X, Z, -Y * 1.], 1)) if s < 0 else (V(0, yy(1., 1.8) + .001, 0), np.stack([X, Z, -Y], 1)), .005, PANE, K("qp", s)) if s < 0 else prism(b, [(-.635, ZS + .024), (-.635, 2.14), (-(XC - .12), ZS + .024)], (V(0, yy(1., 1.8) + .004, 0), np.stack([-X, Z, Y], 1)), .005, PANE, K("qp", s))
        # door: a skin of its own on hinges, with handle, seam all round and the step below it
        X_ = np.linspace(.545, -.055, 6); zq = np.linspace(.93, ZS - .035, 7); lowz = lambda x, z, o: V(x, s * (np.interp(z, low(x, np.linspace(0, 1, 90), 1, o)[:, 2], low(x, np.linspace(0, 1, 90), 1, o)[:, 1])), z); skin(b, [[lowz(x, z, .013) for z in zq] for x in X_], DOPE, K("do", s), .010)
        for z in (1.08, 1.46): rod(b, lowz(.565, z - .045, .022), lowz(.565, z + .045, .022), .0095, BRASS, 5, 8)
        h_ = lowz(.02, 1.42, .030); lathe(b, [(0, -.018), (.020, -.018), (.020, -.004), (.008, 0), (.008, .018), (0, .018)], h_, Y * s, 14, BRASS, 6); beam(b, h_ + Y * s * .018, h_ + Y * s * .018 + X * .105, .010, .018, BRASS, 7, up=Z, **IK); f0 = low(.24, .55, s); tube(b, [f0, f0 + V(0, s * .16, -.10), f0 + V(-.24, s * .16, -.10), low(0., .55, s)], .011, IRON, 7, 5)
    n = 9; yb = np.linspace(-1, 1, n)                                          # windscreen: ruled from the edge of the nose to the front of the wing
    pb = lambda v: top(XC, 1 - abs(v), 1 if v >= 0 else -1) + V(-.004, 0, .012); pt_ = lambda v: V(.615, v * .565, zr - .015 + .02 * (1 - v * v))
    for a, c in ((-1, -.42), (-.42, 0), (0, .42), (.42, 1)): W = np.linspace(a, c, 6) if a not in (-1,) else np.linspace(a, c, 6); skin(b, [[pb(v) + (pt_(v) - pb(v)) * k for k in (.03, .5, .97)] for v in W], PANE, K("ws", a), .005, out=(.2, 0, 1.4))
    for v in (-1, -.42, 0, .42, 1): d = unit(pt_(v) - pb(v)); beam(b, pb(v) - d * .02, pt_(v) + d * .02, .040 if abs(v) == 1 else .026, .030, GIRON, K("wp", v), up=X, **IK)
    for f in (pb, pt_): Q = A([f(v) for v in np.linspace(-1, 1, 25)]); sweep(b, Q, np.repeat(X[None], 25, 0), nrm_rows(np.cross(np.gradient(Q, axis=0), X)), .040, .024, GIRON, K("wr", f is pb), 8, 5.)
    X_ = np.linspace(.62, XR, 8); skin(b, np.stack([np.stack([X_, v * side_y(X_, zr) * 1.0, zr + .012 + .022 * (1 - v * v) + 0 * X_], 1) for v in np.linspace(-1, 1, 11)], 1), DOPE, K("rf"), .012)
    # middle piece of the wing: ends at the rear spar so that the folded wings find room behind it
    c, h = af(17, x1=(XLE - XH - .03) / CH); loft(b, [np.stack([XLE - c * CH, 0 * c + y, ZW + h * CH], 1) for y in (-YH + .004, -.3, 0, .3, YH - .004)], DOPE, K("ms")); skin(b, [[V(x, y, z) for y in (-.52, 0, .52)] for x, z in ((XH + .04, 2.30), (-.95, 2.272), (XR - .02, 2.250))], DOPE, K("fa"), .010, out=(-.9, 0, 1.4))
    for s in (-1, 1):
        for z in (ZW - .055, ZW + .10): lobox(b, (.060, .050, .012), (XH, s * (YH - .015), z), I3, IRON, 7, .0005, .5)
        rod(b, V(XH, s * YH, ZW - .075), V(XH, s * YH, ZW + .125), .012, BRASS, 6, 8); f = FOOT * [1, s, 1]; W3 = np.stack([X, s * Y, s * Z], 1)
        for dz in (-.024, .024): prism(b, [(-.105, -.150), (.105, -.150), (.040, .046), (.020, .066), (-.020, .066), (-.040, .046)], (f + V(0, 0, dz + s * .005), W3), .010, IRON, K("sf", s, dz), grime=.6)      # two forged plates carry the strut foot clear of the body
        prism(b, [(-.026, -.140), (.026, -.140), (.018, .000), (-.018, .000)], (f + V(0, 0, s * .0185), W3), .037, IRON, K("sw", s), grime=.6); n_ = nrm_rows(np.array([[0, s * .80, -.60]]))[0]; lobox(b, (.250, .120, .012), V(XH, s * .523, .862), np.stack([X, np.cross(n_, X), n_], 1), IRON, 6, .001, .6); [bolt(b, V(XH + u, s * .523, .862) + np.cross(n_, X) * v + n_ * .006, n_, .008, 5) for u in (-.108, .108) for v in (-.040, .040)]; rod(b, f + V(0, s * .040, -.045), f + V(0, s * .040, .045), .011, BRASS, 6, 8)
    # tail
    c, h = af(9, .085, 0.); ze = 1.60
    fin = [(1.62, -4.22, -5.262), (1.80, -4.42, -5.262), (2.05, -4.62, -5.262), (2.35, -4.77, -5.262), (2.60, -4.87, -5.262), (2.74, -4.95, -5.262), (2.80, -5.05, -5.262)]; loft(b, [np.stack([a - c * (a - e), h * .72 * (1 if i < 5 else .8 if i < 6 else .45), 0 * c + z], 1) for i, (z, a, e) in enumerate(fin)], DOPE, K("fi")); XM = XT - .012
    rud = [(1.36, .30), (1.45, .47), (1.62, .58), (1.90, .62), (2.20, .60), (2.50, .53), (2.70, .42), (2.80, .28), (2.84, .12)]; c2, h2 = af(9, .16, 0.); loft(b, [np.stack([XM - c2 * w, h2 * min(w, .5) * .8 * (1 if i < 7 else .6), 0 * c2 + z], 1) for i, (z, w) in enumerate(rud)], DOPE, K("ru")); lobox(b, (.035, .10, .10), (XT - .004, 0, 1.46), I3, IRON, 5, .001, .5)
    ty = np.r_[0., .35, .7, 1.05, 1.4, 1.65, 1.82, 1.92]; tl = -4.42 - .55 * (np.clip((ty - .9) / 1.05, 0, 1)) ** 2.2
    for s in (-1, 1):
        loft(b, [np.stack([a - c * (a + 5.262), 0 * c + s * y, ze + h * .80 * (1 if y < 1.7 else .7 if y < 1.9 else .4)], 1) for y, a in zip(ty, tl)], DOPE, K("tp", s)); ey = np.r_[.13, .20, .5, .9, 1.3, 1.6, 1.80, 1.91]; ew = np.array([.40, .50, .53, .52, .49, .42, .32, .16]); loft(b, [np.stack([XM - c2 * w, 0 * c2 + s * y, ze + h2 * .40 * (1 if y < 1.7 else .65)], 1) for y, w in zip(ey, ew)], DOPE, K("el", s)); sweep(b, [low(-4.75, .45, s), V(-4.95, s * 1.15, ze - .030)], X, Z, .040, .016, GIRON, K("ts", s), 8, 2.); tube(b, [V(-5.10, s * 1.18, ze + .028), V(-5.18, s * .012, 2.52)], .0035, IRON, 5, 5)
    tube(b, spline([(-4.85, 0, 1.30), (-5.00, 0, 1.13), (-5.20, 0, 1.05), (-5.34, 0, 1.07)], 10), .016, IRON, 8, 5)
    # undercarriage
    for s in (-1, 1): Q = spline([(0, s * .30, .735), (0, s * .62, .68), (0, s * .92, .47), (0, s * 1.07, .345), (0, s * 1.13, .325)], 14); T_ = nrm_rows(np.gradient(Q, axis=0)); sweep(b, Q, X, np.cross(T_, X), np.linspace(.20, .12, 14), np.linspace(.050, .036, 14), GIRON, K("lg", s), 10, 2.4); rod(b, (0, s * 1.08, .325), (0, s * 1.36, .325), .022, STEELW, 6, 10); wheel_(b, (0, s * 1.25, .325), .325, .19, K("wh", s)); tube(b, [V(-.075, s * .60, .70), V(-.060, s * .95, .455), V(-.035, s * 1.12, .36)], .006, ROPE, 6, 6)
    xn = 2.02 - .10; ax = V(xn + .10, 0, .265); d = unit(V(-.10, 0, .60)); rod(b, ax + d * .33, V(xn - .02, 0, .86), .038, GIRON, 7, 14); rod(b, ax + d * .28, ax + d * .42, .029, STEELW, 7, 14); block(b, (.10, .20, .060), ax + d * .30, np.stack([np.cross(Y, d), Y, d], 1), GIRON, 8, r=.012, step=.05, amp=.0005); [beam(b, ax + d * .30 + Y * s * .085, ax + Y * s * .085 - d * .035, .018, .050, GIRON, K("fk", s), up=X, **IK) for s in (-1, 1)]; rod(b, ax - Y * .115, ax + Y * .115, .016, STEELW, 6, 10); wheel_(b, tuple(ax), .265, .135, K("nw"))
    # inside: floor, two seats, panel, control wheels, freight
    beam(b, (1.28, 0, .905), (-1.30, 0, .905), 1.02, .030, OILED, K("fl"), **{**PK, "step": (.3, .2, .03)}); beam(b, (XR + .02, 0, 1.55), (XR + .02, 0, .93), 1.0, .014, OILED, K("bh"), up=X, **PK)
    for s in (-1, 1):
        y = s * .275; pillow_body(b, (.30, y, 1.235), .46, .44, .12, K("se", s), LEATHER); block(b, (.10, .43, .56), (.055, y, 1.52), rot("y", -.16), LEATHER, K("sb", s), r=.035, step=.05, amp=.003, grime=.4); [rod(b, (x, y + e * .18, .92), (x, y + e * .18, 1.19), .014, IRON, 5, 7) for x in (.13, .48) for e in (-1, 1)]; w0 = V(.98, y, 1.42); tube(b, spline([(1.16, y, 1.30), (1.06, y, 1.36), w0], 6), .012, IRON, 7, 6); ring(b, w0, .125, .011, X * .94 + Z * -.34, OILED, 6, n=20, seg=7, arc=(.7, 5.6)); rod(b, w0 - Y * .115, w0 + Y * .115, .008, IRON, 6, 6); block(b, (.014, .10, .14), (1.17, y, 1.02), rot("y", -.5), IRON, 5, r=.004, step=.05)
        x, y = 1.165, s * .30; [(_dial := ring(b, (x - .012, yy, zz), r, .006, X, BRASS, 5, n=16, seg=5), lathe(b, [(0, 0), (r, 0), (r, .004), (0, .004)], (x - .016, yy, zz), -X, 16, STOVE, 5)) for yy, zz, r in ((y, 1.62, .055), (y - s * .14, 1.63, .055), (y + s * .13, 1.60, .040))]
    block(b, (.020, 1.08, .26), (1.18, 0, 1.585), I3, STOVE, K("dp"), r=.006, step=.12)
    crate(b, V(-.62, .22, .925), .62, .46, .40, .06, K("c1")); crate(b, V(-.60, -.27, .925), .50, .40, .34, -.05, K("c2")); crate(b, V(-.66, .18, 1.33), .48, .38, .26, -.12, K("c3"))
    H = [box_hull(XC, 2.76, -.56, .56, .76, 1.84), box_hull(XR, XC, -.63, .63, .72, 1.62), [(x, y, z) for x, w, z in ((XC - .08, .56, 1.62), (.62, .57, 2.24), (XR, .57, 2.24), (XR, .60, 1.62), (XC - .08, .56, 1.60)) for y in (-w, w)], [tuple(p) for x in (XR, -3.2) for s in (-1, 1) for p in (*low(x, np.array([.15, .6, 1.]), s), *top(x, np.array([.5, 1.]), s))], [tuple(p) for x in (-3.2, XT) for s in (-1, 1) for p in (*low(x, np.array([.15, .6, 1.]), s), *top(x, np.array([.5, 1.]), s))], [(x, y, z) for x, z in ((-4.3, 1.7), (-5.9, 1.5), (-5.85, 2.4), (-5.3, 2.84), (-4.95, 2.75)) for y in (-.04, .04)], box_hull(-5.80, -4.45, -1.92, 1.92, 1.55, 1.65), [(XLE - x * CH, y, ZW + z * CH) for x, z in ((.0, .0), (.25, .11), (.63, .10), (.63, -.02), (.2, -.04)) for y in (-YH, YH)], *[box_hull(-.33, .33, *sorted((s * 1.14, s * 1.36)), 0, .65) for s in (-1, 1)], *[[(x, s * y, z) for x in (-.1, .1) for y, z in ((.32, .74), (.62, .72), (1.15, .37), (1.13, .28), (.62, .62))] for s in (-1, 1)], box_hull(1.72, 2.30, -.12, .12, 0, .80)]
    return res(b, H, pivot="on the ground on the centre line, midway between the main wheels; the nose points to +X", view=dict(az=-42, eye=1.65, fill=.80), close=dict(at=(1.6, -.5, 1.55), dist=3.0, pitch=10, az=-38),
               notes="Cabin aeroplane for freight and two people, standing level on three wheels, 9.0 m long, 2.9 m high. Put Plane_WingLeft, Plane_WingRight and Plane_Propeller on their connection points.", connections=[("left wing", (XH, YH, ZW), (0, 1, 0)), ("right wing", (XH, -YH, ZW), (0, -1, 0)), ("propeller", (XF + .885, 0, ZN), (1, 0, 0)), ("steps, left door", (.67, .80, 0), (0, 1, 0)), ("chocks left", (0, 1.25, 0), (0, 1, 0)), ("chocks right", (0, -1.25, 0), (0, -1, 0))])

def wing(seed, s):
    """One wing with its V strut; origin on the hinge line, the strut foot straight below it."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); L = 5.85; O = V(XH, 0, 0); ya, yb = 2.88, 5.04; dih = .022
    def sec(y, c, h, sag=0.):
        k = np.clip((y - 4.95) / (L + .012 - 4.95), 0, 1); cc = CH * max(math.sqrt(max(1 - k ** 2.3, 0)), .07); le = XLE - XH - (CH - cc) * .42; t = cc / CH * (1 - .35 * k); return np.stack([le - c * cc, 0 * c + s * (y + .004), h * CH * t * (1 - sag) + y * dih], 1)
    def ys(a, e): r = np.arange(0, L + .01, .36); r = r[(r > a + .05) & (r < e - .05)]; r = np.r_[a, r, e]; return [(y, 0.) for y in r] + [((p + q) / 2, .028) for p, q in zip(r[:-1], r[1:]) if q - p > .2]
    full, part, ail = af(17), af(15, x1=.765), None; c, h = full
    for a, e, (cc, hh), nm in ((0., ya, full, "in"), (ya + .004, yb - .004, part, "mid")): loft(b, [sec(y, cc, hh, g_) for y, g_ in sorted(ys(a, e))], DOPE, K(nm))
    yt = sorted(ys(yb, 5.40)) + [(y, 0.) for y in (5.5, 5.6, 5.68, 5.74, 5.79, 5.825, 5.845)]; loft(b, [sec(y, c, h, g_) for y, g_ in yt], DOPE, K("tip"))
    # aileron: the last quarter of the chord with a round nose
    z0, z1 = np.interp(.785, c[:17][::-1], h[:17][::-1]), np.interp(.785, c[17:], h[17:]); zm, r = (z0 + z1) / 2, (z0 - z1) / 2; a = np.linspace(.5, 1.5, 9) * np.pi; up_, dn = np.linspace(1, .80, 5), np.linspace(.80, 1, 5); ca = np.r_[up_, .785 + r * np.cos(a) * .9, dn]; ha = np.r_[np.interp(up_, c[:17][::-1], h[:17][::-1]), zm + r * np.sin(a), np.interp(dn, c[17:], h[17:])]; ca, ha = ca[:-1], ha[:-1]
    loft(b, [sec(y, ca, ha, g_) for y, g_ in sorted(ys(ya + .012, yb - .012))], DOPE, K("ail")); [lobox(b, (.10, .020, .016), sec(y, np.array([.775]), np.array([np.interp(.775, c[17:], h[17:]) - .004]))[0], I3, IRON, 6, .0005, .5) for y in (3.15, 3.96, 4.8)]
    for y in (3.55,): p = sec(y, np.array([.80]), np.array([np.interp(.80, c[17:], h[17:])]))[0]; lobox(b, (.030, .010, .09), p - Z * .045, I3, IRON, 6, .0005, .5); tube(b, [p - Z * .085, p + V(.42, 0, .012)], .005, IRON, 6, 5)
    # strut: two streamlined tubes from the foot to both spars
    f = FOOT * [0, 1, 1] - V(0, YH, ZW) + V(0, .040, 0); f = f * [1, s, 1]; ends = [sec(3.05, np.array([k]), np.array([np.interp(k, c[17:], h[17:])]))[0] for k in (.20, .652)]
    for i, e in enumerate(ends): d = unit(e - f); q = f + d * .03; sweep(b, [q, q + (e - q) * .5, e + d * .02], X, np.cross(d, X), [.050, .092, .060], [.030, .040, .032], GIRON, K("st", i), 14, 2.); lobox(b, (.11, .07, .024), e - Z * .006, I3, IRON, 6, .0006, .5)
    m = [f + (e - f) * .56 for e in ends]; sweep(b, m, Y, np.cross(unit(m[1] - m[0]), Y), .040, .020, GIRON, K("jr"), 10, 2.); lobox(b, (.075, .032, .050), f, I3, IRON, 7, .0006, .5)
    # root fittings, filler cap, lamp at the tip, pitot tube on the left wing, inspection plates
    for z in (-.028, .072): lobox(b, (.070, .070, .012), (0, s * .034, z + .001), I3, IRON, 8, .0005, .5)
    lobox(b, (.060, .05, .070), (XLE - XH - .35, s * .025, .05), I3, IRON, 8, .0005, .5); p = sec(.75, np.array([.30]), np.array([np.interp(.30, c[:17][::-1], h[:17][::-1])]))[0]; lathe(b, [(0, -.004), (.055, -.004), (.055, .006), (.040, .010), (.040, .022), (.034, .026), (0, .026)], p, Z, 20, BRASS, 5); tp = sec(5.79, np.array([.35]), np.array([.02]))[0]; lathe(b, [(0, 0), (.022, 0), (.024, .02), (.018, .045), (0, .056)], tp + Y * s * .010, Y * s, 14, GLASS, 5, closed=False); lathe(b, [(0, -.02), (.028, -.02), (.028, .006), (0, .006)], tp + Y * s * .008, Y * s, 14, BRASS, 6)
    for y in (1.6, 3.4): p = sec(y, np.array([.45]), np.array([np.interp(.45, c[17:], h[17:])]))[0]; lathe(b, [(0, 0), (.055, 0), (.055, .005), (0, .006)], p + Z * .001, -Z, 18, DOPE, K("ip", y))
    if s > 0: p = sec(4.2, np.array([.03]), np.array([-.012]))[0]; tube(b, [p - V(.05, 0, 0), p + V(.05, 0, -.01), p + V(.09, 0, -.05), p + V(.10, 0, -.09), p + V(.13, 0, -.10), p + V(.36, 0, -.10)], .0075, BRASS, 8, 5)
    zz = lambda y: y * dih; H = [[(XLE - XH - x * CH, s * y, zz(y) + z * CH) for y in (y0, y1) for x, z in ((0., .0), (.05, .055), (.30, .11), (.6, .09), (1., .004), (.6, -.012), (.15, -.045))] for y0, y1 in ((0., 2.9), (2.9, 5.1))] + [[(XLE - XH - x * CH, s * y, zz(y) + z * CH) for y, (x0, x1), k in ((5.1, (0, 1), 1.), (5.84, (.30, .62), .3)) for x in (x0, (x0 + x1) / 2, x1) for z in (.09 * k, -.035 * k)]]; H += [[tuple(p + X * a + Z * c_) for p in (f, e) for a in (-.045, .045) for c_ in (-.02, .02)] for e in ends]
    nm = "left" if s > 0 else "right"; return res(b, H, pivot=f"on the hinge line at the root of the {nm} wing, {ZW:.2f} m above the ground; the leading edge looks to +X", view=dict(az=-60 if s > 0 else -120, eye=1.0, fill=.80, ground_z=-ZW, target_z=-.4), close=dict(at=(.2, s * .9, -.1), dist=3.0, pitch=-12, az=-40),
        notes=f"The {nm} wing with its V strut and aileron, 5.85 m long, 1.75 m deep. To fold it back turn it by 90 degrees round Z ({'+' if s > 0 else '-'}90 in Blender, {'-' if s > 0 else '+'}90 yaw in Unreal): hinge and strut foot share one vertical line.", connections=[("body", (0, 0, 0), (0, -s, 0))])
def wing_left(seed): return wing(seed, 1)
def wing_right(seed): return wing(seed, -1)

def plane_propeller(seed):
    """Two-bladed wooden propeller with brass edges; turns about X."""
    b = PBuf(); R = 1.10; r = np.r_[.045, .09, .15, .24, .36, .50, .64, .78, .90, .99, 1.05, 1.085, R]; w = np.interp(r, [.045, .15, .36, .60, .85, 1.0, 1.06, 1.09, R], [.115, .125, .165, .180, .155, .120, .088, .052, .022]); t = np.interp(r, [.045, .15, .36, .7, R], [.090, .075, .044, .024, .008]); be = np.arctan(1.45 / (2 * np.pi * np.maximum(r, .16))); c, h = af(9, .12, .05); h = h / .085 * .5
    for k in (0, 1):
        M = rot("x", k * np.pi); sec = lambda i, c, h, o=0.: (lambda le, fr: A([V(0, 0, r[i]) + le * ((.42 - cc) * w[i]) + fr * hh * t[i] for cc, hh in zip(c, h)]) @ M.T)(V(math.sin(be[i]), -math.cos(be[i]), 0), V(math.cos(be[i]), math.sin(be[i]), 0)); loft(b, [sec(i, c, h) for i in range(len(r))], VARN, key_seed(seed, k), .35)
        ce, he = af(7, .12, .05, x1=.17); he = he / .085 * .5; loft(b, [sec(i, ce - .012, he * 1.0 + np.sign(he - he.mean()) * .0016 / t[i]) for i in range(7, len(r))], BRASS, key_seed(seed, "e", k), .3); ii = np.arange(7, 11); P = A([sec(i, np.array([.145]), np.array([np.interp(.145, c[:9][::-1], h[:9][::-1]) + .0022 / t[i]]))[0] for i in ii]); rivets(b, P, np.repeat((M @ X)[None], len(P), 0), .004, 5, BRASS)
    lathe(b, [(0, -.052), (.098, -.052), (.104, -.046), (.104, .046), (.098, .052), (0, .052)], (0, 0, 0), X, 30, VARN, key_seed(seed, "h")); [lathe(b, [(0, 0), (.088, 0), (.088, .008), (.082, .011), (0, .011)], X * s * .051, X * s, 28, STEELW, 6) for s in (-1, 1)]; [bolt(b, X * .062 + V(0, math.cos(a), math.sin(a)) * .062, X, .0105, 5) for a in np.arange(6) * np.pi / 3 + .3]; lathe(b, [(0, 0), (.034, 0), (.034, .020), (.026, .034), (0, .040)], X * .060, X, 18, BRASS, 7)
    b.xform(I3, X * .060); H = [[(x + .06, y, z) for x in (-.05, .05) for y in (-.10, .10) for z in sorted((s * .0, s * R))] for s in (-1, 1)]
    return res(b, H, pivot="on the shaft where the propeller meets the engine; turns about X", view=dict(az=-32, eye=.35, fill=.80, ground_z=-ZN), close=dict(at=(.05, 0, .55), dist=1.7, pitch=8, az=-25), notes="2.20 m across. For a running engine turn it about X or hide it behind a disc effect.", connections=[("shaft", (0, 0, 0), (-1, 0, 0))])

def wheel_chocks(seed):
    """Two wooden wedges on a rope, one before and one behind a wheel."""
    b = PBuf(); g = np.random.default_rng(seed)
    for s in (-1, 1): x = s * .185; w = .24; P = [(0, 0), (.21, 0), (.21, .030), (.035, .135), (0, .135)]; prism(b, P if s > 0 else [(-a, z) for a, z in P][::-1], (V(x, w / 2 * -1, .002), np.stack([X, Z, -Y], 1)), w, OILED, key_seed(seed, s), grime=.6); block(b, (.026, w + .012, .036), (x + s * .17, 0, .046), I3, GREEN, key_seed(seed, "b", s), r=.004, step=.06); lathe(b, [(.012, 0), (.024, 0), (.024, .006), (.012, .006)], (x + s * .075, -w / 2 - .001, .060), -Y, 14, IRON, 5)
    q = [(-.26, -.127, .062), (-.262, -.18, .040), (-.20, -.27, .012), (-.05, -.33, .010), (.10, -.30, .011), (.21, -.24, .012), (.262, -.18, .040), (.26, -.127, .062)]; tube(b, spline(q, 44), .0085, ROPE, 8, 6); [blob(b, p, (.017, .015, .017), ROPE, 5, 2, .15) for p in (q[0], q[-1])]
    return res(b, [box_hull(*sorted((s * .185, s * .40)), -.12, .12, 0, .10) for s in (-1, 1)], pivot="on the ground under the axle of the wheel; the wheel runs along X", view=small(.16, fill=1.15, up=.55), notes="Sized for the main wheels of Plane_Body (radius 0.325 m).", connections=[("wheel", (0, 0, 0), (0, 0, 1))])
def boarding_steps(seed):
    """Loose wooden steps for the left cabin door. They stand in front of the main wheel; a landing reaches back over the wheel leg to the door."""
    b = PBuf(); n, w, rise, go, D = 3, .50, .191, .24, .36; K = lambda *k: key_seed(seed, *k); zl = .765; xl = .66; yf = -D - go * n
    for i in range(n):
        z = rise * (i + 1); y0 = yf + go * i
        for j in range(2): beam(b, (-w / 2, y0 + go * (j + .5) / 2, z - .016), (w / 2, y0 + go * (j + .5) / 2, z - .016), go / 2 - .006, .032, OILED, K("t", i, j), **OK)
        beam(b, (-w / 2 + .05, y0 + .012, z - .032 - (rise - .036) / 2), (w / 2 - .05, y0 + .012, z - .032 - (rise - .036) / 2), .020, rise - .036, GREEN, K("r", i), **OK)
    beam(b, (-w / 2 + .05, -D + .012, zl - .032 - (rise - .036) / 2), (w / 2 - .05, -D + .012, zl - .032 - (rise - .036) / 2), .020, rise - .036, GREEN, K("r", n), **OK)
    for j in range(3): beam(b, (-w / 2, -D + D * (j + .5) / 3, zl - .016), (xl, -D + D * (j + .5) / 3, zl - .016), D / 3 - .006, .032, OILED, K("l", j), **OK)
    for s in (-1, 1):                                    # side boards, one per step, so that every outline stays convex
        for i in range(n + 1): z0, z1 = max(0, rise * i - .033), (rise * (i + 1) if i < n else zl) - .035; y0 = yf + go * i + .022; prism(b, [(y0, z0), (-.012, z0), (-.012, z1), (y0, z1)], (V(s * (w / 2 - .050) + .014, 0, 0), np.stack([Y, Z, X], 1)), .028, GREEN, K("s", s, i), grime=.5)
    for y in (-D + .055, -.045): beam(b, (w / 2 - .036, y, zl - .060), (xl - .02, y, zl - .060), .040, .055, GREEN, K("b", y), **OK); beam(b, (w / 2 - .030, y, .30), (xl - .10, y, zl - .092), .036, .040, GREEN, K("k", y), up=Y, **OK)
    beam(b, (xl - .030, -D + .02, zl - .060), (xl - .030, -.012, zl - .060), .024, .055, GREEN, K("e"), **OK)
    x = -w / 2 - .012; [rod(b, (x, y, z - .16), (x, y, z + .86), .013, IRON, 6, 9) for y, z in ((yf + .10, rise), (-.06, zl))]; tube(b, [(x, yf + .02, rise + .78), (x, yf + .10, rise + .86), (x, -D, zl + .82), (x, -.06, zl + .86), (x, .0, zl + .86)], .015, IRON, 9, 6)
    H = [[(x_, y, z) for x_ in (-w / 2, w / 2) for y, z in ((yf, 0), (yf, rise), (0, 0), (0, zl), (-D, zl))], box_hull(-w / 2, xl, -D, 0, zl - .10, zl), box_hull(x - .02, x + .02, yf + .05, 0, .3, zl + .86)]
    return res(b, H, pivot="on the ground at the edge that stands against the aeroplane; the steps climb towards +Y, the landing reaches to +X", view=small(.75, az=-140, fill=1.05), notes="For the left cabin door only: the steps stand in front of the main wheel, the landing reaches 0.41 m back over the wheel leg to the door. Landing 0.765 m, cabin floor of Plane_Body 0.92 m.", connections=[("door", (0, 0, 0), (0, 1, 0))])

# ---------------------------------------------------------------- the view from the pilot's seat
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
def cockpit_front(seed):
    """Instrument board, coaming, riveted green cowl and window posts as the pilot sees them. The origin is the pilot's eye."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); xd, wd = .66, .74; zt = lambda y: -.205 - .185 * (np.abs(np.asarray(y, float)) / wd) ** 2.1; Y_ = np.linspace(-wd, wd, 33); zb = -.72
    top_ = [(-y, float(zt(y))) for y in Y_]; prism(b, [(wd, zb), *top_[::1]][::1] + [(-wd, zb)] if False else [(-wd * 1.018, zb), (wd * 1.018, zb), *[(y * 1.018, float(zt(y))) for y in Y_[::-1]]], (V(xd, 0, 0), np.stack([-Y, Z, -X], 1)), .018, STOVE, K("bd"), grime=.7)
    for y in (-.47, -.175, .175, .47): beam(b, (xd - .0015, y, zb + .01), (xd - .0015, y, float(zt(y)) - .012), .0035, .0045, IRON, 5, up=X, **IK)
    instrument(b, 0, -.385, xd, .108, K(1), horizon=True, rim=.020); instrument(b, .285, -.405, xd, .088, K(2), hand=-2.05); instrument(b, -.285, -.405, xd, .088, K(3), hand=-.75); instrument(b, .560, -.500, xd, .095, K(4), hand=.4); instrument(b, -.560, -.500, xd, .095, K(5), hand=1.9)
    for y, r, h_, sp in ((.150, .050, .9, (-2., 2.)), (-.150, .050, -1.3, (-2., 2.)), (0., .046, .2, (-1.2, 1.2)), (.300, .040, 1.5, (-2., 2.))): instrument(b, y, -.590 if y != .3 else -.585, xd, r, K("s", y), hand=h_, ticks=9, span=sp, rim=.009)
    k0 = V(xd, -.330, -.600); lathe(b, [(0, 0), (.040, 0), (.040, .008), (.026, .014), (.022, .032), (.012, .038), (0, .040)], k0, -X, 22, BRASS, 6)
    for y, z in ((-.10, -.265), (.10, -.265), (-.125, -.265), (.125, -.265), (.40, -.335), (-.40, -.335), (.655, -.41), (-.655, -.41)): lathe(b, [(0, 0), (.012, 0), (.010, .005), (.005, .008), (0, .009)], (xd, y, z), -X, 12, BRASS, 5)
    a = [(y, z) for y in (-.70, -.49, -.45, -.195, -.155, .155, .195, .45, .49, .70) for z in (-.690, float(zt(y)) - .034)]; rivets(b, [(xd, y, z) for y, z in a], np.repeat((-X)[None], len(a), 0), .0058, 5, BRASS)
    for i, y in enumerate((-.045, 0, .045)): rod(b, (xd, y, -.678), (xd - .030, y, -.672), .0042, STEELW, 5, 7); lathe(b, [(0, 0), (.007, .002), (.008, .010), (0, .016)], (xd - .028, y, -.672), -X, 10, BRASS, 5, closed=False)
    # coaming: leather roll over the edge, dark deck to the windscreen, brass dome and cap
    C = np.stack([0 * Y_ + xd - .012, Y_, zt(Y_) + .006], 1); N = nrm_rows(np.cross(np.gradient(C, axis=0), X)); N = N * np.sign(N[:, 2:]); sweep(b, C, np.repeat(X[None], 33, 0), N, .064, .036, LEATHER, K("rl"), 12, 2.4, .5); G = np.stack([np.stack([0 * Y_ + x, Y_ * w, zt(Y_) + o], 1) for x, w, o in ((xd + .01, 1., .002), (xd + .12, 1.005, .006), (xd + .235, 1.01, .000))], 1); slab_grid(b, G if np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0])[2] > 0 else G[:, ::-1], .006, STOVE, K("dk"), grime=.6)
    zd = float(zt(0)) + .008; lathe(b, [(0, 0), (.060, 0), (.060, .010), (.052, .014), (.050, .024), (.054, .028), (.050, .046), (.036, .064), (.018, .074), (0, .076)], (xd + .10, 0, zd), Z, 32, BRASS, 6, grime=.4); lathe(b, [(0, 0), (.034, 0), (.034, .020), (.030, .025), (.024, .025), (.022, .020), (0, .020)], (xd + .10, -.245, float(zt(.245)) + .008), Z, 26, BRASS, 7)
    b_ = [V(xd - .010, y, float(zt(y)) + .0445) for y in (.275, .365)]; d_ = unit(b_[1] - b_[0]); n_ = unit(np.cross(X, d_)); beam(b, b_[0], b_[1], .020, .006, BRASS, 5, up=n_, **IK); [lathe(b, [(0, 0), (.0070, 0), (.0066, .0030), (.0035, .0050), (0, .0055)], b_[0] + (b_[1] - b_[0]) * q + n_ * .0025, n_, 12, BRASS, 5) for q in (.16, .84)]       # small screwed plate on the leather
    # cowl ahead of the screen: arched sheets with lapped seams
    X_ = np.linspace(xd + .22, 2.05, 9); fw = lambda x: np.interp(x, [.88, 1.4, 2.05], [.745, .735, .67]); fz = lambda x: np.interp(x, [.88, 1.2, 1.7, 2.05], [-.262, -.260, -.276, -.302]); cw = lambda x, v, o=0.: V(x, (fw(x) + o) * math.sin(v * 1.45) / math.sin(1.45), fz(x) + o - (.32 + .08 * (x - .88)) * (1 - math.cos(v * 1.45)) / (1 - math.cos(1.45))); vs = np.linspace(-1, 1, 25)
    e = [-1, -.62, -.21, .21, .62, 1]; xs = [.88, 1.26, 1.66, 2.05]
    for i in range(3):
        for j in range(5): Xk, vk = np.linspace(xs[i] + .0012, xs[i + 1] - .0012, 4), np.linspace(e[j] + .0016, e[j + 1] - .0016, 7); skin(b, [[cw(x, v, .002 * ((i + j) % 2)) for v in vk] for x in Xk], GIRON, K("cw", i, j), .004, out=(1.4, 0, -1.2))
    skin(b, [[cw(x, v, -.007) for v in vs] for x in X_], STOVE, K("cu"), .003, out=(1.4, 0, -1.2)); Nw = lambda p: unit(p - V(p[0], 0, -.95)); PP = [cw(x, v, .004) for x0 in xs[1:3] for x in (x0 - .018, x0 + .018) for v in np.linspace(-.97, .97, 41)] + [cw(x, v + dv, .004) for v in e[1:-1] for dv in (-.026, .026) for x in np.linspace(.92, 2.0, 25)]; rivets(b, PP, [Nw(p) for p in PP], .0045, 6, GIRON)
    # window frame: posts, header with its brass fitting, side sills, gussets with bolts
    pk = {**IK, "step": .10}
    for s in (-1, 1):
        p0, p1 = V(xd + .20, s * .735, float(zt(.735)) + .0), V(.20, s * .52, .46); d = unit(p1 - p0); nn = unit(np.cross(d, Y * s)); beam(b, p0 - d * .03, p1 + d * .03, .055, .012, GIRON, K("p", s), up=nn, **pk); beam(b, p0 - d * .02 + nn * .020, p1 + nn * .020, .014, .045, GIRON, K("q", s), up=nn, **pk); L_ = np.linalg.norm(p1 - p0); [bolt(b, p0 + d * L_ * q + np.cross(d, nn) * .0165 * e_ - nn * .006, -nn, .0068, 5) for q in np.linspace(.06, .95, 9) for e_ in (-1, 1)]
        for q in (.30, .52): c = p0 + d * L_ * q - nn * .008 - np.cross(d, nn) * s * .0; lathe(b, [(0, 0), (.012, 0), (.012, .010), (.007, .013), (.007, .020), (0, .021)], c, -nn, 14, BRASS, 6)
        q0, q1 = p0 + V(-.02, 0, .004), V(-.42, s * .74, -.345); beam(b, q0, q1, .060, .016, GIRON, K("s", s), up=Y, **pk); beam(b, q0 + V(0, 0, .030), q1 + V(0, 0, .030), .020, .046, GIRON, K("t", s), up=Y, **pk); [bolt(b, q0 + (q1 - q0) * q + V(0, -s * .008, .0), -Y * s, .0062, 5) for q in np.linspace(.07, .95, 8)]
        skin(b, [[V(x, s * .748, z) for z in (-.72, -.55, -.375)] for x in np.linspace(xd + .05, -.42, 5)], GIRON, K("w", s), .006, out=(0, 0, -.5)); beam(b, V(.24, s * .52, .46), V(-.42, s * .56, .47), .055, .016, GIRON, K("u", s), up=Y, **pk)
        g_ = [p0 + V(-.015, -s * .012, .02) + d * .0, p0 - V(.13, s * .010, -.020), p0 + d * .13 - nn * .012]
        for m in range(3): bolt(b, g_[m] + (sum(g_) / 3 - g_[m]) * .28 - Y * s * .002, -Y * s, .0062, 5)
    beam(b, (.20, -.56, .475), (.20, .56, .475), .075, .018, GIRON, K("h"), up=Z, **pk); beam(b, (.225, -.55, .450), (.225, .55, .450), .012, .050, GIRON, K("h2"), up=Z, **pk); [bolt(b, (.185, y, .4655), -Z, .0068, 5) for y in np.linspace(-.50, .50, 9)]
    lathe(b, [(0, 0), (.026, 0), (.026, .010), (.016, .014), (.014, .036), (.022, .042), (.024, .070), (.018, .078), (0, .080)], (.19, .06, .4655), -Z, 18, BRASS, 7); lathe(b, [(0, 0), (.055, 0), (.055, .006), (.030, .012), (0, .012)], (.19, .06, .466), -Z, 22, GIRON, 7)
    return res(b, [box_hull(xd - .01, xd + .24, -.75, .75, -.72, -.21), box_hull(.88, 2.05, -.62, .62, -.72, -.27)], pivot="the pilot's eye: put the piece at the camera; the view goes along +X", view=dict(az=180, eye=0., fill=1.25, ground=False, refs=False, lens=18, bounds=((.5, -.01, -.5), (1.5, .01, 0.)), target_z=-.231), close=dict(at=(.62, -.12, -.36), dist=.72, pitch=26, az=168),
               notes="For the view from the seat only: no glass, no back sides, no floor. The strokes on the dials carry no figures. The hands are fixed; the horizon does not move.", connections=[("eye", (0, 0, 0), (1, 0, 0))])
