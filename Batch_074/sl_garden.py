"""Garden of the concept picture: old fig tree and a fig bough over the gate, lavender, rosemary, plank table with enamel jug and tea towel."""
from sl_base import *
from orra_flora import (cloud, ellipsoid, grow, radii, relax, wood, surface_roots, root_flare, hulls, limb, leaves, sprigs, needles, spikes, blades, arc, disc, ball, nrm, UP, LEAF2, LEAF4, LEAF_LONG, BARK_PALE)
from orra_plants import stalks
from sl_paint import ENAM, ENAMB, BARK_FIG, lav_spikes
CAT = "Understory and ground cover"

# ------------------------------------------------------------------ fig leaves and wood
def lobed(R, fold=.10):
    """Leaf cut into lobes: R = outline of the right half as (t along, s across, foot on the midrib); returns a template for `leaves`."""
    V = [(0, 0, 0)]; M = [0]
    for _, _, m in R: V.append((m, 0, -.045)); M.append(len(V) - 1)
    V.append((1, 0, 0)); tip = len(V) - 1; F = []
    for e in (1, -1):
        o = len(V); V += [(t, e * s, fold * s * .9 + (.05 if s > .3 else .0)) for t, s, _ in R]; q = [0] + [o + i for i in range(len(R))] + [tip]; m = M + [tip]
        for i in range(len(q) - 1):
            for tri in ((m[i], m[min(i + 1, len(m) - 1)], q[i]), (q[i], m[min(i + 1, len(m) - 1)], q[i + 1])):
                if len(set(tri)) == 3: F.append(tri if e > 0 else tri[::-1])
    V, F = A(V, float), np.array(F); a = np.cross(np.c_[V[F[:, 1]] - V[F[:, 0]]], np.c_[V[F[:, 2]] - V[F[:, 0]]]); F = F[np.linalg.norm(a, axis=1) > 1e-7]; n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])[:, 2]; ref = np.sign(np.cross(LEAF4[0][LEAF4[1][:, 1]] - LEAF4[0][LEAF4[1][:, 0]], LEAF4[0][LEAF4[1][:, 2]] - LEAF4[0][LEAF4[1][:, 0]])[:, 2].sum()); F[np.sign(n) != ref] = F[np.sign(n) != ref][:, ::-1]; return V, F
FIG_NEAR = lobed([(-.03, .10, .02), (-.06, .25, .06), (.06, .38, .11), (.20, .37, .17), (.265, .20, .24), (.40, .40, .30), (.555, .50, .37), (.665, .44, .44), (.62, .20, .53), (.76, .27, .66), (.90, .16, .82)])
FIG_FAR = lobed([(-.05, .22, .05), (.10, .38, .13), (.26, .19, .25), (.56, .50, .40), (.61, .19, .55), (.80, .24, .72)])
def fig(b, p, d, r, seed): fb.fruit(b, p, r, "fig", seed, d, 10)
def fig_twigs(b, P, D, seed, n=5, tpl=FIG_FAR, size=(.15, .225), crown=None, Ls=.16, sh=.2, sway=.5, ph=0., stalk=True):
    """Stout twigs with the leaves gathered at their ends on long stalks."""
    g = np.random.default_rng(seed); pos, d, up, L, out, shd, sw, pf = [], [], [], [], [], [], [], []; sh, sway, ph = (np.broadcast_to(q, (len(P),)) for q in (sh, sway, ph))
    for i, (p, e) in enumerate(zip(P, D)):
        e = unit(e); l = Ls * g.uniform(.7, 1.3); a0 = g.uniform(0, 6.28); x = unit(np.cross(e, Z + .01 * X)); y = np.cross(e, x); spikes(b, [p - e * .02], [p + e * l], .0052, CELL["twig"], .3, sway[i], ph[i], seed + i, 4); o = unit(p - crown[0]) if crown is not None else Z
        for k in range(n): a = a0 + k * 2.4; q = p + e * l * (.45 + .5 * (k + 1) / n); r = unit(x * math.cos(a) + y * math.sin(a) + e * .35 + Z * .25 + o * .3); s = g.uniform(.05, .10); tip = q + r * s; pos.append(tip); d.append(unit(r * .9 + A([0, 0, -.45]) * g.uniform(.4, 1.3) + o * .2)); up.append(unit(Z + .35 * o + g.normal(0, .22, 3))); L.append(g.uniform(*size)); out.append(o); shd.append(sh[i]); sw.append(sway[i]); pf.append(ph[i]); (spikes(b, [q], [tip + r * .008], .0021, CELL["stalk_green"], .2, sway[i], ph[i], seed + 7 * i + k) if stalk else None)
    L = A(L); return leaves(b, A(pos), A(d), A(up), L, L * g.uniform(.90, 1.06, len(L)), g.choice([CELL["dock"], CELL["succulent"], CELL["creeper"], CELL["orchard"]], len(L), p=[.18, .12, .38, .32]), tpl, .30, A(out) if crown is not None else None, .42, A(shd), A(sw), A(pf), None, .10)
