"""Things on and round the kitchen table: table of thick planks, board with a torn loaf, boat-shaped netting shuttle, heaped net, chair with a broad top rail, coat and scarf over its back.

z = 0 is the floor (table, chair) or the table top (everything that lies on it). The hanging cloth comes out of drapes.npz, see kt_drape_sim.py."""
import os
from np_base import *
import orra_core as core
from orra_core import tube, box_hull, blob, fbm, worley, sstep, ramp, mix, col, finish, warp, noise3
from orra_props import disc_hull, lathe
from orra_rooms import rnd, OILED
from orra_fittings import res, sheet
from orra_textiles import fringe
from kv_base import tb_view
from home_base import superell
from kt_room import DARKT
CAT = "Homes, textiles and interiors"; A = np.array; PIVT = "resting on a table, z = 0 is the table top"
D_ = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "drapes.npz")) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "drapes.npz")) else {}
TABLET = tint_instance("M_BM_TimberWeathered", "TableBrown", (.66, .51, .40)); CHAIRT = tint_instance(OILED, "ChairHoney", (.86, .74, .62)); BOARDT = tint_instance(OILED, "BoardBrown", (.66, .56, .48))
core.TILE_M.setdefault(TABLET, TILE_M["M_BM_TimberWeathered"])
for m_ in (CHAIRT, BOARDT): core.TILE_M.setdefault(m_, TILE_M[OILED])
# ------------------------------------------------------------------ bread
def tex_farmcrust(out, n=1024):
    """Crust of a farm loaf, 0.25 m: honey to dark brown, blistered, flour that stayed in streaks and in the fine cracks."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 4, 4, 5, 9201), fbm(n, 18, 18, 5, 9202), fbm(n, 150, 150, 3, 9203); F1, F2, I = worley(n, 60, 9204); G1, G2, J = worley(n, 9, 9205); bl = np.clip(1 - F1 * 1.6, 0, 1); q = np.abs(warp(fbm(n, 14, 14, 3, 9206), mid * .02, lo * .02)); crack = sstep(.030, .0, q) * sstep(-.15, .25, lo)
    t = np.clip(.52 + .34 * lo + .18 * mid + .06 * fine - .10 * bl, 0, 1); rgb = ramp(t, [(0, (.200, .085, .030)), (.35, (.400, .190, .065)), (.7, (.610, .345, .125)), (1, (.760, .510, .230))]); flour = np.clip(sstep(.02, .42, fbm(n, 5, 7, 6, 9207) + .35 * mid) * (.35 + .65 * sstep(-.35, .5, fine)) + .5 * crack, 0, 1); rgb = mix(rgb, col(.800, .730, .610) * np.ones((n, n, 3), np.float32), .62 * flour)
    finish(out, "FarmCrust", .25, rgb * (.94 + .06 * fine)[..., None], bl * .7 + mid * .8 - 1.2 * crack + .20 * fine, .62 + .24 * flour + .05 * fine, 0., ao_px=(2, 6))
def tex_opencrumb(out, n=1024):
    """Open crumb of a sour loaf, 0.25 m: cream, glossy walls, pores of very different sizes."""
    lo, mid, fine = fbm(n, 5, 5, 4, 9211), fbm(n, 24, 24, 4, 9212), fbm(n, 170, 170, 2, 9213); w1, w2 = fbm(n, 9, 9, 4, 9214) * .016, fbm(n, 9, 9, 4, 9215) * .016
    def pores(k, s, thr): F1, F2, I = worley(n, k, s); F1 = warp(F1, w1, w2); I = warp(I, w1, w2); r = thr * (.25 + .95 * I); return sstep(r, r * .62, F1)
    p = np.clip(np.maximum.reduce([pores(9, 9216, .34), .9 * pores(20, 9217, .40), .75 * pores(44, 9218, .42), .5 * pores(95, 9219, .45)]), 0, 1); t = np.clip(.68 + .18 * lo + .12 * mid + .05 * fine - .55 * p, 0, 1); rgb = ramp(t, [(0, (.420, .270, .130)), (.4, (.640, .480, .290)), (.75, (.830, .715, .530)), (1, (.905, .825, .670))]); finish(out, "OpenCrumb", .25, rgb, -p * 2.6 + .5 * mid + .25 * fine, .72 + .14 * p, 0., ao_px=(3, 9))
FCRUST = register_material("M_BM_FarmCrust", .25, tex_farmcrust); OCRUMB = register_material("M_BM_OpenCrumb", .25, tex_opencrumb)
def torn_loaf(L, W, H, seed):
    """Half a round loaf: domed crust, a torn face with deep pores towards +X, ragged lip of crust round it. Stands on z = 0, the tear lies at x = 0."""
    q = PBuf(); g = np.random.default_rng(seed); n, m = 40, 64; o = g.uniform(0, 9, 4); th = np.linspace(0, 2 * np.pi, m + 1)[:-1]
    def shell(s, a):                                                                           # s = 0 at the tear .. 1 at the far tip, a = angle round the loaf
        c = np.sqrt(np.clip(1 - s ** 2.5, 0, 1)); y = W / 2 * c * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .90; z = np.where(np.sin(a) > 0, H * .66 * np.abs(np.sin(a)) ** .92, -H * .34 * np.abs(np.sin(a)) ** .55) * c; x = -s * L + .012 * np.sin(3 * a + o[0]) * (1 - s) + .007 * np.sin(8 * a + o[1]) * (1 - s) ** 3; P = np.stack([x, y, z], -1)
        up_ = np.clip(np.sin(a), 0, 1); ear = np.exp(-((s - .42 - .16 * np.cos(a)) / .045) ** 2) * up_ ** .5; cut = np.exp(-((s - .52 - .16 * np.cos(a)) / .060) ** 2) * up_ ** .5; f = 1 + .060 * noise3(P.reshape(-1, 3) * 16, seed % 97).reshape(s.shape) + .022 * noise3(P.reshape(-1, 3) * 55, 5).reshape(s.shape) + .085 * ear - .095 * cut; return P * f[..., None]
    s = np.linspace(0, 1, n) ** .9; S_, A_ = np.meshgrid(s, th, indexing="ij"); P = shell(S_, A_); P[..., 2] += H * .34; P[..., 2] = np.where(P[..., 2] < .010, .10 * P[..., 2] + .0035 * np.clip(1 - P[..., 2] / .01, 0, 1) * 0, P[..., 2]); base = P[..., 2].min(); P[..., 2] -= base; I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4); V = P.reshape(-1, 3); arc_ = np.cumsum(np.r_[0, np.linalg.norm(np.diff(P[0], axis=0), axis=1)]); per = arc_[-1] + np.linalg.norm(P[0, 0] - P[0, -1]); su = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, m // 4], axis=0), axis=1))]
    ku = lambda f, w: np.stack([su[f // m], (arc_[f % m] + w * per)], -1); wr = (F % m == 0).any(1) & (F % m == m - 1).any(1); U = np.stack([ku(F[:, c], wr & (F[:, c] % m == 0)) for c in range(4)], 1) / .25 + g.random(2); C = np.tile([0., 0., .15, g.random()], (len(V), 1)); C[:, 2] = np.clip(.10 + .5 * (V[:, 2] < .006), 0, 1); d = V[F]; nn = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0]); mid = d.mean(1) - A([-L * .4, 0, H * .4])
    if (nn * mid).sum() < 0: F, U = F[:, ::-1], U[:, ::-1]
    q.add(V, F, U, C, FCRUST)
    # crumb: rings from the lip inwards, heaved and full of pits
    R = P[0]; ce = R.mean(0) + A([0, 0, .002]); k = 26; holes = [(g.uniform(-.40, .40) * W, H * (.18 + .56 * g.random()), r) for r in (.0165, .0125, .0110, .0095, .0085, .0075, .0065, .0060, .0055, .0050, .0045, .0045, .0040, .0040)]; rr = np.linspace(1, 0, k)[:-1] ** .85; T = []
    for i, f in enumerate(rr):
        r_ = ce + (R - ce) * (f if i else .985); y, z = r_[:, 1], r_[:, 2]; b_ = (1 - f ** 5); w = np.stack([y, z, 0 * y], 1); x = r_[:, 0] * f ** 3 + b_ * (.016 * noise3(w * 26 + 3, 11) + .0085 * noise3(w * 75, 13) + .004 * noise3(w * 170, 17) + .010) - (.0045 if i == 0 else 0)
        for hy, hz, hr in holes: dd = np.hypot((y - hy) / 1.15, (z - hz) / .9) / hr; x = x - b_ * 1.15 * hr * np.sqrt(np.clip(1 - dd ** 2, 0, 1)) + b_ * .12 * hr * np.exp(-((dd - 1.12) / .2) ** 2)
        T.append(np.stack([x, y, z], 1))
    T = np.vstack([np.concatenate(T), [[T[-1][:, 0].mean(), *ce[1:]]]]); K = len(rr); I = np.arange(K * m).reshape(K, m); j = np.roll(I, -1, 1); F = np.vstack([np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4), np.stack([I[-1], j[-1], 0 * j[-1] + K * m, 0 * j[-1] - 1], 1)]); d = T[np.where(F >= 0, F, F[:, :1])]; nn = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0])[:, 0].sum()
    if nn < 0: F = np.vstack([F[:-m, ::-1], np.stack([F[-m:, 1], F[-m:, 0], F[-m:, 2], F[-m:, 3]], 1)])
    q.add(T, F, T[np.where(F >= 0, F, F[:, :1])][..., 1:] / .25 + g.random(2), np.tile([0., 0., .08, .5], (len(T), 1)), OCRUMB)
    return q
def crumb_(b, p, w, seed): return blob(b, p, (w, w * .8, w * .7), OCRUMB if seed % 3 else FCRUST, seed, 1, .5)
def bread(seed):
    b = PBuf(); g = np.random.default_rng(seed); t = .028; q = PBuf(); core.block(q, (.40, .215, t), (0, 0, t / 2), mat=BOARDT, seed=seed, r=.0065, step=(.016, .016, .02), amp=.0010, freq=7, chips=0., grime=.5); R = .058
    def corners(V): x, y = np.abs(V[:, 0]), np.abs(V[:, 1]); lim = .20 - R + np.sqrt(np.clip(R ** 2 - np.clip(y - (.1075 - R), 0, R) ** 2, 0, None)); f = np.clip((x - (.20 - 2 * R)) / (2 * R), 0, 1); return np.c_[V[:, 0] - np.sign(V[:, 0]) * (.20 - lim) * f ** 1.5, V[:, 1:]]
    b.merge(q.deform(corners)); l = torn_loaf(.135, .158, .108, seed + 1); b.merge(l.xform(rot("z", -1.02), A([.075, .032, t - .0008])))
    for i in range(34): on = i < 20; p = A([.02 + .15 * g.random(), -.092 + .07 * g.random() ** 1.3, t]) if on else A([.06 + .30 * g.random(), -.13 - .06 * g.random(), 0]) if i < 28 else A([.225 + .10 * g.random(), -.05 + .10 * g.random(), 0]); w = g.uniform(.0014, .0048) * (1.5 if i in (3, 22, 29, 31) else 1); crumb_(b, p + Z * w * .55, w, seed * 3 + i)
    return res(b, [box_hull(-.20, .20, -.108, .108, 0, t), box_hull(-.02, .17, -.09, .13, t, t + .10)], pivot="middle of the board, " + PIVT, view=tb_view(.05, 42, .84, .30), close=dict(at=(.10, -.03, .07), dist=.36, az=-62, pitch=14), notes="Half a farm loaf, torn by hand, on a thick board with rounded corners; crumbs on the board and on the table. The left third of the board is free for a mug.")
# ------------------------------------------------------------------ table and chair
TL, TW, TH, TT = 1.60, .98, .765, .058
def table(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); w = [.185, .205, .190, .210, .190]; y = -TW / 2; q = PBuf()
    for i, v in enumerate(w): core.beam(q, (-TL / 2, y + v / 2, TH - TT / 2), (TL / 2, y + v / 2, TH - TT / 2), v - .0035, TT, TABLET, s("p", i), up=Z, r=.0085, step=(.045, .030, .03), amp=.0024, freq=5, chips=.004, grime=.5); y += v
    R = .085
    def f(V): x, yy = np.abs(V[:, 0]), np.abs(V[:, 1]); lim = TL / 2 - R + np.sqrt(np.clip(R ** 2 - np.clip(yy - (TW / 2 - R), 0, R) ** 2, 0, None)); k = np.clip((x - (TL / 2 - 2 * R)) / (2 * R), 0, 1); return np.c_[V[:, 0] - np.sign(V[:, 0]) * (TL / 2 - lim) * k ** 1.5, V[:, 1], V[:, 2] - .006 * np.clip((x - TL / 2 + .05) / .05, 0, 1) ** 2 - .006 * np.clip((yy - TW / 2 + .05) / .05, 0, 1) ** 2]
    b.merge(q.deform(f)); K = dict(r=.006, step=(.10, .05, .05), amp=.0016, chips=.003, grime=.55); lx, ly, zt = TL / 2 - .175, TW / 2 - .125, TH - TT - .001
    for e in (-1, 1):
        for c in (-1, 1): core.beam(b, (e * lx, c * ly, 0), (e * lx, c * ly, zt), .092, .092, TABLET, s("l", e, c), up=X, **K)
        core.beam(b, (e * lx, -ly + .044, zt - .062), (e * lx, ly - .044, zt - .062), .034, .118, TABLET, s("a", e), up=Z, **K); core.beam(b, (e * lx, -ly + .044, .165), (e * lx, ly - .044, .165), .042, .060, TABLET, s("st", e), up=Z, **K); core.beam(b, (-lx + .044, e * ly, zt - .062), (lx - .044, e * ly, zt - .062), .034, .118, TABLET, s("b", e), up=Z, **K)
        for x in (e * lx,): core.beam(b, (x + e * .0, -TW / 2 + .06, zt - .009), (x, TW / 2 - .06, zt - .009), .100, .020, TABLET, s("bt", x), up=Z, **dict(K, r=.003))
        [lathe(b, [(0, 0), (.0085, 0), (.0085, .0016), (0, .0022)], (e * lx + dx, c * (TW / 2 - .10 - .19 * k_), TH - .0014 - .0002), Z, 10, TABLET, s("pg", e, c, k_, dx), closed=False, grime=.9) for c in (-1, 1) for k_ in (0, 1, 2) for dx in (-.025,)]
    core.beam(b, (-lx + .020, 0, .165), (lx - .020, 0, .165), .050, .058, TABLET, s("ms"), up=Z, **K)
    return res(b, [box_hull(-TL / 2, TL / 2, -TW / 2, TW / 2, TH - TT, TH)] + [box_hull(e * lx - .05, e * lx + .05, c * ly - .05, c * ly + .05, 0, TH - TT) for e in (-1, 1) for c in (-1, 1)] + [box_hull(-lx, lx, -.03, .03, .13, .20)], pivot="middle of the table on the floor", view=dict(az=-118, eye=1.45, fill=.86), close=dict(at=(-.62, -.34, TH), dist=1.0, az=-128, pitch=24), notes="Kitchen table of five thick planks, 1.60 x 0.98 m, 0.765 m high: worn edges, rounded corners, square legs with stretchers.")
from kt_drape_sim import POST_X, REST, RAILS
def chair(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); K = dict(r=.006, step=(.05, .03, .03), amp=.0009, chips=.002, grime=.4); P = PBuf()
    for e in (-1, 1):
        z = np.linspace(0, .905, 16); sweep_(b, [(e * POST_X, REST(q), q) for q in z], .040, np.interp(z, [0, .4, .5, .905], [.032, .044, .044, .030]), CHAIRT, s("p", e)); core.beam(b, (e * .178, -.215, 0), (e * .172, -.205, .425), .038, .038, CHAIRT, s("f", e), up=Y, **K)
        core.beam(b, (e * .176, -.19, .195), (e * .186, REST(.195) - .010, .195), .020, .026, CHAIRT, s("sr", e), up=Z, **K); core.beam(b, (e * .174, -.19, .395), (e * .184, REST(.395) - .010, .395), .022, .052, CHAIRT, s("ar", e), up=Z, **K)
    core.beam(b, (-.165, -.206, .395), (.165, -.206, .395), .022, .052, CHAIRT, s("af"), up=Z, **K); core.beam(b, (-.175, REST(.395), .395), (.175, REST(.395), .395), .022, .052, CHAIRT, s("ab"), up=Z, **K); core.beam(b, (-.180, .012, .195), (.180, .012, .195), .018, .024, CHAIRT, s("cr"), up=Z, **K)
    q = PBuf(); w = .43 / 3
    for i in range(3): core.beam(q, (-.215 + (i + .5) * w, -.238, .434), (-.215 + (i + .5) * w, .200, .434), w - .0012, .024, CHAIRT, s("s", i), up=Z, r=.005, step=(.035, .030, .03), amp=.0007, chips=.002, grime=.4)
    b.merge(q.deform(lambda V: np.c_[V[:, 0] * (1 - .06 * np.clip((V[:, 1] - .0) / .2, 0, 1)), V[:, 1], V[:, 2] - .010 * np.exp(-((V[:, 0]) / .13) ** 2 - ((V[:, 1] + .02) / .13) ** 2) * (V[:, 2] > .434)]))
    for z, h, t in RAILS: x = np.linspace(-POST_X, POST_X, 13); lean = unit(A([0, REST(z + .05) - REST(z - .05), .10])); sweep_(b, [(a, REST(z) + .030 * (1 - (a / POST_X) ** 2), z) for a in x], t, h, CHAIRT, s("r", z), up=lean)
    return res(b, [box_hull(-.215, .215, -.24, .21, 0, .447), [(x, y + d, z) for x in (-.21, .21) for z, y in ((.44, REST(.44)), (.91, REST(.90))) for d in (-.02, .05)]], pivot="middle of the seat on the floor; the back is at +Y (Unreal: -Y)", view=dict(az=-128, eye=1.2, fill=.80), close=dict(at=(0, .27, .80), dist=.9, az=60, pitch=12), notes="Plain kitchen chair of honey-brown wood with a broad curved top rail, 0.90 m high, seat at 0.45 m. ORRA-0310_ChairCoat_TealAndRust hangs over its back: same place, same yaw.")
def sweep_(b, P, t, h, mat, seed, up=None):
    """Bar along P with cross-section t x h (h may change), corners rounded."""
    P = A(P, float); n = len(P); h = np.broadcast_to(h, (n,)); T = nrm(np.gradient(P, axis=0)); u = np.cross(T, X if up is None else A(up, float)); u = nrm(u); v = np.cross(u, T); q = superell(.5, .5, 7., 24); V = np.concatenate([p + np.outer(q[:, 0] * t, a) + np.outer(q[:, 1] * hh, c) for p, a, c, hh in zip(P, *((v, u) if up is None else (u, v)), h)]) if False else np.concatenate([p + np.outer(q[:, 0] * (t if up is not None else t), (X if up is None else a)) + np.outer(q[:, 1] * hh, (a if up is None else A(up, float))) for p, a, hh in zip(P, u, h)])
    m = len(q); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4); sl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; ar = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([q, q[:1]]) * (t, h.mean()), axis=0), axis=1))]; g = np.random.default_rng(seed); T_ = TILE_M[mat]; wr = (F % m == 0).any(1) & (F % m == m - 1).any(1); U = np.stack([np.stack([sl[F[:, c] // m], np.where(wr & (F[:, c] % m == 0), ar[-1], ar[F[:, c] % m])], -1) for c in range(4)], 1) / T_ + g.random(2)
    d = V[F]; nn = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0]); cc = P[F[:, 0] // m]
    if (nn * (d.mean(1) - cc)).sum() < 0: F, U = F[:, ::-1], U[:, ::-1]
    V = V + .0006 * noise3(V * 22, seed % 97)[:, None]; C = np.tile([0., 0., .22, g.random()], (len(V), 1)); b.add(V, F, U, C, mat)
    for e, i0, d_ in ((0, 0, -T[0]), (n - 1, (n - 1) * m, T[-1])):
        R = V[i0:i0 + m]; c = R.mean(0) + d_ * .0015; W = np.vstack([R, c]); k = np.arange(m); f = np.stack([k, (k + 1) % m, 0 * k + m, 0 * k - 1], 1); dd = W[f[:, :3]]
        if (np.cross(dd[:, 1] - dd[:, 0], dd[:, 2] - dd[:, 0]) @ d_).sum() < 0: f = f[:, [1, 0, 2, 3]]
        uv = np.vstack([q * (t, h[e]), [[0, 0]]]) / T_; b.add(W, f, uv[np.where(f >= 0, f, f[:, :1])][..., ::-1], np.tile([0., 0., .35, .5], (m + 1, 1)), mat)
    return b
# ------------------------------------------------------------------ coat and scarf
def tex_twill(out, n=1024):
    """Thick woollen cloth in a herringbone weave, 0.40 m, pale grey so that tints carry the colour: soft nap, flecks of lighter yarn, pilling."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 5, 5, 5, 9221), fbm(n, 28, 28, 4, 9222), fbm(n, 210, 210, 3, 9223); k = 16; c = (x * k + .012 * mid * 4) % 2; up = c < 1; f = c % 1; d = 96; ph = (y * d + np.where(up, f, 1 - f) * 6 + .25 * mid) % 1; rib = .5 + .5 * np.cos(2 * np.pi * ph); yarn = .5 + .5 * np.cos(2 * np.pi * x * 192); vee = np.minimum(f, 1 - f); fl = sstep(.40, .62, fbm(n, 120, 120, 2, 9224)); nap = sstep(-.2, .55, fbm(n, 60, 34, 4, 9225))
    t = np.clip(.52 + .16 * lo + .14 * mid + .16 * (rib - .5) + .12 * fine + .05 * (yarn - .5), 0, 1); rgb = ramp(t, [(0, (.400, .400, .395)), (.5, (.640, .635, .620)), (1, (.830, .820, .790))]); rgb = mix(rgb, col(.900, .870, .780) * np.ones((n, n, 3), np.float32), .34 * fl); rgb = mix(rgb, rgb * .80, sstep(.05, .0, vee) * .6)
    finish(out, "WoolTwill", .40, rgb, rib * .55 * (1 - .4 * nap) + .15 * yarn + .5 * nap + .35 * fine + .5 * mid, .93 + .03 * fine, 0., ao_px=(2, 4))
