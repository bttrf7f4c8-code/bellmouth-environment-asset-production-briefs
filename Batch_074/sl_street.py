"""Street of the concept picture: washing at the arcade of the public fountain, and the handcart with melons."""
from sl_base import *
from sl_paint import WLIN, WLINB
import orra_market as om
from orra_core import register_material, finish, fbm
CAT = "Lighting and street furniture"

# ------------------------------------------------------------------ melon: skin above, cut face below
FACE = (.25, .25, .235)                                                                      # middle and radius of the cut face in the map
def tex_melon(out, n=1024):
    """Upper half: striped skin, round the fruit along U, from pole to pole along V. Lower left: the cut face, red with seeds, pale rind and green edge."""
    i, j = np.mgrid[0:n, 0:n]; u, v = (j + .5) / n, 1 - (i + .5) / n; lo, mid, fine = fbm(n, 6, 6, 4, 7101), fbm(n, 40, 40, 4, 7102), fbm(n, 220, 220, 2, 7103); N = 11
    t = np.clip((v - .5) * 2, 0, 1); q = u * N + .16 * np.sin(2 * np.pi * (t * 3 + lo)) + .30 * mid + .10 * fine; d = np.abs(q % 1 - .5) * 2; w = .44 + .22 * lo * np.sin(np.pi * t); dark = sstep(w + .16, w - .10, d); vein = sstep(.74, .90, 1 - np.abs(fbm(n, 60, 44, 4, 7104)) * 3.2) * (1 - dark)
    lt, dk = A([.565, .620, .400]), A([.150, .235, .135]); rgb = lt * (1 + .16 * mid + .10 * fine)[..., None] * (1 - dark)[..., None] + dk * (1 + .28 * mid)[..., None] * dark[..., None]; rgb = rgb * (1 - .45 * vein)[..., None]; pole = sstep(.10, 0, np.minimum(t, 1 - t)); rgb = rgb * (1 - .5 * pole)[..., None] + A([.56, .55, .34]) * (.5 * pole)[..., None]; H = .05 * fine + .10 * mid; R_ = .34 + .10 * mid + .06 * dark
    x, y = (u - FACE[0]) / FACE[2], (v - FACE[1]) / FACE[2]; r, a = np.hypot(x, y), np.arctan2(y, x); k = r + .012 * np.sin(3 * a + 1) + .010 * mid; red = A([.690, .255, .205]) * (1 + .16 * mid + .12 * fine)[..., None] * (1 + .12 * sstep(.45, .05, k))[..., None]; heart = sstep(.5, .9, np.cos(3 * a + .4)) * sstep(.10, .30, k) * sstep(.62, .45, k); red = red * (1 - .16 * heart)[..., None] + A([.86, .52, .44]) * (.16 * heart)[..., None]
    pale, skin = A([.790, .815, .640]), A([.200, .300, .165]); f = red; m = sstep(.845, .915, k)[..., None]; f = f * (1 - m) + pale * (1 + .06 * mid)[..., None] * m; m = sstep(.955, .972, k)[..., None]; f = f * (1 - m) + skin * m; Hf = .14 * mid + .10 * fine; Rf = .30 + .10 * mid
    g = np.random.default_rng(7105)
    for ring, m_, L in ((.50, 19, .034), (.63, 26, .037), (.735, 21, .032)):
        for s_ in range(m_):
            c = (s_ + g.uniform(-.3, .3)) * 2 * np.pi / m_; q0 = ring + g.normal(0, .020); px, py = q0 * math.cos(c), q0 * math.sin(c); dx, dy = x - px, y - py; al, ac = dx * math.cos(c) + dy * math.sin(c), -dx * math.sin(c) + dy * math.cos(c); tt = np.clip(al / L * .5 + .5, 0, 1); e = np.hypot(al / L, ac / (.0165 * (.35 + .75 * tt))); halo = sstep(1.7, 1.0, e) * .35; f = f * (1 - halo)[..., None] + A([.66, .30, .23]) * halo[..., None]; sd = sstep(1.04, .92, e); f = f * (1 - sd)[..., None] + A([.135, .090, .070]) * (1 + .4 * sstep(.6, .2, np.hypot(al / L, ac / .009)))[..., None] * sd[..., None]; Hf = Hf + .9 * sd * np.clip(1 - e ** 2, 0, 1); Rf = Rf * (1 - sd) + .22 * sd
    low = v < .5; rgb = np.where(low[..., None], np.where((u < .5)[..., None], f, pale * np.ones(3)), rgb); H = np.where(low, Hf, H); R_ = np.where(low, Rf, R_); finish(out, "MelonSkins", .5, np.clip(rgb, 0, 1).astype(np.float32), H.astype(np.float32), np.clip(R_, .15, .9).astype(np.float32))