TV = dict(az=-128, fill=.78)
def fig_tree(seed):
    root = path(seed, [(0, 0, -.30), (.10, .02, .35), (.34, .05, .95), (.52, .08, 1.45)], .03); c, R = A([.55, .05, 2.75]), A([2.75, 2.45, 1.55]); env = lambda p: np.where((np.hypot(p[:, 0] - .5, p[:, 1]) > .55 * np.clip(p[:, 2] - 1.5, 0, 1)) & (p[:, 2] > 1.35 + .10 * np.sin(p[:, 0] * 3)), ellipsoid(c, R, 1.3)(p), -1)
    b = PBuf(); att = cloud(seed, 760, env, c - R, c + R, gap=.8); P, par = grow(seed + 1, att, root, .15, 2.1, .30, (0, 0, .03), .40, .17); r = radii(par, .0075, .185, 2.15); k = len(root); r[:k] = np.maximum(r[:k], np.linspace(.185, .125, k)); P = relax(P, par, 2, k // 2); w = np.clip((P[:, 2] - .5) / 1.5, 0, 1)[:, None]; P = P + w * .11 * np.stack([noise3(P * 1.1 + 11 * j, seed % 97 + j) for j in range(3)], 1)
    st, sw, ph = wood(b, P, par, r, BARK_FIG, seed + 2, .30, root_flare(.6, .30, 5, 1., .30), rough=.10); surface_roots(b, .185, seed + 3, 6, .55, BARK_FIG, .35); g = np.random.default_rng(seed + 4); q = np.linalg.norm((P - c) / R, axis=1); i = np.nonzero((r < .019) & (par >= 0) & (P[:, 2] > 1.3))[0]; wt = np.clip(q[i], .2, 1.2); i = g.choice(i, 660, p=wt / wt.sum()); t = nrm(P[i] - P[par[i]]); o = nrm((P[i] - c) / R ** 2); D = nrm(t * .8 + o * .5 + g.normal(0, .35, (len(i), 3)) + UP * .25)
    fig_twigs(b, P[i], D, seed + 5, 5, crown=(c, R), sh=np.clip(1.0 - q[i], .02, .7), sway=np.clip(sw[i] + .05, 0, .78), ph=ph[i], stalk=False); j = g.choice(len(i), 62, replace=False); [fig(b, P[i[a]] + D[a] * .07 - Z * .030, unit(Z + .4 * D[a]), g.uniform(.020, .027), key_seed(seed, "f", a)) for a in j]
    H = [h for s_ in st[:9] for h in hulls(P, r, s_, .055, 1.0)]; return res(b, H, pivot="centre of the trunk at ground level (z = 0); the stem goes 0.3 m below ground; the crown leans towards +X", view=dict(TV, az=-116, fill=.74), close=dict(at=(1.1, -1.7, 2.3), dist=1.7), notes="Old fig tree with a leaning stem and a wide low crown, lobed leaves and 62 figs. 5.6 m wide, 4.2 m high, clear height under the crown about 1.4 m.")
def fig_bough(seed):
    b = PBuf(); g = np.random.default_rng(seed); main = path(seed, [(-.10, 0, .02), (.55, -.06, .16), (1.20, .04, .20), (1.90, -.05, .10), (2.55, .02, -.16)], .015, 32); rm = np.interp(np.linspace(0, 1, 32), [0, .3, .8, 1], [.075, .055, .024, .010]); limb(b, main, rm, BARK_FIG, seed, moss=.25, rough=.10, sway=(0, .4), base_cap=True); PT, DT = [], []
    for k in range(17):
        t = .18 + .80 * k / 16; j = int(t * 31); p = main[j]; s_ = 1 if k % 2 else -1; L = g.uniform(.45, .85) * (1.05 - .45 * t); e = unit(A([.55, s_ * .75, g.uniform(-.55, .45)]) + g.normal(0, .12, 3)); q = path(key_seed(seed, k), [p, p + e * L * .5 + Z * .03, p + e * L - Z * .06 * L], .008, 9); limb(b, q, np.linspace(min(rm[j] * .55, .020), .0062, 9), BARK_FIG, key_seed(seed, "l", k), moss=.1, sway=(.2, .6), phase=g.random())
        for m in range(3): u = (.45, .72, 1.)[m]; a = min(int(u * 8), 8); tq = unit(q[a] - q[a - 1]); PT.append(q[a]); DT.append(unit(tq + g.normal(0, .40, 3) * (m < 2)))
    PT, DT = A(PT), A(DT); fig_twigs(b, PT, DT, seed + 5, 5, FIG_NEAR, (.15, .235), Ls=.11, sway=.55); [fig(b, PT[a] + DT[a] * .06 - Z * .034, unit(Z + .3 * DT[a]), g.uniform(.022, .029), key_seed(seed, "f", a)) for a in g.choice(len(PT), 21, replace=False)]
    return res(b, hulls(main, rm, np.arange(32), .035, .9, zmin=-9.), pivot="cut end of the bough, 10 cm inside the wall or stem it grows from; it reaches 2.6 m towards +X", view=dict(small(0, 46, .82, .15), az=-108, ground=False), close=dict(at=(1.35, -.20, .06), dist=.95, az=-104, pitch=-10), notes="Fig bough that hangs into the picture over a gate or a wall: finely cut leaves for close view and 21 figs. 2.8 m long, 1.7 m wide. Set it 2.2 to 2.6 m above the path.")

# ------------------------------------------------------------------ lavender, rosemary
def lavender(seed):
    b = PBuf(); g = np.random.default_rng(seed); n = 300; a = g.uniform(0, 6.283, n); u = np.sqrt(g.random(n)); Q, F = [], []; R0 = .24
    for i in range(n):
        tl = .10 + 1.02 * u[i] ** 1.25 + g.normal(0, .05); L = g.uniform(.60, .84) * (1 - .12 * u[i]); root = A([R0 * u[i] * math.cos(a[i]), R0 * u[i] * math.sin(a[i]), .02 + .10 * (1 - u[i])]); q = arc(root, a[i] + g.normal(0, .12), tl * .8, .38 * u[i] + g.normal(0, .06), L, 7); f = g.random(); limb(b, q, np.linspace(.0017, .0010, 7), ATLAS, key_seed(seed, i), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.07, .15), sway=(0, .9), phase=f); Q.append(q); F.append(f)
    lav_spikes(b, Q, .085, seed + 5, ("petal_purple",) * 7 + ("pale",), phase=F)
    m = 2300; a = g.uniform(0, 6.283, m); u = np.sqrt(g.random(m)); root = np.stack([.36 * u * np.cos(a), .36 * u * np.sin(a), .02 + g.uniform(0, .20, m) * (1 - u ** 2 * .6)], 1); blades(b, root, a + g.normal(0, .5, m), .15 + .75 * u + g.normal(0, .14, m), g.uniform(-.1, .5, m), g.uniform(.12, .27, m), .0055, np.where(g.random(m) < .62, CELL["pale"], CELL["willow"]), seed + 6, 2, .4, shade=.32, sway=.5)
    ball(b, A([0, 0, .06]), .26, "dark_core", seed + 7, 2, .55, .2); return res(b, (), pivot="middle of the clump at ground level", view=dict(small(.38, 50, .84, .60), az=-118), close=dict(at=(.10, -.35, .58), dist=.62, az=-104, pitch=6), notes="Full lavender clump with 300 flower spikes, 1.3 m wide, 0.8 m high. Grey-green foliage. Repeat with different turns along walls and paths, 0.9 m apart.")
