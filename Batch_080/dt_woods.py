"""Leafy woods for the middle distance (60 to 400 m): crowns with a broken outline instead of the round shapes of ORRA-1162_FarTrees_BroadGroup."""
from orra_props import PBuf
from orra_flora import *
from orra_flora import leaves, limb, disc, nrm, LEAF2, UP
from orra_fittings import res
A = np.array; Z = A([0, 0, 1.])
SPRAY = ((.02, .85, .60), (.10, -.80, .60), (.34, .0, .66))
def far_tree(b, c, H, R, seed, cells, dens=1., lobes=1., sub=1):
    """Trunk with a few limbs, lobes on the limbs, leaf sprays on the outside of the lobes, large shaded leaves inside."""
    g = np.random.default_rng(seed); c = A(c, float); lean = A([g.normal(0, .05), g.normal(0, .05), 1.]); zc = H * .36; limb(b, [c - Z * .6, c + lean * H * .22, c + lean * H * .52], [H * .026, H * .020, H * .010], BARK_OAK, seed, seg=5, sway=(0, .05)); n = int((7 + R * 1.4) * lobes); ph = g.random(); L = []
    for i in range(n):
        a = i * 2.4 + g.normal(0, .3); q = math.sqrt((i + .4) / n); z = zc + (H - zc) * (.93 - .62 * q ** 1.7) * g.uniform(.90, 1.04); r = R * g.uniform(.34, .50) * (1.05 - .25 * q) / lobes ** .5; L.append((c + A([math.cos(a) * R * .74 * q, math.sin(a) * R * .74 * q, z - r * .6]), r))
    for i, (o, r) in enumerate(L):
        limb(b, [c + lean * H * .20, c + lean * H * .34 + (o - c - lean * H * .34) * .45, o], [H * .011, H * .008, H * .003], BARK_OAK, key_seed(seed, "l", i), seg=3, sway=(.02, .12))
        mi = 26 if sub else 20; vi = nrm(g.normal(0, 1, (mi, 3))); di = nrm(np.cross(vi, g.normal(0, 1, (mi, 3)))); ni = nrm(vi + g.normal(0, .3, (mi, 3))); Li = r * g.uniform(.55, .85, mi); leaves(b, o - Z * r * .10 + vi * r * [1, 1, .75] * g.uniform(.15, .58, mi)[:, None] - di * Li[:, None] * .5, di, ni, Li, Li * g.uniform(.6, .85, mi), CELL[cells[0]], LEAF2, .25, vi, .5, .93, .3, ph, g.random(mi))          # big shaded leaves inside: they close the crown without a solid core
        m = int(46 * dens * (r / 1.6) ** 1.1 + 16); v = nrm(g.normal(0, 1, (m, 3)) + [0, 0, .28]); out = nrm(v + nrm(o + v * r - c - [0, 0, H * .55]) * .7); p = o + v * r * [1, 1, .78] * g.uniform(.72, 1.08, m)[:, None]; d = nrm(np.cross(v, g.normal(0, 1, (m, 3))) + v * .55 - Z * .12); S_ = g.uniform(.55, 1.0, m) * (.52 + .10 * r) / dens ** .4
        u = nrm(v + Z * .35 + g.normal(0, .16, (m, 3))); u = nrm(u - d * (u * d).sum(1, keepdims=True)); w = np.cross(u, d); cell = np.where(g.random(m) < .6, CELL[cells[0]], CELL[cells[1]]); sh = np.clip(.42 - .40 * v[:, 2], .02, .7); rd = g.random(m); p = p - d * S_[:, None] * .45
        for at, an, k in SPRAY:                              # three leaves to a spray, two at the sides and one at the tip
            t = an + g.normal(0, .16, m); e = d * np.cos(t)[:, None] + w * np.sin(t)[:, None]; k = k * g.uniform(.86, 1.12, m); leaves(b, p + d * (S_ * at)[:, None], e, nrm(u + g.normal(0, .22, (m, 3))), S_ * k, S_ * k * g.uniform(.58, .80, m), cell, LEAF2, .20, out, .75, sh, .35, ph, np.clip(rd + g.normal(0, .08, m), 0, 1))
def group(seed):
    b = PBuf(); g = np.random.default_rng(seed); q, _ = disc(seed, 9, 11.0, .8); [far_tree(b, p, g.uniform(9., 13.5), g.uniform(3.6, 5.2), key_seed(seed, i), (("oak_a", "oak_b"), ("oak_b", "birch"), ("oak_a", "shrub"))[i % 3], 1.15) for i, p in enumerate(q)]
    return res(b, [box_hull(p[0] - .4, p[0] + .4, p[1] - .4, p[1] + .4, -.3, 5) for p in q], pivot="middle of the group at ground level", view=dict(az=-60, fill=.80, eye=3.5), close=dict(at=(0, 0, 7.5), dist=17, az=-60, pitch=4), notes="Nine oaks in a loose group 26 m across, for the middle distance from about 60 m: open leafy outline, sprays of three leaves, shaded leaves inside. Takes the place of ORRA-1162_FarTrees_BroadGroup where that looks too round. Trunks go 0.6 m into the ground.")
def slope(seed):
    b = PBuf(); g = np.random.default_rng(seed); P = []
    for j in range(3):
        for i in range(9): x = -28 + i * 7 + (3.5 if j % 2 else 0) + g.normal(0, .9); y = -8 + j * 8 + g.normal(0, .9); P.append(A([x, y, (y + 8) * .5]))
    for i, p in enumerate(P): far_tree(b, p, g.uniform(7.5, 12.), g.uniform(3.6, 4.8), key_seed(seed, i), (("oak_a", "oak_b"), ("oak_b", "orchard"), ("shrub", "oak_a"), ("oak_b", "birch"))[i % 4], .40, .72, 0)
    return res(b, (), pivot="foot of the slope, middle of the front row at ground level; the ground rises 1 : 2 towards +Y", view=dict(az=-92, fill=.86, eye=3.), close=dict(at=(0, 0, 9), dist=26, az=-88, pitch=6), notes="Wooded slope: 27 trees in three rows, 60 m long, 16 m deep, on ground that rises 8 m. For valley sides beyond about 100 m. No collision.")
