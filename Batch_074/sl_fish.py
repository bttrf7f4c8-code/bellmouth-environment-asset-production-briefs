"""Mackerel, ice splinters and bladder weed for the fish market of the concept picture."""
from sl_base import *

# ------------------------------------------------------------------ textures
def tex_mackerel(out, n=2048):
    """Skin of one fish. Upper 64 %: side of the body, u = nose to tail, v = belly (bottom) to back (top). Bottom strip: fin with rays (left), eye (right)."""
    y, x = np.mgrid[0:n, 0:n] / n; v = 1 - y; s = np.clip((v - .36) / .64, 0, 1); lo, mid, fine = fbm(n, 5, 9, 5, 7411), fbm(n, 36, 60, 4, 7412), fbm(n, 300, 200, 2, 7413); O = np.ones((n, n, 3), np.float32); c = lambda *q: col(*q) * O
    row = np.floor(s * 58); sc = np.abs(np.sin(np.pi * (x * 120 + .5 * (row % 2)))) * np.abs(np.sin(np.pi * (s * 58 % 1)))
    edge = .490 + .022 * lo + .010 * np.sin(2 * np.pi * x * 7); back = sstep(-.030, .045, s - edge); rgb = mix(c(.86, .855, .825), c(.700, .730, .735), sstep(.12, .36, s + .05 * lo)); rgb = mix(rgb, c(.800, .745, .690), .55 * sstep(.09, .02, np.abs(s - .37 - .03 * lo))); rgb = mix(rgb, c(.500, .600, .615), .70 * sstep(.09, .01, np.abs(s - edge + .035)))
    top = mix(c(.120, .265, .335), c(.060, .150, .215), sstep(.58, .92, s + .06 * lo)); rgb = mix(rgb, top, back)
    w = x * 31 + .34 * np.sin(2 * np.pi * (s * 4.6 + .5 * lo + .15 * np.floor(x * 31))) + 1.1 * (s - .6) + .55 * lo + .25 * np.sin(2 * np.pi * x * 3.3); k = np.floor(w); r = np.random.default_rng(7414).random(80); low = .520 + .085 * r[np.clip(k.astype(int) % 80, 0, 79)]; bar = sstep(.10, .34, np.sin(2 * np.pi * w) + .22 * mid) * sstep(low - .012, low + .022, s) * sstep(.225, .275, x + .05 * lo); rgb = mix(rgb, c(.018, .042, .068), .88 * bar)
    head = sstep(.232, .205, x + .025 * np.cos((s - .45) * 5)); rgb = mix(rgb, mix(c(.780, .770, .700), c(.085, .185, .235), sstep(.52, .68, s + .06 * lo)), .86 * head); rgb = mix(rgb, c(.700, .640, .470), .5 * head * sstep(.16, .04, np.hypot((x - .150) * 2.2, s - .47)))
    arc = lambda x0, b_, w_: sstep(w_, w_ * .25, np.abs(x - x0 - b_ * np.cos((s - .46) * 4.4) + b_)) * sstep(.10, .16, s) * sstep(.86, .78, s); g1, g2 = arc(.232, .052, .0036), arc(.170, .030, .0020); mouth = sstep(.0085, .0025, np.abs(s - .47 + 1.35 * x)) * sstep(.092, .084, x); nos = sstep(.0075, .004, np.hypot((x - .062), (s - .640) * .16)); rgb = mix(rgb, c(.085, .080, .080), .80 * g1 + .45 * g2 * (1 - g1)); rgb = mix(rgb, c(.06, .05, .05), np.clip(.85 * mouth + .8 * nos, 0, 1)); rgb = mix(rgb, c(.10, .11, .12), .8 * sstep(.0245, .0200, np.hypot(x - .106, (s - .625) * .135)))
    rgb = rgb * (1 + .10 * lo + .07 * mid + .05 * fine + .10 * (sc - .4) * (1 - head))[..., None]
    fin = v < .345; pale = sstep(.735, .742, x); t = np.clip(v / .32, 0, 1); ray = .5 + .5 * np.sin(2 * np.pi * (x * 118 + .05 * np.sin(t * 5))); fc = mix(mix(c(.360, .400, .385), c(.130, .165, .175), sstep(.10, .90, t + .25 * lo)), c(.055, .070, .080), .55 * ray ** 3); fc = mix(fc, c(.420, .360, .190), .35 * sstep(.55, 1., t) * sstep(-.2, .5, lo)); fc = mix(fc, c(.560, .610, .600), .55 * pale); rgb = np.where(fin[..., None], fc, rgb)
    d = np.hypot(x - .95, v - .05) / .045; e = mix(c(.700, .660, .490), c(.420, .400, .320), sstep(.62, .90, d + .06 * mid)); e = mix(e, c(.012, .012, .014), sstep(.56, .52, d)); e = mix(e, c(.050, .055, .060), sstep(.90, .97, d)); eye_ = (x > .895) & (v < .105); rgb = np.where(eye_[..., None], e, rgb)
    H = np.where(fin, np.where(eye_, 0, .10 * ray), sc * .035 * (1 - head) - .45 * g1 - .16 * g2 - .35 * mouth - .2 * nos + .05 * mid); finish(out, "SkinMackerel", .42, np.clip(rgb, .008, .95), H, np.where(eye_, .05, np.where(fin, .34, .20 + .06 * mid + .05 * back)), 0., ao_px=(2, 5))