def rosemary(seed):
    b = PBuf(); g = np.random.default_rng(seed); PT, DT, S_, SH, FL = [], [], [], [], []
    for k in range(46):
        a = k * 2.4 + g.normal(0, .3); u = math.sqrt((k + .5) / 46); H = g.uniform(.62, .98) * (1 - .32 * u ** 2); q = arc(A([.17 * u * math.cos(a), .17 * u * math.sin(a), -.02]), a, .16 + .72 * u, -.55 * u + g.normal(0, .10), H, 10); f = g.random(); limb(b, q, np.linspace(.0085 - .003 * u, .0030, 10), BARK_OAK, key_seed(seed, k), k_sp=8, sp=(.05, .2), sway=(0, .6), phase=f, seg=4)
        for j in range(4, 9): e = q[j + 1] - q[j]; PT.append(q[j]); DT.append(unit(e)); S_.append(float(np.linalg.norm(e))); SH.append(.35); FL.append(f)          # needles on the stem itself
        for j in range(11):                                                                   # upright side shoots, the needles stand round them
            t = .26 + .74 * (j + 1) / 11; p = A([np.interp(t, np.linspace(0, 1, 10), q[:, c]) for c in range(3)]); e = unit(unit(q[-1] - q[-3]) * .6 + UP * .75 + g.normal(0, .42, 3)) if j < 10 else unit(q[-1] - q[-2]); l = g.uniform(.12, .21); spikes(b, [p], [p + e * l], .0021, CELL["stalk_green"], .3, .6, f, seed + k, 3); PT.append(p); DT.append(e); S_.append(l); SH.append(.45 * (1 - t)); FL.append(f)
    PT, DT, S_ = A(PT), A(DT), A(S_); needles(b, PT, DT, 58, .0245, .0046, "needle_dwarf", seed + 3, S_, .95, (A([0, 0, .35]), A([.6, .6, .6])), A(SH), .65, A(FL), .30); j = g.choice(len(PT), 90, replace=False); p = PT[j] + DT[j] * (S_[j] * g.uniform(.4, 1., 90))[:, None]; sprigs(b, p, nrm(g.normal(0, 1, p.shape) + UP), 4, .009, .0105, .0075, ("petal_purple", "petal_cream"), seed + 5, None, LEAF2, sway=.65, stem=0)
    return res(b, (), pivot="middle of the shrub at ground level", view=dict(small(.42, 50, .84, .62), az=-118), close=dict(at=(.05, -.30, .62), dist=.55, az=-104, pitch=8), notes="Rosemary shrub: 46 woody stems with upright shoots, needles and a few small flowers. About 1.2 m wide, 0.95 m high.")

