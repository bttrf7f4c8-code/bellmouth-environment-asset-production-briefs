"""Plants of the kitchen: trailing plant with heart-shaped leaves (large pot, small pot, loose shoots over the opening), rosemary in a clay pot, tall flowering lavender for the balcony.

The heart leaf is cut out as geometry with its own texture; there is no alpha."""
from np_base import *
import orra_core as core
from orra_core import tube, box_hull, blob, fbm, worley, sstep, ramp, mix, col, finish, warp, noise3
from orra_props import disc_hull, lathe
from orra_rooms import rnd
from orra_fittings import res, TERRA, SOIL
from kv_base import tb_view
from sl_paint import lav_spikes
CAT = "Homes, textiles and interiors"; A = np.array
OUT = A([(0, 1.0), (6, .93), (13, .82), (22, .73), (34, .665), (48, .63), (64, .610), (82, .600), (100, .585), (118, .560), (134, .515), (150, .440), (163, .345), (172, .22), (178, .08)], float)
def radius(p): return np.interp(np.abs(p), OUT[:, 0], OUT[:, 1])
SP, X0, Y0 = 1.60, -.80, -.52                                                                  # the picture spans 1.6 blade lengths
def tex_heart(out, n=1024):
    """One heart-shaped leaf: waxy green blade, pale midrib and arching side ribs, lighter cloud between them. Stalk point at x = 0, y = 0, tip at y = 1."""
    yy, xx = np.meshgrid(1 - (np.arange(n) + .5) / n, (np.arange(n) + .5) / n, indexing="ij"); f1, f2, f3 = fbm(n, 4, 4, 5, 9101), fbm(n, 26, 26, 4, 9102), fbm(n, 170, 170, 2, 9103); x, y = X0 + SP * xx + .008 * f1, Y0 + SP * yy + .008 * f2; r = np.hypot(x, y); ph = np.degrees(np.arctan2(x, y)); R = radius(ph); ax = np.abs(x)
    main = sstep(.020, .006, ax / np.clip(1.15 - y, .25, 1.3)) * (y > -.04); s = (y + .16 - .78 * ax + .55 * ax ** 2) / 1.05 * 6.2 + np.where(x > 0, .38, 0); sd = np.abs(s % 1 - .5) * 2; side = sstep(.115, .030, sd) * sstep(.02, .07, ax) * np.clip(1.15 - ax / np.maximum(R, .2), 0, 1); q = np.abs(warp(fbm(n, 30, 30, 2, 9104), f1 * .02, f2 * .01)); net = sstep(.08, .0, q); puff = sstep(.0, .75, sd) * (1 - main)
    g = np.clip(.38 + .16 * f1 + .07 * f2 + .20 * puff + .04 * f3, 0, 1); rgb = ramp(g, [(0, (.075, .150, .040)), (.4, (.135, .235, .060)), (.75, (.215, .335, .090)), (1, (.330, .440, .140))]); cloud = sstep(.10, .5, fbm(n, 7, 7, 5, 9105)) * sstep(.05, .5, sd); rgb = mix(rgb, col(.400, .480, .180), .28 * cloud); rgb = mix(rgb, col(.330, .400, .170), .12 * net); rgb = mix(rgb, col(.420, .490, .220), .55 * side); rgb = mix(rgb, col(.560, .600, .320), .9 * main); edge = sstep(.045, .0, R - r); rgb = mix(rgb, col(.300, .330, .100), .5 * edge)
    finish(out, "HeartLeaf", .16, np.clip(rgb * 1.12, 0, 1), 1.3 * puff - .8 * side - 1.1 * main + .10 * f3, .36 + .07 * f1 + .05 * f2)
