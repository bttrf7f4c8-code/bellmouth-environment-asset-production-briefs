"""Pear bough for the farm picture: a stout crooked branch with leaves for close view and a few big ripe pears."""
from under_base import *
from orra_props import PBuf
from orra_market import fruit
from orra_flora import leaves, limb, hulls, spikes, nrm, LEAF4, LEAF_LONG, BARK_OAK
from orra_plants import path
from orra_fittings import small
X, Y, Z = A([1., 0, 0]), A([0, 1., 0]), A([0, 0, 1.])
def unit(v): v = np.asarray(v, float); return v / max(float(np.linalg.norm(v)), 1e-12)
def oval(fold=.10):
    """Pear leaf: egg-shaped outline with a point, folded along the midrib; template for `leaves`."""
    R = [(.05, .15, .03), (.17, .36, .14), (.34, .49, .31), (.54, .46, .52), (.73, .31, .71), (.88, .14, .87)]; V = [(0, 0, 0)] + [(m, 0, -.045) for _, _, m in R] + [(1, 0, 0)]; tip = len(V) - 1; M = list(range(tip + 1)); F = []
    for e in (1, -1):
        o = len(V); V += [(t, e * s, fold * s * .9 + (.02 if i % 2 else 0)) for i, (t, s, _) in enumerate(R)]; q = [0] + [o + i for i in range(len(R))] + [tip]
        for i in range(tip): F += [t if e > 0 else t[::-1] for t in ((M[i], M[i + 1], q[i]), (q[i], M[i + 1], q[i + 1])) if len(set(t)) == 3]
    V, F = A(V), np.array(F); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])[:, 2]; T, G_ = np.asarray(LEAF4[0], float), np.asarray(LEAF4[1]); ref = np.sign(np.cross(T[G_[:, 1]] - T[G_[:, 0]], T[G_[:, 2]] - T[G_[:, 0]])[:, 2].sum()); F[np.sign(n) != ref] = F[np.sign(n) != ref][:, ::-1]; return V, F
LEAF_PEAR = oval()
def bough(seed):
    b = PBuf(); g = np.random.default_rng(seed); main = path(seed, [(-.10, 0, -.06), (.45, .05, .10), (.95, -.06, .22), (1.50, .05, .20), (2.05, -.05, .08), (2.60, .03, -.12)], .03, 36); rm = np.interp(np.linspace(0, 1, 36), [0, .25, .7, 1], [.070, .050, .024, .007]); limb(b, main, rm, BARK_OAK, seed, seg=14, moss=.35, rough=.16, sway=(0, .35), base_cap=True)
    P, D, S = [], [], []; ends = []
    for k in range(15):                                                                       # side shoots, more and longer in the outer half
        t = .16 + .82 * k / 14; j = int(t * 35); p = main[j]; s_ = 1 if k % 2 else -1; L = g.uniform(.34, .74) * (1.05 - .5 * t); e = unit(A([.62, s_ * .70, g.uniform(-.25, .55)]) + g.normal(0, .14, 3)); q = path(key_seed(seed, k), [p, p + e * L * .5 + Z * .05, p + e * L - Z * .07 * L], .016, 10); limb(b, q, np.linspace(min(rm[j] * .5, .014), .0036, 10), BARK_OAK, key_seed(seed, "l", k), seg=7, moss=.2, rough=.12, sway=(.15, .5), phase=k / 15); ends.append(q)
        for m in range(2, 10):                                                                # short spurs with a rosette of leaves each
            T = unit(q[min(m + 1, 9)] - q[m - 1]); o = unit(np.cross(T, g.normal(0, 1, 3)) + Z * .35); l = g.uniform(.02, .06); w = q[m] + o * l; spikes(b, [q[m]], [w], .0030, CELL["twig"], .3, .4, k / 15, key_seed(seed, "s", k, m), 5); P.append(w); D.append(o); S.append(1.)
    for m in range(6, 36, 2): T = unit(main[min(m + 1, 35)] - main[m - 1]); o = unit(np.cross(T, g.normal(0, 1, 3)) + Z * .45); w = main[m] + o * (rm[m] + g.uniform(.02, .05)); spikes(b, [main[m] + o * rm[m] * .6], [w], .0032, CELL["twig"], .3, .3, 0., key_seed(seed, "m", m), 5); P.append(w); D.append(o); S.append(.9)
    pos, d, up, L, W, C = [], [], [], [], [], []
    for p, o, s in zip(P, D, S):
        n = int(g.integers(4, 7)); x = unit(np.cross(o, A([.3, .2, .9]))); y = np.cross(o, x); a0 = g.uniform(0, 6.28)
        for k in range(n):
            a = a0 + 2.4 * k; r = unit(x * math.cos(a) + y * math.sin(a) + o * .55 - Z * g.uniform(.0, .5)); st = g.uniform(.020, .045); tip = p + r * st; spikes(b, [p], [tip + r * .006], .0014, CELL["stalk_green"], .2, .6, 0., key_seed(seed, "t", len(pos)), 4); l = s * g.uniform(.070, .108); pos.append(tip); d.append(unit(r - Z * g.uniform(.05, .55))); up.append(unit(Z + .5 * o + g.normal(0, .28, 3))); L.append(l); W.append(l * g.uniform(.52, .66)); C.append(CELL[g.choice(["orchard", "creeper", "succulent", "ivy"], p=[.50, .26, .14, .10])])
    leaves(b, A(pos), A(d), A(up), A(L), A(W), A(C), LEAF_PEAR, .34, None, .5, A(g.uniform(.0, .3, len(L))), .62, 0., None, .16)
    F = [(main[24], .062), (main[17] + A([0, -.02, -.02]), .058), (ends[8][7], .054), (ends[11][6], .056), (ends[5][8], .052), (ends[13][7], .050), (ends[2][8], .051)]          # pears hang from thick spurs on curved stalks
    for i, (p, r) in enumerate(F):
        c = p - Z * (.075 + r * 1.35) + g.normal(0, .010, 3) * A([1, 1, 0]); top = c + Z * r * 1.45; limb(b, path(0, [p, (p + top) / 2 + A([.010, .006, .010]), top - Z * .010], 0, 7), np.linspace(.0042, .0030, 7), BARK_OAK, key_seed(seed, "q", i), seg=6, k_sp=99, sp=(.05, .1), sway=(.4, .5)); fruit(b, c, r, "pear", key_seed(seed, "f", i), unit(g.normal(0, .08, 3) + Z), 20, True, 1., True, True)
    return res(b, hulls=hulls(main, rm, np.arange(36), .035, .9, zmin=-9.), pivot="cut end of the bough, 10 cm inside the stem it grows from; it reaches 2.6 m towards +X", view=dict(small(0, 46, .82, .15), az=-108, ground=False, ring=False), close=dict(at=(1.55, -.05, -.02), dist=1.15, az=-100, pitch=-6), notes="Pear bough for the upper edge of a view: a crooked mossy branch 2.7 m long with leaf rosettes on short spurs and seven big ripe pears on curved stalks. Its cut end goes into the stem of an orchard tree (ORRA-0166_OrchardTree) or stays outside the picture.")