# ------------------------------------------------------------------ table, jug, towel
TBL = dict(L=1.80, W=.84, H=.745)
def table(seed):
    b = PBuf(); L, W, H = TBL["L"], TBL["W"], TBL["H"]; s = lambda *k: key_seed(seed, *k); K = dict(OW, r=.006); n = 6; w = W / n
    [beam(b, (-L / 2 + g_, -W / 2 + w * (i + .5), H - .016), (L / 2 - g_, -W / 2 + w * (i + .5), H - .016), w - .005, .032, TIMBER, s("p", i), up=Z, **K) for i, g_ in enumerate((.004, 0, .003, .001, .005, .002))]
    for e in (-1, 1): beam(b, (e * (L / 2 - .17), -W / 2 + .035, H - .049), (e * (L / 2 - .17), W / 2 - .035, H - .049), .085, .034, TIMBER, s("b", e), up=Z, **K); [beam(b, (e * (L / 2 - .17), f * (W / 2 - .085), 0), (e * (L / 2 - .17), f * (W / 2 - .085), H - .066), .072, .072, TIMBER, s("l", e, f), up=X, **K) for f in (-1, 1)]; beam(b, (e * (L / 2 - .17), -W / 2 + .121, H - .130), (e * (L / 2 - .17), W / 2 - .121, H - .130), .100, .026, TIMBER, s("a", e), up=X, **K); beam(b, (e * (L / 2 - .17), -W / 2 + .121, .170), (e * (L / 2 - .17), W / 2 - .121, .170), .070, .032, TIMBER, s("r", e), up=X, **K)
    [beam(b, (-L / 2 + .206, f * (W / 2 - .085), H - .115), (L / 2 - .206, f * (W / 2 - .085), H - .115), .098, .026, TIMBER, s("sa", f), up=Y, **K) for f in (-1, 1)]; beam(b, (-L / 2 + .100, 0, .170), (L / 2 - .100, 0, .170), .062, .034, TIMBER, s("st"), up=Z, **K)
    P = [(e * (L / 2 - .17) + d, -W / 2 + w * (i + .5) + q, H) for e in (-1, 1) for i in range(n) for d, q in ((-.018, -.035), (.018, .035))]; nails(b, P, Z, .0050, seed, IRON); weather(b, .25, .25, .25, seed)
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, H - .07, H)] + [box_hull(e * (L / 2 - .17) - .04, e * (L / 2 - .17) + .04, f * (W / 2 - .085) - .04, f * (W / 2 - .085) + .04, 0, H - .07) for e in (-1, 1) for f in (-1, 1)], view=dict(small(.40, 50, .84, .75), az=-122), close=dict(at=(-.60, -.38, .70), dist=.80, az=-128, pitch=22), notes="Plank table that lives outdoors: six weathered boards, legs with stretchers. 1.80 x 0.84 m, 0.745 m high.")
ENAMEL = ENAM
def jug(seed):
    b = PBuf(); H = .315; n, a = 64, None; zs = np.r_[0, .003, .010, np.linspace(.03, .25, 9), .272, .290, .304, H]; a = np.arange(n + 1) * 2 * np.pi / n; rz = lambda z: np.interp(z, [0, .010, .05, .16, .25, .275, H], [.088, .094, .093, .079, .0635, .0615, .067])
    def ring(z, d=0.): q = np.arctan2(np.sin(a - np.pi), np.cos(a - np.pi)); k = sstep(.235, H, np.array(z)); lip = .046 * k * np.exp(-(q / .36) ** 2) - .008 * k * np.exp(-((np.abs(q) - .85) / .35) ** 2); r = rz(z) + lip - d; return np.stack([r * np.cos(a), r * np.sin(a), np.full(n + 1, z) + .020 * k * np.exp(-(q / .42) ** 2)], 1)
    G = np.stack([ring(z) for z in zs], 1); I_ = np.stack([ring(z, .0022) for z in zs[::-1] if z > .02] + [ring(.006, .0022) * A([.5, .5, 1])], 1); S_ = np.concatenate([G, I_], 1); T_ = TILE_M[ENAMEL]; V = S_.reshape(-1, 3); m = S_.shape[1]; I = np.arange(len(V)).reshape(n + 1, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); us = np.repeat(np.arange(n + 1) * 2 * np.pi * .085 / n, m); vs = np.concatenate([np.r_[0, np.cumsum(np.linalg.norm(np.diff(S_[i], axis=0), axis=1))] for i in range(n + 1)]); U = np.stack([us, vs], 1) / T_; b.add(V, F, U[F], np.tile([0., 0, .10, .5], (len(V), 1)), ENAMEL); lathe(b, [(0, .0015), (.0885, .0015), (.0885, .0045), (0, .0045)], (0, 0, 0), Z, 40, ENAMEL, seed, closed=False, grime=.3); lathe(b, [(0, .0050), (.046, .0050), (.046, .0070), (0, .0070)], (0, 0, 0), Z, 30, ENAMEL, seed, closed=False)
    tube(b, ring(H)[:-1] + Z * .0004, .0030, ENAMB, 8, seed + 1, closed=True, grime=.2); lathe(b, [(.0865, .0002), (.0945, .0015), (.0958, .006), (.0945, .0115), (.0915, .0120), (.0905, .006)], (0, 0, 0), Z, 48, ENAMB, seed + 2, closed=True, grime=.3); h = path(0, [(.0620, 0, .288), (.098, 0, .306), (.142, 0, .282), (.150, 0, .215), (.128, 0, .135), (.0835, 0, .078)], 0, 34); Tn = nrm_rows(np.gradient(h, axis=0)); sweep(b, h, Y, nrm_rows(np.cross(Tn, Y)), np.interp(np.linspace(0, 1, 34), [0, .1, .5, .92, 1], [.030, .022, .019, .022, .032]), .0085, ENAMB, seed + 3, 12, 2.6, .25)
    g = np.random.default_rng(seed)                                                            # sprigs from the garden
    for k in range(9): a_ = g.uniform(0, 6.28) if k > 3 else math.pi + g.uniform(-.9, .9); q = arc(A([.018 * math.cos(a_), .018 * math.sin(a_), .10]), a_, .12, g.uniform(.5, 1.25), g.uniform(.29, .37), 8); limb(b, q, np.linspace(.0019, .0011, 8), ATLAS, seed + k, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .4)); p = np.stack([np.interp(np.linspace(.66, 1, 7), np.linspace(0, 1, 8), q[:, j]) for j in range(3)], 1); sprigs(b, p, nrm(np.gradient(p, axis=0) + g.normal(0, .5, p.shape)), 6, .035, .034, .013, ("orchard", "pale"), seed + 20 + k, None, LEAF4, sway=.4, stem=0); sprigs(b, p[3:], nrm(g.normal(0, .8, p[3:].shape) + UP), 6, .022, .013, .011, ("petal_cream",), seed + 40 + k, None, LEAF4, sway=.4, stem=.0010)
    return res(b, [disc_hull(.095, 0, H, 12), box_hull(.06, .155, -.015, .015, .07, .30)], pivot=TB + "; the spout points to -X, the handle to +X", view=tb_view(.19, 62, .84, .16), close=dict(at=(0, 0, .22), dist=.46, az=-74, pitch=16), notes="Tall enamel jug, cream with blue rim, foot and handle, with a few flowering sprigs. 0.32 m high, about 4 litres.")