MELON = register_material("M_BM_MelonSkins", 1., tex_melon)
def melon(b, L=.33, R=.118, seed=0, M=None, t=(0, 0, 0), th=(0., 2 * math.pi), s0=-1., s1=1., nu=34, nv=20, stalk=True):
    """Melon with its long axis along X (or a part of it: th = sector round the axis, s0 = plane of a cut across, -1 = whole)."""
    M = np.eye(3) if M is None else M; t = A(t, float); g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3); u0 = g.random(); C = lambda n: np.tile([0., 0., .12, g.random()], (n, 1)); whole = th[1] - th[0] > 6.28; inner = []
    def pt(s, a, k=1.): r = R * np.sqrt(np.clip(1 - s * s, 0, 1)) ** .92; P = np.stack([s * L / 2, r * np.cos(a) * k, r * np.sin(a) * k], -1); sh = P.shape; n_ = noise3(P.reshape(-1, 3) * 7 + o, 11).reshape(sh[:-1]); P = P * (1 + .016 * n_ * (k > .99))[..., None]; P[..., 0] -= .010 * np.sign(s) * np.exp(-((1 - np.abs(s)) / .02)); return P
    mid = A([(max(s0, -1) + s1) / 2 * L / 2, 0, 0]) if whole else pt(A((max(s0, -1) + s1) / 2), A((th[0] + th[1]) / 2), .45)
    def patch(P, uv):
        m, k = P.shape[:2]; I = np.arange(m * k).reshape(m, k); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); V = P.reshape(-1, 3); nn = np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]); c = V[F].mean(1) - mid; F = F[:, ::-1] if (nn * c).sum() < 0 else F; b.add(V @ M.T + t, F, uv.reshape(-1, 2)[F], C(len(V)), MELON)
    e = np.linspace(math.asin(s0 * .9995), math.asin(s1 * .9995), nv); ss = np.sin(e); na = nu if whole else max(5, int(nu * (th[1] - th[0]) / 6.283)); aa = np.linspace(*th, na + 1); SS, AA = np.meshgrid(ss, aa, indexing="ij"); patch(pt(SS, AA), np.stack([AA / (2 * np.pi) + u0, .75 + .245 * SS], -1)); fc = lambda y, z: np.stack([FACE[0] + FACE[2] * .985 * y, FACE[1] + FACE[2] * .985 * z], -1); kk = np.linspace(.001, 1, 9)
    if s0 > -.99: P = np.stack([pt(np.full(na + 1, s0), aa) * A([1, k, k]) + A([.0012 * math.sin(k * 9), 0, 0]) * (k < .99) for k in kk]); r0 = math.sqrt(1 - s0 * s0) ** .92; patch(P, np.stack([fc(k * np.cos(aa), k * np.sin(aa)) for k in kk]))
    if not whole:
        for a in th: E = pt(ss, np.full(nv, a)); P = np.stack([E * A([1, k, k]) for k in kk]); r = np.sqrt(np.clip(1 - ss ** 2, 0, 1)); patch(P, np.stack([fc(k * r, ss) for k in kk]))
    if stalk and s1 > .99: q = path(seed, [(L / 2 - .014, 0, 0), (L / 2 + .012, .002, .004), (L / 2 + .030, .010, .012)], .001, 7); tube(b, q @ M.T + t, np.interp(np.linspace(0, 1, 7), [0, .3, 1], [.0060, .0034, .0040]), TIMBER, 7, seed)
    return b