HEART = register_material("M_BM_HeartLeaf", 1., tex_heart, kind="foliage")
YOUNG = tint_instance(HEART, "Young", (1.62, 1.36, .82)); core.MAT_KIND[YOUNG] = "foliage"; core.TILE_M.setdefault(YOUNG, 1.)
_a = np.r_[-OUT[::-1, 0], OUT[1:, 0]]; _r = radius(_a)
def hearts(b, P, D, U, L, seed, mat=HEART, sway=.5):
    """P = end of the stalk, D = direction to the tip, U = upper side, L = blade length from the stalk to the tip. 84 triangles each."""
    if len(P) == 0: return b
    g = np.random.default_rng(seed); n = len(P); P, D = A(P, float), nrm(A(D, float)); Sx = nrm(np.cross(D, A(U, float))); Un = np.cross(Sx, D); m = len(_a); fr = (0., .52, 1.); t = np.radians(_a); T = np.concatenate([[[0, 0]]] + [np.stack([np.sin(t) * _r * f, np.cos(t) * _r * f], 1) for f in fr[1:]]); x, y = T.T
    fd = g.uniform(.10, .34, (n, 1)); dr = g.uniform(.16, .42, (n, 1)); sd = g.uniform(-.02, .30, (n, 1)); tw = g.normal(0, .16, (n, 1)); wv = g.uniform(0, 6.28, (n, 1)); z = fd * (np.abs(x)[None] - .9 * x[None] ** 2) - dr * np.clip(y[None], 0, 2) ** 2 - .30 * np.clip(-y[None], 0, 1) ** 1.2 - sd * x[None] ** 2 + tw * x[None] * y[None] + .030 * np.sin(np.degrees(np.arctan2(x, y))[None] * .07 + wv) * np.hypot(x, y)[None] ** 2
    L_ = np.broadcast_to(np.asarray(L, float), (n,))[:, None]; V = P[:, None] + (Sx[:, None] * x[None, :, None] + D[:, None] * y[None, :, None] + Un[:, None] * z[..., None]) * L_[..., None]; k = np.arange(m - 1); o = 1; F = np.concatenate([np.stack([0 * k, 1 + k + 1, 1 + k], 1), np.stack([o + k, o + k + 1, o + m + k + 1], 1), np.stack([o + k, o + m + k + 1, o + m + k], 1)]); nv = len(T)
    e1, e2 = V[:, F[:, 1]] - V[:, F[:, 0]], V[:, F[:, 2]] - V[:, F[:, 0]]; fn = np.cross(e1, e2); flip = (fn * Un[:, None]).sum(-1).mean() < 0; F = F[:, ::-1] if flip else F; fn = -fn if flip else fn; N = np.zeros_like(V)
    for j in range(3): np.add.at(N, (slice(None), F[:, j]), fn)
    N = nrm(N); uv = np.stack([(x * .985 - X0) / SP, (y * .985 - Y0) / SP], 1); G = (F[None] + (np.arange(n) * nv)[:, None, None]).reshape(-1, 3); C = np.stack([np.zeros((n, nv)), np.zeros((n, nv)), np.zeros((n, nv)) + .04, np.repeat(g.random((n, 1)), nv, 1)], -1).reshape(-1, 4); W = np.stack([np.full(n * nv, sway) + .15 * np.tile(np.hypot(x, y), n), np.repeat(g.random(n), nv)], 1)
    return b.add(V.reshape(-1, 3), G, uv[F][None].repeat(n, 0).reshape(-1, 3, 2), C, mat, n=N.reshape(-1, 3), w=np.clip(W, 0, 1))