def tea_towel(seed):
    b = PBuf(); W, back, fall = .46, .33, .30; g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4); r = .008; S0, S1, S2 = back, math.pi / 2 * r, fall
    def fn(u, s, off=0.):
        x = (u - .5) * W; w = max(0., s - back) / fall; fold = .5 + .5 * math.sin(u * 15 + ph[0]); wr = .006 * max(0., math.sin(u * 8 + 5 * s + ph[1])) * max(0., min(1., (back - s) / .10)) + .010 * math.exp(-((s - back * .45 + .12 * (u - .5)) / .022) ** 2) * (.4 + .6 * math.sin(u * 3.0 + ph[2]) ** 2)
        if s <= S0: p, n = A([x + .10 * (u - .5) * 0 + .02 * math.sin(s * 9 + ph[3]) * (1 - s / back), back - s, .0022 + wr]), Z
        elif s <= S0 + S1: a = (s - S0) / r; p, n = A([x, -r * math.sin(a), .0022 - r + r * math.cos(a)]), A([0, -math.sin(a), math.cos(a)])
        else: d = s - S0 - S1; k = min(1., d / .12); p, n = A([x * (1 - .10 * k) + .012 * math.sin(d * 11 + ph[0]) * k, -r - .0015 - .020 * k * fold - .012 * d / fall, .0022 - r - d * (1 - .015 * math.sin(u * 4 + 1))]), -Y
        return p + n * off
    us, ss = np.linspace(0, 1, 47), np.r_[np.linspace(0, S0, 22), S0 + np.linspace(0, S1, 6)[1:], S0 + S1 + np.linspace(0, S2, 20)[1:]]
    for k in (1, 0): sheet(b, A([[fn(.018 * k + u * (1 - .05 * k), min(s + .012 * k, ss[-1]) if s < ss[-1] else s - .022 * k, .0034 * k) for s in ss] for u in us])[::-1], CANVAS, seed + k, .0026, grime=.1)      # folded once, so two layers show at the edge
    for u0, u1 in ((.070, .078), (.100, .122), (.144, .152), (.848, .856), (.878, .900), (.922, .930)): sheet(b, A([[fn(.018 + u * .95, min(s + .012, ss[-1]) if s < ss[-1] else s - .022, .0034 + .0016) for s in ss] for u in np.linspace(u0, u1, 3)])[::-1], SLATEL, seed + 5, .0008, grime=.1)
    for s0, s1 in ((S0 + S1 + fall - .070, S0 + S1 + fall - .058), (S0 + S1 + fall - .050, S0 + S1 + fall - .044)): sheet(b, A([[fn(.018 + u * .95, s, .0034 + .0019) for s in np.linspace(s0, s1, 3)] for u in us])[::-1], SLATEL, seed + 6, .0008, grime=.1)
    return res(b, (), pivot="on the top edge of the table: y = 0 is the edge, the table lies at +Y, the towel hangs down at -Y (Unreal: +Y)", view=dict(small(-.04, 60, .82, .30), az=-108, ground=False), close=dict(at=(.05, -.02, -.02), dist=.52, az=-100, pitch=24), notes="Linen tea towel with slate-blue stripes, folded once, half on the table, half over its edge. 0.46 m wide, hangs 0.30 m. For any table with a straight edge.")
ROWS = [
    (166, "FigTree_OldLeaning", fig_tree), (175, "FigBough_OverTheGate", fig_bough), (194, "LavenderClump_InFlower", lavender), (188, "RosemaryShrub_Upright", rosemary), (271, "GardenTable_Planks1m8", table), (317, "EnamelJug_GardenSprigs", jug), (299, "TeaTowel_OverTableEdge", tea_towel),
]