MACK = register_material("M_BM_SkinMackerel", 1., tex_mackerel)
def tex_shards(out, n=1024):
    """Crushed clear ice, 0.30 m: tilted splinters lying over each other, dark gaps, white bruises."""
    T = .30; g = np.random.default_rng(7421); y, x = np.mgrid[0:n, 0:n] / n; H = np.full((n, n), -9., np.float32); C = np.zeros((n, n), np.float32); E = np.zeros((n, n), np.float32)
    for i in range(640):
        a, b_ = g.uniform(.024, .062), g.uniform(.014, .030); cx, cy, an = g.random(), g.random(), g.uniform(0, 6.283); m = int(a * 1.3 * n) + 2; I = (np.arange(int(cy * n) - m, int(cy * n) + m)) % n; J = (np.arange(int(cx * n) - m, int(cx * n) + m)) % n; yy, xx = np.mgrid[-m:m, -m:m] / n; p = xx * math.cos(an) + yy * math.sin(an); q = -xx * math.sin(an) + yy * math.cos(an); k = g.integers(4, 7); f = np.full(p.shape, 9., np.float32)
        for h in range(k): th = 2 * np.pi * (h + g.uniform(-.28, .28)) / k; f = np.minimum(f, 1 - (p / a * math.cos(th) + q / b_ * math.sin(th)) * g.uniform(1., 1.5))
        z = (g.uniform(-1.8, 1.8) + (p * g.uniform(-60, 60) + q * g.uniform(-90, 90)) + np.minimum(f, .22) * g.uniform(8, 14)); z = np.where(f > 0, z, -9); S = np.ix_(I, J); up = z > H[S]; H[S] = np.where(up, z, H[S]); C[S] = np.where(up, g.random(), C[S]); E[S] = np.where(up, np.clip(f / .22, 0, 1), E[S])
    H = np.maximum(H, -3.5); lo, mid, fine = fbm(n, 5, 5, 4, 7422), fbm(n, 30, 30, 4, 7423), fbm(n, 160, 160, 2, 7424); dp = sstep(-3.4, 2.4, H); t = np.clip(.30 + .52 * dp + .22 * (C - .5) + .14 * mid + .08 * lo, 0, 1); rgb = ramp(t, [(0, (.250, .325, .365)), (.35, (.410, .490, .525)), (.7, (.585, .655, .680)), (1, (.760, .815, .830))]); br = sstep(.25, .75, fbm(n, 22, 22, 4, 7425) + .4 * (C - .5)); rgb = mix(rgb, col(.90, .925, .93) * np.ones((n, n, 3), np.float32), .34 * br + .30 * sstep(.35, .05, E) * dp)
    finish(out, "IceShards", T, np.clip(rgb * (1 + .04 * fine)[..., None], 0, .97), H * .55, np.clip(.045 + .16 * br + .05 * (1 - dp), .035, .4), 0., ao_px=(3, 10))
