"""Open fish boxes of the harbour pictures: mackerel in layers, some crushed ice. Fish skin, fish body and ice splinters are those of Batch_074 (sl_fish.py)."""
from cs_iron import *
from under_base import V_
from orra_core import finish, fbm, sstep, mix, ramp, col, register_material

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
    uv = np.stack(np.broadcast_arrays(np.linspace(u0, u1, k)[:, None], .015 + .30 * t[None]), -1).reshape(-1, 2); _quad(q, V, np.vstack([a, a[:, ::-1] + m, S]), np.vstack([uv, uv + .003]), seed)          # .003: the thin edge of the fin has picture area too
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
def splinter(b, c, a, w, seed, R):
    """Broken piece of clear ice: uneven five-sided prism with a point at each end, flat faces."""
    g = np.random.default_rng(seed); k = 5; th = np.sort(g.uniform(0, 1, k) * .7 + np.arange(k)) * 2 * np.pi / k; r = g.uniform(.72, 1.1, (2, k)); x0, x1 = -a * g.uniform(.25, .6), a * g.uniform(.25, .6); V = np.vstack([np.stack([np.full(k, x) + g.uniform(-.16, .16, k) * a, w * r[i] * np.cos(th), w * .78 * r[i] * np.sin(th)], 1) for i, x in enumerate((x0, x1))] + [[(-a, 0, 0)], [(a, 0, 0)]]); j = (np.arange(k) + 1) % k; i = np.arange(k); T_ = lambda p, q, s: np.stack([p, q, s, np.full(k, -1)], 1); F = np.vstack([T_(i, i + k, j + k), T_(i, j + k, j), T_(i, j, np.full(k, 2 * k)), T_(j + k, i + k, np.full(k, 2 * k + 1))])
    a_, b_, c_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]; F = F if np.einsum("ij,ij->i", a_, np.cross(b_, c_)).sum() > 0 else F[:, [2, 1, 0, 3]]; V3 = V[np.where(F >= 0, F, F[:, :1])[:, :3]].reshape(-1, 3); F3 = np.c_[np.arange(len(V3)).reshape(-1, 3), np.full(len(F), -1)]; e1 = nrm(V3[1::3] - V3[::3]); n_ = nrm(np.cross(e1, V3[2::3] - V3[::3])); e2 = np.cross(n_, e1); o = g.random((len(F), 1, 2)); P = V3.reshape(-1, 3, 3) - V3.reshape(-1, 3, 3)[:, :1]; uv = np.stack([np.einsum("ijk,ik->ij", P, e1), np.einsum("ijk,ik->ij", P, e2)], -1) / .62 + o; uv = np.concatenate([uv, uv[:, :1]], 1)
    V3 = V3 @ np.asarray(R).T + A(c, float); b.add(V3, F3, uv, np.tile(A([0, 0, 0, g.random()], float), (len(V3), 1)), ICES)

# ------------------------------------------------------------------ boxes
W, D, H, T = .66, .42, .225, .014                                                            # outside length, width, height, thickness of the boards
OWF = dict(r=.003, amp=.0012, grime=.75)
def box(b, c, yaw, seed, wood=None):
    """Nailed box: two boards on each long side, end boards with a hand slot between them, corner posts, floor of three boards. c = middle of its underside."""
    s = lambda *k: key_seed(seed, *k); M = rot("z", yaw); q = PBuf(); m = wood or TIMBER; h = (H - .016) / 2
    for i in range(2):
        z = .016 + h * (i + .5); [beam(q, (-W / 2, e * (D / 2 - T / 2), z), (W / 2, e * (D / 2 - T / 2), z), h - .004, T, m, s("l", i, e), up=Y, wet=.5, **OWF) for e in (-1, 1)]
        for e in (-1, 1):                                                                    # ends: the upper board leaves a slot for the hand
            zz, hh = (z, h - .004) if not i else (z + .010, h - .024); beam(q, (e * (W / 2 - T / 2), -D / 2 + T + .001, zz), (e * (W / 2 - T / 2), D / 2 - T - .001, zz), hh, T, m, s("s", i, e), up=X, wet=.5, **OWF)
    [beam(q, (e * (W / 2 - T - .017), f * (D / 2 - T - .017), .016), (e * (W / 2 - T - .017), f * (D / 2 - T - .017), H - .006), .032, .032, m, s("p", e, f), up=X, **OWF) for e in (-1, 1) for f in (-1, 1)]; k = (D - .004) / 3
    [beam(q, (-W / 2, -D / 2 + .002 + k * (i + .5), .008), (W / 2, -D / 2 + .002 + k * (i + .5), .008), k - .005, .016, m, s("f", i), up=Z, wet=.6, **OWF) for i in range(3)]
    for e in (-1, 1): nails(q, [(f * (W / 2 - .030), e * (D / 2 + .0004), .016 + h * (i + g)) for f in (-1, 1) for i in range(2) for g in (.28, .72)], Y * e, .0038, s("n", e), IRON)
    b.merge(q.xform(M, c))