def melon_load(seed):
    b = PBuf(); g = np.random.default_rng(seed); zf = .575; k = 0
    def put(x, y, z, R, yaw, top=False): nonlocal k; k += 1; melon(b, R * g.uniform(2.65, 2.95), R, key_seed(seed, "m", k), rot("z", math.pi / 2 * g.choice([-1, 1]) + yaw) @ rot("x", g.uniform(0, 6.28)), (x, y, z), nu=36 if top else 26, nv=22 if top else 16)
    st = .236
    for i in range(5): [put(-.640 + st * i, e * .188 + g.normal(0, .006), zf + .113, .1155, g.normal(0, .03)) for e in (-1, 1)]
    for i in range(4): [put(-.522 + st * i, e * .176 + g.normal(0, .010), zf + .113 + .203, .115 + g.uniform(-.003, .003), g.normal(0, .07), True) for e in (-1, 1)]
    put(-.405, -.02, zf + .519, .114, .16, True); put(-.165, .06, zf + .519, .116, -.10, True); put(.070, -.05, zf + .518, .112, .24, True)
    om.sack(b, (.575, 0, zf), .70, .34, .235, key_seed(seed, "sack"), math.pi / 2)
    M = rot("z", 1.95) @ rot("y", -.42); melon(b, .33, .117, key_seed(seed, "h"), M, (.600, -.085, zf + .315), s0=0., nu=44, nv=14); melon(b, .32, .115, key_seed(seed, "w"), rot("z", .35) @ rot("x", math.radians(-90 - 33)), (.545, .170, zf + .335), th=(0., math.radians(66)), nu=44, nv=20, stalk=False)
    return res(b, [box_hull(-.77, .42, -.37, .37, zf, .99), box_hull(-.58, .22, -.28, .28, .99, 1.20), box_hull(.41, .75, -.35, .35, zf, .82)], pivot="same as the handcart ORRA-0401 (on the ground under the axle): put both at one place with one yaw", view=dict(small(.86, 52, .84, .55), az=-112, ground=False), close=dict(at=(.45, -.10, .92), dist=.95, az=-108, pitch=22), notes="Load for the handcart ORRA-0401: 21 striped melons, one cut in half, a wedge and a jute sack. Made to lie on the floor of that cart (z = 0.575 m).")
def melon_cut(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); prism(b, superell(.235, .150, 7., 48), (A([0, 0, .020]), X3), .020, OILED, s("bd"), grime=.45); z = .020
    melon(b, .33, .117, s("h"), rot("z", 2.02) @ rot("y", -.30), (-.105, .030, z + .1105), s0=0., nu=48, nv=16)
    melon(b, .33, .117, s("w"), rot("z", -.55) @ rot("x", math.radians(-90 - 29)), (.105, -.030, z + .1135 * math.cos(math.radians(29)) + .0135), th=(0., math.radians(58)), s0=0., nu=52, nv=14, stalk=False)
    knife(b, (.040, .112, z), 2.95, .29, s("k"))
    g = np.random.default_rng(seed); [blob(b, (g.uniform(-.02, .20), g.uniform(-.12, .02), z + .0012), (.0042, .0026, .0013), STOVE, s("seed", i), 1, .1, R=rot("z", g.uniform(0, 6))) for i in range(13)]
    return res(b, [box_hull(-.235, .235, -.15, .15, 0, z), box_hull(-.24, .01, -.08, .16, z, .23), box_hull(.02, .22, -.12, .07, z, .13)], pivot=TB, view=tb_view(.11, 62, .82, .30), close=dict(at=(.0, -.02, .10), dist=.55, az=-98, pitch=24), notes="Melon cut open on a board: one half and a wedge, with a knife and a few seeds. For a stall or a kitchen table.")

# ------------------------------------------------------------------ washing
def folds(seed, R, n, hmin=.012, hmax=.034):
    """Height of a crumpled cloth: n curved ridges with one steep and one soft side."""
    g = np.random.default_rng(seed); K = [(g.uniform(-R, R, 2) * .8, g.uniform(0, 6.28), g.uniform(-4, 4), g.uniform(hmin, hmax), g.uniform(.011, .024), g.uniform(.10, .26)) for _ in range(n)]
    def f(x, y):
        z = 0. * x
        for c, a, k, h, w, l in K: dx, dy = x - c[0], y - c[1]; s_, d = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a); d = d - k * s_ ** 2 * .5; e = np.where(d > 0, d / w, -d / (w * 2.3)); z = z + h * np.exp(-e ** 1.6) * np.exp(-(s_ / l) ** 4)
        return .055 * np.tanh(z / .055)                                                       # crossing folds do not pile up to peaks
    return f
