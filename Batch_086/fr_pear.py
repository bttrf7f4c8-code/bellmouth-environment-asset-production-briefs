"""Old pear tree of the farm picture: leaning mossy trunk, low open crown, one long limb reaching over the water, big yellow pears on curved stalks."""
from tree_base import *
from orra_core import key_seed
from orra_market import fruit
from orra_fittings import small
CAT = "Trees and woodland"
def oval(R=((.06, .17, .04), (.22, .42, .18), (.46, .48, .43), (.70, .33, .68), (.88, .14, .87)), fold=.10):
    """Pear leaf: egg-shaped outline with a point, folded along the midrib; template for `leaves`."""
    V = [(0, 0, 0)] + [(m, 0, -.045) for _, _, m in R] + [(1, 0, 0)]; tip = len(V) - 1; M = list(range(tip + 1)); F = []
    for e in (1, -1):
        o = len(V); V += [(t, e * s, fold * s * .9 + (.02 if i % 2 else 0)) for i, (t, s, _) in enumerate(R)]; q = [0] + [o + i for i in range(len(R))] + [tip]
        for i in range(tip): F += [t if e > 0 else t[::-1] for t in ((M[i], M[i + 1], q[i]), (q[i], M[i + 1], q[i + 1])) if len(set(t)) == 3]
    V, F = A(V), np.array(F); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])[:, 2]; T, G_ = np.asarray(LEAF4[0], float), np.asarray(LEAF4[1]); ref = np.sign(np.cross(T[G_[:, 1]] - T[G_[:, 0]], T[G_[:, 2]] - T[G_[:, 0]])[:, 2].sum()); F[np.sign(n) != ref] = F[np.sign(n) != ref][:, ::-1]; return V, F
LEAF_PEAR = oval()
def pear_tree(seed):
    root = path(seed, [(0, 0, -.35), (.04, .02, .35), (-.05, .05, .85), (.10, .0, 1.35), (.24, -.05, 1.75)], .05); c, R = A([.35, 0, 3.05]), A([1.95, 1.75, 1.45]); c2, R2 = A([2.15, -.15, 2.72]), A([1.65, .55, .36])
    def env(p):
        """Open bowl over the trunk and a long low limb towards +X."""
        a = np.where((np.hypot(p[:, 0] - .3, p[:, 1]) > .62 * np.clip(p[:, 2] - 1.9, 0, 1)) & (p[:, 2] > 1.75), 1 - np.linalg.norm((p - c) / R, axis=1), -1); return np.maximum(a, 1 - np.linalg.norm((p - c2 - np.c_[0 * p[:, 0], 0 * p[:, 0], -.09 * (p[:, 0] - 2.) ** 2]) / R2, axis=1))
    b, H, P, par, r, st = crown_tree(seed, root, .175, env, (A([-1.7, -1.8, 1.7]), A([3.85, 1.8, 4.55])), 1000, .13, (c + [.35, 0, -.35], A([2.9, 1.9, 1.75])), LEAF_PEAR, 1050, 6, .098, .061, ("orchard", "creeper", "orchard"), bias=(0, 0, .02), di=1.9, dk=.27, wig=.11, gap=.70, moss=.75, roots=6, spr=.085, rleaf=.014, rough=.13, reach=2.1, droop=.55, spread=1.25, outw=.35, tipr=.0042, shape=root_flare(.55, .22, 4, 1.5, .35)); g = np.random.default_rng(seed + 8)
    thorn_knots(b, root, np.linspace(.17, .12, len(root)), seed + 61, 4, (.5, 1.6), (.05, .09))
    low = (r < .016) & (P[:, 2] > 1.95); w = np.where(low, np.clip(1.25 - .30 * (P[:, 2] - 2.0), .15, 1.2) * np.where(P[:, 0] > 1.6, 2.2, 1.), 0); used = []
    for i in g.choice(len(P), min(400, int((w > 0).sum())), replace=False, p=w / w.sum()):
        if len(used) == 30: break
        q = float(g.uniform(.043, .056)); m = P[i] - UP * (.060 + q * 1.35) + A([*g.normal(0, .010, 2), 0])
        if any(np.linalg.norm(m - u) < .16 for u in used): continue
        used.append(m); top = m + UP * q * 1.45; limb(b, path(0, [P[i], (P[i] + top) / 2 + A([.010, .006, .010]), top - UP * .010], 0, 5), np.linspace(.0040, .0030, 5), BARK_OAK, key_seed(seed, "q", int(i)), seg=5, k_sp=99, sp=(.05, .1), sway=(.4, .5)); fruit(b, m, q, "pear", key_seed(seed, "f", int(i)), nrm(A([*g.normal(0, .08, 2), 1.])), 18, True, 1., True, True)
    return res(b, hulls=H, pivot="middle of the trunk at ground level (z = 0); the long limb reaches 3.2 m towards +X", view=dict(az=-100, fill=1.02, eye=1.6), close=dict(at=(2.2, -.1, 2.5), dist=1.9, az=-100, pitch=2), notes=f"Old pear tree, 4.4 m high: mossy leaning trunk 0.35 m thick, open crown and one long low limb towards +X, {len(used)} ripe pears on curved stalks. For the edge of a field, a bank or the near corner of a view; turn the limb over the path or the water.")
ROWS = [(166, "PearTree_LongLimb", pear_tree)]
