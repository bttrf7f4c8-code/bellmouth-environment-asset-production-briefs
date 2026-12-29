"""Fish, weed and lump ice shared by the pieces of this batch (method of Batch_082, sp_fish.py)."""
from np_base import *
from orra_core import beam, tube, rot, fbm, worley, sstep, ramp, mix, col, finish, warp, prism, IRON, TIMBER, ROPE, LIME
from orra_props import *
from orra_textiles import *
from orra_fittings import res
from kit_tint import tint_instance
import orra_core as core
A = np.array; X, Y, Z = np.eye(3); BROWNT = tint_instance("M_BM_TimberWeathered", "MarketBrown", (.70, .54, .41)); OW = dict(step=(.12, .05, .05), r=.007, amp=.0018, chips=.006, grime=.60)
nrm = lambda a: (lambda q: q / np.maximum(np.linalg.norm(q, axis=-1), 1e-9)[..., None])(np.asarray(a, float)); BIN = dict(W=1.50, D=.92, H=.86, ice=.815)

# ------------------------------------------------------------------ textures
def straw_bed(b, x0, x1, y0, y1, z, h, seed, mat=None, step=.045, fn=None):
    """Bumpy closed cushion; its upper side lies about h above z. fn(x, y) adds to the height."""
    nu, nv = max(4, int((x1 - x0) / step)), max(4, int((y1 - y0) / step)); U_, V_ = np.meshgrid(np.linspace(x0, x1, nu), np.linspace(y0, y1, nv), indexing="ij"); e = np.clip(np.minimum(np.minimum(U_ - x0, x1 - U_), np.minimum(V_ - y0, y1 - V_)) / .04, 0, 1); H = h * (.70 + .30 * e) + .10 * h * noise3(np.stack([U_ * 14, V_ * 14, 0 * U_ + seed % 31], -1).reshape(-1, 3), 3).reshape(U_.shape); H = H + (np.vectorize(fn)(U_, V_) if fn else 0); T_ = H
    m = nu * nv; I = np.arange(m).reshape(nu, nv); V = np.vstack([np.stack([U_, V_, z + T_], -1).reshape(-1, 3), np.stack([U_, V_, 0 * U_ + z], -1).reshape(-1, 3)]); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); q = np.r_[I[:-1, 0], I[-1, :-1], I[:0:-1, -1], I[0, :0:-1]]; k = np.roll(q, -1); S = np.stack([q + m, k + m, k, q], 1); uv = V[:, :2] / TILE_M[mat]; s = np.r_[0, np.cumsum(np.linalg.norm(V[k, :2] - V[q, :2], axis=1))]; zz = V[:, 2]; Us = np.stack([np.c_[s[:-1], zz[q + m]], np.c_[s[1:], zz[k + m]], np.c_[s[1:], zz[k]], np.c_[s[:-1], zz[q]]], 1) / TILE_M[mat]
    b.add(V, np.vstack([F, F[:, ::-1] + m, S]), np.concatenate([uv[F], uv[F[:, ::-1]], Us]), vcol(V, seed, .3), mat); us, vs = np.linspace(x0, x1, nu), np.linspace(y0, y1, nv); return lambda x, y: z + float(np.interp(y, vs, [np.interp(x, us, T_[:, j]) for j in range(nv)]))