ICES = register_material("M_BM_IceShards", .30, tex_shards)
def tex_wrack(out, n=1024):
    """Fronds of bladder weed, 0.20 m: u across the frond (one frond = one quarter), v along it."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 6, 4, 5, 7431), fbm(n, 34, 22, 4, 7432), fbm(n, 220, 160, 2, 7433); u = (x * 4 + .03 * lo) % 1; k = np.floor(x * 4); rib = sstep(.085, .020, np.abs(u - .5)); O = np.ones((n, n, 3), np.float32); t = np.clip(.45 + .30 * lo + .22 * mid + .05 * (k - 1.5), 0, 1); rgb = ramp(t, [(0, (.070, .095, .030)), (.4, (.165, .205, .058)), (.75, (.320, .345, .100)), (1, (.500, .480, .160))]); rgb = mix(rgb, col(.105, .105, .045) * O, .65 * rib); sp = sstep(.20, .12, worley(n, 46, 7434)[0]); rgb = mix(rgb, col(.50, .47, .24) * O, .45 * sp)
    finish(out, "BladderWeed", .20, rgb * (1 + .08 * fine)[..., None], .9 * rib + .35 * sp + .5 * mid, .24 + .10 * mid, 0., ao_px=(3, 9))
WRACK = register_material("M_BM_BladderWeed", .20, tex_wrack)

# ------------------------------------------------------------------ the fish
XS = np.array([.0, .012, .035, .07, .105, .15, .20, .25, .32, .40, .48, .56, .64, .72, .79, .85, .90, .94, .965]); _i = lambda q: np.interp(XS, *zip(*q))
TOP = _i([(0, .003), (.012, .010), (.035, .021), (.07, .036), (.105, .048), (.15, .061), (.20, .071), (.25, .079), (.32, .087), (.40, .091), (.48, .090), (.56, .083), (.64, .071), (.72, .054), (.79, .037), (.85, .024), (.90, .015), (.94, .012), (.965, .015)])
_B = _i([(0, .003), (.012, .009), (.035, .019), (.07, .033), (.105, .045), (.15, .058), (.20, .069), (.25, .078), (.32, .087), (.40, .092), (.48, .090), (.56, .081), (.64, .067), (.72, .049), (.79, .033), (.85, .021), (.90, .013), (.94, .011), (.965, .014)]); TOP, BOT = (q * np.interp(XS, [0, .06, .2, .8, .95], [1, .97, .87, .90, 1]) for q in (TOP, _B))
WID = _i([(0, .003), (.012, .007), (.035, .015), (.07, .026), (.105, .034), (.15, .043), (.20, .050), (.25, .054), (.32, .057), (.40, .058), (.48, .056), (.56, .051), (.64, .043), (.72, .032), (.79, .022), (.85, .014), (.90, .009), (.94, .006), (.965, .004)])
def _quad(q, P, F, UV, seed):
    q.add(P, F, UV[np.where(F >= 0, F, F[:, :1])] if UV.ndim == 2 else UV, vcol(P, seed, .08), MACK)
def fin(q, root, tip, u0, u1, seed, w=.0011, n=4):
    """Flat fin between a root line and a tip line; the rays of the picture run from root to tip."""
    root, tip = np.asarray(root, float), np.asarray(tip, float); k = len(root); t = np.linspace(0, 1, n); G = root[:, None] + (tip - root)[:, None] * t[None, :, None]; I = np.arange(k * n).reshape(k, n); h = (w * (1 - .75 * t))[None, :, None] / 2 * np.ones((k, 1, 1)); N = np.cross(G[-1, 0] - G[0, 0] + 1e-9, G[k // 2, -1] - G[k // 2, 0]); N = N / max(np.linalg.norm(N), 1e-9)
    V = np.vstack([(G + N * h).reshape(-1, 3), (G - N * h).reshape(-1, 3)]); m = k * n; a = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); nf = np.cross(V[a[:, 1]] - V[a[:, 0]], V[a[:, 3]] - V[a[:, 0]]) @ N; a = a if nf.sum() > 0 else a[:, ::-1]; r = np.r_[I[:-1, 0], I[-1, :-1], I[:0:-1, -1], I[0, :0:-1]]; e = np.roll(r, -1); S = np.stack([r, r + m, e + m, e], 1); S = S if nf.sum() > 0 else S[:, ::-1]
    uv = np.stack(np.broadcast_arrays(np.linspace(u0, u1, k)[:, None], .015 + .30 * t[None]), -1).reshape(-1, 2); _quad(q, V, np.vstack([a, a[:, ::-1] + m, S]), np.vstack([uv, uv]), seed)
def mackerel_mesh(L, seed, bow=0., spine=None, m=20, roll=0.):
    """One mackerel on its side: nose at the origin, tail towards +X, back towards +Y, the seen side up. bow bends the tail towards the belly, spine(x) = height of its middle line over the ice."""
    g = np.random.default_rng(seed); q = PBuf(); n = len(XS); th = np.arange(m) * 2 * np.pi / m - np.pi / 2; pw = lambda c, e: np.sign(c) * np.abs(c) ** e; Yb = lambda x: -bow * np.asarray(x) ** 1.7; hh = np.where(np.sin(th)[None] > 0, TOP[:, None], BOT[:, None])
    V = np.stack([XS[:, None] + 0 * th, Yb(XS)[:, None] + hh * pw(np.sin(th), .94)[None], WID[:, None] * pw(np.cos(th), .90)[None]], -1).reshape(-1, 3); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4)
    s = np.abs((np.arange(m) / m * 2 + 1) % 2 - 1); uv = np.stack([np.repeat(.004 + XS, m), .365 + .63 * np.tile(s, n)], 1); F = np.vstack([F, [(I[0, 0], I[0, k], I[0, k + 1], -1) for k in range(1, m - 1)], [(I[-1, 0], I[-1, k + 1], I[-1, k], -1) for k in range(1, m - 1)]]); a, b_, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; F = F if np.einsum("ij,ij->i", a, np.cross(b_, c)).sum() > 0 else np.where((F[:, 3:] >= 0), F[:, ::-1], np.c_[F[:, [2, 1, 0]], F[:, 3]]); _quad(q, V, F, uv, seed)
    T_ = lambda x: np.interp(x, XS, TOP); B_ = lambda x: np.interp(x, XS, BOT); W_ = lambda x: np.interp(x, XS, WID); P = lambda x, y, z=0.: (x, y + float(Yb(x)), z)
    for e, H_ in ((1, T_), (-1, B_)):                                                         # forked tail: two lobes
        r = np.linspace(0, 1, 6); root = [P(.952 + .010 * t, e * (.011 - .009 * t)) for t in r]; tip = [P(x, e * y) for x, y in ((1.118, .112), (1.113, .098), (1.078, .070), (1.045, .042), (1.022, .019), (1.012, .002))]; fin(q, root, tip, .02 + .22 * (e > 0), .20 + .22 * (e > 0), seed + 1 + e, .0045)
        for k in range(5): x = .755 + .038 * k; fin(q, [P(x, e * (H_(x) - .003)), P(x + .013, e * (H_(x + .013) - .003))], [P(x + .024, e * (H_(x) + .016 - .0016 * k)), P(x + .027, e * (H_(x + .013) + .008))], .46 + .03 * k, .48 + .03 * k, seed + 5, .003, 3)
        fin(q, [P(x, e * (H_(x) - .004)) for x in (.60, .64, .68, .72)], [P(x, e * y) for x, y in ((.640, .108), (.672, .086), (.705, .068), (.742, .056))], .62, .72, seed + 6, .0035)
    fin(q, [P(x, T_(x) - .004) for x in (.33, .37, .41, .45, .49)], [P(x, y) for x, y in ((.385, .122), (.430, .117), (.465, .108), (.492, .098), (.515, .087))], .74, .88, seed + 7, .003)
    fin(q, [P(.262, y, W_(.262) * .985) for y in (.020, .008, -.004, -.014)], [P(.330, .010, W_(.330) + .004), P(.378, -.010, W_(.378) + .005), P(.352, -.020, W_(.352) + .004), P(.310, -.027, W_(.310) + .002)], .74, .84, seed + 8, .003)
    fin(q, [P(x, -B_(x) + .006, .010) for x in (.300, .318, .334)], [P(.352, -B_(.352) - .012, .016), P(.362, -B_(.362) - .004, .016), P(.366, -B_(.366) + .004, .015)], .50, .58, seed + 9, .003, 3)
    for e in (1, -1):                                                                        # eyes: domes with their own picture
        a_ = math.radians(.625 * 180 - 90); x = .106; c = A([x, float(np.interp(x, XS, TOP)) * math.sin(a_) + float(Yb(x)), e * W_(x) * math.cos(a_) ** .9 * .97]); N = nrm(A([[-.30, .35, e]]))[0]; t1 = nrm(np.cross([[0, 1., 0]], N[None]))[0]; t2 = np.cross(N, t1); R, k = .0175, 16; rs = ((1., -.002), (.86, .0036), (.50, .0062)); ph = np.arange(k) * 2 * np.pi / k; V = np.vstack([c + r * R * (np.cos(ph)[:, None] * t1 + np.sin(ph)[:, None] * t2) + h * N for r, h in rs] + [c + .0070 * N]); uv = np.vstack([np.stack([.95 + .044 * r * np.cos(ph), .05 + .044 * r * np.sin(ph)], 1) for r, _ in rs] + [[(.95, .05)]]); I = np.arange(3 * k).reshape(3, k); j = np.roll(I, -1, 1); F = np.vstack([np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4), np.stack([I[2], j[2], np.full(k, 3 * k), np.full(k, -1)], 1)]); _quad(q, V, F, uv, seed + 10)
    q = q.xform(np.diag([L, L, L])); q = q.xform(rot("x", roll)) if roll else q
    if spine is not None:
        for V in q.V: V[:, 2] += spine(np.clip(V[:, 0] / L, 0, 1.12))
    return q
def lay_mackerel(b, ice, x, y, a, L, seed, bow=.03, sink=.011):
    """Lays a fish on the ice: nose at (x, y), tail towards the angle a, back to the left of that direction. Its middle line follows the ice."""
    c, s_ = math.cos(a), math.sin(a); X_ = np.linspace(0, 1.08, 12); W = np.interp(X_, XS, WID, right=.002) * L; o = lambda x_: -bow * x_ ** 1.7 * L; Zs = A([max(ice(x + t * L * c - (o(t) + e) * s_, y + t * L * s_ + (o(t) + e) * c) for e in (-.022, 0, .022)) + w * .94 for t, w in zip(X_, W)]); K = np.polyfit(X_, Zs, 3); up = max(0., float(np.max(Zs - W * .30 - np.polyval(K, X_)))) * .5
    return b.merge(mackerel_mesh(L, seed, bow, lambda t: np.polyval(K, t) - sink + up, roll=math.radians(16)).xform(rot("z", a), (x, y, 0)))

# ------------------------------------------------------------------ ice splinters, weed
def splinter(b, c, a, w, seed, R):
    """Broken piece of clear ice: uneven five-sided prism with a point at each end, flat faces."""
    g = np.random.default_rng(seed); k = 5; th = np.sort(g.uniform(0, 1, k) * .7 + np.arange(k)) * 2 * np.pi / k; r = g.uniform(.72, 1.1, (2, k)); x0, x1 = -a * g.uniform(.25, .6), a * g.uniform(.25, .6); V = np.vstack([np.stack([np.full(k, x) + g.uniform(-.16, .16, k) * a, w * r[i] * np.cos(th), w * .78 * r[i] * np.sin(th)], 1) for i, x in enumerate((x0, x1))] + [[(-a, 0, 0)], [(a, 0, 0)]]); j = (np.arange(k) + 1) % k; i = np.arange(k); T_ = lambda p, q, s: np.stack([p, q, s, np.full(k, -1)], 1); F = np.vstack([T_(i, i + k, j + k), T_(i, j + k, j), T_(i, j, np.full(k, 2 * k)), T_(j + k, i + k, np.full(k, 2 * k + 1))])
    a_, b_, c_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; F = F if np.einsum("ij,ij->i", a_, np.cross(b_, c_)).sum() > 0 else F[:, [2, 1, 0, 3]]; V3 = V[np.where(F >= 0, F, F[:, :1])[:, :3]].reshape(-1, 3); F3 = np.c_[np.arange(len(V3)).reshape(-1, 3), np.full(len(F), -1)]; e1 = nrm(V3[1::3] - V3[::3]); n_ = nrm(np.cross(e1, V3[2::3] - V3[::3])); e2 = np.cross(n_, e1); o = g.random((len(F), 1, 2)); P = V3.reshape(-1, 3, 3) - V3.reshape(-1, 3, 3)[:, :1]; uv = np.stack([np.einsum("ijk,ik->ij", P, e1), np.einsum("ijk,ik->ij", P, e2)], -1) / .62 + o; uv = np.concatenate([uv, uv[:, :1]], 1)
    V3 = V3 @ np.asarray(R).T + A(c, float); b.add(V3, F3, uv, np.tile(A([0, 0, 0, g.random()], float), (len(V3), 1)), ICES)
def strew(b, top, inside, n, seed, big=(.014, .034), lift=.35):
    """n splinters on the ice; inside(g) gives a place (x, y)."""
    g = np.random.default_rng(seed)
    for i in range(n): x, y = inside(g); a = g.uniform(*big) * (1.25 if g.random() < .12 else 1); w = a * g.uniform(.34, .62); R = rot("z", g.uniform(0, 6.283)) @ rot("y", g.normal(0, .42)) @ rot("x", g.uniform(0, 6.283)); splinter(b, (x, y, top(x, y) + w * g.uniform(.05, lift + .4)), a, w, key_seed(seed, i), R)
def ice_heap(b, x0, x1, y0, y1, z, h, seed, dome=.03):
    n3 = lambda x, y: float(noise3(A([[x * 21, y * 21, seed % 17]]), 5)[0]); c, s = ((x0 + x1) / 2, (y0 + y1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2); return straw_bed(b, x0, x1, y0, y1, z, h, seed, ICES, .026, lambda x, y: dome * max(0., 1 - ((x - c[0]) / s[0]) ** 2 - ((y - c[1]) / s[1]) ** 2) + .012 * n3(x, y))
def frond(b, P, w, seed, side, k=0):
    """Flat frond with waved edges along the points P; side = direction across it."""
    g = np.random.default_rng(seed); P = np.asarray(P, float); n = len(P); t = np.linspace(0, 1, n); T_ = nrm(np.gradient(P, axis=0)); S_ = nrm(A(side, float) - T_ * (T_ @ A(side, float))[:, None]); N = np.cross(T_, S_); W = w * np.interp(t, [0, .10, .5, .85, 1.], [.42, .80, 1., .82, .16]) * (1 + .16 * np.sin(t * g.uniform(15, 24) + g.uniform(0, 6))); v = np.linspace(-1, 1, 5); ph = g.uniform(0, 6, 2); G = P[:, None] + S_[:, None] * (W[:, None] * v[None])[..., None] / 2 + N[:, None] * ((np.abs(v)[None] ** 2 * W[:, None] * .20 * np.sin(t * 19 + ph[0])[:, None]) + .10 * w * (v[None] * np.sin(t * 9 + ph[1])[:, None]))[..., None]
    q = PBuf(); slab_grid(q, G, .0016, WRACK, seed, grime=.15); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uv = np.stack(np.broadcast_arrays(((k % 4) + .5 + .46 * v[None]) / 4, (L[:, None] / .20 + (seed % 97) / 97)), -1).reshape(-1, 2); uv = np.vstack([uv, uv]); F = q.F[-1] - q.F[-1][q.F[-1] >= 0].min(); q.U[-1] = uv[np.where(F >= 0, F, F[:, :1])]; return b.merge(q)
def wrack_over(b, pts, side, w, n, seed, spread, fall=None):
    """Tuft of n fronds along the control points pts (over the edge of a box); spread = scatter along the side direction."""
    g = np.random.default_rng(seed); side = A(side, float)
    for i in range(n):
        o = g.uniform(-spread, spread); k = g.uniform(.45, 1.12); Q = [A(p, float) + side * o * (.55 + .30 * j) + side * g.normal(0, .006) + A([0, 0, .0024 * i if j < 3 else 0.]) for j, p in enumerate(pts)]; L_ = len(Q) - 1; e = Q[-1]; Q[-1] = Q[-2] + (e - Q[-2]) * k; q = path(key_seed(seed, i), Q, .003, 20); frond(b, q, w * g.uniform(.7, 1.25), key_seed(seed, "f", i), side, i)
        if g.random() < .7: j = g.integers(8, 14); d = nrm((q[j] - q[j - 1])[None])[0]; f = 1 if g.random() < .5 else -1; r = path(0, [q[j], q[j] + d * .030 + side * f * .016, q[j] + d * .075 * k + side * f * .030], 0, 9); frond(b, r, w * .62, key_seed(seed, "g", i), side, i + 1)