TWILL = register_material("M_BM_WoolTwill", .40, tex_twill); TEAL = tint_instance(TWILL, "Teal", (.052, .105, .120), False); RUST = tint_instance(TWILL, "Rust", (.500, .125, .045), False); HORN = tint_instance(OILED, "HornButton", (1.05, .95, .80))
for m_, k_ in ((TEAL, TWILL), (RUST, TWILL), (HORN, OILED)): core.TILE_M.setdefault(m_, TILE_M[k_])
def fine_grid(G, k=2):
    """k times finer grid through the same points (cubic)."""
    G = A(G, float)
    for ax in (0, 1):
        H = np.moveaxis(G, ax, 0); n = len(H); t = np.linspace(0, n - 1, (n - 1) * k + 1); i = np.clip(t.astype(int), 0, n - 2); f = (t - i)[:, None, None]; p = lambda j: H[np.clip(j, 0, n - 1)]; a, b_, c, d = p(i - 1), p(i), p(i + 1), p(i + 2); G = np.moveaxis(.5 * (2 * b_ + (c - a) * f + (2 * a - 5 * b_ + 4 * c - d) * f ** 2 + (3 * b_ - a - 3 * c + d) * f ** 3), 0, ax)
    return G
def normals(G): n = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); return n / np.maximum(np.linalg.norm(n, axis=-1), 1e-9)[..., None]
def closed_sheet(b, G, t, mat, seed):
    """Tube-like cloth: grid ring x length with thickness, open at both ends."""
    G = np.concatenate([G, G[:1]]); return sheet(b, G, mat, seed, t)