def washing(b, R, z0, dome, mat, seed, c=(0, 0), k=1., n=30, tuck=.06, th=.0040):
    """Heap of crumpled linen over a round opening, its border tucked in."""
    F = folds(seed, R, n); a = np.linspace(0, 2 * np.pi, 121); r = np.r_[.004, np.linspace(.03, 1, 40)]; ph = np.random.default_rng(seed).uniform(0, 6, 3); f = lambda x, y: z0 + dome * (1 - np.clip(np.hypot(x - c[0], (y - c[1]) / k) / R, 0, 1) ** 2.4) + F(x - c[0], y - c[1]) - tuck * sstep(.78, .98, np.hypot(x - c[0], (y - c[1]) / k) / R); G = np.zeros((len(a), len(r), 3))
    for j, q in enumerate(r): rr = R * q * (1 + .035 * np.sin(5 * a + ph[0]) * q + .02 * np.sin(11 * a + ph[1]) * q); x, y = c[0] + rr * np.cos(a), c[1] + rr * np.sin(a) * k; G[:, j] = np.stack([x, y, f(x, y)], 1)
    G[-1] = G[0]; slab_grid(b, G[:, ::-1] if np.cross(G[1, 5] - G[0, 5], G[0, 6] - G[0, 5])[2] < 0 else G, th, mat, seed, grime=.12); return f
def over_rim(b, f, a, R, H, W, r0, fall, mat, seed, th=.0042, k=1., out=.012):
    """Cloth that lies on the heap f and hangs over the rim (radius R, height H) in the direction a."""
    g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4); er, et = A([math.cos(a), math.sin(a) * k, 0]), A([-math.sin(a), math.cos(a), 0]); S1 = R - r0; S2 = S1 + .06; n = 44; ss = np.r_[np.linspace(0, S1, 18), np.linspace(S1, S2, 7)[1:], np.linspace(S2, S2 + fall, 18)[1:]]; G = np.zeros((n, len(ss), 3)); us = np.linspace(-1, 1, n)
    for i, u in enumerate(us):
        L = 1 + .10 * math.sin(u * 2 + ph[0])
        for j, s in enumerate(ss):
            q = min(1., s / S1); w = W / 2 * (1 - .28 * min(1., s / S2) ** 2 - .10 * max(0., (s - S2) / fall)); fo = math.sin(u * 7.5 + ph[1] + 1.2 * math.sin(s * 9)) ; am = .011 + .011 * min(1., s / S2)
            if s <= S1: r = r0 + s; p = er * r + et * u * w; z = f(p[0], p[1]); z = H + .012 + .010 * math.log1p(math.exp(min(60., (z - H - .012) / .010))) * (1 - float(sstep(.70, 1, A(q)))); G[i, j] = (p[0], p[1], z + .006 + am * (1 + fo) * .5)
            elif s <= S2: t = (s - S1) / (S2 - S1) * math.pi / 2; rr = .030 + am * (1 + fo) * .5; r = R + (rr + out - .012) * math.sin(t); p = er * r + et * u * w; G[i, j] = (p[0], p[1], H - .012 + rr * math.cos(t) - .006 * t)
            else: d = (s - S2) * L; r = R + .018 + out + am * (1 + fo) * .5 * (1 + .5 * d / fall) - .02 * d; p = er * r + et * u * w * (1 + .10 * d / fall); G[i, j] = (p[0], p[1], H - .022 - d)
    n0 = np.cross(G[1, 3] - G[0, 3], G[0, 4] - G[0, 3]); slab_grid(b, G if n0[2] > 0 else G[::-1], th, mat, seed, grime=.15); return b
def hoop(b, p, w, h, seed, tx=Y, lean=0., r=.0075):
    """Twisted basket handle standing on the rim."""
    a = np.linspace(-.35, math.pi + .35, 41); C_ = np.stack([w / 2 * np.cos(a), 0 * a, h * np.sin(a)], 1) * A([1.03, 1, 1]); T = nrm_rows(np.gradient(C_, axis=0)); N = np.cross(T, Y); B = np.repeat(A([[0, 1., 0]]), len(a), 0); M = np.stack([A(tx, float), np.cross(Z, tx), Z], 1) @ rot("x", lean)
    for k in range(3): q = a * 9 + k * 2.094; tube(b, (C_ + (N * np.cos(q)[:, None] + B * np.sin(q)[:, None]) * r) @ M.T + A(p, float), r * .92, WILLOW, 7, key_seed(seed, k))