def shoot(b, Q, seed, L0, L1, pitch, H, out=None, r=(.0026, .0011), start=.0):
    """Leaves on short stalks along the line Q, sides in turn, sizes from L0 to L1; the last leaves are young and light. H collects the leaves."""
    g = np.random.default_rng(seed); n = len(Q); limb(b, Q, np.linspace(r[0], r[1], n), ATLAS, seed, seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .7)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; at_ = lambda h: A([np.interp(h, s, Q[:, k]) for k in range(3)]); h = start * s[-1] + .02; i = 0
    while h < s[-1] - .004:
        f = h / s[-1]; p = at_(h); T = unit(at_(min(h + .02, s[-1])) - at_(max(h - .02, 0))); o = unit((p * A([1, 1, 0]) if out is None else A(out, float)) + 1e-6); w = unit(np.cross(T, o) + 1e-6); e = 1 if i % 2 else -1; L = (L0 + (L1 - L0) * f ** .8) * g.uniform(.82, 1.16); st = unit(w * e * g.uniform(.6, 1.1) + o * g.uniform(.35, .9) + Z * .35 + T * .2); c = p + st * L * g.uniform(.32, .62); limb(b, A([p, p + st * L * .28 + Z * .004, c]), A([.0014, .0012, .0011]), ATLAS, key_seed(seed, i), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(.5, .6))
        d = unit(st * .40 - Z * g.uniform(.55, 1.15) + o * g.uniform(.05, .55) + w * e * .25); u = unit(o * g.uniform(.75, 1.1) + Z * g.uniform(.25, .8) + w * e * g.uniform(-.1, .4)); H[f > .72].append((c, d, u, L)); h += pitch * (.72 + .55 * L / L0) * g.uniform(.8, 1.2); i += 1
    H[True].append((Q[-1], unit(Q[-1] - Q[-2] + o * .3), unit(o + Z * .3), L1 * .8)); return b
def put_hearts(b, H, seed):
    for k in (False, True):
        if H[k]: P, D, U, L = zip(*H[k]); hearts(b, P, D, U, A(L), seed + k, YOUNG if k else HEART)
    return b
def clay_pot(b, r, H, seed, saucer=False, mat=TERRA, n=52):
    """Hand-turned clay pot with a rolled rim, filled with earth; r = radius under the rim."""
    o = 0.
    if saucer: rnd(b, [(0, 0), (r * .86, 0), (r * .98, .020), (r * .96, .023), (r * .88, .010), (0, .009)], (0, 0, 0), mat, seed + 1, n, grime=.6); o = .0085
    w = lambda th, q: q * (1 + .006 * np.sin(2 * th + 1) + .003 * np.sin(5 * th)); rnd(b, [(0, o), (r * .66, o), (r * .69, o + .005), (r * .80, H * .40), (r * .93, H * .80), (r * .95, H * .815), (r * 1.045, H * .825), (r * 1.075, H * .85), (r * 1.085, H * .96), (r * 1.06, H * .99), (r * 1.02, H), (r * .965, H * .985), (r * .93, H * .90), (0, H * .90)], (0, 0, 0), mat, seed, n, grime=.55, rfn=w)
    g = np.random.default_rng(seed); q = PBuf(); rnd(q, [(0, H * .895), (r * .945, H * .895), (r * .94, H * .915), (r * .5, H * .93), (0, H * .935)], (0, 0, 0), SOIL, seed + 2, 28); b.merge(q)
    for i in range(16): a, u = g.uniform(0, 6.28), r * .8 * math.sqrt(g.random()); s = g.uniform(.003, .008); blob(b, (u * math.cos(a), u * math.sin(a), H * .925), (s, s, s * .7), SOIL, seed + 9 + i, 1, .3)
    return b