def coat(seed):
    b = PBuf(); g = np.random.default_rng(seed); G = A(D_["coat"], float); N = normals(G); out_ = 1 if N[:, -20:, 1].mean() > 0 else -1; sheet(b, G if out_ > 0 else G[::-1], TEAL, seed, .0052); S_ = A(D_["sleeve"], float); closed_sheet(b, S_, .0045, TEAL, seed + 1)
    n, m = G.shape[:2]; f = lambda i, j: G[i, j] + N[i, j] * out_ * .0026
    for k, j in enumerate(np.linspace(int(m * .42), m - 12, 5).astype(int)): i = n - 5; p, nn = f(i, j), N[i, j] * out_; rnd(b, [(0, -.001), (.0120, -.001), (.0128, .0018), (.0115, .0040), (.0095, .0044), (.0080, .0030), (0, .0030)], p, HORN, seed + 20 + k, 20, axis=nn)
    for off, r in ((1, .0030), (9, .0014)): tube(b, A([f(n - 1 - off, j) + N[n - 1 - off, j] * out_ * .0004 for j in range(1, m - 1)]), r, TEAL, 5, seed + 30 + off, grime=.5)      # rolled edge and stitching of the front
    tube(b, A([f(i, m - 7) for i in range(1, n - 1)]), .0014, TEAL, 5, seed + 41, grime=.5)
    R = np.concatenate([S_, S_[:1]]); [tube(b, R[:-1, j] + (R[:-1, j] - R[:-1, j].mean(0)) * .03, .0018, TEAL, 5, seed + 50 + j, closed=True, grime=.5) for j in (-5,)]
    C = A(D_["scarf"], float); Nc = normals(C); oc = 1 if Nc[:, -30:, 1].mean() > 0 else -1; sheet(b, C if oc > 0 else C[::-1], RUST, seed + 2, .0058); fringe(b, C[:, 0], unit(C[20, 0] - C[20, 4]), .070, RUST, seed + 3, 26, .0026); fringe(b, C[:, -1], unit(C[20, -1] - C[20, -5]), .070, RUST, seed + 4, 26, .0026)
    V = np.vstack([G.reshape(-1, 3), C.reshape(-1, 3), S_.reshape(-1, 3)]); lo, hi = V.min(0), V.max(0); return res(b, [box_hull(lo[0], hi[0], REST(.7) + .02, hi[1], lo[2], .95), box_hull(lo[0], hi[0], lo[1], REST(.9) + .02, .60, .95)], pivot="same as ORRA-0310_KitchenChair_BroadRail (middle of the seat on the floor): put both at one place with one yaw", view=dict(az=62, eye=1.2, fill=.86, ground=False, refs=False), close=dict(at=(-.05, .33, .74), dist=.85, az=66, pitch=10), notes="Dark teal wool coat with horn buttons and a rust-red scarf, hung over the back of ORRA-0310_KitchenChair_BroadRail. The drape was computed on that chair; on another chair it does not fit.")