def tex_silver(out, n=2048):
    """Silver skin of one slim mackerel. Upper 64 %: side of the body, u = nose to tail, v = belly (bottom) to back (top). Bottom strip: fin with rays (left), eye (right)."""
    y, x = np.mgrid[0:n, 0:n] / n; v = 1 - y; s = np.clip((v - .36) / .64, 0, 1); lo, mid, fine = fbm(n, 5, 9, 5, 7411), fbm(n, 36, 60, 4, 7412), fbm(n, 300, 200, 2, 7413); O = np.ones((n, n, 3), np.float32); c = lambda *q: col(*q) * O
    row = np.floor(s * 58); sc = np.abs(np.sin(np.pi * (x * 120 + .5 * (row % 2)))) * np.abs(np.sin(np.pi * (s * 58 % 1)))
    edge = .490 + .022 * lo + .010 * np.sin(2 * np.pi * x * 7); back = sstep(-.030, .045, s - edge); rgb = mix(c(.660, .665, .650), c(.455, .500, .520), sstep(.12, .36, s + .05 * lo)); rgb = mix(rgb, c(.600, .560, .520), .45 * sstep(.09, .02, np.abs(s - .37 - .03 * lo))); rgb = mix(rgb, c(.235, .360, .395), .80 * sstep(.09, .01, np.abs(s - edge + .035)))
    top = mix(c(.050, .165, .205), c(.022, .075, .110), sstep(.58, .92, s + .06 * lo)); rgb = mix(rgb, top, back)
    w = x * 37 + .34 * np.sin(2 * np.pi * (s * 4.6 + .5 * lo + .15 * np.floor(x * 37))) + 1.1 * (s - .6) + .55 * lo + .25 * np.sin(2 * np.pi * x * 3.3); k = np.floor(w); r = np.random.default_rng(7414).random(80); low = .520 + .085 * r[np.clip(k.astype(int) % 80, 0, 79)]; bar = sstep(.10, .34, np.sin(2 * np.pi * w) + .22 * mid) * sstep(low - .012, low + .022, s) * sstep(.225, .275, x + .05 * lo); rgb = mix(rgb, c(.008, .018, .028), .93 * bar)
    head = sstep(.232, .205, x + .025 * np.cos((s - .45) * 5)); rgb = mix(rgb, mix(c(.520, .515, .470), c(.040, .105, .135), sstep(.52, .68, s + .06 * lo)), .86 * head); rgb = mix(rgb, c(.700, .640, .470), .5 * head * sstep(.16, .04, np.hypot((x - .150) * 2.2, s - .47)))
    arc = lambda x0, b_, w_: sstep(w_, w_ * .25, np.abs(x - x0 - b_ * np.cos((s - .46) * 4.4) + b_)) * sstep(.10, .16, s) * sstep(.86, .78, s); g1, g2 = arc(.232, .052, .0036), arc(.170, .030, .0020); mouth = sstep(.0085, .0025, np.abs(s - .47 + 1.35 * x)) * sstep(.092, .084, x); nos = sstep(.0075, .004, np.hypot((x - .062), (s - .640) * .16)); rgb = mix(rgb, c(.085, .080, .080), .80 * g1 + .45 * g2 * (1 - g1)); rgb = mix(rgb, c(.06, .05, .05), np.clip(.85 * mouth + .8 * nos, 0, 1)); rgb = mix(rgb, c(.10, .11, .12), .8 * sstep(.0245, .0200, np.hypot(x - .106, (s - .625) * .135)))
    rgb = rgb * (1 + .10 * lo + .07 * mid + .05 * fine + .10 * (sc - .4) * (1 - head))[..., None]
    fin = v < .345; pale = sstep(.735, .742, x); t = np.clip(v / .32, 0, 1); ray = .5 + .5 * np.sin(2 * np.pi * (x * 118 + .05 * np.sin(t * 5))); fc = mix(mix(c(.360, .400, .385), c(.130, .165, .175), sstep(.10, .90, t + .25 * lo)), c(.055, .070, .080), .55 * ray ** 3); fc = mix(fc, c(.420, .360, .190), .35 * sstep(.55, 1., t) * sstep(-.2, .5, lo)); fc = mix(fc, c(.560, .610, .600), .55 * pale); rgb = np.where(fin[..., None], fc, rgb)
    d = np.hypot(x - .95, v - .05) / .045; e = mix(c(.700, .660, .490), c(.420, .400, .320), sstep(.62, .90, d + .06 * mid)); e = mix(e, c(.012, .012, .014), sstep(.56, .52, d)); e = mix(e, c(.050, .055, .060), sstep(.90, .97, d)); eye_ = (x > .895) & (v < .105); rgb = np.where(eye_[..., None], e, rgb)
    H = np.where(fin, np.where(eye_, 0, .10 * ray), sc * .035 * (1 - head) - .45 * g1 - .16 * g2 - .35 * mouth - .2 * nos + .05 * mid); finish(out, "SkinMackerelSilver", .42, np.clip(rgb, .008, .95), H, np.where(eye_, .05, np.where(fin, .34, .17 + .05 * mid + .05 * back)), np.where(fin, 0., .38), ao_px=(2, 5))