def big_heart(seed):
    """Large plant for the upper shelf: a full head of leaves and nine shoots that fall over the shelf edge."""
    b = PBuf(); g = np.random.default_rng(seed); r, Hp = .098, .165; clay_pot(b, r, Hp, seed); H = {False: [], True: []}; zs = Hp * .92
    for i in range(48):                                                                        # head: single leaves on long stalks
        a = i * 2.4 + g.normal(0, .3); u = math.sqrt((i + .5) / 48); el = 1.42 - 1.35 * u + g.normal(0, .10); Ls = g.uniform(.10, .20) + .11 * u; e = A([math.cos(a), math.sin(a), 0]); q0 = A([.045 * math.cos(a) * u, .045 * math.sin(a) * u, zs - .004]); q = path(key_seed(seed, i), [q0, q0 + (e * math.cos(el) * .35 + Z * .55) * Ls, q0 + (e * math.cos(el) * .85 + Z * max(math.sin(el), .25)) * Ls], .002, 7); limb(b, q, np.linspace(.0024, .0016, 7), ATLAS, key_seed(seed, "h", i), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .4)); d = unit(e * g.uniform(.45, 1.) - Z * g.uniform(.25, 1.1) * (.4 + u)); up = unit(Z * g.uniform(.6, 1.) + e * g.uniform(.2, .9)); H[False].append((q[-1], d, up, g.uniform(.078, .118)))
    for k in range(10):
        a = -math.pi / 2 + (k - 4.5) * .30 + g.normal(0, .10); LL = (.62, .98, .48, 1.06, .80, .66, .94, .42, .74, .55)[k] * g.uniform(.94, 1.05); e = A([math.cos(a), math.sin(a), 0]); f = (.160 + .035 * g.random()) / max(-e[1], .55); o = e * .04 + Z * zs; sw = np.cross(Z, e); q = [o, e * f * .55 + Z * (zs + .075 + g.uniform(0, .03)), e * f * .95 + Z * (zs + .03), e * (f + .01) + Z * (zs - LL * .22), e * (f + .005) + sw * g.normal(0, .035) + Z * (zs - LL * .52), e * (f + .02 * g.random()) + sw * g.normal(0, .05) + Z * (zs - LL * .8), e * (f + .025 * g.random()) + sw * g.normal(0, .06) + Z * (zs - LL)]
        Q = path(key_seed(seed, "t", k), q, .004, int(26 + LL * 22)); shoot(b, Q, key_seed(seed, "s", k), .098, .040, .060, H, start=.10)
    put_hearts(b, H, seed + 3); return res(b, [disc_hull(r * 1.08, 0, Hp, 10)], pivot="under the pot, 0.13 m behind the front edge of the shelf; the shoots fall down to 0.95 m below it at -Y (Unreal: +Y)", view=dict(az=-104, eye=-.10, fill=.84, lens=60, ground=False, refs=False), close=dict(at=(0, -.17, .10), dist=.85, az=-100, pitch=8), notes="Large trailing plant with waxy heart-shaped leaves, 0.6 m wide, shoots up to 1 m long. The leaves are cut out as geometry; two slots: grown leaves and young light ones. Give both the shading model Two Sided Foliage.")
def small_heart(seed):
    b = PBuf(); g = np.random.default_rng(seed); r, Hp = .062, .105; clay_pot(b, r, Hp, seed); H = {False: [], True: []}; zs = Hp * .92
    for i in range(17): a = i * 2.4; u = math.sqrt((i + .5) / 17); Ls = g.uniform(.05, .10) + .05 * u; e = A([math.cos(a), math.sin(a), 0]); q0 = A([.02 * math.cos(a), .02 * math.sin(a), zs]); q = A([q0, q0 + e * Ls * .3 + Z * Ls * .7, q0 + e * Ls * (.4 + .5 * u) + Z * Ls * (1. - .4 * u)]); limb(b, q, A([.0018, .0015, .0012]), ATLAS, key_seed(seed, i), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .4)); H[i % 5 == 0].append((q[-1], unit(e * .8 - Z * g.uniform(.2, .9)), unit(Z * .8 + e * .5), g.uniform(.050, .075)))
    for k in range(6): a = -math.pi / 2 + (k - 2.5) * .42 + g.normal(0, .1); LL = (.30, .52, .24, .60, .38, .28)[k]; e = A([math.cos(a), math.sin(a), 0]); f = .115 / max(-e[1], .6); sw = np.cross(Z, e); Q = path(key_seed(seed, "t", k), [e * .02 + Z * zs, e * f * .6 + Z * (zs + .05), e * f + Z * (zs + .01), e * (f + .01) + sw * g.normal(0, .02) + Z * (zs - LL * .5), e * (f + .02) + sw * g.normal(0, .04) + Z * (zs - LL)], .003, 26); shoot(b, Q, key_seed(seed, "s", k), .070, .034, .050, H, start=.10)
    put_hearts(b, H, seed + 3); return res(b, [disc_hull(r * 1.08, 0, Hp, 10)], pivot="under the pot, 0.09 m behind the front edge of the shelf; the shoots fall down to 0.5 m below it at -Y (Unreal: +Y)", view=dict(az=-104, eye=-.10, fill=.82, lens=60, ground=False, refs=False), close=dict(at=(0, -.10, .06), dist=.6, az=-100, pitch=8), notes="Small trailing plant with heart-shaped leaves for a narrow shelf.")