def fill(b, c, yaw, seed, layers, ice=0):
    """Fish in layers, heads and tails by turns; each layer lies on the backs of the one below. c = middle of the box floor (top side)."""
    g = np.random.default_rng(seed); M = rot("z", yaw); q = PBuf(); tops = []
    for j, (n, z, sw) in enumerate(layers):
        for i in range(n):
            L = g.uniform(.36, .42); f = 1 if (i + j) % 2 else -1; y = (i - (n - 1) / 2) * (D - .125) / max(1, n - 1) + g.normal(0, .006); a = g.normal(0, sw) + (0 if f > 0 else math.pi); lim = (W / 2 - T - .035 - .54 * L); x = g.uniform(-1, 1) * max(.0, lim); bow = g.uniform(-.02, .07); e = g.uniform(-.010, .012)
            fm = mackerel_mesh(L, key_seed(seed, j, i), bow, lambda t, e=e: .010 * np.cos(3 * t) * (j > 0) + 0 * t, m=14, roll=math.radians(g.uniform(4, 24) * (1 if g.random() < .7 else -1))); fm = fm.xform(np.eye(3), (-.54 * L, 0, 0)).xform(rot("z", a), (x, y, z + .5 * .115 * L + e)); q.merge(fm); tops.append((x, y, z + .115 * L))
    for i in range(ice): x, y, z = tops[int(g.integers(len(tops)))]; a = g.uniform(.010, .024); splinter(q, (x + g.uniform(-.16, .16), y + g.uniform(-.045, .045), z + g.uniform(-.016, .004)), a, a * g.uniform(.36, .6), key_seed(seed, "ice", i), rot("z", g.uniform(0, 6.283)) @ rot("y", g.normal(0, .4)) @ rot("x", g.uniform(0, 6.283)))
    b.merge(q.xform(M, c))
def slab(b, c, yaw, z, seed): q = PBuf(); beam(q, (-W / 2 + T + .003, 0, z), (W / 2 - T - .003, 0, z), D - 2 * T - .006, .03, ICES, seed, up=Z, r=.004, amp=.003); b.merge(q.xform(rot("z", yaw), c))
def single(seed):
    b = PBuf(); box(b, (0, 0, 0), 0., key_seed(seed, "b")); slab(b, (0, 0, 0), 0., .032, 3); fill(b, (0, 0, .046), 0., key_seed(seed, "f"), ((6, .000, .04), (6, .036, .06), (6, .072, .08), (6, .108, .10), (5, .142, .16), (3, .176, .30)), 80)
    return res(b, hulls=[box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H)], pivot="middle of the underside, long side along X", view=V_(az=-62, eye=1.2, fill=.80), close=dict(at=(0, 0, .2), dist=.75, az=-60, pitch=34), notes="Open fish box of nailed boards, 0.66 x 0.42 x 0.23 m, with hand slots at the ends, heaped with 32 mackerel in layers on crushed ice, the top ones above the rim.")
def stack(seed):
    b = PBuf(); box(b, (0, 0, 0), 0., key_seed(seed, "a")); slab(b, (0, 0, 0), 0., .032, 5); fill(b, (0, 0, .046), 0., key_seed(seed, "fa"), ((6, .0, .04), (6, .036, .06), (6, .072, .08), (6, .108, .08)), 40); c, w = (.115, .035, H), math.radians(9)
    box(b, c, w, key_seed(seed, "b")); slab(b, c, w, .032, 7); fill(b, (c[0], c[1], c[2] + .046), w, key_seed(seed, "fb"), ((6, .0, .04), (6, .036, .07), (6, .072, .10), (5, .108, .16), (3, .140, .30)), 90); co, si = math.cos(w), math.sin(w)
    pr = [(c[0] + co * x - si * y, c[1] + si * x + co * y, z) for x in (-W / 2, W / 2) for y in (-D / 2, D / 2) for z in (H, 2 * H)]
    return res(b, hulls=[box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H), A(pr)], pivot="middle of the underside of the lower box, long side along X", view=V_(az=-62, eye=1.2, fill=.80), close=dict(at=(.05, 0, .36), dist=.95, az=-60, pitch=26), notes="Two open fish boxes with mackerel, the upper one set askew on the lower; 50 fish.")