# ------------------------------------------------------------------ net and shuttle
def shuttle(seed, L=.36, W=.060):
    """Boat-shaped netting shuttle cut from one piece, twine on an iron pin in the slot."""
    b = PBuf(); m = 96; a = np.linspace(0, 2 * np.pi, m + 1)[:-1]; c, s_ = np.cos(a), np.sin(a); xo = L / 2 * np.sign(c) * np.abs(c) ** .92; yo = W / 2 * np.sign(s_) * np.clip(1 - (np.abs(xo) / (L / 2)) ** 2.1, 0, 1) ** .92 * (np.abs(s_) > 0); xi, yi = superell(.098, .0185, 3.2, m).T; o = np.argsort(np.argsort(a)); zt = lambda x: .0290 + .010 * np.clip(np.abs(x) / (L / 2), 0, 1) ** 2.4; zb = lambda x: .022 * np.clip(np.abs(x) / (L / 2), 0, 1) ** 2.6; rows = []
    def ring(k, z, dz): x, y = xo * (1 - k) + xi * k, yo * (1 - k) + yi * k; return np.stack([x, y, (zt(x) if z else zb(x)) + dz], 1)
    prof = [(0., 1, -.0100), (0.03, 1, -.0045), (.10, 1, -.0012), (.24, 1, 0.), (.55, 1, .0004), (.88, 1, -.0004), (.97, 1, -.0020), (1., 1, -.0050), (1., 1, -.0130), (1., 0, .0070), (1., 0, .0030), (.95, 0, .0008), (.60, 0, 0.), (.25, 0, .0010), (.08, 0, .0050), (0.02, 0, .0095)]; V = np.concatenate([ring(*p) for p in prof]); n = len(prof); I = np.arange(n * m).reshape(n, m); j, k = np.roll(I, -1, 1), np.roll(I, -1, 0); F = np.stack([I, j, np.roll(j, -1, 0), k], -1).reshape(-1, 4); d = V[F]; nn = np.cross(d[:, 2] - d[:, 0], d[:, 3] - d[:, 1])
    if nn[3 * m:4 * m, 2].sum() < 0: F = F[:, ::-1]; nn = -nn
    side = np.abs(nn[:, 2]) < np.abs(nn[:, 1]) * 1.2; d = V[F]; U = np.where(side[:, None, None], d[..., [0, 2]], d[..., [0, 1]]) / TILE_M[OILED] + .3; V = V + .0004 * noise3(V * 40, 3)[:, None]; b.add(V, F, U, np.tile([0., 0., .2, .4], (len(V), 1)), CHAIRT); zc = .0165; tube(b, [(-.106, 0, zc), (.106, 0, zc)], .0024, IRON, 8, seed + 1)
    q = PBuf(); lathe(q, [(0, -.062), (.0100, -.060), (.0125, -.03), (.0130, 0), (.0125, .03), (.0100, .060), (0, .062)], (0, 0, 0), Z, 14, ROPE, seed + 2, closed=False, grime=.8); b.merge(q.xform(rot("y", math.pi / 2), A([-.012, 0, zc]))); nt = 33; t = np.linspace(0, nt * 2 * np.pi, nt * 12 + 1); x = np.linspace(-.058, .058, len(t)); f = np.interp(np.abs(x), [0, .03, .058], [.0143, .0138, .0116]); tube(b, np.stack([x - .012 + .0025 * np.sin(t * .23), f * np.cos(t), zc + f * np.sin(t)], 1), .0017, ROPE, 5, seed + 3)
    tube(b, path(seed, [(.044, .004, zc + .013), (.058, .006, .034), (.075, .020, .0335), (.090, .036, .018), (.105, .050, .0022), (.150, .070, .0020), (.190, .045, .0020)], .001, 40), .0017, ROPE, 5, seed + 4); return res(b, [box_hull(-.18, .18, -.03, .03, 0, .04)], pivot="middle of the shuttle, " + PIVT, view=tb_view(.018, 55, .84, .22), close=dict(at=(0, 0, .02), dist=.30, az=-62, pitch=28), notes="Netting shuttle in the shape of a small boat, cut from one piece of wood, 0.36 m long, twine wound on an iron pin.")