def shoots(seed):
    """Loose shoots of a climber that hang down in front of an opening; no pot."""
    b = PBuf(); g = np.random.default_rng(seed); H = {False: [], True: []}
    for k in range(7): x = (-.30, -.20, -.12, -.03, .07, .18, .29)[k] + g.normal(0, .02); LL = (.20, .34, .26, .52, .40, .24, .16)[k]; Q = path(key_seed(seed, k), [(x + .02, .10, .05), (x, .03, .055), (x - .01, -.015, .01), (x - .02 + g.normal(0, .015), -.035, -LL * .5), (x - .01 + g.normal(0, .03), -.045, -LL)], .004, 26); shoot(b, Q, key_seed(seed, "s", k), .085, .036, .052, H, out=(.1, -1, 0), start=.12)
    limb(b, path(seed, [(-.42, .09, .045), (-.2, .10, .058), (.05, .09, .050), (.25, .10, .060), (.44, .09, .048)], .004, 24), np.full(24, .0042), BARK_OAK, seed, seg=6, k_sp=99, sp=(.05, .1), sway=(0, .1)); put_hearts(b, H, seed + 3); return res(b, (), pivot="on the lower front edge of a lintel or eave, middle; the shoots hang down in front of it at -Y (Unreal: +Y), the woody stem lies on top of the ledge", view=dict(az=-104, eye=-.10, fill=.80, lens=60, ground=False, refs=False), close=dict(at=(0, -.03, -.12), dist=.62, az=-100, pitch=4), notes="Hanging shoots of a climber with heart-shaped leaves, 0.7 m wide, up to 0.55 m long, for the upper edge of a door or window opening. No collision.")
def rosemary_pot(seed):
    b = PBuf(); g = np.random.default_rng(seed); r, Hp = .088, .150; clay_pot(b, r, Hp, seed, saucer=True); PT, DT, S_, SH = [], [], [], []; N0 = 34
    for k in range(N0):
        a = k * 2.4 + g.normal(0, .25); u = math.sqrt((k + .5) / N0); L = g.uniform(.17, .30) * (1 - .18 * u ** 2); q = arc(A([.052 * u * math.cos(a), .052 * u * math.sin(a), Hp * .90]), a, .06 + .62 * u, -.45 * u + g.normal(0, .12), L, 8); limb(b, q, np.linspace(.0024, .0010, 8), BARK_OAK, key_seed(seed, k), k_sp=8, sp=(.06, .2), sway=(0, .4), seg=4)
        for j in range(1, 7): e = q[j + 1] - q[j]; PT.append(q[j]); DT.append(unit(e)); S_.append(float(np.linalg.norm(e))); SH.append(.35 * (1 - j / 7))
        for j in range(3): t = g.uniform(.35, .85); p = A([np.interp(t, np.linspace(0, 1, 8), q[:, c]) for c in range(3)]); e = unit(unit(q[-1] - q[-3]) * .7 + UP * .6 + g.normal(0, .35, 3)); l = g.uniform(.04, .09); spikes(b, [p], [p + e * l], .0009, CELL["stalk_green"], .3, .4, 0., seed + k, 3); PT.append(p); DT.append(e); S_.append(l); SH.append(.1)
    needles(b, A(PT), A(DT), 135, .0260, .0046, "needle_dwarf", seed + 3, A(S_), .95, (A([0, 0, Hp + .08]), A([.18, .18, .20])), A(SH), .45, 0., .20)
    return res(b, [disc_hull(r * 1.08, 0, Hp, 10), disc_hull(.14, Hp, Hp + .24, 8)], pivot="centre of the base, resting on a table or shelf", view=tb_view(.18, 62, .84, .16), close=dict(at=(0, 0, .20), dist=.50, az=-76, pitch=12), notes="Rosemary in a clay pot with saucer, 0.42 m high. Needles are single leaves of the foliage atlas.")