def wash_basket(seed, R=.295, H=.36, big=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); E = np.stack([R * np.cos(t := np.arange(120) * 2 * np.pi / 120), R * .86 * np.sin(t)], 1); weave_form(b, E, lambda t: .80 + .20 * np.asarray(t) ** .7, H, s("w"), 36, .0072); [hoop(b, (e * (R - .002), 0, H - .010), .150, .115, s("h", e), Y, e * -.10) for e in (-1, 1)]
    f = washing(b, R * .93, H - .035, .085, WLIN, s("white"), k=.86, n=34); over_rim(b, f, -.95, R * .955, H + .008, .30, .085, .235, WLINB, s("blue"), k=.90); over_rim(b, f, 2.35, R * .955, H + .008, .22, .12, .085, WLIN, s("tip"), k=.90)
    return b, f
def basket_a(seed):
    b, _ = wash_basket(seed); return res(b, [disc_hull(.30, 0, .46, 12)], pivot="middle of the bottom, on the ground", view=dict(small(.24, 54, .84, .55), az=-70), close=dict(at=(.10, -.20, .38), dist=.62, az=-62, pitch=24), notes="Round washing basket with two twisted handles, heaped with clean linen; a blue cloth hangs over the rim. 0.60 m across, 0.47 m high.")
def basket_b(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); a, c, H = .335, .225, .235; E = superell(a, c, 2.6, 120); weave_form(b, E, lambda t: .84 + .16 * np.asarray(t) ** .7, H, s("w"), 38, .0068); [hoop(b, (e * (a - .002), 0, H - .010), .125, .085, s("h", e), Y, e * -.12) for e in (-1, 1)]; g = np.random.default_rng(seed); z = .025
    for i, (x, y, w, d, n, mat, yaw) in enumerate(((-.130, .0, .205, .255, 6, WLIN, .03), (.108, .0, .215, .245, 5, WLINB, -.05), (-.135, .0, .215, .270, 4, STRIPE, -.04), (.112, .0, .225, .265, 5, WLIN, .04), (-.02, .0, .27, .29, 3, WLIN, .12))):
        z0 = z if i < 2 else (.175 if i < 4 else .285); h = .148 if i < 2 else (.108 if i < 4 else .070); hh = h / n
        for k in range(n):                                                                   # each folded piece is a flat closed loop with a rounded fold in front
            t = hh * .86; W_, D_ = w * g.uniform(.95, 1.), d * g.uniform(.95, 1.); th_ = np.linspace(-np.pi / 2, np.pi / 2, 7); prof = [(D_ / 2, .0)] + [(-D_ / 2 + t / 2 - t / 2 * math.cos(q), t / 2 + t / 2 * math.sin(q)) for q in th_] + [(D_ / 2, t)]; xs = np.linspace(-W_ / 2, W_ / 2, 9); wob = g.uniform(0, 6); G = A([[(x_, y_, z_ + .0022 * math.sin(x_ * 22 + wob) * (z_ > 0)) for y_, z_ in prof] for x_ in xs]); q = PBuf(); slab_grid(q, G[::-1], .0030, mat, s("f", i, k), grime=.12); sheet(q, A([[(x_, y_, t * .5 + .0015 * math.sin(x_ * 22 + wob)) for y_ in np.linspace(-D_ / 2 + t * .5, D_ / 2 - .002, 3)] for x_ in xs * .985]), mat, s("g", i, k), t * .72, grime=.2); b.merge(q.xform(rot("z", yaw + g.normal(0, .02)), A([x, y, z0 + hh * k])))
    return res(b, [box_hull(-a, a, -c, c, 0, H), box_hull(-.27, .24, -.15, .15, H, .36)], pivot="middle of the bottom, on the ground", view=dict(small(.18, 56, .84, .45), az=-112), close=dict(at=(-.06, -.10, .27), dist=.55, az=-112, pitch=26), notes="Oval washing basket with folded linen, white, slate blue and striped, ready to be carried home. 0.68 x 0.46 m.")