def heap(seed):
    """Net thrown down on the table; the folds come from drapes.npz, the meshes are laid on them."""
    G = A(D_["net"], float) * [.66, .66, .80]; n, m = G.shape[:2]; b = PBuf()
    def fn(u, v): a, c = min(max(u, 0), 1) * (n - 1), min(max(v, 0), 1) * (m - 1); i, j = min(int(a), n - 2), min(int(c), m - 2); f, g_ = a - i, c - j; p = (G[i, j] * (1 - f) + G[i + 1, j] * f) * (1 - g_) + (G[i, j + 1] * (1 - f) + G[i + 1, j + 1] * f) * g_; return A([p[0], p[1], max(p[2], .0030)])
    net_on(b, fn, 40, 30, seed, .00135, sub=2, border=(lambda t: (t, 0.), lambda t: (t, 1.))); V = G.reshape(-1, 3); lo, hi = V.min(0), V.max(0); return res(b, [box_hull(lo[0], hi[0], lo[1], hi[1], 0, hi[2] * .7)], pivot="middle of the heap, " + PIVT, view=tb_view(.05, 45, .84, .30), close=dict(at=(0, -.1, .04), dist=.45, az=-104, pitch=22), notes="Fine fishing net thrown down in folds: real knotted meshes of about 40 mm. For a table, a quay wall or a boat; it does not move.")
ROWS = [(299, "KitchenTable_ThickPlanks", table), (288, "BreadBoard_TornFarmLoaf", bread), (310, "KitchenChair_BroadRail", chair), (310, "ChairCoat_TealAndRust", coat), (91, "NettingShuttle_BoatShaped", shuttle), (91, "NetHeap_ThrownOnTable", heap)]