def tall_lavender(seed):
    b = PBuf(); g = np.random.default_rng(seed); r, Hp = .150, .315; clay_pot(b, r, Hp, seed, saucer=True, n=60); Q = []; zs = Hp * .90; P, D, U, L = [], [], [], []
    for i in range(36):
        a = i * 2.4 + g.normal(0, .3); u = math.sqrt((i + .5) / 36); l = g.uniform(.40, .66) * (1 - .20 * u); q = arc(A([.09 * u * math.cos(a), .09 * u * math.sin(a), zs]), a, .04 + .46 * u, .10 * u + g.normal(0, .10), l, 12); limb(b, q, np.linspace(.0030, .0016, 12), ATLAS, key_seed(seed, i), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .7)); Q.append(q)
        for j, t in enumerate(np.linspace(.05, .56, 9)): p = A([np.interp(t, np.linspace(0, 1, 12), q[:, c]) for c in range(3)]); x = a + j * 1.57 + g.normal(0, .4); [(P.append(p), D.append(unit(A([math.cos(y), math.sin(y), g.uniform(.1, .9)]))), U.append(UP), L.append(g.uniform(.055, .105) * (1.1 - .75 * t))) for y in (x, x + math.pi)]
    lav_spikes(b, Q, .185, seed + 5, ("petal_purple", "petal_purple", "petal_purple", "petal_purple", "seedhead"), r=.0085, whorls=11, petals=8, size=(.0165, .0145), sway=.7)
    leaves(b, A(P), A(D), A(U), A(L), A(L) * .30, CELL["creeper"], LEAF4, .30, None, shade=.15, sway=.5)
    H = {False: [], True: []}
    for k in range(5): a = math.pi + (k - 2) * .45; e = A([math.cos(a), math.sin(a), 0]); l = g.uniform(.16, .30); Qk = path(key_seed(seed, "c", k), [e * .10 + Z * zs, e * .155 + Z * (zs + .06), e * .20 + Z * (zs + .02), e * (.215 + .04 * g.random()) + Z * (zs - l)], .004, 16); shoot(b, Qk, key_seed(seed, "cs", k), .062, .036, .042, H, start=.12)
    H = {False: [], True: H[False] + H[True]}; put_hearts(b, H, seed + 8)
    return res(b, [disc_hull(r * 1.08, 0, Hp, 10), disc_hull(.20, Hp, .80, 8)], pivot="centre of the base on the ground", view=dict(az=-112, eye=1.0, fill=.84, lens=60), close=dict(at=(0, 0, .74), dist=.75, az=-100, pitch=8), notes="Tall lavender in full flower in a clay pot, a light green creeper falling over the rim at -X. 0.95 m high.")
ROWS = [(273, "HeartLeaf_BigTrailingPot", big_heart), (273, "HeartLeaf_SmallTrailingPot", small_heart), (273, "HeartLeaf_HangingShoots", shoots), (274, "RosemaryPot_Kitchen", rosemary_pot), (274, "TallLavenderPot_InFlower", tall_lavender)]