LN = dict(L=2.48)
def wash_line(seed):
    b = PBuf(); L = LN["L"]; g = np.random.default_rng(seed); zf = lambda x: -.075 * 4 * (x / L) * (1 - x / L); X_ = np.linspace(.062, L - .062, 60)
    for e, x in ((1, 0.), (-1, L)): block(b, (.007, .060, .100), (x + e * .0035, 0, 0), mat=IRON, seed=seed + e, **IK); [bolt(b, (x + e * .007, 0, z), (e, 0, 0), .0055, key_seed(seed, e, z)) for z in (-.034, .034)]; tube(b, path(0, [(x + e * .004, 0, .006), (x + e * .030, 0, .004), (x + e * .052, 0, .012), (x + e * .058, 0, .001), (x + e * .050, 0, -.009), (x + e * .036, 0, -.006)], 0, 22), .0040, IRON, 9, seed + 2); wrap(b, (x + e * .070, 0, zf(.070)), X, .0062, .0040, 5, .0078, key_seed(seed, "w", e))
    tube(b, np.stack([X_, 0 * X_, zf(X_) ], 1), .0045, ROPE, 7, seed + 3)
    def hang(x0, w, lf, lb, mat, sd, blow, nf):
        h = np.random.default_rng(sd); ph = h.uniform(0, 6, 5); r = .0068; ar = np.linspace(0, np.pi, 7); S_ = [(1, d) for d in np.linspace(lf, .0, 26)] + [(0, t) for t in ar[1:-1]] + [(-1, d) for d in np.linspace(0, lb, 12)]
        def fn(u, k, v):
            x = x0 + w * u; zt = zf(x)
            if k == 0: return (x, -r * math.cos(v), zt + r * math.sin(v))
            d = v; q = min(1., d / .25); fold = math.sin(u * nf * 6.283 + ph[0] + .5 * math.sin(d * 3)) * (.010 + .034 * (d / 1.0)) * q; bl = blow * (d / lf) ** 1.35 * (1 + .30 * math.sin(u * 4.2 + ph[1])) + .035 * math.sin(d * 5.5 + ph[2] + 2 * u) * q * (d / 1.0); lift = .22 * blow * (d / lf) ** 2; return (x + .018 * math.sin(d * 4 + ph[3]) * d + (.5 - u) * .05 * d, -k * r + (fold + bl if k > 0 else .55 * (fold + bl) + .010 * q + .012 * d), zt - d + lift + .008 * math.sin(u * 5 + ph[4]) * (d > lf * .97))
        G = A([[fn(u, k, v) for k, v in S_] for u in np.linspace(0, 1, 57)]); slab_grid(b, G[::-1], .0030, mat, sd, grime=.10)
        for u in ((.03, .5, .97) if w > .5 else (.05, .95)): x = x0 + w * u; z = zf(x); [beam(b, (x, q * .0135, z - .044), (x, q * .0100, z + .036), .0115, .0062, WILLOW, key_seed(sd, u, q), up=Y, r=.0015, step=.03, amp=0.) for q in (-1, 1)]; wrap(b, (x, 0, z + .0145), Z, .0150, .0010, 3, .0024, key_seed(sd, "s", u))
    hang(.215, .74, 1.16, .52, WLIN, seed + 11, -.17, 2.3); hang(1.03, .43, .66, .46, WLINB, seed + 12, -.10, 1.7); hang(1.55, .70, 1.06, .60, WLIN, seed + 13, -.20, 2.6)
    return res(b, (), pivot="wall plate at the left end of the line (x = 0), the wall looks to +X; the other plate sits at x = 2.48", view=dict(small(-.52, 46, .84, .20), az=-112, ground=False), close=dict(at=(1.05, -.02, -.10), dist=1.0, az=-112, pitch=-4), connections=[("wall_left", (0, 0, 0), (-1, 0, 0)), ("wall_right", (L, 0, 0), (1, 0, 0))], notes="Washing line between two walls 2.48 m apart: that is the clear width of the arcade ORRA-1241. Two white sheets and a blue cloth, held by six pegs, blown a little to one side. Hang it at 2.1 to 2.4 m. No collision; people walk through.")
ROWS = [
    (401, "HandcartLoad_Melons", melon_load), (364, "Melon_CutOnBoard", melon_cut), (320, "WashBasket_HeapedLinen", basket_a), (320, "WashBasket_FoldedLinen", basket_b), (277, "WashLine_ThreeSheets", wash_line),
]