SILVER = register_material("M_BM_SkinMackerelSilver", 1., tex_silver); core.PICTURES.add("M_BM_SkinMackerelSilver")
def tex_wrack(out, n=1024):
    """Fronds of bladder weed, 0.20 m: u across the frond (one frond = one quarter), v along it."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 6, 4, 5, 7431), fbm(n, 34, 22, 4, 7432), fbm(n, 220, 160, 2, 7433); u = (x * 4 + .03 * lo) % 1; k = np.floor(x * 4); rib = sstep(.085, .020, np.abs(u - .5)); O = np.ones((n, n, 3), np.float32); t = np.clip(.45 + .30 * lo + .22 * mid + .05 * (k - 1.5), 0, 1); rgb = ramp(t, [(0, (.070, .095, .030)), (.4, (.165, .205, .058)), (.75, (.320, .345, .100)), (1, (.500, .480, .160))]); rgb = mix(rgb, col(.105, .105, .045) * O, .65 * rib); sp = sstep(.20, .12, worley(n, 46, 7434)[0]); rgb = mix(rgb, col(.50, .47, .24) * O, .45 * sp)
    finish(out, "BladderWeed", .20, rgb * (1 + .08 * fine)[..., None], .9 * rib + .35 * sp + .5 * mid, .24 + .10 * mid, 0., ao_px=(3, 9))
WRACK = register_material("M_BM_BladderWeed", .20, tex_wrack)
def tex_slush(out, n=1024):
    """Wet ground of the ice bed, 0.30 m: small melting lumps that lie in grey-blue water, bright rims, dark gaps."""
    T = .30; d1, d2, cid = worley(n, 15, 7431)[:3]; e1, e2, c2 = worley(n, 34, 7432)[:3]; lo, mid, fine = fbm(n, 5, 5, 4, 7433), fbm(n, 34, 34, 4, 7434), fbm(n, 170, 170, 2, 7435); g = np.clip((d2 - d1) * 2.6, 0, 1); h = np.clip((e2 - e1) * 2.6, 0, 1); t = np.clip(.18 + .42 * g + .16 * h + .20 * (cid - .5) + .14 * mid, 0, 1)
    rgb = ramp(t, [(0, (.40, .48, .52)), (.35, (.54, .62, .66)), (.7, (.69, .76, .79)), (1, (.86, .90, .91))]); rim = sstep(.30, .10, np.abs(g - .30)) * (.35 + .65 * c2); rgb = mix(rgb, col(.78, .82, .83) * np.ones((n, n, 3), np.float32), .38 * rim); finish(out, "IceSlush", T, np.clip(rgb * (1 + .05 * fine)[..., None], 0, .95), g * 4.5 + h * 1.8 + .4 * mid, np.clip(.06 + .10 * rim + .05 * (1 - g), .035, .4), 0., ao_px=(3, 10))
SLUSH = register_material("M_BM_IceSlush", .30, tex_slush); CLEAR = register_material("M_BM_ClearIce", 1., kind="glass", color=(.86, .93, .95))

# ------------------------------------------------------------------ fish
XS = np.array([.0, .012, .035, .07, .105, .15, .20, .25, .32, .40, .48, .56, .64, .72, .79, .85, .90, .94, .965]); _i = lambda q: np.interp(XS, *zip(*q))
TOP = _i([(0, .003), (.012, .010), (.035, .021), (.07, .036), (.105, .048), (.15, .061), (.20, .071), (.25, .079), (.32, .087), (.40, .091), (.48, .090), (.56, .083), (.64, .071), (.72, .054), (.79, .037), (.85, .024), (.90, .015), (.94, .012), (.965, .015)])
_B = _i([(0, .003), (.012, .009), (.035, .019), (.07, .033), (.105, .045), (.15, .058), (.20, .069), (.25, .078), (.32, .087), (.40, .092), (.48, .090), (.56, .081), (.64, .067), (.72, .049), (.79, .033), (.85, .021), (.90, .013), (.94, .011), (.965, .014)]); TOP, BOT = (q * np.interp(XS, [0, .06, .2, .8, .95], [1, .97, .87, .90, 1]) for q in (TOP, _B))
WID = _i([(0, .003), (.012, .007), (.035, .015), (.07, .026), (.105, .034), (.15, .043), (.20, .050), (.25, .054), (.32, .057), (.40, .058), (.48, .056), (.56, .051), (.64, .043), (.72, .032), (.79, .022), (.85, .014), (.90, .009), (.94, .006), (.965, .004)])
def _quad(q, P, F, UV, seed):
    q.add(P, F, UV[np.where(F >= 0, F, F[:, :1])] if UV.ndim == 2 else UV, vcol(P, seed, .08), SILVER)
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
def lay_mackerel(b, ice, x, y, a, L, seed, bow=.03, sink=.011, roll=16.):
    """Lays a fish on the ice: nose at (x, y), tail towards the angle a, back to the left of that direction. Its middle line follows the ice."""
    c, s_ = math.cos(a), math.sin(a); X_ = np.linspace(0, 1.08, 12); W = np.interp(X_, XS, WID, right=.002) * L; o = lambda x_: -bow * x_ ** 1.7 * L; Zs = A([max(ice(x + t * L * c - (o(t) + e) * s_, y + t * L * s_ + (o(t) + e) * c) for e in (-.022, 0, .022)) + w * .94 for t, w in zip(X_, W)]); K = np.polyfit(X_, Zs, 3); up = max(0., float(np.max(Zs - W * .30 - np.polyval(K, X_)))) * .5
    return b.merge(mackerel_mesh(L, seed, bow, lambda t: np.polyval(K, t) - sink + up, roll=math.radians(roll)).xform(rot("z", a), (x, y, 0)))


TOP, BOT, WID = TOP * .80, BOT * .82, WID * .92          # slimmer than the fish of Batch_074
def both_sides(b, V, F, U, C, mat):
    """Thin sheet with a front on both sides: the same triangles twice, back to back. Split here, so that both sides get the same diagonals."""
    T = np.vstack([F[:, [0, 1, 2]], F[:, [0, 2, 3]]]); W = np.vstack([U[:, [0, 1, 2]], U[:, [0, 2, 3]]]); b.add(V, T, W, C, mat); b.add(V, T[:, ::-1], W[:, ::-1], C, mat); return b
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

# ------------------------------------------------------------------ lumps of clear ice
def _ico(n=2):
    t = (1 + 5 ** .5) / 2; V = nrm(A([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)], float)); F = A([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)])
    for _ in range(n): m = {}; V = list(V); k = lambda a, b: m.setdefault((min(a, b), max(a, b)), len(V)) if (min(a, b), max(a, b)) in m else (V.append(nrm((V[a] + V[b])[None])[0]), m.setdefault((min(a, b), max(a, b)), len(V) - 1))[1]; F = A([q for a, b, c in F for x, y, z in [(k(a, b), k(b, c), k(c, a))] for q in ((a, x, z), (b, y, x), (c, z, y), (x, y, z))]); V = A(V)
    return V, F
ICO = {n: _ico(n) for n in (1, 2)}
def lump(b, c, r, seed, R=None, mat=None):
    """Broken lump of clear ice that has begun to melt: a ball cut by ten planes, edges rounded a little, stretched."""
    g = np.random.default_rng(seed); D, F = ICO[2 if r > .0215 else 1]; N = nrm(g.normal(0, 1, (10, 3))); d = g.uniform(.52, .92, 10); q = np.maximum(D @ N.T, 1e-3) / d; rr = 1 / (np.sum(q ** 14, 1) + 1.) ** (1 / 14); V = D * rr[:, None] * A([1., g.uniform(.62, .95), g.uniform(.50, .85)]) * r; R = rot("z", g.uniform(0, 6.283)) @ rot("x", g.normal(0, .5)) @ rot("y", g.normal(0, .5)) if R is None else R
    V = V @ np.asarray(R).T + A(c, float); f = np.c_[F, np.full(len(F), -1)]; uv = np.stack([D[:, 0] + D[:, 2] * .5, D[:, 1] + D[:, 2] * .5], 1) * r; b.add(V, f, uv[np.where(f >= 0, f, F[:, :1])], np.tile(A([.3, 0, 0, g.random()], float), (len(V), 1)), mat or CLEAR); return (V[:, 2].max() - V[:, 2].min()) / 2
def lumps(b, top, place, n, seed, size=(.011, .027), gap=.78, sink=.28):
    """n lumps on the bed that do not run into each other; place(g) gives a spot (x, y)."""
    g = np.random.default_rng(seed); P = []
    for i in range(n * 6):
        if len(P) >= n: break
        x, y = place(g); r = g.uniform(*size) * (1.35 if g.random() < .10 else 1)
        if any((x - a) ** 2 + (y - c) ** 2 < (gap * (r + s)) ** 2 for a, c, s in P): continue
        P.append((x, y, r)); lump(b, (x, y, top(x, y) + r * (.62 - sink)), r, key_seed(seed, i))
    return P
def _bed(b, x0, x1, y0, y1, z, h, seed, dome, inside=None):
    c, s = ((x0 + x1) / 2, (y0 + y1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2); n3 = lambda x, y: float(noise3(A([[x * 19, y * 19, seed % 17]]), 5)[0]); return straw_bed(b, x0, x1, y0, y1, z, h, seed, SLUSH, .026, lambda x, y: dome * max(0., 1 - ((x - c[0]) / s[0]) ** 2 - ((y - c[1]) / s[1]) ** 2) + .010 * n3(x, y))
def counter(seed):
    b = PBuf(); W, D, H = BIN["W"], BIN["D"], BIN["H"]; s = lambda *k: key_seed(seed, *k); K = dict(OW, r=.006); t = .026; hb = (H - .10) / 4
    for i in range(4):
        z = .10 + hb * (i + .5); [beam(b, (-W / 2, e * (D / 2 - t / 2), z), (W / 2, e * (D / 2 - t / 2), z), hb - .005, t, BROWNT, s("l", i, e), up=Y, **K) for e in (-1, 1)]; [beam(b, (e * (W / 2 - t / 2), -D / 2 + t + .001, z), (e * (W / 2 - t / 2), D / 2 - t - .001, z), hb - .005, t, BROWNT, s("s", i, e), up=X, **K) for e in (-1, 1)]
    for e in (-1, 1):
        for f in (-1, 1): p = (e * (W / 2 - t - .034), f * (D / 2 - t - .034)); beam(b, (*p, 0), (*p, H - .004), .066, .066, BROWNT, s("p", e, f), up=X, **K)
    [beam(b, (x, e * (D / 2 + .010), .06), (x, e * (D / 2 + .010), H - .015), .058, .020, BROWNT, s("c", x, e), up=Y, **K) for x in (-.50, .50) for e in (-1, 1)]; [beam(b, (-W / 2 - .004, e * (D / 2 - t / 2 + .004), H + .009), (W / 2 + .004, e * (D / 2 - t / 2 + .004), H + .009), .060, .018, BROWNT, s("r", e), up=Z, **K) for e in (-1, 1)]; [beam(b, (e * (W / 2 - t / 2), -D / 2 + .046, H + .009), (e * (W / 2 - t / 2), D / 2 - .046, H + .009), .060, .018, BROWNT, s("q", e), up=Z, **K) for e in (-1, 1)]
    P = [(x, e * (D / 2 + .0205), .10 + hb * (i + .5)) for e in (-1, 1) for x in (-.50, .50) for i in range(4)]; [nails(b, [p for p in P if p[1] * e > 0], Y * e, .0055, seed, IRON) for e in (-1, 1)]
    beam(b, (-W / 2 + t, 0, .615), (W / 2 - t, 0, .615), D - 2 * t, .030, BROWNT, s("fl"), up=Z, **K); x0, x1, y0, y1 = -W / 2 + t + .002, W / 2 - t - .002, -D / 2 + t + .002, D / 2 - t - .002
    top = _bed(b, x0, x1, y0, y1, .630, BIN["ice"] - .640, s("ice"), .030); g = np.random.default_rng(seed); F = []
    for i in range(8): F.append((-.660 + .150 * i + g.normal(0, .006), .350 - .030 * (i % 2), -.72 + .05 * g.uniform(-1, 1), g.uniform(.37, .43)))
    for i in range(7): F.append((-.640 + .152 * i + g.normal(0, .006), -.010 - .030 * ((i + 1) % 2), -.70 + .05 * g.uniform(-1, 1), g.uniform(.36, .42)))
    for i, (x, y, a, L) in enumerate(F): lay_mackerel(b, top, x, y, a, L, s("f", i), g.uniform(.0, .06), sink=.006)
    seg = [(A([x, y]), A([x + L * math.cos(a), y + L * math.sin(a)]), .038 * L / .4) for x, y, a, L in F]; dist = lambda q: min(np.linalg.norm(q - (p + (r - p) * np.clip((q - p) @ (r - p) / ((r - p) @ (r - p)), 0, 1))) - w for p, r, w in seg)
    def free(g):
        for _ in range(30):
            q = A([g.uniform(x0 + .025, x1 - .025), g.uniform(y0 + .025, y1 - .025)])
            if dist(q) > .012: return q
        return q
    lumps(b, top, free, 330, s("i"), (.012, .027)); lumps(b, lambda x, y: top(x, y) + .026, lambda g: (g.uniform(.36, x1 - .04), y1 - .04 - abs(g.normal(0, .12))), 60, s("j"), (.014, .029)); lumps(b, lambda x, y: top(x, y) + .020, lambda g: (g.uniform(x0 + .03, x1 - .03), y0 + .03 + abs(g.normal(0, .02))), 34, s("k"), (.012, .024))
    E = lambda x, sy: [(x, sy * (D / 2 - .20), top(x, sy * (D / 2 - .20)) + .024), (x, sy * (D / 2 - .07), H + .010), (x, sy * (D / 2 + .010), H + .030), (x, sy * (D / 2 + .034), H - .07), (x, sy * (D / 2 + .036), H - .30)]
    wrack_over(b, E(-.62, -1), X, .034, 11, s("w0"), .085); wrack_over(b, E(.60, -1), X, .036, 13, s("w1"), .100); wrack_over(b, E(.30, 1), X, .034, 8, s("w2"), .10)
    b.lay_uv(); return res(b, [box_hull(-W / 2 - .004, W / 2 + .004, -D / 2 - .02, D / 2 + .02, 0, H + .018)], pivot="middle of the counter on the ground", view=dict(az=-116, eye=2.05, fill=1.02, ring=False), close=dict(at=(-.10, -.10, .85), dist=.95, az=-108, pitch=34), notes="Counter-high timber bin, 1.50 x 0.92 m, with fifteen slim silver mackerel in clear lump ice and bladder weed over the edges. Same place and size as ORRA-0362_FishCounter_MackerelOnIce of Batch_074, whose ice looks like paper scraps: use this one instead. M_BM_ClearIce is a see-through material (Translucent, Surface ForwardShading); where that costs too much, give the slot an opaque pale blue material with roughness 0.1. Customers stand at -Y (Unreal: +Y).")
def heap(seed):
    """Loose heap for a tub, a basket or the ground."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R = .255; m, n = 9, 40; a = np.linspace(0, 2 * math.pi, n, endpoint=False); q = np.linspace(0, 1, m); hz = lambda r: .085 * np.clip(1 - (r / R) ** 2, 0, 1) ** .8; V = [(0, 0, float(hz(0)))]; I = []
    for t in q[1:]: rr = R * t * (1 + .06 * np.sin(3 * a + 1) * t + .04 * np.sin(5 * a) * t); I.append(np.arange(n) + len(V)); V += [(x, y, z) for x, y, z in zip(rr * np.cos(a), rr * np.sin(a), hz(rr) + .006 * np.sin(rr * 60 + 4 * a) * (1 - t))]
    j = lambda r: np.roll(r, -1); F = [np.stack([0 * I[0], I[0], j(I[0]), 0 * I[0] - 1], 1)] + [np.stack([u, w, j(w), j(u)], 1) for u, w in zip(I[:-1], I[1:])]; k = len(V); V.append((0, 0, 0)); F.append(np.stack([np.full(n, k), j(I[-1]), I[-1], np.full(n, -1)], 1)); F = np.vstack(F); V = A(V, float); V[I[-1], 2] = 0; uv = V[:, :2] / core.TILE_M[SLUSH]; b.add(V, F, uv[np.where(F >= 0, F, F[:, :1])], vcol(V, seed, .2), SLUSH)
    def place(g): r, w = R * .93 * math.sqrt(g.random()), g.uniform(0, 6.283); return r * math.cos(w), r * math.sin(w)
    top = lambda x, y: float(hz(math.hypot(x, y))); lumps(b, top, place, 95, s("a"), (.014, .031), .72, .20); lumps(b, lambda x, y: top(x, y) + .030, lambda g: tuple(v * .62 for v in place(g)), 26, s("b"), (.015, .030), .80, .20); out = [(1.06 + .22 * g.random(), g.uniform(0, 6.283)) for _ in range(9)]; it = iter(out * 60); lumps(b, lambda x, y: 0., lambda g: (lambda q: (R * q[0] * math.cos(q[1]), R * q[0] * math.sin(q[1])))(next(it)), 9, s("c"), (.010, .019), 1., -.10)
    b.lay_uv(); return res(b, (), pivot="middle of the heap, z = 0 on what it lies on", view=dict(az=-60, eye=.55, fill=.86, ring=False), close=dict(at=(0, 0, .06), dist=.55, az=-60, pitch=26), notes="Heap of clear lump ice, 0.5 m across and 0.13 m high, for the ground, a basket or on top of the old ice in ORRA-0362_IceTub_Zinc (scale 1, z = 0.225 in the tub).")
